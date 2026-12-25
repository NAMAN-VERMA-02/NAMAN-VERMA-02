"""Composes night/night.mp3: a slow original piece, soft pads, plucked notes and rain. Needs numpy and ffmpeg.
The page starts each repeat every LOOP seconds, so the tail of one pass rings into the next."""
import pathlib, subprocess
import numpy as np

SR, BEAT, LOOP, TAIL = 32000, 1.0, 64, 7
n = SR * (LOOP + TAIL)
rng = np.random.default_rng(11)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
dry, wet = np.zeros((n, 2)), np.zeros((n, 2))


def put(sound, at, pan=0.0, gain=1.0, send=.5):
    i = int(at * SR)
    sound = sound[: n - i, None] * gain * np.array([1 - max(0, pan), 1 + min(0, pan)])
    dry[i:i + len(sound)] += sound
    wet[i:i + len(sound)] += sound * send


def pluck(note, length=5.0):
    """A soft string: upper partials fade first."""
    t, f = np.arange(int(length * SR)) / SR, hz(note)
    s = sum(np.sin(2 * np.pi * f * k * t * (1 + .0004 * k * k)) / k ** 1.6 * np.exp(-t * (1.0 + .9 * k)) for k in range(1, 8))
    return s * np.minimum(1, t / .006)


def pad(notes, length):
    t = np.arange(int(length * SR)) / SR
    env = np.sin(np.pi * np.clip(t / length, 0, 1)) ** .8
    return env * sum(np.sin(2 * np.pi * hz(m) * d * t + p) + .25 * np.sin(4 * np.pi * hz(m) * d * t)
                     for m in notes for d, p in ((.9985, 0), (1.0015, 1.7))) / len(notes)


chords = [(50, 57, 60, 65), (46, 53, 57, 62), (43, 50, 58, 65), (45, 52, 55, 62)] * 2
for i, c in enumerate(chords):
    put(pad(c, 10), i * 8, gain=.16, send=.6)
    put(pad((c[0] - 12,), 9), i * 8, gain=.13, send=.1)

# (beat, note): long gaps on purpose
tune = [(1, 74), (3, 77), (4.5, 76), (9, 69), (11, 70), (12.5, 74), (17, 67), (19, 70), (20.5, 69), (22, 65), (25, 64), (27.5, 69),
        (33, 81), (35, 77), (36.5, 74), (38, 76), (41, 74), (43.5, 70), (45, 69), (49, 70), (50.5, 74), (52, 67), (57, 69), (59, 64), (61, 62)]
for i, (b, m) in enumerate(tune):
    put(pluck(m), b * BEAT + rng.uniform(0, .03), pan=.35 * (-1) ** i, gain=.17 * rng.uniform(.8, 1), send=.9)
    if i % 4 == 0:
        put(pluck(m - 12), b * BEAT + .02, gain=.10, send=.7)

# room echo: a fading burst of noise
k = int(3.2 * SR)
size = 2 ** int(np.ceil(np.log2(n + k)))
tail = rng.normal(0, 1, (k, 2)) * np.exp(-np.arange(k) / SR * 2.1)[:, None]
smooth = np.fft.rfftfreq(size, 1 / SR)[:, None]
echo = np.fft.irfft(np.fft.rfft(wet, size, 0) * np.fft.rfft(tail, size, 0) / (1 + (smooth / 2600) ** 2), size, 0)[:n]
echo *= .5 * np.abs(dry).max() / np.abs(echo).max()

# rain: filtered noise that fades in and out over the overlap
spec = np.fft.rfft(rng.normal(0, 1, (n, 2)), axis=0)
f = np.fft.rfftfreq(n, 1 / SR)[:, None]
rain = np.fft.irfft(spec * (f / 500) / (1 + (f / 500) ** 2) / (1 + (f / 5000) ** 2), n, 0)
t = np.arange(n) / SR
rain *= (np.sqrt(np.clip(t / TAIL, 0, 1)) * np.sqrt(np.clip((LOOP + TAIL - t) / TAIL, 0, 1)))[:, None] * .022 / rain.std()

mix = dry + echo + rain
mix *= .7 / np.abs(mix).max()
mix[-SR // 2:] *= np.linspace(1, 0, SR // 2)[:, None]
out = pathlib.Path(__file__).with_name("night.mp3")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", "-b:a", "112k", str(out)],
               input=(mix * 32767).astype("<i2").tobytes(), check=True)
