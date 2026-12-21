# Installing sounds

| Status | in progress |
|---|---|
| Stage | 8.3 |
| Built from | WeiDU docs, PST-UB-Reloaded TP2, sandbox |
| Done when | each example was run in the sandbox |

**Sandbox-run blocker:** no `weidu.exe` available (searched 2026-12-17 — see weidu_overview.md).

## Files and references

- PSTEE ships 2,903 WAVs (game_versions census). VERIFIED.
- PST Revoiced 1.0 replaces **every** voice in the game: `COPY_LARGE ~PST_Revoiced/audio~
  ~override~` (18,108 override WAVs — game_versions) + `LOAD_TRA ~PST_Revoiced/tra/voices.tra~` +
  hundreds of `STRING_SET n @m` TLK edits. VERIFIED (tp2).
- PST:EE Forever voice features depend on Revoiced: its pst_forever.ini notes "Needs the voice
  files of PST Revoiced (VT*.WAV in the game's override folder)" for menu/quest/journal/bestiary
  voice-over. VERIFIED (pst_forever.ini).
- UB-Reloaded's Sounds component ("Restored Party Comments and Banters") patches the **classic**
  exe (x86 injection into UseContainer()/spellbook paths, gated by 2CD/4CD SOURCE_SIZE); the
  PSTEE path is data-level. VERIFIED (Sounds.tph + DEBUG log).
- Sound reference points: DLG sound entries, CRE attack/death sounds, animation attack keys
  (F000.ini `attack1=cat1abs` — animation INIs reference sound resrefs). VERIFIED (F000.ini +
  formats.md).

## Renaming against clashes

- Occupied namespaces (VERIFIED 2026-12-17): Revoiced = the whole voice space (18k WAVs; VT*.WAV
  per Forever's note); Forever = `PF*` (29 files in the clean override: PFACTHG.BAM …
  PFWITHDR.BAM, PFSND*.WAV ×5) + PORTRT6/7.BMP; UB-Reloaded = `Q!*.xxx` markers + its own
  CRE/DLG names; vanilla PST = 2,903 WAVs.
- Our sound additions: take an unused prefix (owner decision — see compatibility_strategy.md) and
  collision-check against clean + live installs with `ie.py` names / the inst_diff script
  (installation_testing.md). Not run yet.

## Taking them from the player's own game

- Project policy (owner, 2026-12-20 — struck the earlier rule): the mod ships the BG2/IWD art and
  sounds it needs: `mod/pst_encounters/ports/` (509 BAMs, 15 INI, 114 WAVs) and
  `mod/pst_encounters/sounds/XQWAYLAY.WAV`, version-controlled in the repo and packaged by
  `.github/workflows/weidu-package.yml` with WeiDU pinned to 2.49. The earlier policy ("raw game
  files stay local — the mod ships no game art or sounds") is struck.
- Superseded note (never used): ported-creature sounds extracted **at install time** from the
  player's own installs (`E:\Baldur's Gate II - Enhanced Edition`, `E:\Icewind Dale Enhanced
  Edition` — game_versions.md) via WeiDU COPY from an absolute source path, component skipped
  (REQUIRE_PREDICATE FILE_EXISTS) when a source install is missing; the same idea covers BAMs of
  genuinely new animation types (animation_installation.md). WeiDU-docs-level semantics; the
  example was never run (no binary), and the mod bundles its own copies instead.
- Note: PST Revoiced's 18k WAVs mean the live install's override is ~99% sound files — our diff
  tooling must separate bulk voice copies from real content changes (inst_diff.py does).