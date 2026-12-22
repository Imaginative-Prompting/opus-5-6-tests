// Hands the finished world to the light baker and turns its answer into images the page can load.
import fs from 'node:fs';
import { createCanvas } from '@napi-rs/canvas';
import { STRIDE } from './mesh.mjs';
import { styles, styleNames } from './styles.mjs';
const lum = (h) => { const c = [1, 3, 5].map((i) => Math.pow(parseInt(h.slice(i, i + 2), 16) / 255, 2.2)); return c[0] * 0.2126 + c[1] * 0.7152 + c[2] * 0.0722; };
const GROUND = [0.06, 0.2, 0.1, 0.45, 0.3, 0.09, 0.12, 0.08, 0.2, 0.2, 0.08, 0.25, 0.3, 0.05, 0.2, 0.2];
export const PROBE = { x0: -160, z0: -340, step: 4, nx: 80, nz: 170, ny: 4 };
export function writeBake({ W, R, GR, SG, SH }, atlas, signs, groups, lamps) {
  const sty = styleNames.map((n) => { const s = styles[n], win = Math.min(0.95, (s.n * s.w * s.h) / (s.bay * s.floor)); return [lum(s.wall) * (1 - win) + (s.spandrel ? 0 : 0) + 0.05 * win, 0.55 * s.lit * s.bright * (0.75 - 0.33 * Math.min(1, s.blind)) * win]; });
  const nt = (W.ni + R.ni + GR.ni + SG.ni + SH.ni) / 3, tri = new ArrayBuffer(nt * 72), f = new Float32Array(tri), I = new Int32Array(tri); let o = 0;
  const add = (M, fn) => { for (let i = 0; i < M.ni; i += 3) { let lu = -1; for (let k = 0; k < 3; k++) { const v = M.idx[i + k], q = (v * STRIDE) >> 2; f[o + k * 3] = M.f[q]; f[o + k * 3 + 1] = M.f[q + 1]; f[o + k * 3 + 2] = M.f[q + 2]; const a = M.u16[(v * STRIDE + 24) >> 1], b = M.u16[(v * STRIDE + 26) >> 1]; const no = a === 65535 && b === 65535; f[o + 12 + k] = no ? -1 : a / 65535; f[o + 15 + k] = no ? -1 : b / 65535; } const v0 = M.idx[i] * STRIDE; const [al, em, g] = fn(M.u8[v0 + 28], M.u8[v0 + 29], M.u8[v0 + 30], M.u8[v0 + 31], M.u8[v0 + 32], M.u8[v0 + 33], M.u8[v0 + 34]); f[o + 9] = al; f[o + 10] = em; I[o + 11] = g; o += 18; } };
  add(W, (s) => [sty[s][0], sty[s][1], -1]); add(R, (s, k, sd, p, r, g, b) => { const l = ((r * r) * 0.21 + (g * g) * 0.72 + (b * b) * 0.07) / 65025; return k === 1 ? [0, l * p * 0.12, -1] : k === 5 ? [0.1, p * 0.004, -1] : k === 3 ? [0.25, 0, -1] : [l * 0.9, 0, -1]; }); add(GR, (s) => [GROUND[s] ?? 0.1, 0, -1]); add(SG, (lo, hi, g) => { const s = signs[lo + hi * 256]; return s.k ? [0.4, 0, -1] : [0.03, 0, g]; });
  add(SH, (s) => [0.08, s === 11 ? 0 : s === 4 || s === 9 || s === 10 ? 0.3 : 0.62, -1]);
  const c = new ArrayBuffer(atlas.charts.length * 76), cf = new Float32Array(c), ci = new Int32Array(c); atlas.charts.forEach((h, i) => { const q = i * 19; cf.set([...h.o, ...h.u, ...h.v, h.U, h.V, ...h.n], q); ci.set([h.nu, h.nv, h.x, h.y, h.tag], q + 14); });
  const lf = new Float32Array(lamps.length * 5); lamps.forEach((l, i) => lf.set([l.p[0], l.p[1], l.p[2], l.power, l.down === false ? 0 : 1], i * 5));
  const hd = new Int32Array([nt, atlas.charts.length, lamps.length, groups.length, atlas.w, atlas.h, 0, 0]), pg = new Float32Array([PROBE.x0, PROBE.z0, PROBE.step, PROBE.step, PROBE.nx, PROBE.nz, 0, 0]);
  fs.writeFileSync('build/bake.bin', Buffer.concat([hd, new Uint8Array(tri), new Uint8Array(c), lf, pg].map((a) => Buffer.from(a.buffer || a, a.byteOffset || 0, a.byteLength))));
}
/** raw channel planes -> grey WebP sheets, four channels (2x2) to a sheet for the lightmap, all channels on one sheet for the probes */
export async function packBake(groups, W, H) {
  const C = groups + 3, lm = fs.readFileSync('build/lm.raw'), pv = fs.readFileSync('build/pv.raw'); fs.mkdirSync('build/pack', { recursive: true }); for (const f of fs.readdirSync('build/pack')) if (/^(lm\d|pv)/.test(f)) fs.unlinkSync('build/pack/' + f); let tot = 0;
  const sheet = async (name, w, h, put, q) => { const c = createCanvas(w, h), x = c.getContext('2d'), im = x.createImageData(w, h); put(im.data); x.putImageData(im, 0, 0); const b = await c.encode('webp', q); tot += b.length; fs.writeFileSync(`build/pack/${name}.webp`, b); };
  const jobs = []; for (let s = 0; s * 4 < C; s++) jobs.push(sheet('lm' + s, W * 2, H * 2, (d) => { d.fill(255); for (let k = 0; k < 4; k++) { const ch = s * 4 + k, ox = (k & 1) * W, oy = (k >> 1) * H; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const v = ch < C ? lm[ch * W * H + y * W + x] : 0, o = ((y + oy) * W * 2 + x + ox) * 4; d[o] = d[o + 1] = d[o + 2] = v; } } }, 82));
  const { nx, nz, ny } = PROBE, pw = nx * 6, ph = nz * ny, cols = 4, rows = Math.ceil(C / cols); jobs.push(sheet('pv', pw * cols, ph * rows, (d) => { d.fill(255); for (let c = 0; c < C; c++) { const ox = (c % cols) * pw, oy = Math.floor(c / cols) * ph; for (let y = 0; y < ph; y++) for (let x = 0; x < pw; x++) { const v = pv[c * pw * ph + y * pw + x], o = ((y + oy) * pw * cols + x + ox) * 4; d[o] = d[o + 1] = d[o + 2] = v; } } }, 90));
  await Promise.all(jobs); return { channels: C, bytes: tot };
}
