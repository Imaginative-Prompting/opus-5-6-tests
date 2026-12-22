import {
  synthesizePinkNoiseArray,
  synthesizeDualToneHornArray,
  synthesizeNeuhausHumArray,
} from '../src/player/audio.js';

function analyzeBuffer(name, arr, sr = 44100, targetFreqs = []) {
  let min = Infinity, max = -Infinity, sum = 0, sumSq = 0, bad = 0;
  for (let i = 0; i < arr.length; i++) {
    const v = arr[i];
    if (!Number.isFinite(v)) { bad++; continue; }
    if (v < min) min = v;
    if (v > max) max = v;
    sum += v;
    sumSq += v * v;
  }
  const peak = Math.max(Math.abs(min), Math.abs(max));
  const rms = Math.sqrt(sumSq / arr.length);
  const dc = sum / arr.length;

  // Measure energy at target frequencies via Goertzel/DFT check
  const freqReport = {};
  const N = Math.min(arr.length, 8192);
  for (const f of targetFreqs) {
    let re = 0, im = 0;
    const w = (2 * Math.PI * f) / sr;
    for (let n = 0; n < N; n++) {
      re += arr[n] * Math.cos(w * n);
      im -= arr[n] * Math.sin(w * n);
    }
    freqReport[`${f}Hz`] = Number((Math.hypot(re, im) / (N * 0.5)).toFixed(4));
  }

  const ok = bad === 0 && peak > 0.01 && peak <= 1.0 && Math.abs(dc) < 0.05;
  console.log(JSON.stringify({ name, samples: arr.length, peak: +peak.toFixed(4), rms: +rms.toFixed(4), dc: +dc.toFixed(5), bad, freqs: freqReport, ok }));
  if (!ok) process.exitCode = 1;
}

const sr = 44100;
analyzeBuffer('NYC_Midtown_PinkNoise', synthesizePinkNoiseArray(sr * 2, 4242), sr, [100, 500, 2000, 6000]);
analyzeBuffer('NYC_DualTone_TaxiHorn', synthesizeDualToneHornArray(sr, 0.36, 392.0, 493.88), sr, [200, 392, 494, 784, 988]);
analyzeBuffer('MaxNeuhaus_TimesSquareHum', synthesizeNeuhausHumArray(sr, 2.0), sr, [146.83, 220, 293.66, 369.99, 440, 587.33]);
