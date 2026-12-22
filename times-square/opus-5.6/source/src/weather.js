// What the sky is doing. The square is at its best just after rain, so that is how it starts.
import { damp } from './math.js';
export const TIMES = [[21.1, 'Dusk'], [23.4, 'Late evening'], [2.6, 'The small hours'], [6.15, 'Sunrise'], [13.0, 'Midday'], [19.4, 'Low sun']];
export const KINDS = { after: ['Just after rain', 0.35, 0, 0, 0.92, 0], clear: ['Clear and dry', 0.12, 0, 0, 0, 0], rain: ['Rain', 1, 1, 0, 1, 0.12], fog: ['Fog', 0.85, 0, 0, 0.45, 1], snow: ['Snow', 0.95, 0, 1, 0.35, 0.10] };
export class Weather {
  constructor(G, k) { this.G = G; this.k = KINDS[k] ? k : 'after'; const w = KINDS[this.k]; this.sky = { cloud: w[1], rain: w[2], snow: w[3], fog: w[5] }; this.wet = w[4]; this.cover = w[3] * 0.62; this.ti = 0; }
  next() { const L = Object.keys(KINDS); this.k = L[(L.indexOf(this.k) + 1) % L.length]; this.G.ui.toast(KINDS[this.k][0], ''); }
  nextTime() { this.ti = (this.ti + 1) % TIMES.length; this.to = TIMES[this.ti][0]; this.G.ui.toast(TIMES[this.ti][1], this.G.ui.time(this.to)); }
  update(dt) { const w = KINDS[this.k], s = this.sky, G = this.G, f = this.force || {}; const k = this.init ? 0.55 : 60; this.init = 1; s.cloud = damp(s.cloud, w[1], k, dt); s.rain = damp(s.rain, f.rain ?? w[2], k, dt); s.snow = damp(s.snow, f.snow ?? w[3], k, dt); s.fog = damp(s.fog, w[5], k, dt); this.wet = damp(this.wet, f.wet ?? w[4], w[4] > this.wet ? 0.35 : k * 0.4, dt); this.cover = damp(this.cover, f.snow ?? w[3] * 0.62, w[3] ? 0.12 * (k > 1 ? 500 : 1) : 0.3, dt); const o = G.o; o.wet = this.wet < 0.01 ? 0 : this.wet; o.rain = s.rain < 0.01 ? 0 : s.rain; o.snow = this.cover < 0.01 ? 0 : this.cover; o.flakes = s.snow; o.wind = 0.3 + 0.4 * s.rain;
    if (this.to !== undefined) { let d = ((this.to - G.hour + 36) % 24) - 12; if (d < -6) d += 24; if (Math.abs(d) < 0.02) { G.hour = this.to; this.to = undefined; } else G.hour = (G.hour + Math.sign(d) * Math.min(Math.abs(d), dt * (0.4 + Math.abs(d) * 1.6)) + 24) % 24; } }
}
