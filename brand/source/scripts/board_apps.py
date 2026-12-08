import sys; sys.path.insert(0,'/tmp/src')
from render import page
S='../../06-applications'
sh='box-shadow:0 1px 2px rgba(10,45,107,.08),0 12px 32px rgba(10,45,107,.10)'
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"></head><body><div class="board">
<h1>Stationery</h1><p class="lead">One 20 mm margin on A4 and DL, 6 mm on the card. The horizontal logo always sits top-left and every text block hangs from the same left edge.</p>
<div style="display:grid;grid-template-columns:595px 1fr;gap:48px;align-items:start">
<div><img src="{S}/stationery/png/metrix-letterhead-a4.png" style="width:595px;display:block;{sh}"><div class="ov" style="margin-top:16px">Letterhead · A4</div></div>
<div style="display:flex;flex-direction:column;gap:48px">
<div style="display:flex;gap:32px"><div><img src="{S}/stationery/png/metrix-business-card-front.png" style="width:408px;display:block;{sh}"><div class="ov" style="margin-top:16px">Business card · front · 85 × 55 mm</div></div>
<div><img src="{S}/stationery/png/metrix-business-card-back.png" style="width:408px;display:block;{sh}"><div class="ov" style="margin-top:16px">Business card · back</div></div></div>
<div><img src="{S}/stationery/png/metrix-envelope-dl.png" style="width:848px;display:block;{sh}"><div class="ov" style="margin-top:16px">Envelope · DL 220 × 110 mm</div></div>
<div><img src="{S}/digital/metrix-email-signature.png" style="width:600px;display:block;{sh}"><div class="ov" style="margin-top:16px">Email signature · 600 px</div></div>
</div></div>
<h1 style="margin-top:96px">Website</h1><p class="lead">12-column grid, 80 px margins, 24 px gutters, 8 px spacing steps. Primary buttons are White on Navy or Navy on White; Bright Blue is the accent, never body text.</p>
<img src="{S}/digital/metrix-website-homepage.png" style="width:1472px;display:block;border-radius:8px;{sh}">
<h1 style="margin-top:96px">Social media</h1><p class="lead">96 px margins on 1080 px formats. Overline, headline, logo bottom-left. One message per post.</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">{''.join(f'<img src="{S}/social/metrix-social-post-{i}.png" style="width:100%;display:block;{sh}">' for i in (1,2,3))}</div>
<div style="display:grid;grid-template-columns:300px 1fr;gap:24px;margin-top:24px;align-items:start"><img src="{S}/social/metrix-social-story.png" style="width:300px;display:block;{sh}">
<div style="display:flex;flex-direction:column;gap:24px"><img src="{S}/social/metrix-linkedin-banner.png" style="width:100%;display:block;{sh}"><img src="{S}/social/metrix-x-header.png" style="width:100%;display:block;{sh}">
<div style="display:flex;gap:24px;align-items:center"><img src="{S}/social/metrix-social-avatar.png" style="width:120px;border-radius:50%;display:block"><img src="{S}/social/metrix-social-avatar.png" style="width:120px;border-radius:16px;display:block"><span class="ov">Profile avatar · circle and square crops</span></div></div></div>
</div></body></html>'''
open('/tmp/kit/source/html/board-applications.html','w').write(html)
page('file:///tmp/kit/source/html/board-applications.html','/mnt/project-files/metrix-brand-kit-review/stage6-applications.png')
