// node render_cover.js <dir> — cover_en.html / cover_es.html -> PDF (Letter) + PNG check
const { chromium } = require('playwright'); const path = require('path'); const { pathToFileURL } = require('url');
(async () => {
  const dir = path.resolve(process.argv[2]); const b = await chromium.launch();
  for (const L of ['en', 'es']) {
    const p = await b.newPage({ viewport: { width: 816, height: 1056 }, deviceScaleFactor: 1.5 });
    await p.goto(pathToFileURL(path.join(dir, `cover_${L}.html`)).href, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => ({
      text: Math.round(document.querySelector('.letter').getBoundingClientRect().bottom),
      att: Math.round(document.querySelector('.att').getBoundingClientRect().top),
      strip: document.querySelector('.strip').scrollWidth <= 816,
      font: document.fonts.check('12px Poppins') }));
    console.log(L, JSON.stringify(r), r.text < r.att - 20 ? 'fits' : 'OVERFLOW');
    await p.screenshot({ path: path.join(dir, `cover_${L}.png`) });
    await p.pdf({ path: path.join(dir, `cover_${L}.pdf`), format: 'Letter', printBackground: true, preferCSSPageSize: true });
  }
  await b.close();
})();
