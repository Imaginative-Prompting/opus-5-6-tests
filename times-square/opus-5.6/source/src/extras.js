// Things in the air (rain, snow, confetti) and things to find: the ball, your picture on the big screen, seats, trains, street performers.
import { gl, buffer, vao, program } from './gl.js';
import { clamp, damp, dampAngle, smooth, rng, DEG } from './math.js';
import { photoAd } from './ads.js';
import { Pigeons } from './pigeons.js';
const N = 15000;
class Air { // rain streaks, snowflakes and confetti: one box of particles that travels with the camera, moved entirely on the graphics card
  constructor() {
    const r = rng(77), d = new Float32Array(N * 4); for (let i = 0; i < d.length; i++) d[i] = r(); this.vao = vao([{ buf: buffer(gl.ARRAY_BUFFER, d), attrs: [[0, 4, gl.FLOAT, 0, 16, 0, 1]] }]); this.rain = 0; this.snow = 0; this.conf = 0;
    this.p = program('air', `
#include <frame>
#include <probes>
layout(location=0) in vec4 aS;uniform float uKind;out vec3 vC;out vec3 vQ;flat out float vK;
void main(){vec2 q=vec2(float(gl_VertexID&1),float(gl_VertexID>>1))-.5;float T=uTime;int k=int(uKind);vec3 box,v;
 if(k==0){box=vec3(26.,14.,26.);v=vec3(.9*uWet.w+.4*sin(T*.13),-8.4-aS.w*1.6,.5);}else if(k==1){box=vec3(30.,15.,30.);v=vec3(.3+.4*uWet.w,-1.05-.5*aS.w,.22);}else{box=vec3(46.,30.,46.);v=vec3(.3,-.85-.8*aS.w,.16);}
 vec3 P=aS.xyz*box+v*T;if(k>0){float w=k==1?.35:.8;P.x+=sin(T*(.7+aS.w*1.3)+aS.z*40.)*w;P.z+=cos(T*(.6+aS.x*1.2)+aS.y*40.)*w;}
 P=mod(P-uCam.xyz+box*.5,box)-box*.5;vec3 W=P+uCam.xyz;float d=length(P);vec3 dir=P/max(d,.01);vK=uKind;vQ=vec3(q,1.);if(W.y<.16||d<.5){gl_Position=vec4(2.,2.,2.,1.);return;}
 float px=1.25*uRes.w*d;float fade=smoothstep(.5,1.6,d)*(1.-smoothstep(box.x*.36,box.x*.5,d));vec3 E=(probeE(W,-dir)+probeE(W,vec3(0.,1.,0.)))*.5;
 if(k==0){vec3 ax=normalize(v),sd=normalize(cross(dir,ax));float w=max(.0028,px*.85);W+=ax*q.y*.36+sd*q.x*w;vQ.z=min(1.,.0028/w)*.95*fade;vC=E*.95+.004;}
 else if(k==1){vec3 r=normalize(cross(dir,vec3(0.,1.,0.))),u=cross(r,dir);float s=mix(.012,.03,aS.w*aS.w);float w=max(s,px*1.6);W+=(r*q.x+u*q.y)*w;vQ.z=min(1.,s*s/(w*w))*fade;vC=E*.85;}
 else{float a=T*(2.+aS.x*5.)+aS.y*20.,b=T*(1.+aS.z*4.)+aS.w*20.;vec3 r=vec3(cos(a),sin(a)*.6,sin(a)),u=normalize(cross(r,vec3(sin(b),cos(b),.3)));r=normalize(r);float s=max(.070,px*2.6);W+=r*q.x*s+u*q.y*s*.62;vec3 n=normalize(cross(r,u));int h=int(aS.x*977.)%8;vec3 c=h==0?vec3(.9,.06,.1):h==1?vec3(1.,.72,.05):h==2?vec3(.06,.35,.95):h==3?vec3(.95,.95,.97):h==4?vec3(.95,.2,.6):h==5?vec3(.1,.75,.35):h==6?vec3(.5,.2,.9):vec3(.98,.85,.5);vC=c*((probeE(W,n)+probeE(W,-n))*.95+.10);vQ.z=fade;}
 gl_Position=uVP*vec4(W,1.);}`, `
#include <frame>
#include <util>
in vec3 vC;in vec3 vQ;flat in float vK;out vec4 o;
void main(){float a=vQ.z;if(vK<.5)a*=smoothstep(.5,.2,abs(vQ.y))*smoothstep(.55,.2,abs(vQ.x));else if(vK<1.5)a*=smoothstep(.5,.18,length(vQ.xy));if(a<.004)discard;o=vec4(packC(vC),a);}`);
  }
  blend(R, pass) { if (pass || (this.rain < 0.02 && this.snow < 0.02 && this.conf < 0.01)) return; gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.disable(gl.CULL_FACE); const p = R.common(this.p); gl.bindVertexArray(this.vao); for (const [k, a, m] of [[0, this.rain, 9000], [1, this.snow, 12000], [2, this.conf, N]]) if (a > 0.01) { p.set('uKind', k); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, Math.round(m * Math.min(1, a))); } gl.enable(gl.CULL_FACE); }
}
/** steam from the orange and white stacks over the street works, and thinner wisps from a few manholes */
class Steam {
  constructor(src) {
    const r = rng(41), PER = 26, d = new Float32Array(src.length * PER * 8); src.forEach((q, i) => { for (let k = 0; k < PER; k++) d.set([q[0], q[1], q[2], q[3], (k + r() * 0.7) / PER, r(), r(), r()], (i * PER + k) * 8); }); this.n = src.length * PER;
    this.vao = vao([{ buf: buffer(gl.ARRAY_BUFFER, d), attrs: [[0, 4, gl.FLOAT, 0, 32, 0, 1], [1, 4, gl.FLOAT, 0, 32, 16, 1]] }]);
    this.p = program('steam', `
#include <frame>
#include <probes>
layout(location=0) in vec4 aP;layout(location=1) in vec4 aS;out vec3 vC;out vec2 vQ;flat out vec4 vS;
void main(){vec2 q=vec2(float(gl_VertexID&1),float(gl_VertexID>>1))-.5;float big=aP.w,t=fract(uTime*(.17+.03*aS.w)*(big>.5?1.:1.35)+aS.x),e=1.-exp(-2.1*t);float gust=.55+.45*sin(uTime*.31+aP.x)+uWet.w*.8;
 vec3 W=aP.xyz+vec3(0.,e*(big>.5?3.9:1.3),0.);W.x+=gust*t*t*(big>.5?2.6:1.1)+(aS.y-.5)*t*1.1+sin(uTime*.9+aS.z*30.)*.12*t;W.z+=(aS.z-.5)*t*1.1+gust*t*t*.7;
 vec3 P=W-uCam.xyz;float d=length(P);vec3 dir=P/max(d,.01);float sz=mix(.34,2.1,pow(t,.75))*(big>.5?1.:.62);float a=smoothstep(0.,.07,t)*pow(1.-t,1.5)*(big>.5?.42:.20)*smoothstep(.8,3.2,d)*(1.-smoothstep(110.,170.,d));
 if(a<.004){gl_Position=vec4(2.,2.,2.,1.);return;}vec3 r=normalize(cross(dir,vec3(0.,1.,0.))),u=cross(r,dir);float b=aS.y*6.28+uTime*(aS.z-.5)*.5,c=cos(b),s=sin(b);vec2 k=vec2(c*q.x-s*q.y,s*q.x+c*q.y);W+=(r*k.x+u*k.y)*sz;
 vC=((probeE(W,-dir)+probeE(W,vec3(0.,1.,0.))+probeE(W,r)+probeE(W,-r))*.25*.92+uSunCol.rgb*uSun.w*.10*(1.+2.*pow(max(dot(dir,uSun.xyz),0.),4.)))*1.05;vQ=q;vS=vec4(a,aS.yzw);gl_Position=uVP*vec4(W,1.);}`, `
#include <frame>
#include <util>
uniform sampler2D uNoise;in vec3 vC;in vec2 vQ;flat in vec4 vS;out vec4 o;
void main(){float r=length(vQ)*2.;if(r>1.)discard;float n=texture(uNoise,vQ*.34+vS.yz*3.7+vec2(0.,uTime*.018)).r*.6+texture(uNoise,vQ*.9+vS.zw*5.1-vec2(uTime*.03,0.)).g*.4;float a=vS.x*smoothstep(1.,.15,r)*smoothstep(.22,.72,n+.22*(1.-r));if(a<.003)discard;o=vec4(packC(vC*(.78+.5*n)),a);}`);
  }
  blend(R, pass) { if (pass) return; gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.disable(gl.CULL_FACE); R.common(this.p); gl.bindVertexArray(this.vao); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, this.n); gl.enable(gl.CULL_FACE); }
}
const PALE = ['#e6002d', '#0b4bd6', '#ff9d00', '#7a1fd1', '#00a86b', '#ff3d8b', '#0091d5', '#d81b9a'], own = (g) => { let h = 7; for (const c of g.sign || '') h = (h * 31 + c.charCodeAt(0)) >>> 0; return h % 8; };
const countAd = (k) => (g, t) => { const f = 1 - (k.t % 1 + 1) % 1, n = Math.ceil(-k.t); const q = own(g); g.bg('rays', PALE[(n + q) % 8], PALE[(n + q + 3) % 8], [0, 0, 14, 0.12], f * 0.8); g.put('n' + clamp(n, 1, 10), { x: 0.5, y: 0.5, w: 0.9, h: 0.9, s: 0.82 + 0.3 * (1 - f) }); };
const hnyAd = (k) => (g, t) => { const q = own(g), b = (Math.floor(k.t / 0.9) + q) % 2, c = (Math.floor(k.t / 1.8) + q) % 8; g.bg(b ? 'disc' : 'rays', PALE[c], PALE[(c + 2) % 8], b ? [0.2, 0.3, 0, 0.9] : [0, 0, 16, 0.1], k.t * 0.8); g.put(b ? 'y27' : 'hny', { x: 0.5, y: 0.5, w: 0.92, h: 0.86, s: 1 + 0.05 * Math.sin(k.t * 7) }); };
export function extras(G) {
  const { R, I, crowd: cr, player: P, ui, audio: A } = G, r = rng(991), S = G.meta.street.inst, air = new Air(); R.items.push(new Steam([...(S.steam || []).map((q) => [q[0], 2.75, q[2], 1]), [3.6, 0.03, -52, 0], [-3.4, 0.03, 12, 0], [1.2, 0.03, 76, 0], [-5.0, 0.03, -148, 0], [24, 0.03, 152, 0], [-60, 0.03, 2, 0], [58, 0.03, -78, 0]]), air); const M = (G.nye = { on: 0, t: 0, y: 107.5, conf: 0 }), row = (n) => (row[n] ||= new Float32Array(12)), things = (G.things = []); let force = {}, photoT = 0, black = 0, dark = 0;
  const put = (m, x, y, z, yaw, s, c) => { const q = row(m); q.set([x, y, z, yaw, s, s, s, 0, c[0], c[1], c[2], 0]); I.moving(m, q, 1); };
  R.signs.force = (n) => force[n] || force['*'];
  // ---- people who are always there
  const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)), dye = (a, h, f = {}) => { const c = hex(h), k = (v, m) => v.map((q) => Math.min(255, Math.round(q * m))); a.col.set([...k(c, f.top || 1), 0, ...k(c, f.bot || 0.92), 0], 0); a.col.set(k(c, f.skin || 1.06), 8); a.col.set(k(c, f.hair || 0.85), 12); a.col.set(k(c, 0.8), 16); return a; };
  const suits = []; if (cr) {
    const who = (n) => Math.max(0, cr.names.indexOf(n)); let a = dye(cr.put(-17, 1.74, -125.55, 0, 'stand', { c: who('guy4'), s: 1.42 }), '#4a3a28'); a.still = 1; a = dye(cr.put(-13, 2.47, -92, 0.15, 'stand', { c: who('guy4'), s: 1.4 }), '#3d4a3c'); a.still = 1;
    for (const [n, x, z, yaw, h, s, clip, up] of [['gal2', -13.4, -47.5, 1.2, '#7fbfa4', 1.06, 'wave', 0.4], ['gal2', 17.2, 45.5, -1.3, '#7fbfa4', 1.04, 'wave', 0.4], ['gal2', 21.8, 118.5, 2.8, '#8cc7ad', 1.05, 'wave', 0.4], ['guy4', -26.6, -96.4, 0.7, '#c9ccd2', 1.05, 'stand', 0.4], ['guy3', -14.2, -36.0, 0.5, '#d61f2c', 1.12, 'wave', 0], ['guy3', 16.4, 57.0, -0.8, '#2f7fd6', 1.1, 'wave', 0]]) { if (G.ground.at(x, z) !== 1) continue; const q = dye(cr.put(x, 0.15 + up, z, yaw, clip, { c: who(n), s }), h); if (n === 'guy3') { q.hide = 1; suits.push({ m: x < 0 ? 'furryR' : 'furryB', x, z, yaw, k: r() * 6 }); } things.push({ x, z, r: 2.4, label: n === 'gal2' ? 'Take a picture with Liberty' : n === 'guy4' ? 'Take a picture with the silver man' : 'Take a picture with the furry one', fn: () => { G.photo(1); setTimeout(() => ui.toast('Click', 'Tips are welcome. Your picture is on the TSX screen at 47th Street.'), 500); } }); }
    if (G.drumAt) { const [x, z, y] = G.drumAt; cr.put(x, 0.15, z, y, 'sit', { c: who('guy1') }); things.push({ x: x + Math.sin(y) * 1.2, z: z + Math.cos(y) * 1.2, r: 1.9, label: 'Drop a dollar in the bucket', fn: () => { A.click?.(); ui.toast('', 'The drummer nods without missing a beat.'); } }); }
  }
  // ---- seats
  const taken = (x, z) => cr && cr.fixed.some((a) => Math.abs(a.x - x) < 0.45 && Math.abs(a.z - z) < 0.45), sit = (x, y, z, yaw) => () => { P.x = x; P.z = z; P.y = y; P.yaw = yaw; P.pitch = 0.08; P.vx = P.vz = 0; P.sit = 1; };
  for (const q of S.chair || []) if (!taken(q[0], q[2])) things.push({ x: q[0], z: q[2], r: 1.1, label: 'Sit down', fn: sit(q[0], 0.15, q[2], Math.PI - q[3]) });
  for (const q of S.bench || []) for (const k of [-0.9, 0.9]) { const c = Math.cos(q[3]), s = Math.sin(q[3]), x = q[0] + c * k, z = q[2] - s * k; if (!taken(x, z)) things.push({ x, z, r: 1.1, label: 'Sit down', fn: () => sit(x, 0.15, z, P.yaw)() }); }
  for (const i of [3, 7, 11, 15, 19, 23, 26]) for (const k of [0.16, 0.38, 0.62, 0.84]) { const t = i / 27, x = (-22.6 - 4.1 * t) * (1 - k) + (-12 - 0.2 * t) * k, z = -130.15 - 17.2 * t - 0.2; if (!taken(x, z)) things.push({ x, z, r: 1.0, label: 'Sit on the red steps', fn: sit(x, 0.15 + (i + 1) * 0.176 - 0.45, z, Math.PI) }); }
  // ---- small finds
  for (const q of S.hotdog || []) things.push({ x: q[0], z: q[2], r: 2.3, label: 'Buy a hot dog', fn: () => { A.click?.(); ui.toast('One with everything', 'Mustard, onions, sauerkraut. Six dollars.'); } }); for (const q of S.halal || []) things.push({ x: q[0], z: q[2], r: 2.5, label: 'Order chicken over rice', fn: () => { A.click?.(); ui.toast('Chicken over rice', 'White sauce, hot sauce, ten dollars.'); } });
  things.push({ x: -9, z: -57, r: 2.4, label: 'Listen to the grate', fn: () => ui.toast('Times Square, 1977', 'Max Neuhaus hid a sound work under this vent. The hum has no sign and most people walk past it.') }); things.push({ x: -19.4, z: -149.2, r: 3, label: 'Check the board', fn: () => ui.toast('TKTS', 'Tonight, half price: Chicago, Hadestown, The Outsiders. Hamilton is sold out, as ever.') });
  const ST = [['49 St', [-14.9, -305.0], 0], ['49 St', [22.5, -304.0], 180], ['47 St', [-15.4, -178.4], 0], ['Times Sq–42 St', [36.4, 203.0], 350], ['Times Sq–42 St', [-36, 229], 80]]; S.subway?.forEach((q) => { const north = q[2] < 0; things.push({ x: q[0], z: q[2], r: 3.1, label: north ? 'Take the train to Times Sq–42 St' : 'Take the train to 49 St', fn: () => { black = 1; A.train?.(); setTimeout(() => { G.goto(['', ...(north ? [38.5, 199, 352, 12] : [-10.5, -300, 178, 8])]); ui.toast(north ? 'Times Sq–42 St' : '49 St', north ? 'N Q R W S 1 2 3 7' : 'N R W'); black = 0; }, 1500); } }); });
  // ---- your picture on the big screen
  const flash = document.createElement('div'); flash.style.cssText = 'position:fixed;inset:0;background:#fff;opacity:0;pointer-events:none;z-index:4;transition:opacity .5s'; document.body.appendChild(flash);
  const shot = document.createElement('canvas'); shot.width = 1024; shot.height = 576;
  G.photo = (quiet) => { if (G.snap) return; G.snap = quiet ? 2 : 1; };
  G.after = () => { if (!G.snap) return; const c = G.canvas, g = shot.getContext('2d'), k = Math.min(c.width / 16, c.height / 9), w = k * 16, h = k * 9; g.drawImage(c, (c.width - w) / 2, (c.height - h) / 2, w, h, 0, 0, 1024, 576); R.signs.photo(shot); A.click?.(); flash.style.transition = 'none'; flash.style.opacity = 0.85; requestAnimationFrame(() => requestAnimationFrame(() => { flash.style.transition = 'opacity .5s'; flash.style.opacity = 0; })); force.tsx = photoAd; photoT = 45; if (G.snap === 1) ui.toast('You made the big screen', 'TSX, Seventh Avenue and 47th Street, for the next 45 seconds'); G.snap = 0; };
  // ---- New Year's Eve
  G.ball = G.midnight = () => { if (M.on || G.state !== 'play') return; M.on = 1; M.t = -13; M.hour = G.hour; M.wk = G.weather.k; const far = !(P.z < 176 && P.z > -300 && Math.abs(P.x - (P.z < 0 ? P.z * 0.1 : P.z * 0.08)) < 34); if (P.car || far) { if (P.car) P.car.v = 0; G.goto(['', -8.4, -24, 172, 16]); } G.weather.to = undefined; dark = 1; M.turn = 2.4; ui.toast('New Year’s Eve', 'Look up at One Times Square'); };
  const party = () => { M.conf = 1; A.cheer?.(9, 1); const L = cr ? [...cr.list, ...cr.fixed.filter((a) => a.y < 0.2 && a.clip !== 'tray')] : []; for (const a of L) { if (Math.abs(a.x - P.x) > 130 || Math.abs(a.z - P.z) > 130 || (cr.codeAt(a.x, a.z) !== 1 && !a.fix)) continue; if (a.fix) continue; const k = r(); a.st = 2; a.t = 18 + r() * 14; a.vx = a.vz = 0; a.yaw = Math.atan2(18.6 - a.x, 193 - a.z) + (r() - 0.5) * 0.5; cr.set(a, cr.cast[a.c].phone ? 'photo' : k < 0.62 ? 'cheer' : k < 0.8 ? 'wave' : 'photo'); a.ph = r(); } };
  const flock = (G.pigeons = new Pigeons(G)); R.items.push(flock);
  G.extra = (dt, env, B) => {
    flock.update(dt, B);
    const o = G.o, T = o.time; air.rain = o.rain; air.snow = o.flakes || 0; air.conf = damp(air.conf, M.conf, M.conf ? 1.6 : 0.35, dt); o.confetti = air.conf;
    if (M.on) {
      const t0 = M.t; M.t += dt; if (M.turn > 0) { M.turn -= dt; const yaw = Math.PI - Math.atan2(18.6 - P.x, 193 - P.z), d = Math.hypot(18.6 - P.x, 193 - P.z); P.yaw = dampAngle(P.yaw, yaw, 3, dt); P.pitch = damp(P.pitch, Math.min(1.15, Math.atan2(106 - P.y, d) - 0.1), 3, dt); } G.lean = M.t > -10.4 && M.t < 0.9 && !P.car ? 0.48 : 0;
      if (M.t < 0) { if (dark > 0 && M.t > -12.4) { dark = 0; G.hour = 24 + M.t / 3600; M.rate = G.rate; G.rate = 1 / 3600; G.weather.k = 'clear'; } M.y = 107.5 + 17.5 * smooth(0, 1, clamp(-M.t / 11, 0, 1)); if (M.t > -10) { force = { ...force, '*': countAd(M) }; const n = Math.ceil(-M.t); if (n !== Math.ceil(-t0)) { A.cheer?.(0.7, 0.32); A.tock?.(); ui.toast(String(n), ''); } } }
      else { if (t0 < 0) { party(); ui.toast('Happy New Year', '2027'); G.hour = 0.0005; } force = { ...force, '*': hnyAd(M) }; M.y = 107.5; if (M.t > 34) M.conf = 0; if (M.t > 13 && t0 <= 13) A.cheer?.(6, 0.6); if (M.t > 42) { M.on = 0; G.lean = 0; force = force.tsx ? { tsx: force.tsx } : {}; G.weather.k = M.wk; G.weather.to = M.hour; G.rate = M.rate; } }
    } if (photoT > 0) { photoT -= dt; if (photoT <= 0) delete force.tsx; else if (M.on === 0) force.tsx = photoAd; }
    G.black = damp(G.black || 0, black, black ? 9 : 3, dt); if (M.on && M.t > -12.9 && M.t < -12.0) G.black = Math.max(G.black, 1 - Math.abs(M.t + 12.42) * 2.4);
    for (const q of suits) { const t = T * 2.1 + q.k, m = row(q.m); m.set([q.x, 0.15 + Math.abs(Math.sin(t)) * 0.022, q.z, q.yaw + Math.sin(t) * 0.24 + Math.sin(t * 0.37) * 0.3, 1, 1 + Math.sin(t * 2) * 0.008, 1, 0, 1, 1, 1, 0]); I.moving(q.m, m, 1); }
    const w = M.on && M.t > 0 ? T * 5 : T * 0.35, c = [0.75 + 0.35 * Math.sin(w), 0.72 + 0.32 * Math.sin(w + 2.1), 0.85 + 0.3 * Math.sin(w + 4.2)]; const kb = M.on ? 3.4 : 1.6; put('ball', 18.6, M.y, 193, T * 0.25, 1, c.map((v) => v * kb)); const n27 = M.on && M.t > 0; put(n27 ? 'num27' : 'num26', 18.9, 98.5, 188.2, Math.PI, 1, n27 && Math.sin(T * 16) > 0.6 ? [0.5, 0.5, 0.5] : [1, 1, 1]); I.moving(n27 ? 'num26' : 'num27', row('num26'), 0);
  };
}
