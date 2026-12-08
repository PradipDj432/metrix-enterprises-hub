import sys,subprocess; sys.path.insert(0,'/tmp/src')
from render import chrome
A='../../assets'
HEAD='''<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../base.css"><style>
@page{{size:{w}mm {h}mm;margin:0}} html,body{{background:#fff;width:{w}mm;height:{h}mm;overflow:hidden}}
.pg{{position:relative;width:{w}mm;height:{h}mm;overflow:hidden;page-break-after:always}}
.abs{{position:absolute}} img{{display:block}}
.t-name{{font:700 9pt/12pt Montserrat;color:#0A2D6B}} .t-role{{font:500 7pt/10pt Montserrat;color:#6B7280}}
.t-body{{font:400 7pt/10.5pt Montserrat;color:#0A2D6B}} .t-ov{{font:700 6pt/8pt Montserrat;letter-spacing:.09em;color:#6B7280;text-transform:uppercase}}
</style></head><body>'''
def doc(name,w,h,body):
    p=f'/tmp/kit/source/html/apps/{name}.html'
    open(p,'w').write(HEAD.format(w=w,h=h)+body+'</body></html>'); return p
pieces={}
# Business card 85x55, margin 6mm
pieces['business-card-front']=(85,55,f'''<div class="pg" style="background:#0A2D6B"><img class="abs" src="{A}/m-reversed-colour.svg" style="width:24mm;left:30.5mm;top:{(55-24/1.4)/2}mm"></div>''')
pieces['business-card-back']=(85,55,f'''<div class="pg">
<img class="abs" src="{A}/h-primary.svg" style="width:42mm;left:6mm;top:6mm">
<div class="abs" style="left:6mm;bottom:6mm">
<div class="t-name">Full Name</div><div class="t-role">Position Title</div>
<div class="t-body" style="margin-top:3mm">+00 000 000 0000<br>name@metrixenterprises.com<br>metrixenterprises.com</div></div>
</div>''')
# Letterhead A4
pieces['letterhead-a4']=(210,297,f'''<div class="pg">
<img class="abs" src="{A}/h-primary.svg" style="width:60mm;left:20mm;top:20mm">
<div class="abs t-body" style="left:20mm;top:56mm;width:170mm;font-size:9pt;line-height:14pt;color:#0A2D6B">
<div class="t-ov" style="font-size:7pt;margin-bottom:6mm">08 December 2026</div>
<div style="margin-bottom:6mm">Recipient Name<br>Company<br>Address line<br>City, Postcode</div>
<div style="font:700 11pt/16pt Montserrat;margin-bottom:4mm">Subject line in Montserrat Bold 11 pt</div>
<p style="margin-bottom:4mm;color:#30333A">Body copy is set in Montserrat Regular 9 pt on a 14 pt line, ranged left, on a 170 mm measure. The text block starts 56 mm from the top edge and shares its left edge with the logo, so every element hangs from the same 20 mm margin.</p>
<p style="color:#30333A">Leave the right side open. Signatures sit at least 12 mm below the last paragraph.</p></div>
<div class="abs" style="left:20mm;right:20mm;bottom:20mm;border-top:.25mm solid #C9D3E6;padding-top:4mm;display:grid;grid-template-columns:repeat(4,1fr);gap:4mm">
<div><div class="t-ov">Metrix Enterprises</div><div class="t-body">Registered address<br>City, Postcode</div></div>
<div><div class="t-ov">Telephone</div><div class="t-body">+00 000 000 0000</div></div>
<div><div class="t-ov">Email</div><div class="t-body">info@metrixenterprises.com</div></div>
<div><div class="t-ov">Web</div><div class="t-body">metrixenterprises.com</div></div></div>
</div>''')
pieces['envelope-dl']=(220,110,f'''<div class="pg">
<img class="abs" src="{A}/h-primary.svg" style="width:50mm;left:15mm;top:15mm">
<div class="abs t-body" style="left:15mm;top:{15+50/5.329+5}mm">Registered address · City, Postcode</div>
<div class="abs" style="left:110mm;top:55mm;width:90mm;height:35mm;border:.25mm dashed #C9D3E6;display:flex;align-items:center;justify-content:center" ><span class="t-ov">Address window</span></div>
</div>''')
for n,(w,h,b) in pieces.items():
    p=doc(n,w,h,b)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu',f'--print-to-pdf=/tmp/kit/06-applications/stationery/pdf/metrix-{n}.pdf','--no-pdf-header-footer','--virtual-time-budget=3000','file://'+p],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) if __import__('os').makedirs('/tmp/kit/06-applications/stationery/pdf',exist_ok=True) is None else None
    chrome('file://'+p,f'/tmp/kit/06-applications/stationery/png/metrix-{n}.png',round(w*3.7795),round(h*3.7795),4 if w<100 else 2,False)
print('ok')
