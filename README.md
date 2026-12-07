# Grinchmas Craft Studio

**Live: https://grinchmas-craft-studio.vercel.app**

Printable companion to the [Grinchmas Mega Puzzle Pack](https://grinchmadd.vercel.app/) — a gallery of
Christmas craft sheets in the same style: felt molds, applique patterns, gift tags, coloring pages,
nail decals and vintage-style posters.

## Contents

- `index.html` / `styles.css` / `app.js` / `app.data.js` — the static site (no build step, no dependencies)
- `assets/uploads/` — the original sheets
- `assets/generated/` — new sheets generated in the same styles
- `assets/english/` — English-labelled versions of the nine craft sheets; original artwork remains in the upload and generated folders
- `scripts/translate_crafts.py` — recreates English labels from the originals (requires Pillow, NumPy, OpenCV and DejaVu Sans fonts)
- `grinchmas-craft-pack.pdf` — printable 32-page A4 bundle
- `make_pdf.py` — PDF builder (requires Python, ReportLab and Pillow; run from the repository root)

## Features

- Category sections (templates · gift tags · coloring · decals · posters) with NEW/ORIGINAL badges
- Lightbox preview with keyboard navigation (←/→/Esc), per-sheet download & print
- "Print pack" mode — one sheet per A4 page
- Downloadable PDF — cover, contents and 30 sheets, fitted to A4 pages
- Live on GitHub Pages-style static hosting / Vercel

To rebuild the PDF after updating the gallery, install `reportlab` and `Pillow` in a Python environment and run `python make_pdf.py`. The builder expects 30 items and must be updated when the collection grows.

## Run locally

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.
