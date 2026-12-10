# Progress

Where the project stands right now, what's done, what's next, and a dated log. Update this file at the end of every work session.

## Where we are (2026-12-09)
| | |
|---|---|
| **Brand kit** | Version 2.0 done and stored in `brand/`. Guidelines: `brand/metrix-brand-guidelines.pdf` (27 pages) |
| **Logos** | Single-line horizontal (primary), two-line horizontal, stacked, wordmark, symbol, app icons, favicons |
| **Applications** | Stationery PDFs, website homepage, email signature, social templates, packaging, photography direction |
| **Catalogue** | Version 1 done (2026-12-08): 8-page print PDF (CMYK, 3 mm bleed), 8-page screen PDF, 24-page detailed PDF in `catalog/pdf/`. v2 built 2026-12-09 (80 photos, logos, credits page) but **owner did not like the result**; saved for reference, needs a new direction |
| **Visiting card** | Print-ready, double sided, 90 × 55 mm (2026-12-09) in `visiting-card/`. Final layout G (D-021), ready to print. Website `metrixenterprises.in` is assumed until the domain is bought |
| **Waiting on owner** | Website / domain; review of catalogue v1 (see `backlog.md`) |

## Next
1. **Owner:** say what to change in the catalogue (v2 not liked); send the website when ready.
2. **Dev:** add the website when the owner sends it, rebuild with `python3 catalog/source/scripts/catalogue.py` (see `catalog/README.md`).
3. **Dev:** put real contact details into stationery templates and rebuild.

## Log

### 2026-12-10
- Owner: not 'automation'. Line under the logo now 'Industrial Supplies & Engineering Solutions' (same as catalogue, D-010); options kept in build_card.py (--desc).
- Owner: card 'perfect'. Added descriptor 'Industrial Automation & Engineering Supplier' under the logo; rebuilt the Navy panel on one grid (layout G, D-021).
- Owner asked to fill the Yuri slot with another famous brand: Norton (Saint-Gobain) placed there.
- Lovejoy: owner wants the Lovejoy India (light blue) logo, not Lovejoy by Timken. Taken from rathicouplings.com (Rathi Transpower, the Indian licensee), background cleaned. Yuri still waiting on the owner.
- Visiting card back: 20 brands in the owner's order (Mitutoyo … SMC). Diamond logo cropped from the DK page (low-res source). Lovejoy and Yuri have no logo file yet, so they show as grey text until the owner sends them.

### 2026-12-09
- Visiting card layout F: name above phone, QR label removed, www kept, slogan dropped, alignment grid redone, industrial hardware line-art background.
- Visiting card: owner asked to keep layout B and apply only the listed changes (not the reference layout). Rebuilt as layout E (D-019).
- Visiting card v3 from owner's reference and 8 changes: stacked logo, no title, diagonal background with skyline and gears, WhatsApp QR (scan-checked), Polyhose and Champion logos, website without www, slogan options.
- Visiting card front redesigned: owner did not like the first front. Made 3 layouts (A full Navy, B split, C white + address strip), all with a contact QR (scan-checked). Owner chose B; print PDFs rebuilt.
- Visiting card built for printing on 10 Dec: front = two-line logo, Mahesh Jaliya (Proprietor), descriptor, phone, Gmail, www.metrixenterprises.in, GSTIN, Gandhi Road address; back = 20 brand logos (Bosch, SKF, Parker, Festo, SMC…). Print PDF (CMYK, 3 mm bleed), crop-marks PDF, screen PDF, 600 dpi PNGs. Extra version with info@metrixenterprises.in. Script `visiting-card/source/build_card.py`.
- Owner reviewed catalogue v2 and did not like the result. Asked to save all work and progress on the hub anyway. Next step: get the owner's specific likes and dislikes before redesigning.
- Catalogue v2: 80 product photos from Unsplash (API key), Wikimedia Commons and Openverse/Flickr, each matching a listed item; cut out with `photo_prep.py` into one style. Detailed pages now show 4 labelled photos; print and contents use the hero photo. Photo credits page added (CC BY/BY-SA need attribution). 10 missing material lines filled. Owner said suppliers allow use of their photos (not needed so far).
- Owner feedback on v1: good, but needs (1) real, clear, matching product photos and (2) brand logos on each item.
- Brand logos done: 37 logos cropped from the DK reference pages (brand sites blocked from the cloud), saved in `catalog/assets/logos/`, shown as uniform 20 x 9 mm tiles in both catalogues. PDFs rebuilt.
- Photos: Pexels has paused new API keys; Wikimedia throttles downloads; photo sites block bots. Need a photo source (see backlog).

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
