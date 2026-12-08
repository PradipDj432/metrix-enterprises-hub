# Progress

Where the project stands right now, what's done, what's next, and a dated log. Update this file at the end of every work session.

## Where we are (2026-12-08)
| | |
|---|---|
| **Brand kit** | Version 2.0 done and stored in `brand/`. Guidelines: `brand/metrix-brand-guidelines.pdf` (27 pages) |
| **Logos** | Single-line horizontal (primary), two-line horizontal, stacked, wordmark, symbol, app icons, favicons |
| **Applications** | Stationery PDFs, website homepage, email signature, social templates, packaging, photography direction |
| **Catalogue** | Version 1 done (2026-12-08): 8-page print PDF (CMYK, 3 mm bleed), 8-page screen PDF, 24-page detailed PDF in `catalog/pdf/`. Brand logos shown as name tiles until official logo files are added |
| **Waiting on owner** | Website / domain; review of catalogue v1 (see `backlog.md`) |

## Next
1. **Owner:** review catalogue v1; send the website when ready.
2. **Dev:** add the website and official brand logo files, rebuild with `python3 catalog/source/scripts/catalogue.py` (see `catalog/README.md`).
3. **Dev:** put real contact details into stationery templates and rebuild.

## Log

### 2026-12-08
- Catalogue v1 built end to end: 20 categories (DK range), own brand-style product illustrations, print 8 pages + detailed 24 pages, contact on every page, clickable contents and links, contact QR. Print file converted to CMYK with the brand formula (max ink 207%). Spelling checked.
- Catalogue stage 2: cover and back cover with real details, two-line logo, contact QR (vCard, decode checked). Owner chose official brand logos (D-011).
- Owner answered the catalogue plan: shop address, descriptor option 1, two-line logo, DK range and brands, supplier only, no year, Claude makes all images.
- Catalogue: stage 1 draft (A4, 12-column grid, 4 mm baseline, cover) in `catalog/`. Owner then asked for two catalogues (8-page print, detailed soft copy) and a plan first.
- Saved GST certificate to `business-docs/` and DK Engineer's catalogues to `references/dk-engineers/`. Added contacts, GSTIN and owner to `business.md`.
- Audited the v1 brand kit: uneven METRIX letter gaps, E bars heavier than other strokes, construction diagram did not match the mark, guidelines fell back to Arial, no stationery/web/social/packaging.
- Rebuilt the primary logo as a single line. Owner clarified X · X/2 · X/4 means stroke thickness (D-004) and chose ENTERPRISES in Bold at half size (D-005).
- Built all variations, colour tokens, type scale, patterns, icons, illustrations, applications and 27-page guidelines. Zip in the claude.ai project; full kit copied into `brand/`.
- Added the two-line horizontal logo (D-007).
- Set up this hub repo in the `aara-culture-hub` layout.
