"""Synthesise the soundtrack for a reel from a cue sheet. No samples, no paid services.

Usage: python3 music.py <reel.json> <out.wav>
The cue sheet's "music" block lists sections and hits by time (seconds).
"""
import json
import sys

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

SR = 48000
RNG = np.random.default_rng(7)

CHORDS = {
    # name: (bass midi, pad midis)
    "Am": (33, [57, 60, 64, 69]),
    "F": (29, [53, 57, 60, 65]),
    "C": (36, [55, 60, 64, 67]),
    "G": (31, [55, 59, 62, 67]),
    "Cadd9": (36, [55, 60, 62, 64, 67, 72]),
}


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def tvec(dur):
    return np.arange(int(dur * SR)) / SR


def lp(x, f, order=2):
    return sosfilt(butter(order, f, "low", fs=SR, output="sos"), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, "high", fs=SR, output="sos"), x)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], "band", fs=SR, output="sos"), x)


class Mix:
    def __init__(self, dur):
        self.n = int(dur * SR)
        self.dry = np.zeros((2, self.n))
        self.wet = np.zeros((2, self.n))  # send to reverb
        self.duck = np.ones(self.n)  # sidechain gain applied to "duckable" bus
        self.music = np.zeros((2, self.n))  # duckable bus (pad, bass, pluck)

    def add(self, start, sig, gain=1.0, pan=0.0, send=0.0, bus="dry"):
        i = int(start * SR)
        if i >= self.n:
            return
        if i < 0:  # starts a little before 0 (e.g. jittered footsteps): drop the part before the video
            sig, i = sig[-i:], 0
        sig = sig[: self.n - i] * gain
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        tgt = self.music if bus == "music" else self.dry
        tgt[0, i : i + len(sig)] += sig * l * 1.414
        tgt[1, i : i + len(sig)] += sig * r * 1.414
        if send:
            self.wet[0, i : i + len(sig)] += sig * l * send
            self.wet[1, i : i + len(sig)] += sig * r * send

    def duck_at(self, start, depth=0.55, release=0.22):
        i = int(start * SR)
        t = tvec(release * 2.5)
        env = 1 - depth * np.exp(-t / release)
        seg = self.duck[i : i + len(env)]
        self.duck[i : i + len(env)] = np.minimum(seg, env[: len(seg)])


# ---------- instruments ----------

def saw(freq, dur, harmonics=24, bright=8.0):
    t = tvec(dur)
    out = np.zeros_like(t)
    for k in range(1, harmonics + 1):
        if freq * k > SR / 2.2:
            break
        out += np.sin(2 * np.pi * freq * k * t + RNG.uniform(0, 6.28)) / k * np.exp(-(k - 1) / bright)
    return out


def adsr(n, a, r, sustain=1.0):
    env = np.full(n, sustain)
    na, nr = int(a * SR), int(r * SR)
    na, nr = min(na, n), min(nr, n)
    env[:na] = np.linspace(0, sustain, na)
    if nr:
        env[-nr:] *= np.linspace(1, 0, nr)
    return env


def pad(chord, dur, bright=5.0, attack=0.6, release=0.8):
    _, notes = CHORDS[chord]
    voices = []
    for m in notes:
        for det, pan in ((-0.08, -0.6), (0.0, 0.0), (0.08, 0.6)):
            f = hz(m) * 2 ** (det / 12)
            v = saw(f, dur, harmonics=16, bright=bright)
            voices.append((v, pan))
    n = int(dur * SR)
    env = adsr(n, attack, release)
    return [(v * env / len(notes) / 2.2, p) for v, p in voices]


def kick(punch=1.0):
    t = tvec(0.45)
    f = 45 + 110 * np.exp(-t / 0.04)
    phase = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(phase) * np.exp(-t / 0.18)
    click = hp(RNG.standard_normal(len(t)), 2500) * np.exp(-t / 0.004) * 0.3
    return np.tanh((body + click) * 1.6 * punch)


def clap():
    t = tvec(0.35)
    noise = bp(RNG.standard_normal(len(t)), 900, 5000)
    env = np.zeros_like(t)
    for off in (0.0, 0.011, 0.022):
        env += np.where(t >= off, np.exp(-(t - off) / 0.012), 0) * 0.6
    env += np.where(t >= 0.03, np.exp(-(t - 0.03) / 0.09), 0)
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.05) * 0.5
    return (noise * env + body) * 0.7


def hat(open_=False):
    t = tvec(0.25 if open_ else 0.06)
    return hp(RNG.standard_normal(len(t)), 7000) * np.exp(-t / (0.07 if open_ else 0.015)) * 0.5


def tick(high=True):
    t = tvec(0.03)
    f = 3200 if high else 2400
    return np.sin(2 * np.pi * f * t) * np.exp(-t / 0.004)


def heartbeat():
    t = tvec(0.6)
    out = np.zeros_like(t)
    for off, a in ((0.0, 1.0), (0.17, 0.7)):
        tt = np.clip(t - off, 0, None)
        f = 40 + 40 * np.exp(-tt / 0.03)
        ph = 2 * np.pi * np.cumsum(f) / SR
        out += np.where(t >= off, np.sin(ph) * np.exp(-tt / 0.09) * a, 0)
    # a little mid content so phone speakers carry it
    out += lp(np.tanh(out * 3), 400) * 0.35
    return out


def impact(size=1.0):
    dur = 3.0 * size
    t = tvec(dur)
    f = 28 + 40 * np.exp(-t / 0.15)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sub = np.sin(ph) * np.exp(-t / (0.9 * size))
    boom = lp(RNG.standard_normal(len(t)), 900) * np.exp(-t / 0.35) * 0.8
    crack = hp(RNG.standard_normal(len(t)), 1500) * np.exp(-t / 0.06) * 0.5
    grit = lp(np.tanh(sub * 4), 600) * 0.4
    return np.tanh((sub * 1.3 + boom + crack + grit) * 1.2)


def riser(dur):
    t = tvec(dur)
    x = t / dur
    noise = RNG.standard_normal(len(t))
    # sweep a band-pass upward chunk by chunk
    out = np.zeros_like(t)
    chunk = int(0.04 * SR)
    for i in range(0, len(t), chunk):
        c = (i / len(t))
        lo = 200 + 5000 * c**2
        seg = bp(noise[max(0, i - 2000) : i + chunk], lo, lo * 2.2)[-min(chunk, len(t) - i):]
        out[i : i + len(seg)] = seg
    f = 150 + 1100 * x**2
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    trem = 0.6 + 0.4 * np.sin(2 * np.pi * (4 + 18 * x) * t)
    return (out * 0.9 + tone) * x**2.2 * trem


def glitch():
    t = tvec(0.5)
    sq = np.sign(np.sin(2 * np.pi * 110 * t)) * 0.3
    noise = RNG.standard_normal(len(t))
    gate = (np.floor(t * 40) % 3 != 1).astype(float)
    crushed = np.round(noise * 3) / 3
    return (bp(crushed, 400, 4000) * 0.7 + sq) * gate * np.exp(-t / 0.18)


def whoosh(dur=0.8):
    t = tvec(dur)
    x = t / dur
    env = np.sin(np.pi * x) ** 2
    return bp(RNG.standard_normal(len(t)), 500, 3500) * env * 0.6


def reverse_swell(dur):
    t = tvec(dur)
    x = t / dur
    noise = lp(RNG.standard_normal(len(t)), 6000)
    return noise * x**3 * 0.7


def pluck(m, dur=0.35):
    t = tvec(dur)
    f = hz(m)
    tone = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t))
    return tone * np.exp(-t / 0.12) * 0.5


def bass_note(m, dur):
    t = tvec(dur)
    f = hz(m)
    s = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.25 * np.sin(6 * np.pi * f * t)
    env = adsr(len(t), 0.005, 0.05) * np.exp(-t / 0.5)
    return np.tanh(s * env * 1.5) * 0.6


def roll(dur, up=True, bell_hz=2349.0):
    """Odometer-style tick roll for a counter, ending on a soft bell."""
    n = int(dur * SR) + int(0.8 * SR)
    out = np.zeros(n)
    k, t = 0, 0.0
    while t < dur:
        x = t / dur
        f = (1500 + 1800 * x) if up else (3300 - 1800 * x)
        tt = tvec(0.02)
        click = np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.003)
        i = int(t * SR)
        out[i : i + len(click)] += click * (0.5 + 0.5 * x)
        t += 1 / 26 + 0.02 * (x if up else 1 - x)
        k += 1
    tt = tvec(0.8)
    bell = (np.sin(2 * np.pi * bell_hz * tt) + 0.3 * np.sin(2 * np.pi * bell_hz * 2.01 * tt)) * np.exp(-tt / 0.25)
    i = int(dur * SR)
    out[i : i + len(bell)] += bell[: n - i] * 0.6
    return out


def chime():
    """Two-tone notification chime."""
    t = tvec(1.0)
    out = np.zeros_like(t)
    for off, f in ((0.0, 1318.5), (0.12, 1975.5)):
        tt = np.clip(t - off, 0, None)
        out += np.where(t >= off, (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt / 0.3), 0)
    return out * 0.5


def bell(f=740.0, dur=3.5):
    """Brass temple bell: inharmonic partials, a slow beat, a long ring."""
    t = tvec(dur)
    out = np.zeros_like(t)
    for ratio, amp, decay in ((0.5, 0.35, 2.4), (1.0, 1.0, 1.6), (1.19, 0.45, 1.1), (1.5, 0.35, 0.9),
                              (2.0, 0.4, 0.7), (2.52, 0.25, 0.45), (3.01, 0.18, 0.3), (4.1, 0.1, 0.18)):
        fr = f * ratio
        beat = 1 + 0.25 * np.sin(2 * np.pi * (0.9 + ratio * 0.3) * t)
        out += amp * np.sin(2 * np.pi * fr * t + 0.4 * np.sin(2 * np.pi * 3.1 * t)) * np.exp(-t / decay) * beat
    strike = hp(RNG.standard_normal(len(t)), 3000) * np.exp(-t / 0.006) * 0.4
    return (out / 2.2 + strike) * adsr(len(t), 0.002, 0.3)


def buzz():
    """Two short low 'error' buzzes."""
    t = tvec(0.5)
    sq = np.sign(np.sin(2 * np.pi * 98 * t))
    gate = ((t < 0.13) | ((t > 0.2) & (t < 0.33))).astype(float)
    return lp(sq * gate, 1800) * 0.45


def ui_click():
    t = tvec(0.03)
    return (hp(RNG.standard_normal(len(t)), 3000) * np.exp(-t / 0.002) * 0.6
            + np.sin(2 * np.pi * 1700 * t) * np.exp(-t / 0.004))


def blip(m, up=True):
    """Short pitched UI blip that glides up (install) or down (uninstall)."""
    t = tvec(0.3)
    f0 = hz(m)
    f = f0 * 2 ** (((-3 + 3 * np.minimum(t / 0.06, 1)) if up else (3 - 3 * np.minimum(t / 0.06, 1))) / 12)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.exp(-t / 0.09) * 0.55


def send_pop():
    """Outgoing message: a quick upward swoosh-pop."""
    t = tvec(0.25)
    f = 520 * 2 ** (0.9 * np.minimum(t / 0.07, 1))
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) * np.exp(-t / 0.05)
    air = bp(RNG.standard_normal(len(t)), 1500, 6000) * np.exp(-t / 0.03) * 0.25
    return (tone + air) * 0.6


def recv_pop():
    """Incoming message: two soft rising notes."""
    t = tvec(0.45)
    out = np.zeros_like(t)
    for off, f in ((0.0, 784.0), (0.07, 1174.7)):
        tt = np.clip(t - off, 0, None)
        out += np.where(t >= off, (np.sin(2 * np.pi * f * tt) + 0.2 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt / 0.08), 0)
    return out * 0.5


def typing(dur):
    """Soft, uneven keyboard taps."""
    r = np.random.default_rng(int(dur * 1000) + 5)
    out = np.zeros(int((dur + 0.1) * SR))
    t = 0.0
    while t < dur:
        tt = tvec(0.03)
        tap = (hp(r.standard_normal(len(tt)), 2000) * np.exp(-tt / 0.003) * 0.5
               + np.sin(2 * np.pi * r.uniform(500, 900) * tt) * np.exp(-tt / 0.006) * 0.4)
        i = int(t * SR)
        out[i : i + len(tap)] += tap * r.uniform(0.6, 1.0)
        t += r.uniform(0.06, 0.13)
    return out


def kaching():
    """Cash-register 'sold' bell: two mechanical clicks, then a bright ring."""
    t = tvec(1.6)
    out = np.zeros_like(t)
    for off in (0.0, 0.045):
        tt = np.clip(t - off, 0, None)
        out += np.where(t >= off, hp(RNG.standard_normal(len(t)), 2500) * np.exp(-tt / 0.006), 0) * 0.5
    tt = np.clip(t - 0.07, 0, None)
    bell = np.zeros_like(t)
    for f, a, d in ((1568.0, 1.0, 0.9), (2101.0, 0.7, 0.7), (2637.0, 0.5, 0.6), (3951.0, 0.35, 0.4), (5274.0, 0.2, 0.25)):
        bell += a * np.sin(2 * np.pi * f * tt) * np.exp(-tt / d)
    out += np.where(t >= 0.07, bell, 0) * 0.45 * (1 + 0.15 * np.sin(2 * np.pi * 6 * t))
    return out


def womp():
    """Falling low tone for a rejection."""
    t = tvec(0.7)
    f = 220 * 2 ** (-np.minimum(t / 0.5, 1))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)
    return lp(s, 1200) * adsr(len(t), 0.01, 0.2) * np.exp(-t / 0.35) * 0.6


def clank(weight=1.0, semis=0.0):
    """Barbell plates knocking: a short metallic ring, a hit and a low thud (weight scales the thud)."""
    t = tvec(0.6)
    k = 2 ** (semis / 12)
    ring = np.zeros_like(t)
    for f, a, d in ((523.0, 1.0, 0.12), (1187.0, 0.6, 0.09), (1873.0, 0.45, 0.07), (2731.0, 0.3, 0.05), (3917.0, 0.2, 0.03)):
        ring += a * np.sin(2 * np.pi * f * k * t + RNG.uniform(0, 6.28)) * np.exp(-t / d)
    hit = hp(RNG.standard_normal(len(t)), 1500) * np.exp(-t / 0.008) * 0.6
    f = 50 + 60 * np.exp(-t / 0.03)
    thud = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)
    return (ring * 0.35 + hit + thud * 0.9 * weight) * 0.7


def creak(dur=0.8):
    """Door creak: stick-slip pulses through two wooden resonances."""
    t = tvec(dur)
    r = np.random.default_rng(3)
    walk = np.cumsum(r.standard_normal(len(t)))
    walk = walk / (np.abs(walk).max() + 1e-9)
    f = 70 + 45 * np.sin(np.pi * t / dur) + 25 * walk
    pulses = np.diff(np.floor(np.cumsum(f) / SR), prepend=0.0)
    body = bp(pulses, 350, 900) * 3 + bp(pulses, 1200, 2600) * 1.5
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.7
    return np.tanh(body * env * 2) * 0.5


def alarm():
    """Two short alarm-clock beeps."""
    t = tvec(0.35)
    sq = np.sign(np.sin(2 * np.pi * 2000 * t))
    gate = ((t < 0.07) | ((t > 0.12) & (t < 0.19))).astype(float)
    return lp(sq * gate, 6000) * 0.25


def crickets(dur, seed=11, f=4400.0):
    """Night crickets: little groups of high chirps."""
    r = np.random.default_rng(seed)
    out = np.zeros(int(dur * SR) + SR)
    t = r.uniform(0, 0.5)
    while t < dur:
        for k in range(int(r.integers(2, 5))):
            tt = tvec(0.025)
            p = np.sin(2 * np.pi * f * tt) * np.sin(np.pi * tt / 0.025)
            i = int((t + k * 0.034) * SR)
            out[i : i + len(p)] += p * 0.25
        t += r.uniform(0.4, 0.85)
    return out[: int(dur * SR)]


def murmur(dur):
    """A crowd muttering: noisy formants switched on and off at syllable rate."""
    t = tvec(dur)
    r = np.random.default_rng(21)
    out = np.zeros_like(t)
    for _ in range(6):
        noise = r.standard_normal(len(t))
        f1, f2 = r.uniform(400, 800), r.uniform(1200, 2400)
        s = bp(noise, f1 * 0.8, f1 * 1.2) + bp(noise, f2 * 0.85, f2 * 1.15) * 0.6
        rate = r.uniform(4, 7)
        gates = (r.random(int(dur * rate) + 2) > 0.35).astype(float)
        env = lp(np.repeat(gates, int(SR / rate) + 1)[: len(t)], 12)
        out += s * np.clip(env, 0, 1)
    return out * adsr(len(t), 0.8, 0.3) * 0.35


def shatter():
    """Something brittle breaking: a crack and a spray of tiny bright pings."""
    t = tvec(1.2)
    r = np.random.default_rng(31)
    out = np.zeros_like(t)
    for _ in range(60):
        st = r.uniform(0, 0.35) ** 1.5
        tt = tvec(0.08)
        p = np.sin(2 * np.pi * r.uniform(2500, 7500) * tt) * np.exp(-tt / r.uniform(0.01, 0.04))
        i = int(st * SR)
        out[i : i + len(p)] += p * r.uniform(0.2, 0.6)
    crack = hp(r.standard_normal(len(t)), 2000) * np.exp(-t / 0.05)
    return (out * 0.4 + crack * 0.6) * 0.8


def footstep():
    """One muffled footfall: a soft low thud and a scuff of filtered noise."""
    t = tvec(0.14)
    scuff = bp(RNG.standard_normal(len(t)), 180, 1600) * np.exp(-t / 0.025)
    thud = np.sin(2 * np.pi * (60 + 40 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.045)
    return scuff * 0.7 + thud * 0.8


def stone(m):
    """A stone tile set down: a pitched knock with a short wooden tone and a low bump."""
    t = tvec(0.4)
    f = hz(m)
    tone = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 3.98 * t) * np.exp(-t / 0.03)) * np.exp(-t / 0.16)
    knock = lp(RNG.standard_normal(len(t)), 3500) * np.exp(-t / 0.006) * 0.5
    bump = np.sin(2 * np.pi * 85 * t) * np.exp(-t / 0.05) * 0.6
    return (tone * 0.6 + knock + bump) * 0.8


def birds(dur, seed=21):
    """Sunday-morning birdsong: short phrases of 2-5 rising or falling chirps."""
    r = np.random.default_rng(seed)
    n = int(dur * SR)
    out = np.zeros(n)
    t = r.uniform(0.2, 0.9)
    while t < dur - 0.4:
        f0 = r.uniform(2600, 4200)
        for _ in range(r.integers(2, 6)):
            d = r.uniform(0.04, 0.09)
            tt = tvec(d)
            f = f0 * (1 + r.uniform(0.15, 0.45) * tt / d) if r.random() < 0.6 else f0 * (1.35 - 0.35 * tt / d)
            c = np.sin(2 * np.pi * np.cumsum(f) / SR + 0.8 * np.sin(2 * np.pi * 55 * tt)) * np.sin(np.pi * tt / d) ** 2
            i = int(t * SR)
            out[i : i + len(c)] += c[: max(0, n - i)]
            t += d + r.uniform(0.02, 0.07)
        t += r.uniform(0.5, 1.6)
    return out * 0.3


def shimmer_grains(dur, seed=5, root=81):
    """Glitter for flying dots: tiny bell grains on a pentatonic scale, densest mid-way. Returns (offset, signal, pan)."""
    r = np.random.default_rng(seed)
    scale = [0, 3, 5, 7, 10]
    t = tvec(0.3)
    grains = []
    for _ in range(int(dur * 36)):
        f = hz(root + scale[r.integers(5)] + 12 * r.integers(0, 2))
        g = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t / 0.06) * (0.5 + 0.5 * r.random())
        grains.append((r.beta(2, 2) * dur, g, r.uniform(-0.8, 0.8)))
    return grains


def applause(dur, seed=31, rate=28.0):
    """A room clapping: many hands at random times, each a short band-passed noise burst, over a soft wash. Stereo (L, R)."""
    r = np.random.default_rng(seed)
    n = int(dur * SR)
    out = np.zeros((2, n))
    t = tvec(0.09)
    for _ in range(int(dur * rate)):
        lo = r.uniform(700, 1400)
        c = bp(r.standard_normal(len(t)), lo, lo * r.uniform(3.0, 5.0)) * np.exp(-t / r.uniform(0.008, 0.02)) * r.uniform(0.3, 1.0)
        i = int(r.uniform(0, dur - 0.1) * SR)
        p = r.uniform(-0.9, 0.9)
        out[0, i : i + len(c)] += c * np.cos((p + 1) * np.pi / 4)
        out[1, i : i + len(c)] += c * np.sin((p + 1) * np.pi / 4)
    wash = np.stack([bp(r.standard_normal(n), 900, 6000) for _ in range(2)]) * 0.06
    env = adsr(n, min(0.25, dur / 4), min(0.6, dur / 3))
    return (out + wash) * env * 0.9


def drone(dur, root=55.0):
    t = tvec(dur)
    a1 = np.sin(2 * np.pi * root * t) * 0.5
    a2 = lp(saw(root * 2, dur, harmonics=12, bright=3), 700) * 0.35
    shimmer = np.sin(2 * np.pi * root * 16 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.7 * t)) * 0.03
    env = adsr(len(t), 1.5, 0.4)
    return (a1 + a2 + shimmer) * env


# ---------- arrangement ----------

def render(cfg):
    mc = cfg["music"]
    dur = cfg["duration"]
    mix = Mix(dur)
    beat = 60.0 / mc["bpm"]
    # a video can define its own chords: {"Dm": [bass_midi, [pad_midis...]]}
    CHORDS.update({k: (v[0], v[1]) for k, v in mc.get("chords", {}).items()})

    for s in mc.get("drone", []):
        mix.add(s[0], drone(s[1] - s[0], s[2] if len(s) > 2 else 55.0), gain=0.5, send=0.25)
    for s in mc.get("bells", []):
        # [time, pitch_hz, gain]: a temple bell ringing out
        t, f, g = (list(s) + [740.0, 1.0][len(s) - 1 :]) if isinstance(s, list) else (s, 740.0, 1.0)
        mix.add(t, bell(f), gain=0.45 * g, pan=RNG.uniform(-0.3, 0.3), send=0.55)
    for t in mc.get("chimes", []):
        mix.add(t, chime(), gain=0.6, send=0.4)
    for t in mc.get("buzzes", []):
        mix.add(t, buzz(), gain=0.6, send=0.2)
    for t in mc.get("clicks", []):
        mix.add(t, ui_click(), gain=0.7, send=0.1)
    for s in mc.get("blips", []):
        mix.add(s[0], blip(s[1], up=(len(s) < 3 or s[2] == "up")), gain=0.5, pan=0.15, send=0.35)
    for t in mc.get("sends", []):
        mix.add(t, send_pop(), gain=0.5, pan=0.2, send=0.25)
    for t in mc.get("recvs", []):
        mix.add(t, recv_pop(), gain=0.55, pan=-0.2, send=0.3)
    for s in mc.get("typing", []):
        mix.add(s[0], typing(s[1] - s[0]), gain=0.3, pan=-0.25, send=0.1)
    for t in mc.get("kachings", []):
        mix.add(t, kaching(), gain=0.7, send=0.45)
    for t in mc.get("womps", []):
        mix.add(t, womp(), gain=0.75, send=0.3)
    for s in mc.get("clanks", []):
        t, g, w, st = (s, 1.0, 1.0, 0.0) if not isinstance(s, list) else (list(s) + [1.0, 1.0, 0.0][len(s) - 1 :])
        mix.add(t, clank(w, st), gain=0.6 * g, pan=0.1, send=0.3)
    for s in mc.get("creaks", []):
        mix.add(s[0], creak(s[1] if len(s) > 1 else 0.8), gain=0.7, pan=-0.15, send=0.35)
    for t in mc.get("alarms", []):
        mix.add(t, alarm(), gain=0.5, pan=0.2, send=0.25)
    for s in mc.get("crickets", []):
        for seed, f, pan in ((11, 4400.0, -0.5), (12, 4750.0, 0.5), (13, 4100.0, 0.1)):
            mix.add(s[0], crickets(s[1] - s[0], seed, f) * adsr(int((s[1] - s[0]) * SR), 0.5, 0.6), gain=0.22, pan=pan, send=0.3)
    for s in mc.get("steps", []):
        # a crowd marching in lockstep: several walkers per beat, a little loose
        t = s[0]
        while t < s[1] - 1e-6:
            for w in range(5):
                mix.add(t + RNG.uniform(-0.018, 0.018), footstep(), gain=0.22, pan=RNG.uniform(-0.7, 0.7), send=0.25)
            t += beat
    for s in mc.get("stones", []):
        mix.add(s[0], stone(s[1]), gain=0.55, pan=RNG.uniform(-0.25, 0.25), send=0.35)
    for s in mc.get("birds", []):
        for seed, pan in ((21, -0.55), (22, 0.5)):
            mix.add(s[0], birds(s[1] - s[0], seed) * adsr(int((s[1] - s[0]) * SR), 0.4, 0.6), gain=0.35, pan=pan, send=0.45)
    for s in mc.get("applause", []):
        a = applause(s[1] - s[0], seed=int(s[0] * 10) + 31)
        g = s[2] if len(s) > 2 else 1.0
        mix.add(s[0], a[0], gain=0.5 * g, pan=-0.9, send=0.3)
        mix.add(s[0], a[1], gain=0.5 * g, pan=0.9, send=0.3)
    for s in mc.get("murmurs", []):
        mix.add(s[0], murmur(s[1] - s[0]), gain=0.8, send=0.4)
    for t in mc.get("shatters", []):
        mix.add(t, shatter(), gain=0.7, send=0.5)
    for s in mc.get("shimmers", []):
        for off, g, pan in shimmer_grains(s[1] - s[0], seed=int(s[0] * 100)):
            mix.add(s[0] + off, g, gain=0.11, pan=pan, send=0.5)
    for t in mc.get("thumps", []):
        mix.add(t, lp(kick(0.8), 2500), gain=0.7, send=0.45)
    for s in mc.get("rolls", []):
        start, length, direction = s[0], s[1], (s[2] if len(s) > 2 else "up")
        mix.add(start, roll(length, up=(direction == "up")), gain=0.3, send=0.3)
    for s in mc.get("pads", []):
        start, end, chord = s[:3]
        for v, p in pad(chord, end - start + 0.6, bright=s[3] if len(s) > 3 else 5.0):
            mix.add(start, v, gain=0.55, pan=p, send=0.5, bus="music")
    for t in mc.get("heartbeats", []):
        mix.add(t, heartbeat(), gain=0.9)
    for s in mc.get("ticks", []):
        k = 0
        t = s[0]
        while t < s[1] - 1e-6:
            mix.add(t, tick(k % 2 == 0), gain=0.35, pan=0.3 if k % 2 else -0.3, send=0.2)
            t += beat / 2
            k += 1
    for t in mc.get("glitches", []):
        mix.add(t, glitch(), gain=0.5, send=0.3)
    for t in mc.get("whooshes", []):
        mix.add(t - 0.4, whoosh(), gain=0.5, send=0.4)
    for s in mc.get("risers", []):
        mix.add(s[0], riser(s[1] - s[0]), gain=0.6, send=0.3)
    for s in mc.get("swells", []):
        mix.add(s[0], reverse_swell(s[1] - s[0]), gain=0.5, send=0.2)
    for s in mc.get("impacts", []):
        t, size = (s, 1.0) if not isinstance(s, list) else s
        mix.add(t, impact(size), gain=1.0, send=0.6)
        mix.duck_at(t, depth=0.8, release=0.5)

    for s in mc.get("drums", []):
        start, end = s
        t, k = start, 0
        while t < end - 1e-6:
            mix.add(t, kick(), gain=0.95)
            mix.duck_at(t)
            if k % 2 == 1:
                mix.add(t, clap(), gain=0.55, send=0.35)
            mix.add(t + beat / 2, hat(open_=(k % 4 == 3)), gain=0.3, pan=0.35)
            mix.add(t, hat(), gain=0.15, pan=-0.35)
            t += beat
            k += 1

    for s in mc.get("bass", []):
        start, end, chord = s
        root = CHORDS[chord][0]
        t = start
        while t < end - 1e-6:
            mix.add(t, bass_note(root, beat / 2), gain=0.7, bus="music")
            t += beat / 2

    for s in mc.get("plucks", []):
        start, end, chord = s[:3]
        step = s[3] if len(s) > 3 else 0.5
        _, notes = CHORDS[chord]
        pattern = [notes[0] + 12, notes[1] + 12, notes[2] + 12, notes[-1] + 12, notes[2] + 12, notes[1] + 12]
        t, k = start, 0
        while t < end - 1e-6:
            mix.add(t, pluck(pattern[k % len(pattern)]), gain=0.35, pan=(-0.4 if k % 2 else 0.4), send=0.45, bus="music")
            t += beat * step
            k += 1

    for s in mc.get("stabs", []):
        t, chord = s
        for v, p in pad(chord, 0.9, bright=9.0, attack=0.005, release=0.5):
            mix.add(t, v * np.exp(-tvec(0.9) / 0.35), gain=1.3, pan=p, send=0.6)
        mix.add(t, kick(1.3), gain=1.0)
        mix.add(t, clap(), gain=0.6, send=0.5)
        mix.duck_at(t, depth=0.7, release=0.3)

    # sidechain the music bus, then sum
    mix.dry += mix.music * mix.duck
    mix.wet += mix.music * mix.duck * 0.35

    # silence windows (hard mutes for drama), with short fades
    for s in mc.get("mutes", []):
        i0, i1 = int(s[0] * SR), int(s[1] * SR)
        fade = int(0.03 * SR)
        g = np.ones(mix.n)
        g[i0:i1] = 0
        g[max(i0 - fade, 0) : i0] = np.linspace(1, 0, min(fade, i0))
        mix.dry *= g

    # reverb: decaying stereo noise impulse
    ir_t = tvec(2.6)
    ir = np.stack([lp(RNG.standard_normal(len(ir_t)), 5000) * np.exp(-ir_t / 0.6) for _ in range(2)])
    ir /= np.abs(ir).sum(axis=1, keepdims=True) / 6
    wet = np.stack([fftconvolve(mix.wet[c], ir[c])[: mix.n] for c in range(2)])
    out = mix.dry + wet * 0.5

    # master: gentle high-pass, soft clip, fade out
    out = np.stack([hp(out[c], 28) for c in range(2)])
    fo = mc.get("fade_out", 1.5)
    nfo = int(fo * SR)
    out[:, -nfo:] *= np.linspace(1, 0, nfo) ** 1.5
    out = np.tanh(out / np.abs(out).max() * 1.6) / np.tanh(1.6)
    return out * 0.95


def write_wav(path, stereo):
    import wave

    data = (np.clip(stereo.T, -1, 1) * 32767).astype("<i2").tobytes()
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data)


if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1]))
    write_wav(sys.argv[2], render(cfg))
    print("wrote", sys.argv[2])
