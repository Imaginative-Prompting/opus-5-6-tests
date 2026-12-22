// Sun, sky and exposure for New York at any hour, plus what the weather does to them.
import { DEG, clamp, lerp, sat, smooth, norm } from './math.js';
const LAT = 40.758 * DEG;
/** solar altitude/azimuth (radians, azimuth clockwise from north) for local daylight time */
export function solar(hour, day = 172) {
  const decl = -23.44 * DEG * Math.cos((2 * Math.PI * (day + 10)) / 365), solarT = hour - 1 - (73.985 - 75) / -15 + 0.0; // EDT -> solar time
  const H = (solarT - 12) * 15 * DEG, sa = Math.sin(LAT) * Math.sin(decl) + Math.cos(LAT) * Math.cos(decl) * Math.cos(H), alt = Math.asin(clamp(sa, -1, 1));
  const az = Math.atan2(-Math.sin(H) * Math.cos(decl), Math.cos(LAT) * Math.sin(decl) - Math.sin(LAT) * Math.cos(decl) * Math.cos(H)); return [alt, az];
}
// alt, zenith, horizon, sun colour, exposure, room gain, lamp gain, sign gain
const K = [
  [-18, [0.022, 0.028, 0.056], [0.150, 0.120, 0.130], [0, 0, 0], 0.36, 1.0, 1.0, 6.0],
  [-12, [0.034, 0.055, 0.150], [0.190, 0.180, 0.270], [0, 0, 0], 0.35, 1.0, 1.0, 6.2],
  [-7.5, [0.085, 0.165, 0.480], [0.400, 0.430, 0.720], [0, 0, 0], 0.32, 1.0, 1.0, 6.6],
  [-4.5, [0.250, 0.450, 1.080], [1.050, 0.980, 1.260], [0, 0, 0], 0.25, 1.05, 1.0, 7.4],
  [-1.5, [0.850, 1.350, 2.700], [4.200, 3.000, 2.600], [1.2, 0.5, 0.2], 0.115, 1.2, 1.0, 12],
  [2, [2.100, 3.300, 6.200], [11.0, 8.2, 6.6], [44, 19, 6.5], 0.040, 1.4, 1.0, 26],
  [8, [3.900, 6.900, 13.5], [23.0, 20.5, 18.5], [165, 104, 52], 0.0175, 1.6, 0.6, 40],
  [20, [6.000, 11.2, 23.5], [33.0, 35.5, 38.0], [250, 202, 146], 0.0105, 1.7, 0.0, 50],
  [45, [7.400, 15.0, 33.0], [38.0, 46.0, 56.0], [305, 278, 236], 0.0082, 1.8, 0.0, 55],
  [75, [8.000, 17.0, 38.0], [40.0, 50.0, 62.0], [330, 310, 278], 0.0074, 1.8, 0.0, 55],
];
const mix3 = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)], L = (c) => c[0] * 0.2126 + c[1] * 0.7152 + c[2] * 0.0722;
/** weather: {cloud, rain, snow, wet, fog} all 0..1 */
export function daylight(hour, w, day) {
  const [alt, az] = solar(hour, day), a = alt / DEG; let i = 0; while (i < K.length - 2 && K[i + 1][0] < a) i++; const p = K[i], q = K[i + 1], t = sat((a - p[0]) / (q[0] - p[0])), ex = (x, y) => Math.exp(lerp(Math.log(x), Math.log(y), t));
  let zen = mix3(p[1], q[1], t), hor = mix3(p[2], q[2], t), sun = mix3(p[3], q[3], t), exposure = ex(p[4], q[4]); const night = sat(1 - smooth(-9, 3, a));
  const th = az - 28.99 * DEG, dir = norm([Math.cos(alt) * Math.sin(th), Math.sin(alt), -Math.cos(alt) * Math.cos(th)]); let key = dir, shadows = a > 0.5;
  // the moon stands in when the sun is well down
  const moon = norm([0.42, 0.62, 0.66]); let skyDir = dir, star = 0; if (a < -8) { const m = smooth(-8, -14, a); sun = [0.010 * m, 0.013 * m, 0.02 * m]; key = moon; skyDir = moon; star = 1; shadows = false; }
  const c = w.cloud, g = L(zen) * 0.55 + L(hor) * 0.45, dayL = L(sun), grey = [g * 0.97, g, g * 1.045], over = sat((c - 0.35) / 0.65);
  zen = mix3(zen, [grey[0] * 1.15 + dayL * 0.055, grey[1] * 1.15 + dayL * 0.056, grey[2] * 1.15 + dayL * 0.058], over * 0.92); hor = mix3(hor, [grey[0] * 0.95 + dayL * 0.045, grey[1] * 0.95 + dayL * 0.0465, grey[2] * 0.95 + dayL * 0.049], over * 0.88);
  sun = sun.map((v) => v * (1 - over) ** 1.6); exposure *= 1 + over * 0.75 * smooth(0, 20, a); if (over > 0.8) shadows = false;
  const glow = (0.35 + 0.9 * c) * night; // low cloud throws the light of the signs back
  zen = zen.map((v, k) => v + [0.055, 0.045, 0.055][k] * glow * (0.4 + c)); hor = hor.map((v, k) => v + [0.12, 0.092, 0.10][k] * glow * (0.4 + c));
  const f = 0.00042 + w.fog * 0.0075 + w.rain * 0.0011 + w.snow * 0.0028, fogc = hor.map((v, k) => v * 0.55 + zen[k] * 0.3 + [0.16, 0.13, 0.14][k] * night * (0.25 + w.fog * 2 + w.rain * 0.7 + w.snow));
  return { alt: a, dir: key, skyDir, star, sun, zen, hor, fog: fogc, fogD: f, exposure, shadows, night, skyGain: 1, glow: night * 0.3 * c, room: lerp(p[5], q[5], t) , lamp: lerp(p[6], q[6], t), sign: ex(p[7], q[7]), cloud: c };
}
