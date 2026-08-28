#!/usr/bin/env python3
"""Render a `Sets/*.bin` tile bank as a PNG contact sheet.

Geometry is derived, not assumed -- see `tools/geomguess.py` and
`docs/07-graphics.md`: the row stride that minimises vertical difference is
8 bytes, the copper runs four interleaved bitplanes per playfield, and every
Set file is an exact multiple of 128 bytes, which makes each record a
16 x 16 pixel tile of four interleaved planes (16 rows x 8 bytes).

No palette is stored with the tiles -- on this disc the palette reaches the
chips only through the copper, and the copper's game palette is zero-filled
in the file and written at run time from the resources.  The sheet is
therefore rendered with an explicit index ramp unless `--pal` is given, and
the figure is a map of the *indices*, not of the shipped colours.

    python3 tools/tilesheet.py Set1.bin out.png [--cols 24]
"""
import sys, argparse
from PIL import Image

TILE_BYTES = 128
TW = TH = 16
PLANES = 4
BPR = 2                      # bytes per plane row


def tile_pixels(rec):
    px = [[0] * TW for _ in range(TH)]
    for y in range(TH):
        base = y * BPR * PLANES
        for p in range(PLANES):
            row = rec[base + p * BPR: base + (p + 1) * BPR]
            for xb in range(BPR):
                b = row[xb]
                for bit in range(8):
                    if b & (0x80 >> bit):
                        px[y][xb * 8 + bit] |= 1 << p
    return px


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("out")
    ap.add_argument("--cols", type=int, default=24)
    a = ap.parse_args()
    d = open(a.file, 'rb').read()
    n = len(d) // TILE_BYTES
    cols = a.cols
    rows = (n + cols - 1) // cols
    img = Image.new('P', (cols * TW, rows * TH))
    ramp = []
    for i in range(16):
        v = i * 17
        ramp += [v, v, v]
    img.putpalette(ramp + [0] * (768 - len(ramp)))
    pix = img.load()
    used = 0
    for t in range(n):
        rec = d[t * TILE_BYTES:(t + 1) * TILE_BYTES]
        if any(rec):
            used += 1
        px = tile_pixels(rec)
        ox, oy = (t % cols) * TW, (t // cols) * TH
        for y in range(TH):
            for x in range(TW):
                pix[ox + x, oy + y] = px[y][x]
    img.save(a.out)
    print("%s: %d tiles (%d non-blank, %.1f %%), sheet %dx%d -> %s"
          % (a.file, n, used, 100.0 * used / n, cols * TW, rows * TH, a.out))


main()
