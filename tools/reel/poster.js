// Renders a still (a Reels/Shorts cover or a thumbnail) with the reel fonts, colours and helpers.
// Usage: node poster.js <poster.json> <out.png> [--media dir]
// A tile's src can be a photo, or a clip with "at" (seconds) for the frame to use.
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

(async () => {
  const [specPath, out] = process.argv.slice(2);
  const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
  const mi = process.argv.indexOf('--media');
  const media = mi > 0 ? process.argv[mi + 1] : path.join(path.dirname(specPath), 'media');
  const cfg = { width: spec.width || 1080, height: spec.height || 1920, fps: 30, scenes: [], music: { bpm: 120 }, map: spec.map };
  cfg.fontDir = 'file://' + path.join(__dirname, 'node_modules/@fontsource');
  cfg.logo = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, 'assets/logo-mark.png')).toString('base64');
  if (cfg.map && !cfg.map.shapes) cfg.map.shapes = JSON.parse(fs.readFileSync(path.join(__dirname, cfg.map.outline || 'assets/map-ts-ap.json'))).shapes;

  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'poster-'));
  const imgs = {};
  for (const t of spec.tiles || []) {
    const key = t.at !== undefined ? `${t.src}@${t.at}` : t.src;
    if (imgs[key]) continue;
    let file = path.join(media, t.src);
    if (/\.(mp4|mov|webm)$/i.test(t.src)) {
      const still = path.join(tmp, `${Object.keys(imgs).length}.png`);
      execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(t.at ?? 0), '-i', file, '-frames:v', '1', still]);
      file = still;
    }
    const mime = /\.png$/i.test(file) ? 'image/png' : 'image/jpeg';
    imgs[key] = `data:${mime};base64,` + fs.readFileSync(file).toString('base64');
  }

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: cfg.width, height: cfg.height }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'reel.html'));
  await page.evaluate((c) => window.setup(c), cfg);
  const url = await page.evaluate(([s, im]) => window.poster(s, im), [spec, imgs]);
  fs.writeFileSync(out, Buffer.from(url.split(',')[1], 'base64'));
  await browser.close();
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('wrote', out);
})();
