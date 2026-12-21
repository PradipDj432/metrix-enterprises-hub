#!/bin/bash
# Builds the final package: screen A4 PDF, print RGB + CMYK PDFs (3 mm bleed), editable PPTX.
# Needs /tmp/bro (model.json, items.json, texts.json, x/ = unzipped brother docx) -- see references/brother-catalogue/
set -e
S=$(cd "$(dirname "$0")" && pwd); O=/tmp/bro/out; B=METRIX_ENTERPRISES_Industrial_Product_Catalogue
F='pdf:impress_pdf_Export:{"ReduceImageResolution":{"type":"boolean","value":"false"},"UseLosslessCompression":{"type":"boolean","value":"false"},"Quality":{"type":"long","value":"95"}}'
python3 $S/bro_rebuild.py; BLEED=1 python3 $S/bro_rebuild.py
cd $O; soffice --headless --convert-to "$F" metrix-catalogue-v5-6.pptx >/dev/null 2>&1; soffice --headless --convert-to "$F" metrix-catalogue-v5-6-print.pptx >/dev/null 2>&1
python3 - <<'PY'
import pikepdf
mm=72/25.4
def boxes(pdf):
    for pg in pdf.pages:
        mb=[float(x) for x in pg.MediaBox]; pg.BleedBox=pikepdf.Array(mb); pg.TrimBox=pikepdf.Array([mb[0]+3*mm,mb[1]+3*mm,mb[2]-3*mm,mb[3]-3*mm])
p=pikepdf.open('metrix-catalogue-v5-6-print.pdf'); boxes(p); p.docinfo['/Title']='Metrix Enterprises – Product Catalogue (print, RGB, 3 mm bleed)'; p.save('print-rgb.pdf')
PY
python3 $S/tocmyk.py print-rgb.pdf print-cmyk0.pdf
python3 - <<'PY'
import pikepdf
mm=72/25.4
p=pikepdf.open('print-cmyk0.pdf')
for pg in p.pages:
    mb=[float(x) for x in pg.MediaBox]; pg.BleedBox=pikepdf.Array(mb); pg.TrimBox=pikepdf.Array([mb[0]+3*mm,mb[1]+3*mm,mb[2]-3*mm,mb[3]-3*mm])
p.save('print-cmyk.pdf')
PY
D=/mnt/project-files/metrix-catalogue/FINAL-print; mkdir -p $D
cp print-cmyk.pdf $D/${B}_PRINT_CMYK_3mm-bleed.pdf; cp print-rgb.pdf $D/${B}_PRINT_RGB_3mm-bleed.pdf
cp metrix-catalogue-v5-6.pdf $D/${B}_SCREEN_A4.pdf; cp metrix-catalogue-v5-6.pptx $D/${B}_EDITABLE.pptx
