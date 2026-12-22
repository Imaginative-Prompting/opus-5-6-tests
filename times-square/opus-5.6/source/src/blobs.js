// Contact shadows and pools of light on the ground, all in two draws.
import { gl, buffer, vao, program } from './gl.js';
import { blobVS, blobFS } from './glsl/car.js';
const N = 4096, F = 12;
export class Blobs {
  constructor() { this.a = new Float32Array(N * F); this.b = new Float32Array(N * F); this.na = 0; this.nb = 0; this.bufs = [0, 1].map(() => buffer(gl.ARRAY_BUFFER, this.a.byteLength, gl.DYNAMIC_DRAW)); this.vaos = this.bufs.map((b) => vao([{ buf: b, attrs: [[0, 4, gl.FLOAT, 0, 48, 0, 1], [1, 4, gl.FLOAT, 0, 48, 16, 1], [2, 4, gl.FLOAT, 0, 48, 32, 1]] }])); this.pm = program('blobMul', blobVS, blobFS); this.pa = program('blobAdd', blobVS, blobFS, { ADD: 1 }); }
  start() { this.na = this.nb = 0; }
  dark(x, y, z, yaw, w, l, k, s) { if (this.na >= N) return; const o = this.na++ * F, a = this.a; a[o] = x; a[o + 1] = y; a[o + 2] = z; a[o + 3] = yaw; a[o + 4] = w; a[o + 5] = l; a[o + 6] = k; a[o + 7] = s; }
  light(x, y, z, yaw, w, l, k, s, r, g, b) { if (this.nb >= N) return; const o = this.nb++ * F, a = this.b; a[o] = x; a[o + 1] = y; a[o + 2] = z; a[o + 3] = yaw; a[o + 4] = w; a[o + 5] = l; a[o + 6] = k; a[o + 7] = s; a[o + 8] = r; a[o + 9] = g; a[o + 10] = b; }
  up() { if (this.na) { gl.bindBuffer(gl.ARRAY_BUFFER, this.bufs[0]); gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.a, 0, this.na * F); } if (this.nb) { gl.bindBuffer(gl.ARRAY_BUFFER, this.bufs[1]); gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.b, 0, this.nb * F); } }
  blend(R, pass) { if (pass) return; if (this.na) { gl.blendFunc(gl.DST_COLOR, gl.ZERO); this.pm.use(); gl.bindVertexArray(this.vaos[0]); gl.disable(gl.CULL_FACE); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, this.na); } if (this.nb) { gl.blendFunc(gl.ONE, gl.ONE); this.pa.use(); gl.bindVertexArray(this.vaos[1]); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, this.nb); } gl.enable(gl.CULL_FACE); }
}
