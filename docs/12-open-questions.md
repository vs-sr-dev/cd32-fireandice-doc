# 12 — Open questions

Everything here is something this pipeline could not settle from the disc.
Each entry carries the measurement that failed to settle it, so the next
person knows what has already been tried.

## 1. Why `D J Pocock`'s masters end with 232 sectors

Three discs, one preparer name, the same anomalous trailing run, volumes from
1,270 to 82,502 sectors ([01-disc-image.md](01-disc-image.md)). The
correlation is now strong enough to predict with, and there is still no
mechanism. Nothing else in the three PVDs differs from the ten discs that leave
32: same tool string (`ISOCD 1.04 by Pantaray, Inc. USA`), same padding habits,
same descriptor duplication, same trademark block.

**Measured and ruled out:** volume size (65:1 range within the group),
ISOCD version (all three are 1.04, and the one 1.03 disc leaves 32), image
overrun (87 here, 86 on Banshee, and discs leaving 32 overrun by 150 and 227),
whether the disc has audio tracks (Liberation 10, Banshee 2, Fire & Ice 22),
and studio or publisher (three of each).

**Not tried, and the obvious next thing:** 232 − 32 = 200 sectors = 409,600
bytes. Nothing on any of the three discs is 200 sectors long. A fourth
`Pocock` disc would be worth more than more analysis of these three.

## 2. What `CA`, `SE`, `IN`, `RO` and `HO` stand for

Five of the seven world tags are not expanded anywhere on the disc
([09-resources.md](09-resources.md)). `SN01` and `FO01` are settled by
rendering their tile banks — snow and foliage. The other five banks were
rendered too (`python3 tools/tilesheet.py`) and are legible as art but not as a
single word:

```
CA01  smooth horizontal strata, layered cliff faces
SE01  dense rounded cobbles and boulders
IN01  brick walls, blocks, columns -- built masonry, not landscape
RO01  sparse, dark, vertical columns and cloud shapes
HO01  mixed, and carries the CONGRATULATIONS banner
```

Each of those supports two or three expansions and settles on none. The game's
own menu calls the worlds `1st` to `7th` and never names them, and the tags
appear nowhere else on the disc.

## 3. What the seventy `Cores` slots hold

The slot layout is fixed across all seven worlds, nine slots are dead in all
seven, world 5 alone fills nine others, and every duplicate run ends at slot 41
([09-resources.md](09-resources.md)). None of that says what a slot *is*. The
loader reads them through code in `FirePAL`'s hunk 0; that code was not
traced, and tracing it is the way to answer this.

## 4. The negative `BPL2MOD`

`BPL2MOD` takes three values in the copper list: `$01B8` (440), `$0078` (120)
and **`$FF38` (−200)**. The first two are derived cleanly as four interleaved
planes at 120 and 40 bytes per row ([07-graphics.md](07-graphics.md)). The
third gives a net advance per scanline of 4 × 40 − 200 = **−40 bytes**, i.e.
the display walks *backwards* one row per line. That is a real technique — a
vertical mirror, or a one-row pattern repeated — but which one is in use here
was not established, and the `WAIT` line it takes effect on was not tied to
anything visible.

## 5. The `Graphics` bank record geometry

The dominant row stride is 32 bytes and a render at that stride is legible for
long stretches and sheared elsewhere, so the banks hold records of more than
one width ([07-graphics.md](07-graphics.md)). The per-record widths are almost
certainly in the world file's directory (question 3). Until that is read, the
`Graphics` renders in this repository are approximate and are labelled as such.

## 6. `BLTCON0 $FFFF`

One immediate write, minterm `$FF`, shift 15, all four channels enabled
([10-hardware.md](10-hardware.md)). Reads as "set the destination to all ones"
written in an odd way. Its call site was not traced.

## 7. Can the game reach all twenty-two audio tracks?

The play routine is `CD_PLAYTRACK` with `io_Offset = index + 2` and
`io_Length = 1`, and the index comes from a variable
([08-audio.md](08-audio.md)). The disc never reads its own TOC, so there is no
table on the disc listing which tracks exist. How many distinct index values
the game can produce was not determined; it needs the code that writes that
variable to be traced. Seven worlds, twenty-two tracks and a menu with an
`On CD` option make several arrangements plausible and none demonstrated.

If the answer turns out to be fewer than twenty-two, the unreachable tracks
join the "unplayed Red Book" list that three other discs in this set are on.

## 8. The 1980 clock: which machine, and can it be tied to ISOCD?

Ten files carry MS-DOS FAT day-zero dates and nineteen carry real 1994 dates
([02-filesystem.md](02-filesystem.md)). The reading offered — a PC staging
machine with an unset clock, consistent with ISOCD being a DOS program — fits
but is not proved. What would prove it is another `Pocock` disc, or any disc
in this set, showing the same 1980 epoch on files that also passed through
ISOCD. Guardian's single 1980 outlier (`1980-01-09 23:17:58`) is the only other
instance so far, and one file is not a pattern.

The sub-question that is answerable and was not answered: the 1980 group spans
1980-01-05 to 1980-03-09, sixty-four days. If those are uptime on one machine
that is a two-month uninterrupted session, which is implausible; if they are
three sessions on a machine that restores a fixed base at boot, the base is
1980-01-01 and the uptimes are 4, 7 and 68 days, which is also implausible for
the last one. Neither shape is comfortable and the disc does not choose between
them.

## 9. What the 3,600-byte embedded map is a map of

The one PowerPacker stream inside each executable expands to 1,800 big-endian
words beginning `0000 0040 0041 0042 0043 ... 007C 007D`
([04-compression.md](04-compression.md)). The values look like tile indices and
the count factors as 60 × 30, 50 × 36 or 40 × 45, none of which was confirmed
against a render. It is loaded before any world file, so it belongs to the
title or menu screen.

## 10. Whether an ECS asset set exists

The prediction going in was that a game with both an ECS and an AGA release
might ship both asset sets in one volume, which would have been the set's first
intra-volume two-SKU control. **It does not.** There is one tile format, one
sprite format, one copper template, one palette depth and one plane count, and
the disc calls itself `Fire and Ice AGA` in its own credits. Recorded here
rather than in the graphics chapter because it was a stated prediction and the
answer is a clean negative — there is nothing to compare.

What the disc does provide instead is a PAL/NTSC pair
([05-executables.md](05-executables.md)), which is a two-SKU control of a
different and much narrower kind: two builds of one program, 2 minutes 8
seconds apart, differing in 23 scanlines and one string.

## 11. The `Coolest Scores of the Day.` screen

The title-sequence script contains `Coolest Scores` / `of the Day.` followed by
twenty rows of layout codes ([06-text-and-credits.md](06-text-and-credits.md)),
which matches the twenty-row high-score table. "Of the day" implies a session
scoreboard distinct from the `nonvolatile.library` one, but only one storage
name pair (`FireAndIce` / `HiScores`) exists in the code. Whether the game
keeps two tables or one was not determined.

## 12. The `nonvolatile.library` record size

Reads and writes go through two generic wrappers that take the length in `d0`
([08-audio.md](08-audio.md)), so the stored and retrieved sizes are not
literals at the library call and the store/read mismatch that four other discs
in this set show cannot be checked. The wrappers' call sites were not located:
a scan for `bsr` to either entry point returns nothing, so they are reached
some other way. The high-score table is 20 rows of 16 bytes = 320 bytes, which
is what the size ought to be.
