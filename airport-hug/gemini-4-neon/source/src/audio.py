"""100% Procedural 48kHz Stereo Film Soundtrack & Sound Design Synthesizer.
Synthesizes:
  1. Spatial Airport Arrivals Hall Ambience (HVAC, reverberant distant crowd murmur, 3-note PA chime, rain on glass)
  2. Frame-Synced Foley (sliding glass doors, suitcase wheels & tile seams, suitcase release, footsteps,
     kraft-paper bouquet drop, chest-to-chest hug impact, back-step catch, close-mic wool creasing & warm breaths)
  3. Original Emotional Chamber Score (Felt Upright Piano + Formant-Resonant Solo Cello + Chamber String Pad)
  4. Saves work/soundtrack.wav + diagnostic waveform/spectrogram verification sheet work/audio_check.png.
"""
import os
import math
import wave
import numpy as np
from scipy.signal import butter, filtfilt, sosfilt, fftconvolve
from PIL import Image, ImageDraw
from config import WORK_DIR, TOTAL_FRAMES, FPS, BEAT

SR = 48000
DUR = TOTAL_FRAMES / FPS  # 34.0 seconds
N_SAMPLES = int(round(DUR * SR))


def _f2t(frame):
    return (frame - 1) / FPS


def _bp(x, lo, hi, order=3):
    sos = butter(order, [max(15.0, lo) / (SR * 0.5), min(SR * 0.48, hi) / (SR * 0.5)], btype="band", output="sos")
    return sosfilt(sos, x)


def _lp(x, cutoff, order=3):
    sos = butter(order, min(SR * 0.48, cutoff) / (SR * 0.5), btype="low", output="sos")
    return sosfilt(sos, x)


def _hp(x, cutoff, order=3):
    sos = butter(order, max(15.0, cutoff) / (SR * 0.5), btype="high", output="sos")
    return sosfilt(sos, x)


def _make_hall_ir(rt60=1.9, seed=101):
    """Procedural stereo impulse response for a large glass-and-terrazzo airport hall."""
    rng = np.random.default_rng(seed)
    n = int(SR * (rt60 + 0.3))
    t = np.arange(n, dtype=np.float64) / SR
    ir = np.zeros((n, 2), dtype=np.float64)
    # Early reflections (terrazzo floor, glass wall, high ceiling)
    earlies = [(0.014, 0.38, 0.25), (0.029, 0.22, 0.34), (0.047, 0.26, 0.20),
               (0.072, 0.16, 0.22), (0.105, 0.14, 0.12)]
    for dt, gl, gr in earlies:
        idx = int(dt * SR)
        if idx < n:
            ir[idx, 0] += gl
            ir[idx, 1] += gr
    # Diffuse reverberant tail (high frequencies decay faster for warm air absorption!)
    for ch in range(2):
        noise = rng.standard_normal(n)
        lo_tail = _lp(noise, 900.0, 2) * np.exp(-6.9 * t / rt60)
        mid_tail = _bp(noise, 700.0, 3200.0, 2) * np.exp(-6.9 * t / (rt60 * 0.65))
        hi_tail = _hp(noise, 2800.0, 2) * np.exp(-6.9 * t / (rt60 * 0.32))
        env = np.minimum(1.0, t / 0.035)
        ir[:, ch] += 0.16 * env * (lo_tail + 0.72 * mid_tail + 0.35 * hi_tail)
    # Normalize IR to exact unit L2 energy so wet reverb never explodes stem gain!
    ir /= (np.sqrt(np.sum(ir ** 2) * 0.5) + 1e-9)
    return ir


def _convolve_stereo(sig_stereo, ir):
    out = np.zeros_like(sig_stereo)
    for ch in range(2):
        c = fftconvolve(sig_stereo[:, ch], ir[:, ch], mode="full")[:len(sig_stereo)]
        out[:, ch] = c
    return out


def _add_mono_pan(buf, mono, t_start, pan=0.0, gain=1.0):
    """Add mono snippet into stereo buffer at t_start with constant-power panning (-1 L .. +1 R)."""
    i0 = int(round(t_start * SR))
    if i0 >= len(buf) or i0 + len(mono) <= 0:
        return
    src0 = max(0, -i0)
    dst0 = max(0, i0)
    length = min(len(mono) - src0, len(buf) - dst0)
    if length <= 0:
        return
    ang = (pan + 1.0) * 0.25 * math.pi
    gl = math.cos(ang) * gain
    gr = math.sin(ang) * gain
    seg = mono[src0:src0 + length]
    buf[dst0:dst0 + length, 0] += seg * gl
    buf[dst0:dst0 + length, 1] += seg * gr


def _midi_hz(midi):
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))


# ============================================================================
# 1. AIRPORT ARRIVALS AMBIENCE & PA CHIME
# ============================================================================
def synth_airport_ambience(hall_ir):
    rng = np.random.default_rng(701)
    t = np.arange(N_SAMPLES, dtype=np.float64) / SR
    amb = np.zeros((N_SAMPLES, 2), dtype=np.float64)

    # A. Spacious warm terminal HVAC air-handling bed
    for ch in range(2):
        wn = rng.standard_normal(N_SAMPLES)
        rumble = _bp(wn, 48.0, 175.0, 2) * 0.038
        air = _bp(wn, 180.0, 750.0, 2) * 0.011
        amb[:, ch] += rumble + air

    # B. Distant airport crowd murmur (formant-shaped slow babble clouds!)
    crowd_dry = np.zeros((N_SAMPLES, 2), dtype=np.float64)
    for voice in range(14):
        wn = rng.standard_normal(N_SAMPLES)
        f_lo = rng.uniform(220, 480)
        f_hi = f_lo * rng.uniform(2.2, 3.6)
        v_sig = _bp(wn, f_lo, f_hi, 2)
        # Syllabic + phrase modulation envelope
        mod = (0.5 + 0.5 * np.sin(2 * math.pi * rng.uniform(0.18, 0.55) * t + rng.uniform(0, 6.28)))
        mod *= (0.55 + 0.45 * np.sin(2 * math.pi * rng.uniform(2.2, 4.6) * t + rng.uniform(0, 6.28)))
        pan = rng.uniform(-0.85, 0.85)
        ang = (pan + 1.0) * 0.25 * math.pi
        crowd_dry[:, 0] += v_sig * mod * math.cos(ang) * 0.010
        crowd_dry[:, 1] += v_sig * mod * math.sin(ang) * 0.010
    amb += 0.35 * crowd_dry + 0.65 * _convolve_stereo(crowd_dry, hall_ir)

    # C. Gentle rain pattering softly on the giant left glass curtain wall (panned left!)
    rain = np.zeros(N_SAMPLES, dtype=np.float64)
    # Soft diffuse wet glass hiss + delicate micro droplet pings
    rain += _bp(rng.standard_normal(N_SAMPLES), 1600.0, 6800.0, 2) * 0.0055
    for _ in range(380):
        idx = int(rng.integers(0, N_SAMPLES - 300))
        d_len = int(rng.integers(60, 220))
        td = np.arange(d_len) / SR
        ping = np.sin(2 * math.pi * rng.uniform(2200, 5400) * td) * np.exp(-td * 55.0) * rng.uniform(0.004, 0.012)
        rain[idx:idx + d_len] += ping
    amb[:, 0] += rain * 0.85
    amb[:, 1] += rain * 0.35

    # D. Iconic Warm 3-Note International Airport PA Chime (Shot 1 at t = 1.15s: E5 -> G#5 -> B5!)
    chime_dry = np.zeros((N_SAMPLES, 2), dtype=np.float64)
    for k, (midi, t0) in enumerate([(76, 1.15), (80, 1.56), (83, 1.98)]):
        dur_n = 2.6
        n_n = int(dur_n * SR)
        tn = np.arange(n_n) / SR
        f0 = _midi_hz(midi)
        # Modal vibraphone/tubular chime partials
        sig = (1.0 * np.sin(2 * math.pi * f0 * tn) * np.exp(-tn * 1.45)
               + 0.38 * np.sin(2 * math.pi * f0 * 2.001 * tn) * np.exp(-tn * 2.8)
               + 0.16 * np.sin(2 * math.pi * f0 * 2.998 * tn) * np.exp(-tn * 4.5)
               + 0.06 * np.sin(2 * math.pi * f0 * 4.01 * tn) * np.exp(-tn * 7.5))
        att = 1.0 - np.exp(-tn / 0.006)
        _add_mono_pan(chime_dry, sig * att, t0, pan=0.18, gain=0.055)
    # PA chime sits reverberantly up in the airport ceiling speakers!
    amb += 0.22 * chime_dry + 0.95 * _convolve_stereo(chime_dry, hall_ir)

    # Subtle fade in at start & peaceful fade out at end
    fade_in = np.minimum(1.0, t / 0.6)
    fade_out = np.clip((DUR - t) / 1.4, 0.0, 1.0)
    # Gently soften airport ambience slightly during the intimate close-up Shots 6-8 (17..29s) so the hug feels sacred!
    intimacy_duck = 1.0 - 0.38 * (1.0 / (1.0 + np.exp(-(t - 15.5) * 1.2))) * (1.0 / (1.0 + np.exp((t - 29.2) * 1.0)))
    amb *= (fade_in * fade_out * intimacy_duck)[:, None]
    return amb


# ============================================================================
# 2. FRAME-SYNCED FOLEY (DOORS, SUITCASE, FOOTSTEPS, BOUQUET, HUG IMPACT, CLOTH & BREATH)
# ============================================================================
def synth_foley(hall_ir):
    rng = np.random.default_rng(702)
    dry = np.zeros((N_SAMPLES, 2), dtype=np.float64)
    wet_src = np.zeros((N_SAMPLES, 2), dtype=np.float64)  # elements that sit in terminal acoustics

    # A. Automatic Sliding Glass Doors Opening (frames 56..104 -> 2.30s..4.30s)
    t_door = _f2t(BEAT["door_open_start"])
    d_dur = 2.05
    nd = int(d_dur * SR)
    td = np.arange(nd) / SR
    env_d = np.sin(math.pi * td / d_dur) ** 0.7
    whoosh = _bp(rng.standard_normal(nd), 240.0, 1400.0, 2) * env_d * 0.055
    motor = (np.sin(2 * math.pi * 118.0 * td) + 0.4 * np.sin(2 * math.pi * 236.0 * td)) * env_d * 0.012
    # Soft rubber stop thump at end of slide
    thump_d = np.sin(2 * math.pi * 65.0 * np.maximum(0, td - 1.92)) * np.exp(-np.maximum(0, td - 1.92) * 35.0) * (td > 1.92) * 0.045
    _add_mono_pan(wet_src, whoosh + motor + thump_d, t_door, pan=0.05, gain=1.0)

    # B. Maya's Rolling Suitcase Wheels & Tile Seams (frames 162..255 -> 6.70s..10.60s)
    t_sc0 = _f2t(162)
    t_rel = _f2t(BEAT["suitcase_release"])  # 8.96s
    sc_dur = 3.8
    nsc = int(sc_dur * SR)
    tsc = np.arange(nsc) / SR
    t_abs = t_sc0 + tsc
    # Active rolling speed drops smoothly after release at frame 216!
    spd = np.where(t_abs < t_rel, 1.0 - 0.55 * np.exp(-((t_abs - 8.4) / 0.45) ** 2),
                   np.exp(-(t_abs - t_rel) * 1.95))
    wheel_rumble = _bp(rng.standard_normal(nsc), 65.0, 290.0, 2) * spd * 0.075
    wheel_hiss = _bp(rng.standard_normal(nsc), 400.0, 1600.0, 2) * spd * 0.018
    # Terrazzo expansion tile joint clicks every ~0.34s!
    clicks = np.zeros(nsc)
    ct = 0.15
    while ct < sc_dur - 0.1:
        sp_here = float(spd[min(nsc - 1, int(ct * SR))])
        if sp_here > 0.12:
            ci = int(ct * SR)
            cl = min(400, nsc - ci)
            tc = np.arange(cl) / SR
            ck = _bp(rng.standard_normal(cl), 500.0, 2800.0, 2) * np.exp(-tc * 95.0) * 0.08 * sp_here
            clicks[ci:ci + cl] += ck
        ct += 0.34 / max(0.25, sp_here)
    # Crisp handle plastic clack right at release (frame 216)!
    i_rel = int((t_rel - t_sc0) * SR)
    cl_r = min(1400, nsc - i_rel)
    if cl_r > 0:
        tr = np.arange(cl_r) / SR
        clack = (_bp(rng.standard_normal(cl_r), 900.0, 4200.0, 2) * np.exp(-tr * 75.0) * 0.12)
        clicks[i_rel:i_rel + cl_r] += clack
    _add_mono_pan(wet_src, wheel_rumble + wheel_hiss + clicks, t_sc0, pan=-0.12, gain=1.0)

    # C. Maya's Accelerating Footsteps on Terrazzo (frames 170..294) + Arthur's Steps (248..292)
    def add_footstep(t_step, pan=0.0, gain=0.11, pitch_s=1.0):
        nf = int(0.095 * SR)
        tf = np.arange(nf) / SR
        heel = np.sin(2 * math.pi * (145.0 * pitch_s) * tf) * np.exp(-tf * 75.0) * 0.65
        tap = _bp(rng.standard_normal(nf), 850.0 * pitch_s, 3600.0 * pitch_s, 2) * np.exp(-tf * 125.0) * 0.95
        _add_mono_pan(wet_src, heel + tap, t_step, pan=pan, gain=gain)

    # Walking through doors (Shot 3)
    for fr_s in [172, 186, 200]:
        add_footstep(_f2t(fr_s), pan=0.02, gain=0.075, pitch_s=1.18)
    # Quick eager running footsteps closing the distance (Shot 3 -> Shot 4)!
    run_steps = [220, 231, 242, 252, 262, 271, 280, 288, 294]
    for i, fr_s in enumerate(run_steps):
        pan_s = 0.28 * (1.0 - i / len(run_steps))
        add_footstep(_f2t(fr_s), pan=pan_s, gain=0.095 + 0.025 * (i / len(run_steps)), pitch_s=1.22)
    # Arthur's 2 grounded leather shoe steps forward
    add_footstep(_f2t(252), pan=-0.22, gain=0.08, pitch_s=0.82)
    add_footstep(_f2t(274), pan=-0.12, gain=0.085, pitch_s=0.80)

    # D. Kraft-Paper Bouquet Dropping on Floor (release f258 -> lands f270 -> bounce f276)
    t_bq = _f2t(270)
    nbq = int(0.45 * SR)
    tbq = np.arange(nbq) / SR
    crinkle = _bp(rng.standard_normal(nbq), 1400.0, 6200.0, 2) * (
        np.exp(-tbq * 16.0) * (0.55 + 0.45 * np.abs(np.sin(tbq * 48.0)))
        + 0.45 * np.exp(-np.maximum(0, tbq - 0.20) * 28.0) * (tbq > 0.20)
    ) * 0.095
    thud_bq = np.sin(2 * math.pi * 88.0 * tbq) * np.exp(-tbq * 38.0) * 0.06
    _add_mono_pan(wet_src, crinkle + thud_bq, t_bq, pan=-0.28, gain=1.0)

    # E. THE HUG IMPACT (Frame 296 = 12.29s): Deep Warm Body Thump + Rich Woolen Coat Whoosh + Catch Step!
    t_imp = _f2t(BEAT["hug_impact"])
    ni = int(0.85 * SR)
    ti = np.arange(ni) / SR
    # Warm muffled chest-to-chest thud (low-frequency body weight impact!)
    thump = (np.sin(2 * math.pi * (62.0 * np.exp(-ti * 4.5) + 36.0) * ti) * np.exp(-ti * 14.0) * 0.34
             + _lp(rng.standard_normal(ni), 180.0, 2) * np.exp(-ti * 18.0) * 0.22)
    # Heavy wool coats brushing & compressing together!
    wool_whoosh = _bp(rng.standard_normal(ni), 260.0, 2100.0, 2) * (1.0 - np.exp(-ti / 0.025)) * np.exp(-ti * 5.2) * 0.16
    _add_mono_pan(dry, thump + wool_whoosh, t_imp, pan=0.0, gain=1.0)
    _add_mono_pan(wet_src, wool_whoosh * 0.55, t_imp, pan=0.0, gain=1.0)

    # Arthur's weighty right-heel catch step absorbing Maya's momentum (frame 305 = 12.67s)!
    add_footstep(_f2t(BEAT["arthur_catch_step"] + 1), pan=-0.08, gain=0.16, pitch_s=0.72)

    # F. Intimate Close-Mic Wool Cloth Creasing Rustles (Shots 5, 6, 7, 8!)
    def add_cloth_rustle(t_start, dur, pan=0.0, gain=0.08):
        nr = int(dur * SR)
        tr = np.arange(nr) / SR
        env = (np.sin(math.pi * tr / dur) ** 1.6) * (0.65 + 0.35 * np.sin(2 * math.pi * 2.2 * tr))
        tex = _bp(rng.standard_normal(nr), 180.0, 1250.0, 2) * env
        fine = _bp(rng.standard_normal(nr), 1100.0, 2400.0, 2) * env * 0.22
        _add_mono_pan(dry, tex + fine, t_start, pan=pan, gain=gain)

    add_cloth_rustle(_f2t(314), 1.6, pan=0.05, gain=0.10)    # Shot 5: arms locking tightly around coats
    add_cloth_rustle(_f2t(434), 2.3, pan=0.08, gain=0.12)    # Shot 6: Arthur's hand gripping & creasing golden wool!
    add_cloth_rustle(_f2t(524), 2.4, pan=-0.06, gain=0.095)  # Shot 7: cheek nuzzling into burgundy knit scarf
    add_cloth_rustle(_f2t(634), 2.2, pan=-0.05, gain=0.105)  # Shot 8: Maya's hands clutching Arthur's navy back

    # G. Subtle Warm Emotional Exhales (Shot 7 Maya's relief breath into scarf; Shot 8 Arthur's long quiet sigh)
    def add_soft_breath(t_start, dur, formants, pan=0.0, gain=0.08):
        nb = int(dur * SR)
        tb = np.arange(nb) / SR
        env = ((tb / (dur * 0.28)) ** 1.2) * np.exp(-np.maximum(0, tb - dur * 0.22) / (dur * 0.32))
        env = np.minimum(1.0, env) * np.sin(math.pi * tb / dur) ** 0.5
        wn = rng.standard_normal(nb)
        sig = np.zeros(nb)
        for f_c, bw, w in formants:
            sig += _bp(wn, max(80.0, f_c - bw), f_c + bw, 2) * w
        _add_mono_pan(dry, sig * env, t_start, pan=pan, gain=gain)

    # Maya's quiet tender exhale into his shoulder (Shot 7, frame 542 = 22.54s)
    add_soft_breath(_f2t(542), 1.50, [(460, 140, 0.7), (1250, 280, 0.5), (2600, 420, 0.22)], pan=-0.05, gain=0.075)
    # Arthur's deep warm relieved sigh (Shot 8, frame 646 = 26.88s)
    add_soft_breath(_f2t(646), 1.85, [(340, 110, 0.8), (980, 220, 0.45), (2100, 380, 0.16)], pan=0.06, gain=0.082)

    return dry + 0.58 * wet_src + 0.48 * _convolve_stereo(wet_src, hall_ir)


# ============================================================================
# 3. ORIGINAL EMOTIONAL CHAMBER SCORE (FELT PIANO + WARM SOLO CELLO + STRINGS)
# ============================================================================
def _synth_felt_piano_note(midi, dur, vel=0.7, seed=0):
    """Warm intimate felt upright piano note (inharmonic partials, soft wool hammer thump, sympathetic warmth)."""
    rng = np.random.default_rng(seed + int(midi * 13))
    n = int((dur + 1.6) * SR)
    t = np.arange(n, dtype=np.float64) / SR
    f0 = _midi_hz(midi)
    sig = np.zeros(n, dtype=np.float64)

    # Slight realistic upright string inharmonicity B
    B = 0.00018
    # Felt mute rolls off harsh upper partials gently!
    for k in range(1, 9):
        fk = f0 * k * math.sqrt(1.0 + B * k * k)
        if fk > SR * 0.42:
            break
        # Natural felt piano partial weights & faster high-harmonic decay
        amp = (1.0 / (k ** 1.58)) * (0.65 + 0.35 * vel)
        tau = (2.8 / (k ** 0.72)) * (1.25 if midi < 55 else 0.92)
        # Dual slightly detuned unison strings (~0.6 Hz chorus shimmer!)
        det = 1.0 + (0.00045 if k <= 4 else 0.00025)
        w = 0.55 * np.sin(2 * math.pi * fk * t + rng.uniform(0, 6.28)) + 0.45 * np.sin(2 * math.pi * fk * det * t + rng.uniform(0, 6.28))
        sig += amp * w * np.exp(-t / tau)

    # Soft muffled felt hammer attack thump (warm wood & wool!)
    hammer = _bp(rng.standard_normal(min(n, int(0.05 * SR))), 90.0, 620.0, 2) * np.exp(-np.arange(min(n, int(0.05 * SR))) / (SR * 0.012)) * 0.14 * vel
    sig[:len(hammer)] += hammer

    # Smooth 7ms attack + gentle release after sustain
    att = 1.0 - np.exp(-t / 0.007)
    rel = np.where(t > dur, np.exp(-(t - dur) / 0.55), 1.0)
    return sig * att * rel * vel * 0.18


def _synth_cello_phrase(notes, sr=SR):
    """Expressive solo cello line with continuous bowed legato, delayed organic vibrato,
    and authentic wooden cello-body resonant formant filtering!
    notes: list of (t_start, dur, midi, vel)
    """
    out = np.zeros(N_SAMPLES, dtype=np.float64)
    rng = np.random.default_rng(808)

    for idx, (t0, dur, midi, vel) in enumerate(notes):
        pad = 0.55
        n = int((dur + pad) * sr)
        t = np.arange(n, dtype=np.float64) / sr
        f0 = _midi_hz(midi)

        # Expressive delayed vibrato (blooms naturally after bow settles!)
        vib_env = np.clip((t - 0.18) / 0.42, 0.0, 1.0)
        vib_rate = 5.1 + 0.3 * math.sin(idx * 1.7)
        # Pitch frequency contour with gentle 0.5-cent warm slide-in
        f_inst = f0 * (1.0 - 0.004 * np.exp(-t / 0.07)) * (2.0 ** (vib_env * 0.011 * np.sin(2 * math.pi * vib_rate * t) / 12.0))
        phase = 2.0 * math.pi * np.cumsum(f_inst) / sr

        # Bowed string rich harmonic stack (1..14)
        raw = np.zeros(n, dtype=np.float64)
        for k in range(1, 15):
            if f0 * k > sr * 0.40:
                break
            raw += ((-1.0) ** (k + 1)) * (1.0 / (k ** 1.12)) * np.sin(k * phase)

        # Authentic cello wooden body formants (air resonance 185Hz, wood 420Hz, bridge hill 1050Hz, warmth 2150Hz)
        body = (0.55 * _bp(raw, 120.0, 320.0, 2)
                + 0.78 * _bp(raw, 300.0, 760.0, 2)
                + 0.52 * _bp(raw, 760.0, 1750.0, 2)
                + 0.20 * _bp(raw, 1750.0, 3400.0, 2))
        # Subtle warm bow rosin whisper
        rosin = _bp(rng.standard_normal(n), 1400.0, 3600.0, 2) * 0.018

        # Expressive swell envelope (tender bow entry, swelling gently mid-note, smooth legato release!)
        att = 1.0 - np.exp(-t / 0.24)
        swell = 0.78 + 0.28 * np.sin(math.pi * np.clip(t / dur, 0.0, 1.0))
        rel = np.where(t > dur, np.exp(-(t - dur) / 0.26), 1.0)
        note_sig = (body + rosin) * att * swell * rel * vel * 0.22

        i0 = int(t0 * sr)
        dst0 = max(0, i0)
        src0 = max(0, -i0)
        ln = min(n - src0, N_SAMPLES - dst0)
        if ln > 0:
            out[dst0:dst0 + ln] += note_sig[src0:src0 + ln]
    return out


def _synth_string_pad(chords):
    """Lush, silky warm chamber string ensemble pad (chorused slow violins & violas in stereo)."""
    out = np.zeros((N_SAMPLES, 2), dtype=np.float64)
    for c_i, (t0, dur, midis, vel) in enumerate(chords):
        pad_tail = 1.4
        n = int((dur + pad_tail) * SR)
        t = np.arange(n, dtype=np.float64) / SR
        att = 1.0 - np.exp(-t / 0.85)
        rel = np.where(t > dur, np.exp(-(t - dur) / 0.95), 1.0)
        env = att * rel * vel * 0.065

        for m_i, midi in enumerate(midis):
            f0 = _midi_hz(midi)
            pan = -0.55 + 1.1 * (m_i / max(1, len(midis) - 1))
            # 3 subtly detuned chorused voices per pitch for lush studio string warmth!
            v_sum = np.zeros(n, dtype=np.float64)
            for det_c, ph0 in [(-4.5, 0.0), (0.0, 2.1), (4.8, 4.3)]:
                fv = f0 * (2.0 ** (det_c / 1200.0)) * (1.0 + 0.0022 * np.sin(2 * math.pi * (4.6 + 0.2 * det_c) * t + ph0))
                ph = 2.0 * math.pi * np.cumsum(fv) / SR
                for k in range(1, 7):
                    v_sum += (1.0 / (k ** 1.45)) * np.sin(k * ph)
            warm = _lp(v_sum, 2400.0, 2) * env
            _add_mono_pan(out, warm, t0, pan=pan, gain=1.0)
    return out


def synth_score():
    """Compose the full 34.0-second emotional score in D major / B minor synced directly to the story beats!"""
    piano_dry = np.zeros((N_SAMPLES, 2), dtype=np.float64)

    # MIDI reference: D2=38, F#2=42, G2=43, A2=45, B2=47, C#3=49, D3=50, E3=52, F#3=54, G3=55, A3=57, B3=59,
    # C#4=61, D4=62, E4=64, F#4=66, G4=67, A4=69, B4=71, D5=74
    piano_events = [
        # --- SHOT 1 & EARLY SHOT 2 (0.4s - 5.4s): Quiet, tender winter waiting (Bm9 -> Gmaj7) ---
        (0.45, 2.8, 47, 0.42), (0.95, 2.4, 54, 0.36), (1.48, 2.2, 59, 0.38), (2.05, 2.2, 61, 0.40),
        (2.75, 2.8, 43, 0.44), (3.28, 2.4, 50, 0.38), (3.82, 2.2, 54, 0.42), (4.42, 2.0, 59, 0.42),

        # --- SHOT 2 RECOGNITION (5.5s, Arthur spots her!) -> SHOT 3 (Maya steps out & drops suitcase!) ---
        # Em9 -> A9sus4 building gentle radiant lift!
        (5.45, 2.6, 52, 0.50), (5.92, 2.2, 59, 0.46), (6.38, 2.0, 62, 0.50), (6.86, 2.0, 66, 0.54),
        (7.50, 2.6, 45, 0.52), (7.95, 2.2, 52, 0.48), (8.40, 2.0, 59, 0.52), (8.85, 2.0, 64, 0.56),
        # Frame 216 (9.0s, drops suitcase!) -> rising tender hopeful pulse leading to impact!
        (9.35, 2.4, 43, 0.56), (9.76, 1.8, 50, 0.52), (10.16, 1.8, 59, 0.56), (10.56, 1.8, 66, 0.60),
        # Breathless suspended Aadd9 right before collision (11.15s - 12.25s)!
        (11.12, 1.8, 45, 0.58), (11.44, 1.6, 52, 0.54), (11.76, 1.5, 59, 0.58), (12.02, 1.2, 64, 0.52),

        # --- FRAME 296 (12.33s) — THE HUG IMPACT!! WARM BLOOMING Dmaj9 RESOLUTION!! ---
        (12.33, 4.2, 38, 0.78), (12.35, 4.0, 50, 0.68), (12.37, 3.8, 57, 0.65),
        (12.39, 3.8, 64, 0.66), (12.42, 3.6, 66, 0.72),
        (13.65, 2.6, 69, 0.54), (14.45, 2.4, 66, 0.50),

        # --- SHOT 5: Bodies pressing flush & settling (A/C# -> Bm7 -> Gmaj7) ---
        (15.25, 3.0, 49, 0.62), (15.72, 2.6, 57, 0.52), (16.18, 2.4, 64, 0.56), (16.68, 2.2, 69, 0.52),
        (17.55, 3.0, 47, 0.58), (18.08, 2.6, 54, 0.48), (18.62, 2.4, 62, 0.52), (19.15, 2.4, 66, 0.50),

        # --- SHOT 6 & 7: Tender hushed chords cradling hands & cheek-into-shoulder ---
        (20.10, 3.2, 43, 0.54), (20.68, 2.6, 50, 0.44), (21.25, 2.6, 59, 0.48), (21.88, 2.8, 66, 0.48),
        (22.95, 3.2, 42, 0.52), (23.52, 2.6, 50, 0.44), (24.10, 2.6, 57, 0.46), (24.75, 2.6, 62, 0.46),

        # --- SHOT 8: Deep warm emotional swell (Em9 -> A7sus4) ---
        (25.65, 3.0, 40, 0.56), (26.20, 2.6, 52, 0.48), (26.75, 2.4, 59, 0.50), (27.32, 2.4, 64, 0.50),
        (28.15, 2.8, 45, 0.54), (28.72, 2.4, 52, 0.46), (29.28, 2.4, 57, 0.48), (29.85, 2.4, 61, 0.46),

        # --- SHOT 9 FINALE: One last timeless warm Dmaj9 chord ringing into silence ---
        (30.55, 3.4, 38, 0.58), (30.62, 3.3, 50, 0.48), (30.72, 3.2, 57, 0.46),
        (30.86, 3.1, 64, 0.44), (31.02, 2.9, 66, 0.46), (31.65, 2.3, 74, 0.36),
    ]

    for i, (t0, dur, midi, vel) in enumerate(piano_events):
        note = _synth_felt_piano_note(midi, dur, vel=vel, seed=i * 7)
        pan = max(-0.45, min(0.45, (midi - 58.0) / 30.0))
        _add_mono_pan(piano_dry, note, t0, pan=pan, gain=1.0)

    # Warm Solo Cello singing the emotional heart melody!
    cello_notes = [
        # Soft yearning entry as Arthur recognizes Maya (Shot 2 -> Shot 3)
        (5.80,  2.2, 50, 0.42),  # D3
        (8.05,  2.0, 52, 0.48),  # E3
        (10.05, 1.9, 57, 0.55),  # A3 swelling gently toward the hug!
        # THE HUG (12.33s): Deep warm resonant root & soaring tender melody!
        (12.33, 2.8, 50, 0.76),  # D3 blooming right on impact!
        (15.15, 2.3, 66, 0.68),  # F#4 soaring tender melodic peak!
        (17.45, 1.3, 64, 0.62),  # E4
        (18.75, 1.4, 62, 0.58),  # D4
        (20.15, 2.6, 59, 0.56),  # B3 (gentle warmth over Shot 6-7)
        (22.85, 2.5, 62, 0.60),  # D4 (singing softly as Maya breathes into his scarf!)
        (25.45, 1.4, 64, 0.64),  # E4
        (26.85, 1.4, 66, 0.68),  # F#4 (emotional crest in Shot 8!)
        (28.25, 2.2, 64, 0.58),  # E4
        (30.50, 3.2, 62, 0.52),  # D4 resting peacefully home!
    ]
    cello_mono = _synth_cello_phrase(cello_notes)
    cello_dry = np.zeros((N_SAMPLES, 2), dtype=np.float64)
    _add_mono_pan(cello_dry, cello_mono, 0.0, pan=-0.16, gain=1.0)

    # Velvet Chamber String Ensemble Pad (blooms warmly from the hug impact through Shot 9!)
    pad_chords = [
        (8.80,  3.4, [50, 57, 62],         0.32),  # Soft anticipation swell
        (12.33, 3.1, [38, 50, 57, 66, 74], 0.85),  # Radiant Dmaj9 bloom right on impact!
        (15.25, 2.5, [49, 57, 64, 69],     0.72),  # A/C#
        (17.55, 2.7, [47, 54, 62, 66],     0.64),  # Bm7
        (20.10, 2.9, [43, 50, 59, 66],     0.56),  # Gmaj7
        (22.95, 2.8, [42, 50, 57, 62],     0.60),  # D/F#
        (25.65, 2.6, [40, 52, 59, 64],     0.68),  # Em9
        (28.15, 2.5, [45, 52, 57, 61],     0.62),  # A7sus4
        (30.55, 3.2, [38, 50, 57, 66],     0.54),  # Home Dmaj9!
    ]
    pad_dry = _synth_string_pad(pad_chords)

    # Lush concert-hall stereo reverb on score (separate smooth 2.4s concert hall IR!)
    score_ir = _make_hall_ir(rt60=2.4, seed=909)
    score_dry = piano_dry + cello_dry + pad_dry
    score_wet = _convolve_stereo(score_dry, score_ir)
    score = 0.62 * score_dry + 0.56 * score_wet

    # Gentle intimacy duck (-2.5 dB during Shot 6 & 7 so tactile wool rustle & quiet breath shine!)
    t = np.arange(N_SAMPLES, dtype=np.float64) / SR
    duck = 1.0 - 0.22 * (1.0 / (1.0 + np.exp(-(t - 17.6) * 1.4))) * (1.0 / (1.0 + np.exp((t - 24.8) * 1.2)))
    fade_end = np.clip((DUR - t) / 1.8, 0.0, 1.0)
    score *= (duck * fade_end)[:, None]
    return score


def _write_wav_16bit(path, stereo):
    clipped = np.clip(stereo, -0.98, 0.98)
    pcm = (clipped * 32767.0).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def _generate_audio_diagnostic(mix, amb, foley, score):
    """Verify audio purely by its data & render a crisp waveform + spectrogram visual report PNG!"""
    peak = float(np.max(np.abs(mix)))
    rms_all = float(np.sqrt(np.mean(mix ** 2)))
    db_peak = 20.0 * math.log10(peak + 1e-12)
    db_rms = 20.0 * math.log10(rms_all + 1e-12)
    n_clip = int(np.sum(np.abs(mix) >= 0.995))
    print(f"AUDIO DATA REPORT: dur={DUR:.2f}s SR={SR}Hz | Peak={db_peak:.2f} dBFS | RMS={db_rms:.2f} dBFS | Clipped={n_clip}")

    # Per-shot RMS breakdown
    from config import SHOTS
    for sid, sname, f0, f1, _, _ in SHOTS:
        i0, i1 = int(_f2t(f0) * SR), min(N_SAMPLES, int(_f2t(f1 + 1) * SR))
        r_m = 20.0 * math.log10(float(np.sqrt(np.mean(mix[i0:i1] ** 2))) + 1e-12)
        r_f = 20.0 * math.log10(float(np.sqrt(np.mean(foley[i0:i1] ** 2))) + 1e-12)
        r_s = 20.0 * math.log10(float(np.sqrt(np.mean(score[i0:i1] ** 2))) + 1e-12)
        print(f"  Shot {sid} ({sname:20s}): Mix={r_m:6.1f} dB | Score={r_s:6.1f} dB | Foley={r_f:6.1f} dB")

    # Render diagnostic PNG: top = stereo waveform + beat markers, bottom = log-frequency spectrogram
    W, H = 1280, 560
    img = Image.new("RGB", (W, H), (14, 16, 22))
    draw = ImageDraw.Draw(img)

    # Top panel: waveform (0..220)
    mono = 0.5 * (mix[:, 0] + mix[:, 1])
    step = len(mono) // W
    for x in range(W):
        seg = mono[x * step:(x + 1) * step]
        lo, hi = float(np.min(seg)), float(np.max(seg))
        y0 = int(110 - hi * 98)
        y1 = int(110 - lo * 98)
        draw.line([(x, y0), (x, y1)], fill=(95, 195, 245))
    draw.line([(0, 110), (W, 110)], fill=(50, 60, 75))

    # Draw beat markers
    for lbl, fr in [("Doors", BEAT["door_open_start"]), ("Spot", BEAT["arthur_spot"]),
                    ("CaseDrop", BEAT["suitcase_release"]), ("IMPACT", BEAT["hug_impact"]),
                    ("Clench", BEAT["hand_clench_start"]), ("Nuzzle", BEAT["face_nuzzle_start"])]:
        bx = int((_f2t(fr) / DUR) * W)
        col = (255, 110, 80) if lbl == "IMPACT" else (240, 200, 90)
        draw.line([(bx, 0), (bx, H)], fill=col)
        draw.text((bx + 4, 6), lbl, fill=col)

    # Bottom panel: spectrogram (240..540)
    nfft = 2048
    hop = len(mono) // W
    win = np.hanning(nfft)
    spec_h = 280
    for x in range(W):
        c0 = min(len(mono) - nfft, x * hop)
        if c0 < 0:
            continue
        mag = np.abs(np.fft.rfft(mono[c0:c0 + nfft] * win)) + 1e-8
        db = 20.0 * np.log10(mag)
        # Map 40Hz..12kHz logarithmically onto spec_h rows
        for py in range(spec_h):
            frac = 1.0 - (py / (spec_h - 1))
            freq = 40.0 * ((12000.0 / 40.0) ** frac)
            bin_i = min(len(db) - 1, int(round(freq * nfft / SR)))
            v = max(0.0, min(1.0, (db[bin_i] + 55.0) / 72.0))
            r = int(255 * (v ** 1.3))
            g = int(220 * (v ** 2.0))
            b = int(180 * math.sin(v * math.pi * 0.7))
            img.putpixel((x, 250 + py), (r, g, b))

    draw.text((10, 224), f"SPECTROGRAM (40Hz - 12kHz) | Peak {db_peak:.1f} dBFS | RMS {db_rms:.1f} dBFS | Clipped: {n_clip}", fill=(230, 232, 240))
    out_png = os.path.join(WORK_DIR, "audio_check.png")
    img.save(out_png)
    print("Saved audio diagnostic:", out_png)


def generate_soundtrack():
    print("Synthesizing 48kHz stereo airport arrivals soundtrack & score...")
    hall_ir = _make_hall_ir(rt60=1.85, seed=101)
    amb = synth_airport_ambience(hall_ir)
    foley = synth_foley(hall_ir)
    score = synth_score()

    # Gain-stage each stem cleanly to cinema target levels BEFORE summing!
    def norm_rms(x, target_db):
        rms = float(np.sqrt(np.mean(x ** 2))) + 1e-12
        return x * ((10.0 ** (target_db / 20.0)) / rms)

    amb = norm_rms(amb, -25.5)     # Warm spacious airport bed + PA chime
    foley = norm_rms(foley, -21.5) # Crisp doors, suitcase, footsteps, hug thump, wool creasing & breaths!
    score = norm_rms(score, -17.8) # Emotional felt piano + cello + strings swelling on impact!

    mix = amb + foley + score
    # Gentle cinema bus limiter keeping -1.4 dBFS ceiling with zero hard clipping!
    pk = float(np.max(np.abs(mix))) + 1e-9
    if pk > 0.85:
        mix = mix * (0.85 / pk)
    mix = np.tanh(mix * 1.06) / math.tanh(1.06) * 0.88

    wav_path = os.path.join(WORK_DIR, "soundtrack.wav")
    _write_wav_16bit(wav_path, mix)
    print("Saved soundtrack:", wav_path)
    _generate_audio_diagnostic(mix, amb, foley, score)
    return wav_path


if __name__ == "__main__":
    generate_soundtrack()
