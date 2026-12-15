"""Synthesize the site's demo riff (an original A minor pentatonic line) as a WAV file.

Karplus-Strong plucked strings, pure Python (no numpy). Used for the screenshots on the site
and offered as a sample to try in NoteScope.
Usage: python3 scripts/make_demo_audio.py assets/demo-riff.wav
"""
import math, random, struct, sys, wave

RATE = 22050
BPM = 100
EIGHTH = 60 / BPM / 2

# (note, eighths) — 8 bars of 4/4.
RIFF = [
    ("A2", 1), ("C3", 1), ("D3", 1), ("E3", 1), ("G3", 1), ("E3", 1), ("D3", 1), ("C3", 1),
    ("A2", 1), ("A2", 1), ("C3", 1), ("D3", 1), ("E3", 4),
    ("A3", 1), ("G3", 1), ("E3", 1), ("D3", 1), ("C3", 1), ("D3", 1), ("E3", 1), ("G3", 1),
    ("A3", 2), ("G3", 1), ("E3", 1), ("A3", 4),
    ("A2", 1), ("C3", 1), ("D3", 1), ("E3", 1), ("G3", 1), ("E3", 1), ("D3", 1), ("C3", 1),
    ("D3", 1), ("D3", 1), ("C3", 1), ("A2", 1), ("C3", 2), ("D3", 2),
    ("E3", 2), ("G3", 2), ("A3", 2), ("G3", 1), ("E3", 1),
    ("A2", 8),
]
NAMES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def midi(name):
    return 12 * (int(name[-1]) + 1) + NAMES[name[0]] + (1 if "#" in name else 0)


def pluck(freq, seconds, amp):
    n = int(RATE / freq)
    buf = [random.uniform(-1, 1) for _ in range(n)]
    out = []
    for i in range(int(seconds * RATE)):
        s = buf[i % n]
        nxt = buf[(i + 1) % n]
        buf[i % n] = 0.996 * 0.5 * (s + nxt)
        out.append(s * amp)
    return out


def main(path):
    random.seed(5)
    total = sum(e for _, e in RIFF) * EIGHTH + 2.0
    mix = [0.0] * int(total * RATE)
    t = 0.5
    for name, eighths in RIFF:
        f = 440 * 2 ** ((midi(name) - 69) / 12)
        dur = eighths * EIGHTH
        tone = pluck(f, dur + 0.25, 0.5)
        start = int(t * RATE)
        for i, v in enumerate(tone):
            # Damp the string when the next note starts (a player lifting the finger).
            if i > dur * RATE:
                v *= max(0.0, 1 - (i - dur * RATE) / (0.25 * RATE))
            if start + i < len(mix):
                mix[start + i] += v
        t += dur
    peak = max(abs(v) for v in mix) or 1
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(32000 * 0.8 * v / peak)) for v in mix))
    print(f"Wrote {path} ({total:.1f} s)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "assets/demo-riff.wav")
