// node render_cv.js <dir> — cv_en.html / cv_es.html -> PDF (Letter) + PNG check
const { chromium } = require('playwright'); const path = require('path'); const { pathToFileURL } = require('url');
(async () => {
  const dir = path.resolve(process.argv[2]); const b = await chromium.launch();
  for (const L of ['en', 'es']) {
    const p = await b.newPage({ viewport: { width: 816, height: 1056 }, deviceScaleFactor: 1.5 });
    await p.goto(pathToFileURL(path.join(dir, `cv_${L}.html`)).href, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const ov = await p.evaluate(() => { const s = document.querySelector('.sheet'); const m = [...s.querySelectorAll('main,aside')].map(e => e.getBoundingClientRect().bottom); const f = document.querySelector('.foot').getBoundingClientRect().top; return { main: Math.round(m[0]), side: Math.round(m[1]), foot: Math.round(f), font: document.fonts.check('12px Poppins') }; });
    console.log(L, JSON.stringify(ov));
    await p.screenshot({ path: path.join(dir, `cv_${L}.png`) });
    await p.pdf({ path: path.join(dir, `cv_${L}.pdf`), format: 'Letter', printBackground: true, preferCSSPageSize: true });
  }
  await b.close();
})();
