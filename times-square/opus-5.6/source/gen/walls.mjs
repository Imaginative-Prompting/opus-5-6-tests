// What you cannot walk through: outlines of the buildings around the square, and the kerb line, for the walking and crowd maps.
import fs from 'node:fs';
import { buildingAt } from './city.mjs';
import { ground } from './ground.mjs';
export function planWalls() {
  const foot = JSON.parse(fs.readFileSync(new URL('../mapdata/footprints.json', import.meta.url))), walls = [], blocks = []; const r2 = (v) => +v.toFixed(2);
  for (const f of foot) for (const pg of f.r) { const r = pg[0]; if (!r.some((p) => Math.abs(p[0]) < 320 && p[1] > -450 && p[1] < 440)) continue; if (f.bin === '1085637') continue; blocks.push(r.map((p) => p.map(r2))); for (let i = 0; i < r.length; i++) { const a = r[i], b = r[(i + 1) % r.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < 0.05) continue; const nx = (b[1] - a[1]) / L, nz = -(b[0] - a[0]) / L; let open = false; for (const k of [0.1, 0.5, 0.9]) for (const s of [0.7, -0.7]) { const x = a[0] + (b[0] - a[0]) * k + nx * s, z = a[1] + (b[1] - a[1]) * k + nz * s; if (!buildingAt(x, z)) open = true; } if (open) walls.push([r2(a[0]), r2(a[1]), r2(b[0]), r2(b[1])]); } }
  return { walls, blocks, slab: ground.slab.map((p) => p[0].map((q) => q.map(r2))) };
}
