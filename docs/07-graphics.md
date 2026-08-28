# 07 — Graphics

## Where the frame ends up

Planar assets in a planar display, which is the expected answer for a 2D
platform game and is the **sixth** disc in this set to give it. There is no
chunky buffer, no conversion pass, and no Akiko ([10-hardware.md](10-hardware.md)).

What makes it worth reading anyway is how little the CPU does. The whole
program contains **eleven absolute writes to custom-chip registers**, in six
registers:

```
$DFF002 DMACONR   x1        $DFF080 COP1LCH  x2
$DFF01C INTENAR   x1        $DFF088 COPJMP1  x2
$DFF096 DMACON    x4        $DFF09A INTENA   x1
```

Not one of them is a display register. The 68000 sets up a copper list, points
COP1LC at it, strobes COPJMP1 and lets the copper run the screen.

## The copper list

There is **one** stored copper list on the disc, a template in the **code**
hunk of each executable at file offset `0x1A60`, 5,496 bytes and 1,374
instructions in `FirePAL`, terminated properly with `FFFFFFFE`. Every colour
value and every bitplane pointer in it is **zero in the file** and written at
run time. Full disassembly:
[notes/copper-list.txt](../notes/copper-list.txt).

Finding it took two attempts and the failed one is worth recording. The two
`COP1LCH` writes are `move.l 0x26(a6),$dff080` and
`move.l (pc+0xB6C4),$dff080`; resolving the PC-relative one lands on
`hunk0+0x0FF8`, and `tools/relocs.py --at` reports that offset as **not covered
by any relocation**, holding `00000000`. That is a run-time-filled pointer
variable in the code hunk, not a stored list. The list had to be found by
scanning for a terminated instruction stream instead.

```
instruction census, FirePAL list
  COLORxx      595
  BPLCON3      404
  WAIT/SKIP    240
  BPLCON1       24
  BPLxPT        24
  BPLCON2        3
  BPL2MOD        3
  BPL1MOD        2
  BPLCON0        2
  sprite pointers and colours   the rest
```

`DIWSTRT`, `DIWSTOP`, `DDFSTRT`, `DDFSTOP`, `FMODE` and `DIWHIGH` are **not**
in the list; the 68000 writes those once through a `$dff000` base register
before starting the copper.

## `BPLCON0`, and the plane count that has to be computed

Two `BPLCON0` values, and the first of them is the trap:

```
$0611   at list offset 0x180   BPU = 8   DBLPF, COLOR, ECSENA
$4201   at list offset 0x128C  BPU = 4   COLOR, ECSENA
```

`$0611` has zeroes in bits 14-12. A scan that reads only those bits reports a
**zero-bitplane screen**. The fourth bit of the plane count is `BPU3` at bit 4,
and bit 4 of `$0611` is set:

```
BPU = ((v >> 12) & 7) | (((v >> 4) & 1) << 3)
    = 0 | 8
    = 8
```

Eight bitplanes. This is the second instance in the set of the same trap
(Banshee's `$0211` was also an eight-plane screen), and it is the reason
`tools/copperfind.py` computes the count rather than printing bits.

`$0611` also sets `DBLPF`, so those eight planes are **two four-plane
playfields** — sixteen colours of foreground over sixteen colours of
background, which is exactly the display a parallax platform game wants and is
also exactly what the modulos say (below).

`$4201` is a plain four-plane screen with no dual playfield, and it takes over
193 lines down: it is the status panel under the play area.

## The palette is 24-bit AGA, loaded entirely from the copper

`BPLCON3` takes four values and only four:

```
$1400   BANK=0  PF2OF=5  LOCT=0
$1600   BANK=0  PF2OF=5  LOCT=1
$3400   BANK=1  PF2OF=5  LOCT=0
$3600   BANK=1  PF2OF=5  LOCT=1
```

Bank 0 and bank 1 give colour registers 0-31 and 32-63. Each bank is written
twice, once with `LOCT` clear (the high nibble of each gun) and once with it
set (the low nibble), which is AGA's way of loading eight bits per gun.
`PF2OF = 5` offsets playfield 2 to colour 32, so foreground uses 0-15 and
background uses 32-47.

`LoadRGB4` is called **zero** times and `LoadRGB32` is called **zero** times.
This is the fourth zero-zero disc in the set: every colour on this disc reaches
the chips through the copper.

The palette is not merely loaded once. The 404 `BPLCON3` writes break down as

```
$1400  BANK 0, high nibbles     16
$1600  BANK 0, low nibbles       1
$3400  BANK 1, high nibbles    194
$3600  BANK 1, low nibbles     193
```

so bank 0 — the foreground playfield's colours — is set up sixteen times and
given its low nibbles exactly **once**, while bank 1 is reloaded **193 times in
full 24-bit precision**, interleaved with the per-line `WAIT`s. Playfield 2's
sixteen colours change on essentially every scanline of the 193-line play
area. That is the sky gradient and the parallax banding, done in the copper at
eight bits per gun.

`tools/copperpal.py` reconstructs the palette state at any point in the list.
The only palette baked into the file rather than zero-filled is the status
panel's, [notes/panel-palette.txt](../notes/panel-palette.txt):

```
  0 #000000    4 #504070    8 #105050   12 #204090
  1 #103080    5 #605060    9 #206050   13 #3050a0
  2 #000000    6 #706070   10 #307060   14 #5070c0
  3 #303050    7 #807080   11 #408070   15 #7090d0
 19 #f0f0f0
```

Fifteen non-black entries, and every low nibble is zero — the panel palette is
written with `LOCT` clear only, so it is a 12-bit palette sitting in 24-bit
registers. Index 19 is white and is a sprite colour, which is where the panel's
text comes from.

`BPLCON2` takes `$0024`, `$0024`, `$003F`. Bit 9, `KILLEHB`, is **clear** in
all three — which would matter at exactly six bitplanes and does not matter
here, because the screen is eight. Extra-Half-Brite is not in play on this
disc.

## Is it really AGA?

Yes, and not by the plane count alone, which an ECS Agnus could not reach but
which is the weakest of the three arguments. `BPLCON3`'s `BANK` and `PF2OF`
fields are AGA-only, and the `LOCT` low-nibble pass is AGA-only. The disc calls
itself `Fire and Ice AGA` in its own credits and `AGA 1.04` in its own version
banner, and the display backs both up.

## Geometry, derived rather than assumed

Nothing on this disc stores the geometry of a bitmap. It comes out of the
modulos in the copper list:

```
BPL1MOD  $0078 = 120
BPL2MOD  $01B8 = 440,  $0078 = 120,  $FF38 = -200
```

For four interleaved planes, `modulo = planes * bytes_per_row - display_bytes`.
With a 320-pixel lores display fetching 40 bytes per line:

```
BPL1MOD 120 = 4 * 40 - 40      ->  playfield 1 is 320 px wide, four
                                   interleaved planes, 40 bytes a row
BPL2MOD 440 = 4 * 120 - 40     ->  playfield 2 is 960 px wide, four
                                   interleaved planes, 120 bytes a row
```

So the background layer is a bitmap **three screens wide** that the copper
windows into — the parallax layer, scrolled by the 24 `BPLCON1` writes in the
list. The negative `BPL2MOD` of −200 is not explained here; see
[12-open-questions.md](12-open-questions.md).

## The tile banks

`tools/geomguess.py` recovers a bitmap's row stride from the data by scoring
every candidate on mean vertical difference — the true stride correlates
adjacent rows, any other stride shears the image.
[notes/geometry.txt](../notes/geometry.txt).

```
Sets/set1.bin   stride   8 bytes   score  28.93   28% of mean   <- sharp minimum
                stride  16 bytes   score  45.66
                stride  24 bytes   score  62.73
```

Eight bytes across four interleaved planes is two bytes per plane row: **16
pixels wide**. Sixteen rows of eight bytes is 128 bytes, and every Set file is
an exact multiple of 128:

```
set1.bin   73,728  =  576 tiles      Set5.bin   73,984  =  578 tiles
set2.bin   73,728  =  576 tiles      Set6.bin   73,728  =  576 tiles
Set3.bin   73,728  =  576 tiles      Set7.bin   84,480  =  660 tiles
Set4.bin   73,728  =  576 tiles
```

`python3 tools/tilesheet.py Set1.bin out.png` renders one. The output is
recognisable at once and confirms the derivation: `set1` is snow, ice and
icicles — and `Cores/Core1.bin` is tagged **`SN01`**. `set4` is foliage, and
`core4.bin` is tagged **`FO01`**. The four-character tags in
[09-resources.md](09-resources.md) are world names.

Every sheet begins with the same two dozen HUD and font tiles before the world
art starts, so each world file carries its own copy of the panel glyphs.

Between 74.7 % and 99.5 % of each bank is non-blank; `Set4` and `Set6` are the
two with real slack (78.3 % and 74.7 %).

`Set7`, the last world, contains the letters of **`CONGRATULATIONS`** drawn
across several tiles. The ending banner is tile art in the final world's bank.

## The sprite banks

`Graphics/*.bin` are less regular. The dominant stride is 32 bytes — 64 pixels
across four interleaved planes — and a render at that stride produces
recognisable animation frames for long stretches and shears elsewhere, so the
banks hold records of more than one width and the per-record geometry comes
from the world file's directory rather than from the bank. That is recorded as
an open question rather than guessed at.

## What is not here

No HAM, no EHB, no interlace, no super-hires, no `BPLCON4` anywhere, no
eight-plane single playfield, and no second copper template — Banshee shipped
two templates differing in five registers; this disc has one. `FMODE` and
`DIWHIGH` exist but are written once by the CPU rather than by the copper, and
`FMODE` never appears in a list.
