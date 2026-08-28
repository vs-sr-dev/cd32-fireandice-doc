# 09 — The resource files

Twenty-one files in three directories, seven of each, one set per world.

```
Cores/    Core1.bin .. core7.bin    world data, code-side records
Graphics/ Graphic1.bin .. 7.bin     sprite and animation banks
Sets/     set1.bin .. Set7.bin      16 x 16 tile banks
```

The game names them from a table at `FirePAL` file `0x14C2`, twenty-one
records of 26 bytes, in the order `Core1.BIN`, `Graphic1.BIN`, `Set1.BIN`,
`Core2.BIN`, `Graphic2.BIN`, `Set2.BIN` and so on — grouped by world, not by
kind. The three directory prefixes follow at `0x16DA`:

```
Fire:Cores/
Fire:Graphics/
Fire:Sets/
```

All three are absolute paths through the volume name, not `cd0:` and not
relative ([01-disc-image.md](01-disc-image.md) on why that matters).

Files are read with `dos.library` `Open`/`Read`/`Close`, not with `CD_READXL`.

## The world tags

Each unpacked `Cores/*.bin` begins with four characters:

```
Core1.bin   SN01      Graphic1/set1 render as snow, ice and icicles
core2.bin   CA01      set2 renders as layered cliff strata
core3.bin   SE01      set3 renders as cobbles and boulders
core4.bin   FO01      Graphic4/set4 render as foliage and trees
core5.bin   IN01      set5 renders as brick walls and columns
core6.bin   RO01      set6 renders sparse and dark, with columns
core7.bin   HO01      holds the credits roll and "Final conflict."
```

Two of the seven are confirmed against the rendered tile banks — `SN` is snow
and `FO` is foliage ([07-graphics.md](07-graphics.md)). The other five are not
expanded anywhere on the disc and are left as measured. The `01` suffix is the
same on all seven and reads as a format or revision number; nothing on the disc
carries `02`.

## The `Cores` directory format

After the four-character tag, a table of big-endian longword offsets into the
same file. The table's length is not stored — it ends where the first resource
begins. All seven files give the same answer:

```
python3 tools/coredir.py _work/unpacked/Cores/*.bin
```

**Seventy slots, in every one of the seven worlds.** That is a fixed record
layout, and it makes the seven files directly comparable slot by slot.
[notes/core-directory.txt](../notes/core-directory.txt).

```
slot occupancy, `#` = filled, `.` = zero

slot  SN01 CA01 SE01 FO01 IN01 RO01 HO01
   0    .    .    .    .    .    .    .     never used, any world
   6    .    .    .    .    .    .    .     never used, any world
  17    #    #    #    #    #    .    #     RO01 alone is empty
  18    #    #    #    #    #    .    #
  19    #    #    #    #    #    .    #
  20    #    #    #    #    #    .    #
  28    #    #    #    #    #    #    .     HO01 alone is empty
  33    .    #    #    #    #    #    #     SN01 alone is empty
  34    .    #    #    #    #    #    #
  41    #    #    #    #    .    #    #     IN01 alone is empty
  42    .    .    .    .    #    .    .  }
  43    .    .    .    .    #    .    .  }
  44    .    .    .    .    #    .    .  }  nine slots that only
  46    .    .    .    .    #    .    .  }  IN01 uses at all
  47    .    .    .    .    #    .    .  }
  48    .    .    .    .    #    .    .  }
  49    .    .    .    .    #    .    .  }
  50    .    .    .    .    #    .    .  }
  52    .    .    .    .    #    .    .  }
  45    .    .    .    .    .    .    .     never used, any world
  51    .    .    .    .    .    .    .     never used, any world
  53    .    .    .    .    .    .    .     never used, any world
  60    #    .    #    .    .    .    #     three of seven
  62    .    .    .    .    .    .    .     never used, any world
  63    .    .    .    .    .    .    .     never used, any world
  64    .    .    .    .    .    .    .     never used, any world
  65    .    .    .    .    .    .    .     never used, any world
  68    .    .    #    .    .    .    .     SE01 alone uses it
```

Every other slot is filled in all seven.

**Nine slots are zero in all seven worlds** — 0, 6, 45, 51, 53, 62, 63, 64, 65.
The engine reserves record numbers no shipped world uses. Slot 0 may be
structural (the tag occupies the space a record-0 offset would address), but
the other eight are not adjacent to anything and are not at the end of the
table; they are holes inside a fixed layout.

The mirror image is world 5, `IN01`, which alone fills nine slots (42-44,
46-50, 52) that nothing else touches, and which is the smallest world file on
the disc (80,100 bytes unpacked against 299,288 for `HO01`). One world uses a
block of records that six do not.

## Duplicate offsets

Several slots in each world point at the same offset, which means one record
serving several slots — or several slots pointed at a stub because they have
nothing of their own.

```
SN01   slots 35..41   (7 slots)   all -> 0x019158
CA01   slots 35..41   (7 slots)   all -> 0x016FAC
SE01   slots 25..41  (17 slots)   all -> 0x01786E
FO01   slots 30..41  (12 slots)   all -> 0x01A532
FO01   slots 56..58   (3 slots)   all -> 0x01A5A6
IN01   none
RO01   slots 21..41  (21 slots)   all -> 0x013CE2
RO01   slots 55..58   (4 slots)   all -> 0x013D5C
HO01   slots 39..41   (3 slots)   all -> 0x0479B0
HO01   slots 55..58   (4 slots)   all -> 0x047A24
```

Every run ends at slot 41, and the run length varies from 3 to 21. `IN01` is
the only world with no duplicate runs at all — and it is also the only world
that fills 42-52. Whatever occupies slots 21-52 is a per-world list that most
worlds populate partly and fill out with one shared record, that world 5
populates fully, and that world 6 populates hardly at all.

None of this is named on the disc, so what those records *are* is left open;
see [12-open-questions.md](12-open-questions.md).

## Nesting

Between two and five of the records inside each unpacked `Cores/*.bin` are
themselves PowerPacker streams — twenty-seven of them, decompressing to
decimal-round sizes ([04-compression.md](04-compression.md)). A file census
sees none of them and neither does entropy.

## The `Sets` banks

Fixed 128-byte records, 16 x 16 pixels, four interleaved bitplanes, derived in
[07-graphics.md](07-graphics.md) and rendered by `tools/tilesheet.py`.

```
set1.bin  576 tiles, 568 non-blank (98.6 %)
set2.bin  576 tiles, 571 non-blank (99.1 %)
Set3.bin  576 tiles, 573 non-blank (99.5 %)
Set4.bin  576 tiles, 451 non-blank (78.3 %)
Set5.bin  578 tiles, 575 non-blank (99.5 %)
Set6.bin  576 tiles, 430 non-blank (74.7 %)
Set7.bin  660 tiles, 651 non-blank (98.6 %)
```

Four banks are 576 tiles exactly, which looks like a ceiling somebody chose;
`Set5` overshoots it by two and `Set7`, the last world, by 84.

## The `Graphics` banks

Variable-width records; the dominant stride is 32 bytes across four interleaved
planes. Not fully resolved — see [12-open-questions.md](12-open-questions.md).
