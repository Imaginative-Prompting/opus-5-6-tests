// The walking map: half-metre cells saying pavement, road or solid, with every bench and barrier stamped in; plus collision queries.
export const X0 = -300, Z0 = -440, W = 600, H = 880, S = 2; // cells per metre
export class Ground {
  constructor(st) {
    const c = document.createElement('canvas'); c.width = W * S; c.height = H * S; const g = c.getContext('2d', { willReadFrequently: true }); g.fillStyle = '#000'; g.fillRect(0, 0, c.width, c.height); const poly = (r) => { g.beginPath(); r.forEach((p, i) => { const x = (p[0] - X0) * S, y = (p[1] - Z0) * S; i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.closePath(); g.fill(); };
    g.fillStyle = '#100000'; st.slab.forEach(poly); g.fillStyle = '#200000'; st.blocks.forEach(poly); const im = g.getImageData(0, 0, c.width, c.height).data; this.w = c.width; this.h = c.height; this.m = new Uint8Array(this.w * this.h); for (let i = 0; i < this.m.length; i++) { const v = im[i * 4]; this.m[i] = v > 24 ? 2 : v > 8 ? 1 : 0; }
    this.walls = st.walls; this.cell = 8; this.gr = new Map(); const put = (k, o) => (this.gr.get(k) || this.gr.set(k, []).get(k)).push(o); const cover = (x0, z0, x1, z1, o) => { for (let i = Math.floor(x0 / 8); i <= Math.floor(x1 / 8); i++) for (let j = Math.floor(z0 / 8); j <= Math.floor(z1 / 8); j++) put(i * 1000 + j, o); };
    for (const w of st.walls) cover(Math.min(w[0], w[2]) - 1, Math.min(w[1], w[3]) - 1, Math.max(w[0], w[2]) + 1, Math.max(w[1], w[3]) + 1, { k: 0, w }); this.obs = this.m.slice(); this.cols = st.cols;
    for (const q of st.cols) { const box = q.length === 5, r = box ? Math.hypot(q[2], q[3]) : q[2]; cover(q[0] - r - 1, q[1] - r - 1, q[0] + r + 1, q[1] + r + 1, box ? { k: 2, x: q[0], z: q[1], hx: q[2], hz: q[3], c: Math.cos(q[4]), s: Math.sin(q[4]) } : { k: 1, x: q[0], z: q[1], r }); const pad = 0.22, R = r + pad; for (let x = Math.floor((q[0] - R - X0) * S); x <= (q[0] + R - X0) * S; x++) for (let z = Math.floor((q[1] - R - Z0) * S); z <= (q[1] + R - Z0) * S; z++) { if (x < 0 || z < 0 || x >= this.w || z >= this.h) continue; const dx = (x + 0.5) / S + X0 - q[0], dz = (z + 0.5) / S + Z0 - q[1]; let hit; if (box) { const c2 = Math.cos(q[4]), s2 = Math.sin(q[4]); hit = Math.abs(dx * c2 - dz * s2) < q[2] + pad && Math.abs(dx * s2 + dz * c2) < q[3] + pad; } else hit = dx * dx + dz * dz < R * R; if (hit && this.obs[z * this.w + x] !== 2) this.obs[z * this.w + x] = 3; } }
  }
  at(x, z) { const i = ((x - X0) * S) | 0, j = ((z - Z0) * S) | 0; return i < 0 || j < 0 || i >= this.w || j >= this.h ? 0 : this.m[j * this.w + i]; }
  solid(x, z) { const i = ((x - X0) * S) | 0, j = ((z - Z0) * S) | 0; return i < 0 || j < 0 || i >= this.w || j >= this.h ? 0 : this.obs[j * this.w + i]; }
  /** pushes a circle out of walls and objects; returns the strongest push */
  push(p, r, boxes) {
    let hit = 0; for (let it = 0; it < 3; it++) {
      const L = this.gr.get(Math.floor(p[0] / 8) * 1000 + Math.floor(p[1] / 8)); const out = (dx, dz, d, rr) => { if (d < rr && d > 1e-5) { const k = (rr - d) / d; p[0] += dx * k; p[1] += dz * k; hit = Math.max(hit, rr - d); this.nx = dx / d; this.nz = dz / d; } };
      const box = (o) => { const dx = p[0] - o.x, dz = p[1] - o.z, a = dx * o.c - dz * o.s, b = dx * o.s + dz * o.c; if (Math.abs(a) > o.hx + r || Math.abs(b) > o.hz + r) return; const ca = Math.max(-o.hx, Math.min(o.hx, a)), cb = Math.max(-o.hz, Math.min(o.hz, b)); let ea = a - ca, eb = b - cb, d = Math.hypot(ea, eb); if (d < 1e-5) { const pa = o.hx - Math.abs(a), pb = o.hz - Math.abs(b); if (pa < pb) { ea = Math.sign(a) || 1; eb = 0; d = -pa; } else { ea = 0; eb = Math.sign(b) || 1; d = -pb; } const m = r - d; p[0] += (ea * o.c + eb * o.s) * m; p[1] += (-ea * o.s + eb * o.c) * m; hit = Math.max(hit, m); this.nx = ea * o.c + eb * o.s; this.nz = -ea * o.s + eb * o.c; return; } out(ea * o.c + eb * o.s, -ea * o.s + eb * o.c, d, r); };
      if (L) for (const o of L) { if (o.k === 0) { const w = o.w, ex = w[2] - w[0], ez = w[3] - w[1], t = Math.max(0, Math.min(1, ((p[0] - w[0]) * ex + (p[1] - w[1]) * ez) / (ex * ex + ez * ez))), dx = p[0] - w[0] - ex * t, dz = p[1] - w[1] - ez * t; out(dx, dz, Math.hypot(dx, dz), r); } else if (o.k === 1) { const dx = p[0] - o.x, dz = p[1] - o.z; out(dx, dz, Math.hypot(dx, dz), r + o.r); } else box(o); }
      if (boxes) for (const o of boxes) box(o);
    } return hit;
  }
}
