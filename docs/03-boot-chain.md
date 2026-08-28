# 03 — The boot chain

Four files run before the game does, and one of them never runs at all on a
console.

```
s/startup-sequence  ->  c/SetPatch QUIET
                    ->  AskBoot        (sets the WARN return code)
                    ->  FireNTSC  or  FirePAL
```

## `s/startup-sequence`, 383 bytes

The whole pressed boot script:

```
;***********************************************************************;
;                         FIRE AND ICE                                  ;
;                       Startup-Sequence                                ;
;***********************************************************************;
fire:c/SetPatch QUIET
Fire:AskBoot
If WARN
   Fire:FireNTSC
Else
   Fire:FirePAL
EndIF
```

Nine lines of work, no `Assign`, no `MakeDir`, no RAM disk, no `libs:`
handling, no debug branch. Compare Banshee, which shipped a live
`DebugDisk:` test in the same file; there is nothing of the sort here.

Note `fire:c/SetPatch` in lower case on line one and `Fire:` in title case on
every line after it. Both work. It is the only inconsistency in the file and it
is the sort of thing that survives because AmigaDOS does not care.

## `AskBoot`, 3,144 bytes — 14 instructions of payload

A SAS/C-compiled executable in four hunks (CODE 2,412 / CODE 120 / DATA 272 /
CODE 44) with 18 relocations. Its entire job:

```
movea.l GfxBase,a0
move.w  $ce(a0),d0        ; GfxBase->DisplayFlags
btst    #0,d0             ; bit 0 = NTSC
beq     pal
moveq   #5,d0             ; RETURN_WARN
move.l  d0,returncode
rts
pal:
clr.l   returncode        ; RETURN_OK
rts
```

It asks `graphics.library`, not the hardware: there is **no reference to
`$dff000` and none to `VPOSR`** anywhere in the file. The `If WARN` in the boot
script then selects `FireNTSC`.

Three things ship with it that do not belong to it, and they are documented in
[11-leftovers.md](11-leftovers.md): the SAS/C runtime's unused error paths
(`** Stack Overflow **`, `*** Break: `, `** User Abort Requested **`,
`CONTINUE`, a `con:10/10/320/80/` window spec and two copies of
`intuition.library`), and a **`HUNK_SYMBOL` table that was never stripped**:

```
hunk 3 HUNK_SYMBOL: [('_OpenLibrary', 20), ('_CloseLibrary', 0)]
```

Two symbols, correctly placed — offset 0 is the `jsr -414(a6)` stub and offset
20 the `jsr -552(a6)` stub. It is the smallest surviving symbol table in this
set.

## `c/SetPatch`, 13,200 bytes — and a correction to the platform notes

```
$VER: setpatch 40.14 (7.10.93)
SHA-1  00d74a35300f7009ed02bc47db88427e9e0fc0a5
```

Byte-identical to Dragonstone's and to Banshee's.

That matters because of what the platform notes said about it. With eleven
discs and six distinct SetPatch binaries, the 40.14 hash was held by exactly
two discs, Dragonstone and Banshee, and the notes called it **"the only
same-label pair in the table"** — both are Core Design. Fire & Ice is
Graftgold, published by Renegade, and it carries the same 13,200 bytes.

```
40.14 (7.10.93)   Dragonstone (Core Design / Core Design, 1995)
                  Banshee     (Core Design / Core Design, 1994)
                  Fire & Ice  (Graftgold   / Renegade,    1994)
```

Three discs, two studios, two publishers. The same-label reading of that row
is retired. What survives is the rule the notes already state and which now
holds for the seventh binary: **a matching hash always means a matching
version, and never means anything else.** Recording the version rather than
the hash remains the right habit, and a differing hash at the same version
would still be the finding.

`c/` holds two files and no more. There is **no `c/Assign`**, so this disc adds
nothing to the six-disc `Assign` 37.4 group.

## `c/IconX`, 1,452 bytes

```
$VER: iconx 38.8 (13.2.92)
```

Commodore's `IconX`, the standard "run a script from an icon" tool. It is
reachable only from Workbench and therefore never on a CD32.

## `/Fire&Ice` and `/Fire&Ice.info` — the path that cannot work

The icon's tooltypes:

```
DefaultTool = Fire:c/IconX
WINDOW = NIL:
```

and the script it runs:

```
;***********************************************************************;
;                         FIRE AND ICE                                  ;
;                  Shell & Workbench startup                            ;
;***********************************************************************;

Fire:c/SetPatch QUIET
Echo "Fire & Ice requires all of your computer's resources!!!"
Echo "  Any other programs currently running will be lost!"
Ask  "            Do you wish to continue? (Y/N)"
If WARN
   Fire:AskBoot
   If WARN
      Assign Libs: Fire:Libs Add
      Fire:FireNTSC
   Else
      Assign Libs: Fire:Libs Add
      Fire:FirePAL
   EndIF
EndIf
```

`Assign Libs: Fire:Libs Add` names a directory that **does not exist on this
disc**. There is no `/Libs`, and the assign will fail with
`Fire:Libs: object not found` on both branches.

That is not cosmetic. The game opens `freeanim.library`
([08-audio.md](08-audio.md) and [10-hardware.md](10-hardware.md) list the
opens), which is not on the disc and is not a Commodore library; on a CD32 it
comes out of ROM. `Fire:Libs` is where an A1200 hard-disk or floppy release
would have kept it, and the whole Workbench path is a **verbatim carry-over
from a release that had one**. On a CD32 nothing runs this script, so nothing
noticed.

This is the strongest single piece of evidence on the disc for the floppy
ancestor, and it did not require any code reading: it is four files and a
missing directory.
