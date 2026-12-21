const {chromium}=require('playwright');
function gear(){const cx=12,cy=12,n=8,ro=9.5,ri=7.2;let d='';for(let i=0;i<n;i++){const a=i*2*Math.PI/n,w=0.2,b=0.12;
 const pts=[[ri,a-w],[ro,a-b],[ro,a+b],[ri,a+w]].map(([r,t])=>[cx+r*Math.cos(t),cy+r*Math.sin(t)]);
 d+=(i?'L':'M')+pts.map(p=>p.map(v=>v.toFixed(2)).join(' ')).join('L')}
 return d+'Z'}
const P={
star:'<path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"/>',
award:'<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/><circle cx="12" cy="8" r="2.2"/>',
truck:'<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
gear:`<path d="${gear()}"/><circle cx="12" cy="12" r="3"/>`,
hand:'<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>'};
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:400,height:400}});
for(const k in P)for(const [cn,c] of [['navy','#0A2D6B'],['white','#FFFFFF']]){
 await pg.setContent(`<body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="1.5" stroke-linecap="square" stroke-linejoin="miter">${P[k]}</svg>`);
 await pg.screenshot({path:`${k}-${cn}.png`,omitBackground:true});}
await b.close()})();
