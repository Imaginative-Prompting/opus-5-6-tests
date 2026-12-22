// Fashion pictures for the screens: a running shoe, a jeans pocket, and big moving type.
import { spr, F, text, lin, rad, rr, poly, curve, circ, rng, createCanvas } from './lib.mjs';
// ---- running shoe, side on
spr('r_sneaker', 860, 520, (c, w, h) => {
  c.save(); c.translate(0, 8); const P = (d) => new Path2D_(d);
  const sole = [[70, 398], [60, 360], [78, 338], [200, 346], [360, 356], [520, 352], [660, 340], [770, 332], [815, 350], [812, 392], [770, 424], [640, 436], [480, 434], [300, 440], [150, 438], [92, 428]];
  const upper = [[92, 346], [74, 280], [80, 200], [96, 140], [134, 116], [176, 130], [220, 168], [276, 176], [322, 148], [356, 122], [392, 128], [450, 178], [520, 226], [600, 252], [690, 268], [770, 296], [804, 330], [800, 350], [660, 362], [470, 372], [260, 366]];
  c.fillStyle = 'rgba(0,0,0,.18)'; c.beginPath(); c.ellipse(440, 452, 380, 20, 0, 0, 6.3); c.fill();
  c.fillStyle = lin(c, 0, 110, 0, 370, ['#ff7a3c', '#f2431c', '#c32c0c']); curve(c, upper); c.fill();
  c.save(); curve(c, upper); c.clip();
  c.fillStyle = 'rgba(255,255,255,.10)'; for (let y = 120; y < 370; y += 9) for (let x = 60 + ((y / 9) % 2) * 4.5; x < 820; x += 9) { circ(c, x, y, 1.9); c.fill(); }
  c.fillStyle = lin(c, 640, 250, 810, 360, ['#ffb08a', '#ff6a34']); curve(c, [[628, 372], [640, 310], [690, 276], [760, 270], [840, 320], [840, 380]]); c.fill(); // toe cap
  c.fillStyle = lin(c, 60, 120, 230, 360, ['#2b2f45', '#12142a']); curve(c, [[50, 372], [52, 210], [70, 130], [120, 96], [150, 150], [168, 220], [214, 286], [236, 372]]); c.fill(); // heel counter
  c.strokeStyle = 'rgba(0,0,0,.28)'; c.lineWidth = 3; curve(c, [[214, 180], [250, 240], [270, 300], [268, 372]], false); c.stroke();
  c.fillStyle = '#fff6ec'; poly(c, [[232, 356], [330, 206], [386, 206], [288, 356]]); c.fill(); poly(c, [[330, 358], [414, 226], [462, 240], [386, 358]]); c.fill(); poly(c, [[430, 358], [492, 262], [532, 274], [480, 358]]); c.fill(); // three bars
  c.fillStyle = lin(c, 0, 300, 0, 372, ['rgba(80,10,0,0)', 'rgba(70,8,0,.55)']); c.fillRect(0, 300, w, 80);
  c.fillStyle = lin(c, 0, 110, 0, 200, ['rgba(255,255,255,.35)', 'rgba(255,255,255,0)']); c.fillRect(0, 100, w, 110); c.restore();
  c.fillStyle = '#1c1f33'; curve(c, [[100, 150], [134, 116], [176, 130], [222, 168], [278, 176], [324, 148], [356, 122], [348, 150], [290, 200], [210, 194], [160, 156]]); c.fill(); // collar
  c.fillStyle = '#ffd9c6'; curve(c, [[330, 146], [352, 92], [392, 86], [410, 116], [404, 140], [372, 132]]); c.fill(); // tongue
  c.lineCap = 'round'; for (let i = 0; i < 6; i++) { const x = 372 + i * 33, y = 146 + i * 21; c.strokeStyle = '#d9d3cb'; c.lineWidth = 15; c.beginPath(); c.moveTo(x - 22, y + 27); c.quadraticCurveTo(x + 4, y - 10, x + 30, y - 9); c.stroke(); c.strokeStyle = '#ffffff'; c.lineWidth = 10; c.beginPath(); c.moveTo(x - 22, y + 25); c.quadraticCurveTo(x + 4, y - 12, x + 30, y - 11); c.stroke(); }
  c.fillStyle = lin(c, 0, 330, 0, 440, ['#ffffff', '#f3f1ec', '#cfcac2']); curve(c, sole); c.fill(); c.save(); curve(c, sole); c.clip(); c.fillStyle = '#ff5a26'; curve(c, [[40, 452], [60, 424], [300, 424], [480, 420], [660, 420], [800, 384], [840, 380], [820, 460]]); c.fill(); c.strokeStyle = 'rgba(120,110,100,.45)'; c.lineWidth = 3; for (let i = 0; i < 7; i++) { curve(c, [[80 + i * 34, 376 + (i % 2) * 6], [150 + i * 34, 398], [230 + i * 34, 372]], false); c.stroke(); } c.restore();
  c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 4; curve(c, [[86, 346], [200, 354], [360, 363], [520, 360], [660, 348], [768, 340]], false); c.stroke(); c.restore();
});
function Path2D_() {}
// ---- the back pocket everybody knows
function twill(c, w, h, base, seed) {
  const r = rng(seed); c.fillStyle = base; c.fillRect(0, 0, w, h); const im = c.getImageData(0, 0, w, h), d = im.data;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = (y * w + x) * 4, k = ((x + y * 0.5) % 5 < 2.2 ? 17 : -9) + (r() - 0.5) * 34 + Math.sin(x * 0.021 + Math.sin(y * 0.013) * 1.7) * 7 + Math.sin(y * 0.018) * 5; d[i] += k * 0.8; d[i + 1] += k * 0.95; d[i + 2] += k; } c.putImageData(im, 0, 0);
}
spr('r_jeans', 700, 900, (c, w, h) => {
  twill(c, w, h, '#2c4f80', 5); c.fillStyle = rad(c, 350, 420, 60, 620, ['rgba(190,215,240,.30)', 'rgba(20,40,80,0)', 'rgba(5,12,30,.45)']); c.fillRect(0, 0, w, h);
  c.fillStyle = 'rgba(6,14,34,.35)'; c.fillRect(0, 86, w, 14); c.strokeStyle = '#d9913a'; c.lineWidth = 5; c.setLineDash([15, 6]); for (const y of [64, 112]) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y + 6); c.stroke(); } c.setLineDash([]);
  const pk = [[128, 214], [572, 200], [566, 640], [356, 762], [140, 648]], k = createCanvas(w, h), q = k.getContext('2d'); twill(q, w, h, '#345b90', 9); q.fillStyle = rad(q, 340, 400, 20, 420, ['rgba(225,238,250,.42)', 'rgba(120,160,205,.10)', 'rgba(10,24,60,.28)']); q.fillRect(0, 0, w, h);
  c.save(); c.shadowColor = 'rgba(4,8,20,.75)'; c.shadowBlur = 26; c.shadowOffsetY = 10; c.fillStyle = '#20395e'; poly(c, pk); c.fill(); c.restore(); c.save(); poly(c, pk); c.clip(); c.drawImage(k, 0, 0); c.fillStyle = 'rgba(8,18,44,.35)'; c.fillRect(0, 250, w, 7); c.restore();
  const cx = 350, cy = 470, inn = (d) => pk.map(([x, y]) => [x + (cx - x) * d, y + (cy - y) * d]); c.lineCap = 'round'; c.setLineDash([14, 6]); c.lineWidth = 5; c.strokeStyle = '#e09a3e'; for (const d of [0.035, 0.075]) { poly(c, inn(d)); c.stroke(); } c.beginPath(); c.moveTo(136, 262); c.lineTo(568, 250); c.stroke();
  for (const o of [0, 20]) { c.beginPath(); c.moveTo(150, 410 + o); c.quadraticCurveTo(290, 400 + o, 351, 486 + o); c.quadraticCurveTo(412, 398 + o, 560, 400 + o); c.stroke(); } c.setLineDash([]);
  c.save(); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 10; c.shadowOffsetX = -4; c.fillStyle = '#d0021b'; c.fillRect(98, 322, 44, 66); c.restore(); text(c, 'LEVI’S', 100, 344, 40, 20, { f: F.arialb, wt: 900 }); for (const [x, y] of [[134, 218], [566, 206]]) { c.fillStyle = rad(c, x - 3, y - 3, 1, 13, ['#ffd9a8', '#b5692a', '#5e3110']); circ(c, x, y, 12); c.fill(); }
});
spr('jeansWords', 900, 520, (c, w, h) => { text(c, 'WORN IN\nNEW YORK\nSINCE 1873', 0, 0, w, h, { f: F.arialb, wt: 900, c: '#1d2c44', al: 'l', lh: 0.98 }); });
// ---- type that fills a wall
spr('move', 900, 250, (c, w, h) => text(c, 'MOVE', 10, 6, w - 20, h - 12, { f: F.imp, sx: 1.9, cap: 0.80 }));
