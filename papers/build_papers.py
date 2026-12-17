# -*- coding: utf-8 -*-
"""Build both working-paper PDFs from the reproducible project data.
Concept: Destiny Rai-Ko Pulvermacher; AI-assisted manuscript preparation.
PORL v1.0; see ../LICENSE. Run from repository: python papers/build_papers.py
Requires reportlab and DejaVu Sans/Serif fonts.
"""
from pathlib import Path
import json
from io import BytesIO
from PIL import Image as PILImage
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, KeepTogether
from reportlab.graphics.shapes import Drawing, Rect, String, Line

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'papers'
FONT=Path('/usr/share/fonts/truetype/dejavu')
for name,file in [('Sans','DejaVuSans.ttf'),('SansB','DejaVuSans-Bold.ttf'),('Serif','DejaVuSerif.ttf'),('SerifB','DejaVuSerif-Bold.ttf'),('Mono','DejaVuSansMono.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONT/file)))
pdfmetrics.registerFontFamily('Sans',normal='Sans',bold='SansB',italic='Sans',boldItalic='SansB')
pdfmetrics.registerFontFamily('Serif',normal='Serif',bold='SerifB',italic='Serif',boldItalic='SerifB')
DARK=colors.HexColor('#17263b'); MUTED=colors.HexColor('#526077'); TEAL=colors.HexColor('#226b79')
BORDER=colors.HexColor('#d6dfe8'); PALE=colors.HexColor('#f2f6fa')
C=[colors.HexColor(h) for h in ['#b2bac5','#d84248','#29a657','#e9c233','#3478d5','#bb4ab8','#13a8bb','#ffffff']]
W,H=A4; M=49; CW=W-2*M
ST={
 'eyebrow':ParagraphStyle('eyebrow',fontName='SansB',fontSize=9,leading=13,textColor=TEAL,spaceAfter=12),
 'title':ParagraphStyle('title',fontName='SansB',fontSize=28,leading=34,textColor=DARK,spaceAfter=10),
 'subtitle':ParagraphStyle('subtitle',fontName='Sans',fontSize=14,leading=20,textColor=MUTED,spaceAfter=18),
 'h1':ParagraphStyle('h1',fontName='SansB',fontSize=19,leading=24,textColor=DARK,spaceAfter=14),
 'h2':ParagraphStyle('h2',fontName='SansB',fontSize=11.4,leading=15,textColor=TEAL,spaceBefore=10,spaceAfter=5),
 'body':ParagraphStyle('body',fontName='Serif',fontSize=10.4,leading=15.0,textColor=DARK,spaceAfter=8),
 'small':ParagraphStyle('small',fontName='Sans',fontSize=8.8,leading=12.4,textColor=MUTED,spaceAfter=7),
 'caption':ParagraphStyle('caption',fontName='Sans',fontSize=8.5,leading=11.8,textColor=MUTED,spaceBefore=6,spaceAfter=9),
 'table':ParagraphStyle('table',fontName='Sans',fontSize=8.7,leading=12.4,textColor=DARK),
 'thead':ParagraphStyle('thead',fontName='SansB',fontSize=8.7,leading=12.4,textColor=colors.white),
 'bullet':ParagraphStyle('bullet',fontName='Serif',fontSize=10.2,leading=14.5,textColor=DARK,leftIndent=13,firstLineIndent=-10,spaceAfter=6),
 'ref':ParagraphStyle('ref',fontName='Sans',fontSize=9.0,leading=12.5,textColor=DARK,spaceAfter=9,leftIndent=22,firstLineIndent=-22),
 'mono':ParagraphStyle('mono',fontName='Mono',fontSize=8.0,leading=12.5,textColor=DARK,spaceAfter=6),
 'abstract':ParagraphStyle('abstract',fontName='Serif',fontSize=10.9,leading=15.8,textColor=DARK,spaceAfter=10)
}

data={k:json.loads((ROOT/'results'/k/'Ergebnisse.json').read_text()) for k in ('dreibein','120grad')}
p0={k:v['markerstatistiken'][0] for k,v in data.items()}
REPO='https://github.com/RaikoPulvermacher/Plectative-RGB-Spatial-Reconstruction'
LOCAL='https://github.com/RaikoPulvermacher/Lokale-Struktur-Raum-Gravitation-Zeit-Materie'
TDR='https://doi.org/10.5281/zenodo.18727529'
TENSOR_SIM='https://doi.org/10.5281/zenodo.18301082'
PORL='https://doi.org/10.5281/zenodo.18757232'
PIN=REPO+'/tree/11af37cf9076c53a110e00e0b63ea017f58ba015'
def link(url,label=None):
    return '<link href="'+escape(url)+'" color="#226b79">'+escape(label or url)+'</link>'
def P(txt,style='body'): return Paragraph(txt,ST[style])
def tbl(rows,widths=None,header=True):
    vals=[[P(str(c),'thead' if header and i==0 else 'table') for c in r] for i,r in enumerate(rows)]
    t=Table(vals,colWidths=widths or [CW/len(rows[0])]*len(rows[0]),hAlign='LEFT',repeatRows=1 if header else 0)
    cmds=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),
          ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,-1),.35,BORDER)]
    if header: cmds += [('BACKGROUND',(0,0),(-1,0),DARK),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,PALE])]
    t.setStyle(TableStyle(cmds)); return t
def box(txt):
    t=Table([[P(txt,'body')]],colWidths=[CW],hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PALE),('BOX',(0,0),(-1,-1),.5,BORDER),('LINEBEFORE',(0,0),(0,0),3,TEAL),('LEFTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),12),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
    return t
def img(path,maxw,maxh):
    buf=BytesIO()
    with PILImage.open(path) as original:
        original.convert('RGB').save(buf,format='JPEG',quality=94,subsampling=0,optimize=True)
    buf.seek(0)
    im=Image(buf); scale=min(maxw/im.imageWidth,maxh/im.imageHeight); im.drawWidth=im.imageWidth*scale; im.drawHeight=im.imageHeight*scale; im.hAlign='CENTER'; return im
def fmt(x,de,d=2): return f'{x:,.{d}f}'.replace(',','X').replace('.',',').replace('X','.') if de else f'{x:,.{d}f}'
def num(x,de): return fmt(x,de,0)
def chart(de):
    d=Drawing(CW,138); left=100; total=CW-left-6
    labels=['Dreibein','120°-Anordnung'] if de else ['Three-axis','120° arrangement']
    keys=['Blind','Rot','Grün','Gelb (RG)','Blau','Magenta (RB)','Cyan (GB)','Weiß (RGB)']
    for row,k in enumerate(['dreibein','120grad']):
        y=90-row*43
        d.add(String(0,y+7,labels[row],fontName='SansB',fontSize=9,fillColor=DARK))
        x=left
        for i,key in enumerate(keys):
            n=p0[k]['farbanteile'][key]
            w=total*n/2400
            if w:
                d.add(Rect(x,y,w,24,fillColor=C[i],strokeColor=colors.HexColor('#64748b') if i==7 else None,strokeWidth=.5))
                if w>30: d.add(String(x+w/2,y+8,str(n),fontName='SansB',fontSize=8,textAnchor='middle',fillColor=DARK if i in (0,3,6,7) else colors.white))
            x+=w
    for i in range(0,101,25):
        x=left+total*i/100; d.add(Line(x,33,x,39,strokeColor=MUTED,strokeWidth=.55)); d.add(String(x,21,str(i)+'%',fontName='Sans',fontSize=8,textAnchor='middle',fillColor=MUTED))
    d.add(String(left,5,('Anteil aller 2.400 Merkmale' if de else 'Proportion of all 2,400 features'),fontName='Sans',fontSize=8,fillColor=MUTED))
    return d

def chain(de):
    d=Drawing(CW,108)
    labels=[('Testwelt','bekannte Geometrie'),('R / G / B','lokale Daten'),('Marker','Quittung'),('Fusion C','Quellen + Graph')] if de else [('Test world','known geometry'),('R / G / B','local data'),('Markers','acknowledgement'),('Fusion C','sources + graph')]
    gap=13; bw=(CW-3*gap)/4
    for i,(a,b) in enumerate(labels):
        x=i*(bw+gap); y=28
        d.add(Rect(x,y,bw,56,fillColor=PALE if i!=3 else colors.HexColor('#dceef0'),strokeColor=BORDER,strokeWidth=.8,rx=4,ry=4))
        d.add(String(x+bw/2,y+33,a,fontName='SansB',fontSize=9,textAnchor='middle',fillColor=DARK))
        d.add(String(x+bw/2,y+17,b,fontName='Sans',fontSize=7.6,textAnchor='middle',fillColor=MUTED))
        if i<3:
            d.add(Line(x+bw+2,y+28,x+bw+gap-2,y+28,strokeColor=TEAL,strokeWidth=1.2))
            d.add(Line(x+bw+gap-6,y+32,x+bw+gap-2,y+28,strokeColor=TEAL,strokeWidth=1.2))
            d.add(Line(x+bw+gap-6,y+24,x+bw+gap-2,y+28,strokeColor=TEAL,strokeWidth=1.2))
    d.add(String(CW/2,10,('Keine globalen XYZ-Koordinaten als Eingabe für C' if de else 'No global XYZ coordinates supplied to C'),fontName='SansB',fontSize=9,textAnchor='middle',fillColor=TEAL))
    return d

def references(de):
    return [
      ('Pulvermacher, R. (2026). <b>Tensor der Realitäten (TdR): Fundament der Natur – Eine Bottom-Up-Beschreibung der Realität.</b> v1.04. Working Paper, Zenodo. '+link(TDR,'DOI 10.5281/zenodo.18727529')+'. '+link('https://github.com/RaikoPulvermacher/Tensor-Realit-ten','GitHub'),),
      ('Pulvermacher, R. (2026). <b>Tensor-Sim v1.17.1.</b> '+('Forschungssoftware' if de else 'Research software')+', Zenodo, 19.01.2026. '+link(TENSOR_SIM,'DOI 10.5281/zenodo.18301082')+'.',),
      ('Pulvermacher, D. R.-K. (2026). <b>Lokale Struktur von Raum, Gravitation, Zeit und Materie.</b> '+('Erweiterte Gesamtausgabe, 16.12.2026, S. 12–14, 23, 31–32, 41–48. Referenziertes Forschungsmanuskript; keine separate DOI vergeben.' if de else 'Extended compilation, 16 December 2026, pp. 12–14, 23, 31–32, 41–48. Referenced research manuscript; no separate DOI assigned.')+' '+link(LOCAL,'GitHub repository')+'.',),
      ('MathBeast (2026). '+('Social-Media-Screenshot, von der Urheberin am 17.12.2026 im Forschungsdialog bereitgestellt. Rechenregel ▼ · ▼ = ω. Originalbild nicht erneut veröffentlicht; genaue Beitrags-URL nicht verifiziert.' if de else 'Social-media screenshot supplied by the author in the research dialogue, 17 December 2026. Rule ▼ · ▼ = ω. Original image not republished; exact post URL not verified.'),),
      ('Pearson, D. (2026). <b>Pleccative Python library.</b> '+link('https://pleccative.davep.dev/','Documentation')+'.',),
      ('Vorpish Lexicon (2026). <b>Pleccative numbers.</b> '+link('https://vorpish.com/learn/pleccative-numbers','Online description')+'.',),
      ('Pleccative community (2026). <b>Agreed stipulations.</b> '+link('https://www.shovel.one/u/pleccative/w/pleccative/agreed-stipulations','Community wiki')+'.',),
      ('Moorhouse, E. <b>Cyclotomic Fields with Applications.</b> Group Rings, '+('Vorlesungsunterlagen' if de else 'lecture notes')+'. '+link('https://ericmoorhouse.org/handouts/cyclotomic_fields.pdf','PDF')+'.',),
      ('Laflaquière, A., O’Regan, J. K., Gas, B., Terekhov, A. (2018). <b>Discovering space — Grounding spatial topology and metric regularity in a naive agent’s sensorimotor experience.</b> Neural Networks 105, 371–392. '+link('https://doi.org/10.1016/j.neunet.2018.06.001','DOI 10.1016/j.neunet.2018.06.001')+'.',),
      ('Laflaquière, A., Garcia Ortiz, M. (2019). <b>Unsupervised Emergence of Egocentric Spatial Structure from Sensorimotor Prediction.</b> NeurIPS 32. '+link('https://proceedings.neurips.cc/paper/2019/hash/0dd1bc593a91620daecf7723d2235624-Abstract.html','Proceedings')+'.',),
      ('Laflaquière, A. (2020). <b>Emergence of Spatial Coordinates via Exploration.</b> Preprint. '+link('https://arxiv.org/abs/2010.15469','arXiv:2010.15469')+'.',),
      ('de Silva, V., Ghrist, R. (2006). <b>Coordinate-free Coverage in Sensor Networks with Controlled Boundaries via Homology.</b> International Journal of Robotics Research 25(12). '+link('https://doi.org/10.1177/0278364906072252','DOI 10.1177/0278364906072252')+'.',),
      ('de Silva, V., Ghrist, R. (2007). <b>Coverage in sensor networks via persistent homology.</b> Algebraic &amp; Geometric Topology 7, 339–358. '+link('https://doi.org/10.2140/agt.2007.7.339','DOI 10.2140/agt.2007.7.339')+'.',),
      ('Robinson, M. (2017). <b>Sheaves are the canonical data structure for sensor integration.</b> Information Fusion 36, 208–224. '+link('https://doi.org/10.1016/j.inffus.2016.12.002','DOI 10.1016/j.inffus.2016.12.002')+'.',),
      ('Green, T. J., Karvounarakis, G., Tannen, V. (2007). <b>Provenance Semirings.</b> PODS 2007. '+link('https://www.cs.ucdavis.edu/~green/papers/pods07.pdf','Original paper')+'.',),
      ('MIT. <b>Foundations of Computer Vision: Multiview Geometry and Structure from Motion.</b> '+link('https://visionbook.mit.edu/multiview.html','Chapter 44')+'.',),
      ('Lamport, L. (1978). <b>Time, Clocks, and the Ordering of Events in a Distributed System.</b> Communications of the ACM 21(7), 558–565. '+link('https://lamport.org/pubs/time-clocks.pdf','Original paper')+'.',),
      ('Lamport, L., Shostak, R., Pease, M. (1982). <b>The Byzantine Generals Problem.</b> ACM TOPLAS 4(3), 382–401. '+link('https://www.sri.com/publication/information-computer-science-pubs/the-byzantine-generals-problem/','SRI')+'.',),
      ('Pulvermacher, D. R.-K. (2026). <b>Plectative RGB Spatial Reconstruction v0.1.0.</b> '+('Quellcode und synthetische Versuchsdaten, 17.12.2026.' if de else 'Source code and synthetic experimental data, 17 December 2026.')+' '+link(PIN,'GitHub, commit 11af37c')+'.',),
      ('Pulvermacher, R. (2026). <b>Pulvermacher Open Research License (PORL) v1.0.</b> '+link(PORL,'DOI 10.5281/zenodo.18757232')+'. '+link('https://github.com/RaikoPulvermacher/PORL','Official repository')+'.',)
    ]

def build(de):
    lang='DE' if de else 'EN'; story=[]
    def add(txt,st='body'): story.append(P(txt,st))
    def h(txt): add(txt,'h1')
    def sub(txt): add(txt,'h2')
    def b(txt): add('• '+txt,'bullet')
    def gap(n=8): story.append(Spacer(1,n))
    def page(): story.append(PageBreak())
    def t(rows,widths=None): story.append(tbl(rows,widths));gap(8)
    def caption(txt): add(txt,'caption')
    def pick(a,b): return a if de else b
    title=pick('Plektative RGB-Informationsfusion','Plectative RGB Information Fusion')
    subtitle=pick('Koordinatenfreie Verknüpfung lokaler Beobachtungen und Ereignismarker zur Untersuchung räumlicher Repräsentationen','Coordinate-free integration of local observations and event markers for investigating spatial representations')
    add('WORKING PAPER / PREPRINT  ·  v0.1.0  ·  '+lang,'eyebrow')
    add(title,'title');add(subtitle,'subtitle')
    add('<b>Destiny Rai-Ko Pulvermacher</b><br/>'+link('https://orcid.org/0009-0003-9431-1001','ORCID 0009-0003-9431-1001')+'<br/>'+pick('Bürgerforschung · 17. Dezember 2026','Independent citizen research · 17 December 2026'),'body')
    add(pick('Abgeleitete Arbeit im Forschungsprogramm Tensor der Realitäten (TdR) [1–3].','A derivative work in the Tensor of Realities (TdR) research programme [1–3].'),'small')
    gap(8)
    sub(pick('Zusammenfassung (Abstract)','Abstract'))
    add(pick(
      'Ausgehend von der Bottom-up-Strukturbetrachtung des Tensor der Realitäten (TdR) und einem lokalen Doppelmarker-Verfahren wird ein dreikanaliger Ansatz zur Informationsfusion untersucht. Die plektative zyklische Multiplikation verknüpft drei symbolische Beobachterterme; eine erhaltende Addition bildet RGB-Quellenkombinationen ab. Die Auswertestelle setzt keine globalen XYZ-Koordinaten voraus, sondern verarbeitet lokale Merkmalskennungen, Messwerte, Nachbarschaften und quittierte Ereignismarker. In zwei synthetischen Mond-Beobachtungsanordnungen mit je 2.400 Oberflächenmerkmalen beträgt die Abdeckung 85,417 % (Dreibein) bzw. 99,75 % (120°); die Dreifachabdeckung beträgt 255 bzw. 0 Merkmale. Die Fusion bleibt gegenüber veränderter Ankunftsreihenfolge und identischen Duplikaten invariant. Ein simulierter fehlerhafter Beobachter erlaubt den Vergleich von Übereinstimmung, Mehrheit und unaufgelöstem Konflikt. Das Ergebnis ist ein reproduzierbarer topologischer Informationsprototyp, noch keine metrische Raumrekonstruktion oder trainierte KI. Die Gravitationsthese der physikalischen Ausgangsarbeit wird nicht überprüft. [18–19]',
      'Building on the bottom-up structural perspective of the Tensor of Realities (TdR) and a local double-marker protocol, this study investigates a three-channel information-fusion approach. Plectative cyclic multiplication relates three symbolic observer terms; a preserving addition encodes RGB source combinations. The fusion station receives no global XYZ coordinates: it processes local feature identifiers, measurements, adjacency relations and acknowledged event markers. In two synthetic lunar configurations with 2,400 surface features each, coverage is 85.417% (three-axis) and 99.75% (120°), respectively; triple coverage comprises 255 and zero features. Fusion is invariant to packet arrival order and identical duplicates. A simulated faulty observer enables comparison of agreement, majority and unresolved conflict. The outcome is a reproducible topological information prototype, not yet metric spatial reconstruction or a trained AI. The gravitational hypothesis of the preceding physical study is not tested. [18–19]'),'abstract')
    sub(pick('Schlüsselwörter','Keywords'))
    add(pick('Plektative Zahlen; RGB; Tensor der Realitäten; Sensordatenfusion; lokale Beobachtung; Ereignismarker; Topologie; künstliche Intelligenz.','Plectative numbers; RGB; Tensor of Realities; sensor fusion; local observation; event markers; topology; artificial intelligence.'),'small')
    gap(4);story.append(box(pick('<b>Publikationsstatus:</b> Nicht begutachtetes Working Paper. Version 0.1.0. Quellcode, Daten und Entstehungsprotokoll sind öffentlich verfügbar. Keine DOI für dieses Manuskript vergeben.','<b>Publication status:</b> Non-peer-reviewed working paper. Version 0.1.0. Source code, data and development history are publicly available. No DOI assigned to this manuscript.')))
    gap(8);add(link(REPO,'GitHub: Plectative-RGB-Spatial-Reconstruction')+'  ·  '+link(PORL,'PORL v1.0 [20]'),'small')
    page()
    h(pick('Vorwort und Forschungsprogramm','Preface and research programme'))
    add(pick(
      'Dieses Working Paper dokumentiert die am 17. Dezember 2026 entwickelte Verbindung von plektativen Zahlen, RGB-Informationsräumen und dem lokalen Marker-Verfahren. Ausgangspunkt ist nicht ein aus der Mathematik abgeleitetes physikalisches Weltbild, sondern das bereits entwickelte Forschungsprogramm des Tensor der Realitäten (TdR) [1]. Die Arbeit untersucht eine mögliche mathematische und informatische Umsetzung dieses Bottom-up-Denkens.',
      'This working paper documents the combination developed on 17 December 2026 of plectative numbers, RGB information domains and the local marker protocol. Its starting point is not a physical worldview derived from mathematics, but the previously developed Tensor of Realities (TdR) research programme [1]. The study investigates a possible mathematical and computational implementation of this bottom-up perspective.'))
    add(pick(
      'Die konzeptionelle Entwicklung erfolgte in einem Forschungsdialog zwischen der Urheberin und ChatGPT. Die Urheberin formulierte die Beobachter-, Mond-, RGB- und Markeridee. ChatGPT recherchierte die Rechenregeln, implementierte den Prototyp, führte die Simulation durch, erstellte Visualisierungen und unterstützte die wissenschaftliche Einordnung und Manuskripterstellung. Die gewählte formale Addition sowie reversible Kanalumcodierung sind dokumentierte technische Entscheidungen. Die Autorenschaft der Forschungsarbeit liegt bei Destiny Rai-Ko Pulvermacher.',
      'The conceptual development took place in a research dialogue between the author and ChatGPT. The author formulated the observer, lunar, RGB and marker concepts. ChatGPT researched the arithmetic rules, implemented and ran the prototype, produced visualizations, and assisted with literature comparison and manuscript preparation. The chosen preserving addition and reversible channel encoding are documented technical decisions. Authorship of the research rests with Destiny Rai-Ko Pulvermacher.'))
    sub(pick('Inhaltsverzeichnis','Contents'))
    sections=pick([
     ('Zusammenfassung / Abstract','1'),('Vorwort und Forschungsprogramm','2'),('1. TdR und physikalische Ausgangsstruktur','3'),('2. Entstehungsgeschichte','4'),('3. Plektative Algebra und RGB','5'),('4. Versuchsaufbau und Doppelmarker','6'),('5. Ergebnisse: Beobachtungsabdeckung','7'),('6. Ergebnisse: Konsistenz und Fehler','8'),('7. Diskussion und Forschungsprogramm','9'),('8. Reproduzierbarkeit und Lizenz','10'),('Literatur und Quellen','11–12')],
     [('Abstract','1'),('Preface and research programme','2'),('1. TdR and physical foundations','3'),('2. Development history','4'),('3. Plectative algebra and RGB','5'),('4. Experimental setup and double markers','6'),('5. Results: observation coverage','7'),('6. Results: consistency and errors','8'),('7. Discussion and research programme','9'),('8. Reproducibility and licence','10'),('References and sources','11–12')])
    t([[pick('Abschnitt','Section'),pick('Seite','Page')]]+[[a,b] for a,b in sections],[CW-60,60])
    page()
    h(pick('1. TdR und physikalische Ausgangsstruktur','1. TdR and physical foundations'))
    sub(pick('1.1 Tensor der Realitäten als konzeptionelle Basis','1.1 Tensor of Realities as the conceptual foundation'))
    add(pick(
      'Das übergeordnete Working Paper <b>Tensor der Realitäten (TdR)</b> [1] beschreibt Naturzusammenhänge in einer Bottom-up-Perspektive. Es behandelt Energie, Tunneleffekt und Information (E–T–I) sowie Zeit, Gravitation und Materie (Z–G–M) als miteinander verbundene Bestandteile einer Gesamtstruktur. Die dort formulierte Sicht ist konzeptionell; sie wird hier weder als experimentell verifiziertes Gravitationsgesetz noch als mathematisch vollständig definierter Tensor vorausgesetzt.',
      'The overarching working paper <b>Tensor of Realities (TdR)</b> [1] describes natural relations from a bottom-up perspective. It treats energy, tunnelling and information (E–T–I), together with time, gravitation and matter (Z–G–M), as interrelated components of a whole. That perspective is conceptual; it is not assumed here to be an experimentally verified gravitational law or a completely defined mathematical tensor.'))
    add(pick(
      'Tensor-Sim v1.17.1 [2] gehört zum selben Forschungsprogramm und wird als separates Forschungswerkzeug referenziert. Der hier dokumentierte Python-Prototyp verwendet jedoch eine eigenständige Implementierung; Code aus Tensor-Sim wurde nicht übernommen. Die Herkunft der Konzeption und die konkrete technische Umsetzung sind damit getrennt nachvollziehbar.',
      'Tensor-Sim v1.17.1 [2] belongs to the same research programme and is referenced as a separate research tool. The Python prototype documented here is an independent implementation; no Tensor-Sim code was reused. The origin of the conceptual framework and its present technical implementation can therefore be distinguished.'))
    sub(pick('1.2 Lokale physikalische Messkette','1.2 Local physical measurement chain'))
    add(pick(
      'Die Forschungsarbeit <b>Lokale Struktur von Raum, Gravitation, Zeit und Materie</b> [3] entwickelt aus dieser Grundauffassung ein lokales Messverfahren. Sie trennt die Bildung des elektromagnetischen Impulses, seine Ausbreitung und seine Absorption. Messwerte werden am lokalen System erfasst, gespeichert, mit Ereignismarkern versehen und erst anschließend verglichen. Die lokale Arbeit wird hier über ihr GitHub-Repository referenziert, nicht über eine fremde oder der PORL zugeordnete DOI.',
      'The research manuscript <b>Local Structure of Space, Gravitation, Time and Matter</b> [3] develops a local measurement procedure from this premise. It separates electromagnetic impulse formation, propagation and absorption. Measurements are collected and stored locally, tagged with event markers and compared afterwards. The local manuscript is referenced by its GitHub repository, not by an unrelated DOI or the PORL DOI.'))
    add(pick(
      'Das Mondmodell überträgt diese methodische Reihenfolge auf verteilte Beobachtungssysteme. Das primäre Untersuchungsobjekt ist zunächst die verfügbare Information. Ein Beobachtungsmerkmal ist nicht dasselbe wie die physikalische Gestalt desjenigen Objekts, von dem es stammt. Ebenso sind die erfasste Ereigniskennung, lokale Absorptionszeit und spätere Datenankunft unterschiedliche Größen.',
      'The lunar model transfers this methodological order to distributed observation systems. The primary object of investigation is initially the available information. An observation feature is not identical to the physical shape of the object from which it originates. Likewise, an event identifier, local absorption time and subsequent packet arrival are distinct quantities.'))
    sub(pick('1.3 Forschungsfrage','1.3 Research question'))
    story.append(box(pick('Kann ein künstliches System aus lokal gewonnenen, markierten Informationen, Überlappungen und überprüfbaren Beziehungen eine räumliche Repräsentation entwickeln, ohne für die Auswertung eine globale metrische Geometrie vorzugeben?','Can an artificial system develop a spatial representation from locally acquired, marked information, overlaps and verifiable relationships without providing a global metric geometry to the fusion stage?')))
    gap();add(pick('Der vorliegende Prototyp prüft einen vorbereitenden Teil dieser Frage: Herkunft, Abdeckung und Nachbarschaft werden ohne globale Koordinaten in der Fusion ermittelt. Eigenständiges metrisches Lernen bleibt das nächste Experiment.','The present prototype tests a preparatory part of this question: provenance, coverage and adjacency are assembled without global coordinates in the fusion stage. Autonomous metric learning remains the next experiment.'))
    page()
    h(pick('2. Entstehungsgeschichte','2. Development history'))
    add(pick('Die Chronologie wurde aus dem Forschungsdialog vom 17. Dezember 2026 rekonstruiert. Sie ist kein vollständiges Transkript und enthält keine erfundenen Zeitstempel. Das vollständige Entstehungsprotokoll liegt im Projektarchiv [19].','The chronology is reconstructed from the research dialogue of 17 December 2026. It is not a full transcript and contains no invented timestamps. The complete development record is in the project archive [19].'))
    hist=pick(
      [('Plektatives Zahlenbild','Der Screenshot von MathBeast [4] mit +, ▼, ω löst die Frage nach drei elementaren Zahlenrichtungen aus.'),('Inselmodell','Die Urheberin trennt beabsichtigten Empfänger, Wellenausbreitung und weitere Beobachter; unterschiedliche Höhen führen zur gesonderten Gravitationsthese [3].'),('Mond','Lokale Sichtbereiche, blockierte direkte Sicht und Überschneidungen liefern die Idee der Informationsrekonstruktion.'),('RGB und Prüfbarkeit','Rot, Grün, Blau stehen für Quellen. Überlagerungen und mögliche falsche Meldungen führen zum Mehrfachabgleich.'),('Satelliten und Marker','Drei vernetzte Beobachter nutzen die bereits entwickelte Doppelmarker-Methode [3].'),('Python und Vergleich','Die Rechenregeln werden recherchiert, ein Prototyp ausgeführt und danach verwandte wissenschaftliche Arbeiten gesucht [5–19].')],
      [('Plectative number image','The MathBeast screenshot [4] with +, ▼ and ω triggers the question of three elementary number directions.'),('Island model','The author separates intended recipient, wave propagation and other observers; different heights introduce a separate gravity hypothesis [3].'),('Moon','Local fields of view, blocked direct visibility and overlaps motivate reconstruction of information.'),('RGB and verifiability','Red, green and blue represent sources. Overlaps and potentially false reports lead to cross-checking.'),('Satellites and markers','Three networked observers apply the author’s previously developed double-marker method [3].'),('Python and comparison','Arithmetic rules are researched, a prototype is run, and subsequently related scientific studies are searched [5–19].')])
    t([[pick('Schritt','Step'),pick('Beitrag','Contribution')]]+[[x,y] for x,y in hist],[124,CW-124])
    story.append(img(ROOT/'visualizations'/'Plektative_RGB_Raumdarstellung.png',CW,248))
    caption(pick('Abb. 1. Ursprüngliche KI-gestützte Konzeptillustration aus dem Forschungsdialog. Die farbigen Räume zeigen die angestrebte Beobachterstruktur; die Grafik ist keine berechnete Abdeckung. [19]','Fig. 1. Original AI-assisted conceptual illustration from the research dialogue (German labels retained). The coloured domains illustrate the intended observer structure, not calculated coverage. [19]'))
    page()
    h(pick('3. Plektative Algebra und RGB','3. Plectative algebra and RGB'))
    add(pick('Aus dem bereitgestellten Bild [4] wird die Rechenregel ▼ · ▼ = ω übernommen. Da unterschiedliche pleccative Vorschläge existieren [5–7], wird die folgende zyklische Vervollständigung ausdrücklich als Modellentscheidung verwendet.','The supplied image [4] provides the rule ▼ · ▼ = ω. Because different pleccative proposals exist [5–7], the following cyclic completion is explicitly adopted as a modelling decision.'))
    story.append(box('<b>B = 1 (+), G = p (▼), R = p² (ω); p³ = 1</b><br/>(4B + G) · G = 4G + R'))
    gap(8)
    t([['×','B (+)','G (▼)','R (ω)'],['B (+)','B','G','R'],['G (▼)','G','R','B'],['R (ω)','R','B','G']],[CW/4]*4)
    sub(pick('3.1 Erhaltende Addition und zyklische Faltung','3.1 Preserving addition and cyclic convolution'))
    add(pick(
      'Ein formaler Kanalterm ist a = bB + gG + rR mit b, g, r ∈ ℕ₀. Die Addition addiert Koeffizienten komponentenweise. Die Multiplikation bildet eine zyklische Faltung der Koeffizienten mit Indexsumme modulo 3. Diese Struktur entspricht dem Gruppenhalbring ℕ₀[C₃] einer zyklischen Dreiergruppe und ist mit etablierten Gruppenalgebren verwandt [8]. Insbesondere gilt B + G + R ≠ 0; deshalb bleiben alle drei Quellen erhalten.',
      'A formal channel term is a = bB + gG + rR with b, g, r ∈ ℕ₀. Addition combines coefficients componentwise. Multiplication is cyclic convolution of coefficients with index sum modulo 3. The structure corresponds to the group semiring ℕ₀[C₃] of the cyclic group of order three and is related to established group algebras [8]. In particular, B + G + R ≠ 0, so all three sources are preserved.'))
    add(pick(
      'Die alternative Stornierungsaddition unterschiedlicher Strahlen ist bei manchen pleccative Vorschlägen nicht assoziativ [6–7]. Sie würde die Zusammenführung von drei Quellen von der Reihenfolge abhängig machen. Deshalb wird sie hier nur als Gegenbeispiel getestet, nicht zur Fusion eingesetzt.',
      'The alternative cancellation addition of different rays is non-associative in some pleccative proposals [6–7]. It would render three-source fusion order-dependent. It is therefore tested only as a counterexample, not used for fusion.'))
    sub(pick('3.2 Informationsherkunft statt Raumkoordinate','3.2 Information provenance, not spatial coordinates'))
    t([[pick('Quellenzustand','Source state'),pick('RGB-Zuordnung','RGB assignment'),pick('Bedeutung','Meaning')],
       ['R / G / B',pick('Rot / Grün / Blau','Red / green / blue'),pick('Eine Quelle','One source')],
       ['R+G / R+B / G+B',pick('Gelb / Magenta / Cyan','Yellow / magenta / cyan'),pick('Zwei Quellen','Two sources')],
       ['R+G+B',pick('Weiß','White'),pick('Drei Quellen','Three sources')],
       ['0',pick('Grau','Grey'),pick('Nicht beobachtet','Not observed')]], [132,170,CW-302])
    add(pick('Die Multiplikation dient im Code der reversiblen Kanalumcodierung; sie ist keine physikalische Drehung. RGB beschreibt Quellenzugehörigkeit, nicht Lichtfrequenz. Drei formal unabhängige Komponenten beweisen keine drei physikalischen Raumdimensionen. Der Informationsgehalt ist gegenüber einem einfachen Quellenmasken-Verfahren noch zu vergleichen. [15, 19]','Multiplication serves as reversible channel encoding in the code; it is not a physical rotation. RGB indicates source provenance, not light frequency. Three formally independent components do not establish three physical spatial dimensions. Information content still needs to be compared with a simple source-mask procedure. [15, 19]'))
    page()
    h(pick('4. Versuchsaufbau und Doppelmarker','4. Experimental setup and double markers'))
    add(pick('Die geometrische Testwelt erzeugt synthetische Daten für einen kugelförmigen Mond. Der Testgenerator kennt die Positionen, die Auswertestelle C nicht. Verwendet werden 2.400 näherungsweise gleichmäßig verteilte Merkmale, deren künstliche Kennungen eine eindeutige Korrespondenz ermöglichen. [19]','The geometric test world generates synthetic data for a spherical Moon. The test generator knows the positions; fusion station C does not. It uses 2,400 approximately uniformly distributed features whose artificial identifiers enable unique correspondence. [19]'))
    story.append(chain(de))
    caption(pick('Abb. 2. Trennung von Testwelt, lokaler Erfassung, Markern und Auswertung.','Fig. 2. Separation of test world, local sensing, markers and evaluation.'))
    t([[pick('Parameter','Parameter'),pick('Konfiguration','Configuration')],
       [pick('Oberflächenmerkmale','Surface features'),'2.400' if de else '2,400'],
       [pick('Beobachter','Observers'),pick('R / G / B, je 20 Mondradien Abstand vom Mittelpunkt','R / G / B, each 20 lunar radii from centre')],
       [pick('Anordnung A','Arrangement A'),pick('Dreibein: orthogonale Beobachtungsrichtungen, 8 Marker','Three-axis: orthogonal observation directions, 8 markers')],
       [pick('Anordnung B','Arrangement B'),pick('120° in einer Ebene, 2 Marker','120° in one plane, 2 markers')],
       [pick('Fehlermodell','Error model'),pick('G: 8 % Verfälschungswahrscheinlichkeit; R/B korrekt; Seed 7','G: 8% corruption probability; R/B correct; seed 7')],
       [pick('Szenenzustände','Scene states'),pick('Abstand 0,65 s in Testwelt; freie lokale Uhrspuren','0.65 s spacing in test world; free-running local clocks')]], [152,CW-152])
    sub(pick('4.1 Messkette und Doppelmarker','4.1 Measurement chain and double markers'))
    add(pick('R initiiert je einen Marker mit G und B. Die lokalen Markerzeiten und die Bestätigung werden getrennt gespeichert. Jedes Datenpaket enthält Marker-ID, Quellkennung, Kanalumcodierung, lokale Markerzeit, lokale Messwerte mit Absorptionszeit und beobachtete Nachbarschaften. Die Fusion prüft die Quittung, decodiert den Kanal, verwirft identische Duplikate und vereinigt nach Ereignis und Merkmal. [3, 17, 19]','R initiates a marker with each of G and B. Local marker times and acknowledgements are stored separately. Each data packet contains a marker ID, source identifier, channel encoding, local marker time, measurements with local absorption time, and observed adjacencies. Fusion validates the acknowledgement, decodes the channel, discards identical duplicates and merges by event and feature. [3, 17, 19]'))
    add(pick('Die Szenenereignisse besitzen in der kontrollierten Simulation bereits gemeinsame IDs. Eine Quittung stellt keine physikalische Gleichzeitigkeit her. Die Testwelt berechnet exemplarische Signallaufzeiten mit einer konstanten Lichtgeschwindigkeit; die Fusion nutzt diese Konstante nicht und korrigiert die lokalen Uhren nicht.','Scene events already have common identifiers in the controlled simulation. An acknowledgement does not establish physical simultaneity. The test world computes illustrative propagation delays with a constant speed of light; fusion does not use this constant or correct the local clocks.'))
    page()
    h(pick('5. Ergebnisse: Beobachtungsabdeckung','5. Results: observation coverage'))
    add(pick('Die folgenden Werte stammen aus den gespeicherten Ergebnisdateien des ausgeführten Prototyps [19]. Verglichen wird Marker M000; bei festen Beobachterpositionen bleibt die geometrische Abdeckung über die weiteren Marker unverändert.','The following values come from the stored result files of the executed prototype [19]. Marker M000 is compared; with fixed observer positions, geometric coverage remains unchanged across subsequent markers.'))
    story.append(chart(de));caption(pick('Abb. 3. Abdeckung nach Quellenkombination: Zahlen in den Segmenten sind Anzahlen von Merkmalen. Die Reihenfolge der Farben entspricht Tab. 1.','Fig. 3. Coverage by source combination: numbers in segments are feature counts. The colour order matches Table 1.'))
    ks=['Blind','Rot','Grün','Gelb (RG)','Blau','Magenta (RB)','Cyan (GB)','Weiß (RGB)']
    en=['Unobserved','Red','Green','Yellow (RG)','Blue','Magenta (RB)','Cyan (GB)','White (RGB)']
    rows=[[pick('Quellenbereich','Source region'),pick('Dreibein (n)','Three-axis (n)'), '120° (n)']]
    for i,k in enumerate(ks): rows.append([k if de else en[i],str(p0['dreibein']['farbanteile'][k]),str(p0['120grad']['farbanteile'][k])])
    rows.extend([[pick('Erfasst gesamt','Total observed'),f"{num(2050,de)} / {fmt(p0['dreibein']['abdeckung_prozent'],de,3)} %",f"{num(2394,de)} / {fmt(p0['120grad']['abdeckung_prozent'],de,2)} %"],
                 [pick('Mehrfach erfasst','Multiple sources'),f"{num(1110,de)} / {fmt(p0['dreibein']['mehrfach_prozent'],de,2)} %",f"{num(1024,de)} / {fmt(p0['120grad']['mehrfach_prozent'],de,3)} %"],
                 [pick('Nachbarschaften','Adjacency links'),num(6202,de),num(7310,de)]])
    t(rows,[174,(CW-174)/2,(CW-174)/2]);caption(pick('Tab. 1. Abdeckungs- und Nachbarschaftsstatistik (Nenner: 2.400 synthetische Merkmale).','Table 1. Coverage and adjacency statistics (denominator: 2,400 synthetic features).'))
    add(pick('Die 120°-Anordnung vermindert in dieser Testwelt den unbeobachteten Bereich von 350 auf sechs Merkmale. Dafür gibt es keinen Dreifachbereich. In der Dreibein-Anordnung sind 255 Merkmale durch alle drei Beobachter erfasst; diese Bereiche sind besonders geeignet, eine eindeutige Mehrheit zu ermöglichen. Eine größere Oberflächenabdeckung ist also nicht automatisch eine höhere Fehlertoleranz.','In this test world the 120° arrangement reduces unobserved features from 350 to six. It has no triple-coverage region, however. In the three-axis arrangement, 255 features are observed by all three sources; these regions permit an unambiguous majority. Greater surface coverage therefore does not automatically imply better fault tolerance.'))
    page()
    h(pick('6. Ergebnisse: Konsistenz und Fehler','6. Results: consistency and errors'))
    add(pick('Der grüne Beobachter erhält ein künstliches Fehlermodell mit einer Verfälschungswahrscheinlichkeit von 8 %. Die anderen Quellen werden im Generator als korrekt angesetzt, und die simulierte Wahrheit bleibt C unbekannt. Die folgende Tabelle unterscheidet die Fusionsentscheidung vom nachträglichen Wahrheitsvergleich. [19]','The green observer is assigned an artificial error model with an 8% corruption probability. Other sources are correct by construction, and simulated ground truth remains unknown to C. The following table separates fusion decisions from the subsequent truth comparison. [19]'))
    t([[pick('Kriterium (M000)','Criterion (M000)'),pick('Dreibein','Three-axis'),'120°'],
       [pick('Einzelbeobachtung','Single observation'),'940','1370'],
       [pick('Übereinstimmung','Agreement'),'1033','954'],
       [pick('Mehrheit: Abweichung erkannt','Majority: disagreement detected'),'27','0'],
       [pick('Konflikt: unaufgelöst','Unresolved conflict'),'50','70'],
       [pick('Nachträglicher Vergleich: korrekt','Ground-truth comparison: correct'),'1971','2288'],
       [pick('Nachträglicher Vergleich: falsch','Ground-truth comparison: incorrect'),'29','36'],
       [pick('Nachträglicher Vergleich: offen','Ground-truth comparison: unresolved'),'50','70']],[260,(CW-260)/2,(CW-260)/2])
    caption(pick('Tab. 2. Konflikt und Wahrheitsvergleich sind getrennte Kategorien. Die drei Wahrheitsvergleichszahlen summieren sich je Aufbau zu allen erfassten Merkmalen.','Table 2. Conflict and ground-truth comparison are separate categories. The three truth-comparison counts sum to all observed features in each configuration.'))
    add(pick('Über alle acht Dreibein-Marker wurden 15.860 Werte korrekt, 198 falsch und 342 offen ausgegeben (16.400 beobachtete Merkmal-Ereignis-Paare). Über beide 120°-Marker waren 4.594 korrekt, 72 falsch und 122 offen (4.788 Paare). Die Werte sind keine unabhängigen realen Beobachtungen und keine Schätzung einer allgemeinen Lügenwahrscheinlichkeit.','Across all eight three-axis markers, 15,860 correct, 198 incorrect and 342 unresolved values were produced (16,400 observed feature-event pairs). Across both 120° markers, 4,594 were correct, 72 incorrect and 122 unresolved (4,788 pairs). These are not independent real-world observations or an estimate of a general probability of deception.'))
    sub(pick('6.1 Automatische Prüfungen','6.1 Automated tests'))
    t([[pick('Prüfung','Test'),pick('Ergebnis','Result')],
       [pick('Zyklische Rechenregeln und Assoziativität der formalen Addition','Cyclic arithmetic and associativity of preserving addition'),pick('Bestanden','Passed')],
       [pick('Umgekehrte Ankunftsreihenfolge der Datenpakete','Reversed packet arrival order'),pick('Identisches Resultat','Identical result')],
       [pick('Identische Duplikate','Identical duplicates'),pick('Identisches Resultat','Identical result')],
       [pick('Fehlende Quittung','Missing acknowledgement'),pick('Erkannt','Detected')]], [330,CW-330])
    add(pick('Die Tests betreffen eine deterministische Fusionsfunktion unter kontrollierten Bedingungen. Sie beweisen keine allgemeine byzantinische Fehlertoleranz. Das Szenario verdeutlicht aber den Unterschied zwischen Quellenmehrheit und verifizierter Wahrheit. [18–19]','The tests concern a deterministic fusion function under controlled conditions. They do not prove general Byzantine fault tolerance. The scenario nevertheless illustrates the difference between source majority and verified truth. [18–19]'))
    page()
    h(pick('7. Diskussion und Forschungsprogramm','7. Discussion and research programme'))
    sub(pick('7.1 Wissenschaftliche Einordnung','7.1 Relation to prior research'))
    add(pick('Arbeiten zur sensorimotorischen Raumwahrnehmung untersuchen, wie ein Agent aus lokalen Erfahrungen Topologie und metrische Regelmäßigkeiten lernen kann [9–11]. Koordinatenfreie Abdeckungsanalysen in Sensornetzen nutzen Konnektivität unter definierten Modellannahmen [12–13]. Die Garben-Theorie untersucht die Konsistenz lokaler Informationen [14]; Provenance Semirings dokumentieren algebraisch die Herkunft von Daten [15]. Die klassische Mehrbildgeometrie liefert einen geeigneten Vergleich, setzt jedoch ein geometrisches Projektionsmodell voraus [16]. Lamports Ereignisordnung und das byzantinische Konsensproblem behandeln verwandte Probleme der Ereigniszuordnung und fehlerhaften Kommunikation [17–18].','Research on sensorimotor space perception investigates how an agent may learn topology and metric regularities from local experiences [9–11]. Coordinate-free coverage analysis uses connectivity under specified modelling assumptions [12–13]. Sheaf theory investigates consistency of local information [14]; provenance semirings track data origins algebraically [15]. Classical multiview geometry provides a useful baseline but relies on a geometric projection model [16]. Lamport’s event ordering and the Byzantine consensus problem address related questions of event order and faulty communications [17–18].'))
    add(pick('Die nachträgliche Literaturrecherche ergab keine Publikation mit exakt der hier kombinierten RGB-Quellenalgebra, plektativen Regeln und dem TdR-bezogenen Doppelmarker-Ansatz. Diese begrenzte Recherche ist jedoch kein abschließender Neuheitsnachweis. Der Zugewinn durch die konkrete Kombination muss gegen etablierte Alternativen geprüft werden.','The subsequent literature search did not identify a publication with exactly the proposed RGB source algebra, plectative rules and TdR-related double-marker approach. This limited search is not a conclusive novelty assessment. The benefit of the specific combination must be tested against established alternatives.'))
    sub(pick('7.2 Grenzen','7.2 Limitations'))
    for x in pick(
       ['Der Generator und die 3D-Darstellung verwenden bekannte euklidische Geometrie; C rekonstruiert einen Merkmalsgraphen, keine eigenständig ermittelte metrische Form.',
        'Die Merkmalskennungen und Szene-Ereignis-IDs sind vorgegeben. Echte Bildzuordnung, Verdeckung, Beleuchtung, Orbitalbewegung und unsichere Markerbeziehungen fehlen.',
        'Ein lernendes KI-Modell wurde nicht trainiert. Weder die gravitationsabhängige Impulsstreckung noch Rot-/Blauverschiebung oder kosmologische Expansion sind Gegenstand der Simulation.'],
       ['The generator and 3D rendering use known Euclidean geometry; C reconstructs a feature graph, not an independently derived metric shape.',
        'Feature identifiers and scene event IDs are supplied. Real image matching, occlusion, lighting, orbital motion and uncertain marker relations are not modelled.',
        'No learning AI model has been trained. Neither gravitational impulse stretching, redshift/blueshift nor cosmic expansion are tested by this simulation.']): b(x)
    sub(pick('7.3 Nächste Experimente und Widerlegbarkeit','7.3 Next experiments and falsifiability'))
    for x in pick(
       ['Vergleich gegen einfache Quellenmasken, klassische Sensorfusion und Mehrbildrekonstruktion; Ablation der zyklischen Multiplikation. Wenn kein zusätzlicher Nutzen messbar ist, ist ihre besondere methodische Rolle nicht gestützt.',
        'Unbekannte Merkmalszuordnungen, verschiedene Beobachterpositionen, zeitliche Änderungen, korrelierte Fehlermeldungen sowie fehlende Daten testen.',
        'Eine lernende KI nur mit lokalen Beobachtungen trainieren und an unbekannten Szenen prüfen, ob sie Topologie, Dimension oder Metrik zuverlässig erschließt. Die physikalische TdR-Gegenhypothese getrennt quantitativ formulieren und experimentell testen.'],
       ['Compare against simple source masks, conventional sensor fusion and multiview reconstruction; ablate cyclic multiplication. If no incremental benefit is measured, its special methodological role is not supported.',
        'Test unknown feature correspondence, varied observer positions, temporal changes, correlated false reports and missing data.',
        'Train a learning AI on local observations only, and evaluate whether topology, dimension or metric structure can reliably be inferred in unseen scenes. Formulate and experimentally test the TdR-related physical counterhypothesis separately.']): b(x)
    page()
    h(pick('8. Reproduzierbarkeit und Lizenz','8. Reproducibility and licence'))
    add(pick('Die Version des ausgeführten Prototyps ist über den archivierten GitHub-Commit [19] referenziert. Python 3.10+ sowie NumPy, SciPy und Matplotlib reichen für die Simulation. Die gespeicherten JSON- und JSONL-Dateien erlauben eine von der Visualisierung getrennte Prüfung der Ergebnisse.','The version of the executed prototype is referenced by the archived GitHub commit [19]. Python 3.10+ with NumPy, SciPy and Matplotlib is sufficient for the simulation. The stored JSON and JSONL files allow results to be checked independently of the visualization.'))
    sub(pick('8.1 Reproduzierbare Aufrufe','8.1 Reproducible commands'))
    for cmd in ['python -m pip install -r requirements.txt',
        'python simulation/Plektativ_RGB_Mond.py --output run/dreibein',
        'python simulation/Plektativ_RGB_Mond.py --frames 2 --arrangement 120grad<br/>    --output run/120grad']:
        add(cmd,'mono')
    add(pick('Der dritte Aufruf kann auf einer Zeile eingegeben werden. Für eine interaktive Darstellung kann das Argument --show verwendet werden. Die Befehle verwenden den Standard-Seed 7 und 2.400 Merkmale.','The third command can be entered on a single line. The --show flag can be used for an interactive view. The commands use the default seed 7 and 2,400 features.'),'small')
    t([[pick('Datei / Verzeichnis','File / directory'),pick('Inhalt','Contents')],
       ['simulation/Plektativ_RGB_Mond.py',pick('Python-Prototyp mit Tests','Python prototype with tests')],
       ['results/dreibein/',pick('Acht Markerzustände der Dreibein-Anordnung','Eight marker states of the three-axis arrangement')],
       ['results/120grad/',pick('Zwei Markerzustände der 120°-Anordnung','Two marker states of the 120° arrangement')],
       ['Ergebnisse.json',pick('Abdeckung, Fehler, Tests','Coverage, errors, tests')],
       ['Doppelmarker.json',pick('Markerzeiten und Quittungen','Marker times and acknowledgements')],
       ['Lokale_Rohdaten.jsonl.gz',pick('Lokale Messdaten','Local measurements')],
       ['Fusion.jsonl.gz',pick('Ergebnisse mit Quellen','Results with provenance')],
       ['Nachbarschaften.jsonl.gz',pick('Graph der Merkmale','Feature adjacency graph')]], [235,CW-235])
    sub(pick('8.2 Daten- und Lizenzverfügbarkeit','8.2 Data and licence availability'))
    add(pick('Das Projekt ist öffentlich unter '+link(REPO,'GitHub')+' verfügbar. Die projekteigenen Inhalte stehen unter der <b>Pulvermacher Open Research License (PORL) v1.0</b> [20], DOI '+link(PORL,'10.5281/zenodo.18757232')+'. Copyright-Nennung im Original: Raiko Pulvermacher. Die Arbeiten sind als Weiterentwicklung des TdR gekennzeichnet. Die vollständige zweisprachige Originalfassung ist als '+link(REPO+'/blob/main/LICENSE','LICENSE')+' hinterlegt. Fremde Quellen und Bibliotheken behalten ihre jeweiligen Rechte.', 'The project is publicly available on '+link(REPO,'GitHub')+'. Project-specific content is licensed under the <b>Pulvermacher Open Research License (PORL) v1.0</b> [20], DOI '+link(PORL,'10.5281/zenodo.18757232')+'. Original copyright attribution: Raiko Pulvermacher. The work is identified as a development of TdR. The full bilingual original is available as '+link(REPO+'/blob/main/LICENSE','LICENSE')+'. External references and libraries retain their own rights.'))
    add(pick('Zitiervorschlag: Pulvermacher, D. R.-K. (2026). Plektative RGB-Informationsfusion. Working Paper v0.1.0, 17.12.2026. GitHub. Kein Peer-Review; keine DOI für das vorliegende Manuskript.','Suggested citation: Pulvermacher, D. R.-K. (2026). Plectative RGB Information Fusion. Working Paper v0.1.0, 17 December 2026. GitHub. No peer review; no DOI for this manuscript.'),'small')
    page()
    refs=references(de)
    h(pick('Literatur und Quellen','References and sources'))
    add(pick('Nummerierte Referenzen für beide Sprachfassungen. [1–3] bilden den Forschungskontext; [4–8] dokumentieren die arithmetischen Ausgangspunkte; [9–18] die verwandten wissenschaftlichen Arbeiten; [19–20] die Projektdaten und Lizenz.','Numbered references for both language versions. [1–3] establish the research context; [4–8] document the arithmetic sources; [9–18] cover related scientific work; [19–20] provide the project data and licence.'),'small')
    for i,ref in enumerate(refs[:10],1):add(f'[{i}] '+ref[0],'ref')
    page()
    h(pick('Literatur und Quellen (Fortsetzung)','References and sources (continued)'))
    for i,ref in enumerate(refs[10:],11):add(f'[{i}] '+ref[0],'ref')
    sub(pick('Quellenhinweis','Source note'))
    add(pick('Die pleccative Online-Quellen [4–7] dienen als Dokumentation einer jungen mathematischen Internetdiskussion, nicht als begutachtete Forschung. Die Angaben zu TdR, Tensor-Sim und PORL wurden aus der von der Urheberin vorgelegten Publikationsübersicht übernommen; die lokale Forschungsarbeit [3] ist ausschließlich über GitHub referenziert.','The pleccative online sources [4–7] document a recent online mathematics discussion and are not peer-reviewed research. The TdR, Tensor-Sim and PORL identifiers were taken from the publication overview supplied by the author; the local research manuscript [3] is referenced via GitHub only.'),'small')
    path=OUT/('Plektative_RGB_Informationsfusion_Working_Paper_DE.pdf' if de else 'Plectative_RGB_Information_Fusion_Working_Paper_EN.pdf')
    doc=SimpleDocTemplate(str(path),pagesize=A4,leftMargin=M,rightMargin=M,topMargin=53,bottomMargin=50,
                         title=title,author='Destiny Rai-Ko Pulvermacher',subject='Working Paper / Preprint v0.1.0 – Tensor der Realitäten (TdR)')
    def footer(canv,doc):
        canv.saveState()
        if doc.page>1:
            canv.setFillColor(MUTED);canv.setFont('Sans',8)
            canv.drawString(M,H-28,'PLECTATIVE RGB  /  TdR')
            canv.drawRightString(W-M,H-28,'WORKING PAPER  ·  v0.1.0  ·  '+lang)
            canv.setStrokeColor(BORDER);canv.line(M,H-35,W-M,H-35)
        canv.setStrokeColor(BORDER);canv.line(M,35,W-M,35)
        canv.setFillColor(MUTED);canv.setFont('Sans',7.9);canv.drawString(M,22,'Destiny Rai-Ko Pulvermacher  ·  PORL v1.0  ·  17.12.2026')
        canv.drawRightString(W-M,22,str(doc.page));canv.restoreState()
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    print(path)
if __name__=='__main__':
    build(True);build(False)
