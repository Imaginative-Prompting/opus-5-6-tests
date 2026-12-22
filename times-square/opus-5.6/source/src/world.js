// Static world: three big vertex batches cut into chunks that are culled and sorted on the processor and sent as multi-draws.
import { gl, caps, buffer, vao, texture, upload } from './gl.js';
import { boxVisible } from './math.js';
export const ATTRS = (st = 36) => [[0, 3, gl.FLOAT, 0, st, 0], [1, 4, gl.BYTE, 1, st, 12], [2, 2, gl.FLOAT, 0, st, 16], [3, 2, gl.UNSIGNED_SHORT, 1, st, 24], [4, 4, gl.UNSIGNED_BYTE, 0, st, 28, 0, true], [5, 4, gl.UNSIGNED_BYTE, 1, st, 32]];
export class Batch {
  constructor(v, i, chunks) {
    this.vb = buffer(gl.ARRAY_BUFFER, v); gl.bindVertexArray(null); this.ib = buffer(gl.ELEMENT_ARRAY_BUFFER, i); this.vao = vao([{ buf: this.vb, attrs: ATTRS() }], this.ib);
    const n = chunks.length; this.n = n; this.s = new Int32Array(n); this.c = new Int32Array(n); this.b = new Float32Array(n * 6); this.tag = chunks.map((c) => c[8]);
    chunks.forEach((c, k) => { this.s[k] = c[0]; this.c[k] = c[1]; for (let j = 0; j < 6; j++) this.b[k * 6 + j] = c[2 + j]; });
    this.off = new Int32Array(n); this.cnt = new Int32Array(n); this.key = new Float32Array(n); this.vis = new Int32Array(n); this.order = null; this.tris = 0;
  }
  /** pvs: optional Uint8Array of chunk visibility; minPx: drop chunks smaller than this many pixels */
  cull(pl, cam, minK = 0, pvs = null, far = 0) {
    let m = 0; const f2 = far ? far * far : 1e12; const b = this.b, k = this.key, v = this.vis;
    for (let i = 0; i < this.n; i++) {
      if (pvs && !pvs[i]) continue; const o = i * 6; if (!boxVisible(pl, b[o], b[o + 1], b[o + 2], b[o + 3], b[o + 4], b[o + 5])) continue;
      const dx = Math.max(b[o] - cam[0], 0, cam[0] - b[o + 3]), dy = Math.max(b[o + 1] - cam[1], 0, cam[1] - b[o + 4]), dz = Math.max(b[o + 2] - cam[2], 0, cam[2] - b[o + 5]), d = dx * dx + dy * dy + dz * dz; if (d > f2) continue;
      if (minK) { const s = Math.max(b[o + 3] - b[o], b[o + 4] - b[o + 1], b[o + 5] - b[o + 2]); if (s * s < d * minK * minK) continue; }
      k[i] = d; v[m++] = i;
    }
    const a = v.subarray(0, m); a.sort((p, q) => k[p] - k[q]); this.m = m; this.tris = 0;
    for (let i = 0; i < m; i++) { const c = a[i]; this.off[i] = this.s[c] * 4; this.cnt[i] = this.c[c]; this.tris += this.c[c] / 3; }
    return m;
  }
  draw() { if (!this.m) return; gl.bindVertexArray(this.vao); this.emit(this.m); }
  emit(m) { if (caps.multi) caps.multi.multiDrawElementsWEBGL(gl.TRIANGLES, this.cnt, 0, gl.UNSIGNED_INT, this.off, 0, m); else for (let i = 0; i < m; i++) gl.drawElements(gl.TRIANGLES, this.cnt[i], gl.UNSIGNED_INT, this.off[i]); }
}
export function loadWorld(meta, bin) {
  const w = { batches: {}, meta }, u8 = (r) => new Uint8Array(bin.buffer, bin.byteOffset + r[0], r[1]);
  for (const [n, b] of Object.entries(meta.batches)) { w.batches[n] = new Batch(u8(b.v), u8(b.i), b.chunks); w.batches[n].name = n; }
  w.style = texture({ format: gl.RGBA32F, w: meta.styleSize[0], h: meta.styleSize[1], filter: 'nearest' }); upload(w.style, new Float32Array(u8(meta.styleTex).slice().buffer), gl.RGBA, gl.FLOAT);
  return w;
}
