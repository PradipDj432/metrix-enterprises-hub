"""Exports every product image used in the catalogue (original, untouched files) named by product, grouped by page and section."""
import os, sys, shutil, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bro_rebuild_v57 as R
R.adjust_model()
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
def slug(t): return re.sub(r'[^A-Za-z0-9]+', '-', t).strip('-')
rows = []
def put(folder, label, f):
    src = f if f.startswith('/') else f'{R.SRCD}/x/word/{f}'
    d = f'{OUT}/{folder}'; os.makedirs(d, exist_ok=True)
    dst = f'{d}/{slug(R.fixname(label))}{os.path.splitext(src)[1].lower()}'
    k = 2
    while os.path.exists(dst): dst = f'{d}/{slug(R.fixname(label))}-{k}{os.path.splitext(src)[1].lower()}'; k += 1
    shutil.copy(src, dst); rows.append(dst)
pn = {'2': '03', '3': '04', '4': '05', '5': '06', '6': '07'}
for pg, dd in R.MODEL.items():
    for sc in dd['secs']:
        for t in sc['tiles']:
            if t.get('file'): put(f'Page-{pn[pg]}_{slug(R.TITLE_FIX.get(sc["title"], sc["title"]))}', t['label'], t['file'])
print(len(rows))
# cover, page 2 range tiles, page 8 cards
n = 0
for i in R.I:
    if i['file'] and ((i['page'] == 0 and 'image2' in i['file']) or (i['page'] == 1 and 110 < i['y'] < 230 and i['name'].startswith('Product')) or (i['page'] == 7 and i['name'].startswith('Product') and i['w'] < 43)):
        n += 1; put('Cover-Page-02-Page-08', f"p{i['page'] + 1}-image-{n:02d}", i['file'])
print(len(rows))
