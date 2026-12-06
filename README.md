# Grinchmas Craft Studio

**Live: https://grinchmas-craft-studio.vercel.app**

Printable companion to the [Grinchmas Mega Puzzle Pack](https://grinchmadd.vercel.app/) — a gallery of
Christmas craft sheets in the same style: felt molds, applique patterns, gift tags, coloring pages,
nail decals and vintage-style posters.

## Contents

- `index.html` / `styles.css` / `app.js` / `app.data.js` — the static site (no build step, no dependencies)
- `assets/uploads/` — the original sheets
- `assets/generated/` — new sheets generated in the same styles

## Features

- Category sections (templates · gift tags · coloring · decals · posters) with NEW/ORIGINAL badges
- Lightbox preview with keyboard navigation (←/→/Esc), per-sheet download & print
- "Print pack" mode — one sheet per A4 page
- Live on GitHub Pages-style static hosting / Vercel

## Run locally

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.
