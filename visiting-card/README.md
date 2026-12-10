# Visiting card

Double-sided Metrix Enterprises visiting card, Indian standard size **90 × 55 mm**.

| File | Use |
|---|---|
| `pdf/metrix-visiting-card-print-cmyk-bleed.pdf` | **Send this to the printer.** 2 pages (1 front, 2 back), 96 × 61 mm (3 mm bleed each side), CMYK, fonts embedded, TrimBox/BleedBox set |
| `pdf/metrix-visiting-card-print-cmyk-cropmarks.pdf` | Same, on a larger sheet with crop marks, for printers who ask for marks |
| `pdf/metrix-visiting-card-screen.pdf` | RGB, trimmed to 90 × 55 mm, for WhatsApp / email |
| `png/metrix-visiting-card-front.png`, `-back.png` | 600 dpi previews (rendered from the CMYK print file) |
| `png/metrix-visiting-card-both-sides.png` | Both sides together, for sharing |
| `…-domain-email-…` | Alternative with `info@metrixenterprises.in` instead of the Gmail address. Use only once the domain email works |

**Front (layout G, D-021):** white left side: stacked logo (20 mm), "INDUSTRIAL SUPPLIES & ENGINEERING SOLUTIONS" (2 lines; options via `--desc 1..4`), WhatsApp QR (`wa.me/916352471043`), all centred on the column; logo top on the 5 mm line, QR bottom on the 50 mm line. Navy right side on a strict grid: name, rule, phone, email, www website, address (3 lines), divider, GSTIN. One text size (6 pt), every line on a 4.2 mm pitch, icons in a 4.4 mm column, one left edge for all text. Background: light line-art industrial hardware.
**Back:** "Brands we deal in": 20 logos from `catalog/assets/logos/` (D-013; order set by the owner on 10 Dec; Lovejoy India logo from rathicouplings.com; Yuri replaced by Norton at the owner's request), Navy band with website and phone and a diagonal stripe.
Slogan options: `--slogan 1..4` (list at the top of `build_card.py`). Older fronts: `--front a|b|c`, previews in `review/png/`.

Safe area: 5 mm inside the trim on every side. Smallest text 5.4 pt. Logo images print at 930 ppi or more.

## Rebuild
```
NODE_PATH=$(npm root -g) python3 visiting-card/source/build_card.py              # Gmail version
NODE_PATH=$(npm root -g) python3 visiting-card/source/build_card.py --email domain
```
Needs Playwright (Chromium), `pikepdf`, Pillow, numpy and `pdftoppm`. Contact details and the brand list are at the top of `build_card.py`. CMYK uses the brand formula (full GCR, same as `catalog/source/scripts/tocmyk.py`); logo images are converted too.

## Printing tips
- Ask for 350–400 gsm matt or silk board; matt lamination on both sides looks best with the Navy panels.
- Tell the printer: "print-ready PDF, 90 × 55 mm trim, 3 mm bleed, page 1 front, page 2 back, head-to-head."
- Ask for one printed proof first and check the Navy colour and the small text.
