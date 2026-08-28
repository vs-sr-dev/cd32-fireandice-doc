# File inventory

Every directory record in the volume, in LBA order.  `on disc` is the
size in the directory record; `unpacked` and `used` are present only
for the RNC ProPack streams and come from `tools/census.py` -- `used`
is the offset of the last non-zero byte of the unpacked buffer.

Reproduce with `python3 tools/inventory.py <track1.iso>`.

| LBA | on disc | unpacked | used | use % | timestamp | path | SHA-1 |
|---:|---:|---:|---:|---:|---|---|---|
| 22 | 2048 | | | | 1978-01-01 00:00:00 | `//` (directory) | |
| 23 | 2048 | | | | 1994-02-25 16:11:57 | `/s/` (directory) | |
| 24 | 383 |  |  |  | 1994-02-22 16:50:02 | `/s/startup-sequence` | `253e02a2e8fe83d37742dfc786c983c34cf6a386` |
| 25 | 655 |  |  |  | 1980-01-05 02:05:18 | `/Fire&Ice` | `f774b99c1af7e425faa346f97df05d4873496875` |
| 26 | 1717 |  |  |  | 1980-01-05 03:17:48 | `/Fire&Ice.info` | `d2e966c0c7eb328c5edce3ff75f16054cee05692` |
| 27 | 2048 | | | | 1994-02-25 16:23:32 | `/c/` (directory) | |
| 28 | 1452 |  |  |  | 1994-01-27 09:49:32 | `/c/IconX` | `09bd52d33b700538e9bed493f245a3ffce944ad3` |
| 29 | 13200 |  |  |  | 1994-02-24 16:47:00 | `/c/SetPatch` | `00d74a35300f7009ed02bc47db88427e9e0fc0a5` |
| 36 | 3144 |  |  |  | 1980-03-09 06:21:08 | `/AskBoot` | `e09741e04ff543d3b3a22d5aa1e6c83358bd3ec9` |
| 38 | 410184 |  |  |  | 1994-03-10 20:38:54 | `/FirePAL` | `552fc7a0a37a1738340bb35efc08c7566a1b4526` |
| 239 | 409820 |  |  |  | 1994-03-10 20:41:02 | `/FireNTSC` | `fe552a12992e9276a6361026298ecb5a01f768f5` |
| 440 | 2048 | | | | 1994-02-25 16:22:47 | `/Cores/` (directory) | |
| 441 | 2048 | | | | 1994-02-25 16:11:56 | `/Graphics/` (directory) | |
| 442 | 2048 | | | | 1994-02-25 16:31:04 | `/Initial/` (directory) | |
| 443 | 2048 | | | | 1994-02-25 16:31:11 | `/Misc/` (directory) | |
| 444 | 2048 | | | | 1994-02-25 16:12:01 | `/Sets/` (directory) | |
| 445 | 87088 |  |  |  | 1980-01-08 08:43:20 | `/Cores/Core1.bin` | `e1710d2996aa63938b66acffcffd678010b2f326` |
| 488 | 80204 |  |  |  | 1980-01-08 00:36:18 | `/Cores/core2.bin` | `d17b914e556a26ce4ce98e96ecfce372637086c4` |
| 528 | 94944 |  |  |  | 1980-01-08 03:32:46 | `/Cores/core3.bin` | `44d48ee5af627e5df052151ee8f75e7382aac89c` |
| 575 | 67472 |  |  |  | 1994-02-24 16:47:18 | `/Cores/core4.bin` | `c9ec0d0612017539fc7b1dba0a9bb9eb8dbfc1e4` |
| 608 | 54536 |  |  |  | 1980-01-08 00:37:56 | `/Cores/core5.bin` | `0c12a6ffbab3b8a1344f038ca146a5c28d4bd3c0` |
| 635 | 64252 |  |  |  | 1980-01-08 00:38:28 | `/Cores/core6.bin` | `e56ce44b60ea374bdbc407c1a81e496c4c65f6b3` |
| 667 | 201424 |  |  |  | 1980-01-08 00:39:26 | `/Cores/core7.bin` | `843f31c6cf11b10aad42930ea40803675a87c176` |
| 766 | 36676 |  |  |  | 1994-01-27 10:02:08 | `/Graphics/Graphic1.bin` | `df74e779628a9ccf9eecb502cb3cc571c13af0df` |
| 784 | 40456 |  |  |  | 1994-01-27 10:02:08 | `/Graphics/Graphic2.bin` | `6bbb277759610cd6703d1d776827ea55352d3343` |
| 804 | 36504 |  |  |  | 1994-01-27 10:02:08 | `/Graphics/Graphic3.bin` | `3a74abdb46c9f868eaf6c4e5063ed39c2da3dcb2` |
| 822 | 38020 |  |  |  | 1994-01-27 10:02:08 | `/Graphics/Graphic4.bin` | `d2de42fc803aabf6f28ea7ac73fbed35d2833cc9` |
| 841 | 38020 |  |  |  | 1994-01-27 10:02:08 | `/Graphics/Graphic5.bin` | `ca28c6176292b9800b3c153b392880b7934cd3d8` |
| 860 | 20260 |  |  |  | 1994-01-27 10:02:08 | `/Graphics/Graphic6.bin` | `e185348b50313a2e7551e1247a10f707117ebbc6` |
| 870 | 40732 |  |  |  | 1980-01-08 00:57:48 | `/Graphics/Graphic7.bin` | `f2df3aa4346f771d9b73e46ab546e49b123408a4` |
| 890 | 43788 |  |  |  | 1994-01-27 11:47:24 | `/Sets/set1.bin` | `e254199c08eb2643bec5f15c9562d675afcb31d9` |
| 912 | 41212 |  |  |  | 1994-01-27 11:48:16 | `/Sets/set2.bin` | `f702dcc68e6a81ae2b30c84213417b87f8d594ea` |
| 933 | 50008 |  |  |  | 1994-01-27 11:49:18 | `/Sets/Set3.bin` | `2f18b9432d92f98eae67479021a0be448e106b62` |
| 958 | 35120 |  |  |  | 1994-01-27 11:50:06 | `/Sets/Set4.bin` | `1b01fb784f697a972f3871814f2bf0a5f154e60f` |
| 976 | 44048 |  |  |  | 1994-01-27 11:50:52 | `/Sets/Set5.bin` | `3145a327cc76509bd01e7840a54f0b854fe796a2` |
| 998 | 35072 |  |  |  | 1994-01-27 11:52:06 | `/Sets/Set6.bin` | `ec6f834d3d9a09afdeb177615890129fc5a4c242` |
| 1016 | 44792 |  |  |  | 1994-01-27 11:52:58 | `/Sets/Set7.bin` | `460b4a301f367a662766426bc9e1432965edc849` |

Totals: **2035183 bytes on disc**, **0 bytes unpacked** (RNC files only), **0 bytes used** (0.0 % of unpacked).
