const { chromium } = require('playwright');
(async () => {
  const [hp, pdf] = process.argv.slice(2);
  const b = await chromium.launch();
  const pg = await b.newPage();
  await pg.goto('file://' + hp, { waitUntil: 'networkidle' });
  await pg.pdf({ path: pdf, format: 'A4', printBackground: true, margin: { top: '12mm', bottom: '12mm', left: '12mm', right: '12mm' } });
  await b.close();
})();
