// Every surveyed building: walls get a facade style, a lightmap chart and evenly fitted bays; roofs get gravel.
import fs from 'node:fs';
import { V, newell, clipY } from './mesh.mjs';
import { styleId, styles, LAYER } from './styles.mjs';
import { onWalk } from './walk.mjs';
import { trimFaces, addTowers } from './landmarks.mjs';
const D = (f) => JSON.parse(fs.readFileSync(new URL(f, import.meta.url)));
export const hash = (s) => { let h = 2166136261; for (const c of String(s)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } h ^= h >>> 13; h = Math.imul(h, 0x5bd1e995); return ((h ^ (h >>> 15)) >>> 0) / 4294967296; };
export const massing = D('./data/massing.json');
const foot = D('../mapdata/footprints.json');
// ---- point -> building lookup on the ground plan
const cell = 20, grid = new Map(), key = (i, j) => i * 4096 + j;
for (const f of foot) for (const pg of f.r) { const r = pg[0]; let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (const p of r) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); z0 = Math.min(z0, p[1]); z1 = Math.max(z1, p[1]); } const e = { bin: f.bin, h: massing[f.bin]?.h || f.h, r, holes: pg.slice(1), x0, x1, z0, z1 }; for (let i = Math.floor(x0 / cell); i <= Math.floor(x1 / cell); i++) for (let j = Math.floor(z0 / cell); j <= Math.floor(z1 / cell); j++) { const k = key(i + 2048, j + 2048); (grid.get(k) || grid.set(k, []).get(k)).push(e); } }
export const inRing = (r, x, z) => { let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { const a = r[i], b = r[j]; if ((a[1] > z) !== (b[1] > z) && x < ((b[0] - a[0]) * (z - a[1])) / (b[1] - a[1]) + a[0]) c = !c; } return c; };
export function buildingAt(x, z, not) { const L = grid.get(key(Math.floor(x / cell) + 2048, Math.floor(z / cell) + 2048)); if (!L) return null; for (const e of L) if (e.bin !== not && x >= e.x0 && x <= e.x1 && z >= e.z0 && z <= e.z1 && inRing(e.r, x, z) && !e.holes.some((h) => inRing(h, x, z))) return e; return null; }
export const footprint = (bin) => foot.find((f) => f.bin === bin);
// ---- which style goes where. levels: [[top height, style], ...] from the pavement up; side(n,y,c): optional override
const B = (n) => '10' + n;
export const KNOWN = {
  [B('24706')]: { levels: [[5.2, 'retail'], [20.4, 'paramountBase'], [95, 'paramount'], [400, 'paramountTop']], one: true },
  [B('24714')]: { levels: [[5.4, 'retail'], [400, 'astor']], side: (n, y, w) => (w < 9 && y > 30 ? 'astorStone' : null) },
  [B('24727')]: { levels: [[7.2, 'retail'], [400, 'marriott']], side: (n, y, w, h) => (Math.abs(n[2]) > 0.9 && w > 30 && y > 25 ? 'marriottRooms' : null) },
  [B('76844')]: { levels: [[10, 'retail'], [400, 'bertelsmann']], side: (n, y) => (y > 24 && n[0] < -0.35 && Math.abs(n[2]) > 0.12 ? 'bertelsmannProw' : null) },
  [B('22610')]: { levels: [[8, 'retail'], [400, 'bway1500']] },
  [B('24686')]: { levels: [[7, 'retail'], [400, 'reutersGlass']], side: (n, y) => (n[2] < -0.5 || y < 22 ? 'reutersStone' : null) },
  [B('24656')]: { levels: [[8, 'retail'], [400, 'ey5']] },
  [B('86069')]: { levels: [[8, 'retail'], [400, 'tower7']] },
  [B('85682')]: { levels: [[7, 'retail'], [26, 'condeStone'], [400, 'conde']], side: (n, y) => (n[0] > 0.6 ? 'condeStone' : null) },
  [B('22661')]: { levels: [[6, 'retail2'], [400, 'equity']] },
  [B('22660')]: { levels: [[5, 'retail2'], [400, 'equity']] },
  [B('76193')]: { levels: [[8, 'retail'], [400, 'morgan']] },
  [B('76195')]: { levels: [[8, 'retail'], [400, 'crowne']], side: (n, y) => (n[0] > 0.9 && y > 30 ? 'hotelGlass' : null) },
  [B('24757')]: { levels: [[6, 'retail'], [400, 'renaissance']] },
  [B('87187')]: { levels: [[8, 'retail'], [400, 'bway1600']] },
  [B('24742')]: { levels: [[6, 'retail'], [400, 'w1567']] },
  [B('22579')]: { levels: [[6, 'retail2'], [400, 'knick']] },
  [B('85016')]: { levels: [[5, 'retail'], [400, 'curtainBlack']] },
  [B('22624')]: { levels: [[9, 'retail'], [400, 'ribbon']] },
};
function generic(b, h, y, d) {
  const r = hash(b), pick = (a) => a[Math.floor(hash(b + 'p') * a.length)];
  if (!y) y = h > 90 ? 1975 : 1920;
  if (h < 26) return y < 1945 ? pick(['walkup', 'walkup2', 'walkup3', 'walkup', 'prewar2']) : pick(['ribbon', 'strip', 'walkup2', 'whitebrick']);
  if (y < 1948) return h > 38 ? pick(['prewar', 'prewar2', 'prewar3', 'deco', 'loft', 'loft', 'deco']) : pick(['loft', 'prewar', 'prewar2', 'prewar3']);
  if (y < 1966) return h < 75 ? pick(['whitebrick', 'ribbon', 'strip']) : pick(['strip', 'ribbon', 'grid', 'curtainSilver']);
  if (y < 1984) return pick(['strip', 'grid', 'curtainBlack', 'curtainBlack', 'ribbon', 'strip']);
  if (y < 2002) return h < 70 ? pick(['whitebrick', 'hotelGlass', 'ribbon']) : pick(['ribbon', 'curtainBlue', 'grid', 'curtainGreen', 'curtainBlack']);
  return h < 45 ? pick(['hotelGlass', 'ribbon', 'curtainSilver']) : pick(['curtainBlue', 'curtainSilver', 'hotelGlass', 'curtainGreen', 'hotelGlass', 'curtainBlue']);
}
function orient(faces) {
  const id = new Map(), par = []; const find = (a) => { while (par[a] !== a) a = par[a] = par[par[a]]; return a; }, key = (p) => `${Math.round(p[0] * 20)},${Math.round(p[1] * 20)},${Math.round(p[2] * 20)}`; const vid = faces.map((P) => P.map((p) => { const k = key(p); let v = id.get(k); if (v === undefined) { v = par.length; id.set(k, v); par.push(v); } return v; }));
  for (const V0 of vid) for (let i = 1; i < V0.length; i++) { const a = find(V0[0]), b = find(V0[i]); if (a !== b) par[a] = b; }
  const comp = new Map(); faces.forEach((P, i) => { const c = find(vid[i][0]); (comp.get(c) || comp.set(c, []).get(c)).push(i); }); const out = new Uint8Array(faces.length);
  for (const L of comp.values()) { let cx = 0, cy = 0, cz = 0, n = 0; for (const i of L) for (const p of faces[i]) { cx += p[0]; cy += p[1]; cz += p[2]; n++; } cx /= n; cy /= n; cz /= n;
    // neighbours along a shared edge must run it in opposite directions; walk over the shell so that all agree
    const edge = new Map(); for (const i of L) { const q = vid[i]; for (let k = 0; k < q.length; k++) { const a = q[k], b = q[(k + 1) % q.length]; if (a === b) continue; const e = a < b ? a * 65536 + b : b * 65536 + a; (edge.get(e) || edge.set(e, []).get(e)).push([i, a < b]); } }
    const adj = new Map(L.map((i) => [i, []])); for (const E of edge.values()) if (E.length === 2 && E[0][0] !== E[1][0]) { const same = E[0][1] === E[1][1]; adj.get(E[0][0]).push([E[1][0], same]); adj.get(E[1][0]).push([E[0][0], same]); }
    const seen = new Set(); for (const s0 of L) { if (seen.has(s0)) continue; const st = [s0], part = [s0], f = new Map([[s0, false]]); seen.add(s0); while (st.length) { const i = st.pop(); for (const [j, same] of adj.get(i)) if (!seen.has(j)) { seen.add(j); f.set(j, f.get(i) !== same); st.push(j); part.push(j); } }
      let v = 0; const c = part.length > 5 ? part.flatMap((i) => faces[i]).reduce((a, p) => [a[0] + p[0], a[1] + p[1], a[2] + p[2], a[3] + 1], [0, 0, 0, 0]) : [cx, cy, cz, 1], C = [c[0] / c[3], c[1] / c[3], c[2] / c[3]]; for (const i of part) { const nn = newell(faces[i]), P = faces[i]; let m = [0, 0, 0]; for (const p of P) m = V.add(m, p); m = V.mul(m, 1 / P.length); v += (f.get(i) ? -1 : 1) * V.dot(V.sub ? V.sub(m, C) : [m[0] - C[0], m[1] - C[1], m[2] - C[2]], nn); } for (const i of part) out[i] = f.get(i) !== v < 0 ? 1 : 0; } }
  return out;
}
/** adds walls and roofs of all buildings not in `skip`; returns emit functions to run after the atlas is packed */
export function planCity(atlas, W, R, skip, log, fronts = []) {
  addTowers(massing); const later = []; let culled = 0, walls = 0;
  for (const [bin, b] of Object.entries(massing)) {
    if (skip.has(bin)) continue; const known = KNOWN[bin], seed = Math.floor(hash(bin) * 255), gs = b.style || generic(bin, b.h, b.y), dist = Math.hypot(b.c[0], b.c[1] - 40);
    const near = Math.abs(b.c[0]) < 330 && b.c[1] > -440 && b.c[1] < 380, F = []; const faces = trimFaces(bin, b.f.map((a) => { const P = []; for (let i = 0; i < a.length; i += 3) P.push([a[i], a[i + 1], a[i + 2]]); return P; }), clipY);
    // a building is made of several shells and each may be wound either way round: settle it shell by shell
    const flip = orient(faces);
    const groups = new Map();
    for (let fi = 0; fi < faces.length; fi++) { let P = faces[fi];
      if (flip[fi]) P = [...P].reverse(); const nn = newell(P), area = V.len(nn); if (area < 0.02) continue; const n = V.norm(nn);
      if (Math.abs(n[1]) > 0.6) { if (n[1] > 0) F.push({ roof: true, P, n, area }); continue; }
      // hidden behind a neighbour? then cut it down to the part that shows
      const lo = Math.min(...P.map((p) => p[1])), hi = Math.max(...P.map((p) => p[1])); let lot = false;
      if (Math.abs(n[1]) < 0.1 && dist < 900) {
        const T = V.norm([n[2], 0, -n[0]]), ts = P.map((p) => V.dot(p, T)), a = Math.min(...ts), c = Math.max(...ts), o = P[0], t0 = V.dot(o, T); const S = [0.08, 0.5, 0.92].map((k) => { const t = a + (c - a) * k - t0; return [o[0] + T[0] * t, o[2] + T[2] * t]; });
        const nb = S.map((s) => buildingAt(s[0] + n[0] * 0.6, s[1] + n[2] * 0.6, bin)), cov = Math.min(...nb.map((e) => (e ? e.h : 0)));
        if (cov > hi - 0.5) { culled++; continue; } if (cov > lo + 2) { P = clipY(P, cov - 1, 1); if (!P) { culled++; continue; } }
        lot = S.filter((s) => buildingAt(s[0] + n[0] * 2.6, s[1] + n[2] * 2.6, bin)).length > 1;
      }
      const T = V.norm([n[2], 0, -n[0]]), th = Math.round((Math.atan2(n[2], n[0]) * 180) / Math.PI / 2), off = Math.round(V.dot(P[0], n) / 0.4), k = `${th}|${off}|${lot ? 1 : 0}`;
      (groups.get(k) || groups.set(k, { n, T: [-T[0], 0, -T[2]].map((v) => -v), P: [], lot }).get(k)).P.push(P); walls++;
    }
    for (const g of groups.values()) {
      const T = g.T, B2 = V.norm(V.cross(g.n, T)), all = g.P.flat(), us = all.map((p) => V.dot(p, T)), u0 = Math.min(...us), u1 = Math.max(...us), y0 = Math.min(...all.map((p) => p[1])), y1 = Math.max(...all.map((p) => p[1])), w = u1 - u0;
      const p0 = all[0], o = V.add(V.add(p0, V.mul(T, u0 - V.dot(p0, T))), V.mul(B2, (y0 - p0[1]) / (B2[1] || 1)));
      const tx = near ? (Math.abs(b.c[0]) < 130 && b.c[1] > -330 && b.c[1] < 320 ? 1.6 : 3.2) : 14; const chart = atlas.add(o, T, B2, w, (y1 - y0) / (B2[1] || 1), g.n, tx, 1);
      later.push(() => { const runs = []; const shopOK = near && !g.lot && Math.abs(g.n[1]) < 0.05 && Math.abs(o[0]) < 236 && o[2] > -336 && o[2] < 336;
        for (const P of g.P) {
          const hi = Math.max(...P.map((p) => p[1])), lo = Math.min(...P.map((p) => p[1])); let L = known ? known.levels : g.lot ? [[999, hash(bin + 'l') < 0.6 ? 'lotline' : 'lotbuff']] : lo < 1 && near ? [[5.2, hash(bin + 'r') < 0.6 ? 'retail' : 'retail2'], [999, gs]] : [[999, gs]];
          let yb = lo; for (let i = 0; i < L.length && yb < hi - 0.01; i++) {
            const top = i === L.length - 1 ? 1e4 : L[i][0]; if (top <= yb + 0.05) continue; let Q = P; if (yb > lo + 0.01) Q = clipY(Q, yb, 1); if (Q && top < hi) Q = clipY(Q, top, -1); const yb0 = i ? L[i - 1][0] : 0; yb = top; if (!Q) continue;
            let sn = L[i][1]; if (known && known.side && i === L.length - 1) sn = known.side(g.n, (lo + hi) / 2, w, hi - lo) || sn; if (known && g.lot && !known.one && w > 12) sn = sn;
            if (i === 0 && lo < 1 && shopOK && (sn === 'retail' || sn === 'retail2')) { const us = Q.map((p) => V.dot(p, T) - u0), a = Math.min(...us), c = Math.max(...us), h = Math.min(top, hi), m = (a + c) / 2, wx = o[0] + T[0] * m, wz = o[2] + T[2] * m; if (c - a > 0.4 && h > 3.4 && [2, 4].some((d) => onWalk(wx + g.n[0] * d, wz + g.n[2] * d)) && !buildingAt(wx + g.n[0] * 1.5, wz + g.n[2] * 1.5, bin)) { runs.push([a, c, h]); continue; } }
            const s = styles[sn], nb = Math.max(1, Math.round(w / s.bay)), sc = w > s.bay * 0.6 ? (nb * s.bay) / w : 1, base = i ? yb0 : 0;
            W.set({ style: styleId(sn), kind: near ? 1 : 0, seed, param: known ? 0 : Math.floor(hash(bin + 't') * 255), ao: 255, lm: chart }).color([255, 255, 255]); W.poly([Q], (p) => [(V.dot(p, T) - u0) * sc, (p[1] - base) / (B2[1] || 1)], g.n);
          }
        }
        runs.sort((p, q) => p[0] - q[0]); const M = []; for (const r of runs) { const l = M[M.length - 1]; if (l && r[0] < l[1] + 0.05 && Math.abs(l[2] - r[2]) < 0.1) l[1] = Math.max(l[1], r[1]); else M.push([...r]); }
        for (const r of M) { const q = [o[0] + T[0] * r[0], o[2] + T[2] * r[0]], L = Math.hypot(T[0], T[2]) || 1; fronts.push({ bin, o: q, t: [T[0] / L, T[2] / L], n: [g.n[0], g.n[2]], w: r[1] - r[0], top: r[2], chart, big: b.h > 60, pier: hash(bin + 'r') < 0.6 ? '#4a4540' : '#8a7c6a', layer: hash(bin + 'r') < 0.6 ? 'granite' : 'limestone' }); }
      });
    }
    if (F.length) { // one coarse chart for all roofs of a building
      const all = F.flatMap((f) => f.P), x0 = Math.min(...all.map((p) => p[0])), x1 = Math.max(...all.map((p) => p[0])), z0 = Math.min(...all.map((p) => p[2])), z1 = Math.max(...all.map((p) => p[2])), ys = F.map((f) => f.P[0][1] * f.area).reduce((a, c) => a + c, 0) / F.reduce((a, f) => a + f.area, 0);
      const chart = near ? atlas.add([x0, ys + 0.3, z1], [1, 0, 0], [0, 0, -1], x1 - x0, z1 - z0, [0, 1, 0], 6, 2) : null, g = 150 + hash(bin + 'g') * 70; const later1 = () => { for (const f of F) { R.set({ style: LAYER.roof, kind: 0, seed, param: 232, ao: 255, lm: chart || ROOFSKY }).color([g, g * 0.985, g * 0.96]); R.poly([f.P], (p) => [p[0], -p[2]], f.n); } }; later.push(later1);
    }
    later.push(() => { W.chunk(bin); R.chunk(bin); });
  }
  log.push(`city: ${walls} wall faces kept, ${culled} hidden ones dropped`); return later;
}
/** far roofs share one bright texel (open sky) */
export const ROOFSKY = { uv: () => [ROOFSKY.u, ROOFSKY.v], u: 0, v: 0 };
