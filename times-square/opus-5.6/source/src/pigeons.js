// Pigeons: small flocks on the plazas that walk, peck and go up all together when somebody comes at them.
import { gl, buffer, vao, program } from './gl.js';
import { rng, clamp, damp, dampAngle } from './math.js';
const TAU = Math.PI * 2, HOMES = [[-16.5, -45, 16], [-20, -100, 15], [-24, -118, 9], [17, 58, 12], [21, 116, 13], [30, 156, 11]];
// ---- the bird: rings along its length, two wings that fold, a fan of a tail, two pink legs
function bird() {
  const V = [], I = [], hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);
  const add = (p, f, n, c, k) => { V.push(...p, ...f, ...n, ...c, k); return V.length / 13 - 1; };
  const R = [[-0.155, 0.128, 0.008, 0.006, '#565d66'], [-0.115, 0.130, 0.034, 0.024, '#8d959d'], [-0.05, 0.128, 0.054, 0.048, '#8a929b'], [0.02, 0.134, 0.060, 0.058, '#7f8790'], [0.075, 0.152, 0.050, 0.052, '#5c6a70'], [0.108, 0.184, 0.032, 0.034, '#3d6154'], [0.122, 0.212, 0.024, 0.024, '#54486a'], [0.136, 0.236, 0.023, 0.022, '#474f59'], [0.153, 0.238, 0.014, 0.014, '#474f59'], [0.176, 0.230, 0.002, 0.002, '#1c1c1e']], S = 8;
  R.forEach(([z, y, rx, ry, c], i) => { const head = i >= 5 ? 1 : 0; for (let k = 0; k < S; k++) { const a = (k / S) * TAU, p = [Math.cos(a) * rx, y + Math.sin(a) * ry, z]; const l = Math.sin(a) < -0.3 && i < 5 ? 0.82 : 1; add(p, p, [Math.cos(a), Math.sin(a), i < 2 ? -0.4 : i > 7 ? 0.6 : 0], hex(c).map((v) => v * l), head); } if (i) for (let k = 0; k < S; k++) { const a = (i - 1) * S + k, b = (i - 1) * S + ((k + 1) % S); I.push(a, b, a + S, b, b + S, a + S); } });
  const tail = (x0, x1, z0, z1, c) => { const a = [[-x0, 0.134, z0], [x0, 0.134, z0], [x1, 0.128, z1], [-x1, 0.128, z1]].map((p) => add(p, p, [0, 1, 0], hex(c), 0)); I.push(a[0], a[1], a[2], a[0], a[2], a[3]); }; tail(0.024, 0.045, -0.12, -0.215, '#7d858e'); tail(0.045, 0.050, -0.215, -0.245, '#24272c');
  for (const s of [-1, 1]) { // wing: spread position and folded position
    const sp = [[0.045, 0.165, 0.075], [0.045, 0.160, -0.085], [0.19, 0.172, 0.095], [0.19, 0.166, -0.085], [0.34, 0.170, 0.015], [0.33, 0.166, -0.10]], fo = [[0.040, 0.172, 0.070], [0.050, 0.120, -0.020], [0.058, 0.164, 0.030], [0.060, 0.112, -0.075], [0.044, 0.158, -0.120], [0.034, 0.136, -0.185]], cl = ['#9aa2aa', '#8a929b', '#9aa2aa', '#3a3f46', '#6b727a', '#1f2226'];
    const a = sp.map((p, i) => add([s * p[0], p[1], p[2]], [s * fo[i][0], fo[i][1], fo[i][2]], [s * 0.35, 1, 0], hex(cl[i]), s < 0 ? 2 : 3)); I.push(a[0], a[1], a[2], a[1], a[3], a[2], a[2], a[3], a[4], a[3], a[5], a[4]);
    const x = s * 0.022, L = [[x - 0.004, 0.09, 0.0], [x + 0.004, 0.09, 0.0], [x + 0.004, 0.0, 0.012], [x - 0.004, 0.0, 0.012], [x - 0.016, 0.002, 0.045], [x + 0.016, 0.002, 0.045]].map((p) => add(p, p, [0, 0.4, 1], hex('#c4515a'), 4)); I.push(L[0], L[1], L[2], L[0], L[2], L[3], L[3], L[2], L[5], L[3], L[5], L[4]); }
  return [new Float32Array(V), new Uint16Array(I)];
}
export class Pigeons {
  constructor(G) {
    this.G = G; const r = (this.r = rng(313)); this.list = []; this.prog = 'pigeon'; HOMES.forEach(([x, z, n], h) => { for (let i = 0; i < n; i++) { const p = this.spot(x, z, 4.5) || [x, z]; this.list.push({ h, x: p[0], y: 0.15, z: p[1], yaw: r() * TAU, f: 0, ph: r() * 9, st: 0, t: r() * 3, peck: 0, go: 0, sp: 0, s: 0.92 + r() * 0.2, tone: r(), wait: 0 }); } });
    const [v, i] = bird(); this.ni = i.length; const vb = buffer(gl.ARRAY_BUFFER, v); gl.bindVertexArray(null); const ib = buffer(gl.ELEMENT_ARRAY_BUFFER, i); this.d = new Float32Array(this.list.length * 12); this.ibuf = buffer(gl.ARRAY_BUFFER, this.d.byteLength, gl.DYNAMIC_DRAW);
    this.vao = vao([{ buf: vb, attrs: [[0, 3, gl.FLOAT, 0, 52, 0], [1, 3, gl.FLOAT, 0, 52, 12], [2, 3, gl.FLOAT, 0, 52, 24], [3, 4, gl.FLOAT, 0, 52, 36]] }, { buf: this.ibuf, attrs: [[4, 4, gl.FLOAT, 0, 48, 0, 1], [5, 4, gl.FLOAT, 0, 48, 16, 1], [6, 4, gl.FLOAT, 0, 48, 32, 1]] }], ib);
    this.p = program('pigeon', `
#include <frame>
#include <probes>
layout(location=0) in vec3 aP;layout(location=1) in vec3 aF;layout(location=2) in vec3 aN;layout(location=3) in vec4 aC;layout(location=4) in vec4 iA;layout(location=5) in vec4 iB;layout(location=6) in vec4 iC;out vec3 vC;out vec3 vP;out vec3 vN;
void main(){float fly=iB.x,fl=iB.y,peck=iB.z,s=iB.w;int k=int(aC.w+.5);vec3 p=mix(aF,aP,k==2||k==3?fly:0.);vec3 n=normalize(aN);
 if(k==2||k==3){float a=fl*fly*(k==2?-1.:1.),x0=(k==2?-.045:.045);float c=cos(a),w=sin(a);vec2 q=vec2(p.x-x0,p.y-.165);p.xy=vec2(c*q.x-w*q.y+x0,w*q.x+c*q.y+.165);}
 if(k==4)p.y=mix(p.y,.09+p.y*.25,fly);
 float hd=k==1?1.:smoothstep(.04,.1,p.z);if(k<2){float a=peck*1.9*hd;vec2 o=vec2(.07,.14),q=p.zy-o;p.zy=o+vec2(cos(a)*q.x+sin(a)*q.y,-sin(a)*q.x+cos(a)*q.y);p.z+=iC.x*hd;}
 float t=peck*.35+iC.y;vec2 q=p.zy-vec2(0.,.09);p.zy=vec2(cos(t)*q.x+sin(t)*q.y,-sin(t)*q.x+cos(t)*q.y)+vec2(0.,.09);
 p*=s;float c=cos(iA.w),w=sin(iA.w);vec3 W=vec3(c*p.x+w*p.z,p.y,-w*p.x+c*p.z)+iA.xyz;vN=vec3(c*n.x+w*n.z,n.y,-w*n.x+c*n.z);vP=W;vC=aC.rgb*mix(vec3(.62),vec3(1.25,1.2,1.15),iC.z);if(iC.z>.96)vC=mix(vC,vec3(.86,.84,.8),.75);gl_Position=uVP*vec4(W,1.);}`, `
#include <frame>
#include <util>
#include <sky>
#include <shadow>
#include <probes>
#include <fog>
in vec3 vC;in vec3 vP;in vec3 vN;out vec4 o;
void main(){vec3 N=normalize(vN);if(!gl_FrontFacing&&abs(N.y)>.8)N=-N;vec3 a=vC*vC;vec3 c=a*(probeE(vP,N)*(.55+.45*smoothstep(-.8,.6,N.y))+uSunCol.rgb*shadow(vP,N)*max(dot(N,uSun.xyz),0.));o=vec4(packC(fogged(c,vP)),1.);}`);
  }
  spot(x, z, R) { const G = this.G, r = this.r; for (let k = 0; k < 30; k++) { const a = r() * TAU, d = Math.sqrt(r()) * R, X = x + Math.cos(a) * d, Z = z + Math.sin(a) * d; if (G.ground.at(X, Z) === 1 && G.ground.solid(X, Z) === 1) return [X, Z]; } return null; }
  update(dt, B, night) {
    const G = this.G, r = this.r, P = G.player, L = this.list, cam = G.cam.pos, T = (this.T = (this.T || 0) + dt), px = P.car ? P.car.x : P.x, pz = P.car ? P.car.z : P.z, play = G.state === 'play'; let up = null; this.k = (this.k || 0) + 1;
    if (play && P.y < 1) for (const b of L) if (b.st === 0) { const d = Math.hypot(b.x - px, b.z - pz); if (d < (P.car ? 5 : (P.sp || 0) > 3 ? 4.2 : 2.3) && (P.car || (P.sp || 0) > 0.4)) { up = b.h; break; } }
    if (up !== null) { let n = 0; for (const b of L) if (b.h === up && b.st === 0 && Math.hypot(b.x - px, b.z - pz) < 11) { b.st = 1; b.wait = r() * 0.4 + Math.hypot(b.x - px, b.z - pz) * 0.03; n++; const H = HOMES[b.h]; let to = null; for (let k = 0; k < 14 && !to; k++) { const q = this.spot(H[0], H[1], 13); if (q && Math.hypot(q[0] - px, q[1] - pz) > 6.5) to = q; } b.to = to || [H[0], H[1]]; b.fr = [b.x, b.z]; b.t = 0; b.T = 2.3 + r() * 1.8; b.hh = 2.2 + r() * 3.2; b.sw = (r() - 0.5) * 9; } if (n > 2) this.flutter(px, pz, n); }
    const d = this.d; let o = 0; for (let i = 0; i < L.length; i++) {
      const b = L[i]; if (b.st === 1) {
        if ((b.wait -= dt) < 0) { b.t += dt; const u = Math.min(1, b.t / b.T), e = u * u * (3 - 2 * u), s = Math.sin(Math.PI * u), dx = b.to[0] - b.fr[0], dz = b.to[1] - b.fr[1], l = Math.hypot(dx, dz) || 1, X = b.fr[0] + dx * e - (dz / l) * b.sw * s * 0.5, Z = b.fr[1] + dz * e + (dx / l) * b.sw * s * 0.5; if (dt > 0) b.yaw = dampAngle(b.yaw, Math.atan2(X - b.x, Z - b.z), 9, dt); b.x = X; b.z = Z; b.y = 0.15 + b.hh * Math.pow(s, 0.8); b.f = damp(b.f, u > 0.97 ? 0 : 1, 14, dt); b.peck = 0; if (u >= 1) { b.st = 0; b.f = 0; b.y = 0.15; b.t = 0.4 + r(); b.go = 0; } }
      } else { b.f = 0; if ((b.t -= dt) < 0) { const k = r(); b.go = k < 0.45 ? 1 : 0; b.dn = k > 0.55; b.t = 0.5 + r() * (b.go ? 1.6 : 1.2); if (b.go) { const H = HOMES[b.h], hx = H[0] - b.x, hz = H[1] - b.z; b.aim = Math.hypot(hx, hz) > 6 ? Math.atan2(hx, hz) + (r() - 0.5) : b.yaw + (r() - 0.5) * 2.4; } }
        if ((i + this.k) % 9 === 0 || !b.nx) { b.nx = 1; b.sc = null; for (const a of G.crowd?.near(b.x, b.z, 0.8) || []) { const ex = b.x - a.x, ez = b.z - a.z; if (ex * ex + ez * ez < 0.55 && (a.vx || a.vz)) b.sc = Math.atan2(ex, ez); } }
        const v = b.sc !== null && b.sc !== undefined ? 0.95 : b.go ? 0.32 : 0; if (v) { b.yaw = dampAngle(b.yaw, b.sc ?? b.aim, b.sc != null ? 14 : 5, dt); const X = b.x + Math.sin(b.yaw) * v * dt, Z = b.z + Math.cos(b.yaw) * v * dt; if (G.ground.at(X, Z) === 1) { b.x = X; b.z = Z; } else { b.aim = b.yaw + 2.4; } b.ph += dt * v * 26; } b.peck = damp(b.peck, b.dn && !v ? 0.55 + 0.45 * Math.sin(T * 13 + b.ph) : 0, 16, dt); }
      const q = o * 12; d[q] = b.x; d[q + 1] = b.y; d[q + 2] = b.z; d[q + 3] = b.yaw; d[q + 4] = b.f; d[q + 5] = Math.sin(T * 52 + b.ph) * (b.st && b.t / b.T > 0.62 ? 0.38 : 1.0) + 0.12; d[q + 6] = clamp(b.peck, 0, 1); d[q + 7] = b.s; d[q + 8] = b.st ? 0 : Math.sin(b.ph) * 0.014; d[q + 9] = b.f * -0.25; d[q + 10] = b.tone; o++;
      if (B && b.y < 0.5 && (b.x - cam[0]) ** 2 + (b.z - cam[2]) ** 2 < 900) B.dark(b.x, 0.158, b.z, b.yaw, 0.075, 0.13, 0, 0.55);
    } this.n = o;
  }
  flutter(x, z, n) { const A = this.G.audio; if (!A?.on) return; const o = A.at(x, z, 0.5 + Math.min(0.5, n * 0.03)); for (let k = 0; k < 22; k++) A.burst(o, 'bandpass', 900 + this.r() * 1500, 0.9, 0.42 * (1 - k / 22), 0.012, 0.045, k * 0.052 + this.r() * 0.02); }
  draw(R, pass, pl, cam) { if (pass || !this.n) return; gl.bindBuffer(gl.ARRAY_BUFFER, this.ibuf); gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.d); R.common(this.p); gl.disable(gl.CULL_FACE); gl.bindVertexArray(this.vao); gl.drawElementsInstanced(gl.TRIANGLES, this.ni, gl.UNSIGNED_SHORT, 0, this.n); gl.enable(gl.CULL_FACE); }
}
