// Prints the two documents and the sample order to submission/. Needs: npm i playwright. Usage: CHROME=<path> node docs/render.js
const { chromium } = require('playwright'), path = require('path'), root = path.resolve(__dirname, '..');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME }), p = await b.newPage();
  for (const [src, out] of [['docs/idea.html', 'idea'], ['docs/deck.html', 'deck'], ['index.html#order', 'sample-order']]) {
    await p.goto('file://' + path.join(root, src)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.pdf({ path: path.join(root, 'submission', out + '.pdf'), preferCSSPageSize: true, printBackground: true });
  }
  await b.close();
})();
