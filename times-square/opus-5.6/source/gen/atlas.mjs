// Lightmap charts: flat rectangles of world surface, shelf-packed into one atlas. The baker reads the same list.
export class Atlas {
  constructor(w, h) { this.w = w; this.h = h; this.charts = []; }
  /** o origin, u/v unit axes, U/V extents in metres, n normal, tx metres per texel */
  add(o, u, v, U, W, n, tx, tag = 0) {
    const c = { o, u, v, U, V: W, n, nu: Math.max(2, Math.min(1000, Math.ceil(U / tx) + 1)), nv: Math.max(2, Math.min(1000, Math.ceil(W / tx) + 1)), x: 0, y: 0, tag }; this.charts.push(c); const A = this;
    c.uv = (p) => { const d = [p[0] - o[0], p[1] - o[1], p[2] - o[2]], a = (d[0] * u[0] + d[1] * u[1] + d[2] * u[2]) / (U || 1), b = (d[0] * v[0] + d[1] * v[1] + d[2] * v[2]) / (W || 1); const cl = (t) => (t < 0 ? 0 : t > 1 ? 1 : t); return [Math.round(((c.x + 0.5 + cl(a) * (c.nu - 1)) / A.w) * 65535), Math.round(((c.y + 0.5 + cl(b) * (c.nv - 1)) / A.h) * 65535)]; };
    return c;
  }
  /** pack must run before any vertex asks for uv() */
  pack() {
    const s = [...this.charts].sort((a, b) => b.nv - a.nv || b.nu - a.nu); let x = 1, y = 1, row = 0, bad = 0;
    for (const c of s) { if (x + c.nu + 1 > this.w) { x = 1; y += row + 1; row = 0; } if (y + c.nv + 1 > this.h) { bad++; c.x = 0; c.y = 0; continue; } c.x = x; c.y = y; x += c.nu + 1; row = Math.max(row, c.nv); }
    this.used = (y + row) / this.h; if (bad) console.log('ATLAS OVERFLOW', bad, 'charts'); return this;
  }
}
