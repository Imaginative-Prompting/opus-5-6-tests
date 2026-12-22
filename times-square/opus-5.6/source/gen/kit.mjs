// Short-hand for building solid objects: materials, boxes, rods, turned shapes, printed panels, extruded lettering.
import fs from 'node:fs';
import { V } from './mesh.mjs';
import { LAYER } from './styles.mjs';
const J = (f) => JSON.parse(fs.readFileSync(new URL(f, import.meta.url)));
export const glyphs = J('./data/letters.json'); export const art = fs.existsSync(new URL('../build/art.json', import.meta.url)) ? J('../build/art.json').rects : {};
// lettering with fewer corners for small or distant signs
const thin = new Map(), dp = (P, a, b, t, keep) => { let m = 0, k = -1; const [ax, ay] = P[a], dx = P[b][0] - ax, dy = P[b][1] - ay, L = Math.hypot(dx, dy) || 1e-9; for (let i = a + 1; i < b; i++) { const d = Math.abs((P[i][0] - ax) * dy - (P[i][1] - ay) * dx) / L; if (d > m) { m = d; k = i; } } if (m > t) { keep.add(k); dp(P, a, k, t, keep); dp(P, k, b, t, keep); } };
const slim = (key, t) => { const id = key + t; if (thin.has(id)) return thin.get(id); const g = glyphs[key], out = { w: g.w, p: g.p.map((poly) => poly.map((r) => { if (r.length < 6) return r; let far = 0, fd = 0; r.forEach((p, i) => { const d = Math.hypot(p[0] - r[0][0], p[1] - r[0][1]); if (d > fd) { fd = d; far = i; } }); const Q = [...r, r[0]], keep = new Set([0, far]); dp(Q, 0, far, t, keep); dp(Q, far, r.length, t, keep); const o = [...keep].filter((i) => i < r.length).sort((a, b) => a - b).map((i) => r[i]); return o.length < 3 ? (r.length < 3 ? r : [r[0], r[Math.floor(r.length / 3)], r[Math.floor((r.length * 2) / 3)]]) : o; })) }; thin.set(id, out); return out; };
/** local frame at a point: yaw 0 faces +z (downtown), 90 faces +x (east) */
export const frame = (x, y, z, yaw = 0) => { const a = (yaw * Math.PI) / 180, c = Math.cos(a), s = Math.sin(a); return { o: [x, y, z], r: [c, 0, -s], u: [0, 1, 0], f: [s, 0, c] }; };
export const at = (fr, x, y, z) => [fr.o[0] + fr.r[0] * x + fr.u[0] * y + fr.f[0] * z, fr.o[1] + fr.r[1] * x + fr.u[1] * y + fr.f[1] * z, fr.o[2] + fr.r[2] * x + fr.u[2] * y + fr.f[2] * z];
export class Kit {
  constructor(M, fr = frame(0, 0, 0), lm = null) { this.M = M; this.fr = fr; this.lm = lm; this.m('smooth', '#808080'); }
  in(x, y, z, yaw) { this.fr = frame(x, y, z, yaw); return this; }
  /** material: texture layer, colour, roughness 0..1, metalness 0..1 */
  m(layer, col, rough = 0.6, metal = 0, ao = 255) { this.M.set({ style: LAYER[layer], kind: 0, seed: 0, param: Math.round(rough * 255), flag: Math.round(metal * 127), ao, lm: this.lm }).color(col); return this; }
  /** glowing lamp; power 1 is a bright bulb */
  lamp(col, power = 1) { this.M.set({ style: 0, kind: 1, seed: 0, param: Math.round(Math.min(255, power * 100)), flag: 0, ao: 255, lm: this.lm }).color(col); return this; }
  glass(col = '#20282c') { this.M.set({ style: 0, kind: 2, seed: 0, param: 12, flag: 0, ao: 255, lm: this.lm }).color(col); return this; }
  /** switchable signal lens: 0 red 1 amber 2 green 3 hand 4 walk */
  lens(id, col) { this.M.set({ style: 0, kind: 4, seed: 0, param: id, flag: 0, ao: 255, lm: this.lm }).color(col); return this; }
  box(x0, x1, y0, y1, z0, z1, f) { this.M.box(this.fr, x0, x1, y0, y1, z0, z1, f); return this; }
  /** box by centre and size, standing on y */
  b(x, y, z, w, h, d, f) { return this.box(x - w / 2, x + w / 2, y, y + h, z - d / 2, z + d / 2, f); }
  rod(pts, r, seg = 6, caps = false) { this.M.tube(pts.map((p) => at(this.fr, ...p)), r, seg, caps); return this; }
  turn(x, y, z, prof, seg = 14) { this.M.lathe(at(this.fr, x, y, z), prof, seg); return this; }
  quad(a, b, c, d, uv, ao) { this.M.quad(at(this.fr, ...a), at(this.fr, ...b), at(this.fr, ...c), at(this.fr, ...d), uv, ao); return this; }
  poly(pts, n) { const P = pts.map((p) => at(this.fr, ...p)); this.M.poly([P], (p) => [p[0] + p[2], p[1]], n); return this; }
  /** flat outline in x,y pushed out along z; colours for face and edge come from two callbacks */
  extrude(rings, z0, z1, face, edge, sx = 1, sy = 1, ox = 0, oy = 0, back = false) {
    const F = this.fr, R = rings.map((r) => r.map((p) => [p[0] * sx + ox, p[1] * sy + oy])); face?.(); this.M.poly(R.map((r) => r.map((p) => at(F, p[0], p[1], z1))), (p) => [p[0] + p[2], p[1]], F.f); if (back) this.M.poly(R.map((r) => r.map((p) => at(F, p[0], p[1], z0))), (p) => [p[0] + p[2], p[1]], V.mul(F.f, -1));
    if (edge && z1 > z0) { edge(); const ar = (r) => { let s = 0; r.forEach((p, i) => { const q = r[(i + 1) % r.length]; s += p[0] * q[1] - q[0] * p[1]; }); return s; }; R.forEach((r, k) => { const cw = ar(r) > 0 === (k === 0); const q = cw ? r : [...r].reverse(); for (let i = 0; i < q.length; i++) { const a = q[i], b = q[(i + 1) % q.length]; this.M.quad(at(F, a[0], a[1], z1), at(F, a[0], a[1], z0), at(F, b[0], b[1], z0), at(F, b[0], b[1], z1)); } }); }
    return this;
  }
  /** channel letters: h cap height, d depth, al l|c|r, col face colour, glow >0 lights the face, edge colour, w squeeze to this width */
  text(key, x, y, z, o = {}) {
    if (!glyphs[key]) throw new Error('no lettering ' + key); const G = o.tol ? slim(key, o.tol) : glyphs[key]; const h = o.h || 0.5, w0 = G.w * h, sx = o.w && w0 > o.w ? (h * o.w) / w0 : h, w = G.w * sx, x0 = x - (o.al === 'l' ? 0 : o.al === 'r' ? w : w / 2), d = o.d ?? 0.08;
    const face = () => (o.glow ? this.lamp(o.col || '#ffffff', o.glow) : this.m('smooth', o.col || '#ffffff', o.rough ?? 0.4, o.metal || 0)), edge = () => this.m('smooth', o.edge || '#1a1a1c', 0.4, 0.3); for (const p of G.p) this.extrude(p, z, z + d, face, d > 0.012 ? edge : null, sx, h, x0, y); return w;
  }
  /** printed (lit=0) or glowing (lit>0) picture from the art atlas on a flat panel; x,y bottom left */
  art(name, x, y, z, w, h, lit = 0, flip = false) { const r = art[name]; if (!r) { console.log('no art', name); return this; } this.M.set({ style: r[0], kind: lit ? 5 : 3, seed: 0, param: lit ? Math.round(Math.min(255, lit * 100)) : 90, flag: 0, ao: 255, lm: this.lm }).color([255, 255, 255]); const [, u, v, a, b] = r, e = 0.0004, u0 = u + e, u1 = u + a - e, v0 = v + e, v1 = v + b - e; const P = flip ? [[x + w, y, z], [x, y, z], [x, y + h, z], [x + w, y + h, z]] : [[x, y, z], [x + w, y, z], [x + w, y + h, z], [x, y + h, z]]; return this.quad(...P, [u0, v1, u1, v1, u1, v0, u0, v0]); }
}
