#!/usr/bin/env python3
"""Synthetic room impulse responses for TP1, for the students who could not record in the room.

    python3 src/tools/room_synthetic.py <output folder>

These files are NOT measurements. They come from a textbook model of a classroom of 9 x 7 x 3 m with
a reverberation time of 0.8 s:
  - the early part is exact for an empty shoebox room: the direct sound and the reflections of first
    and second order, from the image sources (Allen and Berkley, 1979): amplitude
    beta^(number of reflections) / (4 pi distance), delay distance / c;
  - the late part is a diffuse field: many plane waves from directions drawn uniformly on the sphere,
    with Gaussian amplitudes whose energy decays by 60 dB in 0.8 s. The same plane waves reach every
    seat, each with the delay of its own direction, so two microphones 2 cm apart see correlated
    responses at low frequencies and independent ones at high frequencies, as in a real room.
The reverberant energy is set by the critical distance of the room, where it equals the direct one.
The result goes through a band-pass that stands for a small loudspeaker and a microphone, gets a
little noise, and is written like the file that Bit2Noisy saves after "Sound the room" (Lab view,
Download impulse response): 48 kHz, 16 bits, mono, peak at 0.9, from 5 ms before the direct sound to
50 ms after the decay meets the noise, at most one period of the sounding (0.68 s).

One loudspeaker, three seats (A near it, B in the middle, C far from it) and the three soundings of
TP1 at each seat: soundings 1 and 2 at the same place (only the noise differs: this room is perfectly
still), sounding 3 after the microphone moved by 2 cm along the length of the room. Files:
room_synthetic_<seat>_<sounding>.wav.
"""
import os, sys, wave
import numpy as np
from scipy import signal

FS = 48000          # sample rate, Hz
C_SOUND = 343.0     # speed of sound, m/s
ROOM = np.array([9.0, 7.0, 3.0])            # length, width, height in metres
BETA = np.array([0.85, 0.85, 0.75])         # reflection coefficients of the walls, the floor and the ceiling
RT60 = 0.8                                  # reverberation time of the late part, s
SOURCE = np.array([1.2, 3.2, 1.4])
SEATS = {
    "A": np.array([3.4, 2.9, 1.1]),
    "B": np.array([5.6, 4.6, 1.1]),
    "C": np.array([8.0, 1.6, 1.1]),
}
MOVE = np.array([0.02, 0.0, 0.0])            # how far the microphone moves before sounding 3
REF = ROOM / 2                               # the plane waves of the diffuse part are timed at the centre
N_WAVES = 120000                             # plane waves in the diffuse part
T_MAX = 0.75        # seconds of response computed
PERIOD = 32767      # samples of one period of the sounding (MLS of order 15, 0.68 s): the file is not longer
NOISE_DB = -45.0    # noise of the measurement, against the level of the reverberant tail at its start
HALF = 12           # half length of the windowed sinc that places a path between two samples


def add_paths(h, delays, amps):
    """Add the paths (delay in seconds, amplitude) to h, each one a windowed sinc at its exact delay."""
    k = np.arange(-HALF + 1, HALF + 1)
    t = delays * FS
    t0 = np.floor(t).astype(int)
    keep = (t0 - HALF >= 0) & (t0 + HALF < len(h))
    t, t0, amps = t[keep], t0[keep], amps[keep]
    for s in range(0, len(t), 20000):                    # in slices, to keep the memory small
        x = k[None, :] - (t[s:s + 20000] - t0[s:s + 20000])[:, None]
        w = 0.5 * (1 + np.cos(np.pi * x / HALF)) * (np.abs(x) < HALF)
        taps = np.sinc(x) * w * amps[s:s + 20000, None]
        idx = t0[s:s + 20000, None] + k[None, :]
        h += np.bincount(idx.ravel(), weights=taps.ravel(), minlength=len(h))[:len(h)]
    return h


def early_paths(src, mic):
    """Direct sound and image sources of first and second order: delays and amplitudes."""
    out_d, out_a = [], []
    for nx in range(-1, 2):
        for ny in range(-1, 2):
            for nz in range(-1, 2):
                for qx in (0, 1):
                    for qy in (0, 1):
                        for qz in (0, 1):
                            q = np.array([qx, qy, qz]); n = np.array([nx, ny, nz])
                            refl = np.abs(2 * n - q)              # reflections on each pair of walls
                            if refl.sum() > 2:
                                continue
                            img = (1 - 2 * q) * src + 2 * n * ROOM
                            d = np.linalg.norm(img - mic)
                            out_d.append(d / C_SOUND)
                            out_a.append(np.prod(BETA ** refl) / (4 * np.pi * d))
    return np.array(out_d), np.array(out_a)


def diffuse_field(rng):
    """The plane waves of the late part: emission times, directions and amplitudes, the same for every seat."""
    tau = RT60 / (6 * np.log(10))                       # decay constant of the energy
    t = rng.uniform(0.0, T_MAX, N_WAVES)                 # times at the centre of the room
    u = rng.standard_normal((N_WAVES, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True)
    a = rng.standard_normal(N_WAVES) * np.exp(-t / (2 * tau))
    return t, u, a


def response(mic, waves, scale):
    n = int(T_MAX * FS) + 2 * HALF + int(0.03 * FS)
    h = np.zeros(n)
    d, a = early_paths(SOURCE, mic)
    h = add_paths(h, d, a)
    t, u, amp = waves
    direct = np.linalg.norm(mic - SOURCE) / C_SOUND
    arr = t + (u @ (mic - REF)) / C_SOUND               # each plane wave reaches this seat with its own delay
    # no reverberation before the direct sound: a smooth onset over the 10 ms that follow it
    x = np.clip((arr - direct) / 0.010, 0.0, 1.0)
    on = np.where(arr > direct, np.sin(0.5 * np.pi * x) ** 2, 0.0)
    return add_paths(h, arr, scale * amp * on)


def device(h):
    """A small loudspeaker and a microphone: a band-pass from 250 Hz to 14 kHz."""
    b1, a1 = signal.butter(2, 250, "highpass", fs=FS)
    b2, a2 = signal.butter(2, 14000, "lowpass", fs=FS)
    return signal.lfilter(b2, a2, signal.lfilter(b1, a1, h))


def rt60(h):
    """Reverberation time from the Schroeder decay curve, between -5 and -25 dB (T20)."""
    e = np.cumsum(h[::-1] ** 2)[::-1]
    e_db = 10 * np.log10(e / e[0] + 1e-30)
    i1, i2 = np.argmax(e_db < -5), np.argmax(e_db < -25)
    return 60 * (i2 - i1) / FS / 20


def write_wav(path, x):
    with wave.open(path, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(FS)
        f.writeframes(np.round(np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def main(out):
    os.makedirs(out, exist_ok=True)
    rng = np.random.default_rng(2026)
    waves = diffuse_field(rng)
    # reverberant energy: equal to the direct energy at the critical distance r_c = 0.057 sqrt(V / RT60)
    r_c = 0.057 * np.sqrt(np.prod(ROOM) / RT60)
    target = (1 / (4 * np.pi * r_c)) ** 2
    probe = response(REF, waves, 1.0) - add_paths(np.zeros(int(T_MAX * FS) + 2 * HALF + int(0.03 * FS)), *early_paths(SOURCE, REF))
    scale = np.sqrt(target / np.sum(probe ** 2))
    lines = []
    for name, seat in SEATS.items():
        for sounding in (1, 2, 3):
            mic = seat + (MOVE if sounding == 3 else 0.0)
            h = device(response(mic, waves, scale))
            d = np.linalg.norm(mic - SOURCE)
            first = int(round(d / C_SOUND * FS))
            # noise of the measurement, NOISE_DB under the reverberant level just after the direct sound
            tail = h[first + int(0.02 * FS): first + int(0.04 * FS)]
            h = h + np.sqrt(np.mean(tail ** 2) * 10 ** (NOISE_DB / 10)) * rng.standard_normal(len(h))
            # cut as Bit2Noisy does: from 5 ms before the direct sound to 50 ms after the decay meets twice the noise
            start = first - int(0.005 * FS)
            x = h[start:]
            floor = np.mean(x[-int(0.05 * FS):] ** 2)
            env = np.convolve(x ** 2, np.ones(480) / 480, mode="same")
            after = np.nonzero(env[int(0.02 * FS):] < 2 * floor)[0]
            iend = int(0.02 * FS) + (after[0] if len(after) else len(x))
            x = x[:min(iend + int(0.05 * FS), PERIOD, len(x))]
            x = 0.9 * x / np.max(np.abs(x))
            path = os.path.join(out, "room_synthetic_%s_%d.wav" % (name, sounding))
            write_wav(path, x)
            drr = 10 * np.log10((1 / (4 * np.pi * d)) ** 2 / target)
            lines.append("seat %s sounding %d  %.2f m from the loudspeaker   direct-to-reverberant %+.1f dB   RT60 %.2f s   %.2f s long   %s"
                         % (name, sounding, d, drr, rt60(x), len(x) / FS, os.path.basename(path)))
    print("\n".join(lines))
    return lines


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
