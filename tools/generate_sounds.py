"""Generate simple WAV sound effects for the slot machine game using only stdlib."""

import math
import os
import random
import struct
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "static" / "sounds"
SAMPLE_RATE = 44100


def write_wav(path, samples):
    """Write mono 16-bit PCM WAV."""
    os.makedirs(OUT, exist_ok=True)
    max_val = max(abs(s) for s in samples) or 1.0
    normalized = [int(s / max_val * 32000) for s in samples]
    with wave.open(str(path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(struct.pack(f"<{len(normalized)}h", *normalized))


def adsr(duration, attack=0.005, decay=0.02, sustain=0.6, release=0.08):
    """ADSR envelope for a given duration in seconds."""
    total = int(duration * SAMPLE_RATE)
    a = int(attack * SAMPLE_RATE)
    d = int(decay * SAMPLE_RATE)
    r = int(release * SAMPLE_RATE)
    s_len = max(0, total - a - d - r)
    env = []
    for i in range(a):
        env.append(i / a)
    for i in range(d):
        env.append(1.0 - (1.0 - sustain) * (i / d))
    for _ in range(s_len):
        env.append(sustain)
    for i in range(r):
        env.append(sustain * (1.0 - i / r))
    while len(env) < total:
        env.append(0)
    return env[:total]


def sine(freq, duration):
    """Generate sine wave samples for a given frequency and duration."""
    total = int(duration * SAMPLE_RATE)
    return [math.sin(2 * math.pi * freq * i / SAMPLE_RATE) for i in range(total)]


def noise(duration):
    """White noise samples."""
    total = int(duration * SAMPLE_RATE)
    return [random.uniform(-1, 1) for _ in range(total)]


def mix(*tracks):
    """Mix multiple sample lists together."""
    length = max(len(t) for t in tracks)
    result = [0.0] * length
    for t in tracks:
        for i in range(len(t)):
            result[i] += t[i]
    return result


def silence(duration):
    total = int(duration * SAMPLE_RATE)
    return [0.0] * total


def apply_envelope(samples, env):
    return [s * env[min(i, len(env) - 1)] for i, s in enumerate(samples)]


def tick_sound():
    """Short tick for each light step during spin."""
    s = sine(1800, 0.04)
    env = adsr(0.04, attack=0.001, decay=0.01, sustain=0.3, release=0.029)
    return apply_envelope(s, env)


def stop_sound():
    """Slightly heavier click when light stops."""
    low = sine(600, 0.08)
    high = sine(1200, 0.06)
    env_low = adsr(0.08, attack=0.002, decay=0.03, sustain=0.4, release=0.048)
    env_high = adsr(0.06, attack=0.001, decay=0.02, sustain=0.3, release=0.039)
    return mix(apply_envelope(low, env_low), apply_envelope(high, env_high))


def score_ding():
    """Pleasant ding when score updates."""
    s1 = sine(880, 0.35)
    s2 = sine(1320, 0.3)
    env1 = adsr(0.35, attack=0.01, decay=0.08, sustain=0.3, release=0.2)
    env2 = adsr(0.3, attack=0.01, decay=0.06, sustain=0.3, release=0.2)
    return mix(
        apply_envelope(s1, env1),
        apply_envelope(s2, env2),
    )


def spotlight_sound():
    """Dramatic sound when spotlight triggers / JP flashes."""
    # Rising tone with harmonics
    total = int(0.8 * SAMPLE_RATE)
    samples = []
    for i in range(total):
        t = i / SAMPLE_RATE
        freq = 300 + t * 1200  # sweep from 300Hz to 1500Hz
        val = math.sin(2 * math.pi * freq * t)
        val += 0.5 * math.sin(2 * math.pi * freq * 1.5 * t)
        val += 0.25 * math.sin(2 * math.pi * freq * 2.0 * t)
        samples.append(val * 0.5)
    env = adsr(0.8, attack=0.02, decay=0.1, sustain=0.6, release=0.3)
    return apply_envelope(samples, env)


def win_jingle():
    """Short ascending victory melody."""
    notes = [523, 659, 784, 1047]  # C5, E5, G5, C6
    dur = 0.15
    result = []
    for note in notes:
        s = sine(note, dur * 1.2)
        env = adsr(dur * 1.2, attack=0.01, decay=0.05, sustain=0.5, release=0.1)
        result.extend(apply_envelope(s, env))
    return result


def chant_sound():
    """Mystical/sparkly sound for chant lights effect."""
    total = int(3.0 * SAMPLE_RATE)
    samples = []
    for i in range(total):
        t = i / SAMPLE_RATE
        # Wobbling high tones
        freq = 2000 + 400 * math.sin(2 * math.pi * 6 * t)
        val = math.sin(2 * math.pi * freq * t) * 0.4
        val += math.sin(2 * math.pi * 1200 * t) * 0.3 * (1.0 - t / 3.0)
        samples.append(val)
    env = adsr(3.0, attack=0.3, decay=0.2, sustain=0.7, release=1.5)
    return apply_envelope(samples, env)


def kitten_transform_sound():
    """Magical transform sound for kitten feature."""
    total = int(3.5 * SAMPLE_RATE)
    samples = []
    for i in range(total):
        t = i / SAMPLE_RATE
        # Bell-like shimmer
        freq = 1500 - t * 200
        val = math.sin(2 * math.pi * freq * t) * 0.3
        val += math.sin(2 * math.pi * (freq + 80) * t) * 0.2 * (0.5 + 0.5 * math.sin(2 * math.pi * 8 * t))
        val += math.sin(2 * math.pi * 2400 * t) * 0.15 * math.exp(-t * 2)
        samples.append(val)
    env = adsr(3.5, attack=0.3, decay=0.3, sustain=0.6, release=1.2)
    return apply_envelope(samples, env)


def feature_start_sound():
    """Grand opening for middle feature activation."""
    # Dramatic low hit + chime
    low = sine(180, 0.5)
    low_env = adsr(0.5, attack=0.01, decay=0.1, sustain=0.5, release=0.3)
    return apply_envelope(low, low_env)


def train_sound():
    """Train whistle / chugging for train feature."""
    total = int(2.0 * SAMPLE_RATE)
    samples = []
    for i in range(total):
        t = i / SAMPLE_RATE
        # Alternating chug rhythm
        cycle = t % 0.25
        chug = 1.0 if cycle < 0.06 else 0.05
        val = math.sin(2 * math.pi * 400 * t) * chug * 0.5
        val += math.sin(2 * math.pi * 800 * t) * chug * 0.3
        # Whistle overlay
        whistle = 0.3 * math.sin(2 * math.pi * 1200 * t) * (0.5 + 0.5 * math.sin(2 * math.pi * 3 * t))
        val += whistle * 0.15
        samples.append(val)
    env = adsr(2.0, attack=0.05, decay=0.1, sustain=0.7, release=0.5)
    return apply_envelope(samples, env)


def bet_click():
    """Coin/bet click sound."""
    high = sine(4000, 0.05)
    env = adsr(0.05, attack=0.001, decay=0.01, sustain=0.2, release=0.039)
    return apply_envelope(high, env)


def button_press():
    """Clean button press."""
    mid = sine(1000, 0.06)
    env = adsr(0.06, attack=0.001, decay=0.015, sustain=0.3, release=0.044)
    return apply_envelope(mid, env)


def main():
    sounds = {
        "tick": tick_sound(),
        "stop": stop_sound(),
        "score": score_ding(),
        "spotlight": spotlight_sound(),
        "win": win_jingle(),
        "chant": chant_sound(),
        "kitten": kitten_transform_sound(),
        "feature": feature_start_sound(),
        "train": train_sound(),
        "bet": bet_click(),
        "button": button_press(),
    }

    for name, samples in sounds.items():
        path = OUT / f"{name}.wav"
        write_wav(path, samples)
        print(f"  {path}")


if __name__ == "__main__":
    main()
