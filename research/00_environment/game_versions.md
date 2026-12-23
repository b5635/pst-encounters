# Game versions

| Status | done |
|---|---|
| Checked | 2026-12-16 |

**Never write inside any of these folders.**

## Used by this project

| Id in ie.py | Game | Version | Path | Mods |
|---|---|---|---|---|
| `pstee_clean` | PST:EE (GOG build 60069277250921351) | 3.2.2.0, same exe as live | `D:\GOG Games\Planescape Torment - Enhanced Edition ready to mod` | No content mods. 31 UI files from PST:EE Forever in `override` |
| `pstee` | PST:EE, the owner's live game | 3.2.2.0 x64, SHA-256 `99ae1586…a3c5` | `C:\GOG Games\Planescape Torment - Enhanced Edition` | PST-UB-Reloaded 2.5 (#0, #60), PST Revoiced 1.0, PST:EE Forever. 18,343 override files, 18,108 of them WAV |
| `bg2ee` | Baldur's Gate II: EE (GOG) | 2.6.6.0 | `E:\Baldur's Gate II - Enhanced Edition` | none |
| `iwdee` | Icewind Dale: EE (GOG) | 2.6.6.0 | `E:\Icewind Dale Enhanced Edition` | none |

`pstee_clean` and `pstee` have the same `Torment.exe` (SHA-256 compared). VERIFIED.

## Resource counts (key + override)

| Type | pstee_clean | bg2ee | iwdee |
|---|---|---|---|
| ARE | 208 | 423 | 173 |
| CRE | 1,093 (4 are V1.1) | 4,735 | 1,062 |
| BAM | 2,704 | 17,188 | 20,764 |
| WAV | 2,903 | 17,877 | 4,913 |
| SPL | 168 | 1,648 | 1,226 |
| ITM | 730 | 2,867 | 1,857 |
| BCS | 2,222 | 4,358 | 1,367 |
| DLG | 854 | 2,884 | 212 |
| INI | 286 | 468 | 431 |
| PRO | 54 | 243 | 375 |

Rerun: `python -I research/tools/ie.py census GAME`. BG2:EE includes Throne of Bhaal and Black Pits 2. IWD:EE includes Heart of Winter and Trials
of the Luremaster (INFERRED from the area lists, check in stage 6).

## Our sandbox (stage 0.1, 2026-12-16)

`D:\pst-encounters\sandbox\pstee` — full copy of `pstee_clean` (3.11 GB, 2,325 files, SHA-256 of `Torment.exe` matches).
`engine.lua` says `engine_name="PST Encounters Sandbox"`, so its saves and settings go to
`Documents\PST Encounters Sandbox` and never near the owner's folder (verified by a 3,377-file before/after diff).
Launch test passed 2026-12-16. `ie.py` id: `pstee_sandbox`. This is the only game copy we may change.

**Since 2026-12-22 the sandbox is vanilla plus this mod**, to test what players without Forever get:

- The 31 Forever UI files in `override`, the old goblin port test and the Sigil Ambush logs are out. `dialog.tlk` is the clean copy's.
  The mod is installed on top (component 4).
- Forever's DLL (2026-12-20 build) is there only for logs, crash reports and scripted runs. Every feature is 0 in
  `pst_forever.ini`, and no Forever art is installed. This build is older than Forever's ambush crash fix (`1b35fd7`), so the crash still shows.
- `sbrun.py` turns on the two settings its test functions need for the run, then puts the ini back.
- Do not run `sb_forever.py` here: it installs the current Forever with its fix and UI files.
- The old setup is in `sandbox/parked_forever_2026-12-22`, with a copy of the sandbox saves in `documents_backup`.

## Other copies, not used

| Path | What |
|---|---|
| `E:\Planescape Torment - Enhanced Edition old 3.1.4` | PST:EE 3.1.4 with UB-Reloaded 2.5 |
| `D:\GOG Games\Planescape Torment - Enhanced Edition o9ld` | PST:EE 3.1.4, same exe as above |
| `E:\GOG Games\Planescape Torment Enhanced Edition\game` | PST:EE 3.2.2.0 Linux release |
| `E:\PST` | Classic PST 1.1 with Fixpack 4.13 and UB-Reloaded 2.5 |
| `E:\Black Isle\Torment` | Classic PST 1.1 with Fixpack 4.13 and Qwinn's UB 4.12 |
| `E:\Black Isle\Torment - Copy`, `D:\gemrb_mods\Torment_backup_v1.0` | Classic PST, no WeiDU mods (the second one has an older exe) |

No Baldur's Gate 1, Icewind Dale 2 or classic BG2/IWD install was found.
