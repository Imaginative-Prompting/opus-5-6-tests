// Growable vertex/index store. One vertex = 36 bytes:
// f32 pos[3] | i8 normal[3], flag | f32 uv[2] | u16 lightmap[2] | u8 style, kind, seed, param | u8 rgb, ao
import earcut from 'earcut';
export const STRIDE = 36;
export const V = {
  sub: (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], add: (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], mul: (a, s) => [a[0] * s, a[1] * s, a[2] * s],
  dot: (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]],
  len: (a) => Math.hypot(a[0], a[1], a[2]), norm: (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; },
  lerp: (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t],
};
export function newell(P) { let x = 0, y = 0, z = 0; for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length]; x += (a[1] - b[1]) * (a[2] + b[2]); y += (a[2] - b[2]) * (a[0] + b[0]); z += (a[0] - b[0]) * (a[1] + b[1]); } return [x / 2, y / 2, z / 2]; }
/** clip polygon to y>=h (keep=1) or y<=h (keep=-1) */
export function clipY(P, h, keep) {
  const o = []; for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length], da = (a[1] - h) * keep, db = (b[1] - h) * keep; if (da >= 0) o.push(a); if ((da > 0 && db < 0) || (da < 0 && db > 0)) o.push(V.lerp(a, b, da / (da - db))); }
  return o.length > 2 ? o : null;
}
export class Mesh {
  constructor(name) { this.name = name; this.cap = 4096; this.buf = new ArrayBuffer(this.cap * STRIDE); this.dv(); this.n = 0; this.idx = new Uint32Array(8192); this.ni = 0; this.st = { style: 0, kind: 0, seed: 0, param: 0, col: [255, 255, 255], ao: 255, lm: null }; this.chunks = []; }
  dv() { this.f = new Float32Array(this.buf); this.i8 = new Int8Array(this.buf); this.u16 = new Uint16Array(this.buf); this.u8 = new Uint8Array(this.buf); }
  set(o) { Object.assign(this.st, o); return this; }
  /** colour as '#rrggbb' or [r,g,b] 0..255 */
  color(c) { this.st.col = typeof c === 'string' ? [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16)) : c; return this; }
  vert(p, n, u = 0, v = 0, ao) {
    if (this.n === this.cap) { this.cap *= 2; const b = new ArrayBuffer(this.cap * STRIDE); new Uint8Array(b).set(this.u8); this.buf = b; this.dv(); }
    const o = this.n * STRIDE, f = o >> 2, s = this.st; this.f[f] = p[0]; this.f[f + 1] = p[1]; this.f[f + 2] = p[2];
    this.i8[o + 12] = Math.round(n[0] * 127); this.i8[o + 13] = Math.round(n[1] * 127); this.i8[o + 14] = Math.round(n[2] * 127); this.i8[o + 15] = s.flag || 0;
    this.f[f + 4] = u; this.f[f + 5] = v;
    let lu = 65535, lv = 65535; if (s.lm) { const q = s.lm.uv(p); lu = q[0]; lv = q[1]; } this.u16[(o + 24) >> 1] = lu; this.u16[(o + 26) >> 1] = lv;
    this.u8[o + 28] = s.style; this.u8[o + 29] = s.kind; this.u8[o + 30] = s.seed; this.u8[o + 31] = s.param;
    this.u8[o + 32] = s.col[0]; this.u8[o + 33] = s.col[1]; this.u8[o + 34] = s.col[2]; this.u8[o + 35] = ao ?? s.ao;
    return this.n++;
  }
  tri(a, b, c) { if (this.ni + 3 > this.idx.length) { const t = new Uint32Array(this.idx.length * 2); t.set(this.idx); this.idx = t; } this.idx[this.ni++] = a; this.idx[this.ni++] = b; this.idx[this.ni++] = c; }
  /** counter-clockwise quad a,b,c,d seen from the front; uv from corner a (0,0) to c (w,h) unless uvs given */
  quad(a, b, c, d, uvs, ao) {
    const n = V.norm(V.cross(V.sub(b, a), V.sub(d, a))), w = V.len(V.sub(b, a)), h = V.len(V.sub(d, a)); uvs ||= [0, 0, w, 0, w, h, 0, h]; const A = ao || [];
    const i = this.vert(a, n, uvs[0], uvs[1], A[0]); this.vert(b, n, uvs[2], uvs[3], A[1]); this.vert(c, n, uvs[4], uvs[5], A[2]); this.vert(d, n, uvs[6], uvs[7], A[3]); this.tri(i, i + 1, i + 2); this.tri(i, i + 2, i + 3); return this;
  }
  /** flat polygon (outer + holes as arrays of [x,y,z]); uvf(p) -> [u,v] */
  poly(rings, uvf, n) {
    const o = rings[0]; n ||= V.norm(newell(o)); const ax = Math.abs(n[0]) > Math.abs(n[1]) ? (Math.abs(n[0]) > Math.abs(n[2]) ? 0 : 2) : Math.abs(n[1]) > Math.abs(n[2]) ? 1 : 2, i0 = (ax + 1) % 3, i1 = (ax + 2) % 3;
    const flat = [], holes = [], P = []; rings.forEach((r, k) => { if (k) holes.push(P.length); for (const p of r) { flat.push(p[i0], p[i1]); P.push(p); } });
    const T = earcut(flat, holes); if (!T.length) return 0; const base = this.n; for (const p of P) { const q = uvf(p); this.vert(p, n, q[0], q[1]); }
    for (let i = 0; i < T.length; i += 3) { let a = P[T[i]], b = P[T[i + 1]], c = P[T[i + 2]]; const s = V.dot(V.cross(V.sub(b, a), V.sub(c, a)), n) > 0; this.tri(base + T[i], base + T[i + (s ? 1 : 2)], base + T[i + (s ? 2 : 1)]); }
    return T.length / 3;
  }
  /** box from centre-bottom frame: origin o, right r, up u, front f unit axes; x0..x1,y0..y1,z0..z1; faces mask string of '+x-x+y-y+z-z' */
  box(fr, x0, x1, y0, y1, z0, z1, faces = '+x-x+y-y+z-z') {
    const p = (x, y, z) => [fr.o[0] + fr.r[0] * x + fr.u[0] * y + fr.f[0] * z, fr.o[1] + fr.r[1] * x + fr.u[1] * y + fr.f[1] * z, fr.o[2] + fr.r[2] * x + fr.u[2] * y + fr.f[2] * z];
    if (faces.includes('+z')) this.quad(p(x0, y0, z1), p(x1, y0, z1), p(x1, y1, z1), p(x0, y1, z1)); if (faces.includes('-z')) this.quad(p(x1, y0, z0), p(x0, y0, z0), p(x0, y1, z0), p(x1, y1, z0));
    if (faces.includes('+x')) this.quad(p(x1, y0, z1), p(x1, y0, z0), p(x1, y1, z0), p(x1, y1, z1)); if (faces.includes('-x')) this.quad(p(x0, y0, z0), p(x0, y0, z1), p(x0, y1, z1), p(x0, y1, z0));
    if (faces.includes('+y')) this.quad(p(x0, y1, z1), p(x1, y1, z1), p(x1, y1, z0), p(x0, y1, z0)); if (faces.includes('-y')) this.quad(p(x0, y0, z0), p(x1, y0, z0), p(x1, y0, z1), p(x0, y0, z1)); return this;
  }
  /** tube/cone along a polyline of [x,y,z]; radius number or array; smooth normals */
  tube(pts, rad, seg = 8, caps = true) {
    const N = pts.length, R = (i) => (Array.isArray(rad) ? rad[i] : rad); let up = null, prev = null, L = 0; const rings = [];
    for (let i = 0; i < N; i++) {
      const t = V.norm(V.sub(pts[Math.min(N - 1, i + 1)], pts[Math.max(0, i - 1)])); if (!up) up = Math.abs(t[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0]; const s = V.norm(V.cross(t, up)); up = V.cross(s, t); if (prev) L += V.len(V.sub(pts[i], prev)); prev = pts[i];
      const r = R(i), dr = i < N - 1 ? (R(i) - R(i + 1)) / (V.len(V.sub(pts[i + 1], pts[i])) || 1) : i ? (R(i - 1) - R(i)) / (V.len(V.sub(pts[i], pts[i - 1])) || 1) : 0; const base = this.n; rings.push(base);
      for (let k = 0; k <= seg; k++) { const a = (k / seg) * Math.PI * 2, c = Math.cos(a), d = Math.sin(a), n = [s[0] * c + up[0] * d, s[1] * c + up[1] * d, s[2] * c + up[2] * d]; this.vert([pts[i][0] + n[0] * r, pts[i][1] + n[1] * r, pts[i][2] + n[2] * r], V.norm([n[0] + t[0] * dr, n[1] + t[1] * dr, n[2] + t[2] * dr]), (k / seg) * Math.PI * 2 * r, L); }
      if (i) for (let k = 0; k < seg; k++) { const a = rings[i - 1] + k, b = base + k; this.tri(a, b + 1, a + 1); this.tri(a, b, b + 1); }
      if (caps && (i === 0 || i === N - 1) && r > 0) { const nn = i ? t : V.mul(t, -1), c0 = this.vert(pts[i], nn, 0, 0), b0 = this.n; for (let k = 0; k <= seg; k++) { const a = (k / seg) * Math.PI * 2, c = Math.cos(a) * r, d = Math.sin(a) * r; this.vert([pts[i][0] + s[0] * c + up[0] * d, pts[i][1] + s[1] * c + up[1] * d, pts[i][2] + s[2] * c + up[2] * d], nn, c, d); } for (let k = 0; k < seg; k++) i ? this.tri(c0, b0 + k + 1, b0 + k) : this.tri(c0, b0 + k, b0 + k + 1); }
    }
    return this;
  }
  /** surface of revolution about a vertical axis: profile [[r,y],...] bottom to top */
  lathe(o, prof, seg = 16, uvs = 1) {
    let L = 0; const rings = []; for (let i = 0; i < prof.length; i++) { const [r, y] = prof[i]; if (i) L += Math.hypot(r - prof[i - 1][0], y - prof[i - 1][1]); const a = prof[Math.max(0, i - 1)], b = prof[Math.min(prof.length - 1, i + 1)], nx = b[1] - a[1], ny = a[0] - b[0], l = Math.hypot(nx, ny) || 1; rings.push(this.n); for (let k = 0; k <= seg; k++) { const t = (k / seg) * Math.PI * 2, c = Math.cos(t), s = -Math.sin(t); this.vert([o[0] + c * r, o[1] + y, o[2] + s * r], [(c * nx) / l, ny / l, (s * nx) / l], (k / seg) * uvs * Math.PI * 2 * Math.max(r, 0.1), L); } if (i) for (let k = 0; k < seg; k++) { const p = rings[i - 1] + k, q = rings[i] + k; if (prof[i - 1][0] > 1e-6) this.tri(p, p + 1, q); if (prof[i][0] > 1e-6) this.tri(p + 1, q + 1, q); } }
    return this;
  }
  /** end a chunk: everything added since the last call gets one bounding box */
  chunk(tag) {
    const s = this._c || 0; if (this.ni === s) return; const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = s; i < this.ni; i++) { const f = (this.idx[i] * STRIDE) >> 2; for (let k = 0; k < 3; k++) { const v = this.f[f + k]; if (v < lo[k]) lo[k] = v; if (v > hi[k]) hi[k] = v; } }
    this.chunks.push({ s, n: this.ni - s, lo, hi, tag }); this._c = this.ni; return this;
  }
  bytes() { return { v: new Uint8Array(this.buf, 0, this.n * STRIDE), i: this.idx.subarray(0, this.ni) }; }
}
/** frame for a wall: origin at a (plan [x,z]) at height y, right = a->b, front = outward (right hand side rule: seen from outside a is left, b is right) */
export function wallFrame(a, b, y = 0) { const d = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, r = [(b[0] - a[0]) / d, 0, (b[1] - a[1]) / d]; return { o: [a[0], y, a[1]], r, u: [0, 1, 0], f: [-r[2], 0, r[0]], w: d }; }
