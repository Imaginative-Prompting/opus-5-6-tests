"""Hollywood-grade 100% Procedural Cinematic Sound Design (pure numpy + scipy, stereo 48kHz).

Zero cartoon sine slide-whistles! Built from physical acoustic principles:
  - Turbulent combustion-modulated Italian V10/V12 supercar exhaust + twin-turbo wastegate flutter
    + wet-asphalt tire spray & carbon-ceramic brake bite
  - Gritty industrial steel hydraulics, pressurized pneumatic valve blasts, dry mechanical bolt-locks,
    rapid steel-on-steel interlocking gear ratchets & heavy iron structural thuds
  - Deep Blade-Runner/ILM sub-harmonic optic ignition & capacitor snap (synced to F248!)
  - Earthquake 20-ton footstomp sub-drop + concrete crunch + wet puddle radial splash (synced to F296!)
  - Lush Hans Zimmer / Steve Jablonsky dark low-brass & sub-bass cinematic finale
  - Processed through a true Stereo Concrete Overpass Slapback Reverb Impulse Response!
"""

import os
import math
import wave
import numpy as np
from scipy import signal

SR = 48000
FPS = 24.0
DURATION = 384.0 / FPS   # exact 16.000 seconds
N_SAMPLES = int(round(DURATION * SR))


def f2t(frame):
    return (frame - 1.0) / FPS


def _mix_mono(buf, sig, t_start, gain=1.0, pan=0.0):
    i0 = int(round(t_start * SR))
    if i0 >= N_SAMPLES:
        return
    if i0 < 0:
        sig = sig[-i0:]
        i0 = 0
    n = min(len(sig), N_SAMPLES - i0)
    if n <= 0:
        return
    p = max(-1.0, min(1.0, pan))
    ang = (p + 1.0) * (math.pi * 0.25)
    buf[i0:i0 + n, 0] += sig[:n] * (gain * math.cos(ang))
    buf[i0:i0 + n, 1] += sig[:n] * (gain * math.sin(ang))


def _bandpass(x, f_lo, f_hi, order=3):
    sos = signal.butter(order, [max(20.0, f_lo), min(SR * 0.45, f_hi)], btype='band', fs=SR, output='sos')
    return signal.sosfilt(sos, x)


def _lowpass(x, f_cut, order=3):
    sos = signal.butter(order, min(SR * 0.45, f_cut), btype='low', fs=SR, output='sos')
    return signal.sosfilt(sos, x)


def _highpass(x, f_cut, order=3):
    sos = signal.butter(order, max(20.0, f_cut), btype='high', fs=SR, output='sos')
    return signal.sosfilt(sos, x)


# ---------------------------------------------------------------------------
# Gritty Industrial Mechanical Foley Synthesis (ZERO Cartoon Sine Sweeps!)
# ---------------------------------------------------------------------------

def synth_heavy_steel_clank(dur=0.38, pitch_scale=1.0, weight=1.0, rng=None):
    """Dry, brutal, heavy industrial steel bolt/armor lock-in THUNK + crisp metallic rattle."""
    rng = rng or np.random.default_rng(1)
    n = int(dur * SR)
    t = np.arange(n) / SR

    # 1. Heavy structural low-mid impact body (tightly damped 55-140 Hz steel mass!)
    f_body = 92.0 * pitch_scale
    body = np.sin(2 * math.pi * f_body * t * np.exp(-3.5 * t)) * np.exp(-24.0 * t) * weight
    sub = np.sin(2 * math.pi * (46.0 * np.exp(-2.0 * t)) * t) * np.exp(-16.0 * t) * weight * 0.85

    # 2. Broadband metallic scrape/impact transient (filtered noise burst -> realistic steel hit!)
    hit_n = rng.normal(0, 1, n)
    crunch_mid = _bandpass(hit_n, 450.0 * pitch_scale, 2400.0 * pitch_scale) * np.exp(-42.0 * t)
    snap_hi = _bandpass(rng.normal(0, 1, n), 2400.0, 9500.0) * np.exp(-140.0 * t)

    # 3. Very short, tightly damped inharmonic steel resonances (decays fast so NO cartoon ringing!)
    ring = np.zeros(n, dtype=np.float64)
    for ratio, dec, amp in [(1.0, 28.0, 0.35), (1.73, 38.0, 0.25), (2.89, 52.0, 0.18), (4.42, 70.0, 0.12)]:
        f = 380.0 * pitch_scale * ratio * rng.uniform(0.95, 1.05)
        if f < SR * 0.44:
            ring += amp * np.sin(2 * math.pi * f * t + rng.uniform(0, 6.28)) * np.exp(-dec * t)

    y = 0.70 * body + 0.55 * sub + 0.85 * crunch_mid + 0.90 * snap_hi + 0.30 * ring
    return np.tanh(y * 1.25) * np.minimum(1.0, t / 0.001)


def synth_industrial_hydraulic(dur=0.55, strain_hz=72.0, slide_up=True, rng=None):
    """Authentic heavy industrial hydraulic piston & steel-rail actuator!
    Combines low torqued hydraulic pump rumble + filtered metallic rail grinding + fluid hiss.
    ZERO sine slide-whistle!"""
    rng = rng or np.random.default_rng(2)
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    env = (np.sin(math.pi * u) ** 0.75) * np.minimum(1.0, t / 0.025)

    # 1. Gritty low mechanical motor/pump torque growl (clipped pulse train 55-115 Hz)
    f_m = strain_hz * (0.85 + 0.35 * u if slide_up else 1.20 - 0.35 * u)
    ph = 2 * math.pi * np.cumsum(f_m) / SR
    growl = np.tanh(2.4 * (np.sin(ph) + 0.55 * np.sin(2 * ph) + 0.35 * np.sin(3 * ph)))
    growl = _bandpass(growl, 55.0, 420.0) * 0.48

    # 2. Steel-on-steel sliding friction & pressurized oil flow (two resonant noise bands!)
    n1 = rng.normal(0, 1, n)
    n2 = rng.normal(0, 1, n)
    scrape = _bandpass(n1, 650.0, 2100.0) * (0.65 + 0.35 * np.sin(2 * math.pi * (24.0 + 18.0 * u) * t)) * 0.42
    oil_hiss = _bandpass(n2, 2200.0, 7800.0) * 0.28

    return (growl + scrape + oil_hiss) * env


def synth_gear_ratchet_burst(n_teeth=6, spacing=0.021, pitch_scale=1.0, rng=None):
    """Crisp dry interlocking mechanical gear-tooth clicks & steel ratchet cascade!"""
    rng = rng or np.random.default_rng(3)
    total_dur = n_teeth * spacing + 0.14
    n = int(total_dur * SR)
    y = np.zeros(n, dtype=np.float64)
    for k in range(n_teeth):
        t0 = k * spacing * rng.uniform(0.86, 1.14)
        ps = pitch_scale * (0.90 + 0.25 * (k / max(1, n_teeth - 1)))
        click = synth_heavy_steel_clank(dur=0.08, pitch_scale=ps * 1.45, weight=0.45, rng=rng)
        i0 = int(t0 * SR)
        m = min(len(click), n - i0)
        if m > 0:
            y[i0:i0 + m] += click[:m] * (0.65 + 0.35 * (k / max(1, n_teeth - 1)))
    return y


def synth_pneumatic_blast(dur=0.36, rng=None):
    """Sharp pressurized air-valve release hiss (heavy hydraulic bleed!)."""
    rng = rng or np.random.default_rng(4)
    n = int(dur * SR)
    t = np.arange(n) / SR
    noise = rng.normal(0, 1, n)
    hiss = _bandpass(noise, 1800.0, 9500.0) * 0.75 + _bandpass(rng.normal(0, 1, n), 600.0, 1800.0) * 0.35
    return hiss * np.minimum(1.0, t / 0.012) * np.exp(-7.5 * t)


def synth_spark_crackle(dur=0.50, rng=None):
    """Sharp hot-metal / electric welding spark sizzle."""
    rng = rng or np.random.default_rng(5)
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = np.zeros(n, dtype=np.float64)
    for _ in range(28):
        idx = int(rng.uniform(0.0, dur * 0.78) * SR)
        mlen = int(rng.uniform(0.003, 0.012) * SR)
        if idx + mlen < n:
            y[idx:idx + mlen] += rng.normal(0, 1, mlen) * np.exp(-np.linspace(0, 7, mlen)) * rng.uniform(0.4, 1.0)
    return _highpass(y, 2800.0) * np.exp(-3.4 * t)


# ---------------------------------------------------------------------------
# Act Builders
# ---------------------------------------------------------------------------

def build_ambient_city(buf, rng):
    """Nocturnal wet urban boulevard atmosphere beneath the concrete viaduct."""
    t = np.arange(N_SAMPLES) / SR
    for ch in range(2):
        low_rumble = _bandpass(rng.normal(0, 1, N_SAMPLES), 32.0, 160.0) * 0.036
        air = _bandpass(rng.normal(0, 1, N_SAMPLES), 550.0, 2600.0) * 0.007
        mod = 0.88 + 0.12 * np.sin(2 * math.pi * 0.11 * t + ch * 1.6)
        buf[:, ch] += (low_rumble + air) * mod


def build_act1_supercar(buf, rng):
    """Act 1 (0.00-3.55s): Deep throaty twin-turbo V10/V12 supercar exhaust roar,
    rev-match downshifts with overrun exhaust crackles, wet asphalt tire spray, and brake stop."""
    dur = 3.70
    n = int(dur * SR)
    t = np.arange(n) / SR

    # Smooth realistic RPM curve: roaring down boulevard -> crisp downshift at 1.15s & 2.05s -> deep idle at 3.35s
    rpm = np.interp(
        t,
        [0.0, 0.65, 1.08, 1.16, 1.28, 1.98, 2.06, 2.18, 3.05, 3.38, 3.70],
        [5200, 4700, 3900, 5600, 5000, 3200, 4600, 3950, 1450, 920, 680],
    )
    # 5-pulse-per-rev V10 firing frequency + deep exhaust rumble sub-order
    f_fire = (rpm / 60.0) * 5.0
    f_sub = (rpm / 60.0) * 2.5
    ph_f = 2 * math.pi * np.cumsum(f_fire) / SR
    ph_s = 2 * math.pi * np.cumsum(f_sub) / SR

    # Real exhaust is turbulent combustion gas pulsed at firing rate — NOT a clean pure tone!
    comb_pulse = np.clip(0.55 + 0.45 * np.sin(ph_f) + 0.30 * np.sin(2 * ph_f + 0.4), 0.0, 1.6)
    turb_roar = _bandpass(rng.normal(0, 1, n), 110.0, 1400.0) * comb_pulse * 1.45
    muffler_bass = (
        0.85 * np.sin(ph_s)
        + 0.70 * np.sin(ph_f)
        + 0.42 * np.sin(1.5 * ph_f + 0.3)
        + 0.25 * np.sin(2.0 * ph_f)
    )
    eng = np.tanh((muffler_bass * 0.72 + turb_roar * 1.15) * 1.35)
    # Warm rich exhaust EQ (strong 70-420 Hz chest growl, rolled off smoothly above 1600 Hz!)
    eng = _lowpass(eng, 1550.0) + _bandpass(eng, 65.0, 260.0) * 0.65

    approach = np.clip((t + 0.30) / 2.0, 0.28, 1.0)
    fade_out = np.clip((3.62 - t) / 0.35, 0.0, 1.0)
    eng_sig = eng * approach * fade_out * 0.25

    for i0 in range(0, n, 4096):
        j = min(n, i0 + 4096)
        tm = (i0 + j) * 0.5 / SR
        pan = 0.34 * max(0.0, 1.0 - tm / 3.1)
        _mix_mono(buf, eng_sig[i0:j], i0 / SR, gain=1.0, pan=pan)

    # Crisp twin-turbo blow-off / exhaust overrun crackle pops on downshifts!
    for pt in [1.18, 2.08]:
        _mix_mono(buf, synth_pneumatic_blast(0.20, rng), pt, gain=0.14, pan=0.15)
    for pt in [1.34, 1.48, 2.24, 2.38, 2.55, 2.76]:
        pop = _bandpass(rng.normal(0, 1, int(0.09 * SR)), 110.0, 720.0) * np.exp(-np.linspace(0, 9, int(0.09 * SR)))
        _mix_mono(buf, pop, pt, gain=0.38, pan=0.10)

    # Wet asphalt tire water-spray rush + subtle performance brake bite (1.25s .. 3.42s)
    tb_dur = 2.18
    nb = int(tb_dur * SR)
    tb = np.arange(nb) / SR
    spray = _bandpass(rng.normal(0, 1, nb), 650.0, 4600.0)
    spray_env = (np.sin(math.pi * np.clip(tb / tb_dur, 0, 1)) ** 0.8) * np.clip((tb_dur - tb) / 0.16, 0, 1)
    # Subtle realistic carbon-ceramic brake groan & wet rubber bite (no piercing sine!)
    bite = _bandpass(rng.normal(0, 1, nb), 720.0, 1180.0) * (0.6 + 0.4 * np.sin(2 * math.pi * 16.0 * tb))
    bite_env = np.exp(-((tb - 1.45) / 0.42) ** 2) * np.clip((tb_dur - tb) / 0.10, 0, 1)
    _mix_mono(buf, spray * spray_env * 0.24 + bite * bite_env * 0.22, 1.25, gain=1.0, pan=0.05)

    # Heavy chassis suspension stop thump at F82 (3.38s)
    th_n = int(0.32 * SR)
    th_t = np.arange(th_n) / SR
    thump = np.sin(2 * math.pi * (62.0 * np.exp(-5.0 * th_t)) * th_t) * np.exp(-13.0 * th_t)
    _mix_mono(buf, thump, f2t(82), gain=0.52, pan=0.0)


def build_act2_and_3_transformation(buf, rng):
    """Acts 2 & 3 (3.45s - 10.90s): Heavy industrial steel transformation synced to updated schedule!
    (Head emerges F220..F248, Battle-mask snaps F246, Optic ignition F248!)"""

    # 1. Act 2 Ignition Surge (F84 & F90): deep low-end electrical relay clack + sub hum (NO whistle!)
    for pf in (84, 90):
        _mix_mono(buf, synth_heavy_steel_clank(0.24, pitch_scale=1.6, weight=0.6, rng=rng), f2t(pf), gain=0.28, pan=0.0)
        _mix_mono(buf, synth_pneumatic_blast(0.26, rng), f2t(pf) + 0.02, gain=0.18, pan=0.0)

    # 2. Hydraulic panel unlatch crack & pneumatic pressure release (F91..F114)
    for f_u, pan, ps in [(91, -0.35, 1.3), (94, 0.35, 1.35), (98, 0.0, 0.95), (104, -0.25, 1.1), (110, 0.25, 1.15)]:
        _mix_mono(buf, synth_pneumatic_blast(0.34, rng), f2t(f_u), gain=0.24, pan=pan)
        _mix_mono(buf, synth_heavy_steel_clank(0.30, pitch_scale=ps, weight=0.75, rng=rng), f2t(f_u), gain=0.36, pan=pan)

    # 3. Deep Heavy Industrial Structural Rising Bed (F112 .. F238 -> 4.63s .. 9.88s)
    rise_dur = 5.4
    nr = int(rise_dur * SR)
    tr = np.arange(nr) / SR
    u = tr / rise_dur
    # Deep mechanical sub-growl (38 Hz -> 78 Hz) + grinding mechanical chain texture
    f_sub = 38.0 + 40.0 * (u ** 1.3)
    ph = 2 * math.pi * np.cumsum(f_sub) / SR
    sub_growl = np.tanh(1.8 * (np.sin(ph) + 0.5 * np.sin(2 * ph))) * 0.55
    grind = _bandpass(rng.normal(0, 1, nr), 180.0, 950.0) * (0.5 + 0.5 * np.sin(2 * math.pi * (14.0 + 16.0 * u) * tr)) * 0.30
    env = (np.sin(math.pi * u) ** 0.65)
    _mix_mono(buf, _lowpass((sub_growl + grind) * env, 900.0), f2t(112), gain=0.34, pan=0.0)

    # 4. Synced Staggered Industrial Mechanical Events (matching updated PANEL_SCHEDULE!)
    # (frame_hydraulic, frame_lock_clank, pan, strain_hz, clank_pitch, weight, do_ratchet, do_spark)
    events = [
        (114, 128, -0.32, 62.0, 0.85, 1.15, True,  True),   # Foot L plant & ankle lock!
        (116, 130,  0.32, 66.0, 0.90, 1.15, True,  True),   # Foot R plant & ankle lock!
        (134, 158, -0.34, 78.0, 1.05, 0.90, True,  False),  # Rear bumper heel boost lock
        (142, 168,  0.34, 84.0, 1.15, 0.85, False, False),  # Rear wheels calf recess
        (150, 180, -0.28, 68.0, 0.92, 1.05, True,  False),  # Rear quarter shin greaves L
        (154, 182,  0.28, 72.0, 0.96, 1.05, True,  False),  # Rear quarter shin greaves R
        (160, 188, -0.36, 92.0, 1.25, 0.80, True,  False),  # Side skirts onto thighs & roof carapace
        (170, 200,  0.00, 64.0, 0.88, 1.10, True,  False),  # Front wheels & dorsal wing lock
        (180, 212,  0.00, 58.0, 0.78, 1.30, True,  True),   # Chest prow & split hood lock + Power Core spark!
        (190, 216, -0.42, 82.0, 1.08, 1.00, True,  False),  # Shoulder pauldrons & forearm gauntlets!
        (198, 226,  0.42, 74.0, 0.95, 1.15, True,  True),   # Scissor-door wings sweep & snap-lock + sparks!
    ]

    for f_hyd, f_lck, pan, shz, cp, wt, do_r, do_sp in events:
        _mix_mono(buf, synth_industrial_hydraulic(0.48, strain_hz=shz, slide_up=(f_lck % 2 == 0), rng=rng), f2t(f_hyd), gain=0.38, pan=pan)
        if do_r:
            _mix_mono(buf, synth_gear_ratchet_burst(rng.integers(4, 7), 0.020, cp, rng), f2t(f_lck) - 0.13, gain=0.42, pan=pan)
        _mix_mono(buf, synth_heavy_steel_clank(0.36, pitch_scale=cp, weight=wt, rng=rng), f2t(f_lck), gain=0.58, pan=pan)
        if do_sp:
            _mix_mono(buf, synth_spark_crackle(0.40, rng), f2t(f_lck), gain=0.40, pan=pan)

    # 5. Hero Head Rise (F220..F246) + Razor Battle-Mask Snap (F246) + Deep Cinematic Optic Ignition (F248)!
    _mix_mono(buf, synth_industrial_hydraulic(0.85, strain_hz=96.0, slide_up=True, rng=rng), f2t(222), gain=0.30, pan=0.0)
    _mix_mono(buf, synth_pneumatic_blast(0.30, rng), f2t(228), gain=0.22, pan=0.0)
    # Battle-mask twin armored plates SNAPPING SHUT (F245-247)!
    _mix_mono(buf, synth_heavy_steel_clank(0.28, pitch_scale=1.95, weight=0.65, rng=rng), f2t(245), gain=0.42, pan=-0.16)
    _mix_mono(buf, synth_heavy_steel_clank(0.30, pitch_scale=2.05, weight=0.70, rng=rng), f2t(246), gain=0.45, pan=0.16)

    # OPTIC IGNITION at F248 (t = 10.29s): Deep Blade-Runner sub-harmonic power pulse + crisp high-voltage snap!
    opt_dur = 1.35
    no = int(opt_dur * SR)
    to = np.arange(no) / SR
    # Deep resonant D2/A2/D3 reactor power-up swell (warm dark sci-fi, zero cartoon chime!)
    opt_sig = (
        0.75 * np.sin(2 * math.pi * 73.42 * to) * np.exp(-1.8 * to)
        + 0.50 * np.sin(2 * math.pi * 146.83 * to) * np.exp(-2.4 * to)
        + 0.30 * np.sin(2 * math.pi * 220.0 * to) * np.exp(-3.0 * to)
        + 0.16 * np.sin(2 * math.pi * 440.0 * to) * np.exp(-5.0 * to)
    )
    opt_snap = _bandpass(rng.normal(0, 1, no), 1800.0, 9000.0) * np.exp(-45.0 * to) * 0.85
    opt_sig = (np.tanh(opt_sig * 1.3) * 0.72 + opt_snap) * np.minimum(1.0, to / 0.008)
    _mix_mono(buf, opt_sig, f2t(248), gain=0.44, pan=0.0)
    _mix_mono(buf, synth_spark_crackle(0.28, rng), f2t(248), gain=0.20, pan=0.0)


def build_act4_footstomp_and_score(buf, rng):
    """Act 4 (11.2s - 16.0s): Heavy leg servo lift, EARTHQUAKE 20-TON FOOTSTOMP IMPACT at F296 (12.29s),
    wet puddle splash, dual fist clench ratchet, living giant idle hum, and Hans Zimmer dark brass finale!"""

    # 1. Heavy hydraulic leg swing (F274..F294)
    _mix_mono(buf, synth_industrial_hydraulic(0.78, strain_hz=54.0, slide_up=True, rng=rng), f2t(274), gain=0.34, pan=0.22)

    # 2. EARTHQUAKE 20-TON FOOTSTOMP IMPACT AT EXACT FRAME 296 (t = 12.292s)!!
    t_stomp = f2t(296)
    st_dur = 1.75
    ns = int(st_dur * SR)
    ts = np.arange(ns) / SR
    f_sub = 28.0 + 96.0 * np.exp(-ts * 20.0)
    ph_sub = 2 * math.pi * np.cumsum(f_sub) / SR
    sub_boom = np.tanh(np.sin(ph_sub) * 2.0) * np.exp(-2.6 * ts) * np.minimum(1.0, ts / 0.003)
    asphalt_crunch = _lowpass(rng.normal(0, 1, ns), 380.0) * np.exp(-8.8 * ts) * 0.95
    steel_shock = synth_heavy_steel_clank(dur=0.65, pitch_scale=0.68, weight=1.45, rng=rng)
    # Crisp radial wet-puddle splash spray!
    puddle_splash = _bandpass(rng.normal(0, 1, ns), 850.0, 7600.0) * np.minimum(1.0, ts / 0.020) * np.exp(-4.8 * ts) * 0.62

    _mix_mono(buf, sub_boom, t_stomp, gain=1.05, pan=0.10)
    _mix_mono(buf, asphalt_crunch + puddle_splash, t_stomp, gain=0.72, pan=0.18)
    _mix_mono(buf, steel_shock, t_stomp, gain=0.68, pan=0.15)
    _mix_mono(buf, synth_spark_crackle(0.65, rng), t_stomp, gain=0.36, pan=0.20)

    # Scissor-door wing heroic flare & dual articulated fist-clench mechanical ratchets (F297..F308)!
    _mix_mono(buf, synth_pneumatic_blast(0.45, rng), f2t(297), gain=0.30, pan=0.0)
    _mix_mono(buf, synth_gear_ratchet_burst(5, 0.022, 1.35, rng), f2t(298), gain=0.32, pan=-0.38)
    _mix_mono(buf, synth_gear_ratchet_burst(5, 0.022, 1.42, rng), f2t(300), gain=0.32, pan=0.38)
    _mix_mono(buf, synth_heavy_steel_clank(0.32, pitch_scale=1.25, weight=0.85, rng=rng), f2t(306), gain=0.36, pan=-0.35)
    _mix_mono(buf, synth_heavy_steel_clank(0.32, pitch_scale=1.30, weight=0.85, rng=rng), f2t(307), gain=0.36, pan=0.35)

    # 3. Living Giant Idle Reactor Hum (11.5s .. 16.0s)
    hum_dur = 4.5
    nh = int(hum_dur * SR)
    th = np.arange(nh) / SR
    breath = 0.84 + 0.16 * np.sin(2 * math.pi * th / 3.5)
    hum = 0.68 * np.sin(2 * math.pi * 48.0 * th) + 0.34 * np.sin(2 * math.pi * 96.0 * th) + 0.12 * np.sin(2 * math.pi * 144.0 * th)
    hum *= breath * np.minimum(1.0, th / 0.7) * np.clip((hum_dur - th) / 0.45, 0.0, 1.0)
    _mix_mono(buf, hum, 11.5, gain=0.18, pan=0.0)

    # 4. Dark Cinematic Hollywood Low-Brass & Sub-Bass Hero Score Swell (6.4s .. 16.0s)
    sc_t0 = 6.4
    sc_dur = DURATION - sc_t0
    nsc = int(sc_dur * SR)
    tsc = np.arange(nsc) / SR
    # Dramatic swell -> taut breath right before F296 -> MONUMENTAL BRASS BLOOM on footstomp -> clean fade!
    env = np.interp(
        tsc,
        [0.0, 2.2, 4.0, 5.45, 5.80, 6.00, 7.8, 8.9, sc_dur],
        [0.0, 0.24, 0.56, 0.40, 0.34, 1.00, 0.90, 0.68, 0.0],
    )
    chord_L = np.zeros(nsc, dtype=np.float64)
    chord_R = np.zeros(nsc, dtype=np.float64)
    notes = [
        (36.71,  0.58, 0.000),
        (73.42,  0.64, 0.003),
        (110.00, 0.46, -0.004),
        (146.83, 0.44, 0.005),
        (174.61, 0.28, -0.006),
        (220.00, 0.24, 0.004),
    ]
    for freq, amp, det in notes:
        sl = np.zeros(nsc, dtype=np.float64)
        sr = np.zeros(nsc, dtype=np.float64)
        for h in range(1, 7):
            ha = 1.0 / (h ** 1.18)
            sl += ha * np.sin(2 * math.pi * (freq * (1.0 + det)) * h * tsc)
            sr += ha * np.sin(2 * math.pi * (freq * (1.0 - det)) * h * tsc + 0.65)
        gate = np.clip((tsc - 5.72) / 0.35, 0.14, 1.0) if freq >= 170.0 else 1.0
        chord_L += amp * sl * gate
        chord_R += amp * sr * gate

    brass_L = _lowpass(np.tanh(chord_L * 0.88), 720.0) * env * 0.34
    brass_R = _lowpass(np.tanh(chord_R * 0.88), 720.0) * env * 0.34

    i0 = int(sc_t0 * SR)
    m = min(nsc, N_SAMPLES - i0)
    buf[i0:i0 + m, 0] += brass_L[:m]
    buf[i0:i0 + m, 1] += brass_R[:m]


def apply_urban_overpass_reverb(dry_buf, wet_mix=0.22, rng=None):
    """Apply realistic Stereo Concrete Overpass Slapback + Urban Canyon Reverb IR!
    Makes every exhaust bark, steel lock-in, and 20-ton footstomp echo off wet concrete!"""
    rng = rng or np.random.default_rng(77)
    ir_len = int(0.85 * SR)
    t = np.arange(ir_len) / SR
    out = dry_buf.copy()

    for ch in range(2):
        # Diffuse exponential concrete reverb tail (warm dark decay, high freqs damped faster!)
        tail = rng.normal(0, 1, ir_len) * np.exp(-6.2 * t)
        tail = _lowpass(tail, 2800.0) * 0.16
        # Crisp architectural concrete viaduct early reflections (slapbacks at 26ms, 44ms, 71ms, 108ms!)
        ir = tail
        for delay_ms, amp in [(24 + ch * 3, 0.34), (44 - ch * 2, 0.25), (72 + ch * 5, 0.18), (112, 0.11)]:
            idx = int((delay_ms / 1000.0) * SR)
            if idx < ir_len:
                ir[idx] += amp
        ir[0] = 0.0
        # Keep sub-bass clean (<90Hz stays tight/dry, mid/highs echo off concrete!)
        wet_in = _highpass(dry_buf[:, ch], 95.0, order=2)
        wet = signal.fftconvolve(wet_in, ir, mode='full')[:N_SAMPLES]
        out[:, ch] = dry_buf[:, ch] + wet * wet_mix
    return out


def save_audio_diagnostics(buf, png_path):
    from PIL import Image, ImageDraw
    W, H = 1280, 640
    img = Image.new("RGB", (W, H), (14, 16, 22))
    draw = ImageDraw.Draw(img)
    mono = 0.5 * (buf[:, 0] + buf[:, 1])

    mid_l, mid_r = 95, 220
    draw.line([(0, mid_l), (W, mid_l)], fill=(40, 50, 65))
    draw.line([(0, mid_r), (W, mid_r)], fill=(40, 50, 65))
    step = N_SAMPLES // W
    for x in range(W):
        sl = buf[x * step:(x + 1) * step, 0]
        sr = buf[x * step:(x + 1) * step, 1]
        draw.line([(x, int(mid_l - np.max(sl) * 58)), (x, int(mid_l - np.min(sl) * 58))], fill=(65, 200, 255))
        draw.line([(x, int(mid_r - np.max(sr) * 58)), (x, int(mid_r - np.min(sr) * 58))], fill=(255, 110, 85))

    _, _, Sxx = signal.spectrogram(mono, fs=SR, nperseg=1024, noverlap=512)
    Snorm = np.clip((10.0 * np.log10(np.maximum(Sxx, 1e-12)) + 85.0) / 70.0, 0.0, 1.0)
    spec_h, spec_y0 = 290, 330
    px = img.load()
    for x in range(W):
        ti = min(Snorm.shape[1] - 1, int(x * Snorm.shape[1] / W))
        for dy in range(spec_h):
            frac = 1.0 - (dy / float(spec_h - 1))
            freq = 30.0 * ((14000.0 / 30.0) ** frac)
            fi = min(Snorm.shape[0] - 1, int(freq / (SR * 0.5) * Snorm.shape[0]))
            v = float(Snorm[fi, ti])
            r = int(min(255, max(0, v * 360 - 40)))
            g = int(min(255, max(0, (v - 0.35) * 340)))
            b = int(min(255, max(0, (0.5 - abs(v - 0.35)) * 280 + max(0, v - 0.75) * 400)))
            px[x, spec_y0 + dy] = (r, g, b)

    for bf, col in [(82, (255, 220, 80)), (128, (120, 255, 140)), (212, (255, 150, 70)),
                    (248, (80, 230, 255)), (296, (255, 70, 70))]:
        xm = int((f2t(bf) / DURATION) * W)
        draw.line([(xm, 10), (xm, H - 10)], fill=col, width=2)
    img.save(png_path)


def generate_soundtrack(wav_path="audio/soundtrack.wav", diag_path="previews/audio_diag.png"):
    os.makedirs(os.path.dirname(wav_path), exist_ok=True)
    os.makedirs(os.path.dirname(diag_path), exist_ok=True)

    rng = np.random.default_rng(2026)
    sfx_buf = np.zeros((N_SAMPLES, 2), dtype=np.float64)
    bed_buf = np.zeros((N_SAMPLES, 2), dtype=np.float64)

    build_ambient_city(bed_buf, rng)
    build_act1_supercar(sfx_buf, rng)
    build_act2_and_3_transformation(sfx_buf, rng)
    build_act4_footstomp_and_score(sfx_buf, rng)

    # Apply realistic concrete-overpass slapback reverb to foley/engines/impacts!
    buf = apply_urban_overpass_reverb(sfx_buf, wet_mix=0.22, rng=rng) + bed_buf

    # Clean sub-20Hz DC filter + fade-in/out
    buf[:, 0] = _highpass(buf[:, 0], 20.0, order=2)
    buf[:, 1] = _highpass(buf[:, 1], 20.0, order=2)
    n_in = int(0.04 * SR)
    n_out = int(0.40 * SR)
    buf[:n_in] *= np.linspace(0.0, 1.0, n_in)[:, None]
    buf[-n_out:] *= np.linspace(1.0, 0.0, n_out)[:, None]

    # Mastering soft limiter cleanly targeting -1.0 dBFS peak & cinema -16 to -18 dBFS RMS
    peak_raw = np.max(np.abs(buf))
    if peak_raw > 1e-6:
        buf = buf * (1.20 / peak_raw)
    buf = np.tanh(buf * 1.15) * 0.89

    peak = np.max(np.abs(buf))
    rms = math.sqrt(float(np.mean(buf ** 2)))
    print(f"[sound v2] Generated {DURATION:.3f}s stereo 48kHz soundtrack: peak={20*math.log10(peak):.2f} dBFS, RMS={20*math.log10(rms):.2f} dBFS")
    for label, t0, t1 in [
        ("Act 1 Supercar", 0.0, 3.5),
        ("Act 2 Unlatch",  3.5, 5.0),
        ("Act 3 Transform", 5.0, 10.6),
        ("Act 4 Stomp/Hero", 10.6, 16.0),
    ]:
        seg = buf[int(t0 * SR):int(t1 * SR)]
        s_rms = 20 * math.log10(max(1e-9, math.sqrt(float(np.mean(seg ** 2)))))
        s_pk = 20 * math.log10(max(1e-9, float(np.max(np.abs(seg)))))
        print(f"  {label:18s}: RMS={s_rms:6.2f} dBFS | Peak={s_pk:6.2f} dBFS")

    pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())

    save_audio_diagnostics(buf, diag_path)
    print(f"[sound v2] Saved WAV -> {wav_path} and diagnostic plot -> {diag_path}")


if __name__ == "__main__":
    generate_soundtrack()
