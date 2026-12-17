# TP2 commands we need

| Status | in progress |
|---|---|
| Stage | 8.3 |
| Built from | WeiDU docs, PST-UB-Reloaded TP2, sandbox |
| Done when | each example was run in the sandbox |

**Sandbox-run blocker:** no `weidu.exe` in the workspace or owner installs (searched 2026-12-17).
Examples are quoted verbatim from PST-UB-Reloaded 2.5 / PST Revoiced 1.0 (both confirmed installed
on PST:EE 3.2.2.0 — WeiDU.log + DEBUG log) and are marked not run. See weidu_overview.md.

## Copying and patching

- `COPY_EXISTING ~src~ ~override~` — patch in place; reads the override copy first if one exists,
  else the BIF. Multi-file form (Tenements.tph, VERIFIED via mod source):
  `COPY_EXISTING ~SDMAGE.CRE~ ~override~ ~SDSENTRY.CRE~ ~override~ ~SDTHUG1.CRE~ ~override~ …`
- `COPY_EXISTING ~src~ ~override/NAME.ext~` — copy/rename into override. UB-Reloaded's marker
  pattern, every component: `COPY_EXISTING ~SCALPEL.itm~ ~override/Q!DTRUTH.xxx~` — the purpose
  is not documented in the mod source; INFERRED: an install marker for cross-mod detection
  (.xxx = an extension the engine ignores). VERIFIED (pattern) / INFERRED (purpose).
- `COPY_LARGE ~folder~ ~override~` — bulk copy: Revoiced `COPY_LARGE ~PST_Revoiced/audio~
  ~override~` (18,108 WAVs). VERIFIED (tp2).
- Whole-file replacement from an inlined file (UB-Reloaded, DEBUG log):
  `Copied [.../pst-ub/inlinedfile/AR0207.INI] to [override/AR0207.INI]` — the anti-pattern for
  INIs (breaks if vanilla differs); see area_patching.md.
- `BUT_ONLY` — restrict a patch block to files that exist (Bestiary_pstee:
  `COPY_EXISTING ~UI.MENU~ ~override~ … BUT_ONLY`). VERIFIED (mod source).
- `REPLACE_TEXTUALLY ~regex~ ~replacement~` — text surgery; Bestiary_pstee patches BGEE.LUA
  entries (`REPLACE_TEXTUALLY ~^\([ %TAB%]*\)\(desc0=3598,.*\)~ ~\1\2%WNL%\1desc1=64131,…~`).
  VERIFIED (mod source).
- Surgery primitives (A7_ADD_QUEST_PSTEE + Bestiary_pstee + Q_EnginePatcher): `INDEX_BUFFER`
  (find text/pattern), `DELETE_BYTES`, `INSERT_BYTES`, `INSERT_FILE`, `WRITE_ASCIIE`,
  `WRITE_BYTE`, `WRITE_EVALUATED_ASCII`, `READ_ASCII`, `READ_BYTE`, `STRING_LENGTH`,
  `INNER_PATCH`, `INNER_PATCH_SAVE`, `INNER_ACTION`, `PATCH_IF`, `PATCH_FOR_EACH`, `PATCH_PRINT`,
  `FAIL`, `EVAL`, `TEXT_SPRINT`, `OUTER_SET/OUTER_TEXT_SPRINT`, `OUTER_PATCH`, `SPRINT`, `TO_UPPER`.
  VERIFIED (mod source).

## Reading and writing binary fields

- Binary writes at computed offsets: Q_EnginePatcher computes a hex-offset string by repeated
  division (byte = offset / 1048576 … WRITE_BYTE 0x2..0x7) then `WRITE_EVALUATED_ASCII`.
  VERIFIED (mod source).
- Project rule: offsets come from our own parsers (are.py / cre.py / itm_spl.py), never from
  IESDP alone — IESDP offsets are wrong for PST:EE (the are_v1 V9.1 header does not apply; CRE
  header offsets differ from classic PST — A7_Compatibility.tph). VERIFIED (are.py + mod source).
- Exe patching (classic PST only): Q_EnginePatcher does pattern-search/replace inside the exe with
  a SOURCE_SIZE version gate (Sounds.tph: "Game version identified as 4CD/2CD v1.1"). We avoid exe
  patching entirely for PST:EE — data-level only (recommendation).

## Adding to 2DA, IDS and text

- Correction (2026-12-17, inst_diff): the mods DO patch IDS and 2DA — the live override adds
  ANIMATE/SONGLIST/SONGS .IDS and DEATH/ITEMDIAL/MAPNAME/SONGLIST .2DA. ANIMATE.IDS gains
  `0xF063 cl_4_Alufiend_Female` (UB-Reloaded's Alu-fiend animation — VERIFIED by diff).
  SONGLIST/SONGS and the four 2DAs: attribution not pinned (Forever or UB's Sounds component).
  The earlier "UB patches no 2DA/IDS" claim came from an incomplete DEBUG scan — the file diff
  (mods/clean_vs_live.csv) is the authority.
- Standard WeiDU for what we may need (semantics per WeiDU docs; examples not run — no binary):
  `EXTEND` adds rows to a 2DA; `APPEND` adds text to the end of a text file; new strings via tra
  files + `@N` references (WeiDU appends them to dialog.tlk at install — the Revoiced
  `LOAD_TRA ~PST_Revoiced/tra/voices.tra~` + `STRING_SET 5 @5` pattern shows both halves: tra for
  new strings, STRING_SET for editing existing ones). VERIFIED (Revoiced tp2) / docs-level for
  the rest.
- We add no IDS entries (PROJECTL/ANIMATE etc. are engine-wide tables; see formats.md).

## Functions worth reusing

- **A7_Compatibility.tph** (UB-Reloaded utils, 126 lines) — the pst/pstee compatibility layer:
  CRE offset pairs, script-command renames, faction/team target syntax, target-component counts,
  coordinate syntax, the SetGlobalTimer workaround table. Reuse the *pattern* (write our own
  equivalent — we target PST:EE only, so the classic-PST half collapses). VERIFIED (mod source).
- **A7_PSTEEFunctions.tph** — `A7_ADD_QUEST_PSTEE` (classic quests.ini definition → PSTEE Lua
  journal entries in BGEE.LUA) and `FIND_FREE_ANIM_SLOT` (scan 0xF000-0xFFFF for the first
  missing `%hex%.ini`). VERIFIED (mod source).
- **Q_VARMacros.tph** (5,908 B) — variable macros (Qwinn lineage); not read in detail this pass.
  Noted for the owner.
- **Q_EnginePatcher.tph / Q_Pattern_Maker** — classic-PST exe patching; do not reuse (we avoid
  exe patches). VERIFIED (mod source).
- **HANDLE_CHARSETS** (TRA UTF-8 conversion with per-language charset tables) — reuse if we ship
  translations; otherwise a single English tra suffices. VERIFIED (tp2 usage).

## Each with a tested example

- Not run: no WeiDU binary available (see blocker above). Every command above is attested by a mod
  that installed cleanly on this exact engine build (3.2.2.0) — WeiDU.log lists UB-Reloaded #0/#60
  and Revoiced #0; the DEBUG log records each operation; the override folder shows the results
  (Q!*.xxx markers, CRSTADMN.CRE, AR0109.ARE, BGEE.LUA, 18k+ WAVs). Sandbox execution of our own
  examples is deferred until the owner provides weidu.exe or approves the test path.