import sys,os; sys.path.insert(0,'/tmp/src')
from apps_digital import build, ico, A, P
# ---------- Packaging: flat panels, true proportions (shipping carton 400x300x250 mm, scale 1.6 px/mm)
k=1.6
def panel(w,h,bg,inner,label):
    return f'<div><div style="width:{w*k}px;height:{h*k}px;background:{bg};position:relative;overflow:hidden;box-shadow:0 1px 0 #E1E3E6,0 0 0 1px #E1E3E6">{inner}</div><div class="ov" style="color:#6B7280;margin-top:16px">{label}</div></div>'
front=panel(400,250,'#FFFFFF',f'''<img src="{A}/h-primary.svg" style="position:absolute;width:{240*k}px;left:{80*k}px;top:{(125-240/5.329/2-20)*k}px">
<div style="position:absolute;left:0;right:0;bottom:0;height:{40*k}px;background:#0A2D6B;display:flex;align-items:center;justify-content:center;font:600 18px Montserrat;color:#C9D3E6;letter-spacing:.09em">METRIXENTERPRISES.COM</div>''','Carton front · 400 × 250 mm')
side=panel(300,250,'#0A2D6B',f'''<img src="{A}/m-reversed-colour.svg" style="position:absolute;width:{110*k}px;left:{95*k}px;top:{(125-110/1.4/2-20)*k}px">
<div style="position:absolute;left:0;right:0;bottom:0;height:{40*k}px;display:flex;align-items:center;justify-content:center;gap:40px">{ico("supply-chain","#C9D3E6",28)}{ico("reliability","#C9D3E6",28)}{ico("logistics","#C9D3E6",28)}</div>''','Carton side · 300 × 250 mm')
top=panel(400,300,'#FFFFFF',f'''<img src="{P}/patterns/svg/metrix-pattern-lattice-light.svg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:absolute;left:0;right:0;top:{(150-24)*k}px;height:{48*k}px;background:#0A2D6B;display:flex;align-items:center;gap:{40*k}px;padding-left:{20*k}px">{''.join(f'<img src="{A}/w-reversed-colour.svg" style="height:{13*k}px">' for _ in range(5))}</div>''','Carton top · 400 × 300 mm · 48 mm tape')
label=panel(100,150,'#FFFFFF',f'''<div style="position:absolute;inset:{6*k}px">
<img src="{A}/h-primary.svg" style="width:{60*k}px">
<div style="height:1px;background:#C9D3E6;margin:{5*k}px 0"></div>
<div class="ov" style="color:#6B7280;font-size:9px">From</div><div style="font:500 11px/15px Montserrat;color:#0A2D6B;margin-bottom:{4*k}px">Metrix Enterprises<br>Registered address, City</div>
<div class="ov" style="color:#6B7280;font-size:9px">To</div><div style="font:700 13px/18px Montserrat;color:#0A2D6B">Recipient Name<br><span style="font-weight:500;font-size:11px">Address line, City, Postcode</span></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:{28*k}px;background:repeating-linear-gradient(90deg,#0A2D6B 0 2px,#fff 2px 4px,#0A2D6B 4px 7px,#fff 7px 9px)"></div>
<div class="ov" style="position:absolute;left:0;bottom:{30*k}px;color:#6B7280;font-size:9px">Ref · MX-000000</div></div>''','Shipping label · 100 × 150 mm')
seal=panel(60,60,'#0A2D6B',f'<img src="{A}/m-reversed-colour.svg" style="position:absolute;width:{40*k}px;left:{10*k}px;top:{(30-40/1.4/2)*k}px">','Seal sticker · 60 × 60 mm')
prod=panel(120,180,'#0A2D6B',f'''<img src="{P}/illustrations/svg/metrix-illustration-supergraphic.svg" style="position:absolute;left:0;top:0;width:100%;height:{85*k}px;object-fit:cover;object-position:75% 0">
<div style="position:absolute;left:{10*k}px;right:{10*k}px;top:{97*k}px"><div class="ov" style="color:#C9D3E6;font-size:10px">Product line</div><div style="font:700 20px/26px Montserrat;color:#fff;margin-top:8px;white-space:nowrap">Product Name</div></div>
<img src="{A}/h-reversed-colour.svg" style="position:absolute;left:{10*k}px;bottom:{10*k}px;width:{70*k}px">''','Product box front · 120 × 180 mm')
body=f'''<div class="board" style="width:1600px"><h1>Packaging</h1><p class="lead">White and Navy only, one logo per face, 20 mm minimum margins. The horizontal logo on long faces, the symbol on short faces. Panels shown at true proportion.</p>
<div style="display:flex;gap:48px;align-items:flex-start;margin-bottom:56px">{front}{side}{label}</div>
<div style="display:flex;gap:48px;align-items:flex-start">{top}{prod}{seal}</div></div>'''
build('packaging-system',body,1600,0,'packaging',1,True)
# ---------- Photography direction
frames=[('People at work','Real staff, natural posture, eye level. Hands and tools in focus.'),('Operations','Warehouses, lines, fleets. Strong one-point perspective, symmetry.'),('Structure','Architecture and detail. Repeating lines, 45° angles, clean geometry.'),('Partnership','Two people, one task. Collaboration, not posed handshakes.'),('Precision','Close-ups of measurement, data, components. Shallow depth of field.'),('Scale','Wide aerials of networks, ports, roads. Calm, cool daylight.')]
fr=''.join(f'<div class="card" style="overflow:hidden"><div style="height:260px;background:linear-gradient(135deg,#1F3A6E,#0A2D6B 55%,#041430);position:relative"><svg style="position:absolute;inset:0" width="100%" height="100%"><line x1="33.33%" y1="0" x2="33.33%" y2="100%" stroke="#C9D3E6" stroke-opacity=".35"/><line x1="66.66%" y1="0" x2="66.66%" y2="100%" stroke="#C9D3E6" stroke-opacity=".35"/><line y1="33.33%" x1="0" y2="33.33%" x2="100%" stroke="#C9D3E6" stroke-opacity=".35"/><line y1="66.66%" x1="0" y2="66.66%" x2="100%" stroke="#C9D3E6" stroke-opacity=".35"/></svg><div class="ov" style="position:absolute;left:24px;bottom:20px;color:#C9D3E6">Photo placeholder · {i+1:02d}</div></div><div style="padding:24px"><div style="font:700 18px/24px Montserrat;color:#0A2D6B">{t}</div><div style="font:400 14px/22px Montserrat;color:#4B505A;margin-top:8px">{d}</div></div></div>' for i,(t,d) in enumerate(frames))
rule=lambda c,t: f'<div style="display:flex;gap:12px;font:400 15px/24px Montserrat;color:#30333A;padding:12px 0;border-top:1px solid #E1E3E6"><b style="color:{c};font-weight:700;width:16px">{"✓" if c=="#0A7A3D" else "✕"}</b><span>{t}</span></div>'
do=''.join(rule('#0A7A3D',t) for t in ['Cool, neutral daylight. Slight lift to blues, true whites.','Clean, uncluttered backgrounds with clear negative space for type.','Real places and people from the business.','Logo on photos only over calm areas, or on a Navy band.'])
dont=''.join(rule('#C0221B',t) for t in ['Warm or orange grading, heavy filters, HDR.','Generic stock handshakes, staged smiles, clip-art.','Busy backgrounds behind the logo or text.','Tinting photos in Bright Blue or adding gradients and glows.'])
treat=f'''<div class="card" style="overflow:hidden;position:relative;height:360px;background:linear-gradient(135deg,#4B6EA8,#1F3A6E)"><div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,45,107,.92) 0,rgba(10,45,107,.92) 45%,rgba(10,45,107,0) 75%)"></div>
<div style="position:absolute;left:48px;top:48px;width:420px"><div class="ov" style="color:#C9D3E6">Overlay treatment</div><div style="font:700 36px/44px Montserrat;color:#fff;margin-top:16px">Navy at 92% across the text side, fading to clear.</div></div>
<img src="{A}/h-reversed-colour.svg" style="position:absolute;left:48px;bottom:48px;width:240px"></div>'''
body=f'''<div class="board"><h1>Photography direction</h1><p class="lead">Honest, structured and calm. Photos show real work and real places, composed on clear lines that echo the 45° grid of the mark. Placeholders below show subject and framing; replace them with commissioned photography.</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">{fr}</div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px;margin-top:24px">
<div class="card" style="padding:32px"><div class="ov" style="color:#0A7A3D;margin-bottom:8px">Do</div>{do}</div>
<div class="card" style="padding:32px"><div class="ov" style="color:#C0221B;margin-bottom:8px">Don't</div>{dont}</div>{treat}</div></div>'''
build('photography-direction',body,1600,0,'photography',1,True)
print('ok')
