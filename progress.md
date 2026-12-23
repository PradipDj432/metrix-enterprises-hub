# Progress

Where the project stands right now, what's done, what's next, and a dated log. Update this file at the end of every work session.

## Where we are (2026-12-09)
| | |
|---|---|
| **Brand kit** | Version 2.0 done and stored in `brand/`. Guidelines: `brand/metrix-brand-guidelines.pdf` (27 pages) |
| **Logos** | Single-line horizontal (primary), two-line horizontal, stacked, wordmark, symbol, app icons, favicons |
| **Applications** | Stationery PDFs, website homepage, email signature, social templates, packaging, photography direction |
| **Catalogue** | Version 1 done (2026-12-08): 8-page print PDF (CMYK, 3 mm bleed), 8-page screen PDF, 24-page detailed PDF in `catalog/pdf/`. v2 built 2026-12-09 (80 photos, logos, credits page) but **owner did not like the result**; saved for reference, needs a new direction |
| **Visiting card** | **FINAL (2026-12-21)**: version 2, catalogue style, 89 × 51 mm, in `visiting-card/final/` (print PDFs, editable PPTX, Full HD images). Website metrixenterprises.in (D-028) |
| **Waiting on owner** | Website / domain; review of catalogue v1 (see `backlog.md`) |

## Next
1. **Owner:** say what to change in the catalogue (v2 not liked); send the website when ready.
2. **Dev:** add the website when the owner sends it, rebuild with `python3 catalog/source/scripts/catalogue.py` (see `catalog/README.md`).
3. **Dev:** put real contact details into stationery templates and rebuild.

## Log

### 2026-12-10
- Owner: not 'automation'. Line under the logo now 'Industrial Supplies & Engineering Solutions' (same as catalogue, D-010); options kept in build_card.py (--desc).
- Owner: card 'perfect'. Added descriptor 'Industrial Automation & Engineering Supplier' under the logo; rebuilt the Navy panel on one grid (layout G, D-026).
- Owner asked to fill the Yuri slot with another famous brand: Norton (Saint-Gobain) placed there.
- Lovejoy: owner wants the Lovejoy India (light blue) logo, not Lovejoy by Timken. Taken from rathicouplings.com (Rathi Transpower, the Indian licensee), background cleaned. Yuri still waiting on the owner.
- Visiting card back: 20 brands in the owner's order (Mitutoyo … SMC). Diamond logo cropped from the DK page (low-res source). Lovejoy and Yuri have no logo file yet, so they show as grey text until the owner sends them.

### 2026-12-09
- Visiting card layout F: name above phone, QR label removed, www kept, slogan dropped, alignment grid redone, industrial hardware line-art background.
- Visiting card: owner asked to keep layout B and apply only the listed changes (not the reference layout). Rebuilt as layout E (D-024).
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

## 2026-12-12
- Owner supplied DK Engineer's PPTX/DOCX as the photo source; saved in `references/dk-engineers/` (with all product pictures in `extracted-pictures/`).
- 8-page print catalogue v3 built: 4 matching DK photos per category (2x2 labelled tile), v2 stock photos dropped. Files: `catalog/pdf/v3/` (CMYK print with 3 mm bleed, plus screen PDF). Mapping in `catalog/source/scripts/dk_photos.py`, cut-outs in `catalog/assets/dk-photos/`.
- Detailed catalogue and website are on hold.
- v3 update: 3-4 brand logos in every category (closest makers where no exact one; owner to confirm), website added, back-page QR now opens WhatsApp chat, photo/copyright line removed from last page.
- Page 2 intro polished: lead sentence + short second paragraph, balanced lines, promises row and range grid re-spaced.
- Cover now has 10 product icons and a 20-brand logo wall (same 20 as the visiting card); page 2 has a 20-logo strip instead of the industries line. Added Lovejoy and Diamond logos (taken from the visiting-card PDF).
- Cover redone: redrawn two-tone product icons (catalog/source/scripts/icons48.py) and each of the 20 logos in its own separate tile; page 2 logo strip also in separate tiles.

## 2026-12-14
- Owner approved the 8-page catalogue (v3 with icons, logo tiles, website, WhatsApp QR). Saved as the current approved copy in `catalog/pdf/final/` (print CMYK with bleed, and screen PDF).

## 2026-12-14 (later)
- Owner Mahesh did not like the from-scratch catalogue (v3). New direction: rebrand DK Engineer's own PPTX layout instead.
- Built `catalog/dk-based/` (v4 for review): same 10-page DK layout with Metrix logo, header, footer, contact, WhatsApp QR, brand logos in every section bar, 20-brand wall on page 2, cleaned and re-aligned product photos, Montserrat font, brand colours. Builder: `catalog/source/scripts/dk_rebrand.py`. Editable PPTX plus PDF.
- DK's filler spec tables ("Various") replaced with a Material line from our data. The v3 from-scratch files stay in `catalog/pdf/` for reference.
- v4 round 2 (owner review): contact details with icons on cover and header, tagline removed from header, strip of 4 promises removed, contact page redesigned (no Proprietor, icons, smaller corner radius), more space under ENTERPRISES on cover. Footer replacement waiting on owner's choice.
- Footer decided by owner: website left, page number centre, GSTIN right.
- v4 brand pass: all colours mapped to brand tokens (Navy, Bright Blue, Steel Grey, Light Steel, Mist; DK navy in cover/corner/industry images tinted to brand Navy), flat style (no shadows), square blue bullets, Montserrat Regular body / Bold headings with brand-style tracking, brand-style square-cap icons.

## 2026-12-19
- Prdp shared a catalogue built by his brother (Word, 8 pages). It is a flattened PDF-to-Word file (one text box per line, picture backgrounds, 7.6 mm margins, small and mixed text sizes), so it cannot be edited properly.
- Rebuilt it as a clean editable PPTX + PDF in the brand kit: `catalog/brother-based/metrix-catalogue-v5.{pptx,pdf}` (8 A4 pages: cover, about, 5 product pages, contact). Same structure, images and wording as his. One 12 mm margin, Montserrat (Bold headings, Regular body, labels 6.5 pt and up), brand colours, 8 mm header and footer system, logos from the brand kit, brand logos per section. Builder: `catalog/source/scripts/bro_rebuild.py`. His original and the extracted content are in `references/brother-catalogue/`.
- v5.2 (`catalog/brother-based/metrix-catalogue-v5-2.*`): icons on cover, last page, header and footer (new GSTIN icon); cover tagline back to "Industrial Supplies and Engineering Solutions"; DK's 4 promises (Genuine products, One supplier, Quick quotes, Right part first time) added at the bottom of cover and last page; "Precision in Supply. Excellence in Service." removed everywhere.
- v5.2 update: cover title now 'Industrial Hardware Supplies & Engineering Solutions' (descriptor line removed, full photo, not cropped); 4 items replaced with DK's front-page set (Quality Products, Reliable Supply, Competitive Solutions, Customer Satisfaction) with matching line icons (catalog/assets/icons/promises/).
- v5.3 (`catalog/brother-based/metrix-catalogue-v5-3.*`): NEW ADDRESS Shop No. 202, 2nd Floor, R.B. House, Khatri Pole, Opp. Pada Pole, Gandhi Road, Ahmedabad – 380001 (business.md + all scripts updated; old visiting card files not rebuilt yet); new about-page chips and about text; bolder navy labels, darker body text (Grey-900); cover title above PRODUCT CATALOGUE (bigger); bigger 2-line promise labels.
- v5.3 revision: About page chips replaced by 3 icon cards (Established brands / Complete range / Reliable supply), plain intro paragraph again, product names bold in the old grey, cover photo at full source resolution. Images: product pictures are used at their original size (no downscaling below source), logos untouched.
- v5.3 round 3: website shown as metrixenterprises.com (no www) everywhere; footer web+GSTIN bold; header = name, phone, email; new About intro; 'How we work' 4 steps (replaces the 3 cards; step wording is a proposal, owner to confirm); promise items now Quality Products / Established Brands / Reliable Supply / Customer Satisfaction.
- v5.3 round 4: cover contact rows use one size (10 pt) for labels and values, values bold; all contact icons redrawn bolder (stroke 2.8); header/footer icon-to-text gaps made equal (1.4 mm).
- v5.3: cover contact labels bold.
- v5.4 FINAL (`catalog/brother-based/metrix-catalogue-v5-4.*`): finishing pass. Type scale tidied (page title 20 bold caps, section heads 14 caps, product-section titles 11 bold title case, body 9-10, labels 6.5-7 bold, overlines 6.5 caps); consistent 12 mm margins and 8-mm spacing steps; contact icons and text gaps equal; PDF/PPTX title and author set.
- v5.5 (`catalog/brother-based/metrix-catalogue-v5-5.*`): applied the verified findings of the outside audit (`references/METRIX_ENTERPRISES_Catalogue_Audit_Report.pdf`). Done: category renames (Pneumatic products & components; Gaskets, seals & jointing solutions; Lifting & rigging equipment; Welding products & consumables; Castors, wheels & material handling incl. pallet truck/cylinder trolley; Lubricants & maintenance products; Measuring instruments & gauges), "Fall arrester" spelling, image disclaimer on every product page, brand-sourcing line, BOQ/quotation wording (about text, step 1, last-page banner), WhatsApp QR with prefilled message (decodes OK), clickable phone/email/website/QR in the PDF, larger brand logos on two-column pages, delivery claim softened. GSTIN checksum verified valid (live GST portal check still for the owner).
- NOT applied (needs owner facts): model-level specs, "POS and Airmeto" wording, year/date/version (owner said no year), delivery/bulk/response-time claims, service area, establishment year, brand-authorisation check.
- v5.6 (`catalog/brother-based/metrix-catalogue-v5-6.*`): "Share your purchase list (BOQ)" everywhere; page 2 and last page re-spaced on an 8 mm rhythm; step 3 text "We source products as per approved specifications."; renames from the final review (bearings, castors, safety, lubricants, tools, page-4 title Hydraulics, Sealing, Rubber & PTFE, Finolex first, Camlock moved to hoses, duplicates removed); footer moved up (about 5 mm from the edge); images trimmed to fill tiles and PDF exported without image downsampling (6 MB). NOT done: photo replacements (list in /mnt/project-files/metrix-catalogue/v5-6/photos-to-replace.md), HiKOKI logo, bleed/CMYK (owner: only after approval).
- FINAL print package (2026-12-21): `catalog/final/` and /mnt/project-files/metrix-catalogue/FINAL-print/: CMYK and RGB print PDFs with 3 mm bleed (216x303, trim/bleed boxes set), A4 screen PDF with live links, editable PPTX, PRINT-ORDER-SHEET.md. Last-page disclaimer line removed and page re-spaced. tocmyk.py fixed for recursive form XObjects. Awaiting owner approval; 14 photos still to replace (photos-to-replace.md).
- 2026-12-21: website corrected to metrixenterprises.in (owner confirmed; .com was wrong). Final package rebuilt with .in in all 9 places and the clickable links. Rebuild with catalog/source/scripts/make_final.sh. Brand-kit templates under brand/ still show .com placeholders (not catalogue files).
- 2026-12-21: every other .com replaced by metrixenterprises.in: brand-kit templates (business card back, letterhead, email signature: sources, PDFs, PNGs, kit folder and zip), catalogue source HTML, business.md. Old draft catalogues (v3, v4, v5 to v5.5) in the repo still show .com; they are superseded.

### 2026-12-23
- Visiting card: owner's brother said the images were not sharp. Design unchanged; logos/photos now upscaled 2x with light sharpening at build time, new 1200 dpi PNG/JPG (4204 x 2409), 4K and with-bleed images; old 600 dpi PNGs replaced.

### 2026-12-21
- Visiting card FINAL: owner chose version 2 (front I + back J). Rebuilt at the Indian standard 3.5 × 2 in (89 × 51 mm) with metrixenterprises.in; delivered CMYK/RGB print PDFs with 3 mm bleed, crop marks, screen PDF, editable PPTX and Full HD images in `visiting-card/final/` (builder `source/final_card.py`).
- Visiting card: rebuilt to match the final catalogue (catalogue icons, tagline "Industrial Hardware Supplies & Engineering Solutions", website metrixenterprises.com without www, new R.B. House address). Two initial fronts (H = split layout, I = catalogue-cover style) and back J (Navy, brand tiles, 8 real product photos from the catalogue). Review files in `visiting-card/review/png/`; waiting for owner's pick.
- 2026-12-21: catalogue v5.7 final package in `catalog/final-v5-7/` (CMYK/RGB 3 mm-bleed PDFs, screen PDF, PPTX, order sheet, 277 product images in original quality, README). v5.6 kept in `catalog/final/`. Builders: `bro_rebuild_v57.py`, `make_final_v57.sh`, `export_images_v57.py`.
- 2026-12-23: print-shop-safe v5.7 PDF in `catalog/final-v5-7-print-shop/` (builder `make_print_safe.py`, D-030). CMYK TIFF backup pages are only in project files (FINAL-v5-7-PRINT-SHOP). Not yet confirmed by the print shop.
