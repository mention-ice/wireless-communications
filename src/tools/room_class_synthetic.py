#!/usr/bin/env python3
"""Synthetic recordings of a whole class for TP4, for a class without its own TP1 recordings.

    python3 src/tools/room_class_synthetic.py <output folder>

These files are NOT measurements. They use the model of room_synthetic.py (TP1): the same classroom of
9 x 7 x 3 m with a reverberation time of 0.8 s, the same loudspeaker, the same cut and noise as the files
that Bit2Noisy saves. Only the seats change: 30 seats in 5 rows of 6, rows counted from the front and
seats from the left as you face the board, and one sounding per seat (sounding 1, the one TP4 uses).
Files: room_synthetic_r<row>s<seat>_1.wav, like room_r<row>s<seat>_1.wav of the class.
"""
import os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from room_synthetic import (FS, C_SOUND, ROOM, SOURCE, REF, T_MAX, HALF, PERIOD, NOISE_DB,
                            add_paths, early_paths, diffuse_field, response, device, rt60, write_wav)

ROWS_X = [2.6, 4.0, 5.4, 6.8, 8.2]                 # distance of each row from the board, in metres
SEATS_Y = [0.8, 1.88, 2.96, 4.04, 5.12, 6.2]       # position of each seat across the room, from the left
HEIGHT = 1.1                                       # the phone or the laptop lies on the table


def main(out):
    os.makedirs(out, exist_ok=True)
    rng = np.random.default_rng(2027)
    waves = diffuse_field(rng)
    n = int(T_MAX * FS) + 2 * HALF + int(0.03 * FS)
    r_c = 0.057 * np.sqrt(np.prod(ROOM) / 0.8)
    target = (1 / (4 * np.pi * r_c)) ** 2
    probe = response(REF, waves, 1.0) - add_paths(np.zeros(n), *early_paths(SOURCE, REF))
    scale = np.sqrt(target / np.sum(probe ** 2))
    lines = []
    for r, x in enumerate(ROWS_X, start=1):
        for s, y in enumerate(SEATS_Y, start=1):
            mic = np.array([x, y, HEIGHT])
            h = device(response(mic, waves, scale))
            d = np.linalg.norm(mic - SOURCE)
            first = int(round(d / C_SOUND * FS))
            tail = h[first + int(0.02 * FS): first + int(0.04 * FS)]
            h = h + np.sqrt(np.mean(tail ** 2) * 10 ** (NOISE_DB / 10)) * rng.standard_normal(len(h))
            start = first - int(0.005 * FS)
            xs = h[start:]
            floor = np.mean(xs[-int(0.05 * FS):] ** 2)
            env = np.convolve(xs ** 2, np.ones(480) / 480, mode="same")
            after = np.nonzero(env[int(0.02 * FS):] < 2 * floor)[0]
            iend = int(0.02 * FS) + (after[0] if len(after) else len(xs))
            xs = xs[:min(iend + int(0.05 * FS), PERIOD, len(xs))]
            xs = 0.9 * xs / np.max(np.abs(xs))
            path = os.path.join(out, "room_synthetic_r%ds%d_1.wav" % (r, s))
            write_wav(path, xs)
            lines.append("row %d seat %d  %.2f m from the loudspeaker   RT60 %.2f s   %.2f s long   %s"
                         % (r, s, d, rt60(xs), len(xs) / FS, os.path.basename(path)))
    print("\n".join(lines))
    return lines


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
