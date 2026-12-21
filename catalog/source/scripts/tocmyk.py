"""Convert the Chrome RGB print PDF to CMYK with the brand's own CMYK formula (full GCR,
same as brand/source/scripts/tokens.py cmyk()). Keeps text and vectors live.
Navy #0A2D6B -> C91 M58 Y0 K58 (total ink 207%), Bright Blue #007BFF -> C100 M52 Y0 K0.
usage: python3 tocmyk.py in.pdf out.pdf"""
import sys, pikepdf
from pikepdf import Operator

def cmyk(r, g, b):
    k = 1 - max(r, g, b)
    if k >= 0.9999: return (0, 0, 0, 1)
    return ((1-r-k)/(1-k), (1-g-k)/(1-k), (1-b-k)/(1-k), k)

def convert(stream_owner, pdf):
    out = []
    for operands, op in pikepdf.parse_content_stream(stream_owner):
        o = str(op)
        if o in ('rg', 'RG'):
            c = [round(v, 4) for v in cmyk(*[float(x) for x in operands])]
            out.append((c, Operator('k' if o == 'rg' else 'K')))
        elif o in ('g', 'G'):
            out.append(([0, 0, 0, round(1-float(operands[0]), 4)], Operator('k' if o == 'g' else 'K')))
        else:
            out.append((operands, op))
    return pikepdf.unparse_content_stream(out)

def main(src, dst):
    pdf = pikepdf.open(src)
    for page in pdf.pages:
        page.contents_coalesce()
        page.Contents.write(convert(page, pdf))
        if '/Group' in page.obj: page.obj.Group.CS = pikepdf.Name.DeviceCMYK
        seen = set()
        def forms(res):
            for _, x in (res.get('/XObject', {}) or {}).items():
                if x.get('/Subtype') == '/Form':
                    if x.objgen in seen: continue
                    seen.add(x.objgen)
                    x.write(convert(x, pdf));
                    if '/Group' in x: x.Group.CS = pikepdf.Name.DeviceCMYK
                    forms(x.get('/Resources', {}))
        forms(page.Resources)
    pdf.docinfo['/Title'] = 'Metrix Enterprises · Product Catalogue (print, CMYK, 3 mm bleed)'
    pdf.docinfo['/Author'] = 'Metrix Enterprises'
    pdf.save(dst)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
