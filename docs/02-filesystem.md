# 02 — The file system

Full table with sizes, dates and SHA-1s:
[notes/file-inventory.md](../notes/file-inventory.md).

29 files, 8 directories.

```
/            /s/startup-sequence           383
             /Fire&Ice                     655   Workbench script
             /Fire&Ice.info              1,717   icon
             /AskBoot                    3,144   PAL/NTSC selector
             /FirePAL                  410,184   the game, PAL
             /FireNTSC                 409,820   the game, NTSC
/c/          IconX                       1,452
             SetPatch                   13,200
/Cores/      Core1.bin .. core7.bin    649,920   7 files
/Graphics/   Graphic1.bin .. 7.bin     250,668   7 files
/Sets/       set1.bin .. Set7.bin      294,040   7 files
/Initial/    -- empty --
/Misc/       -- empty --
```

## Two empty directories

`/Initial` and `/Misc` have directory records, extents and dates, and contain
nothing but their own `.` and `..` entries. They were created on 1994-02-25 at
16:31:04 and 16:31:11 — seven seconds apart, twenty minutes after the other
five directories, and they are the **last two things made in that session**.
Whatever was going into them did not arrive, and the master was cut three
weeks later with the shells still there.

That is the second disc in this set to ship an empty directory (Banshee's
`/icons`), and the first to ship two.

## Case

The disc mixes case freely and inconsistently: `Core1.bin` but `core2.bin`;
`set1.bin` and `set2.bin` but `Set3.bin` through `Set7.bin`. The game asks for
`Core1.BIN`, `Graphic1.BIN` and `Set1.BIN` — upper-case extension, in all
twenty-one cases. Nothing matches, and nothing needs to: AmigaDOS compares
case insensitively. A byte-exact ISO 9660 reader will not find these files
under the names the game uses, which is worth knowing before writing a tool
that walks the tree from the loader's own string table.

## Timestamps

Two clocks, cleanly separated, and neither of them is the AmigaDOS epoch.

### The 1994 group — nineteen files, and it reads as a work log

```
1994-01-27 09:49:32   /c/IconX
1994-01-27 10:02:08   Graphic1.bin .. Graphic6.bin   all six, the same second
1994-01-27 11:47:24   set1.bin
1994-01-27 11:48:16   set2.bin
1994-01-27 11:49:18   Set3.bin
1994-01-27 11:50:06   Set4.bin
1994-01-27 11:50:52   Set5.bin
1994-01-27 11:52:06   Set6.bin
1994-01-27 11:52:58   Set7.bin
1994-02-22 16:50:02   /s/startup-sequence
1994-02-24 16:47:00   /c/SetPatch
1994-02-24 16:47:18   /Cores/core4.bin
1994-02-25 16:11:56   the five resource directories, through 16:31:11
1994-03-10 20:38:54   /FirePAL
1994-03-10 20:41:02   /FireNTSC
1994-03-16 18:24:51   the PVD
```

Three things fall out of the order.

The six `Graphic` files share one second, so they were **copied**. The seven
`Set` files are 46 to 74 seconds apart in index order, so they were
**produced one at a time** — seven of them in 5 minutes 34 seconds, which is
about as long as packing 70 KB with PowerPacker took on the hardware.

`SetPatch` and `core4.bin` are **eighteen seconds apart** on 1994-02-24. That
is the only place on this disc where a Commodore command and a game resource
were touched in the same operation: world 4 was replaced in the same sitting
that put SetPatch on the tree.

The two executables are **2 minutes 8 seconds apart**, which is one build of
one program run twice with a switch changed. Their content agrees
([05-executables.md](05-executables.md)).

The PVD is six days after the last file it indexes, so the two halves of the
timestamp evidence are consistent and can be used together. That is not
automatic — on Legends they were not.

### The 1980 group — ten files, and it is the MS-DOS FAT epoch

```
1980-01-05 02:05:18   /Fire&Ice
1980-01-05 03:17:48   /Fire&Ice.info
1980-01-08 00:36:18   /Cores/core2.bin
1980-01-08 00:37:56   /Cores/core5.bin
1980-01-08 00:38:28   /Cores/core6.bin
1980-01-08 00:39:26   /Cores/core7.bin
1980-01-08 00:57:48   /Graphics/Graphic7.bin
1980-01-08 03:32:46   /Cores/core3.bin
1980-01-08 08:43:20   /Cores/Core1.bin
1980-03-09 06:21:08   /AskBoot
```

1980-01-01 is FAT day zero, and the day number reads as uptime exactly as the
1978 AmigaDOS epoch does. Guardian carried a single such outlier; this disc
carries ten, which makes it the first place in the set where the shape can be
checked rather than asserted. Four of them — `core2`, `core5`, `core6`,
`core7` — fall inside **three minutes and eight seconds** of each other, in a
run whose *relative* order is a real write log even though its absolute date is
meaningless. `Graphic7` lands eighteen minutes later, `core3` three hours
later, `Core1` eight hours later. `AskBoot` is sixty-one days on, in what must
be a different session on the same unset clock.

### The trap this disc was set up to spring, and why it did not

Fire & Ice existed as an Amiga floppy game before the CD32 existed, so an early
date here is a candidate for a **real date inherited from the earlier
release** rather than a dead clock. The checklist says to ask the file before
concluding anything. Asked, the file answers three ways and all three agree.

1. There is **no `$VER:` string** on either game executable. There is a bare
   version banner in the obfuscated text — **`Version: AGA 1.04`** — and a
   copyright line, **`(c) Graftgold 1990,94`**. Both are described in
   [06-text-and-credits.md](06-text-and-credits.md). The copyright's own range
   ends at 94, so the executable dates itself to the year of the master.
2. `1980` is not a plausible inherited date for anything Amiga. The machine did
   not exist in 1980 and the floppy Fire & Ice is 1992. An inherited stamp would
   read 1991 or 1992.
3. The 1980 files are a *mixture* of material that must be new and material
   that could be old. `AskBoot` reads `GfxBase->DisplayFlags` to pick between a
   PAL and an NTSC build of a CD32 game; it cannot predate the CD32, and it is
   stamped 1980-03-09. A dead clock explains a mixture; inheritance does not.

So: **wrong clock, not inheritance** — and specifically a *PC* clock, which is
consistent with ISOCD being a DOS program and with the staging tree having
passed through a PC file system on its way to the master. This is the first
disc in the set where inheritance was genuinely plausible before the check, and
it is worth recording that the check still came back negative.

`1992-12-21` does not appear anywhere on this disc, in any field, at any time
of day. That is a clean negative for the sixth-epoch question.
