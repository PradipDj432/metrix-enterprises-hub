import sys,os; sys.path.insert(0,'/tmp/src')
from render import chrome, page
from icons_def import ICONS
A='../../assets'; P='../../../05-graphic-elements'
H='<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../base.css"><style>body{background:#fff} img{display:block} .btn{display:inline-flex;align-items:center;height:56px;padding:0 32px;border-radius:8px;font:600 16px Montserrat} .ov{font:700 12px/16px Montserrat;letter-spacing:.09em;text-transform:uppercase}</style></head><body>'
def ico(n,c='#0A2D6B',s=32): return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="square" stroke-linejoin="miter">{ICONS[n]}</svg>'
OUT='/tmp/kit/06-applications'
def build(name,body,w,h,sub,scale=1,trim=False):
    p=f'/tmp/kit/source/html/apps/{name}.html'; open(p,'w').write(H+body+'</body></html>')
    os.makedirs(f'{OUT}/{sub}',exist_ok=True)
    out=f'{OUT}/{sub}/metrix-{name}.png'
    if trim: page('file://'+p,out,w,8000,scale,0)
    else: chrome('file://'+p,out,w,h,scale,False)
# ---------------- WEBSITE ----------------
feat=''.join(f'<div style="padding:40px;border:1px solid #E1E3E6;border-radius:8px">{ico(i,"#007BFF",40)}<div style="font:700 24px/32px Montserrat;color:#0A2D6B;margin:24px 0 8px">{t}</div><div style="font:400 16px/26px Montserrat;color:#4B505A">{d}</div></div>' for i,t,d in [('interconnection','Integration','One connected system across sourcing, operations and delivery.'),('supply-chain','Supply chain','Reliable flows from supplier to customer, measured at every step.'),('growth','Growth','Scalable processes that keep pace with long-term ambition.')])
stats=''.join(f'<div><div style="font:700 64px/72px Montserrat;color:#fff">{v}</div><div class="ov" style="color:#C9D3E6;margin-top:8px">{l}</div></div>' for v,l in [('25+','Years of partnership'),('1,200','Connected suppliers'),('99.8%','On-time delivery')])
web=f'''<div style="width:1440px">
<header style="height:96px;padding:0 80px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #E1E3E6">
<img src="{A}/h-primary.svg" style="height:40px">
<nav style="display:flex;gap:40px;align-items:center;font:500 15px Montserrat;color:#0A2D6B"><span>Services</span><span>Industries</span><span>About</span><span>Insights</span><span class="btn" style="background:#0A2D6B;color:#fff;height:48px;padding:0 24px">Contact us</span></nav></header>
<section style="background:#0A2D6B;height:640px;position:relative;overflow:hidden;padding:0 80px;display:flex;align-items:center">
<img src="{P}/illustrations/svg/metrix-illustration-supergraphic.svg" style="position:absolute;right:-200px;top:0;height:640px;width:1024px;object-fit:cover;object-position:right">
<div style="position:relative;width:640px"><div class="ov" style="color:#C9D3E6">Supply chain · Integration · Growth</div>
<h1 style="font:700 64px/72px Montserrat;color:#fff;margin:24px 0">Precision in<br>every link.</h1>
<p style="font:400 18px/28px Montserrat;color:#C9D3E6;max-width:520px">Metrix Enterprises connects suppliers, operations and customers into one measured, reliable system.</p>
<div style="display:flex;gap:16px;margin-top:40px"><span class="btn" style="background:#fff;color:#0A2D6B">Talk to our team</span><span class="btn" style="box-shadow:inset 0 0 0 2px #C9D3E6;color:#fff">Our services</span></div></div></section>
<section style="padding:128px 80px"><div class="ov" style="color:#6B7280">What we do</div><h2 style="font:700 48px/56px Montserrat;color:#0A2D6B;margin:16px 0 64px;max-width:760px">Three disciplines, one connected system.</h2>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">{feat}</div></section>
<section style="background:#0A2D6B;padding:96px 80px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px;position:relative;overflow:hidden">{stats}</section>
<footer style="background:#041430;padding:64px 80px;display:flex;justify-content:space-between;align-items:flex-end"><img src="{A}/h-reversed-colour.svg" style="height:40px"><div style="font:500 14px Montserrat;color:#9DABC4">© 2026 Metrix Enterprises</div></footer></div>'''
build('website-homepage',web,1440,0,'digital',1,True)
# ---------------- EMAIL SIGNATURE ----------------
sig=f'''<div style="width:600px;padding:32px;background:#fff">
<div style="font:700 16px/22px Montserrat;color:#0A2D6B">Full Name</div><div style="font:500 13px/20px Montserrat;color:#6B7280">Position Title</div>
<div style="font:400 13px/20px Montserrat;color:#0A2D6B;margin-top:12px">+00 000 000 0000 · name@metrixenterprises.com</div>
<div style="height:1px;background:#C9D3E6;margin:20px 0"></div><img src="{A}/h-primary.svg" style="width:200px"></div>'''
build('email-signature',sig,600,0,'digital',2,True)
# ---------------- SOCIAL ----------------
def post(bg,inner,logo='h-reversed-colour'):
    return f'''<div style="width:1080px;height:1080px;position:relative;overflow:hidden;background:{bg}">{inner}<img src="{A}/{logo}.svg" style="position:absolute;left:96px;bottom:96px;width:320px"></div>'''
p1=post('#0A2D6B',f'''<img src="{P}/patterns/svg/metrix-pattern-lattice-navy.svg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:absolute;left:96px;top:96px;right:96px"><div class="ov" style="color:#C9D3E6;font-size:22px;line-height:28px">Announcement</div>
<div style="font:700 96px/104px Montserrat;color:#fff;margin-top:40px">New regional<br>hub now open.</div>
<div style="font:400 32px/44px Montserrat;color:#C9D3E6;margin-top:40px;max-width:760px">Faster, connected delivery across the network.</div></div>''')
p2=post('#FFFFFF',f'''<div style="position:absolute;left:96px;top:96px;right:96px"><div style="width:72px;height:16px;background:#007BFF"></div>
<div style="font:700 72px/84px Montserrat;color:#0A2D6B;margin-top:56px">“Every link we build is measured, tested and made to last.”</div>
<div class="ov" style="color:#6B7280;font-size:22px;line-height:28px;margin-top:48px">Full Name · Managing Director</div></div>''','h-primary')
p3=post('#EAF2FF',f'''<div style="position:absolute;left:96px;top:96px;right:96px"><div class="ov" style="color:#6B7280;font-size:22px;line-height:28px">2026 performance</div>
<div style="font:700 280px/1 Montserrat;color:#0A2D6B;margin-top:56px;letter-spacing:-.02em">99.8<span style="color:#007BFF">%</span></div>
<div style="font:500 40px/52px Montserrat;color:#0A2D6B;margin-top:32px">on-time delivery across all connected suppliers.</div></div>''','h-primary')
for i,p in enumerate([p1,p2,p3],1): build(f'social-post-{i}',p,1080,1080,'social')
story=f'''<div style="width:1080px;height:1920px;position:relative;overflow:hidden;background:#0A2D6B">
<img src="{P}/illustrations/svg/metrix-illustration-supergraphic.svg" style="position:absolute;left:0;top:0;width:1080px;height:860px;object-fit:cover;object-position:70% 0">
<div style="position:absolute;left:96px;right:96px;top:980px"><div class="ov" style="color:#C9D3E6;font-size:24px;line-height:32px">Insights</div>
<div style="font:700 104px/112px Montserrat;color:#fff;margin-top:40px">Precision in every link.</div>
<div style="font:400 36px/50px Montserrat;color:#C9D3E6;margin-top:40px">How connected supply chains grow faster.</div></div>
<img src="{A}/h-reversed-colour.svg" style="position:absolute;left:96px;bottom:160px;width:360px"></div>'''
build('social-story',story,1080,1920,'social')
li=f'''<div style="width:1584px;height:396px;position:relative;overflow:hidden;background:#0A2D6B">
<img src="{P}/patterns/svg/metrix-pattern-lattice-navy.svg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:absolute;right:96px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:flex-end;text-align:right">
<div style="font:700 48px/56px Montserrat;color:#fff">Precision in every link.</div><img src="{A}/h-reversed-colour.svg" style="width:300px;margin-top:32px"></div></div>'''
build('linkedin-banner',li,1584,396,'social')
xh=li.replace('width:1584px;height:396px','width:1500px;height:500px')
build('x-header',xh,1500,500,'social')
av='<div style="width:400px;height:400px;background:#0A2D6B;display:flex;align-items:center;justify-content:center"><img src="'+A+'/m-reversed-colour.svg" style="width:260px"></div>'
build('social-avatar',av,400,400,'social',2)
print('ok')
