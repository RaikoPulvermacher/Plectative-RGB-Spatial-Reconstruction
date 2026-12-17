#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Lizenz: Pulvermacher Open Research License (PORL) v1.0 – siehe ../LICENSE (PORL-Originalwortlaut).
# Konzept und Forschungsurheberschaft: Destiny Rai-Ko Pulvermacher, ORCID 0009-0003-9431-1001.
"""Plektativ-RGB: reproduzierbares Gedankenexperiment nach Destiny Rai-Ko Pulvermacher.

Quellen: MathBeast-Screenshot (+4 ▼1)·▼1 = ▼4 ω1; ▼·▼ = ω.
https://pleccative.davep.dev/ (zyklische Vorzeichenmultiplikation)
https://vorpish.com/learn/pleccative-numbers (auch nichtassoziative Addition)
Pulvermacher, Lokale Struktur von Raum, Gravitation, Zeit und Materie,
Gesamtausgabe 16.12.2026, S. 12–14, 23, 31–32, 41–48.

Getrennte Ebenen:
1. Virtuelle 3D-Welt erzeugt Sensordaten (Koordinaten NUR hier/im Renderer).
2. Drei Beobachter speichern lokale Rohwerte und Ereignismarker.
3. Die Auswertestelle kombiniert ausschließlich IDs, lokale Messwerte,
   Nachbarschaften und plektative Kanalterme. Keine Raumkoordinaten.
Die RGB-Zuordnung und formale Addition sind explizite Modellentscheidungen.
Keine neue physikalische Gesetzmäßigkeit wird vorausgesetzt/nachgewiesen.

Start: python Plektativ_RGB_Mond.py --show
       python Plektativ_RGB_Mond.py --output ergebnisse --frames 8
Benötigt Python 3.10+, numpy, scipy, matplotlib. Keine Netzwerkverbindung.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import heapq
import json
from pathlib import Path
import random

import numpy as np


@dataclass(frozen=True)
class Plektativ:
    """Formale Summe b·+ + g·▼ + r·ω, mit ▼³=+.
    Addition erhält alle Terme; Multiplikation ist zyklische Faltung.
    Nicht die konkurrierende, nichtassoziative Stornierungsaddition.
    """
    b: int = 0
    g: int = 0
    r: int = 0

    def __post_init__(self):
        if any(not isinstance(x, int) or x < 0 for x in self.terms):
            raise ValueError("Nur nichtnegative ganze Gewichte")

    @property
    def terms(self):
        return self.b, self.g, self.r

    def __add__(self, other):
        return Plektativ(*(a+b for a,b in zip(self.terms, other.terms)))

    def __mul__(self, other):
        c = [0,0,0]
        for i,a in enumerate(self.terms):
            for j,b in enumerate(other.terms):
                c[(i+j)%3] += a*b
        return Plektativ(*c)

    @property
    def mask(self):
        return int(self.r>0) | (int(self.g>0)<<1) | (int(self.b>0)<<2)

    def __str__(self):
        return " ".join(f"{sign}{v}" for sign,v in zip(("+","▼","ω"), self.terms) if v) or "0"


B, G, R = Plektativ(1,0,0), Plektativ(0,1,0), Plektativ(0,0,1)
UNITS = (B,G,R)
SIGN = {"R": R, "G": G, "B": B}
MASK_NAMES = ("Blind", "Rot", "Grün", "Gelb (RG)", "Blau", "Magenta (RB)", "Cyan (GB)", "Weiß (RGB)")
COLORS = np.array([[.15,.18,.23],[1,.18,.19],[.12,.91,.26],[1,.85,.10],[.20,.49,1],[.96,.21,.97],[.12,.95,.97],[.98,.98,1]])


def cancellation(a, b):
    """Alternative Ein-Strahl-Addition aus der Diskussion, nur Test.
    (R+G)+B = B, R+(G+B) = R: nicht für Beobachterfusion geeignet.
    """
    ia, va = a
    ib, vb = b
    if va == 0: return b
    if vb == 0: return a
    if ia == ib: return ia,va+vb
    if va == vb: return 0,0
    return (ia,va-vb) if va>vb else (ib,vb-va)


def test_algebra():
    assert G*G==R and G*R==B and R*R==G
    assert (Plektativ(4,1,0)*G)==Plektativ(0,4,1)
    assert (R+G)+B==R+(G+B)==Plektativ(1,1,1)
    a,b,c=(0,1),(1,1),(2,1)
    assert cancellation(cancellation(a,b),c)!=cancellation(a,cancellation(b,c))
    for x in UNITS:
        for i in range(3):
            assert (x*UNITS[i])*UNITS[(-i)%3]==x
    for a in UNITS:
        for b in UNITS:
            for c in UNITS:
                assert a*(b+c)==a*b+a*c
                assert (a*b)*c==a*(b*c)


@dataclass(frozen=True)
class Sample:
    feature: str          # wiedererkennbares, eindeutiges Oberflächenmerkmal
    measurement: int      # künstlicher Intensitäts-/Merkmalswert, 0–100
    local_absorption: float


@dataclass(frozen=True)
class Packet:
    marker: str
    source: str
    coded_source: Plektativ
    rotation: int
    local_marker: float
    samples: tuple[Sample,...]
    neighbors: tuple[tuple[str,str],...]


def fuse(packets, marker_records):
    """Auswertestelle C: nur lokale Daten. KEIN Zugriff auf die 3D-Welt."""
    records = defaultdict(dict)
    links = defaultdict(set)
    done = {}
    confirmed = {}
    # Doppelmarker: lokale Markerspur und Quittung abgleichen, NICHT
    # Empfangszeiten gleichsetzen/umrechnen oder Laufzeiten herausrechnen.
    for m in marker_records:
        if not m["quittiert"]:
            continue
        for source,t in ((m["initiator"],m["R_lokal_gesetzt"]),
                         (m["partner"],m["partner_lokal_gesetzt"])):
            key=(m["marker"],source)
            if key in confirmed and confirmed[key]!=t:
                raise ValueError(f"Widersprüchliche Markerquittung: {key}")
            confirmed[key]=t
    for packet in packets:
        key = (packet.marker, packet.source)
        if confirmed.get(key)!=packet.local_marker:
            raise ValueError(f"Marker fehlt oder stimmt nicht überein: {key}")
        if key in done:
            if done[key] != packet:
                raise ValueError(f"Widersprüchliche Wiederholung: {key}")
            continue  # identische Wiederholung ist keine weitere Beobachtung
        done[key] = packet
        decoded = packet.coded_source * UNITS[(-packet.rotation)%3]
        if decoded != SIGN[packet.source]:
            raise ValueError("Ungültige Kanalzuordnung")
        for sample in packet.samples:
            records[packet.marker,sample.feature][packet.source] = (decoded,sample)
        for link in packet.neighbors:
            links[packet.marker,link].add(packet.source)

    result = {}
    for (marker, feature), readings in sorted(records.items()):
        evidence = Plektativ()
        for source in sorted(readings):
            evidence += readings[source][0]
        values = [sample.measurement for _,sample in readings.values()]
        votes = Counter(values)
        value, count = votes.most_common(1)[0]
        if len(values)==1:
            status = "Einzelbeobachtung"
        elif len(votes)==1:
            status = "Übereinstimmung"
        elif count > len(values)/2:
            status = "Mehrheit (Abweichung erkannt)"
        else:
            status = "Konflikt (unaufgelöst)"
            value = None
        result[marker,feature] = {"rgb_mask":evidence.mask, "plektativ":str(evidence),
                                 "wert":value, "status":status,
                                 "quellen":{s:{"wert":x.measurement,"absorption_lokal_s":x.local_absorption}
                                           for s,(_,x) in sorted(readings.items())}}
    graph = {key: tuple(sorted(sources)) for key,sources in sorted(links.items())}
    return result,graph


def simulated_world(n, arrangement):
    # 3D-Geometrie der TESTWELT, nicht des Fusionsalgorithmus.
    i = np.arange(n)
    z = 1 - 2*(i+.5)/n
    az = i*np.pi*(3-np.sqrt(5))
    radial = np.sqrt(1-z*z)
    points = np.column_stack((radial*np.cos(az), radial*np.sin(az), z))
    if arrangement=="dreibein":
        dirs = {"R": np.array([0,0,1.]), "G":np.array([0,1.,0]), "B":np.array([1.,0,0])}
    else: # 120° in einer Ebene, Vergleichsaufbau
        dirs = {s:np.array([np.cos(a),np.sin(a),0.]) for s,a in zip("RGB", np.arange(3)*2*np.pi/3)}
    orbit = 20.0  # Mondradien
    observers = {s:d*orbit for s,d in dirs.items()}
    visible = {s: points @ p > 1 for s,p in observers.items()}
    # Sensor liefert synthetisch lokale Nachbarschaften (keine Positionen).
    sim = points @ points.T
    nearest = np.argpartition(sim, -7, axis=1)[:,-7:]
    ids = tuple(f"F{j:05d}" for j in np.random.default_rng(42).permutation(n))
    edge_indices = sorted({tuple(sorted((j,int(k)))) for j,ks in enumerate(nearest) for k in ks if j!=k})
    edges = {s: tuple(tuple(sorted((ids[j],ids[k]))) for j,k in edge_indices if v[j] and v[k])
             for s,v in visible.items()}
    # Künstliche Intensitätskarte, kein Mondfoto, kein Beleuchtungsmodell.
    base = np.rint(50+25*np.sin(5*points[:,0])*np.cos(8*points[:,1])+12*points[:,2]).astype(int)
    return points,observers,visible,ids,edges,base


def simulate(n=2400, frames=8, false_rate=.08, seed=7, arrangement="dreibein"):
    points,observers,visible,ids,edges,base = simulated_world(n,arrangement)
    rnd = random.Random(seed)
    transport = random.Random(seed+1)
    # Nur die Testwelt kennt ihre Szenenzeit. C erhält keine globale Uhr.
    offsets = {s:0.0 for s in "RGB"}  # gemeinsamer Anfangszustand; danach frei laufende Uhren
    drift = {s:rnd.uniform(-2e-6,2e-6) for s in "RGB"}
    clock = lambda s,t: round(t*(1+drift[s])+offsets[s],9)
    radius_m = 1_737_400
    c_test = 299_792_458  # NUR Generator der Testsignallaufzeiten, kein Fit in C.
    delays = {s:np.linalg.norm(points-p,axis=1)*radius_m/c_test for s,p in observers.items()}
    queue, raw_packets, marker_records, truth = [], [], [], {}
    serial = 0
    for frame in range(frames):
        marker = f"M{frame:03d}"
        scene_t = frame*.65
        # Identifizierbares synthetisches Szenenereignis, dessen ID alle kennen;
        # Szenenzustand wird pro Frame gehalten. Kein Schluss auf Gleichzeitigkeit
        # aus einem empfangenen Netzwerkmarker.
        values = np.clip(base+((frame%5)-2)*3,0,100)
        truth[marker] = dict(zip(ids,map(int,values)))
        t_set = scene_t+float(delays["R"][visible["R"]].min())
        marks = {"R":clock("R",t_set)}
        for s in "GB":
            received = t_set+transport.uniform(.03,.35)
            ack = received+transport.uniform(.03,.35)
            marks[s] = clock(s,received)
            marker_records.append({"marker":marker,"initiator":"R","partner":s,
                                   "R_lokal_gesetzt":clock("R",t_set),
                                   "partner_lokal_gesetzt":marks[s],
                                   "R_lokal_quittung":clock("R",ack),"quittiert":True})
        for s in "RGB":
            samples = []
            for j in np.flatnonzero(visible[s]):
                value = int(values[j])
                if s=="G" and rnd.random()<false_rate:
                    value = (value+31)%101
                samples.append(Sample(ids[j],value,clock(s,scene_t+float(delays[s][j]))))
            rotation = transport.randrange(3)
            packet = Packet(marker,s,SIGN[s]*UNITS[rotation],rotation,marks[s],tuple(samples),edges[s])
            raw_packets.append(packet)
            # Übertragung erst nach lokaler Speicherung. Verspätung frei variabel.
            arrival = max(scene_t+float(delays[s][visible[s]].max()),
                          t_set+.35) + transport.uniform(.02,2.4)
            heapq.heappush(queue,(arrival,serial,packet)); serial+=1
    arrivals = []
    while queue:
        _,_,p=heapq.heappop(queue); arrivals.append(p)
    result,graph=fuse(arrivals,marker_records)
    assert fuse(raw_packets,marker_records)==(result,graph), "Fusionsresultat hängt von Paketlaufzeit ab"
    assert fuse(list(reversed(arrivals))+arrivals[:2],list(reversed(marker_records)))==(result,graph), "Sortierungs-/Duplikattest"
    try:
        fuse(arrivals, [])
    except ValueError:
        pass  # unquittierte Marker werden nicht als bestätigt zusammengeführt
    else:
        raise AssertionError("Fehlende Quittung nicht erkannt")
    stats=[]
    for frame in range(frames):
        marker=f"M{frame:03d}"
        masks=np.array([result.get((marker,f),{}).get("rgb_mask",0) for f in ids])
        statuses=Counter(r["status"] for (m,_),r in result.items() if m==marker)
        truth_check=Counter()
        for (m,f),r in result.items():
            if m==marker:
                truth_check["offen" if r["wert"] is None else "korrekt" if r["wert"]==truth[m][f] else "falsch"]+=1
        stats.append({"marker":marker,"masks":masks,"status":dict(statuses),"truth":dict(truth_check),
                      "edges":sum(m==marker for m,_ in graph)})
    return points,observers,ids,result,graph,stats,raw_packets,marker_records,arrivals


def draw(data,out,show=False):
    import matplotlib.pyplot as plt
    from matplotlib.widgets import Slider
    points,observers,ids,result,graph,stats,*_=data
    plt.style.use("dark_background")
    from scipy.spatial import ConvexHull
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    faces=ConvexHull(points).simplices
    fig=plt.figure(figsize=(14,7.6),facecolor="#101722")
    gs=fig.add_gridspec(2,3,width_ratios=[1,1,1.22],height_ratios=[1,.72],left=.025,right=.97,top=.81,bottom=.18,wspace=.25,hspace=.32)
    ax=fig.add_subplot(gs[:,0],projection="3d",facecolor="#101722")
    back=fig.add_subplot(gs[:,1],projection="3d",facecolor="#101722")
    ax2=fig.add_subplot(gs[0,2],facecolor="#101722")
    ax3=fig.add_subplot(gs[1,2],facecolor="#101722")
    fig.text(.05,.95,"PLEKTATIV × RGB",fontsize=25,weight="bold",color="#eff3ff")
    fig.text(.05,.903,"Drei lokale Beobachter · Markerbasierte Fusion · 3D-Testwelt",fontsize=12,color="#a4b1c9")
    fig.text(.05,.855,"B = +1",fontsize=11,color=COLORS[4],weight="bold")
    fig.text(.135,.855,"G = ▼1",fontsize=11,color=COLORS[2],weight="bold")
    fig.text(.225,.855,"R = ω1",fontsize=11,color=COLORS[1],weight="bold")
    def update(index):
        st=stats[int(index)]; masks=st["masks"]
        for a,elev,azim,title,show_sats in ((ax,24,40,"Vorderansicht",True),(back,-24,220,"Rückansicht",False)):
            a.clear(); a.set_axis_off();a.set_box_aspect((1,1,1),zoom=1.28); a.view_init(elev=elev,azim=azim)
            # Geschlossene Oberfläche statt transparenter Punktwolke.
            # Die Triangulation dient nur der Visualisierung der Testwelt.
            mesh=Poly3DCollection(points[faces],facecolors=COLORS[masks[faces[:,0]]],linewidths=0,edgecolors="none",antialiased=False)
            a.add_collection3d(mesh)
            if show_sats:
                for s,p in observers.items():
                    unit=p/np.linalg.norm(p);loc=unit*1.35
                    col=COLORS[SIGN[s].mask]
                    a.plot(*np.column_stack((unit,loc)),color=col,alpha=.85,lw=2,ls="--")
                    a.scatter(*loc,s=62,c=[col],depthshade=False,edgecolor="white",linewidth=.75)
            a.set(xlim=(-1.42,1.42),ylim=(-1.42,1.42),zlim=(-1.42,1.42))
            a.set_title(title,pad=1,fontsize=12)
        ax2.clear()
        counts=np.bincount(masks,minlength=8)
        k=[7,3,5,6,1,2,4,0]
        ax2.barh(np.arange(8),counts[k]*100/len(masks),color=COLORS[k],height=.62)
        ax2.set_yticks(np.arange(8),[MASK_NAMES[i] for i in k],fontsize=9)
        ax2.invert_yaxis();ax2.set_xlim(0,max(25,counts.max()*100/len(masks)*1.35))
        for y,i in enumerate(k):
            ax2.text(counts[i]*100/len(masks)+.5,y,f"{counts[i]*100/len(masks):.1f} %",va="center",fontsize=9)
        ax2.set_title("Schnitt- und Vereinigungsmengen",fontsize=12,loc="left")
        ax2.spines[['top','right','left']].set_visible(False)
        ax2.tick_params(axis="both",length=0,labelsize=9)
        ax2.set_xlabel("Anteil aller Merkmale (%)",fontsize=9)
        ax3.clear();ax3.axis("off")
        n=len(masks); cov=(masks!=0).sum(); overlap=sum(counts[i] for i in (3,5,6,7))
        ax3.text(0,.92,f"{cov/n*100:.1f} %",fontsize=26,weight="bold",color="#f5f8ff",transform=ax3.transAxes)
        ax3.text(0,.76,"Oberflächenabdeckung",fontsize=11,color="#a4b1c9",transform=ax3.transAxes)
        ax3.text(0,.55,f"{overlap/n*100:.1f} % mehrfach gesehen",fontsize=11,transform=ax3.transAxes)
        ax3.text(0,.42,f'{st["edges"]:,} rekonstruierte Nachbarschaften'.replace(",","."),fontsize=10,transform=ax3.transAxes)
        for i,(label,count) in enumerate(st["truth"].items()):
            ax3.text(0,.24-i*.13,f"{label.capitalize()}: {count}",fontsize=10,color="#a4b1c9",transform=ax3.transAxes)
        fig.suptitle(f'Marker {st["marker"]}',x=.31,y=.765,fontsize=11,color="#a4b1c9")
        fig.canvas.draw_idle()
    update(0)
    fig.text(.05,.074,"Farben = Informationsquellen, nicht Lichtfarbe. Grau = ungesehen. Geometrie nur in der Testwelt und Darstellung.",fontsize=10,color="#a4b1c9")
    if show and len(stats)>1:
        sax=fig.add_axes([.16,.115,.48,.025],facecolor="#29364b")
        slider=Slider(sax,"Marker",0,len(stats)-1,valinit=0,valstep=1)
        slider.on_changed(update)
    fig.savefig(out/"Plektativ_RGB_Mond.png",dpi=180,facecolor=fig.get_facecolor())
    if show: plt.show()
    plt.close(fig)


def write_results(data,out,arrangement,false_rate):
    points,observers,ids,result,graph,stats,packets,markers,arrivals=data
    summary=[]
    for st in stats:
        counts=np.bincount(st["masks"],minlength=8)
        summary.append({"marker":st["marker"],"oberflaechenmerkmale":len(ids),
                        "abdeckung_prozent":round(100*(1-counts[0]/len(ids)),3),
                        "mehrfach_prozent":round(100*sum(counts[i] for i in (3,5,6,7))/len(ids),3),
                        "farbanteile":{MASK_NAMES[i]:int(c) for i,c in enumerate(counts)},
                        "status":st["status"],"simulationsvergleich":st["truth"],
                        "nachbarschaften":st["edges"]})
    output={"aufbau":arrangement,"falschangaben_anteil_G":false_rate,
            "zuordnung": {"R":"ω","G":"▼","B":"+"},
            "tests":{"zyklus":"bestanden","umgekehrte_Ankunftsreihenfolge":"bestanden",
                     "identische_Duplikate":"bestanden", "fehlende_Markerquittung":"erkannt"},
            "paketankunft":[f"{p.marker}/{p.source}" for p in arrivals],
            "markerstatistiken":summary}
    (out/"Ergebnisse.json").write_text(json.dumps(output,ensure_ascii=False,indent=2),encoding="utf-8")
    (out/"Doppelmarker.json").write_text(json.dumps(markers,ensure_ascii=False,indent=2),encoding="utf-8")
    # Vollständige lokale Rohdaten; Auswertestelle erhält KEINE 3D-Koordinaten.
    with (out/"Lokale_Rohdaten.jsonl").open("w",encoding="utf-8") as f:
        for p in packets:
            d={"marker":p.marker,"satellit":p.source,"kanal_kodiert":str(p.coded_source),
               "rotation":p.rotation,"marker_lokal_s":p.local_marker,
               "messungen":[{"merkmal":s.feature,"wert":s.measurement,"absorption_lokal_s":s.local_absorption} for s in p.samples],
               "nachbarschaften":p.neighbors}
            f.write(json.dumps(d,ensure_ascii=False)+"\n")
    with (out/"Fusion.jsonl").open("w",encoding="utf-8") as f:
        for (marker,feature),record in result.items():
            f.write(json.dumps({"marker":marker,"merkmal":feature,**record},ensure_ascii=False)+"\n")
    with (out/"Nachbarschaften.jsonl").open("w",encoding="utf-8") as f:
        for (marker,edge),sources in graph.items():
            f.write(json.dumps({"marker":marker,"merkmale":edge,"quellen":sources},ensure_ascii=False)+"\n")
    print(json.dumps(output,ensure_ascii=False,indent=2))


def main():
    parser=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--points",type=int,default=2400)
    parser.add_argument("--frames",type=int,default=8)
    parser.add_argument("--false-rate",type=float,default=.08)
    parser.add_argument("--seed",type=int,default=7)
    parser.add_argument("--arrangement",choices=["dreibein","120grad"],default="dreibein")
    parser.add_argument("--output",type=Path,default=Path("ergebnisse"))
    parser.add_argument("--show",action="store_true",help="Interaktives 3D-Fenster / Frame-Schieberegler")
    args=parser.parse_args()
    if not (20<=args.points<=6000 and 1<=args.frames<=50 and 0<=args.false_rate<=1):
        parser.error("points 20–6000, frames 1–50, false-rate 0–1")
    test_algebra()
    args.output.mkdir(parents=True,exist_ok=True)
    data=simulate(args.points,args.frames,args.false_rate,args.seed,args.arrangement)
    write_results(data,args.output,args.arrangement,args.false_rate)
    if not args.show:
        import matplotlib
        matplotlib.use("Agg")
    draw(data,args.output,args.show)

if __name__=="__main__":
    main()
