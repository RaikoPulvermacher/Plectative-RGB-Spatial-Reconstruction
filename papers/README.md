# Working Paper / Preprint · v0.1.0 · 17.12.2026

**Destiny Rai-Ko Pulvermacher** · ORCID 0009-0003-9431-1001 · [PORL v1.0](../LICENSE)

- Deutsch: [Plektative_RGB_Informationsfusion_Working_Paper_DE.pdf](Plektative_RGB_Informationsfusion_Working_Paper_DE.pdf)
- English: [Plectative_RGB_Information_Fusion_Working_Paper_EN.pdf](Plectative_RGB_Information_Fusion_Working_Paper_EN.pdf)

Methodological development within the [Tensor der Realitäten (TdR)](https://doi.org/10.5281/zenodo.18727529) research programme. The local physical manuscript is cited via its [GitHub repository](https://github.com/RaikoPulvermacher/Lokale-Struktur-Raum-Gravitation-Zeit-Materie) only; DOI 10.5281/zenodo.18757232 identifies the licence, not that manuscript. Neither paper has its own DOI or has undergone peer review.

## Rebuild PDFs

From the repository root on Linux with DejaVu Sans/Serif fonts installed under `/usr/share/fonts/truetype/dejavu`:

```bash
python -m pip install reportlab pillow
python papers/build_papers.py
```

The script draws charts from the stored simulation results and embeds the original concept illustration (JPEG-compressed for PDF size). All original data and source illustration remain in the project.
