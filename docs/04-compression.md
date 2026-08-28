# 04 — Compression

Two results here. One is a new cruncher, which is what the checklist asked
for. The other is a correction to the method the checklist recommends for
finding compression that a file census misses, and it is the more useful of
the two.

## The census first

`python3 tools/census.py _work/iso` —
[notes/compression-census.txt](../notes/compression-census.txt).

```
files                 29
container PP20        21
container hunk exe     5   AskBoot, FirePAL, FireNTSC, c/IconX, c/SetPatch
container none         3   two scripts and one icon
entropy > 7.5 b/B     21   exactly the 21 PP20 files
bytes on disc  2,035,183
```

Twenty-one of twenty-nine files carry the magic `PP20`.

## A seventh cruncher: PowerPacker 2.0

The platform notes had six crunchers across twelve discs — RNC ProPack 1,
Imploder, Bytekiller, CrunchMania, RNC ProPack 1 under a rotating XOR key, and
RNC method 2. PowerPacker is the seventh, and the first time it has appeared in
this set.

The header is four magic bytes, four offset-length bytes, the packed bit
stream, and a trailing longword holding a 24-bit unpacked length and a byte of
bits to skip. Every one of the twenty-one files carries the same efficiency
table:

```
olens = [9, 10, 12, 13]
```

which is PowerPacker's standard setting, unchanged from file to file — one
operator, one set of options, twenty-one runs.

`python3 tools/pp20.py --dir _work/iso --out _work/unpacked` —
[notes/pp20-unpack.txt](../notes/pp20-unpack.txt).

```
Cores/Core1.bin        87,088 ->  115,900   75.1%   skip=20
Cores/core2.bin        80,204 ->  105,362   76.1%   skip=30
Cores/core3.bin        94,944 ->  117,616   80.7%   skip= 4
Cores/core4.bin        67,472 ->  112,820   59.8%   skip=12
Cores/core5.bin        54,536 ->   80,100   68.1%   skip=17
Cores/core6.bin        64,252 ->   87,094   73.8%   skip= 9
Cores/core7.bin       201,424 ->  299,288   67.3%   skip= 9
Graphics/Graphic1.bin  36,676 ->   89,268   41.1%   skip= 6
Graphics/Graphic2.bin  40,456 ->   95,942   42.2%   skip= 0
Graphics/Graphic3.bin  36,504 ->   95,008   38.4%   skip= 5
Graphics/Graphic4.bin  38,020 ->   90,198   42.2%   skip=26
Graphics/Graphic5.bin  38,020 ->   92,604   41.1%   skip=27
Graphics/Graphic6.bin  20,260 ->   53,172   38.1%   skip=13
Graphics/Graphic7.bin  40,732 ->  104,704   38.9%   skip=19
Sets/set1.bin          43,788 ->   73,728   59.4%   skip= 7
Sets/set2.bin          41,212 ->   73,728   55.9%   skip= 8
Sets/Set3.bin          50,008 ->   73,728   67.8%   skip=30
Sets/Set4.bin          35,120 ->   73,728   47.6%   skip=14
Sets/Set5.bin          44,048 ->   73,984   59.5%   skip=28
Sets/Set6.bin          35,072 ->   73,728   47.6%   skip= 0
Sets/Set7.bin          44,792 ->   84,480   53.0%   skip=11
```

**Twenty-one of twenty-one decode, and every one lands on exactly the length
its own trailing field declares.** That is the only validation available:
PowerPacker carries **no checksum at all**, unlike every RNC stream in this
set. `tools/pp20.py` therefore raises rather than returning short, and the
structural check — write pointer must reach zero, byte count must equal the
declared length — is what stands in for a CRC.

The graphics compress best (38-42 %), the world data worst (60-81 %), which is
the ordinary shape for a game whose art is flat-shaded planar tiles and whose
world data is already a packed table.

## The rule holds: compression implies a floppy ancestor

The platform notes carry the rule at [7 of 7] — every disc with a floppy or
A1200 ancestor packs its resources, and every CD32-first title does not. Fire &
Ice is a 1992 Amiga floppy game before it is a 1994 CD32 title, and 72 % of its
files are packed. **[8 of 8].**

It is worth saying what makes this a real test rather than a restatement. This
disc had every excuse not to pack: its whole game is 2.8 MB against a 650 MB
medium, it uses 0.40 % of the disc, and it leaves 232 sectors of the volume
empty at the end. Nothing about the CD32 required it to compress anything. It
compresses because the code that loads these files was written for floppies and
nobody rewrote it.

## Compression inside files, and where entropy fails

`python3 tools/ppscan.py` — [notes/embedded-pp20.txt](../notes/embedded-pp20.txt).

The census above is a census of *files*. It is correct and it misses 29
streams.

```
FirePAL                  PP20 at 0x05aeb0    496 ->   3,600
FireNTSC                 PP20 at 0x05ad44    496 ->   3,600
Cores/Core1.bin (unpacked)  5 streams,  9,748 ->  43,800
Cores/core2.bin (unpacked)  5 streams,  8,148 ->  40,600
Cores/core3.bin (unpacked)  5 streams, 17,976 ->  50,000
Cores/core4.bin (unpacked)  3 streams,  2,820 ->  15,200
Cores/core5.bin (unpacked)  5 streams, 10,768 ->  41,400
Cores/core6.bin (unpacked)  2 streams,  3,800 ->  20,000
Cores/core7.bin (unpacked)  2 streams,  4,456 ->  20,000
```

**PowerPacker inside PowerPacker**, in all seven world files: a `.bin` that is
itself a PP20 stream, holding between two and five further PP20 streams as
records inside it. Twenty-seven of them, plus one in each executable. Their
unpacked sizes are decimal-round — 10,000, 9,200, 8,600, 8,400, 8,200, 8,000,
7,800, 5,800, 2,600 — which says the tool that produced them was given sizes
in decimal by a person.

The two inside the executables are in the chip DATA hunk and expand to 3,600
bytes of big-endian word pairs beginning `0000 0040 0041 0042 ... 007c 007d`:
1,800 entries of tile indices, a stored map for a screen the game builds
before it has loaded any world file.

### The entropy heuristic does not find any of them

The platform notes recommend printing per-file Shannon entropy, on the grounds
that "a hunk file above 7.5 is packed whatever its first four bytes say". That
rule caught Guardian (nine ByteRun1 images behind a 12-byte header) and
Banshee (329,184 bytes of RNC method 2 inside `picture.exe`). Here it catches
nothing:

| File | Whole-file entropy | 8 KB windows above 7.5 | Highest window |
|---|---:|---:|---:|
| FirePAL | 6.151 | **0 of 101** | 7.222 |
| FireNTSC | 6.151 | **0 of 101** | 7.269 |
| Core1.bin unpacked | 6.396 | **0 of 15** | 7.059 |
| core3.bin unpacked | 6.694 | **0 of 15** | 7.401 |
| core7.bin unpacked | 6.385 | **0 of 37** | 7.017 |

Zero windows above the threshold, in every file, at both scales, with 29
genuine packed streams present. The reason is size: the largest embedded
stream here is 3,896 bytes and the smallest 496, against files of 105 KB to
410 KB. A 496-byte packed blob is 0.12 % of `FirePAL` and cannot move a
whole-file average; it is 6 % of an 8 KB window and cannot move that either.
Guardian's and Banshee's embedded data was hundreds of kilobytes and could.

**So entropy is a sufficient signal, not a necessary one.** What found all 29
was the other thing: a **magic scan at every offset, validated by actually
running the decompressor**. That check costs one pass per file and cannot
produce a false positive, because a byte sequence that decodes cleanly to its
own declared length is a packed stream by construction. Both belong in the
method; only the second is reliable at small sizes.

## Obfuscation

There is a second layer that is not compression and is easy to mistake for
one. All user-visible text on this disc is XORed with the constant `0x1b` —
see [06-text-and-credits.md](06-text-and-credits.md). It is not a container, it
has no header, and it survives inside the PowerPacker streams, so it must be
decoded after unpacking rather than before.
