"""Renders the Training tab's cues (no samples, nothing to license): rest, done, whoosh.

The music is cut from a real track by cut_track.py; the spoken countdown
(training_voice_*.caf) is a recording made with Kling, not rendered here.
Usage: python make_music.py OUT_DIR   (needs numpy; encodes with ffmpeg)
"""
import subprocess, sys, pathlib
import numpy as np

SR, BPM, BARS = 44100, 130, 16
BEAT = 60 / BPM
N = int(round(SR * BEAT * 4 * BARS))
rng = np.random.default_rng(7)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def blank(n=N): return np.zeros((2, n))

def put(buf, at_s, snd, gain=1.0, pan=0.0):
    """Adds a mono or stereo sound at a time, wrapping round the end of the loop."""
    snd = np.atleast_2d(snd)
    if snd.shape[0] == 1: snd = np.vstack([snd * np.sqrt((1 - pan) / 2), snd * np.sqrt((1 + pan) / 2)]) * np.sqrt(2)
    i = (int(round(at_s * SR)) + np.arange(snd.shape[1])) % buf.shape[1]
    for c in range(2): np.add.at(buf[c], i, snd[c] * gain)

def spectrum(buf, shape):
    f = np.fft.rfftfreq(buf.shape[-1], 1 / SR)
    return np.fft.irfft(np.fft.rfft(buf) * shape(np.maximum(f, 1)), buf.shape[-1])
def low(buf, fc, o=4): return spectrum(buf, lambda f: 1 / np.sqrt(1 + (f / fc) ** (2 * o)))
def high(buf, fc, o=4): return spectrum(buf, lambda f: 1 / np.sqrt(1 + (fc / f) ** (2 * o)))

def sweep(buf, cutoff):
    """Low-pass whose cutoff(t) moves: overlapping blocks, circular."""
    w, h = 2048, 512
    n = buf.shape[1]; win = np.hanning(w + 1)[:-1]; out = np.zeros_like(buf); norm = np.zeros(n)
    f = np.maximum(np.fft.rfftfreq(w, 1 / SR), 1)
    for s in range(0, n, h):
        i = (s + np.arange(w)) % n
        g = 1 / np.sqrt(1 + (f / cutoff((s + w / 2) % n / SR)) ** 6)
        out[:, i] += np.fft.irfft(np.fft.rfft(buf[:, i] * win) * g, w) * win
        norm[i] += win ** 2
    return out / np.maximum(norm, 1e-6)

def room(buf, secs, mix, bright=5000, pre=0.018):
    n = buf.shape[1]; m = min(n, int(secs * 2.2 * SR)); t = np.arange(m) / SR
    ir = np.zeros((2, n)); ir[:, :m] = rng.standard_normal((2, m)) * np.exp(-6.9 * t / secs)
    ir = high(low(np.roll(ir, int(pre * SR), 1), bright, 1), 220, 2)
    ir /= np.sqrt((ir ** 2).sum(1, keepdims=True))
    return buf + mix * np.fft.irfft(np.fft.rfft(buf) * np.fft.rfft(ir), n)

# --- One-shots
def tone(f, secs, decay, fm=1.2):
    t = np.arange(int(secs * SR)) / SR
    return np.sin(2 * np.pi * f * t + fm * np.exp(-t * 22) * np.sin(4 * np.pi * f * t)) * np.exp(-t / decay) * np.minimum(1, t / .002) * np.minimum(1, (secs - t) / .02)
def shot(secs, parts, verb=(1.0, .2)):
    b = blank(int(secs * SR))
    for at, s, g in parts: put(b, at, s, g)
    return room(b, *verb)
def noise_rise(secs, up=True):
    n = int(secs * SR); t = np.arange(n) / n; x = rng.standard_normal((2, n)); c = (lambda u: 300 * 30 ** u) if up else (lambda u: 9000 * 30 ** -u)
    y = sweep(x, lambda s: c(min(1, s / secs))); return high(y, 250, 2) * ((t ** 2.2 if up else (1 - t) ** 2) * np.minimum(1, (1 - t) / .02) * np.minimum(1, t / .01))

CUES = {
    "rest": shot(1.6, [(0, tone(659, .8, .25), .36), (.14, tone(494, 1, .35), .36)], (1.4, .3)),
    "done": shot(3.2, [(i * BEAT / 2, tone(hz(m), 1.6, .5), .3) for i, m in enumerate((69, 72, 76, 81))] + [(1.5 * BEAT, tone(hz(m), 1.5, .6), .16) for m in (72, 76)], (2, .3)),
    "whoosh": shot(1.2, [(0, noise_rise(.55), .5), (.55, noise_rise(.45, False), .4)], (.8, .15)),
}

def save(path, x, peak, kbps):
    x = np.tanh(x * 1.15); x = x / np.abs(x).max() * peak
    raw = (np.clip(x.T, -1, 1) * 32767).astype("<i2").tobytes()
    lossless = path.suffix == ".wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-"]
                   + (["-c:a", "pcm_s16le"] if lossless else ["-c:a", "aac", "-b:a", f"{kbps}k"]) + [str(path)], input=raw, check=True)

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for k, x in CUES.items(): save(out / f"training_cue_{k}.wav", x, .8, 0)
