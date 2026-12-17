# Adding to scripts

| Status | in progress |
|---|---|
| Stage | 8.3 |
| Built from | WeiDU docs, PST-UB-Reloaded TP2, sandbox |
| Done when | each example was run in the sandbox |

**Sandbox-run blocker:** no `weidu.exe` available (searched 2026-12-17 — see weidu_overview.md).

## EXTEND_TOP and EXTEND_BOTTOM on area scripts

- Area scripts exist per area: area_index.csv `area_script` column (AR0100 → AR0100.bcs).
  VERIFIED (data).
- `EXTEND_TOP ~AR0100.BCS~` appends our block to the **top** of the area script (it runs first);
  `EXTEND_BOTTOM` appends to the **bottom** (runs last). Standard WeiDU for DLG/BCS extension
  (semantics per WeiDU docs; example not run — no binary).
- Compile precedent (UB-Reloaded Deionarra.tph, one line): `COMPILE ~%MOD_FOLDER%/Deionarra/dlg/
  Deionarra.d~` — WeiDU compiles .d source → .dlg. VERIFIED (mod source).
- Which end to use for encounter scripts: TOP for gating/priority hooks, BOTTOM for pure
  additions — design decision for stage 10+; not settled here.
- Real example (VERIFIED 2026-12-17 — inst_diff): UB-Reloaded adds 11 area scripts to the
  override — AR0100.BCS, AR0200.BCS, AR0207.BCS, AR0300.BCS, AR0400.BCS, AR0500.BCS, AR0600.BCS,
  AR0601.BCS, AR0701.BCS, AR0702.BCS, AR1400.BCS (area_index.csv `area_script` confirms these are
  the area scripts). WeiDU's EXTEND compiles the merged script into the override (docs-level);
  the vanilla original stays restorable through BACKUP.

## New scripts and their names

- New BCS: compile from .d (COMPILE — UB-Reloaded precedent) or ship .bcs directly; name under
  our prefix. Collision check against the corpus before naming: script_index.csv (2,582
  referenced scripts) + `ie.py` names BCS (2,222 files in PSTEE). VERIFIED (data).
- Q14 reminders: INI `script_*` keys take **resrefs**; `script_name` is a string (creature name,
  seeds the death variable — ini_spawn.htm). A missing BCS = silently empty slot (CAIScript::Read
  + dimmGetResObject 1017 — VERIFIED via RE) — safe but inert; there is no fallback convention.
- Ported BG2/IWD scripts do not transfer: PST's slot set (SCRLEV.IDS) and action table
  (ACTION.IDS, 508) differ; PSTEE target syntax is one component shorter than classic PST
  (A7_Compatibility — VERIFIED). Write new BCS against PST's tables.

## What can go wrong with Continue()

- `Continue()` chains into the script/state that ran before. With PST's empty-slot behavior (Q14),
  a Continue from a missing or empty script is a no-op — INFERRED from the RE (the chain was not
  traced end to end). Not tested.
- PSTEE renames (NearSavedLocationPST, GiveGoldForce, RestPartyEx, …— A7_Compatibility) mean a
  Continue'd block copied from classic-PST sources can fail silently on PST:EE action names.
  VERIFIED (rename table) / the silent-failure consequence is INFERRED.
- Timer interactions: the PSTEE SetGlobalTimer real-time bug (UB-Reloaded workaround
  SetGlobalTimerRandom) can desync Continue-based timing chains. INFERRED (mod reports the bug;
  we have not re-tested on 3.2.2.0).
- All three: playtest-gated (sandbox blocked on stage 2.1).