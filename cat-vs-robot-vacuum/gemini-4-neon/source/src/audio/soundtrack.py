"""Studio-grade procedural soundtrack, physical-modeling score, feline vocalizations, and foley mix.

100% synthesized in code using NumPy & SciPy (zero external audio files).
Sample-accurately synced to AUDIO_BEATS in src/film/storyboard.py -> work/audio_mix.wav (48kHz stereo).
"""
import os
import sys
import math
import numpy as np
from scipy import signal
import soundfile as sf

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from src.film.storyboard import FPS, TOTAL_FRAMES, TOTAL_SECONDS, AUDIO_BEATS

SR = 48000
N_SAMPLES = int(round(TOTAL_SECONDS * SR)) + SR // 4


def f2s(frame):
    """Convert 1-indexed cinema frame number to exact sample index."""
    return max(0, int(round(((frame - 1) / FPS) * SR)))


def _add_stereo(buf, start_idx, mono_sig, gain=1.0, pan=0.0):
    """Mix a mono signal cleanly into stereo buffer with equal-power panning (-1=L, +1=R)."""
    if len(mono_sig) == 0 or start_idx >= len(buf):
        return
    end = min(len(buf), start_idx + len(mono_sig))
    n = end - start_idx
    if n <= 0:
        return
    ang = (pan + 1.0) * math.pi * 0.25
    gL = gain * math.cos(ang)
    gR = gain * math.sin(ang)
    s = mono_sig[:n]
    buf[start_idx:end, 0] += s * gL
    buf[start_idx:end, 1] += s * gR


def _bp_filter(x, low, high, order=3):
    nyq = 0.5 * SR
    lo = max(20.0 / nyq, min(0.95, low / nyq))
    hi = max(lo + 0.005, min(0.98, high / nyq))
    sos = signal.butter(order, [lo, hi], btype='band', output='sos')
    return signal.sosfilt(sos, x)


def _lp_filter(x, cutoff, order=3):
    nyq = 0.5 * SR
    c = max(20.0 / nyq, min(0.98, cutoff / nyq))
    sos = signal.butter(order, c, btype='low', output='sos')
    return signal.sosfilt(sos, x)


def _hp_filter(x, cutoff, order=3):
    nyq = 0.5 * SR
    c = max(20.0 / nyq, min(0.98, cutoff / nyq))
    sos = signal.butter(order, c, btype='high', output='sos')
    return signal.sosfilt(sos, x)


def _midi_hz(m):
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


# =============================================================================
# PHYSICAL MODELING MUSICAL INSTRUMENTS
# =============================================================================
def synth_pizzicato(freq, dur=0.45, brightness=0.55, rng=None):
    """Karplus-Strong plucked orchestral pizzicato string (warm woody cello/violin!)."""
    if rng is None:
        rng = np.random.default_rng(1)
    n = int(dur * SR)
    period = max(4, int(round(SR / freq)))
    # Soft warm pluck excitation
    exc = _lp_filter(rng.normal(0, 1, period), freq * (2.5 + 4.0 * brightness), order=2)
    y = np.zeros(n, dtype=np.float64)
    y[:period] = exc
    decay = 0.992 - 0.004 * (1.0 - brightness)
    # Fast vectorized Karplus-Strong block propagation!
    for i in range(period, n, period):
        end = min(n, i + period)
        m = end - i
        prev = y[i - period:i - period + m]
        prev_shift = np.roll(prev, 1)
        prev_shift[0] = y[i - period - 1] if (i - period - 1) >= 0 else prev[0]
        y[i:end] = decay * (0.58 * prev + 0.42 * prev_shift)
    # Warm wooden body resonance + clean envelope
    t = np.arange(n) / SR
    env = np.minimum(1.0, t / 0.004) * np.exp(-t * (4.8 if freq > 220 else 3.2))
    out = y * env
    return out / max(1e-6, np.max(np.abs(out)))


def synth_marimba(freq, dur=0.40):
    """Warm rosewood marimba / celesta bar strike (fundamental + 4th/10th overtones)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = (
        1.00 * np.sin(2 * np.pi * freq * t) * np.exp(-t * 9.0)
        + 0.28 * np.sin(2 * np.pi * freq * 3.98 * t) * np.exp(-t * 24.0)
        + 0.08 * np.sin(2 * np.pi * freq * 9.8 * t) * np.exp(-t * 48.0)
    )
    attack = np.minimum(1.0, t / 0.0025)
    return sig * attack


def synth_spiccato_string(freq, dur=0.18):
    """Crisp racing orchestral spiccato string note (action chase ostinato!)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    # Rich bowed saw-like harmonic series with natural vibrato shimmer
    vib = 1.0 + 0.004 * np.sin(2 * np.pi * 5.8 * t)
    phase = 2 * np.pi * np.cumsum(freq * vib) / SR
    sig = np.zeros(n)
    for k in range(1, 8):
        sig += (1.0 / (k ** 1.15)) * np.sin(k * phase + k * 0.4)
    sig = _bp_filter(sig, max(120, freq * 0.7), min(6500, freq * 6.5), order=2)
    env = np.minimum(1.0, t / 0.012) * np.exp(-t * (1.0 / max(0.06, dur * 0.55)))
    return (sig * env) / max(1e-6, np.max(np.abs(sig * env)))


def synth_brass_hit(freq, dur=0.75):
    """Punchy cinematic low-brass / horn staccato impact."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    # Slight dramatic pitch scoop-in
    f_inst = freq * (1.0 - 0.018 * np.exp(-t * 35.0))
    ph = 2 * np.pi * np.cumsum(f_inst) / SR
    sig = np.zeros(n)
    for k in range(1, 10):
        amp = (1.0 / (k ** 0.85)) * np.exp(-t * (0.8 + 0.45 * k))
        sig += amp * np.sin(k * ph)
    sig = _lp_filter(sig, 2600.0, order=2)
    env = np.minimum(1.0, t / 0.018) * np.exp(-t * 2.4)
    out = sig * env
    return out / max(1e-6, np.max(np.abs(out)))


def synth_taiko(dur=0.55, pitch=78.0, rng=None):
    """Deep cinematic Japanese taiko / concert timpani drum hit."""
    if rng is None:
        rng = np.random.default_rng(2)
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = pitch * (1.0 + 0.55 * np.exp(-t * 28.0))
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 5.8) + 0.35 * np.sin(1.58 * ph) * np.exp(-t * 11.0)
    slap = _bp_filter(rng.normal(0, 1, n), 180, 1400, order=2) * np.exp(-t * 42.0) * 0.55
    out = np.tanh((body + slap) * 1.4) * np.minimum(1.0, t / 0.003)
    return out / max(1e-6, np.max(np.abs(out)))


# =============================================================================
# AUTHENTIC FORMANT-SYNTHESIZED FELINE VOCALIZATIONS
# =============================================================================
def synth_cat_trill_mrrp(dur=0.42, base_hz=370.0, rise_hz=640.0, trill=True):
    """Adorable realistic cat 'mrrp?' inquiry trill using feline vocal-tract formants!"""
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    # Iconic upward questioning feline pitch curve
    f0 = base_hz + (rise_hz - base_hz) * (u ** 1.35) - 45.0 * np.sin(u * np.pi * 2.0) * (1.0 - u)
    ph = 2 * np.pi * np.cumsum(f0) / SR

    # Soft glottal pulse train (rich odd+even harmonics)
    src = np.zeros(n)
    for k in range(1, 9):
        src += (1.0 / (k ** 1.1)) * np.sin(k * ph)
    # 27 Hz feline purr-trill modulation on first half of the 'mrrp'!
    if trill:
        trill_env = 1.0 - 0.42 * np.sin(2 * np.pi * 27.0 * t) * np.exp(-u * 2.6)
        src *= trill_env

    # Pass through 3 real feline vocal-tract formant resonators (F1=780Hz, F2=1980Hz, F3=3250Hz)
    f1 = _bp_filter(src, 560, 1020, order=2) * 1.0
    f2 = _bp_filter(src, 1650, 2350, order=2) * 0.72
    f3 = _bp_filter(src, 2850, 3650, order=2) * 0.30
    voiced = f1 + f2 + f3

    env = np.sin(np.minimum(1.0, u / 0.14) * np.pi * 0.5) * np.exp(-np.maximum(0.0, u - 0.55) * 6.5)
    out = voiced * env
    return out / max(1e-6, np.max(np.abs(out)))


def synth_cat_hiss(dur=0.62, rng=None):
    """Fierce realistic cat HISS! (explosive fricative breath through feline mouth resonances)."""
    if rng is None:
        rng = np.random.default_rng(13)
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    noise = rng.normal(0, 1, n)
    # Feline hiss spectral signature: strong peaks around 2.4kHz, 5.2kHz, and crisp 8.5kHz sibilance
    h1 = _bp_filter(noise, 1800, 3200, order=2) * 0.85
    h2 = _bp_filter(noise, 4200, 6800, order=2) * 1.00
    h3 = _bp_filter(noise, 7200, 11000, order=2) * 0.65
    sig = h1 + h2 + h3
    env = np.minimum(1.0, t / 0.028) * np.exp(-np.maximum(0.0, u - 0.22) * 4.2)
    out = sig * env
    return out / max(1e-6, np.max(np.abs(out)))


# =============================================================================
# VACUUM & DESTRUCTIBLE PROP FOLEY SYNTHESIZERS
# =============================================================================
def synth_vac_chirp(notes=(1046.5, 1318.5, 1568.0), step_s=0.085):
    """Friendly flagship robot vacuum crystal startup/status chime."""
    dur = len(notes) * step_s + 0.35
    out = np.zeros(int(dur * SR))
    for i, hz in enumerate(notes):
        s0 = int(i * step_s * SR)
        m = synth_marimba(hz, dur=0.32)
        end = min(len(out), s0 + len(m))
        out[s0:end] += m[:end - s0]
    return out / max(1e-6, np.max(np.abs(out)))


def synth_servo_whir(dur=0.65, f_start=320.0, f_end=680.0, rng=None):
    """Precision robotic hydraulic servo & stepper whir."""
    if rng is None:
        rng = np.random.default_rng(5)
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    f = f_start + (f_end - f_start) * (u * u * (3 - 2 * u))
    ph = 2 * np.pi * np.cumsum(f) / SR
    motor = 0.55 * np.sin(ph) + 0.30 * np.sin(2.0 * ph) + 0.15 * np.sin(3.5 * ph)
    air = _bp_filter(rng.normal(0, 1, n), 1400, 4800, order=2) * 0.22
    env = np.minimum(1.0, t / 0.03) * np.minimum(1.0, (dur - t) / 0.05)
    out = (motor + air) * env
    return out / max(1e-6, np.max(np.abs(out)))


def synth_metal_clank(dur=0.38, base_hz=210.0, rng=None):
    """Heavy titanium arachnid leg stomping onto oak hardwood floor!"""
    if rng is None:
        rng = np.random.default_rng(7)
    n = int(dur * SR)
    t = np.arange(n) / SR
    # Low oak floor impact thud
    thud = np.sin(2 * np.pi * (88.0 * np.exp(-t * 12.0) + 42.0) * t) * np.exp(-t * 18.0) * 1.1
    # Inharmonic metallic titanium clank partials
    metal = np.zeros(n)
    for mult, dec in [(1.0, 22), (2.37, 28), (3.91, 36), (5.84, 48), (8.2, 65)]:
        metal += 0.28 * np.sin(2 * np.pi * base_hz * mult * t) * np.exp(-t * dec)
    transient = _bp_filter(rng.normal(0, 1, n), 600, 4200, order=2) * np.exp(-t * 65.0) * 0.7
    out = np.tanh((thud + metal + transient) * 1.2)
    return out / max(1e-6, np.max(np.abs(out)))


def synth_mug_shatter(dur=1.15, rng=None):
    """Realistic ceramic coffee mug smashing & scattering shards on oak floor!"""
    if rng is None:
        rng = np.random.default_rng(42)
    n = int(dur * SR)
    t = np.arange(n) / SR
    # Initial sharp ceramic crack
    out = _bp_filter(rng.normal(0, 1, n), 1200, 9500, order=2) * np.exp(-t * 55.0) * 1.1
    out += np.sin(2 * np.pi * 110.0 * t) * np.exp(-t * 32.0) * 0.45
    # 18 high-Q ceramic shard modal tinkles scattering over 0.85s!
    for i in range(18):
        delay = 0.0 if i < 5 else rng.uniform(0.03, 0.78)
        s0 = int(delay * SR)
        slen = int(0.18 * SR)
        if s0 + slen >= n:
            continue
        ts = np.arange(slen) / SR
        f1 = rng.uniform(2100, 6800)
        f2 = f1 * rng.uniform(1.38, 1.85)
        amp = rng.uniform(0.12, 0.36) * math.exp(-delay * 2.2)
        ping = (np.sin(2 * np.pi * f1 * ts) * np.exp(-ts * 38.0) + 0.5 * np.sin(2 * np.pi * f2 * ts) * np.exp(-ts * 52.0))
        out[s0:s0 + slen] += ping * amp
    return out / max(1e-6, np.max(np.abs(out)))


def synth_metal_bowl_spin(dur=2.2, rng=None):
    """Stainless steel mixing bowl crashing & accelerating into a metallic wobble-spin stop!"""
    if rng is None:
        rng = np.random.default_rng(77)
    n = int(dur * SR)
    t = np.arange(n) / SR
    # Initial loud metallic clang
    clang = np.zeros(n)
    for hz, dec in [(485, 5.5), (1092, 8.0), (1870, 11.0), (2940, 16.0)]:
        clang += 0.35 * np.sin(2 * np.pi * hz * t) * np.exp(-t * dec)
    # Accelerating wobble-rim rattle (classic coin/bowl spin physics: rate ramps 5 Hz -> 22 Hz!)
    wob_rate = 5.0 + 18.0 * ((t / dur) ** 1.8)
    wob_ph = 2 * np.pi * np.cumsum(wob_rate) / SR
    wob_mod = np.maximum(0.0, np.sin(wob_ph)) ** 3
    ring = (np.sin(2 * np.pi * 640 * t) + 0.6 * np.sin(2 * np.pi * 1410 * t) + 0.3 * np.sin(2 * np.pi * 2450 * t))
    wob = ring * wob_mod * np.exp(-t * 1.1) * 0.42
    out = clang + wob * np.minimum(1.0, t / 0.15)
    return out / max(1e-6, np.max(np.abs(out)))


def synth_suction_roar(dur=2.9, rng=None):
    """Roaring turbo-suction jet & rushing air turbulence."""
    if rng is None:
        rng = np.random.default_rng(88)
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    f_turb = 520.0 + 780.0 * np.minimum(1.0, u / 0.25)
    ph = 2 * np.pi * np.cumsum(f_turb) / SR
    whine = (0.45 * np.sin(ph) + 0.25 * np.sin(2 * ph)) * 0.35
    wind = _bp_filter(rng.normal(0, 1, n), 240, 3600, order=2) * 0.95
    env = np.minimum(1.0, t / 0.18) * np.minimum(1.0, (dur - t) / 0.14)
    out = (whine + wind) * env
    return out / max(1e-6, np.max(np.abs(out)))


def synth_keys_jingle(dur=0.65, rng=None):
    """Crisp metallic house keys jingling outside the front door!"""
    if rng is None:
        rng = np.random.default_rng(99)
    n = int(dur * SR)
    out = np.zeros(n)
    for k in range(12):
        s0 = int(rng.uniform(0.0, dur - 0.12) * SR)
        slen = int(0.10 * SR)
        ts = np.arange(slen) / SR
        f1 = rng.uniform(4200, 9800)
        f2 = f1 * rng.uniform(1.22, 1.65)
        sig = (np.sin(2 * np.pi * f1 * ts) + 0.7 * np.sin(2 * np.pi * f2 * ts)) * np.exp(-ts * 48.0)
        out[s0:s0 + slen] += sig * rng.uniform(0.3, 0.8)
    return out / max(1e-6, np.max(np.abs(out)))


def synth_door_creak(dur=1.1):
    """Warm realistic wooden front door hinge creak & gentle swing."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    # Stick-slip wood hinge resonance
    rate = 48.0 + 36.0 * np.sin(u * np.pi)
    ph = 2 * np.pi * np.cumsum(rate) / SR
    pulses = np.maximum(0.0, np.sin(ph)) ** 6
    creak = _bp_filter(pulses, 380, 1450, order=2)
    env = np.sin(u * np.pi) ** 0.7
    out = creak * env
    return out / max(1e-6, np.max(np.abs(out)))


# =============================================================================
# MASTER MIX ENGINE
# =============================================================================
def build_soundtrack(out_wav_path):
    rng = np.random.default_rng(2026)
    mix = np.zeros((N_SAMPLES, 2), dtype=np.float64)
    B = AUDIO_BEATS

    # -------------------------------------------------------------------------
    # LAYER 1: WARM LIVING-ROOM AMBIENCE (quiet natural air bed)
    # -------------------------------------------------------------------------
    amb_n = rng.normal(0, 1, N_SAMPLES)
    amb_bed = _lp_filter(amb_n, 260.0, order=2) * 0.010
    # Slight drop during Act II fight, brightens slightly when front door opens!
    amb_env = np.ones(N_SAMPLES)
    amb_env[f2s(B["music_cut_turn"]):f2s(B["door_creak_open"])] = 0.45
    amb_env[f2s(B["door_creak_open"]):] = 1.35
    mix[:, 0] += amb_bed * amb_env
    mix[:, 1] += np.roll(amb_bed, 37) * amb_env

    # -------------------------------------------------------------------------
    # LAYER 2: ORIGINAL MUSICAL SCORE
    # -------------------------------------------------------------------------
    # ACT I (0.0s .. 13.5s): Playful sneaking pizzicato strings + warm marimba (D Major, 114 BPM!)
    beat_s = 60.0 / 114.0
    # Playful sneaking tiptoe bass + quirky melody notes (MIDI)
    act1_bass = [50, 57, 50, 54, 55, 57, 50, 57]  # D3 A3 D3 F#3 G3 A3 D3 A3
    act1_mel  = [74, None, 78, 81, 79, 78, 76, None, 74, 76, 78, None, 81, 78, 74, None]
    t_cur = 0.25
    step = 0
    t_cut = (B["music_cut_turn"] - 1) / FPS
    t_pause0 = (B["stalk_pause_start"] - 1) / FPS
    t_pause1 = (B["stalk_pause_end"] - 1) / FPS
    while t_cur < t_cut - 0.15:
        # Pause music mischievously right during Milo's mid-stride lifted-paw freeze!
        if not (t_pause0 <= t_cur <= t_pause1):
            s_idx = int(t_cur * SR)
            if step % 2 == 0:
                bm = act1_bass[(step // 2) % len(act1_bass)]
                pizz = synth_pizzicato(_midi_hz(bm), dur=0.45, brightness=0.45, rng=rng)
                _add_stereo(mix, s_idx, pizz, gain=0.22, pan=-0.18)
            mm = act1_mel[step % len(act1_mel)]
            if mm is not None:
                mar = synth_marimba(_midi_hz(mm), dur=0.34)
                _add_stereo(mix, s_idx, mar, gain=0.14, pan=0.22)
        t_cur += beat_s * 0.5
        step += 1

    # THE TURN (f 325..456): Dead silence -> ominous sub-bass drop + rising string tension swell!
    # Sub-bass drop on crimson eye ignite (f=368)!
    n_drop = int(2.6 * SR)
    td = np.arange(n_drop) / SR
    f_drop = 92.0 * np.exp(-td * 1.9) + 36.7  # Drops into deep D1 pedal!
    ph_d = 2 * np.pi * np.cumsum(f_drop) / SR
    sub_drop = (np.sin(ph_d) + 0.35 * np.sin(2 * ph_d)) * np.minimum(1.0, td / 0.015) * np.exp(-td * 0.75)
    _add_stereo(mix, f2s(B["red_eye_ignite"]), sub_drop, gain=0.42, pan=0.0)

    # Eerie rising tension string shimmer (f 370..458)
    n_sw = f2s(462) - f2s(370)
    tsw = np.arange(n_sw) / SR
    u_sw = tsw / (n_sw / SR)
    swell = (
        0.5 * np.sin(2 * np.pi * (146.8 * (1.0 + 0.06 * u_sw)) * tsw)
        + 0.4 * np.sin(2 * np.pi * (155.5 * (1.0 + 0.12 * u_sw)) * tsw)  # Minor-second thriller dissonance!
        + 0.3 * np.sin(2 * np.pi * (293.6 * (1.0 + 0.08 * u_sw)) * tsw)
    )
    swell = _lp_filter(swell, 1800.0) * (u_sw ** 1.6) * np.minimum(1.0, (1.0 - u_sw) * 14.0)
    _add_stereo(mix, f2s(370), swell, gain=0.24, pan=0.0)

    # ACT II FIGHT SCORE (f 462 .. 1248): High-octane 152 BPM cinematic action-comedy cue!
    fight_step_s = 60.0 / 152.0 / 2.0  # Eighth-note drive!
    t_f = (B["transform_start"] - 1) / FPS
    t_stop = (B["keys_jingle"] - 1) / FPS
    t_mug_sus0 = (B["mug_slide_start"] - 1) / FPS
    t_mug_sus1 = (B["mug_drop_edge"] - 1) / FPS
    ostinato = [50, 50, 53, 50, 57, 50, 56, 53]  # Driving D minor action riff!
    fstep = 0
    while t_f < t_stop - 0.05:
        s_idx = int(t_f * SR)
        if t_mug_sus0 <= t_f <= t_mug_sus1:
            # Comedic suspense timpani roll while Milo makes icy eye contact pushing the mug!
            tk = synth_taiko(dur=0.22, pitch=68.0 + 2.0 * (fstep % 3), rng=rng)
            _add_stereo(mix, s_idx, tk, gain=0.14 + 0.06 * ((t_f - t_mug_sus0) / max(0.1, t_mug_sus1 - t_mug_sus0)), pan=0.0)
        else:
            # Driving spiccato strings ostinato
            m_note = ostinato[fstep % len(ostinato)]
            spic = synth_spiccato_string(_midi_hz(m_note + 12), dur=0.15)
            _add_stereo(mix, s_idx, spic, gain=0.17, pan=-0.28 if fstep % 2 == 0 else 0.28)
            # Taiko drum accents on beats 0, 3, 4, 6
            if fstep % 8 in (0, 3, 4, 6):
                tk = synth_taiko(dur=0.35, pitch=72.0 if fstep % 8 == 0 else 92.0, rng=rng)
                _add_stereo(mix, s_idx, tk, gain=0.28 if fstep % 8 == 0 else 0.19, pan=-0.10 if fstep % 8 == 0 else 0.14)
            # Punchy brass accent hits every 16 eighth notes!
            if fstep % 16 == 0:
                br = synth_brass_hit(_midi_hz(38), dur=0.55)
                _add_stereo(mix, s_idx, br, gain=0.24, pan=0.0)
        t_f += fight_step_s
        fstep += 1

    # Big cinematic orchestral accents on key fight peaks!
    for bf, note, g in [
        (B["leg_clank_1"], 38, 0.34),
        (B["mug_shatter_floor"], 41, 0.30),
        (B["pounce_land_back"], 38, 0.34),
    ]:
        _add_stereo(mix, f2s(bf), synth_brass_hit(_midi_hz(note), dur=0.65), gain=g, pan=0.0)
        _add_stereo(mix, f2s(bf), synth_taiko(dur=0.55, pitch=62.0, rng=rng), gain=g, pan=0.0)

    # ACT III: DEAD COMEDIC SILENCE when keys jingle -> tiny charming pizzicato/celesta button at very end!
    for i, (off_f, mn) in enumerate([(0, 74), (6, 78), (13, 81)]):
        _add_stereo(mix, f2s(B["towel_land_soft"] + off_f), synth_marimba(_midi_hz(mn), dur=0.45), gain=0.18, pan=0.1)
    _add_stereo(mix, f2s(B["towel_land_soft"] + 13), synth_pizzicato(_midi_hz(50), dur=0.7, brightness=0.6, rng=rng), gain=0.24, pan=-0.1)

    # -------------------------------------------------------------------------
    # LAYER 3: FRAME-ACCURATE VACUUM, CAT, AND WRECKAGE FOLEY
    # -------------------------------------------------------------------------
    # Act I: Cute startup chime + polite vacuum electric hum (f 18..324)
    _add_stereo(mix, f2s(B["vac_dock_chirp"]), synth_vac_chirp((1046.5, 1318.5, 1568.0)), gain=0.34, pan=0.15)
    n_hum1 = f2s(B["music_cut_turn"]) - f2s(B["vac_undock_start"])
    th1 = np.arange(n_hum1) / SR
    hum1 = (0.5 * np.sin(2 * np.pi * 165 * th1) + 0.3 * np.sin(2 * np.pi * 330 * th1) + 0.25 * _bp_filter(rng.normal(0, 1, n_hum1), 220, 900))
    hum1 *= np.minimum(1.0, th1 / 0.25) * np.minimum(1.0, (n_hum1 / SR - th1) / 0.08)
    _add_stereo(mix, f2s(B["vac_undock_start"]), hum1, gain=0.065, pan=0.12)

    # Curious Milo ear-perk trill, soft sniffs, and playful paw taps!
    _add_stereo(mix, f2s(B["cat_ear_perk_trill"]), synth_cat_trill_mrrp(0.32, 410, 620, trill=True), gain=0.26, pan=-0.22)
    for sf_k in (B["sniff_1"], B["sniff_2"]):
        sn_n = int(0.11 * SR)
        tsn = np.arange(sn_n) / SR
        sniff = _bp_filter(rng.normal(0, 1, sn_n), 900, 3200, order=2) * np.sin(tsn / 0.11 * np.pi)
        _add_stereo(mix, f2s(sf_k), sniff, gain=0.14, pan=-0.15)

    # Paw taps on vacuum shell (soft hollow plastic-shell *bap!*)
    for tf_k, g_tap in [(B["tap_1_bap"], 0.28), (B["tap_2_bap1"], 0.34), (B["tap_2_bap2"], 0.38)]:
        nt = int(0.09 * SR)
        tt = np.arange(nt) / SR
        bap = np.sin(2 * np.pi * 240 * np.exp(-tt * 15) * tt) * np.exp(-tt * 38) + 0.4 * _bp_filter(rng.normal(0, 1, nt), 400, 2000) * np.exp(-tt * 60)
        _add_stereo(mix, f2s(tf_k), bap, gain=g_tap, pan=0.08)

    # THE TURN: Servo pivot whir + ominous iris lock + fierce Milo HISS!
    _add_stereo(mix, f2s(B["vac_pivot_whir"]), synth_servo_whir(0.95, 220, 480, rng), gain=0.24, pan=0.1)
    _add_stereo(mix, f2s(B["red_eye_ignite"]), synth_metal_clank(0.28, 520, rng), gain=0.35, pan=0.05)
    _add_stereo(mix, f2s(B["cat_hiss_1"]), synth_cat_hiss(0.68, rng), gain=0.42, pan=-0.18)

    # TRANSFORMATION: Petal pneumatic pop + 4 heavy staggered arachnid leg CLANK-THUDS + arm whirs + Halloween hop!
    _add_stereo(mix, f2s(B["petal_pop"]), synth_servo_whir(0.45, 580, 1180, rng), gain=0.30, pan=0.0)
    for li, (lf, hz, pn) in enumerate([
        (B["leg_clank_1"], 195, -0.35), (B["leg_clank_2"], 225, 0.35),
        (B["leg_clank_3"], 180, -0.25), (B["leg_clank_4"], 210, 0.25),
    ]):
        _add_stereo(mix, f2s(lf), synth_metal_clank(0.38, hz, rng), gain=0.48, pan=pn)
    _add_stereo(mix, f2s(B["arms_deploy"]), synth_servo_whir(0.55, 380, 920, rng), gain=0.32, pan=0.1)
    # Claw snap-snaps
    for cf in (550, 564):
        _add_stereo(mix, f2s(cf), synth_metal_clank(0.16, 680, rng), gain=0.36, pan=-0.2)

    # Chase: Scuttling spider leg clacks + hardwood floor claw skid!
    for cf in range(B["chase_start"], B["jump_barstool"], 9):
        _add_stereo(mix, f2s(cf), synth_metal_clank(0.16, rng.uniform(220, 320), rng), gain=0.20, pan=rng.uniform(-0.35, 0.35))
    # Hardwood claw skid (f=642)
    nskid = int(0.45 * SR)
    tskid = np.arange(nskid) / SR
    skid = _bp_filter(rng.normal(0, 1, nskid), 1600, 5500, order=2) * np.sin(tskid / 0.45 * np.pi)
    _add_stereo(mix, f2s(B["floor_skid"]), skid, gain=0.26, pan=-0.25)

    # Rapid 7-hit Bap-Bap-Bap boxing slaps against metallic claw (f 746..786)!
    for bf in range(B["boxing_flurry_start"], B["boxing_flurry_end"], 5):
        _add_stereo(mix, f2s(bf), synth_metal_clank(0.12, rng.uniform(440, 620), rng), gain=0.28, pan=0.18)

    # SHOT 10: Mug slide on marble -> BONK on LiDAR dome -> EXPLOSIVE CERAMIC SHATTER!
    nsl = int(0.95 * SR)
    tsl = np.arange(nsl) / SR
    slide = _bp_filter(rng.normal(0, 1, nsl), 750, 2600, order=2) * np.sin(tsl / 0.95 * np.pi)
    _add_stereo(mix, f2s(B["mug_slide_start"]), slide, gain=0.16, pan=0.15)
    # Comedic hollow ceramic BONK on vacuum dome!
    _add_stereo(mix, f2s(B["mug_bonk_dome"]), synth_marimba(420.0, dur=0.18), gain=0.45, pan=0.05)
    _add_stereo(mix, f2s(B["mug_bonk_dome"]), synth_metal_clank(0.22, 340, rng), gain=0.35, pan=0.05)
    # Ceramic shatter on oak floor!
    _add_stereo(mix, f2s(B["mug_shatter_floor"]), synth_mug_shatter(1.15, rng), gain=0.58, pan=0.0)

    # SHOT 11: Barstool crash + Stainless Bowl clang & spin + Plant pot smash + Cereal spill!
    _add_stereo(mix, f2s(B["stool_crash"]), synth_taiko(0.45, 95.0, rng), gain=0.52, pan=0.35)
    _add_stereo(mix, f2s(B["stool_crash"] + 3), synth_metal_clank(0.32, 260.0, rng), gain=0.38, pan=0.35)
    _add_stereo(mix, f2s(B["bowl_crash_spin"]), synth_metal_bowl_spin(2.3, rng), gain=0.48, pan=-0.22)
    _add_stereo(mix, f2s(B["plant_smash"]), synth_taiko(0.38, 120.0, rng), gain=0.46, pan=0.22)
    _add_stereo(mix, f2s(B["plant_smash"] + 2), synth_mug_shatter(0.55, rng), gain=0.28, pan=0.22)
    # Crisp cereal ring patter
    nc = int(0.65 * SR)
    tc = np.arange(nc) / SR
    cereal = _bp_filter(rng.normal(0, 1, nc), 2400, 8200) * (rng.random(nc) > 0.92) * np.exp(-tc * 3.2)
    _add_stereo(mix, f2s(B["cereal_spill"]), cereal / max(1e-6, np.max(np.abs(cereal))), gain=0.28, pan=0.08)

    # SHOT 12: Roaring Turbo-Suction Jet!
    _add_stereo(mix, f2s(B["suction_blast_start"]), synth_suction_roar(2.95, rng), gain=0.42, pan=0.05)

    # SHOT 13: Flying pounce landing + furious bucking clanks + credenza vase & books crash!
    _add_stereo(mix, f2s(B["pounce_land_back"]), synth_metal_clank(0.35, 240, rng), gain=0.48, pan=0.0)
    for bf in range(B["bunny_kick_start"], B["vase_books_crash"], 6):
        _add_stereo(mix, f2s(bf), synth_metal_clank(0.14, rng.uniform(310, 480), rng), gain=0.24, pan=rng.uniform(-0.3, 0.2))
    _add_stereo(mix, f2s(B["vase_books_crash"]), synth_taiko(0.45, 110, rng), gain=0.50, pan=-0.45)
    _add_stereo(mix, f2s(B["vase_books_crash"] + 3), synth_mug_shatter(0.75, rng), gain=0.32, pan=-0.45)

    # SHOT 14: Standoff hiss -> KEYS JINGLE -> BRASS DOORKNOB CLACK!
    _add_stereo(mix, f2s(B["standoff_hiss"]), synth_cat_hiss(0.50, rng), gain=0.38, pan=-0.25)
    _add_stereo(mix, f2s(B["keys_jingle"]), synth_keys_jingle(0.62, rng), gain=0.44, pan=-0.55)
    _add_stereo(mix, f2s(B["doorknob_turn_clack"]), synth_metal_clank(0.20, 560, rng), gain=0.46, pan=-0.50)

    # SHOT 15: Lightning 0.35s origami retract -> polite floor THUMP -> cheerful innocent CYAN CHIRP & gentle hum!
    _add_stereo(mix, f2s(B["retract_zip_start"]), synth_servo_whir(0.38, 1280, 260, rng), gain=0.42, pan=0.10)
    _add_stereo(mix, f2s(B["retract_thump"]), synth_taiko(0.18, 115, rng), gain=0.32, pan=0.10)
    _add_stereo(mix, f2s(B["innocent_chirp"]), synth_vac_chirp((1174.7, 1568.0), step_s=0.09), gain=0.36, pan=0.10)

    # Soft cheerful vacuum hum resuming from f=1326 to end!
    n_hum2 = N_SAMPLES - f2s(B["innocent_chirp"])
    th2 = np.arange(n_hum2) / SR
    hum2 = (0.5 * np.sin(2 * np.pi * 165 * th2) + 0.3 * np.sin(2 * np.pi * 330 * th2) + 0.2 * _bp_filter(rng.normal(0, 1, n_hum2), 200, 850))
    hum2 *= np.minimum(1.0, th2 / 0.20)
    _add_stereo(mix, f2s(B["innocent_chirp"]), hum2, gain=0.048, pan=-0.10)

    # SHOT 16: Door swings open -> Owner footsteps stop -> Grocery bag rustle -> Cute sneaker bump beep!
    _add_stereo(mix, f2s(B["door_creak_open"]), synth_door_creak(1.15), gain=0.26, pan=-0.55)
    for foot_f in (1382, 1396):
        _add_stereo(mix, f2s(foot_f), synth_taiko(0.16, 105, rng), gain=0.22, pan=-0.45)
    nbag = int(0.42 * SR)
    tbag = np.arange(nbag) / SR
    bag_rustle = _bp_filter(rng.normal(0, 1, nbag), 1400, 6200, order=2) * np.sin(tbag / 0.42 * np.pi)
    _add_stereo(mix, f2s(B["bag_drop_rustle"]), bag_rustle, gain=0.24, pan=-0.40)
    _add_stereo(mix, f2s(B["vac_bump_sneaker_beep"]), synth_vac_chirp((1318.5,), step_s=0.08), gain=0.26, pan=-0.25)

    # SHOT 17 & 18: Angelic tiny innocent "mrrp?" + soft paper towel landing plop!
    _add_stereo(mix, f2s(B["innocent_mrrp"]), synth_cat_trill_mrrp(0.42, 430, 710, trill=True), gain=0.38, pan=0.0)
    npap = int(0.18 * SR)
    tpap = np.arange(npap) / SR
    pap = _bp_filter(rng.normal(0, 1, npap), 650, 2800, order=2) * np.sin(tpap / 0.18 * np.pi)
    _add_stereo(mix, f2s(B["towel_land_soft"]), pap, gain=0.14, pan=0.0)

    # -------------------------------------------------------------------------
    # LAYER 4: WARM LIVING-ROOM EARLY REFLECTIONS REVERB + MASTER LIMITER
    # -------------------------------------------------------------------------
    # Subtle natural room reverb (short living-room RT60 ~0.32s)
    ir_len = int(0.32 * SR)
    tir = np.arange(ir_len) / SR
    ir_L = rng.normal(0, 1, ir_len) * np.exp(-tir * 14.0)
    ir_R = rng.normal(0, 1, ir_len) * np.exp(-tir * 14.0)
    ir_L = _lp_filter(ir_L, 3800.0)
    ir_R = _lp_filter(ir_R, 3800.0)
    ir_L /= max(1e-6, np.linalg.norm(ir_L))
    ir_R /= max(1e-6, np.linalg.norm(ir_R))

    wet_L = signal.fftconvolve(mix[:, 0], ir_L, mode='full')[:N_SAMPLES]
    wet_R = signal.fftconvolve(mix[:, 1], ir_R, mode='full')[:N_SAMPLES]
    mix[:, 0] = mix[:, 0] + 0.14 * wet_L
    mix[:, 1] = mix[:, 1] + 0.14 * wet_R

    # Clean fade-out on final 14 frames matching video fade to black!
    f_fade0 = f2s(B["fade_start"])
    f_end = f2s(TOTAL_FRAMES + 1)
    if f_end > f_fade0:
        fade_len = min(N_SAMPLES - f_fade0, f_end - f_fade0)
        ramp = np.linspace(1.0, 0.0, fade_len)[:, None]
        mix[f_fade0:f_fade0 + fade_len] *= ramp
        if f_fade0 + fade_len < N_SAMPLES:
            mix[f_fade0 + fade_len:] = 0.0

    # Trim to exact film duration & gentle mastering soft-clipper (-1.0 dBFS ceiling!)
    exact_n = int(round(TOTAL_SECONDS * SR))
    mix = mix[:exact_n]
    peak = np.max(np.abs(mix))
    if peak > 1e-6:
        mix = mix * (0.85 / peak)
    mix = np.tanh(mix * 1.12) * (0.89 / math.tanh(1.12))

    os.makedirs(os.path.dirname(out_wav_path), exist_ok=True)
    sf.write(out_wav_path, mix.astype(np.float32), SR, subtype='PCM_16')
    print(f"Synthesized soundtrack -> {out_wav_path} ({TOTAL_SECONDS:.2f}s, {SR}Hz stereo, peak={20*math.log10(np.max(np.abs(mix))):.2f} dBFS)")


if __name__ == "__main__":
    out_wav = os.path.join(_ROOT, "work", "audio_mix.wav")
    build_soundtrack(out_wav)
