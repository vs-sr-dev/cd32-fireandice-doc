# 10 — Akiko, the register scans and the blitter

All scans reproduce with `python3 tools/akiko.py`, `tools/dffscan.py` and
`tools/regscan.py`; output in [notes/registers.txt](../notes/registers.txt).

## Akiko

The platform notes split this question in two, because driving the CD drive
and converting pixels are unrelated uses of the same chip. Predictions were
written before the scan; all three were negative and all three came back
negative.

| | Prior | Predicted | Measured |
|---|---|---|---|
| `$00B80000` as a pointer load | 1 of 12 (Dragonstone) | negative | **0** |
| `$00B80038` / `$00B8003C`, the C2P port | 0 of 12 | negative | **0** |
| `$C0DE0000`, the identification constant | 0 of 12 | negative | **0** |

The raw byte pattern `00 B8 00 38` does occur twice in `FirePAL` and twice in
`FireNTSC`, and both hits are worth showing because they are exactly the false
positive the notes warn about:

```
B80038   file 0x028DE1   hunk1 DATA +0x0103A1
B80038   file 0x0290B1   hunk1 DATA +0x010671
```

Both are at **odd file offsets**, so neither can be a longword operand of any
instruction, and both are inside the chip DATA hunk rather than the code hunk.
Read at the correct even alignment the surrounding words are
`f820 fc00 f800 fc00 ... bd00 3100 ba00 3a00 b800 3800 e000 e000` — runs of
`0xF8`, `0xFC`, `0xE0` and `0xF0`, which is left-aligned bitmask data. It is
planar sprite mask, not an address.

The bare three-byte pattern `00 B8 00` occurs 61 times in each executable and
110 times across the unpacked resources. None of them is a pointer load. The
count is reported for context only and means nothing, which is the whole reason
it is reported separately.

So Akiko is untouched in both roles, for the twelfth disc out of thirteen on
the pointer question and the thirteenth out of thirteen on the C2P port.

## The custom-chip base, both forms

The notes require both scans because a program can load `$dff000` either way
and either scan alone counts zero on half of them.

```
FirePAL
  lea $dff000,aN      (4?f9) : 5
  movea.l #$dff000,aN (2?7c) : 0
      hunk0+0x002FCC   lea a6
      hunk0+0x008A20   lea a6
      hunk0+0x015A02   lea a0
      hunk0+0x015E8E   lea a0
      hunk0+0x016018   lea a0
```

`FireNTSC` gives the same five at shifted addresses. This program is entirely
in the `lea` camp, which the `lea`-only scan would have got right by luck —
but the histogram is what shows there is nothing else to find:

```
raw `00 DF F0 xx` histogram, 16 hits, 7 distinct fourth bytes

00 DF F0 00  x5   the five base loads themselves
00 DF F0 02  x1   DMACONR
00 DF F0 1C  x1   INTENAR
00 DF F0 80  x2   COP1LCH
00 DF F0 88  x2   COPJMP1
00 DF F0 96  x4   DMACON
00 DF F0 9A  x1   INTENA
```

Sixteen occurrences total, of which five are the base loads, leaving **eleven
absolute custom-chip writes in the whole 92 KB program**, none of them to a
display register. Everything else goes through a base register — sixteen
registers reached that way, of which nine are Paula's
([08-audio.md](08-audio.md)) and the rest are the once-per-screen setup:
`DIWSTRT`, `DIWSTOP`, `DDFSTRT`, `DDFSTOP`, `DIWHIGH` and `FMODE`.

That `FMODE` and `DIWHIGH` are written at all, and by the CPU rather than the
copper, is the small confirmation that the display setup is AGA-aware
([07-graphics.md](07-graphics.md)).

## The blitter, and the three questions

### Is there a `BLTCON1` write, and does it carry fill bits?

Two immediate writes, and both are the same value:

```
BLTCON1  $0000  x2   DESC=0  FILL_EI=0  FILL_XOR=0  FCI=0  LINE=0  BSH=0
```

**No area fill, no descending blit, no line mode, no barrel shift on the B
channel.** The blitter on this disc only ever copies rectangles forwards.

### The minterm — and reading `USEA` before naming the operation

```
BLTCON0  $0FCA  x7   minterm $CA   USEA=1 USEB=1 USEC=1 USED=1  ASH=0
BLTCON0  $09F0  x4   minterm $F0   USEA=1 USEB=0 USEC=0 USED=1  ASH=0
BLTCON0  $0DC0  x2   minterm $C0   USEA=1 USEB=1 USEC=0 USED=1  ASH=0
BLTCON0  $FFFF  x1   minterm $FF   USEA=1 USEB=1 USEC=1 USED=1  ASH=15
```

Minterm `$CA` is `D = AB + !AC`, which is the same minterm Guardian uses for
its polygon cookie-cut. The notes' correction is that the minterm alone does
not identify the operation, and `USEA` is what separates the two cases:
Guardian runs `$CA` with **`USEA` off** and `BLTADAT` loaded once outside the
loop, which turns the A channel into a constant fill pattern. Here `USEA` is
**on** in all seven, so A is a real source being read from memory.

`$CA` with all four channels live is the **ordinary masked bob**: A is the
mask, B the source, C the destination read back, D the destination written.
This is the everyday sprite blit of every Amiga platform game, and that is the
correct and boring answer.

`$F0` (`D = A`) is a straight copy; `$C0` (`D = AB`) is a masked copy that does
not read the destination — the two other shapes the same routine set uses.

`$FFFF` appears once. As a `BLTCON0` it reads as minterm `$FF` — D set to all
ones — with a shift of 15 and every channel enabled, which is a plausible
"clear to solid" but an odd way to write one. It occurs once and is not
explained here.

### Heights and modulos

There are **no immediate `BLTSIZE` writes at all**. Every blit's width and
height is computed in registers at the call site, so the immediate scan is
empty and the geometry has to come from elsewhere — which it does, from the
bitplane modulos in the copper list ([07-graphics.md](07-graphics.md)): 40
bytes per row, four interleaved planes per playfield, 320 pixels of foreground
over 960 pixels of background.

The only immediate blitter-register writes besides the control words are three:

```
hunk0+0x008E8A   BLTCDAT  $0010
hunk0+0x012666   BLTDMOD  $0000
hunk0+0x013186   BLTDMOD  $0026
```

`BLTDMOD $0026` is 38 = 40 − 2, the modulo for writing a 16-pixel-wide object
into a 320-pixel row, which is consistent with a 16 x 16 tile blitter and with
the tile geometry derived independently in [07-graphics.md](07-graphics.md).

## Input

`lowlevel.library` is opened second of five, so the pad is read through the OS
rather than clocked by hand as Guardian does on both ports. The options panel
enumerates `Controller`, `Mouse`, `Joystick`, `Keyboard` and two `Unknown`
slots, and the keyboard map is a 34-entry table of Amiga raw key codes at file
`0x0F6C` — F1 to F10, the four cursor keys, and a scattering of number and
letter keys. `input.device` is opened once.
