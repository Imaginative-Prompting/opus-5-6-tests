// Runs all the screens: picks the ad for each sign, lays its pictures out and hands the result to the sign shader as one small texture.
import { gl, texture, upload, mipmap, program, fbo } from './gl.js';
import { signAvgVS, signAvgFS } from './glsl/sign.js';
import { ads, playlists } from './ads.js';
import { rng, smooth } from './math.js';
const TX = 24; // texels per row (see glsl/sign.js)
const lin = (h) => [1, 3, 5].map((i) => Math.pow(parseInt(h.slice(i, i + 2), 16) / 255, 2.2)), cache = new Map(); export const col = (h) => { if (typeof h !== 'string') return h; let c = cache.get(h); if (!c) cache.set(h, (c = lin(h))); return c; };
const WHITE = [1, 1, 1], BG = { flat: 0, grad: 1, disc: 2, rays: 3, cloud: 4, stripes: 5, bokeh: 6, plasma: 7 };
/** what an ad draws on */
class Board {
  constructor(rects) { this.R = rects; this.d = null; this.o = 0; this.n = 0; this.A = 1; this.dim = 1; }
  open(d, row, A) { this.d = d; this.o = row * TX * 4; this.n = 0; this.A = A; d.fill(0, this.o + 16, this.o + TX * 4); this.wide = A > 2; this.tall = A < 0.7; }
  bg(type, a, b, q = [0, 1, 0, 0], tm = 0) { const d = this.d, o = this.o + 16, ca = col(a), cb = col(b || a); d[o] = BG[type]; d[o + 1] = tm; d[o + 4] = ca[0]; d[o + 5] = ca[1]; d[o + 6] = ca[2]; d[o + 8] = cb[0]; d[o + 9] = cb[1]; d[o + 10] = cb[2]; d[o + 12] = q[0]; d[o + 13] = q[1]; d[o + 14] = q[2] || 0; d[o + 15] = q[3] || 0; }
  /** x,y centre 0..1 (y up); w,h box as fractions of the sign the picture must fit in; s scale, r turn, a opacity, c tint; cover fills the sign; add glows; mono paints the shape in the tint; scroll repeats sideways */
  put(name, o = {}) {
    const R = this.R[name]; if (!R || this.n >= 4) return; const { x = 0.5, y = 0.5, w = 0.9, h = 0.9, s = 1, r = 0, a = 1, c } = o, A = this.A, asp = R[5]; if (a <= 0.001) return; let sw, sh;
    if (o.cover) { if (A * o.cover > asp) { sw = A; sh = A / asp; } else { sh = 1; sw = asp; } } else if (o.fill) { sw = w * A; sh = h; } else { sh = Math.min(h, (w * A) / asp); sw = sh * asp; } sw *= s; sh *= s;
    const cr = Math.cos(r), sr = Math.sin(r), m0 = (cr * A) / sw, m1 = sr / sw, m2 = (-sr * A) / sh, m3 = cr / sh, d = this.d, k = this.o + (8 + this.n * 4) * 4; let tx = 0.5 - (m0 * x + m1 * y), ty = 0.5 - (m2 * x + m3 * y); if (o.scroll !== undefined) tx += o.scroll;
    const q = c ? col(c) : WHITE; d[k] = m0; d[k + 1] = m1; d[k + 2] = m2; d[k + 3] = m3; d[k + 4] = tx; d[k + 5] = ty; d[k + 6] = R[0]; d[k + 7] = (o.scroll !== undefined ? 1 : 0) + (o.add ? 2 : 0) + (o.mono ? 4 : 0); d[k + 8] = R[1]; d[k + 9] = R[2]; d[k + 10] = R[3]; d[k + 11] = R[4]; d[k + 12] = q[0]; d[k + 13] = q[1]; d[k + 14] = q[2]; d[k + 15] = a; this.n++;
  }
}
export class Signs {
  constructor(meta, art, images) {
    this.list = meta.signs; const N = (this.n = this.list.length); this.groups = meta.groups; this.data = new Float32Array(TX * 4 * N * 2); this.tex = texture({ format: gl.RGBA32F, w: TX, h: N * 2, filter: 'nearest' }); const B = (this.board = new Board(art.rects));
    this.art = texture({ target: gl.TEXTURE_2D_ARRAY, format: gl.RGBA8, w: art.size, h: art.size, d: art.pages + 1, mips: true, levels: 8, aniso: 8 }); images.forEach((im, i) => { gl.bindTexture(gl.TEXTURE_2D_ARRAY, this.art.t); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.texSubImage3D(gl.TEXTURE_2D_ARRAY, 0, 0, 0, i, art.size, art.size, 1, gl.RGBA, gl.UNSIGNED_BYTE, im); im.close?.(); }); mipmap(this.art); this.live = art.pages;
    B.R.photo = [art.pages, 0, 0, 0.5, 0.28125, 16 / 9]; this.photoAt = -1;
    this.st = this.list.map((s, i) => { const r = rng(i * 977 + 13), pl = playlists[s.n] || playlists['*']; return { pl, k: Math.floor(r() * pl.length), t: r() * 6, T: 9 + r() * 7, prev: -1, mix: 1, r }; }); this.time = 0; this.force = null;
    this.list.forEach((s, i) => { const d = this.data, o = i * 2 * TX * 4, p = playlists[s.n] || {}; d[o] = s.w; d[o + 1] = s.h; d[o + 2] = s.p; d[o + 3] = s.b * (p.gain || 1); d[o + 6] = s.k; d[o + 7] = 1; d[o + 8] = s.k ? 0 : s.m; d[o + 9] = s.k ? 2.4 : 0; });
    // average colour of every sign, then of every light group, both kept on the graphics card
    this.grid = [16, Math.ceil(N / 16)]; this.avg = texture({ format: gl.RGBA16F, w: 128, h: 128, mips: true, levels: 4 }); this.avgF = fbo([this.avg], null); this.pAvg = program('signAvg', signAvgVS, signAvgFS);
    const G = this.groups.length; this.area = new Float32Array(G); this.list.forEach((s) => { this.area[s.g] += s.k ? 0 : s.w * s.h; }); this.grp = texture({ format: gl.RGBA16F, w: G, h: 1, filter: 'nearest' }); this.grpF = fbo([this.grp], null);
    this.gw = texture({ format: gl.RGBA32F, w: N, h: 1, filter: 'nearest' }); const gw = new Float32Array(N * 4); this.list.forEach((s, i) => { gw[i * 4] = s.g; gw[i * 4 + 1] = s.k ? 0 : (s.w * s.h) / (this.area[s.g] || 1); }); upload(this.gw, gw, gl.RGBA, gl.FLOAT);
    this.pGrp = program('signGrp', `uniform sampler2D uW;uniform sampler2D uAvg;uniform ivec2 uGrid;uniform float uG;out vec3 vC;void main(){vec4 w=texelFetch(uW,ivec2(gl_InstanceID,0),0);ivec2 c=ivec2(gl_InstanceID%uGrid.x,gl_InstanceID/uGrid.x);vC=texelFetch(uAvg,c,3).rgb*w.y;gl_PointSize=1.;gl_Position=vec4((w.x+.5)/uG*2.-1.,0.,0.,1.);}`, `in vec3 vC;out vec4 o;void main(){o=vec4(vC,1.);}`);
  }
  /** sign index by name */
  id(n) { return this.list.findIndex((s) => s.n === n); }
  next(i) { const s = this.st[i]; s.prev = s.k; s.pt = s.t; s.k = (s.k + 1) % s.pl.length; s.t = 0; s.T = (ads[s.pl[s.k]]?.T || 10) + s.r() * 5; s.mix = 0; s.tr = Math.floor(s.r() * 3); }
  update(dt, o) {
    this.time += dt; const d = this.data, B = this.board; B.o2 = o;
    for (let i = 0; i < this.n; i++) {
      const s = this.st[i], L = this.list[i], A = L.w / L.h; s.t += dt; if (s.pl.length > 1 && s.t > s.T && !L.k) this.next(i); if (s.mix < 1) s.mix = Math.min(1, s.mix + dt / 0.7);
      const f = this.force && this.force(L.n, i), row = i * 2; B.sign = L.n; B.sec = this.time; if (s.mix < 1 && s.prev >= 0) { B.open(d, row, A); ads[s.pl[s.prev]].f(B, s.pt + s.t, s.T); }
      B.open(d, row + 1, A); (f || ads[s.pl[s.k]].f)(B, s.t, s.T, o); const q = row * TX * 4; d[q + 4] = s.mix < 1 ? smooth(0, 1, s.mix) : 1; d[q + 5] = s.tr || 0;
    }
    upload(this.tex, d, gl.RGBA, gl.FLOAT);
  }
  /** refresh the average colours (cheap: 8x8 pixels per sign) */
  light(R) {
    gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); gl.disable(gl.BLEND); gl.bindFramebuffer(gl.FRAMEBUFFER, this.avgF); gl.viewport(0, 0, 128, 128); const g = [16, 16]; this.pAvg.use().set('uGrid', g).tex('uSg', this.tex).tex('uArt', this.art).tex('uNoise', R.mat.noise); gl.bindVertexArray(null); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, this.n); mipmap(this.avg);
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.grpF); gl.viewport(0, 0, this.groups.length, 1); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); this.pGrp.use().set('uGrid', g).set('uG', this.groups.length).tex('uW', this.gw).tex('uAvg', this.avg); gl.drawArraysInstanced(gl.POINTS, 0, 1, this.n); gl.disable(gl.BLEND); gl.enable(gl.CULL_FACE);
  }
  /** put a picture (canvas, 1024x576) on the live page */
  photo(canvas) { gl.bindTexture(gl.TEXTURE_2D_ARRAY, this.art.t); gl.texSubImage3D(gl.TEXTURE_2D_ARRAY, 0, 0, 0, this.live, 1024, 576, 1, gl.RGBA, gl.UNSIGNED_BYTE, canvas); gl.generateMipmap(gl.TEXTURE_2D_ARRAY); this.hasPhoto = true; }
}
