# Visiting card – FINAL (21 Dec 2026)

Version 2 (catalogue style), chosen by the owner. Build: `python3 visiting-card/source/final_card.py`.

| Folder | File | Use |
|---|---|---|
| `print/` | `…PRINT-CMYK-3mm-bleed.pdf` | **Send this to the printer** (95 × 57 mm page = 89 × 51 mm card + 3 mm bleed) |
| `print/` | `…PRINT-CMYK-cropmarks.pdf` | Same, with crop marks, if the printer asks |
| `print/` | `…PRINT-RGB-3mm-bleed.pdf` | Only if the printer wants RGB (digital presses) |
| `screen/` | `…SCREEN.pdf` | Trimmed RGB for WhatsApp / email |
| `editable/` | `…EDITABLE.pptx` | Future edits in PowerPoint (install Montserrat from `brand/04-typography/fonts/` first). Page includes the 3 mm bleed |
| `images/` | `…-HQ-1200dpi.png` / `.jpg` | **Highest quality** image of each side (4204 × 2409 px, 1200 dpi). Use this if a printer wants an image instead of the PDF |
| `images/` | `…-with-3mm-bleed-1200dpi.png` | Same at 1200 dpi including the 3 mm bleed (95 × 57 mm) |
| `images/` | `…-4K.png` | 4K images (3840 px wide; both-sides = 3840 × 2160) for screens and sharing |
| `images/` | `…-FHD.png` | Full HD images (1920 px wide; both-sides = 1920 × 1080) for WhatsApp status |

Quality (23 Dec): brand logos and product photos are upscaled 2× with light sharpening at build time; every picture is above 2000 ppi in the print PDF. Text, logo, QR and shapes are vector (sharp at any size). **Best print = the CMYK PDF**, not a PNG.

**Printer order:** 89 × 51 mm (3.5 × 2 in), double sided, 350 gsm art card (or 300–400 gsm), matte or gloss lamination both sides, quantity as needed. Ask for a proof before the full run.
