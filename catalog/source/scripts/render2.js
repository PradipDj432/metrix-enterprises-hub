// usage: node render2.js <html> <out.pdf> <pngDir> <wmm> <hmm>
const {chromium} = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [, , html, pdf, pngDir, wmm, hmm] = process.argv; fs.mkdirSync(pngDir, {recursive: true});
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 900, height: 1200}, deviceScaleFactor: 1.5});
  await p.goto('file://' + path.resolve(html)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.pdf({path: pdf, width: wmm + 'mm', height: hmm + 'mm', printBackground: true, preferCSSPageSize: true});
  const els = await p.$$('.pg');
  for (let i = 0; i < els.length; i++) await els[i].screenshot({path: path.join(pngDir, String(i + 1).padStart(2, '0') + '.png')});
  await b.close(); console.log('pages', els.length);
})();
