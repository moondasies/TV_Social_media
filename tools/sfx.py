#!/usr/bin/env python3
"""Synthesised, copyright-free SFX (numpy). Run directly to (re)write assets/sfx/*.wav.

All sounds are generated from maths here, so TradeVed owns them outright.
"""
import wave
from pathlib import Path

import numpy as np

SR = 44100
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "sfx"


def _env(n, attack=0.002, decay=8.0):
    t = np.arange(n) / SR
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * np.exp(-decay * t)


def tick(dur=0.05):
    n = int(SR * dur)
    t = np.arange(n) / SR
    s = 0.6 * np.sin(2 * np.pi * 2400 * t) + 0.3 * np.sin(2 * np.pi * 4100 * t)
    return (s * _env(n, 0.0005, 90)).astype(np.float32) * 0.5


def whoosh(dur=0.45, seed=1):
    n = int(SR * dur)
    rng = np.random.default_rng(seed)
    noise = rng.standard_normal(n)
    out = np.zeros(n)
    y = 0.0
    for i in range(n):  # one-pole low-pass with rising cutoff = sweep
        f = 0.02 + 0.35 * (i / n) ** 2
        y += f * (noise[i] - y)
        out[i] = y
    env = np.sin(np.pi * np.arange(n) / n) ** 1.5
    out = out * env
    return (out / (np.abs(out).max() + 1e-9) * 0.7).astype(np.float32)


def boom(dur=1.2, seed=2):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = 38 + 70 * np.exp(-t * 9)          # pitch drop
    phase = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(phase) * np.exp(-t * 3.2)
    rng = np.random.default_rng(seed)
    click = rng.standard_normal(n) * np.exp(-t * 60) * 0.35
    s = np.tanh((body + click) * 2.2)
    return (s / np.abs(s).max() * 0.9).astype(np.float32)


def riser(dur=1.0, seed=3):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = 200 + 1400 * (t / dur) ** 2
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    rng = np.random.default_rng(seed)
    s += rng.standard_normal(n) * 0.08 * (t / dur)
    s *= (t / dur) ** 1.5
    return s.astype(np.float32)


def pop(dur=0.12):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = 900 * np.exp(-t * 30) + 180
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 35)
    return (s * 0.6).astype(np.float32)


SOUNDS = {"tick": tick, "whoosh": whoosh, "boom": boom, "riser": riser, "pop": pop}


def write_wav(path, samples):
    samples = np.clip(samples, -1, 1)
    pcm = (samples * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def mix(events, duration, path):
    """events: list of (time_s, sound_name, gain). Writes a mono WAV of `duration` seconds."""
    track = np.zeros(int(SR * duration) + SR, dtype=np.float32)
    cache = {}
    for t0, name, gain in events:
        if name not in cache:
            cache[name] = SOUNDS[name]()
        s = cache[name] * gain
        i = int(t0 * SR)
        track[i:i + len(s)] += s[: max(0, len(track) - i)]
    track = track[: int(SR * duration)]
    peak = np.abs(track).max()
    if peak > 0.95:
        track *= 0.95 / peak
    write_wav(path, track)
    return path


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in SOUNDS.items():
        write_wav(OUT / f"{name}.wav", fn())
        print(OUT / f"{name}.wav")
