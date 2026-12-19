// Render a reel: node render.js <reel.json> <out.mp4> [--preview t1,t2,...] [--music music.wav] [--media dir]
// Frames are drawn by reel.html in headless Chromium and piped straight into ffmpeg.
// A reel with a "footage" block cuts real photos/clips (from --media, default <reel dir>/media) under the graphics.
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

// Decode each footage cut to JPEG frames once; reel.html then draws them under the graphics.
function prepFootage(cfg, mediaDir, work) {
  const F = cfg.footage; if (!F) return null;
  fs.rmSync(work, { recursive: true, force: true });
  const grade = F.grade ?? 'eq=contrast=1.05:saturation=1.12';
  return F.cuts.map((c, i) => {
    const src = path.resolve(mediaDir, c.src);
    const dir = path.join(work, String(i)); fs.mkdirSync(dir, { recursive: true });
    const photo = /\.(jpe?g|png|webp)$/i.test(src);
    // phone clips are WhatsApp-compressed: a light denoise, then a little sharpening before the upscale
    const vf = [photo ? null : (c.denoise ?? 'hqdn3d=1.5:1.5:4:4'), 'unsharp=5:5:0.45:5:5:0', grade].filter(Boolean);
    const args = ['-v', 'error', '-y'];
    if (photo) args.push('-i', src, '-vf', vf.join(','), '-frames:v', '1');
    else {
      const len = c.speed === 0 ? 0.04 : (c.t1 - c.t0) * (c.speed ?? 1) + 0.1;
      args.push('-ss', String(c.in ?? 0), '-i', src, '-t', String(len), '-vf', [...vf, `fps=${cfg.fps}`].join(','), '-an');
    }
    execFileSync('ffmpeg', [...args, '-q:v', '2', path.join(dir, '%05d.jpg')]);
    const n = fs.readdirSync(dir).length;
    if (!n) throw new Error(`no frames from ${c.src}`);
    return { dir, n };
  });
}

// the footage frame under output time t, or null between cuts
function footageFile(cfg, cuts, t) {
  const i = cfg.footage.cuts.findIndex((c) => t >= c.t0 && t < c.t1);
  if (i < 0) return null;
  const c = cfg.footage.cuts[i];
  const k = Math.min(cuts[i].n - 1, Math.max(0, Math.round((t - c.t0) * (c.speed ?? 1) * cfg.fps)));
  return path.join(cuts[i].dir, String(k + 1).padStart(5, '0') + '.jpg');
}

(async () => {
  const args = process.argv.slice(2);
  const cfgPath = path.resolve(args[0]);
  const out = path.resolve(args[1]);
  const opt = (name) => { const i = args.indexOf(name); return i >= 0 ? args[i + 1] : null; };
  const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
  cfg.fontDir = 'file://' + path.join(__dirname, 'node_modules/@fontsource');
  // A data URL keeps the canvas untainted so frames can be exported.
  cfg.logo = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, 'assets/logo-mark.png')).toString('base64');
  // the map layer's state outlines (from Natural Earth, see make_map.py)
  if (cfg.map && !cfg.map.shapes) cfg.map.shapes = JSON.parse(fs.readFileSync(path.join(__dirname, cfg.map.outline || 'assets/map-ts-ap.json'))).shapes;

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: cfg.width, height: cfg.height }, deviceScaleFactor: 1 });
  page.on('pageerror', (e) => { console.error('page error:', e.message); process.exit(1); });
  await page.goto('file://' + path.join(__dirname, 'reel.html'));
  console.log('setup', await page.evaluate((c) => window.setup(c), cfg));

  const work = (opt('--preview') ? path.join(out, 'footage') : out.replace(/\.mp4$/, '') + '.footage');
  const cuts = prepFootage(cfg, path.resolve(opt('--media') || path.join(path.dirname(cfgPath), 'media')), work);
  let shown;
  // hand reel.html the right footage frame before drawing time t (as a data URL so the canvas stays exportable)
  const footage = async (t) => {
    if (!cuts) return;
    const f = footageFile(cfg, cuts, t);
    if (f === shown) return;
    shown = f;
    await page.evaluate((u) => window.setFootage(u), f ? 'data:image/jpeg;base64,' + fs.readFileSync(f).toString('base64') : null);
  };

  const preview = opt('--preview');
  if (preview) {
    fs.mkdirSync(out, { recursive: true });
    for (const t of preview.split(',').map(Number)) {
      await footage(t);
      const url = await page.evaluate(([tt, i]) => window.frame(tt, i, 'image/png'), [t, Math.round(t * cfg.fps)]);
      fs.writeFileSync(path.join(out, `t${t.toFixed(2).padStart(5, '0')}.png`), Buffer.from(url.split(',')[1], 'base64'));
    }
    await browser.close();
    console.log('preview frames written to', out);
    return;
  }

  let music = opt('--music');
  if (!music) {
    music = out.replace(/\.mp4$/, '') + '.music.wav';
    execFileSync('python3', [path.join(__dirname, 'music.py'), cfgPath, music], { stdio: 'inherit' });
  }

  const ff = spawn('ffmpeg', [
    '-v', 'error', '-y',
    '-f', 'image2pipe', '-framerate', String(cfg.fps), '-c:v', 'mjpeg', '-i', '-',
    '-i', music,
    // CRF 22 keeps the film grain from bloating the file (~20 MB for 24 s).
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '22', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
    '-r', String(cfg.fps), '-g', String(cfg.fps * 2),
    // -14 LUFS for Reels/Shorts; the limiter keeps true peaks under -1 dBFS after AAC.
    // A dense mix (long drum sections) overshoots more in AAC: set music.limit lower (e.g. 0.5).
    '-af', `loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=${cfg.music?.limit ?? 0.6}:attack=0.5:release=40:level=false`,
    '-c:a', 'aac', '-b:a', '192k',
    '-shortest', '-movflags', '+faststart', out,
  ], { stdio: ['pipe', 'inherit', 'inherit'] });

  const total = Math.round(cfg.duration * cfg.fps);
  const started = Date.now();
  for (let i = 0; i < total; i++) {
    await footage(i / cfg.fps);
    const url = await page.evaluate(([t, idx]) => window.frame(t, idx), [i / cfg.fps, i]);
    const buf = Buffer.from(url.split(',')[1], 'base64');
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
    if (i % 60 === 0) console.log(`frame ${i}/${total} (${((Date.now() - started) / 1000).toFixed(0)}s)`);
  }
  ff.stdin.end();
  await new Promise((r, j) => ff.on('close', (code) => (code === 0 ? r() : j(new Error('ffmpeg exited ' + code)))));
  await browser.close();
  if (cuts) fs.rmSync(work, { recursive: true, force: true });
  console.log('wrote', out, `in ${((Date.now() - started) / 1000).toFixed(0)}s`);
})().catch((e) => { console.error(e); process.exit(1); });
