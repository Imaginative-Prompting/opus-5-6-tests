/**
 * 100% Procedural Web Audio API New York City / Times Square Soundscape.
 * Zero downloaded audio files. Never plays until user interacts, muteable via [M].
 *
 * Includes:
 *  - Midtown Manhattan deep city & traffic ambience (filtered pink/brown noise)
 *  - Bustling Broadway pedestrian crowd murmur (formant-filtered modulated bed)
 *  - Authentic NYC dual-tone taxi horns (F4 + A4 / G4 + B4 short staccato honks)
 *  - Occasional distant Manhattan siren echoing down skyscraper canyon
 *  - Max Neuhaus's real "Times Square Hum" harmonic installation at (-6.8, -90.0)!
 *  - Taxi V6 engine purr + rev pitch + wet asphalt tire hiss while driving
 *  - Crisp wet-pavement footsteps while walking
 */

export function synthesizePinkNoiseArray(length, seed = 1337) {
  const out = new Float32Array(length);
  let b0 = 0, b1 = 0, b2 = 0, b3 = 0, b4 = 0, b5 = 0, b6 = 0;
  let s = seed >>> 0;
  const rand = () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return (s / 4294967296) * 2 - 1;
  };
  for (let i = 0; i < length; i++) {
    const white = rand();
    b0 = 0.99886 * b0 + white * 0.0555179;
    b1 = 0.99332 * b1 + white * 0.0750759;
    b2 = 0.96900 * b2 + white * 0.1538520;
    b3 = 0.86650 * b3 + white * 0.3104856;
    b4 = 0.55000 * b4 + white * 0.5329522;
    b5 = -0.7616 * b5 - white * 0.0168980;
    out[i] = (b0 + b1 + b2 + b3 + b4 + b5 + b6 + white * 0.5362) * 0.085;
    b6 = white * 0.115926;
  }
  return out;
}

export function synthesizeDualToneHornArray(sampleRate = 44100, duration = 0.36, f1 = 392.0, f2 = 493.88) {
  const len = Math.floor(sampleRate * duration);
  const out = new Float32Array(len);
  for (let i = 0; i < len; i++) {
    const t = i / sampleRate;
    const env = Math.min(1, t / 0.015) * Math.min(1, (duration - t) / 0.045);
    // Rich brassy car horn harmonics (saw/triangle blend)
    const s1 = Math.sin(2 * Math.PI * f1 * t) * 0.55 + Math.sin(4 * Math.PI * f1 * t) * 0.28 + Math.sin(6 * Math.PI * f1 * t) * 0.14;
    const s2 = Math.sin(2 * Math.PI * f2 * t) * 0.55 + Math.sin(4 * Math.PI * f2 * t) * 0.26 + Math.sin(6 * Math.PI * f2 * t) * 0.12;
    out[i] = (s1 + s2) * 0.36 * Math.max(0, env);
  }
  return out;
}

export function synthesizeNeuhausHumArray(sampleRate = 44100, duration = 2.0) {
  // Max Neuhaus's "Times Square" harmonic drone: rich bell-like resonant D-major/open fifth overtone cloud
  const freqs = [146.83, 220.0, 293.66, 369.99, 440.0, 587.33];
  const amps = [0.28, 0.24, 0.20, 0.13, 0.11, 0.06];
  const len = Math.floor(sampleRate * duration);
  const out = new Float32Array(len);
  for (let i = 0; i < len; i++) {
    const t = i / sampleRate;
    let v = 0;
    for (let k = 0; k < freqs.length; k++) {
      const slowDrift = 1.0 + 0.002 * Math.sin(2 * Math.PI * (0.25 + k * 0.11) * t);
      v += Math.sin(2 * Math.PI * freqs[k] * slowDrift * t + k * 0.8) * amps[k];
    }
    out[i] = v * 0.35;
  }
  return out;
}

export class NYCAudioSystem {
  constructor() {
    this.ctx = null;
    this.master = null;
    this.muted = false;
    this.started = false;
    this.sirenTimer = 18 + Math.random() * 16;
    this.ambientHornTimer = 7 + Math.random() * 10;

    // Continuous nodes
    this.engineOsc1 = null;
    this.engineOsc2 = null;
    this.engineGain = null;
    this.tireGain = null;
    this.rainGain = null;
    this.humGain = null;
    this.crowdGain = null;
  }

  unlock() {
    if (this.started) {
      if (this.ctx && this.ctx.state === 'suspended') {
        this.ctx.resume().catch(() => {});
      }
      return;
    }
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return;
    try {
      this.ctx = new AC();
      this.started = true;
      this._buildGraph();
    } catch {
      this.started = false;
    }
  }

  _buildGraph() {
    const ctx = this.ctx;
    this.master = ctx.createGain();
    this.master.gain.value = this.muted ? 0.0 : 0.65;
    this.master.connect(ctx.destination);

    // Create looping procedural pink noise buffer (4 seconds)
    const sr = ctx.sampleRate;
    const noiseLen = sr * 4;
    const noiseBuf = ctx.createBuffer(1, noiseLen, sr);
    noiseBuf.getChannelData(0).set(synthesizePinkNoiseArray(noiseLen, 4242));

    // 1. Midtown Manhattan Deep Urban Rumble (lowpass ~240 Hz)
    const citySrc = ctx.createBufferSource();
    citySrc.buffer = noiseBuf;
    citySrc.loop = true;
    const cityLP = ctx.createBiquadFilter();
    cityLP.type = 'lowpass';
    cityLP.frequency.value = 240;
    const cityGain = ctx.createGain();
    cityGain.gain.value = 0.42;
    citySrc.connect(cityLP).connect(cityGain).connect(this.master);
    citySrc.start();

    // 2. Bustling Broadway Crowd Murmur (bandpass ~650 Hz)
    const crowdSrc = ctx.createBufferSource();
    crowdSrc.buffer = noiseBuf;
    crowdSrc.loop = true;
    const crowdBP = ctx.createBiquadFilter();
    crowdBP.type = 'bandpass';
    crowdBP.frequency.value = 680;
    crowdBP.Q.value = 1.4;
    this.crowdGain = ctx.createGain();
    this.crowdGain.gain.value = 0.14;
    crowdSrc.connect(crowdBP).connect(this.crowdGain).connect(this.master);
    crowdSrc.start();

    // 3. Rain Patter & Wet Tire Hiss (highpass ~1800 Hz)
    const rainSrc = ctx.createBufferSource();
    rainSrc.buffer = noiseBuf;
    rainSrc.loop = true;
    const rainHP = ctx.createBiquadFilter();
    rainHP.type = 'bandpass';
    rainHP.frequency.value = 2600;
    rainHP.Q.value = 0.7;
    this.rainGain = ctx.createGain();
    this.rainGain.gain.value = 0.0;
    rainSrc.connect(rainHP).connect(this.rainGain).connect(this.master);
    rainSrc.start();

    // 4. Max Neuhaus's "Times Square Hum" Sound Installation at (-6.8, -90.0)!
    const humBuf = ctx.createBuffer(1, sr * 2, sr);
    humBuf.getChannelData(0).set(synthesizeNeuhausHumArray(sr, 2.0));
    const humSrc = ctx.createBufferSource();
    humSrc.buffer = humBuf;
    humSrc.loop = true;
    const humLP = ctx.createBiquadFilter();
    humLP.type = 'lowpass';
    humLP.frequency.value = 950;
    this.humGain = ctx.createGain();
    this.humGain.gain.value = 0.0;
    humSrc.connect(humLP).connect(this.humGain).connect(this.master);
    humSrc.start();

    // 5. Drivable NYC Yellow Cab V6 Engine (dual detuned saw/triangle oscillators through warm LP filter)
    this.engineOsc1 = ctx.createOscillator();
    this.engineOsc2 = ctx.createOscillator();
    this.engineOsc1.type = 'sawtooth';
    this.engineOsc2.type = 'triangle';
    this.engineOsc1.frequency.value = 62;
    this.engineOsc2.frequency.value = 93;
    const engFilter = ctx.createBiquadFilter();
    engFilter.type = 'lowpass';
    engFilter.frequency.value = 280;
    this.engFilter = engFilter;
    this.engineGain = ctx.createGain();
    this.engineGain.gain.value = 0.0;
    this.engineOsc1.connect(engFilter);
    this.engineOsc2.connect(engFilter);
    engFilter.connect(this.engineGain).connect(this.master);
    this.engineOsc1.start();
    this.engineOsc2.start();

    // Wet tire hiss when driving fast
    const tireSrc = ctx.createBufferSource();
    tireSrc.buffer = noiseBuf;
    tireSrc.loop = true;
    const tireBP = ctx.createBiquadFilter();
    tireBP.type = 'bandpass';
    tireBP.frequency.value = 1400;
    this.tireGain = ctx.createGain();
    this.tireGain.gain.value = 0.0;
    tireSrc.connect(tireBP).connect(this.tireGain).connect(this.master);
    tireSrc.start();
  }

  toggleMute() {
    this.muted = !this.muted;
    if (this.master && this.ctx) {
      this.master.gain.setTargetAtTime(this.muted ? 0.0 : 0.65, this.ctx.currentTime, 0.05);
    }
    return this.muted;
  }

  playHorn(isPlayer = false, dist = 8) {
    if (!this.started || !this.ctx || this.muted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    const vol = isPlayer ? 0.28 : Math.max(0.02, 0.18 / (1 + dist * 0.08));
    const dur = isPlayer ? 0.34 : 0.22 + Math.random() * 0.18;
    const f1 = isPlayer ? 392.0 : (Math.random() < 0.5 ? 370.0 : 415.3);
    const f2 = f1 * 1.258; // classic NYC major-third dual horn!

    const arr = synthesizeDualToneHornArray(ctx.sampleRate, dur, f1, f2);
    const buf = ctx.createBuffer(1, arr.length, ctx.sampleRate);
    buf.getChannelData(0).set(arr);
    const src = ctx.createBufferSource();
    src.buffer = buf;

    const bp = ctx.createBiquadFilter();
    bp.type = 'bandpass';
    bp.frequency.value = 850;
    bp.Q.value = 1.1;

    const g = ctx.createGain();
    g.gain.value = vol;
    src.connect(bp).connect(g).connect(this.master);
    src.start(now);
  }

  playFootstep() {
    if (!this.started || !this.ctx || this.muted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    const osc = ctx.createOscillator();
    osc.type = 'triangle';
    osc.frequency.setValueAtTime(140 + Math.random() * 45, now);
    osc.frequency.exponentialRampToValueAtTime(48, now + 0.055);
    const g = ctx.createGain();
    g.gain.setValueAtTime(0.085, now);
    g.gain.exponentialRampToValueAtTime(0.001, now + 0.065);
    osc.connect(g).connect(this.master);
    osc.start(now);
    osc.stop(now + 0.07);
  }

  _playDistantSiren() {
    if (!this.started || !this.ctx || this.muted) return;
    const ctx = this.ctx;
    const now = ctx.currentTime;
    const osc = ctx.createOscillator();
    osc.type = 'sine';
    osc.frequency.setValueAtTime(620, now);
    osc.frequency.linearRampToValueAtTime(1060, now + 1.4);
    osc.frequency.linearRampToValueAtTime(600, now + 3.0);
    osc.frequency.linearRampToValueAtTime(1040, now + 4.4);
    osc.frequency.linearRampToValueAtTime(590, now + 5.8);

    const g = ctx.createGain();
    g.gain.setValueAtTime(0.0001, now);
    g.gain.linearRampToValueAtTime(0.032, now + 1.2);
    g.gain.linearRampToValueAtTime(0.028, now + 4.2);
    g.gain.exponentialRampToValueAtTime(0.0001, now + 6.0);

    osc.connect(g).connect(this.master);
    osc.start(now);
    osc.stop(now + 6.1);
  }

  update(dt, playerPos, isDriving, cabSpeed, rainIntensity) {
    if (!this.started || !this.ctx) return;
    const now = this.ctx.currentTime;

    // 1. Rain ambience
    this.rainGain.gain.setTargetAtTime(rainIntensity * 0.24, now, 0.2);

    // 2. Max Neuhaus's real "Times Square Hum" swells magically when standing near (-6.8, -90.0)!
    const dHum = Math.hypot(playerPos.x + 6.8, playerPos.z + 90.0);
    const humLevel = Math.max(0, 1.0 - dHum / 16.0) ** 2 * 0.42;
    this.humGain.gain.setTargetAtTime(humLevel, now, 0.15);

    // 3. Crowd murmur stronger inside the core Bowtie plazas!
    const inBowtie = Math.abs(playerPos.x) < 42 && playerPos.z > -190 && playerPos.z < 200;
    this.crowdGain.gain.setTargetAtTime(inBowtie ? 0.16 : 0.06, now, 0.3);

    // 4. Yellow Cab V6 Engine & Wet Tire Hiss
    if (isDriving) {
      const spd = Math.abs(cabSpeed);
      const gearMod = (spd % 6.5) / 6.5;
      const baseHz = 54 + spd * 4.8 + gearMod * 18;
      this.engineOsc1.frequency.setTargetAtTime(baseHz, now, 0.08);
      this.engineOsc2.frequency.setTargetAtTime(baseHz * 1.505, now, 0.08);
      this.engFilter.frequency.setTargetAtTime(220 + spd * 32, now, 0.08);
      this.engineGain.gain.setTargetAtTime(0.11 + Math.min(0.10, spd * 0.006), now, 0.1);
      this.tireGain.gain.setTargetAtTime(Math.min(0.16, spd * 0.009), now, 0.1);
    } else {
      this.engineGain.gain.setTargetAtTime(0.0, now, 0.12);
      this.tireGain.gain.setTargetAtTime(0.0, now, 0.12);
    }

    // 5. Authentic NYC occasional distant sirens & Midtown traffic horns
    this.sirenTimer -= dt;
    if (this.sirenTimer <= 0) {
      this.sirenTimer = 26 + Math.random() * 28;
      this._playDistantSiren();
    }
    this.ambientHornTimer -= dt;
    if (this.ambientHornTimer <= 0) {
      this.ambientHornTimer = 9 + Math.random() * 14;
      this.playHorn(false, 18 + Math.random() * 35);
    }
  }
}
