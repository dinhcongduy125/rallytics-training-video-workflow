"""Cuts the Training tab's music from a real track: three layers of one 16-bar loop, the
same length to the sample, so the app plays them together and only moves their volumes.

  calm    the loop muffled, as from the next room    rests, the intro
  groove  the loop as it is                          the whole set
  lift    only its top (hats, claps, lead)           added in the last 15 s of a set

All three come from the same audio, filtered without phase shift, so mixing them only changes
the tone: nothing clashes, nothing drifts.

Track: "Dance the Night Away II" by JMHBM (Johnathon M. Horner, Beat Mekanik), 128 BPM,
CC BY 4.0, https://freemusicarchive.org/music/beat-mekanik/single/dance-the-night-away-ii/
The licence asks for credit and a note that it was changed: the Training tab shows both.

Usage: python cut_track.py TRACK.mp3 OUT_DIR   (needs numpy and ffmpeg)
"""
import subprocess, sys, pathlib
import numpy as np

SR = 44100
BPM = 128.015          # measured from the kick drum over the whole track
FIRST_BEAT = 0.0806    # seconds
DROP_BEAT = 266        # the second drop (about 2:05): 16 bars at full energy, from a downbeat
BARS = 16
SEAM = 0.03            # seconds over which the music after the loop fades into its start


def read(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "s16le", "-ar", str(SR), "-ac", "2", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, "<i2").reshape(-1, 2).T.astype(np.float64) / 32768


def shape(buf, gain):
    f = np.maximum(np.fft.rfftfreq(buf.shape[-1], 1 / SR), 1)
    return np.fft.irfft(np.fft.rfft(buf) * gain(f), buf.shape[-1])


def save(path, x):
    raw = (np.clip(x.T, -1, 1) * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", str(path)],
                   input=raw, check=True)


if __name__ == "__main__":
    track, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    a = read(track)
    beat = 60 / BPM
    n = int(round(BARS * 4 * beat * SR))
    s = int(round((FIRST_BEAT + DROP_BEAT * beat) * SR))
    loop = a[:, s:s + n].copy()
    k = int(SEAM * SR)
    fade = np.linspace(0, 1, k)
    loop[:, :k] = loop[:, :k] * fade + a[:, s + n:s + n + k] * (1 - fade)
    layers = {
        "calm": shape(loop, lambda f: 1 / np.sqrt(1 + (f / 550) ** 4)) * 1.35,
        "groove": loop,
        "lift": shape(loop, lambda f: 1 / np.sqrt(1 + (2200 / f) ** 4)) * 1.1,
    }
    for name, x in layers.items():
        assert np.abs(x).max() < 0.99, f"{name} would clip"
        save(out / f"training_music_{name}.wav", x)
    print("loop", n, "frames", n / SR, "s")
