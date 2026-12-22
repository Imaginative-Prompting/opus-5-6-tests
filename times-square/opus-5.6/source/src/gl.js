// Thin WebGL2 layer: context, programs with #includes and #defines, textures, targets, GPU timers.
export let gl = null;
export const caps = { aniso: 0, multi: null, timer: null, floatLinear: false, maxSamples: 4 };
export function initGL(canvas) {
  gl = canvas.getContext('webgl2', { alpha: false, antialias: false, depth: false, stencil: false, powerPreference: 'high-performance', preserveDrawingBuffer: false, desynchronized: false });
  if (!gl) throw new Error('This needs a browser with WebGL 2.');
  if (!gl.getExtension('EXT_color_buffer_float')) throw new Error('This graphics card cannot draw to HDR targets.');
  gl.getExtension('EXT_float_blend'); caps.floatLinear = !!gl.getExtension('OES_texture_float_linear');
  const a = gl.getExtension('EXT_texture_filter_anisotropic'); if (a) caps.aniso = Math.min(8, gl.getParameter(a.MAX_TEXTURE_MAX_ANISOTROPY_EXT));
  caps.multi = gl.getExtension('WEBGL_multi_draw'); caps.timer = gl.getExtension('EXT_disjoint_timer_query_webgl2');
  caps.parallel = gl.getExtension('KHR_parallel_shader_compile');
  caps.maxSamples = Math.max(...gl.getInternalformatParameter(gl.RENDERBUFFER, gl.R11F_G11F_B10F, gl.SAMPLES), 0);
  gl.enable(gl.CULL_FACE); gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
  return gl;
}
export const chunks = {};
const UBO = { Frame: 0, Bones: 1 };
/** uniform setters that skip values already set */
class Program {
  constructor(name, vs, fs, defs) { this.name = name; this.src = [vs, fs, defs]; this.p = null; this.u = {}; this.start(); }
  start() {
    const [vs, fs, defs] = this.src, head = '#version 300 es\nprecision highp float;precision highp int;precision highp sampler2DArray;precision highp sampler3D;precision highp samplerCube;precision highp sampler2DShadow;\n' + Object.entries(defs || {}).filter(([, v]) => v !== false && v !== 0 || v === 0).map(([k, v]) => `#define ${k} ${v === true ? 1 : v}\n`).join('');
    const inc = (s, d = 0) => s.replace(/^[ \t]*#include <(\w+)>/gm, (_, n) => { if (!(n in chunks)) throw new Error('no chunk ' + n); return d > 6 ? '' : inc(chunks[n], d + 1); });
    const sh = (t, s) => { const o = gl.createShader(t); o.txt = head + inc(s); gl.shaderSource(o, o.txt); gl.compileShader(o); return o; };
    this.v = sh(gl.VERTEX_SHADER, vs); this.f = sh(gl.FRAGMENT_SHADER, fs); this.p = gl.createProgram(); gl.attachShader(this.p, this.v); gl.attachShader(this.p, this.f); gl.linkProgram(this.p); this.ready = false;
  }
  done() { return !caps.parallel || gl.getProgramParameter(this.p, caps.parallel.COMPLETION_STATUS_KHR); }
  finish() {
    if (this.ready) return; const p = this.p;
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) {
      for (const s of [this.v, this.f]) if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { const log = gl.getShaderInfoLog(s) || '', L = s.txt.split('\n'); const n = [...log.matchAll(/0:(\d+)/g)].slice(0, 4).map((m) => `${m[1]}: ${L[m[1] - 1]}`).join('\n'); throw new Error(`shader ${this.name}: ${log}\n${n}`); }
      throw new Error(`program ${this.name}: ${gl.getProgramInfoLog(p)}`);
    }
    gl.useProgram(p); let unit = 0; const n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
    for (let i = 0; i < n; i++) {
      const a = gl.getActiveUniform(p, i), nm = a.name.replace('[0]', ''), loc = gl.getUniformLocation(p, a.name); if (!loc) continue;
      const S = [gl.SAMPLER_2D, gl.SAMPLER_3D, gl.SAMPLER_CUBE, gl.SAMPLER_2D_ARRAY, gl.SAMPLER_2D_SHADOW, gl.UNSIGNED_INT_SAMPLER_2D, gl.INT_SAMPLER_2D, gl.UNSIGNED_INT_SAMPLER_2D_ARRAY].includes(a.type);
      this.u[nm] = { loc, type: a.type, size: a.size, unit: S ? unit : -1, target: { [gl.SAMPLER_3D]: gl.TEXTURE_3D, [gl.SAMPLER_CUBE]: gl.TEXTURE_CUBE_MAP, [gl.SAMPLER_2D_ARRAY]: gl.TEXTURE_2D_ARRAY, [gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]: gl.TEXTURE_2D_ARRAY }[a.type] || gl.TEXTURE_2D };
      if (S) { gl.uniform1i(loc, unit); unit += a.size; }
    }
    if (unit > 16) console.error(`${this.name} uses ${unit} textures`);
    for (const b in UBO) { const k = gl.getUniformBlockIndex(p, b); if (k !== gl.INVALID_INDEX) gl.uniformBlockBinding(p, k, UBO[b]); }
    this.ready = true;
  }
  use() { if (!this.ready) this.finish(); if (cur !== this.p) { gl.useProgram(this.p); cur = this.p; } return this; }
  set(name, v) {
    const u = this.u[name]; if (!u) return this;
    switch (u.type) {
      case gl.FLOAT: u.size > 1 ? gl.uniform1fv(u.loc, v) : gl.uniform1f(u.loc, v); break;
      case gl.INT: case gl.BOOL: u.size > 1 ? gl.uniform1iv(u.loc, v) : gl.uniform1i(u.loc, v); break;
      case gl.UNSIGNED_INT: gl.uniform1ui(u.loc, v); break;
      case gl.FLOAT_VEC2: gl.uniform2fv(u.loc, v); break; case gl.FLOAT_VEC3: gl.uniform3fv(u.loc, v); break; case gl.FLOAT_VEC4: gl.uniform4fv(u.loc, v); break;
      case gl.INT_VEC2: gl.uniform2iv(u.loc, v); break; case gl.FLOAT_MAT4: gl.uniformMatrix4fv(u.loc, false, v); break; case gl.FLOAT_MAT3: gl.uniformMatrix3fv(u.loc, false, v); break;
      default: throw new Error('uniform type ' + name);
    }
    return this;
  }
  tex(name, t) { const u = this.u[name]; if (!u || !t) return this; gl.activeTexture(gl.TEXTURE0 + u.unit); gl.bindTexture(u.target, t.t || t); return this; }
}
let cur = null; export const resetProgram = () => { cur = null; };
export const programs = [];
export function program(name, vs, fs, defs) { const p = new Program(name, vs, fs, defs); programs.push(p); return p; }
export function texture(o) {
  const T = o.target || gl.TEXTURE_2D, t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + 15); gl.bindTexture(T, t);
  const lv = o.mips ? (o.levels || Math.floor(Math.log2(Math.max(o.w, o.h))) + 1) : 1;
  if (T === gl.TEXTURE_2D || T === gl.TEXTURE_CUBE_MAP) gl.texStorage2D(T, lv, o.format, o.w, o.h); else gl.texStorage3D(T, lv, o.format, o.w, o.h, o.d);
  const f = o.filter === 'nearest' ? gl.NEAREST : gl.LINEAR;
  gl.texParameteri(T, gl.TEXTURE_MIN_FILTER, o.mips ? (o.filter === 'nearest' ? gl.NEAREST_MIPMAP_NEAREST : gl.LINEAR_MIPMAP_LINEAR) : f); gl.texParameteri(T, gl.TEXTURE_MAG_FILTER, f);
  const w = o.wrap === 'repeat' ? gl.REPEAT : gl.CLAMP_TO_EDGE; gl.texParameteri(T, gl.TEXTURE_WRAP_S, o.wrapS || w); gl.texParameteri(T, gl.TEXTURE_WRAP_T, w); if (T === gl.TEXTURE_3D) gl.texParameteri(T, gl.TEXTURE_WRAP_R, w);
  if (o.aniso && caps.aniso) gl.texParameterf(T, 0x84fe, Math.min(o.aniso, caps.aniso));
  if (o.compare) { gl.texParameteri(T, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE); gl.texParameteri(T, gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL); }
  return { t, w: o.w, h: o.h, d: o.d, levels: lv, target: T, format: o.format };
}
export function upload(t, data, fmt, type, o = {}) {
  gl.activeTexture(gl.TEXTURE0 + 15); gl.bindTexture(t.target, t.t);
  if (t.target === gl.TEXTURE_2D) gl.texSubImage2D(t.target, o.level || 0, 0, 0, o.w || t.w, o.h || t.h, fmt, type, data); else gl.texSubImage3D(t.target, o.level || 0, 0, 0, o.z || 0, o.w || t.w, o.h || t.h, o.d || t.d, fmt, type, data);
}
export function mipmap(t) { gl.activeTexture(gl.TEXTURE0 + 15); gl.bindTexture(t.target, t.t); gl.generateMipmap(t.target); }
export function fbo(colors, depth, o = {}) {
  const f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, f);
  const at = (a, t) => { if (!t) return; if (t.rb) gl.framebufferRenderbuffer(gl.FRAMEBUFFER, a, gl.RENDERBUFFER, t.rb); else if (t.target === gl.TEXTURE_2D) gl.framebufferTexture2D(gl.FRAMEBUFFER, a, gl.TEXTURE_2D, t.t, o.level || 0); else if (t.target === gl.TEXTURE_CUBE_MAP) gl.framebufferTexture2D(gl.FRAMEBUFFER, a, gl.TEXTURE_CUBE_MAP_POSITIVE_X + (o.layer || 0), t.t, o.level || 0); else gl.framebufferTextureLayer(gl.FRAMEBUFFER, a, t.t, o.level || 0, o.layer || 0); };
  colors.forEach((c, i) => at(gl.COLOR_ATTACHMENT0 + i, c)); at(gl.DEPTH_ATTACHMENT, depth);
  if (colors.length > 1) gl.drawBuffers(colors.map((_, i) => gl.COLOR_ATTACHMENT0 + i)); if (!colors.length) { gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE); }
  const s = gl.checkFramebufferStatus(gl.FRAMEBUFFER); if (s !== gl.FRAMEBUFFER_COMPLETE) console.error('framebuffer incomplete 0x' + s.toString(16));
  return f;
}
export function renderbuffer(format, w, h, samples = 0) { const rb = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, rb); samples ? gl.renderbufferStorageMultisample(gl.RENDERBUFFER, samples, format, w, h) : gl.renderbufferStorage(gl.RENDERBUFFER, format, w, h); return { rb, w, h }; }
export function buffer(target, data, usage) { const b = gl.createBuffer(); gl.bindBuffer(target, b); gl.bufferData(target, data, usage || gl.STATIC_DRAW); return b; }
/** attrs: [loc, size, type, normalized, stride, offset, divisor, integer] */
export function vao(list, index) {
  const v = gl.createVertexArray(); gl.bindVertexArray(v);
  for (const { buf, attrs } of list) { gl.bindBuffer(gl.ARRAY_BUFFER, buf); for (const [l, s, t, n, st, of, dv, int] of attrs) { gl.enableVertexAttribArray(l); int ? gl.vertexAttribIPointer(l, s, t, st, of) : gl.vertexAttribPointer(l, s, t, !!n, st, of); if (dv) gl.vertexAttribDivisor(l, dv); } }
  if (index) gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, index); gl.bindVertexArray(null); return v;
}
let quadVao = null;
export function fullscreen() { if (!quadVao) quadVao = gl.createVertexArray(); gl.bindVertexArray(quadVao); gl.drawArrays(gl.TRIANGLES, 0, 3); }
export const FSQ = `out vec2 vUV;void main(){vec2 p=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));vUV=p;gl_Position=vec4(p*2.-1.,0.,1.);}`;
/** GPU timing per named pass; results arrive a few frames late. Off unless enabled. */
export const timer = {
  on: false, res: {}, pend: [], open: null,
  begin(n) { if (!this.on || !caps.timer || this.open) return; const q = gl.createQuery(); gl.beginQuery(caps.timer.TIME_ELAPSED_EXT, q); this.open = { n, q }; },
  end() { if (!this.open) return; gl.endQuery(caps.timer.TIME_ELAPSED_EXT); this.pend.push(this.open); this.open = null; },
  poll() { while (this.pend.length && gl.getQueryParameter(this.pend[0].q, gl.QUERY_RESULT_AVAILABLE)) { const { n, q } = this.pend.shift(), v = gl.getQueryParameter(q, gl.QUERY_RESULT) / 1e6; gl.deleteQuery(q); const r = this.res[n] || (this.res[n] = []); r.push(v); if (r.length > 60) r.shift(); } },
  best() { const o = {}; for (const k in this.res) { const a = [...this.res[k]].sort((x, y) => x - y); o[k] = +a[Math.floor(a.length * 0.1)].toFixed(3); } return o; },
  report() { const o = {}; for (const k in this.res) { const a = [...this.res[k]].sort((x, y) => x - y); o[k] = +a[a.length >> 1].toFixed(3); } return o; },
};
