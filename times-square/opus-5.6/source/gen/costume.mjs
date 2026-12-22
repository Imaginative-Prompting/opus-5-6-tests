// The costumed characters who work the plazas: one hand-made furry suit in two colours. Head, body and limbs are plain shapes; the fur is separate tufts laid over them.
import { F } from './furniture.mjs';
import { hash } from './city.mjs';
const S = Math.sin, C = Math.cos, TAU = Math.PI * 2, norm = (v) => { const l = Math.hypot(...v) || 1; return v.map((q) => q / l); };
const BODY = [ // ellipsoids: centre, radii, share of the fur
  [[0, 1.735, 0.01], [0.300, 0.262, 0.275], 0.27], [[0, 1.02, 0.02], [0.300, 0.330, 0.255], 0.24], [[0, 1.30, 0], [0.245, 0.230, 0.190], 0.08], [[0, 0.80, 0], [0.285, 0.200, 0.235], 0.08],
  [[-0.145, 0.085, 0.07], [0.115, 0.095, 0.205], 0.04], [[0.145, 0.085, 0.07], [0.115, 0.095, 0.205], 0.04]];
const LIMB = [ // tubes: points, radii, share
  [[[-0.135, 0.74, 0], [-0.142, 0.42, 0.01], [-0.145, 0.10, 0]], [0.140, 0.124, 0.112], 0.07], [[[0.135, 0.74, 0], [0.142, 0.42, 0.01], [0.145, 0.10, 0]], [0.140, 0.124, 0.112], 0.07],
  [[[-0.17, 1.37, 0], [-0.36, 1.40, 0.04], [-0.50, 1.56, 0.08], [-0.535, 1.80, 0.12]], [0.105, 0.098, 0.090, 0.082], 0.06], [[[0.17, 1.37, 0], [0.33, 1.25, 0.04], [0.42, 1.06, 0.10], [0.40, 0.90, 0.22]], [0.105, 0.098, 0.090, 0.082], 0.06]];
const HAND = [[[-0.535, 1.905, 0.14], [0.085, 0.098, 0.062], 0.02], [[0.395, 0.835, 0.285], [0.085, 0.075, 0.095], 0.02]];
function ball(k, c, r, seg) { const M = k.M, n = seg, m = Math.max(4, seg >> 1), base = M.n; for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) { const a = (i / n) * TAU, b = (j / m) * Math.PI, d = [S(b) * C(a), C(b), S(b) * S(a)]; M.vert([c[0] + d[0] * r[0], c[1] + d[1] * r[1], c[2] + d[2] * r[2]], norm([d[0] / r[0], d[1] / r[1], d[2] / r[2]]), i / n, j / m); } for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const a = base + j * (n + 1) + i, b = a + n + 1; M.tri(a, a + 1, b + 1); M.tri(a, b + 1, b); } }
function suit(name, cols, nose) {
  F[name] = { d: [8, 24, 120], col: 0, make(k, l) {
    const seg = [22, 14, 9][l], M = k.M; k.m('smooth', cols[0], 0.95); for (const [c, r] of [...BODY, ...HAND]) ball(k, c, r, seg); for (const [P, r] of LIMB) M.tube(P, r, [14, 9, 6][l], true);
    // eyes sit on top of the head, slightly crossed, with a big round nose below and an open mouth
    k.m('smooth', '#f6f4ec', 0.25); for (const s of [-1, 1]) ball(k, [s * 0.088, 1.985, 0.135], [0.088, 0.092, 0.080], [16, 10, 7][l]); k.m('smooth', '#0b0b0c', 0.2); for (const s of [-1, 1]) ball(k, [s * 0.072, 1.985, 0.203], [0.033, 0.036, 0.018], [12, 8, 5][l]);
    k.m('smooth', nose, 0.45); ball(k, [0, 1.855, 0.285], [0.062, 0.074, 0.058], [14, 9, 6][l]); k.m('smooth', '#120a0c', 0.9); ball(k, [0, 1.690, 0.222], [0.168, 0.062, 0.078], [16, 10, 7][l]); if (l < 2) { k.m('smooth', '#8c2230', 0.7); ball(k, [0, 1.668, 0.250], [0.095, 0.030, 0.056], 10); }
    // fur
    const N = [5200, 1500, 260][l], w = [0.0115, 0.021, 0.055][l], L = [0.060, 0.070, 0.085][l]; let q = 0; const h = (i, j) => hash(name + ':' + i + ':' + j), skip = (p) => p[1] > 1.60 && p[1] < 1.775 && Math.abs(p[0]) < 0.185 && p[2] > 0.15 || Math.hypot(Math.abs(p[0]) - 0.088, (p[1] - 1.985) * 0.95) < 0.092 && p[2] > 0.09;
    const tuft = (p, n) => { q++; if (skip(p)) return; k.m('smooth', cols[(h(q, 1) * cols.length) | 0], 0.95); let t = [n[1] * 0 + (h(q, 2) - 0.5) * 0.9, -1, (h(q, 3) - 0.5) * 0.9]; const e = t[0] * n[0] + t[1] * n[1] + t[2] * n[2]; t = norm([t[0] - n[0] * e, t[1] - n[1] * e, t[2] - n[2] * e]); const s = norm([t[1] * n[2] - t[2] * n[1], t[2] * n[0] - t[0] * n[2], t[0] * n[1] - t[1] * n[0]]), len = L * (0.6 + 0.8 * h(q, 4)), tip = [0, 1, 2].map((i) => p[i] + t[i] * len + n[i] * len * (0.30 + 0.30 * h(q, 5))), nn = norm([n[0] + t[0] * -0.25, n[1] + t[1] * -0.25 + 0.05, n[2] + t[2] * -0.25]); const a = M.vert([0, 1, 2].map((i) => p[i] - s[i] * w - n[i] * 0.004), n, 0, 0), b = M.vert([0, 1, 2].map((i) => p[i] + s[i] * w - n[i] * 0.004), n, 1, 0), c = M.vert(tip, nn, 0.5, 1); M.tri(a, b, c); };
    let id = 0; for (const [c, r, share] of [...BODY, ...HAND]) { id++; for (let i = 0; i < N * share; i++) { const y = 1 - 2 * h(id + 'e' + i, 6), a = h(id + 'e' + i, 7) * TAU, x = Math.sqrt(1 - y * y), d = [x * C(a), y, x * S(a)], p = [c[0] + d[0] * r[0], c[1] + d[1] * r[1], c[2] + d[2] * r[2]]; if (p[1] < 0.012) continue; tuft(p, norm([d[0] / r[0], d[1] / r[1], d[2] / r[2]])); } }
    for (const [P, r, share] of LIMB) { id++; for (let i = 0; i < N * share * 1.25; i++) { const u = h(id + 'l' + i, 6) * (P.length - 1), j = Math.min(P.length - 2, u | 0), f = u - j, A = P[j], B = P[j + 1], c = [0, 1, 2].map((m) => A[m] + (B[m] - A[m]) * f), t = norm([0, 1, 2].map((m) => B[m] - A[m])), up = Math.abs(t[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0], s = norm([t[1] * up[2] - t[2] * up[1], t[2] * up[0] - t[0] * up[2], t[0] * up[1] - t[1] * up[0]]), v = [s[1] * t[2] - s[2] * t[1], s[2] * t[0] - s[0] * t[2], s[0] * t[1] - s[1] * t[0]], a = h(id + 'l' + i, 7) * TAU, n = [0, 1, 2].map((m) => s[m] * C(a) + v[m] * S(a)), R = r[j] + (r[j + 1] - r[j]) * f; tuft([0, 1, 2].map((m) => c[m] + n[m] * R), n); } }
  } };
}
suit('furryR', ['#9c1f26', '#b02a30', '#861820', '#bd3a3e'], '#ee7a1c'); suit('furryB', ['#2a56a0', '#3668b8', '#234a88', '#4878c4'], '#d8b23a');
