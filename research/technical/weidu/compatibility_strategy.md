# Living with other mods

| Status | in progress |
|---|---|
| Stage | 8.3 |
| Built from | WeiDU docs, PST-UB-Reloaded TP2, sandbox |
| Done when | each example was run in the sandbox |

**Sandbox-run blocker:** no `weidu.exe` available (searched 2026-12-17 — see weidu_overview.md).
Verdicts below are from file evidence (inst_diff + tp2/tph/ini reads), not from a run.

## Prefix

- **Occupied namespaces (VERIFIED 2026-12-17, inst_diff + override listings):** `Q!` (UB-Reloaded
  markers + names), `CSTCPR*`/`CSTCSER`/`CSTCSUS`/`CRSTADMN` (UB Curst CREs), `SDTHUG*`/`SDMAGE`/
  `SDSENTRY` (vanilla CREs UB patches — same names, not new), `VV*`+`VT*` (Revoiced voices,
  18,095 WAVs), `PF*` + `PORTRT6/7.BMP` (Forever), `DZF*` (11 banter DLGs — attribution INFERRED
  UB Sounds), `AR0301.INI` + `F063`/`0xF063` (UB additions), `EYEVECNA`/`FTEETH`/`ITEETH`/
  `ARKRING`/`GSALVE` (UB items), `JRALUKN` (MOS).
- **Candidates confirmed unused** (inst_diff scan against every clean + live resource and mod
  file): `PSTX`, `ENCM`, `PEEC`, `XTOR`, `PSEN`. CONVENTIONS.md sets no prefix rule, so the
  choice is the owner's; **recommendation: PSTX** (short, unambiguous, unused). Not decided.

## UB-Reloaded before or after

- **We install after UB-Reloaded** (recommendation). UB patches vanilla files in place (15 AREs,
  11 area BCSs, 2 INIs, 38 CREs, IDS/2DA tables, BGEE.LUA). Installing after lets our
  INDEX_BUFFER/REPLACE_TEXTUALLY edits see UB's patched state — required if we ever touch
  BGEE.LUA (bestiary), ANIMATE.IDS, or a file UB patched.
- On shared files the rule is **merge, not replace**: UB's own pattern (REPLACE_TEXTUALLY on
  specific BGEE.LUA entries; APPEND-style additions) is the model. UB also ships the mutual-
  detection conventions we can reuse: unique `LABEL ~...~` per component + marker copies
  (`Q!*.xxx`) + `FORBID_COMPONENT`.
- The owner's live order is already UB (#0, #60) → Revoiced (#0) — WeiDU.log. We slot in after.

## PST:EE Forever

- Forever is **not WeiDU**: DLL proxy (version.dll + pst_forever.dll + config exe) + a
  `pst_forever/` folder + override PF* files + PORTRT6/7.BMP, unzipped over the game (README.txt).
  No TP2, no BACKUP, manual uninstall. VERIFIED (repo files + live listing).
- Our mod touches no DLL and no PF*/PORTRT* name → low overlap. The PF* UI overlays (HP/move
  bars, page buttons, sprint/trip icons) are engine-adjacent cosmetics — avoid resrefs and strrefs
  near them.
- **Version drift warning (VERIFIED, inst_diff):** clean's 31 Forever files are an OLDER Forever
  than live — PFSPRINT/PFTRIP/PFWITHDR.BAM differ (5,204 → 17,492 bytes). Never base anything on
  the clean copy's PF* files; the live install (v0.1.12+) is the Forever reference. The sandbox
  inherits the old copy — fine for port tests, wrong for UI comparisons.
- Dependency chain to note: Forever's voice features require Revoiced's VT*.WAV (pst_forever.ini).
  Not our problem, but a support question we may get.

## Uninstall and saves

- WeiDU mods (UB, Revoiced, us): BACKUP/restore covers uninstall. Saves made with a mod installed
  keep the mod's actors/globals; uninstalling removes the files while the save still references
  them. The engine tolerates missing resources at load (Q14: missing BCS = empty slot, no crash —
  VERIFIED for scripts); missing CRE/BAM for save actors is **UNKNOWN** — sandbox test planned
  (installation_testing.md).
- Forever: manual uninstall (delete version.dll, pst_forever.dll, the config exe, the
  pst_forever/ folder, override PF*.*, PORTRT6/7.BMP — README.txt). No save interaction.
- Our uninstall + old saves (plan): INI spawn sections vanish (the override INI goes), already-
  spawned actors persist in the save (actor state lives in the GAM — Q7 evidence), spec_var
  globals persist as harmless orphans. Full test in stage 10+ (sandbox blocked on stage 2.1).