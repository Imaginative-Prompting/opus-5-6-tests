// The frame: probes -> sun shadows -> mirror image for wet ground -> scene (4x MSAA) -> bloom -> film curve.
import { gl, caps, program, texture, fbo, renderbuffer, buffer, fullscreen, mipmap, FSQ, upload, timer, resetProgram } from './gl.js';
import './glsl/common.js';
import { facadeVS, facadeFS } from './glsl/facade.js';
import { groundVS, groundFS } from './glsl/ground.js';
import { solidVS, solidFS } from './glsl/solid.js';
import { signVS, signFS } from './glsl/sign.js';
import { shopVS, shopFS } from './glsl/shop.js';
import { skyVS, skyFS } from './glsl/sky.js';
import { carVS, carFS, depthCarVS } from './glsl/car.js';
import { downFS, upFS, finalFS, eyeFS } from './glsl/post.js';
import { makeMaterials, makeRipples, LAYER_SCALE } from './materials.js';
import { m4, mul, perspective, ortho, viewAxes, lookAt, invert, planes, norm, cross } from './math.js';
import { caps as C } from './gl.js';
export const PROBES = [ // position, canyon box x0,x1,z0,z1
  [-20, 14, -118, -62, 24, -150, -88], [-8, 16, -46, -48, 24, -76, -8], [6, 16, 28, -40, 34, 8, 70], [16, 16, 112, -22, 44, 88, 150], [34, 16, 200, -14, 66, 172, 236],
  [-18, 30, -196, -84, 24, -226, -170], [-120, 14, -2, -260, -40, -10, 10], [130, 14, -2, 30, 260, -10, 10], [-120, 14, 80, -260, -10, 71, 89], [0, 60, 20, -60, 60, -150, 230],
];
const ENV = 256, CUBE = 192, FR = 80; // sizes; floats in the frame block
export class Renderer {
  constructor(canvas) {
    this.canvas = canvas; this.mat = makeMaterials(); this.rip = makeRipples(); this.items = []; this.scale = 1; this.maxPixels = 3.7e6;
    const T = { uLayerScale: LAYER_SCALE }; this.static = T;
    this.P = {
      facade: program('facade', facadeVS, facadeFS), ground: program('ground', groundVS, groundFS), decal: program('decal', groundVS, groundFS, { BLEND: 1 }), solid: program('solid', solidVS, solidFS), inst: program('inst', solidVS, solidFS, { INST: 1 }), car: program('car', carVS, carFS), carL: program('carL', carVS, carFS, { LITE: 1, NO_DYN: 1 }), depthC: program('depthC', depthCarVS, 'void main(){}'), sign: program('sign', signVS, signFS), shop: program('shop', shopVS, shopFS), shopL: program('shopL', shopVS, shopFS, { LITE: 1, NO_DYN: 1 }), sky: program('sky', skyVS, skyFS),
      facadeL: program('facadeL', facadeVS, facadeFS, { LITE: 1, NO_DYN: 1 }), solidL: program('solidL', solidVS, solidFS, { LITE: 1, NO_DYN: 1 }), instL: program('instL', solidVS, solidFS, { LITE: 1, NO_DYN: 1, INST: 1 }), groundL: program('groundL', groundVS, groundFS, { LITE: 1, NO_DYN: 1 }),
      down: program('down', FSQ, downFS), up: program('up', FSQ, upFS), final: program('final', FSQ, finalFS),
      oct: program('oct', FSQ, `in vec2 vUV;uniform samplerCube uC;uniform float uL,uR;out vec4 o;vec3 od(vec2 p){p=(p-.5)/.4961;vec3 d=vec3(p.x,1.-abs(p.x)-abs(p.y),p.y);if(d.y<0.)d.xz=(1.-abs(d.zx))*vec2(d.x>=0.?1.:-1.,d.z>=0.?1.:-1.);return normalize(d);}
void main(){vec3 d=od(vUV);if(uR<=0.){o=vec4(textureLod(uC,d,0.).rgb,1.);return;}vec3 u=abs(d.y)<.9?vec3(0,1,0):vec3(1,0,0);vec3 t=normalize(cross(u,d)),b=cross(d,t);vec3 c=textureLod(uC,d,uL).rgb*1.2;float w=1.2;for(int i=0;i<12;i++){float a=float(i)*2.39996;float r=uR*sqrt((float(i)+.5)/12.);vec3 q=normalize(d+(t*cos(a)+b*sin(a))*r);float k=1.-.5*r/uR;c+=textureLod(uC,q,uL).rgb*k;w+=k;}o=vec4(c/w,1.);}`),
      unpackMip: program('unpackMip', FSQ, 'in vec2 vUV;uniform sampler2D uT;out vec4 o;void main(){vec3 c=texture(uT,vUV).rgb;float m=max(c.r,max(c.g,c.b));o=vec4(min(c/max(1.-m,.02),vec3(40.)),1.);}'),
      depth: program('depth', `layout(location=0) in vec3 aPos;uniform mat4 uM;void main(){gl_Position=uM*vec4(aPos,1.);}`, 'void main(){}'),
      depthI: program('depthI', `layout(location=0) in vec3 aPos;layout(location=6) in vec4 iPos;layout(location=7) in vec4 iRot;uniform mat4 uM;void main(){float c=cos(iPos.w),s=sin(iPos.w);vec3 P=aPos*iRot.xyz;P=vec3(c*P.x+s*P.z,P.y,-s*P.x+c*P.z)+iPos.xyz;gl_Position=uM*vec4(P,1.);}`, 'void main(){}'),
    };
    this.ubo = {}; for (const k of ['main', 'mirror', 'probe']) this.ubo[k] = buffer(gl.UNIFORM_BUFFER, FR * 4 + 128, gl.DYNAMIC_DRAW); this.fd = new Float32Array(FR + 32);
    this.env = texture({ target: gl.TEXTURE_2D_ARRAY, format: gl.R11F_G11F_B10F, w: ENV, h: ENV, d: PROBES.length, mips: true, levels: 6 }); this.envF = PROBES.map((_, i) => [0, 1, 2, 3, 4, 5].map((l) => fbo([this.env], null, { layer: i, level: l })));
    this.cube = texture({ target: gl.TEXTURE_CUBE_MAP, format: gl.R11F_G11F_B10F, w: CUBE, h: CUBE, mips: true }); this.cubeD = renderbuffer(gl.DEPTH_COMPONENT24, CUBE, CUBE); this.cubeF = [0, 1, 2, 3, 4, 5].map((i) => fbo([this.cube], this.cubeD, { layer: i }));
    this.uProbe = new Float32Array(40); this.uProbeBox = new Float32Array(40); PROBES.forEach((p, i) => { this.uProbe.set([p[0], p[1], p[2], 0], i * 4); this.uProbeBox.set(p.slice(3), i * 4); }); this.pi = 0; this.pf = 0; this.probeReady = 0;
    const SS = 4096, SD = 2048; this.shS = texture({ format: gl.DEPTH_COMPONENT24, w: SS, h: SS, compare: true }); this.shSF = fbo([], this.shS); this.shD = texture({ format: gl.DEPTH_COMPONENT24, w: SD, h: SD, compare: true }); this.shDF = fbo([], this.shD); this.sunVP = m4(); this.dynVP = m4(); this.sunKey = '';
    this.lm = texture({ format: gl.R11F_G11F_B10F, w: 1, h: 1 }); this.pv = texture({ target: gl.TEXTURE_3D, format: gl.RGBA16F, w: 2, h: 12, d: 2 }); this.pv0 = [-200, 0, -300, 2]; this.pv1 = [1 / 400, 1 / 40, 1 / 600, 0];
    this.view = m4(); this.proj = m4(); this.vp = m4(); this.ivp = m4(); this.pl = new Float32Array(24); this.tmp = m4(); this.frame = 0; this.eye = 1; this.post = { bloom: 0.04, sat: 1.14, contrast: 0.34, vig: 0.3, warm: 0, sharp: 0.18, fade: 1 };
    this.lods = 0; this.stat = {}; this.probeStep = 4; this.turn = 0; this.rr = 0; this.off = {};
  }
  /** lighter settings for graphics chips that cannot keep up */
  setLow(v) { if (this.low === v) return; this.low = v; this.probeStep = v ? 8 : 4; this.W = 0; }
  resize(w, h) { // w,h = drawing buffer size of the canvas
    if (this.W === w && this.H === h) return; this.W = w; this.H = h; const d = (t) => t && (t.rb ? gl.deleteRenderbuffer(t.rb) : gl.deleteTexture(t.t));
    for (const t of [this.cMS, this.dMS, this.hdr, this.mirT, this.mirD, ...(this.bl || [])]) d(t); for (const f of [this.fMS, this.fR, this.mirF, ...(this.blF || [])]) f && gl.deleteFramebuffer(f);
    const S = Math.min(this.low ? 2 : 4, caps.maxSamples); this.cMS = renderbuffer(gl.R11F_G11F_B10F, w, h, S); this.dMS = renderbuffer(gl.DEPTH_COMPONENT24, w, h, S); this.fMS = fbo([this.cMS], this.dMS); this.hdr = texture({ format: gl.R11F_G11F_B10F, w, h }); this.fR = fbo([this.hdr], null);
    const mk = this.low ? 0.34 : 0.5, mw = Math.max(64, Math.round(w * mk)), mh = Math.max(64, Math.round(h * mk)); this.mirT = texture({ format: gl.R11F_G11F_B10F, w: mw, h: mh, mips: true, levels: 6 }); this.mirD = renderbuffer(gl.DEPTH_COMPONENT24, mw, mh); this.mirF = fbo([this.mirT], this.mirD);
    this.bl = []; this.blF = []; let bw = w >> 1, bh = h >> 1; for (let i = 0; i < 7 && bw > 8 && bh > 8; i++) { const t = texture({ format: gl.R11F_G11F_B10F, w: bw, h: bh }); this.bl.push(t); this.blF.push(fbo([t], null)); bw >>= 1; bh >>= 1; }
  }
  frameData(which, vp, cam, env, o) {
    const f = this.fd; f.set(vp, 0); invert(this.tmp, vp); f.set(this.tmp, 16); f.set(this.sunVP, 32); f.set(this.dynVP, 48); let i = 64; const v4 = (a, b, c, d) => { f[i] = a; f[i + 1] = b; f[i + 2] = c; f[i + 3] = d; i += 4; }; const e = env;
    v4(cam[0], cam[1], cam[2], o.time); v4(...e.dir, e.shadows ? 1 : 0); v4(...e.sun, e.cloud); v4(...e.zen, e.skyGain); v4(...e.hor, e.glow); v4(...e.fog, e.fogD); v4(o.wet, o.rain, o.snow, o.wind); v4(o.w, o.h, 1 / o.w, 1 / o.h); v4(e.night, e.room, e.sign, e.lamp); v4(o.pass, e.exposure * (o.expo || 1), 0, 0.2); v4(...e.skyDir, e.star); v4(o.confetti || 0, o.flash || 0, 0, this.frame % 1024);
    gl.bindBuffer(gl.UNIFORM_BUFFER, this.ubo[which]); gl.bufferSubData(gl.UNIFORM_BUFFER, 0, f); gl.bindBufferBase(gl.UNIFORM_BUFFER, 0, this.ubo[which]);
  }
  common(p) { p.use(); if (p._st !== this) { p.set('uLayerScale', LAYER_SCALE); p.set('uProbeBox', this.uProbeBox); p._st = this; } p.set('uProbe', this.uProbe); p.tex('uAlb', this.mat.alb).tex('uNrm', this.mat.nrm).tex('uNoise', this.mat.noise).tex('uLM', this.lm).tex('uEnv', this.env).tex('uShS', this.shS).tex('uShD', this.shD).tex('uPV', this.pv).set('uPV0', this.pv0).set('uPV1', this.pv1); if (this.signs) p.tex('uSg', this.signs.tex).tex('uArt', this.signs.art); return p; }
  sunShadow(env, cam) {
    if (!env.shadows) return; const R = 420, key = env.dir.map((v) => v.toFixed(3)).join(), d = env.dir;
    if (key !== this.sunKey) {
      this.sunKey = key; const v = lookAt(m4(), [d[0] * 600, d[1] * 600, d[2] * 600 - 10], [0, 0, -10], Math.abs(d[1]) > 0.98 ? [0, 0, -1] : [0, 1, 0]); mul(this.sunVP, ortho(m4(), -R, R, -R, R, 10, 1500), v); planes(this.pl, this.sunVP);
      gl.bindFramebuffer(gl.FRAMEBUFFER, this.shSF); gl.viewport(0, 0, this.shS.w, this.shS.h); gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.clear(gl.DEPTH_BUFFER_BIT); gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(1.5, 3); gl.disable(gl.CULL_FACE);
      const p = this.P.depth.use().set('uM', this.sunVP); for (const n of ['facade', 'solid', 'sign', 'shop']) { const b = this.world.batches[n]; if (b) { b.cull(this.pl, [0, 0, 0]); b.draw(); } } gl.enable(gl.CULL_FACE); gl.disable(gl.POLYGON_OFFSET_FILL);
    }
    const v = lookAt(m4(), [cam[0] + d[0] * 150, cam[1] + d[1] * 150, cam[2] + d[2] * 150], cam, Math.abs(d[1]) > 0.98 ? [0, 0, -1] : [0, 1, 0]); mul(this.dynVP, ortho(m4(), -55, 55, -55, 55, 1, 400), v); planes(this.dynPl || (this.dynPl = new Float32Array(24)), this.dynVP); this.camPos = cam;
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.shDF); gl.viewport(0, 0, this.shD.w, this.shD.h); gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.clear(gl.DEPTH_BUFFER_BIT); gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(1.5, 3);
    for (const it of this.items) if (it.shadow) it.shadow(this, this.dynVP); gl.disable(gl.POLYGON_OFFSET_FILL);
  }
  scene(pass, pl, cam, minK) { // draws the world with the bound frame block; pass 0 main, 1 mirror, 2 probe
    const B = this.world.batches, L = pass > 0, P = this.P; gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.depthFunc(gl.LEQUAL); gl.disable(gl.BLEND); gl.enable(gl.CULL_FACE); gl.frontFace(pass === 1 ? gl.CW : gl.CCW);
    for (const it of this.items) if (it.draw && !this.off[it.prog || 'people']) it.draw(this, pass, pl, cam);
    const st = this.stat; const D = (b, p, k, far) => { if (!b || this.off[b.name]) return; b.cull(pl, cam, k, this.pvs?.(b), far); if (!b.m) return; p(); b.draw(); if (!pass) st[b === B.facade ? 'facade' : b === B.solid ? 'solid' : 'ground'] = b.tris | 0; };
    D(B.sign, () => this.common(P.sign), minK); D(B.solid, () => this.common(L ? P.solidL : P.solid), pass === 1 ? 0.03 : minK, pass === 1 ? 150 : undefined); if (!pass) D(B.detail, () => this.common(P.solid), 0.004, this.low ? 75 : 130); D(B.shop, () => { const p = this.common(L ? P.shopL : P.shop); if (!p._sh) { p._sh = 1; const A = this.world.meta.shopArt, g = (k) => new Float32Array(A.flatMap((a) => (a[k] || [0, 0, 0, 0, 0]).slice(1, 5))), l = (k) => new Float32Array(A.map((a) => (a[k] || [0])[0])); p.set('uBk', g(0)).set('uCd', g(1)).set('uBL', l(0)).set('uCL', l(1)); } }, minK); D(B.facade, () => this.common(L ? P.facadeL : P.facade).tex('uStyle', this.world.style), minK);
    if (pass !== 1) D(B.ground, () => this.common(L ? P.groundL : P.ground).tex('uMir', this.mirT).tex('uRip', this.rip.t).set('uMirS', this.mirS || [1, 1]), 0);
    if (pass === 0 && B.decal) { gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false); gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(-1, -2); D(B.decal, () => this.common(P.decal).tex('uMir', this.mirT).tex('uRip', this.rip.t).set('uMirS', this.mirS || [1, 1]), 0.0015); gl.disable(gl.POLYGON_OFFSET_FILL); gl.depthMask(true); gl.disable(gl.BLEND); }
    gl.disable(gl.CULL_FACE); gl.depthMask(false); this.common(P.sky); fullscreen(); gl.enable(gl.CULL_FACE);
    if (this.items.length) { gl.enable(gl.BLEND); for (const it of this.items) if (it.blend) it.blend(this, pass, pl, cam); gl.disable(gl.BLEND); } gl.depthMask(true); gl.frontFace(gl.CCW);
  }
  probes(env, o, faces = 1) {
    const DIR = [[[1, 0, 0], [0, -1, 0]], [[-1, 0, 0], [0, -1, 0]], [[0, 1, 0], [0, 0, 1]], [[0, -1, 0], [0, 0, -1]], [[0, 0, 1], [0, -1, 0]], [[0, 0, -1], [0, -1, 0]]], pr = m4(), v = m4(), vp = m4(), pl = new Float32Array(24);
    for (let k = 0; k < faces; k++) {
      const p = PROBES[this.pi], c = [p[0], p[1], p[2]], [d, u] = DIR[this.pf], b = [-d[0], -d[1], -d[2]], r = cross(u, b); viewAxes(v, c, r, u, b); perspective(pr, Math.PI / 2, 1, 0.3, 1600); mul(vp, pr, v); planes(pl, vp);
      this.frameData('probe', vp, c, env, { ...o, pass: 2, w: CUBE, h: CUBE, wet: 0, rain: 0 }); gl.bindFramebuffer(gl.FRAMEBUFFER, this.cubeF[this.pf]); gl.viewport(0, 0, CUBE, CUBE); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); this.scene(2, pl, c, 0.012);
      if (++this.pf === 6) {
        this.pf = 0; const i = this.pi; if (this.env._un !== 1) { }
        mipmap(this.cube); gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); const q = this.P.oct.use().tex('uC', this.cube); for (let l = 0; l < 6; l++) { gl.bindFramebuffer(gl.FRAMEBUFFER, this.envF[i][l]); gl.viewport(0, 0, ENV >> l, ENV >> l); q.set('uL', l ? l + 0.7 : 0).set('uR', l ? [0, 0.05, 0.13, 0.3, 0.6, 1.0][l] : 0); fullscreen(); } gl.enable(gl.CULL_FACE);
        this.uProbe[i * 4 + 3] = 1; this.probeReady = Math.max(this.probeReady, i + 1); if (this.probeReady < PROBES.length) this.pi = this.probeReady; else if (this.turn++ & 1) { this.rr = (this.rr + 1) % PROBES.length; this.pi = this.rr; } else { let b = 0, bd = 1e9; const c0 = this.camNow; PROBES.forEach((p, k) => { const d = (p[0] - c0[0]) ** 2 + (p[2] - c0[2]) ** 2; if (d < bd) { bd = d; b = k; } }); this.pi = b; }
      }
    }
  }
  /** cam: {pos, r, u, b, fov}; env from daylight(); o: {time, wet, rain, snow, wind} */
  render(cam, env, o) {
    this.frame++; const w = Math.max(320, Math.round(this.W * this.scale) & ~1), h = Math.max(180, Math.round(this.H * this.scale) & ~1); if (o.rain > 0) this.rip.draw(o.time);
    if (this.lightmap) { timer.begin('light'); this.lightmap.update(env, o); timer.end(); }
    this.envState = env; timer.begin('shadow'); this.sunShadow(env, cam.pos); timer.end();
    timer.begin('probes'); this.camNow = cam.pos; const boot = this.probeReady < PROBES.length; if (boot || this.frame % this.probeStep === 0) this.probes(env, o, boot ? 6 : 1); timer.end();
    viewAxes(this.view, cam.pos, cam.r, cam.u, cam.b); perspective(this.proj, cam.fov, this.W / this.H, 0.12, 3200); mul(this.vp, this.proj, this.view);
    if (o.wet > 0.02) {
      const pm = m4(); planes(pm.p = new Float32Array(24), this.mirVP(this.vp)); timer.begin('mirror'); const mw = Math.max(32, Math.round(this.mirT.w * w / this.W)), mh = Math.max(32, Math.round(this.mirT.h * h / this.H)); this.mirS = [mw / this.mirT.w, mh / this.mirT.h]; this.frameData('mirror', this.vp, cam.pos, env, { ...o, pass: 1, w: mw, h: mh }); gl.bindFramebuffer(gl.FRAMEBUFFER, this.mirF); gl.viewport(0, 0, mw, mh); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      this.scene(1, pm.p, cam.pos, 0.02); mipmap(this.mirT); timer.end();
    }
    planes(this.pl, this.vp); timer.begin('scene'); this.frameData('main', this.vp, cam.pos, env, { ...o, pass: 0, w, h }); gl.bindFramebuffer(gl.FRAMEBUFFER, this.fMS); gl.viewport(0, 0, w, h); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); this.scene(0, this.pl, cam.pos, 0.004); timer.end();
    timer.begin('post'); gl.bindFramebuffer(gl.READ_FRAMEBUFFER, this.fMS); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, this.fR); gl.blitFramebuffer(0, 0, w, h, 0, 0, w, h, gl.COLOR_BUFFER_BIT, gl.NEAREST); gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER, [gl.COLOR_ATTACHMENT0, gl.DEPTH_ATTACHMENT]);
    gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); gl.disable(gl.BLEND); const S = this.post, sx = w / this.W, sy = h / this.H;
    this.meter(env, o.dt || 0.016, sx, sy); let src = this.hdr; const dn = this.P.down.use(); this.bl.forEach((t, i) => { gl.bindFramebuffer(gl.FRAMEBUFFER, this.blF[i]); gl.viewport(0, 0, t.w, t.h); dn.tex('uT', src).set('uP', [1 / src.w, 1 / src.h, i ? 0 : 1, 0.35]); if (!i) dn.set('uSc', [sx, sy]); else dn.set('uSc', [1, 1]); fullscreen(); src = t; });
    const up = this.P.up.use(); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); for (let i = this.bl.length - 1; i > 0; i--) { gl.bindFramebuffer(gl.FRAMEBUFFER, this.blF[i - 1]); gl.viewport(0, 0, this.bl[i - 1].w, this.bl[i - 1].h); up.tex('uT', this.bl[i]).set('uP', [1 / this.bl[i].w, 1 / this.bl[i].h, 0.92, 0]); fullscreen(); } gl.disable(gl.BLEND);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, this.W, this.H); gl.bindBufferBase(gl.UNIFORM_BUFFER, 0, this.ubo.main); this.P.final.use().tex('uT', this.hdr).tex('uB', this.bl[0]).set('uG', [S.bloom, S.sat, S.contrast * (0.45 + 0.55 * env.night), S.vig]).set('uG2', [S.warm, S.sharp, this.eye, S.fade]).set('uSrc', [sx, sy, 1 / this.W, 1 / this.H]); fullscreen(); timer.end(); gl.enable(gl.CULL_FACE); timer.poll();
  }
  /** eyes adjust: the picture is metered in 96 patches every few frames and read back without waiting */
  meter(env, dt, sx, sy) {
    if (!this.eyeF) { this.eyeT = texture({ format: gl.RGBA8, w: 12, h: 8, filter: 'nearest' }); this.eyeF = fbo([this.eyeT], null); this.eyePx = new Uint8Array(384); this.eyeB = gl.createBuffer(); gl.bindBuffer(gl.PIXEL_PACK_BUFFER, this.eyeB); gl.bufferData(gl.PIXEL_PACK_BUFFER, 384, gl.STREAM_READ); gl.bindBuffer(gl.PIXEL_PACK_BUFFER, null); this.eyeP = program('eye', FSQ, eyeFS); this.eyeTo = 1; this.eyeN = 0; }
    if (this.eyeS) { const r = gl.clientWaitSync(this.eyeS, 0, 0); if (r !== gl.TIMEOUT_EXPIRED) { gl.deleteSync(this.eyeS); this.eyeS = null; gl.bindBuffer(gl.PIXEL_PACK_BUFFER, this.eyeB); gl.getBufferSubData(gl.PIXEL_PACK_BUFFER, 0, this.eyePx); gl.bindBuffer(gl.PIXEL_PACK_BUFFER, null);
      let a = 0, W = 0; for (let y = 0; y < 8; y++) for (let x = 0; x < 12; x++) { const q = this.eyePx[(y * 12 + x) * 4] / 255, l = q * q, w = (y < 5 ? 1.5 : 0.6) * (x > 1 && x < 10 ? 1.3 : 1); a += Math.log(Math.max(0.0008, l / (1.004 - l))) * w; W += w; } a = Math.exp(a / W); this.eyeAvg = a;
      const n = env.night, key = 0.215 + (0.062 - 0.215) * n, lo = 0.9, hi = 3.0 + (1.5 - 3.0) * n, p = 0.72 + (0.4 - 0.72) * n; this.eyeTo = Math.min(hi, Math.max(lo, (key / a) ** p)); } }
    else if (this.frame % 5 === 0) { gl.bindFramebuffer(gl.FRAMEBUFFER, this.eyeF); gl.viewport(0, 0, 12, 8); this.eyeP.use().tex('uT', this.hdr).set('uS', [sx, sy]); fullscreen(); gl.bindBuffer(gl.PIXEL_PACK_BUFFER, this.eyeB); gl.readPixels(0, 0, 12, 8, gl.RGBA, gl.UNSIGNED_BYTE, 0); gl.bindBuffer(gl.PIXEL_PACK_BUFFER, null); this.eyeS = gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE, 0); }
    this.eyeN++; this.eye += (this.eyeTo - this.eye) * (this.eyeN < 40 ? 0.5 : 1 - Math.exp(-dt * 1.5));
  }
  mirVP(vp) { const m = this.tmp2 || (this.tmp2 = m4()); m.set(vp); // vp * (y -> 0.3 - y)
    for (let r = 0; r < 4; r++) { m[12 + r] = vp[12 + r] + vp[4 + r] * 0.3; m[4 + r] = -vp[4 + r]; } return m; }
}
