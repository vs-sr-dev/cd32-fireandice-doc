# 08 — Audio

The disc plays music two ways and lets the player choose, which is unusual
enough to be the point of this section. The options panel is three-state:

```
Music:   Off  /  On Chip  /  On CD
```

## `On Chip` — an in-house Paula replayer

There is no module format on this disc and no third-party player. The four
Paula channels are driven directly from the code hunk, with a base register and
a shift to index the channel:

```
hunk0+0x015E8A   lea     $dff000,a0
                 move.w  d3,d7
                 lsl.w   #4,d7          ; channel * 16
                 adda.w  d7,a0          ; a0 -> AUDnLCH
                 ...
                 move.l  d1,$a0(a0)     ; AUDnLCH
                 move.w  $38(a2),$a4(a0); AUDnLEN
                 move.w  $2a(a2),$a6(a0); AUDnPER
```

`tools/regscan.py` reaches sixteen distinct registers through base loads and
nine of them are Paula's — `ADKCON`, `AUD0LCH`, `AUD0LEN`, `AUD0PER`,
`AUD0VOL`, `AUD1VOL`, `AUD2VOL`, `AUD3VOL` — with the per-channel offset
supplied at run time rather than in the instruction, which is why an immediate
scan shows so few of them.

The shutdown path is the tidiest thing in the program:

```
hunk0+0x0159DE   lea     $dff000,a0
                 move.w  #$0780,$9a(a0)     ; INTENA, all audio interrupts off
                 move.w  #$00ff,$9e(a0)     ; ADKCON, clear modulation
                 moveq   #0,d0
                 move.w  d0,$a8(a0)         ; AUD0VOL
                 move.w  d0,$b8(a0)         ; AUD1VOL
                 move.w  d0,$c8(a0)         ; AUD2VOL
                 move.w  d0,$d8(a0)         ; AUD3VOL
                 lea     $bfe001,a0
                 bset    #1,(a0)            ; CIA-A PRA bit 1: audio filter off
```

The music and sound credit on the title screen is `Jason Page`, and `Jason
Page` is one of the four names in the string table's credit block
([06-text-and-credits.md](06-text-and-credits.md)).

An `audio.device` name string sits at file `0x0E0C` and no `lea` in the code
hunk resolves to it. The library-open list in
[05-executables.md](05-executables.md) does not include it. It is a string the
linker kept, not a device the game opens.

## `On CD` — Red Book, by track number, without reading the TOC

`cd.device` is opened **twice**, each open getting its own `CreateMsgPort`
(−666) and `CreateIORequest` (−654), so the game keeps two independent request
paths.

Four commands are ever written into `io_Command`. Each site loads the request
pointer from the same PC-relative variable first, so these are the real ones:

```
hunk0+0x0001F4   move.w #9,$1c(a1)     CMD_STOP
hunk0+0x000AB8   move.w #37,$1c(a1)    CD_PLAYTRACK
hunk0+0x000AE2   move.w #40,$1c(a1)    CD_PAUSE
hunk0+0x000B0C   move.w #40,$1c(a1)    CD_PAUSE
hunk0+0x000C7E   move.w #10,$1c(a1)    CMD_START
```

The whole play routine:

```
hunk0+0x000AAA   move.l  (pc+0xA84),d0      ; requested track index
                 bmi.b   skip               ; negative index = play nothing
                 add.l   (pc+0xEB6),d0      ; + 2
                 movea.l (pc+0xEF2),a1      ; the IORequest
                 move.w  #$25,$1c(a1)       ; io_Command = CD_PLAYTRACK
                 move.l  d0,$2c(a1)         ; io_Offset  = track number
                 move.l  #1,$24(a1)         ; io_Length  = 1 track
                 clr.l   $28(a1)            ; io_Data    = NULL
                 jsr     -462(a6)           ; SendIO
```

The constant added to the index is `2`, read from a longword at
`hunk0+0x000E92` that holds `00000002`. **Track index 0 means CD track 2**,
which is the first audio track on this disc.

### The disc never reads its own TOC

There is no `CD_TOCMSF`, no `CD_TOCLSN`, no `CD_INFO` and no
`CD_GETNUMTRACKS` in any `io_Command` write. The track number is an index plus
a hard-coded base.

That matters because the naive way to look for these commands produces
nonsense. A scan for `moveq #34,dN` and friends returns sixty hits in this
program, and every one checked was an absolute address or a data byte that
happened to encode as `moveq` — `move.l $7022.l,d0` matches `moveq #34,d0`
if the scan does not respect instruction boundaries. Six further sites write
`io_Command` from a register, and all six turn out to be writes to offset
`0x1c` of a **game object**, not of an IORequest. Only the five immediate
writes above survive checking.

This is the **second** disc in the set with the negative result — Banshee was
the first — and it is a stronger negative, because Banshee had five tracks and
this disc has twenty-two. Twenty-two tracks addressed as `index + 2` with no
TOC read at all means the mapping between game music and disc track is a
constant in the executable, and a disc pressed with the tracks in a different
order would play the wrong music with no error.

Whether the game can reach all twenty-two is not settled from the disc; see
[12-open-questions.md](12-open-questions.md).

### Red Book plays while the game runs, and there is no seek gap

The disc has no hole in front of its files ([01-disc-image.md](01-disc-image.md)),
and the data it needs mid-level sits at LBA 445-1037 while the audio starts at
track 2. That is the third disc in the set to play Red Book during gameplay and
still have no front gap, which retires the seek-optimisation reading of that
gap a little further.

## `nonvolatile.library`

Opened third of five. The two names handed to it are `FireAndIce` and
`HiScores` at file `0x0E40` and `0x0E4C`, so the twenty-row high-score table in
[06-text-and-credits.md](06-text-and-credits.md) is what the CD32 keeps in its
battery-backed store.

Both directions go through generic wrappers rather than through code with the
size built in. The read path is

```
hunk0+0x000968   jsr  -54(a6)      GetNVInfo, d1 = -1
                 jsr  -36(a6)      FreeNVData
                 lea  FireAndIce,a0
                 lea  HiScores,a1
                 moveq #-1,d1
                 jsr  -30(a6)      GetCopyNV
                 move.w d2,d1      length, taken from d0 on entry
                 subq.w #1,d1
                 move.b (a0)+,(a2)+ ... dbra
                 jsr  -36(a6)      FreeNVData
```

so **the stored size is a parameter, not a constant**. Four other discs in this
set have a literal length at the call to `StoreNV` and a different literal at
the read, which is how their store/read mismatches were spotted; that check
cannot be run here without locating the wrapper's callers, and it was not.
