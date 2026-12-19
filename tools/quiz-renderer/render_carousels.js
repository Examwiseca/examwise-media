// node render_carousels.js <out_dir>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const OUT = process.argv[2];
const { carousels } = JSON.parse(fs.readFileSync(path.join(__dirname, 'content.json'), 'utf8'));
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + path.join(__dirname, 'carousel.html'));
  await p.evaluate(() => document.fonts.ready);
  for (const k of carousels) {
    const dir = `${OUT}/${k.id}`; fs.mkdirSync(dir, { recursive: true });
    for (let i = 0; i < k.slides.length; i++) {
      const bottom = await p.evaluate(([k, i]) => show(k, i), [k, i]);
      if (bottom > 1180) console.log('OVERFLOW', k.id, i + 1, Math.round(bottom));
      await p.screenshot({ path: `${dir}/slide-${String(i + 1).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 92 });
    }
    console.log('done', k.id);
  }
  await b.close();
})();
