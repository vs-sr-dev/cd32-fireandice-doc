# 06 — Text, credits and the version banner

Every string the player sees is XORed with the single constant `0x1b`. That is
the whole obfuscation: no header, no length, no key schedule, one byte.

## Recovering the key without assuming it

The giveaway in a raw dump is the word separator. Runs read
`Ksrwwrk;Lrwwrzvh` — the `;` sits where a space belongs, and
`0x3B ^ 0x20 = 0x1B`. `tools/xortext.py` does not take that on trust: it scores
all 256 candidate keys on how much English-shaped text falls out and reports
the top five, so the key is a result rather than an input. Applied to the
string-table region of `FirePAL` it returns `0x1b` and the table decodes whole.

The same key holds inside the PowerPacker resources, so text must be decoded
**after** unpacking, not before.

```
python3 tools/xortext.py _work/iso/FirePAL --key 0x1b -n 4 --range 0x1700 0x3000
python3 tools/textdump.py _work/unpacked --key 0x1b -n 6
```

Full dump: [notes/text-obfuscated.md](../notes/text-obfuscated.md).

## The string table, `FirePAL` file 0x1765..0x19D0

NUL-separated, fixed-order, and it decodes cleanly end to end:

```
0x001765  Game Over!
0x001775  ***68000**0%*AEB
0x001786  ***60000**0%****
0x001797  ***50000**0%****
   ... 0x0017A8 .. 0x0018B8, seventeen more rows ...
0x0018C9  Andrew Braybrook
0x0018DA  Phillip Williams
0x0018EB  John Lilley
0x0018F7  Jason Page
0x001902  Off        On
0x001909  Off        On Chip        On CD
0x00191B  No         Yes
0x001922  Fire:      Fire:
0x00192E  World Trainer
0x00193C  Full Competition
0x00194D  1st .. 7th        (seven rows)
0x00197E  Force
0x001984  Unknown    Controller   Mouse   Joystick   Unknown   Keyboard
0x0019B7  J-B
0x0019BC  Game
```

### The high-score table, and the joke in it

Twenty rows of sixteen characters, laid out as three right-justified fields
padded with `*`, which is this renderer's blank glyph:

```
        score   completion   name
        8 ch    4 ch         4 ch
row  1  68000   0%           AEB
row  2  60000   0%
row  3  50000   0%
row  4  40000   0%
row  5  30000   0%
row  6  20000   0%
row  7  10000   0%
row  8   5000   0%
row  9   1000   0%
row 10    500   0%
rows 11-20  0   0%
```

Nineteen of the twenty default rows carry no name. The top one carries
**`AEB`** — Andrew E. Braybrook, whose full name is eleven records further
down the same table — and a score of **68000**, which breaks a series that
would otherwise read 70000. The top default high score on the disc is the part
number of the CPU, credited to the programmer.

This is the table the game writes to CD32 non-volatile storage: the two names
handed to `nonvolatile.library` are at file `0x0E40` and `0x0E4C` and read
`FireAndIce` and `HiScores`.

### `On Chip` / `On CD`

The music option is three-state — `Off`, `On Chip`, `On CD` — so the player
chooses between the internal replayer and Red Book audio.
See [08-audio.md](08-audio.md).

## The version banner, in the options panel at file 0x0CF30

There is **no `$VER:` string** on either game executable. There is this,
obfuscated with everything else, and it is the answer to "ask the file":

```
Configuration Data.
System:            PAL          (FireNTSC reads NTSC)
Free*Chip*RAM:     *****0K
Free*Fast*RAM:     *****0K
Disk*Cache*Size:   *****0K
Version:           AGA 1.04
```

`AGA 1.04` in both builds. The `*` are the renderer's blank glyph again, and
the zeroes are placeholders filled at run time.

A panel that reports free chip RAM, free fast RAM and **disk cache size** is a
developer's diagnostic screen. It reached the pressed disc. The disc-cache row
is a floppy-era measurement that means nothing on a CD32 and is listed in
[11-leftovers.md](11-leftovers.md) with the rest.

## The title sequence, `FirePAL` chip data at 0x59CE9

The attract-mode script, interleaved with one-byte layout codes:

```
Graftgold Presents
(c) Graftgold 1990,94
68000 Game System
Graphics
Sound and Music
Coolest Scores
of the Day.
Additional AGA Graphics
John Kershaw
Colin Seaman
Emma Cubberley
O.S. Support
Mike Montgomery
Iain Wallington
Toby Simpson
Co-ordinator
Graeme Boxall
```

Four things here are only knowable from the disc.

**The studio is Graftgold.** It appears in no ISO 9660 field; the publisher
box says `Renegade` and nothing else names a developer.

**The copyright range is `1990,94`** — the engine is four years older than the
master, which is the disc's own statement of the floppy ancestry that
[03-boot-chain.md](03-boot-chain.md) and [11-leftovers.md](11-leftovers.md)
find the traces of.

**The engine has a name: `68000 Game System`.** It is credited on the title
screen in the slot a middleware credit would occupy.

**`Additional AGA Graphics`** is a separate credit with three artists under it,
distinct from the `Graphics` credit above. The AGA artwork on this disc was
made by different people from the original artwork, and the disc says so.

## The credits roll, inside `Cores/core7.bin` at 0x47039

The staff list is not in the executable. It is in the seventh world file, the
one the player reaches last, unpacked from PowerPacker:

```
Graftgold are
  Steve Turner
  Julie Turner
Andrew Braybrook
  Jason Page
   Rod Mack
 Steve Wilkins
 Simon Sheridan
Emma Cubberley
   Darran Eteo
 Eldon C Lewis
Iain Wallington
  John Kershaw
 Kevin Holloway
  Colin Seaman
   Jose Doran
Fire and Ice AGA
 T h e   E n d
```

Fifteen names, hand-centred with spaces to a sixteen-character field. The
product's own name for itself, on its last screen, is **`Fire and Ice AGA`**.

The same file holds the end-of-level scoring text — `Completion Bonus`,
`One million points`, `Lives Stock Bonus`, `Bomb Stock Bonus` — and, at
0x49105, `Final conflict.`
