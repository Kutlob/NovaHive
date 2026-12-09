// Renders EP02 thumbnail and the Hustle Scorecard PDF. Run: node render.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const t = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await t.goto('file://' + path.join(__dirname, 'thumbnail.html'));
  await t.screenshot({ path: path.join(__dirname, 'thumbnail.png') });
  const s = await b.newPage();
  await s.goto('file://' + path.join(__dirname, 'scorecard', 'scorecard.html'));
  await s.pdf({ path: path.join(__dirname, 'scorecard', 'Hustle_Scorecard.pdf'), format: 'A4', landscape: true, printBackground: true });
  await b.close();
  console.log('Rendered thumbnail.png and scorecard/Hustle_Scorecard.pdf');
})();
