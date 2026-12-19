// node render.js <out_dir> <mode: stills|video> [ids...]
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const BUILD = __dirname;
const MUSIC = '/home/claude/examwise-media/music';
const [, , OUT, MODE, ...ONLY] = process.argv;
const content = JSON.parse(fs.readFileSync(path.join(BUILD, 'content.json'), 'utf8'));
const reels = content.reels.filter(r => !ONLY.length || ONLY.includes(r.id));
fs.mkdirSync(OUT, { recursive: true });

function musicGain(name) {
  const o = execFileSync('ffmpeg', ['-i', `${MUSIC}/${name}.m4a`, '-af', 'volumedetect', '-f', 'null', '-'], { stdio: ['ignore', 'ignore', 'pipe'] }).toString();
  return o; // unused: stderr captured below
}
function meanDb(name) {
  try { execFileSync('ffmpeg', ['-i', `${MUSIC}/${name}.m4a`, '-af', 'volumedetect', '-f', 'null', '-'], { stdio: 'pipe' }); } catch (e) { }
  const r = require('child_process').spawnSync('ffmpeg', ['-i', `${MUSIC}/${name}.m4a`, '-af', 'volumedetect', '-f', 'null', '-'], { encoding: 'utf8' });
  const m = /mean_volume: (-?[\d.]+) dB/.exec(r.stderr); return m ? parseFloat(m[1]) : -20;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(BUILD, 'reel.html'));
  await page.evaluate(() => document.fonts.ready);
  for (const r of reels) {
    const dur = await page.evaluate(r => setup(r), r);
    if (MODE === 'stills') {
      const times = r.kind === 'abcd' ? [0, 2.5, 5.2, 7, 11] : [0, 2, 4.2, 6, 9, 12, 16.5, 19, 21, 24];
      for (const t of times) {
        await page.evaluate(t => setT(t), t);
        await page.screenshot({ path: `${OUT}/${r.id}_${t}.png` });
      }
      continue;
    }
    const tmp = `${OUT}/${r.id}.noaudio.mp4`;
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '30', tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
    const n = Math.round(dur * 30);
    for (let f = 0; f < n; f++) {
      await page.evaluate(t => setT(t), f / 30);
      const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
      if (!ff.stdin.write(buf)) await new Promise(res => ff.stdin.once('drain', res));
      if (f === 15) fs.writeFileSync(`${OUT}/${r.id}-cover.jpg`, buf);
    }
    ff.stdin.end();
    await new Promise(res => ff.on('close', res));
    const gain = (-25.5 - meanDb(r.music)).toFixed(1);
    execFileSync('ffmpeg', ['-y', '-v', 'error', '-i', tmp, '-i', `${MUSIC}/${r.music}.m4a`,
      '-filter_complex', `[1:a]atrim=0:${dur},asetpts=PTS-STARTPTS,volume=${gain}dB,afade=t=in:st=0:d=0.2,afade=t=out:st=${(dur - 1.2).toFixed(2)}:d=1.2[a]`,
      '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', `${OUT}/${r.id}.mp4`]);
    fs.unlinkSync(tmp);
    console.log('done', r.id, dur + 's');
  }
  await browser.close();
})();
