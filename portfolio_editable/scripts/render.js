// Renders build/index.html to PNG shots and/or the PDF.
// Usage: node scripts/render.js [build-folder] [both|shots|pdf]
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

(async () => {
  const dir = path.resolve(process.argv[2] || 'build');
  const mode = process.argv[3] || 'both';
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto(pathToFileURL(path.join(dir, 'index.html')).href, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForFunction(() => document.body.dataset.ready === '1', null, { timeout: 20000 });
  const fam = await page.evaluate(() => document.fonts.check('700 40px Poppins'));
  console.log('poppins loaded:', fam);
  if (mode !== 'pdf') {
    const shots = path.join(dir, 'shots');
    fs.mkdirSync(shots, { recursive: true });
    const els = await page.$$('.page');
    for (let i = 0; i < els.length; i++) {
      await els[i].screenshot({ path: path.join(shots, `p${String(i + 1).padStart(2, '0')}.png`) });
    }
    console.log('shots', els.length, '->', shots);
  }
  if (mode !== 'shots') {
    const out = path.join(dir, 'Andrea_Bonilla_Portfolio_2026.pdf');
    await page.pdf({ path: out, width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true });
    console.log('pdf ->', out);
  }
  await browser.close();
})();
