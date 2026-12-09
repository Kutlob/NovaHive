// Renders every *.html in this folder to a PNG of the same name. Run: node render.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const f of fs.readdirSync(__dirname).filter(n => n.endsWith('.html'))) {
    const square = f.includes('thumbnail');
    const p = await b.newPage({ viewport: square ? { width: 600, height: 600 } : { width: 1280, height: 720 } });
    await p.goto('file://' + path.join(__dirname, f));
    await p.screenshot({ path: path.join(__dirname, f.replace('.html', '.png')) });
    await p.close();
  }
  await b.close();
  console.log('Rendered covers');
})();
