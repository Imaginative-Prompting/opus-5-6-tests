// Draws thousands of repeated objects: culls and picks detail levels on the processor, sends one instance buffer, one draw per model and level.
import { gl, buffer, vao } from './gl.js';
import { ATTRS } from './world.js';
const F = 12; // floats per instance: x y z yaw | sx sy sz bits | r g b -
export class Instances {
  constructor(meta, bin, prog = 'inst') {
    this.prog = prog; this.unit = prog !== 'inst'; this.far = [420, 90]; // unit: rows 4..6 are not scales
    const u8 = (r) => new Uint8Array(bin.buffer, bin.byteOffset + r[0], r[1]); this.vb = buffer(gl.ARRAY_BUFFER, u8(meta.v)); gl.bindVertexArray(null); this.ib = buffer(gl.ELEMENT_ARRAY_BUFFER, u8(meta.i));
    this.names = Object.keys(meta.m); this.m = this.names.map((n) => ({ n, ...meta.m[n], st: null, k: 0, dyn: null, dn: 0 })); this.by = Object.fromEntries(this.m.map((m) => [m.n, m]));
    this.cap = 8192; this.data = new Float32Array(this.cap * F); this.ibuf = [0, 1, 2].map(() => buffer(gl.ARRAY_BUFFER, this.data.byteLength, gl.DYNAMIC_DRAW)); this.vaos = this.ibuf.map((b) => vao([{ buf: this.vb, attrs: ATTRS() }, { buf: b, attrs: [[6, 4, gl.FLOAT, 0, F * 4, 0, 1], [7, 4, gl.FLOAT, 0, F * 4, 16, 1], [8, 4, gl.FLOAT, 0, F * 4, 32, 1]] }], this.ib)); this.bits = null; this.groups = []; this.scale = 1; this.tris = 0; this.n = 0;
  }
  /** fixed objects: list of [x,y,z,yaw,scale,r,g,b,signal index] per model */
  fixed(inst) { for (const [n, L] of Object.entries(inst)) { const m = this.by[n]; if (!m) { console.warn('no model', n); continue; } const a = new Float32Array(L.length * 9); L.forEach((q, i) => a.set(q, i * 9)); m.st = a; m.k = L.length; } }
  /** moving objects for this frame: Float32Array rows of F floats */
  moving(n, data, count) { const m = this.by[n]; m.dyn = data; m.dn = count; }
  gather(pl, cam, far, detail, slot, min = 0) {
    const G = this.groups; G.length = 0; let o = 0, D = this.data; const s2 = this.scale * detail, X = cam[0], Y = cam[1], Z = cam[2]; this.tris = 0;
    for (const m of this.m) {
      const L = m.d.length, end = Math.min(m.d[L - 1] * s2, far); if (!m.k && !m.dn) continue; const lod = this._l || (this._l = [[], [], [], []]); for (const l of lod) l.length = 0; const rb = m.r, yb = m.y;
      const test = (x, y, z, s) => { const dx = x - X, dz = z - Z, dy = y + yb - Y, d2 = dx * dx + dz * dz + dy * dy, r = rb * s, e = end + r; if (d2 > e * e) return -1; for (let i = 0; i < 24; i += 4) if (pl[i] * x + pl[i + 1] * (y + yb * s) + pl[i + 2] * z + pl[i + 3] < -r) return -1; const d = Math.sqrt(d2) / s; let l = 0; while (l < L - 1 && d > m.d[l] * s2) l++; return Math.max(l, Math.min(min, L - 1)); };
      const a = m.st; for (let i = 0; i < m.k; i++) { const q = i * 9, l = test(a[q], a[q + 1], a[q + 2], a[q + 4]); if (l >= 0) lod[l].push(i); } const dn = m.dn, b = m.dyn; for (let i = 0; i < dn; i++) { const q = i * F, l = test(b[q], b[q + 1], b[q + 2], this.unit ? 1 : b[q + 4]); if (l >= 0) lod[l].push(-1 - i); }
      for (let l = 0; l < L; l++) { const V = lod[l]; if (!V.length) continue; if ((o + V.length) * F > D.length) break; G.push(m.lod[l][0], m.lod[l][1], o, V.length); this.tris += (V.length * m.lod[l][1]) / 3;
        for (const i of V) { const p = o * F; if (i >= 0) { const q = i * 9; D[p] = a[q]; D[p + 1] = a[q + 1]; D[p + 2] = a[q + 2]; D[p + 3] = a[q + 3]; D[p + 4] = D[p + 5] = D[p + 6] = a[q + 4]; const c = a[q + 8]; D[p + 7] = c >= 0 && this.bits ? this.bits[c] : 0; D[p + 8] = a[q + 5] / 255; D[p + 9] = a[q + 6] / 255; D[p + 10] = a[q + 7] / 255; } else { const q = (-1 - i) * F; for (let k = 0; k < F; k++) D[p + k] = b[q + k]; } o++; } }
    }
    this.n = o; if (!o) return 0; gl.bindBuffer(gl.ARRAY_BUFFER, this.ibuf[slot]); gl.bufferSubData(gl.ARRAY_BUFFER, 0, D, 0, o * F); return o;
  }
  emit(slot) { gl.bindVertexArray(this.vaos[slot]); gl.bindBuffer(gl.ARRAY_BUFFER, this.ibuf[slot]); const G = this.groups; for (let i = 0; i < G.length; i += 4) { const b = G[i + 2] * F * 4; gl.vertexAttribPointer(6, 4, gl.FLOAT, false, F * 4, b); gl.vertexAttribPointer(7, 4, gl.FLOAT, false, F * 4, b + 16); gl.vertexAttribPointer(8, 4, gl.FLOAT, false, F * 4, b + 32); gl.drawElementsInstanced(gl.TRIANGLES, G[i + 1], gl.UNSIGNED_INT, G[i] * 4, G[i + 3]); } }
  draw(R, pass, pl, cam) { if (pass === 2) return; const m = pass === 1; if (!this.gather(pl, cam, this.far[pass], m ? 0.6 : 1, m ? 1 : 0, m ? 1 : 0)) return; const p = R.common(R.P[this.prog + (m ? 'L' : '')]); this.bind?.(p); gl.disable(gl.CULL_FACE); this.emit(m ? 1 : 0); gl.enable(gl.CULL_FACE); if (!m) R.stat[this.prog] = this.tris | 0; }
  shadow(R, vp) { const pl = R.dynPl; if (!pl || !this.gather(pl, R.camPos, 75, 0.7, 2, 0)) return; (this.unit ? R.P.depthC : R.P.depthI).use().set('uM', vp); gl.disable(gl.CULL_FACE); this.emit(2); gl.enable(gl.CULL_FACE); }
}
