// node art/build.mjs  -> build/pack/art*.webp + build/art.json (where each picture sits)
import fs from 'node:fs';
import { createCanvas, sprites } from './lib.mjs';
import { loadImage } from '@napi-rs/canvas';
await import('./marks.mjs'); await import('./scenes.mjs'); await import('./street.mjs'); await import('./shops.mjs'); await import('./fashion.mjs'); if (fs.existsSync(new URL('./renders.mjs', import.meta.url))) await import('./renders.mjs');
const N = 2048, PAD = 6, pages = [], rects = {}; for (const s of sprites) if (s.img) { const im = await loadImage(s.img); s.image = im; }
const order = [...sprites].sort((a, b) => b.h - a.h || b.w - a.w);
class Page { constructor() { this.c = createCanvas(N, N); this.x = this.c.getContext('2d'); this.free = [[0, 0, N, N]]; } // guillotine packing, best short side
  put(w, h) { let b = -1, bs = 1e9; this.free.forEach(([, , fw, fh], i) => { if (w <= fw && h <= fh) { const s = Math.min(fw - w, fh - h); if (s < bs) { bs = s; b = i; } } }); if (b < 0) return null; const [x, y, fw, fh] = this.free.splice(b, 1)[0]; if (fw - w > fh - h) this.free.push([x + w, y, fw - w, fh], [x, y + h, w, fh - h]); else this.free.push([x, y + h, fw, fh - h], [x + w, y, fw - w, h]); return [x, y]; } }
for (const s of order) {
  const w = s.w + PAD * 2, h = s.h + PAD * 2; let at = null, k = 0; for (; k < pages.length && !(at = pages[k].put(w, h)); k++); if (!at) { pages.push(new Page()); k = pages.length - 1; at = pages[k].put(w, h); }
  const c = createCanvas(s.w, s.h), x = c.getContext('2d'); if (s.image) x.drawImage(s.image, 0, 0, s.w, s.h); else s.draw(x, s.w, s.h); const [px, py] = [at[0] + PAD, at[1] + PAD], P = pages[k].x;
  if (s.full) { P.drawImage(c, 0, 0, 1, s.h, px - PAD, py, PAD, s.h); P.drawImage(c, s.w - 1, 0, 1, s.h, px + s.w, py, PAD, s.h); P.drawImage(c, 0, 0, s.w, 1, px, py - PAD, s.w, PAD); P.drawImage(c, 0, s.h - 1, s.w, 1, px, py + s.h, s.w, PAD); }
  P.drawImage(c, px, py); rects[s.name] = [k, +(px / N).toFixed(5), +(py / N).toFixed(5), +(s.w / N).toFixed(5), +(s.h / N).toFixed(5), +(s.w / s.h).toFixed(4)];
}
fs.mkdirSync('build/pack', { recursive: true }); for (const f of fs.readdirSync('build/pack')) if (/^art\d/.test(f)) fs.unlinkSync('build/pack/' + f); let tot = 0;
await Promise.all(pages.map(async (p, i) => { const b = await p.c.encode('webp', 86); tot += b.length; fs.writeFileSync(`build/pack/art${i}.webp`, b); }));
if (process.argv.includes('--sheet')) for (let k = 0; k * 6 < pages.length; k++) { const q = createCanvas(1920, 1280), x = q.getContext('2d'); x.fillStyle = '#5a6470'; x.fillRect(0, 0, 1920, 1280); pages.slice(k * 6, k * 6 + 6).forEach((p, i) => x.drawImage(p.c, (i % 3) * 640, Math.floor(i / 3) * 640, 636, 636)); fs.writeFileSync(`_scratch/sheet${k}.jpg`, await q.encode('jpeg', 84)); }
fs.writeFileSync('build/art.json', JSON.stringify({ pages: pages.length, size: N, rects })); console.log(sprites.length, 'pictures on', pages.length, 'pages,', (tot / 1e6).toFixed(2), 'MB');
