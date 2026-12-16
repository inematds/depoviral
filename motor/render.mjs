// node motor/render.mjs <cena.js> <saida.mp4> [t1,t2,... → só quadros]
import { chromium } from 'playwright'; import { spawn } from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const [, , cena, saida, qs] = process.argv, aqui = path.dirname(fileURLToPath(import.meta.url)), tmp = path.resolve(path.dirname(cena), `.palco-${process.pid}.html`);
fs.writeFileSync(tmp, fs.readFileSync(path.join(aqui, 'palco.html'), 'utf8').replace('DADOS', 'file://' + path.resolve(cena)));
const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }), pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
let erro = null; pg.on('pageerror', e => { erro = e; });
try {
  await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.load('100px M').then(f => { if (!f.length) throw Error('fonte da manchete não carregou'); }));
  const { dur, fps } = await pg.evaluate(() => ({ dur: CENA.dur, fps: CENA.fps }));
  if (qs) for (const t of qs.split(',')) { await pg.evaluate(t => render(t), +t); await pg.screenshot({ path: `${saida}-${t}.jpg`, type: 'jpeg', quality: 80 }); }
  else {
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', saida], { stdio: ['pipe', 'inherit', 'inherit'] });
    const n = Math.round(dur * fps);
    for (let i = 0; i < n; i++) { await pg.evaluate(t => render(t), i / fps); const q = await pg.screenshot({ type: 'jpeg', quality: 92 }); if (!ff.stdin.write(q)) await new Promise(r => ff.stdin.once('drain', r)); if (i % 600 === 0) console.log(`${i}/${n}`); }
    ff.stdin.end(); const cod = await new Promise(r => ff.on('close', r)); if (cod) throw Error('ffmpeg ' + cod);
  }
  if (erro) throw erro; console.log('ok', saida);
} finally { await b.close(); fs.rmSync(tmp, { force: true }); }
