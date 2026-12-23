# Decisions

A log of choices and why. Add new decisions at the bottom with the next number. Never delete an old one: if it changes, add a new decision that replaces it and set the old one's status to `Replaced by D-xxx`.

**Status values:** `Accepted` (owner agreed) · `Proposed` (suggested, not confirmed by the owner yet) · `Replaced by D-xxx`

---

## D-001 — One hub repo for Metrix Enterprises
- **Date:** 2026-12-08 · **Status:** Accepted
- **Decision:** Keep progress, decisions, business facts, backlog and the brand kit in `PradipDj432/metrix-enterprises-hub`, laid out like `aara-culture-hub`. It is storage only, not a site.

## D-002 — Work goes straight to `main`
- **Date:** 2026-12-08 · **Status:** Accepted (owner confirmed 2026-12-12)
- **Decision:** Commit and push directly to `main` only. No branches, pull requests or merges, because this repo is storage and not an app.

## D-003 — No secrets in the repo
- **Date:** 2026-12-08 · **Status:** Accepted
- **Decision:** Never store passwords, OTPs, bank/card numbers, API keys or logins here.

## D-004 — Logo proportion rule is stroke thickness: X · X/2 · X/4
- **Date:** 2026-12-08 · **Status:** Accepted
- **Context:** Owner asked for "logo X, METRIX X/2, ENTERPRISES X/4". First built as widths; owner clarified it means line thickness.
- **Decision:** Symbol stroke X, METRIX stroke X/2, ENTERPRISES stroke X/4. At METRIX cap 100: X = 46.29, symbol height 327.3. E bars are X/2 thick. Spacing: symbol to METRIX 2X, METRIX to ENTERPRISES X, clear space 2X.
- **Consequences:** Verified in export: 46.38 / 23.15 / 11.58.

## D-005 — ENTERPRISES in Montserrat Bold at half size
- **Date:** 2026-12-08 · **Status:** Accepted
- **Context:** Keeping Montserrat Medium would force ENTERPRISES to 82% of the METRIX height (option V1).
- **Decision:** Owner chose V2: Montserrat Bold at half the METRIX cap height, tracked to exactly the METRIX width. Medium stays for UI and captions.

## D-006 — Primary logo is a single line
- **Date:** 2026-12-08 · **Status:** Accepted
- **Decision:** Primary = symbol · METRIX · ENTERPRISES on one line. Divider line and side rules from v1 removed. Mark geometry and METRIX letterforms kept exactly.

## D-007 — Two-line horizontal logo added
- **Date:** 2026-12-08 · **Status:** Accepted
- **Decision:** Owner asked for symbol left, METRIX over ENTERPRISES right. Same strokes and spacing (2X, X), text block centred on the symbol. Files in `brand/01-logos/horizontal-two-line/`.

## D-008 — Flat colour only; v1 gradients and metallic looks dropped
- **Date:** 2026-12-08 · **Status:** Proposed
- **Decision:** Brand kit 2.0 uses flat colour only, for precision and consistency. v1 kit kept in `brand/references/`.

## D-009 — Two catalogues: 8-page print and detailed soft copy
- **Date:** 2026-12-08 · **Status:** Accepted
- **Decision:** One design system, two outputs: an 8-page A4 print catalogue (no prices) and a ~20-24 page detailed soft-copy PDF. Plan: claude.ai doc "Metrix Enterprises catalogue plan".

## D-010 — Catalogue content rules
- **Date:** 2026-12-08 · **Status:** Accepted
- **Decision:** Two-line logo (symbol left). Descriptor "Industrial Supplies and Engineering Solutions". Print the Gandhi Road address, not the GST address. Range and brands as DK Engineer's. Wording says "supplier", never "manufacturer". No year on the cover. Website added later when owner sends it.

## D-011 — Official brand logos on catalogue product pages
- **Date:** 2026-12-08 · **Status:** Accepted
- **Context:** Offered brand names as text (recommended, no trademark risk) or official logos. Owner chose official logos.
- **Decision:** Show each brand's official logo, taken from the brand's own website or media kit, never redrawn, on the category it belongs to (brands as in DK Engineer's catalogue). Product images are Claude-drawn brand-style illustrations, not copied photos.

## D-012 — Catalogue format and production
- **Date:** 2026-12-08 · **Status:** Proposed
- **Decision:** Print: A4, 8 pages (saddle stitch), 3 mm bleed, CMYK by the brand formula (full GCR; Navy = C91 M58 Y0 K58), no prices. Screen: same design at trim size, links live. Product images are Claude-drawn line illustrations in Navy and Bright Blue (`catalog/source/scripts/illus.py`). UK spelling "Catalogue".

## D-013 — Source of brand logos in the catalogue
- **Date:** 2026-12-09 · **Status:** Accepted
- **Context:** D-011 asked for official logos from brand websites, but those sites block downloads from the cloud.
- **Decision:** Use the official logos as printed in DK Engineer's catalogue (`references/dk-engineers/`), cropped and cleaned by `catalog/source/scripts/crop_logos.py`, never redrawn. Replace with a vector file from the brand's media kit when one is available.

## D-014 — Product photos in the catalogue
- **Date:** 2026-12-09 · **Status:** Accepted
- **Context:** Owner has no photos and asked for real, clear, matching photos of the exact items (replaces the illustration part of D-011/D-012).
- **Decision:** Use openly licensed photos (Unsplash License, CC BY, CC BY-SA, CC0, public domain) from Unsplash, Wikimedia Commons and Flickr via Openverse, 4 per category, cut out and graded to one style on Mist tiles (`catalog/source/scripts/photo_prep.py`). Credits in `catalog/assets/photos/credits.json`, a credits page in the detailed catalogue and a credit line on the print back cover. Owner says suppliers allow use of their product photos; these can replace any photo later.

## D-015 — Catalogue v2 not accepted
- **Date:** 2026-12-09 · **Status:** Accepted
- **Context:** Owner reviewed v2 (real photos, logos, credits) and did not like the result.
- **Decision:** Keep v2 files and sources in the hub for reference (`catalog/pdf/`, `catalog/assets/`). Do not build v3 until the owner says what to change.

## D-016: Use the owner's DK Engineer's pictures in the 8-page catalogue (2026-12-12)
Photos come from the PPTX/DOCX the owner supplied, closest picture per item, white background removed. v2 stock photos are kept in the repo for reference only. Pictures are low resolution (about 300 dpi at the sizes used); owner to send better originals if wanted.

## D-017: 8-page catalogue v3 approved (2026-12-14)
Owner said it "looks good". Approved files live in `catalog/pdf/final/`. Detailed catalogue and the website link stay on hold.

## D-018: Base the catalogue on DK's own layout (2026-12-14)
Owner (Mahesh) rejected the from-scratch v3. We now rebrand DK Engineer's editable PPTX (10 pages: cover, 8 content pages, contact page) with Metrix branding and details. Supersedes the 8-page from-scratch build for review purposes; v3 files are kept.

## D-019: Brother's catalogue rebuilt as v5 in the brand kit (2026-12-19)
Rebuilt, not patched: his Word file is flattened and cannot be edited cleanly. v5 keeps his structure, pictures and text. Margin is 12 mm on every page (kit says 20 mm for print; his product pages need the density, so we use one tighter margin throughout). Smallest text is 6.5 pt.
## D-020: v5.4 is the final catalogue candidate (2026-12-19)
Type scale: 20 / 14 / 11 / 9-10 / 7 / 6.5 pt, Montserrat Bold for headings, labels and contact values, Regular for body. Case: page and big section titles ALL CAPS; product section titles Title Case; labels sentence case; overlines caps. Website shown without www.
## D-021: Domain is metrixenterprises.in (2026-12-21)
Owner confirmed. Replaces the .com given on 12 Dec. Catalogue, links and business.md updated; brand-kit placeholders still to change.

## D-022 — Visiting card format and content
- **Date:** 2026-12-09 · **Status:** Proposed
- **Decision:** Indian standard 90 × 55 mm, 3 mm bleed, 5 mm safe area, CMYK by the brand formula, double sided. Front: two-line logo, owner name and title, descriptor, phone, email, website, GSTIN, Gandhi Road address. Back: "Brands we deal in" with 20 logos from the catalogue set (D-013) plus website and phone. Email stays Gmail until the domain email works; a domain-email version is ready. Wording "deal in", never "authorised".

## D-023 — Visiting card front: layout B (split)
- **Date:** 2026-12-09 · **Status:** Replaced by D-024
- **Context:** Owner did not like the first front (logo on white, contacts on a Navy bottom panel). Three layouts offered.
- **Decision:** Layout B: white left side with two-line logo, name, title and a contact QR (vCard); Navy right panel with phone, email, website, address, GSTIN and descriptor. Back unchanged (D-022).

## D-024 — Visiting card v3 from the owner's reference
- **Date:** 2026-12-09 · **Status:** Replaced by D-025
- **Context:** Owner sent a reference card and 8 changes.
- **Decision:** Stacked (3-line) logo; no "Proprietor"; reference-style background (diagonal split, plant skyline, gears) in brand colours only (Bright Blue replaces the reference's orange); QR opens WhatsApp (wa.me/916352471043); back keeps brand logos only, with a Navy band (slogan + GSTIN); Polyhose replaces CUMI, Champion replaces Indef. Website printed without "www" (`metrixenterprises.in`); the site should answer on both and redirect www to the bare domain. Slogan: owner picks from 4 options (default "Right Parts. Right Brands. Right Time." until chosen).

## D-025 — Visiting card: keep layout B, apply only the owner's changes
- **Date:** 2026-12-09 · **Status:** Replaced by D-026
- **Context:** Owner: "keep our one, only change what I give", not the rest of the reference.
- **Decision:** Layout B (D-023) stays. Changes: stacked logo, no "Proprietor", background art only where the reference has it (plant skyline on white, gears on Navy, diagonal stripe in the back band), QR opens WhatsApp, website without www, Polyhose for CUMI, Champion for Indef, slogan from the owner's pick. Back band shows website and phone as before.

## D-026 — Visiting card layout F
- **Date:** 2026-12-09 · **Status:** Replaced by D-027
- **Decision:** Name moves to the Navy panel above the phone; no "Scan to WhatsApp" label; website printed with www; no slogan for now; background = line-art industrial hardware (not skyline or gears alone); strict alignment (5 mm top and 50 mm bottom lines, one left edge per column). Replaces the no-www part of D-024.

## D-027 — Visiting card layout G (final grid) and descriptor
- **Date:** 2026-12-10 · **Status:** Accepted
- **Decision:** Descriptor under the logo (owner then rejected "Automation"; now "INDUSTRIAL SUPPLIES & ENGINEERING SOLUTIONS", as D-010), above the QR. Navy panel on a strict grid: 6 pt text, 4.2 mm line pitch, 4.4 mm icon column, single text edge, GSTIN label on that edge. Back: owner's brand order with Lovejoy India (rathicouplings.com) and Norton in place of Yuri.

## D-028 — Visiting card FINAL: version 2, 89 × 51 mm, metrixenterprises.in
- **Date:** 2026-12-21 · **Status:** Accepted (owner: "i final 2nd one")
- **Decision:** Front = catalogue-cover style (two-line logo, tagline "Industrial Hardware Supplies & Engineering Solutions", WhatsApp QR in the Navy/Blue corner, two-column contacts with the catalogue icons, R.B. House address). Back = Navy, 20 brand logos on white tiles, 8 product photos from the catalogue. Size 3.5 × 2 in (89 × 51 mm), the standard at Indian printers, with 3 mm bleed. Website **metrixenterprises.in** (owner: ".in, not .com"). Replaces D-027.

## D-029 — Catalogue v5.7 (owner review, 2026-12-21)
Pages 3-4: 5 photos per row (10 per section), bigger photos; the 2 removed tiles per section moved to Additional products (weak photos or duplicates first). Additional products 4+ and Materials 5 in every section. Page titles 17 pt (was 20). Body text, intro, additional products and materials bold; disclaimers and notes stay regular. Equal section spacing. Replaces v5.6 as the current final; v5.6 kept in `catalog/final/`. New items Float valves, Y-strainers, Hand pumps, Hydraulic power packs, Hydraulic accumulators and the PTFE fillers need owner confirmation.

## D-030 — Print-shop-safe catalogue files (2026-12-23)
The printer's software could not open the v5.7 CMYK PDF. It was PDF 1.7 with live variable Montserrat fonts, transparency and RGB photos. New print file: PDF 1.3 built to PDF/X-1a rules, text as curves, everything CMYK, no transparency, 600 dpi. Layout, sizes and photos unchanged. Dark-grey text now prints in black ink only so small letters stay sharp. Give printers `catalog/final-v5-7-print-shop/`, not the PRINT files in `catalog/final-v5-7/`.
