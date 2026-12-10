// Takes the preview screenshots used by the slider on /concepts/ (dist/concepts/shots/).
// Run after `python3 build.py` whenever a design changes:
//   PLAYWRIGHT_CORE=/path/to/node_modules/playwright-core CHROME=/path/to/chrome node tools/screenshots.js
// PLAYWRIGHT_CORE defaults to the "playwright-core" package; CHROME defaults to Playwright's own browser.
const path = require('path');
const fs = require('fs');
const { chromium } = require(process.env.PLAYWRIGHT_CORE || 'playwright-core');

const concepts = path.join(__dirname, '..', 'dist', 'concepts');
const out = path.join(concepts, 'shots');
const sizes = { desktop: { width: 1440, height: 900 }, phone: { width: 390, height: 844 } };

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ['--no-sandbox'] });
  const pages = fs.readdirSync(concepts).filter((f) => /^\d\d-.+\.html$/.test(f));
  for (const [kind, viewport] of Object.entries(sizes)) {
    const page = await browser.newPage({ viewport, reducedMotion: 'reduce' });
    for (const file of pages) {
      await page.goto('file://' + path.join(concepts, file), { waitUntil: 'networkidle' });
      // The demo bar and design switcher are not part of the design itself.
      await page.addStyleTag({ content: '.demo-bar,.switcher{display:none!important}' });
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(300);
      const name = `${file.slice(0, 2)}-${kind}.jpg`;
      await page.screenshot({ path: path.join(out, name), type: 'jpeg', quality: 80 });
      console.log('saved', name);
    }
    await page.close();
  }
  await browser.close();
})();
