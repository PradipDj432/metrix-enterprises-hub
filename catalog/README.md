# Metrix Enterprises catalogues

## Files (`pdf/`)
| File | Use |
|---|---|
| `metrix-catalogue-8-page-PRINT-cmyk-3mm-bleed.pdf` | Send to the printer. A4, 8 pages, 3 mm bleed, CMYK |
| `metrix-catalogue-8-page-screen.pdf` | Same 8 pages for WhatsApp/email |
| `metrix-catalogue-detailed-25-page.pdf` | Detailed soft copy: contents, about, one page per category, links |

## Rebuild
```
cd catalog/source/scripts
python3 catalogue.py                      # writes ../html/print.html, print-preview.html, detailed.html
node render2.js ../html/print.html out-rgb.pdf png 216 303
python3 tocmyk.py out-rgb.pdf print-cmyk.pdf
node render2.js ../html/detailed.html detailed.pdf png 210 297
```
Needs Playwright (Chromium), Python `qrcode` and `pikepdf`.

- Content (categories, items, brands): `data.py`. Contacts: `CO` in `catalogue.py` (set `web` when the website exists).
- Photos: sources in `catalog/assets/photos/src/`, picks per category in `photos.py`, credits in `credits.json`. Run `python3 photo_prep.py [keys]` to cut out (rembg); keys in `fill.json` are used full-frame. Illustrations (`illus.py`) are only a fallback. Grid: `grid.py`.
- Brand logos: PNGs in `catalog/assets/logos/` (cropped from the DK reference pages by `crop_logos.py`), embedded by `brand_tile()`. A missing file falls back to a name tile.
- `build.py` / `render.js` are the stage 1-2 drafts, kept for reference.
