# 11 — Leftovers

Things on the pressed disc that a finished CD32 product does not need. Some are
harmless, two of them would be visible to a player, and one names the machine
the game came from.

## 1. A floppy disk-swap prompt

`FirePAL` chip data at `0x0CF53`, XOR `0x1b`:

```
Disk Request
Please put volume <n> in any drive and press FIRE or SPACE.
```

A CD32 has one volume and one drive. This is the floppy release's disk-change
handler, string, formatting codes and all, sitting in a 1994 CD32 executable.
The `<n>` is a substitution point, so the routine that would print it still
takes a volume number.

## 2. A manual-lookup copy-protection prompt

Same region, at `0x0D230`:

```
Please match the key at location:  F*7
```

`F` and `7` around the renderer's blank glyph is a grid reference — the shape
of an Amiga-era manual or code-wheel lookup. On a pressed CD32 disc there is
nothing to look it up in and nothing to protect: the disc cannot be copied by
the machine it runs on.

Between them, 1 and 2 are the clearest statement on the disc that this
executable descends from a floppy release, and they cost nothing to find once
the XOR key is known.

## 3. `Assign Libs: Fire:Libs Add`, and no `Fire:Libs`

`/Fire&Ice`, the Workbench script, assigns a directory that is not on the disc,
on both of its branches. Full text in
[03-boot-chain.md](03-boot-chain.md). The game opens `freeanim.library`, which
is a CD32 ROM library and is also absent from the disc, so `Fire:Libs` is where
a hard-disk or floppy release kept it. Nothing on a CD32 runs this script, so
nothing ever hit the error.

## 4. A developer diagnostic panel that ships

`FirePAL` at `0x0D01A`:

```
Configuration Data.
System:            PAL
Free*Chip*RAM:     *****0K
Free*Fast*RAM:     *****0K
Disk*Cache*Size:   *****0K
Version:           AGA 1.04
```

Free chip RAM, free fast RAM and a **disk cache size** are development
readouts; the last of the three is a floppy-loader measurement that means
nothing on this disc. The panel is also the only place the build version is
written down, so it is a leftover that turned out to be the most useful string
on the disc ([06-text-and-credits.md](06-text-and-credits.md)).

## 5. Two empty directories

`/Initial` and `/Misc`, created seven seconds apart and twenty minutes after
everything else in that session, and still empty three weeks later when the
master was cut ([02-filesystem.md](02-filesystem.md)).

## 6. `AskBoot` ships its symbol table and the SAS/C runtime it never uses

A 3,144-byte utility whose payload is fourteen instructions
([03-boot-chain.md](03-boot-chain.md)) carries:

```
hunk 3 HUNK_SYMBOL: [('_OpenLibrary', 20), ('_CloseLibrary', 0)]
```

and, in the code, the SAS/C runtime's unreached error paths:

```
con:10/10/320/80/
** Stack Overflow **
** User Abort Requested **
*** Break:
CONTINUE
intuition.library          (twice)
```

`AskBoot` opens `graphics.library` and reads one word. It never opens a
console, never opens intuition, and cannot overflow its stack. All of the above
is compiler boilerplate that nobody stripped, in a file that runs once per boot
and exits.

## 7. `c/IconX`

Commodore's `IconX` 38.8, 1,452 bytes, reachable only from Workbench and
therefore never on a CD32. It ships because `/Fire&Ice.info` names it as its
default tool, and that icon is itself unreachable on a console.

## 8. Nine resource slots no world uses

Every world file has seventy directory slots and nine of them — 0, 6, 45, 51,
53, 62, 63, 64, 65 — are zero in all seven worlds. They are holes inside a
fixed layout, not table padding ([09-resources.md](09-resources.md)).

## 9. An `audio.device` name the code never uses

A `audio.device` string at file `0x0E0C`, in the middle of the eight library
and device names, with no `lea` in the code hunk resolving to it. The music
driver writes Paula directly ([08-audio.md](08-audio.md)); the name is what is
left of a path that was not taken.

## 10. The default high score

`***68000**0%*AEB` — 68000 points to `AEB`, nineteen anonymous rows below it.
Not a mistake, but it is a developer's initials and a CPU part number shipped
in a retail product, and it is the only place on the disc where somebody signed
their own name into the game's data rather than its credits
([06-text-and-credits.md](06-text-and-credits.md)).

## What is not here

For balance, some things this set has taught us to look for and which this disc
does not have: no `.bak` beside the startup-sequence, no installer, no
zero-byte files, no debug console, no flashing-border halt loop, no `ILLEGAL`
trap, no unreferenced executable, no unplayed audio track that can be
identified as such, no second copy of any asset, no profanity or message beside
the copyright, no placeholder level names, and no stale build in a buffer. The
boot script is nine lines and does nothing it should not.

Compared with Banshee — which shipped a live `DebugDisk:` branch in the pressed
boot script, two zero-byte installer files, an empty `/icons`, a 274 KB
executable nothing runs and a flashing-border halt loop — this is a tidy disc
with two loud leftovers rather than a messy one with many quiet ones.
