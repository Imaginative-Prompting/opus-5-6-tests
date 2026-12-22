// Drawing helpers for the signs. Every picture on every screen is drawn by this code (Skia canvas in node, fonts of this Mac).
import { createCanvas, Path2D } from '@napi-rs/canvas';
export { createCanvas, Path2D };
export const sprites = [];
/** spr(name, width, height, draw(ctx,w,h)) registers one picture; sizes are atlas pixels */
export const spr = (name, w, h, draw, o = {}) => sprites.push({ name, w, h, draw, ...o });
export const F = { // font families by feel
  black: 'Helvetica Neue', arialb: 'Arial Black', cond: 'Avenir Next Condensed', din: 'DIN Condensed', dina: 'DIN Alternate', imp: 'Impact', fut: 'Futura', av: 'Avenir Next', did: 'Didot', bod: 'Bodoni 72', gill: 'Gill Sans', opt: 'Optima', rock: 'Rockwell', typ: 'American Typewriter', cop: 'Copperplate', snell: 'Snell Roundhand', brush: 'Brush Script MT', sign: 'SignPainter', mark: 'Marker Felt', chalk: 'Chalkduster', round: 'Arial Rounded MT Bold', phos: 'Phosphate', cas: 'Big Caslon', geo: 'Georgia', sup: 'Superclarendon', tahoma: 'Tahoma', nar: 'Arial Narrow', helv: 'Helvetica Neue', cond2: 'Helvetica Neue', party: 'Party LET', luc: 'Lucida Grande', trat: 'Trattatello', hoe: 'Hoefler Text', ver: 'Verdana', noteworthy: 'Noteworthy', sav: 'Savoye LET',
};
const fnt = (o, s) => `${o.it ? 'italic ' : ''}${o.wt || 400} ${s}px "${o.f || F.helv}"`;
/** text in a box: lines share the largest size that fits; o: f family, wt weight, it italic, c fill, st stroke colour, sw stroke width, lh line height, al align, tr tracking (em), sx horizontal stretch, va vertical align */
export function text(c, str, x, y, w, h, o = {}) {
  const L = String(str).split('\n'), lh = o.lh || 1.0, tr = o.tr || 0, sx = o.sx || 1; c.save(); c.textBaseline = 'alphabetic'; let s = 200; c.font = fnt(o, s); c.letterSpacing = `${tr * s}px`; let mw = 0; for (const l of L) mw = Math.max(mw, c.measureText(l).width - tr * s);
  const cap = o.cap || 0.74; let k = Math.min(w / (mw * sx), h / (s * (cap + (L.length - 1) * lh))); if (o.max) k = Math.min(k, o.max / s); s *= k; c.font = fnt(o, s); c.letterSpacing = `${tr * s}px`; const H = s * (cap + (L.length - 1) * lh); let yy = o.va === 't' ? y : o.va === 'b' ? y + h - H : y + (h - H) / 2; const al = o.al || 'c';
  L.forEach((l, i) => { const lw = (c.measureText(l).width - tr * s) * sx; const px = al === 'l' ? x : al === 'r' ? x + w - lw : x + (w - lw) / 2; c.save(); c.translate(px, yy + s * cap + i * s * lh); c.scale(sx, 1); if (o.sh) { c.shadowColor = o.sh; c.shadowBlur = o.sb || s * 0.1; c.shadowOffsetY = o.so || 0; } if (o.st) { c.lineJoin = 'round'; c.strokeStyle = o.st; c.lineWidth = o.sw || s * 0.06; c.strokeText(l, 0, 0); } if (o.c !== null) { c.fillStyle = o.c || '#fff'; c.fillText(l, 0, 0); } c.restore(); });
  c.restore(); return { s, H, y: yy };
}
export const lin = (c, x0, y0, x1, y1, st) => { const g = c.createLinearGradient(x0, y0, x1, y1); st.forEach((s, i) => Array.isArray(s) ? g.addColorStop(s[0], s[1]) : g.addColorStop(i / (st.length - 1), s)); return g; };
export const rad = (c, x, y, r0, r1, st) => { const g = c.createRadialGradient(x, y, r0, x, y, r1); st.forEach((s, i) => Array.isArray(s) ? g.addColorStop(s[0], s[1]) : g.addColorStop(i / (st.length - 1), s)); return g; };
export const rr = (c, x, y, w, h, r) => { c.beginPath(); c.roundRect(x, y, w, h, r); };
export const poly = (c, p) => { c.beginPath(); p.forEach((q, i) => (i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]))); c.closePath(); };
/** smooth closed or open curve through points (Catmull-Rom) */
export const curve = (c, p, closed = true, k = 0.5) => { const n = p.length, P = (i) => closed ? p[((i % n) + n) % n] : p[Math.max(0, Math.min(n - 1, i))]; c.beginPath(); c.moveTo(p[0][0], p[0][1]); for (let i = 0; i < (closed ? n : n - 1); i++) { const a = P(i - 1), b = P(i), d = P(i + 1), e = P(i + 2); c.bezierCurveTo(b[0] + (d[0] - a[0]) * k / 3, b[1] + (d[1] - a[1]) * k / 3, d[0] - (e[0] - b[0]) * k / 3, d[1] - (e[1] - b[1]) * k / 3, d[0], d[1]); } if (closed) c.closePath(); };
export const circ = (c, x, y, r) => { c.beginPath(); c.arc(x, y, r, 0, 6.2832); };
export const ell = (c, x, y, a, b, r = 0) => { c.beginPath(); c.ellipse(x, y, a, b, r, 0, 6.2832); };
export const path = (c, d, x, y, s, sy = s) => { c.save(); c.translate(x, y); c.scale(s, sy); const p = new Path2D(d); c.fill(p); c.restore(); };
export function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6d2b79f5) >>> 0; let t = Math.imul(s ^ (s >>> 15), s | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
export const star = (c, x, y, r, r2, n = 5, a0 = -Math.PI / 2) => { c.beginPath(); for (let i = 0; i < n * 2; i++) { const a = a0 + (i * Math.PI) / n, q = i % 2 ? r2 : r; c.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } c.closePath(); };
/** halftone dots of an existing canvas in one colour */
export function halftone(src, w, h, step, col) { const o = createCanvas(w, h), c = o.getContext('2d'), d = src.getContext('2d').getImageData(0, 0, w, h).data; c.fillStyle = col; for (let y = 0, j = 0; y < h; y += step * 0.866, j++) for (let x = (j % 2) * step * 0.5; x < w; x += step) { const i = ((y | 0) * w + (x | 0)) * 4, a = d[i + 3] / 255; if (a < 0.1) continue; const l = (0.3 * d[i] + 0.59 * d[i + 1] + 0.11 * d[i + 2]) / 255, r = step * 0.62 * Math.sqrt(1 - l) * a; if (r > 0.3) { c.beginPath(); c.arc(x, y, r, 0, 6.2832); c.fill(); } } return o; }
/** an illustrated face in flat planes; o: skin, hair, look; used for shows, albums and streaming posters */
export function face(c, x, y, s, o = {}) {
  const sk = o.skin || '#c98d68', sh = o.shade || '#a86a4a', hl = o.light || '#e4b08c', hr = o.hair || '#20140f', lip = o.lip || '#a8483f'; c.save(); c.translate(x, y); c.scale(s * (o.flip ? -1 : 1), s); const P = (p, f) => { c.fillStyle = f; curve(c, p); c.fill(); };
  if (o.back) P(o.back, hr);
  P([[-22, 60], [-26, 104], [-70, 126], [-104, 160], [104, 160], [74, 126], [30, 104], [26, 60]], sh); P([[-20, 66], [-20, 108], [0, 124], [26, 104], [28, 70]], sk);
  if (o.top) P([[-30, 108], [-72, 122], [-112, 164], [112, 164], [78, 124], [34, 108], [4, 136]], o.top);
  P([[-46, -36], [-49, 4], [-42, 40], [-22, 70], [2, 82], [24, 70], [42, 40], [49, 4], [46, -36], [28, -72], [-28, -72]], sk);
  P([[4, -70], [30, -70], [47, -36], [49, 4], [42, 40], [24, 70], [2, 82], [10, 60], [16, 34], [12, 10], [18, -14], [10, -40]], sh); // shadow side
  P([[-49, -6], [-57, -12], [-58, 6], [-50, 20], [-46, 14]], sk); P([[49, -6], [57, -12], [58, 6], [50, 20], [46, 14]], sh);
  P([[-36, 12], [-26, 8], [-16, 16], [-22, 30], [-34, 28]], hl); P([[-14, -58], [4, -60], [0, -42], [-18, -40]], hl);
  for (const k of [-1, 1]) { const ex = k * 21, ey = -8; c.fillStyle = k > 0 ? '#7d4a33' : sh; ell(c, ex, ey - 2, 14, 9); c.fill(); c.fillStyle = '#f4efe8'; c.beginPath(); c.moveTo(ex - 12, ey); c.quadraticCurveTo(ex, ey - 10, ex + 12, ey); c.quadraticCurveTo(ex, ey + 6, ex - 12, ey); c.fill(); c.fillStyle = o.eye || '#3a2415'; circ(c, ex + (o.gaze || 2), ey - 1.5, 4.6); c.fill(); c.fillStyle = '#0c0806'; circ(c, ex + (o.gaze || 2), ey - 1.5, 2.3); c.fill(); c.fillStyle = '#fff'; circ(c, ex + (o.gaze || 2) - 1.6, ey - 3.4, 1.1); c.fill(); c.strokeStyle = o.lash || '#1a0f0a'; c.lineWidth = o.lashw || 2.4; c.beginPath(); c.moveTo(ex - 13, ey + 1); c.quadraticCurveTo(ex, ey - 11.5, ex + 13, ey - 1); c.stroke(); P([[ex - 15, ey - 14 + (k < 0 ? 0 : 1)], [ex, ey - 21], [ex + 15, ey - 14 + (k < 0 ? 1 : 0)], [ex + 12, ey - 13], [ex, ey - 17], [ex - 12, ey - 11]], o.brow || hr); }
  P([[-4, -10], [-7, 14], [-12, 24], [-4, 30], [4, 30], [10, 26], [5, 14], [3, -8]], sh); P([[-3, -10], [-5, 12], [-9, 22], [-2, 26], [1, 14], [1, -8]], hl); c.fillStyle = '#5a2c1e'; ell(c, -5.5, 27.5, 2.6, 1.5); c.fill(); ell(c, 5.5, 27.5, 2.6, 1.5); c.fill();
  if (o.smile) { c.fillStyle = '#5b1c1a'; c.beginPath(); c.moveTo(-19, 43); c.quadraticCurveTo(0, 47, 19, 43); c.quadraticCurveTo(0, 66, -19, 43); c.fill(); c.fillStyle = '#fbf7f0'; c.beginPath(); c.moveTo(-16, 44.4); c.quadraticCurveTo(0, 48, 16, 44.4); c.quadraticCurveTo(0, 56, -16, 44.4); c.fill(); c.strokeStyle = lip; c.lineWidth = 3; c.beginPath(); c.moveTo(-19, 43); c.quadraticCurveTo(0, 66, 19, 43); c.stroke(); } else { P([[-16, 47], [-6, 42], [0, 44], [6, 42], [16, 47], [6, 49], [-6, 49]], lip); P([[-15, 48], [0, 49], [15, 48], [8, 56], [-8, 56]], o.lip2 || lip); }
  if (o.beard) { c.globalAlpha = 0.85; P([[-46, 14], [-42, 42], [-22, 72], [2, 84], [24, 72], [42, 42], [46, 14], [36, 34], [20, 38], [0, 36], [-20, 38], [-36, 34]], hr); c.globalAlpha = 1; P([[-13, 48], [0, 46], [13, 48], [0, 54]], lip); }
  if (o.front) for (const f of [].concat(o.front[0]?.[0]?.length ? o.front : [o.front])) P(f, hr); if (o.strand) { c.strokeStyle = o.strand; c.lineWidth = 2; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(-34 + i * 8, -74); c.quadraticCurveTo(-60 + i * 14, -60, -52 + i * 13, -30 + (i % 3) * 6); c.stroke(); } }
  if (o.glasses) { c.strokeStyle = o.glasses; c.lineWidth = 4; for (const k of [-1, 1]) { rr(c, k * 21 - 17, -22, 34, 27, 9); if (o.lens) { c.fillStyle = o.lens; c.fill(); } c.stroke(); } c.beginPath(); c.moveTo(-5, -12); c.quadraticCurveTo(0, -16, 5, -12); c.stroke(); }
  c.restore();
}
