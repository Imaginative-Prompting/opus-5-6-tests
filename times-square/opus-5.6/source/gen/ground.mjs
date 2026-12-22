// Streets, sidewalks, plazas and kerbs. Every surface here uses the ground shader; `style` picks the material.
import fs from 'node:fs';
import pc from 'polygon-clipping';
import { V } from './mesh.mjs';
export const G = { asphalt: 0, sidewalk: 1, plaza: 2, white: 3, yellow: 4, red: 5, green: 6, grate: 7, kerb: 8, tactile: 9, iron: 10, granite: 11, tan: 12, patch: 13, concrete: 14, slab: 15 };
export const KERB = 0.15;
const D = JSON.parse(fs.readFileSync(new URL('./data/ground.json', import.meta.url)));
export const ground = D;
const FINE = [-150, 150, -330, 330], COARSE = [-430, 430, -570, 430];
const rect = (b) => [[[b[0], b[2]], [b[1], b[2]], [b[1], b[3]], [b[0], b[3]]]];
export function planGround(atlas, M) {
  const fine = atlas.add([FINE[0], KERB, FINE[3]], [1, 0, 0], [0, 0, -1], FINE[1] - FINE[0], FINE[3] - FINE[2], [0, 1, 0], 0.42, 3), coarse = atlas.add([COARSE[0], KERB, COARSE[3]], [1, 0, 0], [0, 0, -1], COARSE[1] - COARSE[0], COARSE[3] - COARSE[2], [0, 1, 0], 1.7, 3);
  const inFine = (x, z) => x >= FINE[0] - 0.01 && x <= FINE[1] + 0.01 && z >= FINE[2] - 0.01 && z <= FINE[3] + 0.01;
  M.lmAt = (x, z) => (inFine(x, z) ? fine : coarse);
  const top = (P, y, style, col = [255, 255, 255]) => { // P: polygon with holes in plan, cut into tiles so chunks cull well
    for (const [clip, lm] of [[(p) => pc.intersection(p, rect(FINE)), fine], [(p) => pc.difference(p, rect(FINE)), coarse]]) for (const q of clip([P])) { M.set({ style, kind: 0, seed: 0, param: 0, ao: 255, lm }).color(col); M.poly(q.map((r) => r.slice(0, -1).map((p) => [p[0], y, p[1]])), (p) => [p[0], -p[2]], [0, 1, 0]); }
  };
  const kerbs = (P) => { for (const r of P) { for (let i = 0; i < r.length; i++) { const a = r[i], b = r[(i + 1) % r.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < 0.01) continue; const out = area(r) > 0 ? 1 : -1; const [p, q] = out > 0 ? [b, a] : [a, b]; M.set({ style: G.kerb, kind: 0, seed: 0, param: 0, ao: 200, lm: M.lmAt(a[0], a[1]) }).color([255, 255, 255]); M.quad([p[0], 0, p[1]], [q[0], 0, q[1]], [q[0], KERB, q[1]], [p[0], KERB, p[1]]); } } };
  const area = (r) => { let s = 0; for (let i = 0; i < r.length; i++) { const a = r[i], b = r[(i + 1) % r.length]; s += a[0] * b[1] - b[0] * a[1]; } return s; };
  return [() => {
    for (const P of D.side) top(P, KERB, G.sidewalk); for (const P of D.plaza) top(P, KERB, G.plaza); M.chunk('walks');
    for (const P of D.slab) kerbs([P[0]]); M.chunk('kerbs');
    const step = 60; for (let x = COARSE[0]; x < COARSE[1]; x += step) for (let z = COARSE[2]; z < COARSE[3]; z += step) { top([[[x, z], [Math.min(COARSE[1], x + step), z], [Math.min(COARSE[1], x + step), Math.min(COARSE[3], z + step)], [x, Math.min(COARSE[3], z + step)]]], 0, G.asphalt); M.chunk('road'); }
    // the rest of Manhattan, far away
    M.set({ style: G.asphalt, lm: { uv: () => [65535, 65535] } }).color([255, 255, 255]); const far = (x0, x1, z0, z1) => M.quad([x0, -0.03, z1], [x1, -0.03, z1], [x1, -0.03, z0], [x0, -0.03, z0], [x0, -z1, x1, -z1, x1, -z0, x0, -z0]); far(-2600, COARSE[0], -2600, 2600); far(COARSE[1], 2600, -2600, 2600); far(COARSE[0], COARSE[1], -2600, COARSE[2]); far(COARSE[0], COARSE[1], COARSE[3], 2600); M.chunk('far');
  }];
}
