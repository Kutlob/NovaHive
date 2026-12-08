// Renders the kit PDF and the EP01 thumbnail PNG. Run: node render.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(__dirname, 'starter_kit.html'));
  await page.pdf({ path: path.join(__dirname, 'AI_Side_Hustle_Starter_Kit.pdf'), format: 'A4', printBackground: true });
  const thumb = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  const ep = path.join(__dirname, '..', 'episodes', 'EP01-first-digital-product');
  await thumb.goto('file://' + path.join(ep, 'thumbnail.html'));
  await thumb.screenshot({ path: path.join(ep, 'thumbnail.png') });
  await browser.close();
  console.log('Rendered PDF and thumbnail');
})();
