// Is this spot on a pavement or plaza?
import fs from 'node:fs';
const g = JSON.parse(fs.readFileSync(new URL('./data/ground.json', import.meta.url)));
const inR = (r, x, z) => { let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { const a = r[i], b = r[j]; if ((a[1] > z) !== (b[1] > z) && x < ((b[0] - a[0]) * (z - a[1])) / (b[1] - a[1]) + a[0]) c = !c; } return c; };
const walk = [...g.side, ...g.plaza].map((P) => { const xs = P[0].map((p) => p[0]), zs = P[0].map((p) => p[1]); return { P, x0: Math.min(...xs), x1: Math.max(...xs), z0: Math.min(...zs), z1: Math.max(...zs) }; });
export const onWalk = (x, z) => walk.some((w) => x >= w.x0 && x <= w.x1 && z >= w.z0 && z <= w.z1 && inR(w.P[0], x, z) && !w.P.slice(1).some((h) => inR(h, x, z)));
