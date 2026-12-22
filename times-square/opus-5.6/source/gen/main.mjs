// Builds the static world. node gen/main.mjs  -> build/world.bin + build/world.json (+ bake input)
import fs from 'node:fs';
import zlib from 'node:zlib';
import { Mesh, STRIDE } from './mesh.mjs';
import { Atlas } from './atlas.mjs';
import { planCity } from './city.mjs';
import { planGround } from './ground.mjs';
import { styleTexels, styleNames } from './styles.mjs';
import { writeBake, packBake, PROBE } from './bakeio.mjs';
import { execFileSync } from 'node:child_process';
import { signs, buildSigns, signMeta, groupNames } from './signs.mjs';
import { buildMarkings } from './markings.mjs';
import { planStreet } from './street.mjs';
import { F } from './furniture.mjs';
import './costume.mjs';
import { planLandmarks, SKIP } from './landmarks.mjs';
import { packModels } from './models.mjs';
import { packFleet } from './fleet.mjs';
import { planWalls } from './walls.mjs';
import { planShops, buildShops, shopArt } from './shops.mjs';
const t0 = Date.now(), log = [], atlas = new Atlas(2048, 2048), W = new Mesh('facade'), R = new Mesh('solid'), GR = new Mesh('ground'), SG = new Mesh('sign'), DC = new Mesh('decal'), SH = new Mesh('shop'), RF = new Mesh('detail'), fronts = [];
const skip = new Set(SKIP); const later = [];
later.push(...planGround(atlas, GR)); later.push(...planLandmarks(atlas, R)); later.push(...planCity(atlas, W, R, skip, log, fronts));
atlas.pack(); for (const f of later) f(); buildShops(SH, R, planShops(fronts, log), RF); buildSigns(SG, R); buildMarkings(DC, GR.lmAt); const street = planStreet();
fs.mkdirSync('build', { recursive: true });
const lamps = street.lamps, models = packModels(F);
const parts = [], meta = { batches: {}, stride: STRIDE, styles: styleNames, atlas: [atlas.w, atlas.h] }; let off = 0;
const push = (u8) => { const pad = (4 - (u8.length % 4)) % 4, o = off; parts.push(Buffer.from(u8.buffer, u8.byteOffset, u8.length)); if (pad) parts.push(Buffer.alloc(pad)); off += u8.length + pad; return [o, u8.length]; };
for (const m of [W, R, GR, SG, DC, SH, RF]) { m.chunk('rest'); const b = m.bytes(); meta.batches[m.name] = { v: push(b.v), i: push(new Uint8Array(b.i.buffer, b.i.byteOffset, b.i.byteLength)), n: m.n, ni: m.ni, chunks: m.chunks.map((c) => [c.s, c.n, ...c.lo.map((v) => +v.toFixed(2)), ...c.hi.map((v) => +v.toFixed(2)), c.tag]) }; log.push(`${m.name}: ${m.n} verts, ${m.ni / 3 | 0} tris, ${m.chunks.length} chunks`); }
{ const b = models.M.bytes(); meta.models = { v: push(b.v), i: push(new Uint8Array(b.i.buffer, b.i.byteOffset, b.i.byteLength)), m: models.out }; log.push(`models: ${Object.keys(models.out).length}, ${models.M.n} verts`); } { const c = packFleet(), b = c.M.bytes(); meta.cars = { v: push(b.v), i: push(new Uint8Array(b.i.buffer, b.i.byteOffset, b.i.byteLength)), m: c.out, wheels: c.wheels, n: c.sheets.length }; fs.mkdirSync('build/pack', { recursive: true }); await Promise.all(c.sheets.map(async (s, i) => fs.writeFileSync(`build/pack/car${i}.webp`, await s.encode('webp', 100)))); log.push(`fleet: ${Object.keys(c.out).length} kinds, ${c.M.n} verts`); } meta.street = { inst: street.inst, cols: street.cols, sigs: street.sigs, ...planWalls() }; log.push(`street: ${Object.values(street.inst).reduce((a, v) => a + v.length, 0)} objects, ${street.cols.length} obstacles, ${street.sigs.length} signals, ${lamps.length} lamps`); meta.probe = PROBE; meta.shopArt = shopArt(); meta.signs = signMeta(); meta.groups = groupNames; const st = styleTexels(); meta.styleTex = push(new Uint8Array(st.data.buffer)); meta.styleSize = [st.w, st.h];
const bin = Buffer.concat(parts); fs.writeFileSync('build/world.bin', bin); fs.writeFileSync('build/world.json', JSON.stringify(meta)); fs.writeFileSync('build/charts.json', JSON.stringify(atlas.charts.map((c) => [...c.o, ...c.u, ...c.v, c.U, c.V, ...c.n, c.nu, c.nv, c.x, c.y, c.tag])));
writeBake({ W, R, GR, SG, SH }, atlas, signs, groupNames, lamps);
log.push(`atlas ${atlas.charts.length} charts, ${(atlas.used * 100).toFixed(0)}% full; world ${(bin.length / 1e6).toFixed(1)} MB; ${Date.now() - t0} ms`); console.log(log.join('\n'));
if (process.argv.includes('--bake')) { const q = process.argv.includes('--fast') ? ['49', '36'] : ['196', '196']; console.log(execFileSync('build/bake', ['build/bake.bin', 'build', ...q]).toString()); const r = await packBake(groupNames.length, atlas.w, atlas.h); console.log(`light: ${r.channels} channels, ${(r.bytes / 1e6).toFixed(2)} MB, ${Date.now() - t0} ms`); }
