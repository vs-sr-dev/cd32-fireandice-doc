# 00 — Overview

`Fire & Ice: The Daring Adventures of Cool Coyote`, Amiga CD32, 1994.
Twenty-three tracks: one MODE1/2048 data track of **1,357 sectors** and
**twenty-two Red Book audio tracks** totalling 50 minutes 33 seconds.

Everything below is measured from the disc. Where a claim could not be
settled from the disc it is in [12-open-questions.md](12-open-questions.md)
with the measurement that failed to settle it.

## What the disc says about itself

| Field | Value |
|---|---|
| PVD system identifier | `CDTV` (space-padded) |
| Volume identifier | `Fire` (NUL-padded) |
| Publisher | `Renegade` |
| Application identifier | `Fire&Ice CD32` |
| Data preparer | `D J Pocock - ISOCD 1.04 by Pantaray, Inc. USA -` |
| PVD creation date | 1994-03-16 18:24:51 |
| Declared volume | 1,270 sectors (2.60 MB) |
| Version banner inside the game | **`AGA 1.04`** |
| Studio, from the game's own credits | **Graftgold** — `(c) Graftgold 1990,94` |
| Engine, from the game's own credits | **`68000 Game System`** |

The studio is not named in any ISO 9660 field. It is named inside the
executable, in text that is XOR-obfuscated with the constant `0x1b`
([06-text-and-credits.md](06-text-and-credits.md)).

## The shape of the disc

29 files in 8 directories. Two of the directories, `/Initial` and `/Misc`,
are **empty**. The game is two whole executables — `FirePAL` and `FireNTSC`,
one per video standard, selected by a 3 KB boot utility — plus 21 resource
files packed with **PowerPacker 2.0**.

| Measure | Bytes |
|---|---:|
| On disc (all 29 files) | **2,035,183** (1.94 MB) |
| Resident after unpacking | **2,906,735** (2.77 MB) |
| Actually used (last non-zero byte per buffer) | **2,898,523** (2.76 MB) |
| Buffer slack | 8,212 — **0.3 %** |

0.3 % slack is the tightest measured in this set (Banshee 3.9 %,
Dragonstone 9.1 %). The game occupies **0.41 % of a 74-minute CD**; the music occupies **68.3 %**,
and the disc runs 50:51 in all.

## Headline results

* The **preparer/trailing-run correlation is now three for three.** The
  preparer is `D J Pocock` and the trailing unclaimed run is **232 sectors**,
  not 32. Written as a prediction before the volume was parsed
  ([01-disc-image.md](01-disc-image.md)).
* **A seventh cruncher: PowerPacker 2.0.** Twenty-one files, all decoding to
  their declared length, plus **29 further PP20 streams nested inside already
  unpacked files** ([04-compression.md](04-compression.md)).
* **Entropy misses all 29.** Neither whole-file nor 8 KB windowed entropy puts
  a single one of them above 7.5 bits/byte. What found them was a magic scan
  at every offset validated by an actual decrunch.
* **`c/SetPatch` 40.14 is byte-identical to Dragonstone's and Banshee's** — a
  third disc, from a different studio and a different label, which retires the
  "same-label pair" reading of that hash.
* **Akiko is untouched**, in both of its roles, as predicted
  ([10-hardware.md](10-hardware.md)).
* The display is **eight bitplanes in dual playfield** with a 24-bit AGA
  palette reloaded per scanline. `BPLCON0` is `$0611`, whose plane count is in
  bit 4; a scan that reads bits 14-12 calls it zero
  ([07-graphics.md](07-graphics.md)).
* The disc still carries a **floppy disk-swap prompt** and a **manual
  copy-protection prompt** ([11-leftovers.md](11-leftovers.md)).
* The default top high score is **68000 points by `AEB`**.

## Documents

| | |
|---|---|
| [01-disc-image.md](01-disc-image.md) | PVD, sector map, the 232-sector run, audio tracks |
| [02-filesystem.md](02-filesystem.md) | Files, timestamps, two empty directories |
| [03-boot-chain.md](03-boot-chain.md) | Boot script, `AskBoot`, `SetPatch`, `IconX`, the icon |
| [04-compression.md](04-compression.md) | PowerPacker 2.0, nesting, the entropy result |
| [05-executables.md](05-executables.md) | Hunk layout, the offset convention, PAL vs NTSC |
| [06-text-and-credits.md](06-text-and-credits.md) | The XOR `0x1b` string table, credits, version |
| [07-graphics.md](07-graphics.md) | Copper list, AGA palette, tile geometry |
| [08-audio.md](08-audio.md) | The in-house replayer and the Red Book path |
| [09-resources.md](09-resources.md) | `Cores`, `Graphics`, `Sets` — formats and slots |
| [10-hardware.md](10-hardware.md) | Akiko, register scans, the blitter |
| [11-leftovers.md](11-leftovers.md) | What shipped that should not have |
| [12-open-questions.md](12-open-questions.md) | What is not settled, with the measurement |
