// Facade styles. The wall shader draws windows, frames, reveals and rooms from these numbers (metres).
// Wall texture layers (src/materials.js keeps the same order)
export const LAYER = { smooth: 0, brick: 1, limestone: 2, concrete: 3, panel: 4, metal: 5, granite: 6, terracotta: 7, stucco: 8, corrugated: 9, asphalt: 10, paver: 11, sidewalk: 12, roof: 13, wood: 14, fabric: 15 };
const hex = (c) => [1, 3, 5].map((i) => Math.pow(parseInt(c.slice(i, i + 2), 16) / 255, 2.2));
const base = {
  bay: 3, floor: 3.6, n: 1, w: 1.2, h: 1.9, sill: 0.8, recess: 0.18, gap: 0.4, frame: 0.06, px: 1, py: 2,           // window layout
  wall: '#b9a88f', layer: 'brick', spandrel: null, sl: null, fc: '#3b3a38', glass: '#1c2a30', refl: 0.06,           // finish
  lit: 0.35, bright: 1, warm: 0.6, blind: 0.45, room: 1, rough: 0.8, tilt: 0.004, relief: 0,                           // rooms and surface
};
const S = {};
const def = (name, o) => { S[name] = { ...base, ...o }; };
// ---- generic Midtown stock
def('lotline', { bay: 7, floor: 3.4, w: 0.9, h: 1.4, wall: '#8d6f5d', lit: 0.2, recess: 0.1 });
def('lotbuff', { bay: 9, floor: 3.4, w: 0.9, h: 1.4, wall: '#b3a48c', lit: 0.2, recess: 0.1 });
def('blank', { bay: 60, floor: 60, w: 0.01, h: 0.01, wall: '#a39a8c', layer: 'stucco' });
def('walkup', { bay: 2.3, floor: 3.3, w: 1.0, h: 1.75, wall: '#8a5444', lit: 0.4, warm: 0.9, recess: 0.16 });
def('walkup2', { bay: 2.1, floor: 3.2, w: 0.95, h: 1.7, wall: '#a5866b', lit: 0.4, warm: 0.9 });
def('walkup3', { bay: 2.5, floor: 3.3, w: 1.05, h: 1.8, wall: '#6d625a', layer: 'terracotta', lit: 0.4, warm: 0.9 });
def('prewar', { bay: 3.1, floor: 3.35, n: 2, gap: 0.45, w: 0.95, h: 1.65, wall: '#b59f7e', lit: 0.33, spandrel: '#a48e70' });
def('prewar2', { bay: 2.6, floor: 3.3, n: 1, w: 1.15, h: 1.7, wall: '#a0785c', lit: 0.33 });
def('prewar3', { bay: 3.4, floor: 3.5, n: 2, gap: 0.35, w: 1.05, h: 1.8, wall: '#c9bda6', layer: 'limestone', spandrel: '#5e5b54', sl: 'metal', lit: 0.3 });
def('loft', { bay: 5.4, floor: 3.9, n: 3, gap: 0.16, w: 1.4, h: 2.5, sill: 0.8, wall: '#a8917a', spandrel: '#7c6f61', lit: 0.45, px: 1, py: 3, recess: 0.3 });
def('deco', { bay: 3.0, floor: 3.4, n: 2, gap: 0.35, w: 1.0, h: 1.75, wall: '#bba582', spandrel: '#7d6a55', lit: 0.3, recess: 0.22 });
def('whitebrick', { bay: 4.2, floor: 2.9, n: 2, gap: 0.12, w: 1.35, h: 1.5, sill: 0.85, wall: '#d6d0c4', lit: 0.45, warm: 0.9, py: 1, px: 1, recess: 0.08 });
def('strip', { bay: 1.55, floor: 3.7, w: 1.35, h: 2.1, sill: 0.8, recess: 0.12, wall: '#6f6d69', layer: 'metal', spandrel: '#33363a', sl: 'smooth', fc: '#7d7a75', py: 1, glass: '#141b20', refl: 0.09, lit: 0.42, warm: 0.35, room: 4 });
def('grid', { bay: 1.9, floor: 3.7, w: 1.35, h: 2.0, sill: 0.95, recess: 0.4, wall: '#b8afa1', layer: 'concrete', py: 1, lit: 0.4, warm: 0.4, room: 3 });
def('ribbon', { bay: 1.5, floor: 3.7, w: 1.44, h: 1.75, sill: 1.05, recess: 0.06, wall: '#aca69b', layer: 'panel', spandrel: '#aca69b', sl: 'panel', py: 1, lit: 0.42, warm: 0.3, room: 4 });
def('curtainBlue', { bay: 1.5, floor: 3.9, w: 1.44, h: 2.75, sill: 1.02, recess: 0.02, wall: '#9aa6ad', layer: 'metal', spandrel: '#2f4a60', sl: 'smooth', fc: '#8b979e', py: 1, glass: '#1a3346', refl: 0.2, lit: 0.45, warm: 0.3, room: 5, frame: 0.03, tilt: 0.006 });
def('curtainGreen', { bay: 1.5, floor: 3.9, w: 1.44, h: 2.7, sill: 1.05, recess: 0.02, wall: '#8d9a95', layer: 'metal', spandrel: '#35524c', sl: 'smooth', fc: '#87928d', py: 1, glass: '#1b3a36', refl: 0.17, lit: 0.45, warm: 0.3, room: 5, frame: 0.03 });
def('curtainBlack', { bay: 1.5, floor: 3.8, w: 1.42, h: 2.3, sill: 0.9, recess: 0.05, wall: '#26272a', layer: 'metal', spandrel: '#17181b', sl: 'smooth', fc: '#2b2c2f', py: 1, glass: '#0e1316', refl: 0.11, lit: 0.4, warm: 0.45, room: 5, frame: 0.04 });
def('curtainSilver', { bay: 1.5, floor: 3.9, w: 1.43, h: 2.5, sill: 1.1, recess: 0.03, wall: '#c2c6c8', layer: 'metal', spandrel: '#9aa5ab', sl: 'metal', fc: '#b9bec0', py: 1, glass: '#213540', refl: 0.18, lit: 0.45, warm: 0.25, room: 5, frame: 0.03 });
def('hotelGlass', { bay: 1.9, floor: 3.05, w: 1.8, h: 2.2, sill: 0.7, recess: 0.03, wall: '#7f8990', layer: 'metal', spandrel: '#3e4b55', sl: 'smooth', fc: '#6f7a82', py: 1, glass: '#1d2f3a', refl: 0.16, lit: 0.4, warm: 0.85, blind: 0.6, room: 2, frame: 0.04 });
def('retail', { bay: 3.6, floor: 5.2, w: 3.3, h: 3.5, sill: 0.35, recess: 0.35, wall: '#4a4540', layer: 'granite', spandrel: '#2a2928', sl: 'metal', fc: '#1d1d1e', py: 1, px: 2, glass: '#1a2022', refl: 0.06, lit: 0.96, warm: 0.65, bright: 2.1, blind: 0, room: 2 });
def('retail2', { bay: 4.4, floor: 4.6, w: 4.0, h: 3.3, sill: 0.3, recess: 0.5, wall: '#7b6f60', layer: 'limestone', spandrel: '#3b332b', sl: 'metal', fc: '#2d2a26', py: 1, px: 3, glass: '#1a2022', refl: 0.06, lit: 0.9, warm: 0.9, bright: 1.8, blind: 0, room: 1 });
// ---- Times Square buildings, each read off current photographs
def('paramount', { bay: 4.35, floor: 3.62, n: 2, gap: 0.62, w: 1.22, h: 1.95, sill: 0.75, recess: 0.24, wall: '#b48d68', layer: 'brick', spandrel: '#9c6f52', sl: 'brick', fc: '#24201d', lit: 0.2, warm: 0.6, blind: 0.6 });
def('paramountTop', { bay: 3.3, floor: 3.62, n: 1, gap: 0.6, w: 1.2, h: 1.95, sill: 0.75, recess: 0.24, wall: '#c0a27c', layer: 'limestone', spandrel: '#a98a67', sl: 'limestone', fc: '#24201d', lit: 0.2, warm: 0.6 });
def('paramountBase', { bay: 4.35, floor: 5.0, n: 1, w: 3.0, h: 3.9, sill: 0.45, recess: 0.45, wall: '#a89383', layer: 'limestone', spandrel: '#3a3431', sl: 'metal', fc: '#262322', px: 3, py: 2, lit: 0.55, warm: 0.7, bright: 1.2 });
def('astor', { bay: 1.52, floor: 3.86, w: 1.3, h: 2.2, sill: 0.9, recess: 0.16, wall: '#c9ced3', layer: 'metal', spandrel: '#1d2733', sl: 'smooth', fc: '#3a434d', py: 1, glass: '#101b28', refl: 0.16, lit: 0.45, warm: 0.3, room: 5 });
def('astorStone', { bay: 40, floor: 60, w: 0.01, h: 0.01, wall: '#8f8478', layer: 'panel' });
def('marriott', { bay: 1.0, floor: 60, w: 0.01, h: 0.01, wall: '#7d7369', layer: 'panel' });
def('marriottRooms', { bay: 4.1, floor: 2.95, w: 3.9, h: 1.55, sill: 0.95, recess: 0.9, wall: '#857b70', layer: 'concrete', spandrel: '#857b70', sl: 'concrete', fc: '#2a2725', px: 3, py: 1, glass: '#12161a', refl: 0.07, lit: 0.42, warm: 0.95, blind: 0.65, room: 1 });
def('bertelsmann', { bay: 1.52, floor: 3.96, w: 1.46, h: 2.1, sill: 1.0, recess: 0.02, wall: '#3a4a5e', layer: 'metal', spandrel: '#101c33', sl: 'smooth', fc: '#46586d', py: 1, glass: '#0f2036', refl: 0.2, lit: 0.42, warm: 0.2, room: 5, frame: 0.035, tilt: 0.008 });
def('bertelsmannProw', { bay: 1.5, floor: 3.96, w: 1.42, h: 1.9, sill: 1.1, recess: 0.05, wall: '#dfe6e4', layer: 'metal', spandrel: '#d5dedb', sl: 'metal', fc: '#9fb0ad', py: 1, glass: '#2b5a5c', refl: 0.17, lit: 0.55, warm: 0.2, room: 5, frame: 0.035 });
def('bway1500', { bay: 1.42, floor: 3.72, w: 1.02, h: 2.35, sill: 0.85, recess: 0.34, wall: '#1f1c1a', layer: 'metal', spandrel: '#12100f', sl: 'metal', fc: '#0f0e0e', py: 1, glass: '#0f1214', refl: 0.09, lit: 0.42, warm: 0.6, room: 4 });
def('reutersGlass', { bay: 1.5, floor: 4.0, w: 1.46, h: 2.9, sill: 0.95, recess: 0.01, wall: '#8c9aa8', layer: 'metal', spandrel: '#5a7189', sl: 'smooth', fc: '#7f8f9f', py: 1, glass: '#22394f', refl: 0.3, lit: 0.35, warm: 0.3, room: 5, frame: 0.025, tilt: 0.007 });
def('reutersStone', { bay: 3.05, floor: 4.0, w: 1.75, h: 2.35, sill: 0.85, recess: 0.16, wall: '#d9c6ab', layer: 'panel', fc: '#6d7985', px: 1, py: 1, glass: '#1c3247', refl: 0.2, lit: 0.35, warm: 0.4, room: 3 });
def('ey5', { bay: 1.5, floor: 3.95, w: 1.45, h: 2.7, sill: 1.05, recess: 0.01, wall: '#7d8fa3', layer: 'metal', spandrel: '#28405c', sl: 'smooth', fc: '#70849a', py: 1, glass: '#142b45', refl: 0.24, lit: 0.4, warm: 0.3, room: 5, frame: 0.03 });
def('tower7', { bay: 1.52, floor: 3.95, w: 1.47, h: 2.85, sill: 1.0, recess: 0.01, wall: '#b5cad0', layer: 'metal', spandrel: '#6f9aa8', sl: 'smooth', fc: '#a4bdc5', py: 1, glass: '#27505e', refl: 0.26, lit: 0.4, warm: 0.25, room: 5, frame: 0.035, tilt: 0.006 });
def('conde', { bay: 1.52, floor: 3.95, w: 1.46, h: 2.4, sill: 1.15, recess: 0.02, wall: '#d6dbdd', layer: 'metal', spandrel: '#b9c5ca', sl: 'metal', fc: '#c6cdd0', py: 1, glass: '#33505c', refl: 0.24, lit: 0.42, warm: 0.3, room: 5, frame: 0.04, tilt: 0.007 });
def('condeStone', { bay: 3.05, floor: 3.95, w: 1.9, h: 2.3, sill: 0.95, recess: 0.18, wall: '#7a6c62', layer: 'granite', fc: '#3a4146', px: 1, py: 1, glass: '#1a2a34', refl: 0.16, lit: 0.42, warm: 0.4, room: 3 });
def('equity', { bay: 3.2, floor: 3.5, n: 1, w: 1.5, h: 1.95, sill: 0.8, recess: 0.24, wall: '#d3c4a6', layer: 'limestone', spandrel: '#c2b293', sl: 'limestone', fc: '#2e2c2a', py: 2, px: 1, lit: 0.3, warm: 0.6 });
def('tsx', { bay: 1.5, floor: 3.35, w: 1.46, h: 2.6, sill: 0.62, recess: 0.01, wall: '#22374e', layer: 'metal', spandrel: '#16304e', sl: 'smooth', fc: '#29425c', py: 1, glass: '#10263c', refl: 0.24, lit: 0.4, warm: 0.85, room: 2, frame: 0.025, tilt: 0.008, blind: 0.5 });
def('edition', { bay: 1.7, floor: 3.3, w: 1.65, h: 2.75, sill: 0.45, recess: 0.01, wall: '#6f8ba4', layer: 'metal', spandrel: '#4d6f8e', sl: 'smooth', fc: '#6b88a2', py: 1, glass: '#27455f', refl: 0.28, lit: 0.35, warm: 0.9, room: 2, frame: 0.025, tilt: 0.007, blind: 0.5 });
def('morgan', { bay: 1.52, floor: 3.95, w: 1.47, h: 2.3, sill: 1.1, recess: 0.03, wall: '#5e6b70', layer: 'metal', spandrel: '#20353d', sl: 'smooth', fc: '#56656b', py: 1, glass: '#15272e', refl: 0.17, lit: 0.45, warm: 0.3, room: 5, frame: 0.035 });
def('crowne', { bay: 3.4, floor: 3.0, n: 1, w: 2.2, h: 1.7, sill: 0.75, recess: 0.1, wall: '#c3a291', layer: 'panel', fc: '#54443c', px: 2, py: 1, glass: '#2a2320', refl: 0.14, lit: 0.42, warm: 0.95, blind: 0.6 });
def('renaissance', { bay: 1.8, floor: 3.05, w: 1.7, h: 1.8, sill: 0.85, recess: 0.05, wall: '#1c1c20', layer: 'metal', spandrel: '#141418', sl: 'smooth', fc: '#222226', py: 1, glass: '#0d1015', refl: 0.12, lit: 0.42, warm: 0.95, blind: 0.55, room: 2 });
def('bway1600', { bay: 1.75, floor: 3.05, w: 1.68, h: 2.4, sill: 0.5, recess: 0.03, wall: '#8d979c', layer: 'metal', spandrel: '#59666d', sl: 'smooth', fc: '#7d888d', py: 1, glass: '#22343d', refl: 0.18, lit: 0.5, warm: 0.85, blind: 0.4, room: 2 });
def('w1567', { bay: 1.6, floor: 3.05, w: 1.54, h: 2.2, sill: 0.7, recess: 0.03, wall: '#9fb3bb', layer: 'metal', spandrel: '#6f8d99', sl: 'smooth', fc: '#8fa6af', py: 1, glass: '#1f3a48', refl: 0.2, lit: 0.42, warm: 0.9, blind: 0.6, room: 2 });
def('knick', { bay: 3.0, floor: 3.55, n: 1, w: 1.3, h: 2.05, sill: 0.7, recess: 0.24, wall: '#9b5a45', layer: 'brick', spandrel: '#8d4f3d', sl: 'brick', fc: '#e0d6c4', py: 2, lit: 0.42, warm: 0.95, blind: 0.6 });
def('allianz', { bay: 1.5, floor: 3.8, w: 1.2, h: 2.1, sill: 0.9, recess: 0.2, wall: '#a9adae', layer: 'metal', spandrel: '#20272d', sl: 'smooth', fc: '#3c4348', py: 1, glass: '#131b21', refl: 0.13, lit: 0.45, warm: 0.3, room: 5 });
def('bofa', { bay: 1.5, floor: 4.4, w: 1.46, h: 3.3, sill: 0.9, recess: 0.01, wall: '#b9c9d2', layer: 'metal', spandrel: '#a9bfca', sl: 'smooth', fc: '#aebfc9', py: 1, glass: '#46677a', refl: 0.3, lit: 0.5, warm: 0.25, room: 5, frame: 0.03 });
def('barclays', { bay: 1.52, floor: 4.0, w: 1.46, h: 2.7, sill: 1.05, recess: 0.02, wall: '#a9c3cc', layer: 'metal', spandrel: '#7fa7b3', sl: 'smooth', fc: '#9ab7c1', py: 1, glass: '#2b5666', refl: 0.22, lit: 0.48, warm: 0.25, room: 5, frame: 0.035 });
def('brill', { bay: 3.3, floor: 3.7, n: 2, gap: 0.3, w: 1.15, h: 2.0, sill: 0.8, recess: 0.22, wall: '#d6cdb9', layer: 'terracotta', spandrel: '#c2b9a5', sl: 'terracotta', fc: '#3a3733', lit: 0.35 });
def('worldwide', { bay: 3.0, floor: 3.9, w: 1.7, h: 2.1, sill: 0.95, recess: 0.18, wall: '#b28c70', layer: 'brick', fc: '#4a4038', py: 1, lit: 0.4, warm: 0.4, room: 3 });
def('times', { bay: 1.5, floor: 4.1, w: 1.46, h: 2.6, sill: 1.0, recess: 0.35, wall: '#b4b7b6', layer: 'corrugated', spandrel: '#a4a8a8', sl: 'corrugated', fc: '#8e9292', py: 1, glass: '#2b3a40', refl: 0.14, lit: 0.55, warm: 0.4, room: 5 });
def('ots', { bay: 1.6, floor: 4.0, w: 1.52, h: 2.9, sill: 0.8, recess: 0.06, wall: '#17191c', layer: 'metal', spandrel: '#0f1114', sl: 'metal', fc: '#202327', py: 1, glass: '#16232c', refl: 0.16, lit: 0.25, warm: 0.5, room: 3 });
def('atrium', { bay: 1.95, floor: 4.9, w: 1.87, h: 4.6, sill: 0.15, recess: 0.03, wall: '#22262a', layer: 'metal', spandrel: '#22262a', sl: 'metal', fc: '#1b1e21', py: 1, glass: '#121d22', refl: 0.14, lit: 0.95, warm: 0.45, bright: 0.8, blind: 0, room: 4, frame: 0.05 });
def('theatre', { bay: 6, floor: 5, w: 1.5, h: 2.6, sill: 1.2, recess: 0.3, wall: '#c7b496', layer: 'terracotta', fc: '#3a2d22', lit: 0.6, warm: 1, px: 2, py: 3 });
export const styleNames = Object.keys(S); export const styles = S; export const styleId = (n) => { const i = styleNames.indexOf(n); if (i < 0) throw new Error('style ' + n); return i; };
/** 8 texels of RGBA32F per style */
export function styleTexels() {
  const o = new Float32Array(styleNames.length * 32); styleNames.forEach((n, i) => {
    const s = S[n], L = (k) => LAYER[k], sp = s.spandrel ? hex(s.spandrel) : hex(s.wall), sl = s.sl ? L(s.sl) : L(s.layer);
    o.set([s.bay, s.floor, s.n, s.w, s.h, s.sill, s.recess, s.gap, s.frame, s.px, s.py, s.rough, ...hex(s.wall), L(s.layer), ...sp, sl, ...hex(s.fc), s.refl, ...hex(s.glass), s.tilt, s.lit, s.bright, s.warm, s.blind + Math.min(9, s.room) * 10], i * 32);
  }); return { data: o, w: 8, h: styleNames.length };
}
