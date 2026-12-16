# Environment

| Status | done |
|---|---|
| Checked | 2026-12-16 |

Windows 11 Pro 10.0.26200. GPUs: RTX 4060 Ti 16 GB, GTX 1660 Super 6 GB. Free space: C 32 GB, **D 52 GB**, E 7 GB. E is nearly full, so
the sandbox and caches belong on D.

## Where things are

| Path | What | Use |
|---|---|---|
| `D:\pst-encounters` | this project | write here |
| `D:\pst-ee-forever` | PST:EE Forever: hook DLL, turn-based combat, HD art, engine notes, named engine dumps | read only |
| `D:\pst-ee-forever\resources\re` | pseudocode of Torment.exe (Linux named, Windows mapped). Search: `python -P tools/re.py find|code|xref` from that repo | read only |
| `D:\pst-voiceover-engine` | voice project: `dialog-report-pst-ee.csv` (who says what), extracted dialogue | read only |
| `D:\gemrb` | GemRB fork with turn-based combat | reference for behaviour |
| `D:\gemrb_mods`, `E:\PST`, `E:\Black Isle` | classic PST installs with Qwinn's Fixpack and UB | mod research |
| `research\iesdp-master` | IESDP: file formats, opcodes, actions, triggers | main format reference |

Details: [game_versions.md](game_versions.md), [available_tools.md](available_tools.md), [source_material_inventory.md](source_material_inventory.md).

## Known risks

- All PST:EE copies share one Documents folder for saves and settings. The sandbox needs its own `engine_name` (PLAN.md 0.1).
- The Forever project's sessions start and close the live game through `tools\game_lock.ps1`. Do not run the live game from here.
