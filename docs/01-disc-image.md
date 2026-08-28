# 01 — The disc image

Reproduce with `python3 tools/isodump.py "<track 01>.iso"`; the full output is
[notes/iso-volume.txt](../notes/iso-volume.txt).

## The primary volume descriptor

```
image bytes            2,779,136 (1,357 sectors of 2,048)
volume space size      1,270 sectors
system identifier      'CDTV'                       (space-padded)
volume identifier      'Fire'                       (NUL-padded)
publisher identifier   'Renegade'                   (NUL-padded)
data preparer          'D J Pocock - ISOCD 1.04 by Pantaray, Inc. USA -'
application identifier 'Fire&Ice CD32'
volume set identifier  empty
creation date          1994-03-16 18:24:51 +0
modification date      absent
```

The system identifier says `CDTV` on a CD32 disc, which is the expected answer
and not evidence of anything. Every free-text field is NUL-padded, which is
ISOCD's habit and also expected.

Two fields do carry information. The application identifier is
**`Fire&Ice CD32`** — the title with the console stapled on, the same shape as
Liberation's `Liberation CD32`; that is now two discs of thirteen filling that
box the same way. And the volume identifier is **`Fire`**, which on this disc
is not decoration: the boot script, the Workbench script, the icon's default
tool and the game's own file paths all address files as `Fire:...` rather than
through `cd0:`. This is the first disc in the set that would fail to boot if
the volume were renamed.

## The preparer field, and the prediction it settled

Before the volume was parsed, the platform notes carried a two-point
correlation: the only two discs of twelve leaving a **232**-sector unclaimed
run at the end of the volume instead of 32 were also the only two whose
preparer field said `D J Pocock`. The prediction written down first was — a
third name means 32, `D J Pocock` again means 232.

```
data preparer   'D J Pocock - ISOCD 1.04 by Pantaray, Inc. USA -'

=== SECTOR MAP (declared 1,270 sectors) ===
  UNCLAIMED   1038..1269      232 sectors   all zero
```

Character for character the same preparer string as Liberation's and
Banshee's, and the same 232.

```
disc         preparer      declared volume   trailing zero run
Liberation   D J Pocock            82,502    232
Banshee      D J Pocock             1,687    232
Fire & Ice   D J Pocock             1,270    232
the other 9  various          772..255,552    32
```

Three for three, across volumes spanning 82,502 down to 1,270 sectors — a 65:1
range inside the `Pocock` group alone. Every size-based reading was already
dead; this makes the run a property of who cut the master rather than of what
was on it. On this disc the run is **18.3 % of the whole declared volume**, the
largest share it has taken.

What it is *not* is an explanation. Nothing here says why one operator's
masters end with 232 zero sectors and everyone else's end with 32. See
[12-open-questions.md](12-open-questions.md).

## Layout

```
LBA    16-18   volume descriptors (17 is a byte-for-byte copy of 16)
LBA    19-20   path tables
LBA    21      the CD32 trademark block
LBA    22      root directory
LBA    23      /s
LBA    24-37   startup-sequence, the two scripts, /c, AskBoot
LBA    38-438  FirePAL, FireNTSC
LBA   440-444  the five resource directories
LBA   445-1037 Cores, Graphics, Sets
LBA  1038-1269 232 unclaimed sectors, all zero
LBA  1270-1356 87 sectors past the declared volume, all zero
```

**There is no hole in front of the files.** The first file record begins at
LBA 24, two sectors after the root directory. That is a negative for the
"front gap as a seek optimisation for Red Book during play" reading, and a
pointed one: this disc plays Red Book audio throughout and has twenty-two
audio tracks to seek between. Guardian and Banshee were the first two
negatives; this is the third, and the one with the most audio to justify the
gap.

The image is 87 sectors longer than the volume it declares, all zero. Nine
ISOCD discs now overrun by 86, 87, 150, 152 and 227 sectors; the overrun
happens, and its size does not mean anything yet.

The five resource directories sit at LBA 440-444, that is **after** both
200 KB executables rather than next to the root. A CD32 opening
`Fire:Cores/Core1.BIN` therefore seeks past 400 sectors of executable to read
the directory record and then forward again to the file. Nothing on the disc
suggests this was deliberate; it is the order the tree was handed to ISOCD.

## The trademark block

At LBA 21, where the PVD's own pointer at offset 888 says it is.

```
SHA-1  c5ffcef2a5e33d2df606185823cd95d1c174d65f   whole sector, 2,048 bytes
SHA-1  8d84115154d70360b3469acc99cdad3db0ed2c92   banner, 0x000..0x44C
SHA-1  690aae24a96b69659066e691d0b07db301260572   object file, 0x44C..0x7B8
```

All three match the block carried by ten previous discs exactly. This is the
**eleventh identical copy**, now identical across five years, eleven studios
and two ISOCD versions. There is no `/CD32.TM` file on the disc; the block
exists only as the sector.

## Audio

Twenty-two Red Book tracks,
[notes/audio-tracks.txt](../notes/audio-tracks.txt).

```
tracks              22
total sectors       227,506
total time          50:33
distinct by SHA-1   22
```

All twenty-two are distinct — worth one `sha1sum` each, because three discs in
this set ship a duplicated track. Tracks 6, 14 and 19 are byte-for-byte the
same *length* (27,295,004 bytes) and different content, which is the trap that
check exists to catch. Track 21 is 8.8 seconds and track 17 is 17.8 seconds;
the rest run from 57 seconds to 3:59.

The audio is 68.3 % of a 74-minute CD and the data track is 0.41 %, so **the
music outweighs the game 168 to 1 by sector count**. The disc runs 50:51 in
all and leaves roughly a third of a CD unused.
