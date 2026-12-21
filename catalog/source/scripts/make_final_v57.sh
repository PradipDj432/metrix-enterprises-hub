#!/bin/bash
# v5.7 final package: screen PDF, print RGB + CMYK (3 mm bleed), PPTX, product images. Same pipeline as make_final.sh.
set -e
S=$(cd "$(dirname "$0")" && pwd); O=/tmp/bro/out; B=METRIX_ENTERPRISES_Industrial_Product_Catalogue_v5-7; N=metrix-catalogue-v5-7-review
F='pdf:impress_pdf_Export:{"ReduceImageResolution":{"type":"boolean","value":"false"},"UseLosslessCompression":{"type":"boolean","value":"false"},"Quality":{"type":"long","value":"95"}}'
python3 $S/bro_rebuild_v57.py; BLEED=1 python3 $S/bro_rebuild_v57.py
cd $O; soffice --headless --convert-to "$F" $N.pptx >/dev/null 2>&1; soffice --headless --convert-to "$F" $N-print.pptx >/dev/null 2>&1
python3 - <<'PY'
import pikepdf
mm=72/25.4
p=pikepdf.open('metrix-catalogue-v5-7-review-print.pdf')
for pg in p.pages:
    mb=[float(x) for x in pg.MediaBox]; pg.BleedBox=pikepdf.Array(mb); pg.TrimBox=pikepdf.Array([mb[0]+3*mm,mb[1]+3*mm,mb[2]-3*mm,mb[3]-3*mm])
p.docinfo['/Title']='Metrix Enterprises – Product Catalogue (print, RGB, 3 mm bleed)'; p.save('v57-print-rgb.pdf')
PY
python3 $S/tocmyk.py v57-print-rgb.pdf v57-cmyk0.pdf
python3 - <<'PY'
import pikepdf
mm=72/25.4
p=pikepdf.open('v57-cmyk0.pdf')
for pg in p.pages:
    mb=[float(x) for x in pg.MediaBox]; pg.BleedBox=pikepdf.Array(mb); pg.TrimBox=pikepdf.Array([mb[0]+3*mm,mb[1]+3*mm,mb[2]-3*mm,mb[3]-3*mm])
p.save('v57-print-cmyk.pdf')
PY
D=/mnt/project-files/metrix-catalogue/FINAL-v5-7; rm -rf $D; mkdir -p $D
cp v57-print-cmyk.pdf $D/${B}_PRINT_CMYK_3mm-bleed.pdf; cp v57-print-rgb.pdf $D/${B}_PRINT_RGB_3mm-bleed.pdf
cp $N.pdf $D/${B}_SCREEN_A4.pdf; cp $N.pptx $D/${B}_EDITABLE.pptx
