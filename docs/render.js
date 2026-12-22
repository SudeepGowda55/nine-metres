// Takes the three pictures in docs/img, then prints the two documents and the sample order to submission/. Needs: npm i playwright. Usage: CHROME=<path> node docs/render.js
const { chromium } = require('playwright'), path = require('path'), root = path.resolve(__dirname, '..');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME }), p = await b.newPage();
  const web = 'file://' + path.join(root, 'index.html'), img = n => path.join(root, 'docs/img', n + '.jpg'), jpg = { type: 'jpeg', quality: 88 };
  await p.setViewportSize({ width: 1440, height: 810 }); await p.emulateMedia({ reducedMotion: 'reduce' });
  await p.goto(web); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(1500);
  await p.screenshot({ path: img('road-fog'), ...jpg }); await p.screenshot({ path: img('road-crop'), clip: { x: 0, y: 280, width: 1440, height: 530 }, ...jpg });
  await p.goto(web + '#order'); await p.reload(); await p.waitForTimeout(500); await p.locator('.sheet[lang=hi]').screenshot({ path: img('card-hindi'), ...jpg });
  for (const [src, out] of [['docs/idea.html', 'idea'], ['docs/deck.html', 'deck'], ['index.html#order', 'sample-order']]) {
    await p.goto('file://' + path.join(root, src)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.pdf({ path: path.join(root, 'submission', out + '.pdf'), preferCSSPageSize: true, printBackground: true });
  }
  await b.close();
})();
