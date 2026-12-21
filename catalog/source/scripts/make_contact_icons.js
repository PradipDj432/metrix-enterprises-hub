const { chromium } = require('playwright');
const P = {
 phone: '<path d="M7 2.5 H17 V21.5 H7 Z"/><path d="M11 18 H13"/>',
 mail: '<path d="M2.5 5 H21.5 V19 H2.5 Z"/><path d="M2.5 6 L12 13.5 L21.5 6"/>',
 web: '<circle cx="12" cy="12" r="9.5"/><path d="M2.5 12 H21.5"/><path d="M12 2.5 C8 7 8 17 12 21.5 C16 17 16 7 12 2.5"/>',
 pin: '<path d="M12 21.5 C12 21.5 5 15 5 9.5 A7 7 0 0 1 19 9.5 C19 15 12 21.5 12 21.5 Z"/><circle cx="12" cy="9.5" r="3"/>',
 gst: '<path d="M5 2.5 H19 V21.5 H5 Z"/><path d="M8.5 8 H15.5"/><path d="M8.5 12 H15.5"/><path d="M8.5 16 H12.5"/>',
 user: '<circle cx="12" cy="8" r="4.2"/><path d="M3.5 21.5 C3.5 16 7.5 13.5 12 13.5 C16.5 13.5 20.5 16 20.5 21.5"/>',
};
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 300, height: 300 }, deviceScaleFactor: 2 });
  for (const [col, hex] of [['blue', '#007BFF'], ['white', '#FFFFFF']]) for (const [n, d] of Object.entries(P)) {
    await pg.setContent(`<body style="margin:0;background:transparent"><svg id=s viewBox="0 0 24 24" width=256 height=256 fill=none stroke="${hex}" stroke-width=2.8 stroke-linecap=square stroke-linejoin=miter>${d}</svg>`);
    await (await pg.$('#s')).screenshot({ path: `${n}-${col}.png`, omitBackground: true });
  }
  await b.close();
})();
