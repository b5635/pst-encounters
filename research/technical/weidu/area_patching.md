# Patching areas

| Status | in progress |
|---|---|
| Stage | 8.3 |
| Built from | WeiDU docs, PST-UB-Reloaded TP2, sandbox |
| Done when | each example was run in the sandbox |

**Sandbox-run blocker:** no `weidu.exe` available (searched 2026-12-17 — see weidu_overview.md).
Patterns below are attested by PST-UB-Reloaded 2.5 on this exact engine build; our own examples
are not run.

## Adding an ARE actor

- ARE files are binary; `are.py` documents the PST:EE V1.0 layout (actor records with resref,
  position, script slots General/Class/Race/Default/Specific; sections found by header offset).
  VERIFIED (are.py).
- Precedent: UB-Reloaded patches AREs in binary for ~21 areas (DEBUG log: AR0109, AR1400, AR0207,
  AR0903, AR0101, AR0400, AR0700…). VERIFIED (log).
- The actor record stride is not documented in our notes yet — it must be derived from the are.py
  source before any ARE actor patch (TODO). Not done.
- Recommendation: avoid ARE patches. New spawns go through INIs (spawning.md) — they are re-read
  every load (Q7), override cleanly, and never touch binary layout. If a static placement change
  is unavoidable: derive the stride, patch on a sandbox copy, re-run `are.py check`.

## Adding a section to an existing INI without replacing it

- Override INI **replaces** the game INI wholesale: CMemINI::Load checks override first
  (CGameArea::Unmarshal, Linux 1BF2DD — VERIFIED via RE). An override INI containing only the new
  section would silently delete every vanilla section.
- UB-Reloaded's whole-file inlined replacement (`inlinedfile/AR0207.INI` → override — DEBUG log)
  works but breaks if the vanilla INI differs from the inlined copy. Anti-pattern for us.
- Safe pattern (not run — no WeiDU binary):
  1. `COPY_EXISTING ~AR0100.INI~ ~override~` — patch in place (copies the vanilla file on first
     install; on later installs it reads the existing override copy).
  2. `APPEND` the new `[section]` at the end — CMemINI reads sections by name, order does not
     matter (spawning.md attribute table).
  3. Guard against double-append on reinstall-without-uninstall: check for a unique marker line
     (e.g. a comment containing our mod tag) with INDEX_BUFFER before appending. See
     "Reinstalls must not add it twice".

## Making an INI for an area that has none

- AR3006D has no INI in either game (key diff, 2026-12-17 — VERIFIED). Create
  `override/AR3006D.INI` fresh — no copy step needed.
- Name it after the **ARE resref** (AR3006D.INI, not AR3006.INI): PST:EE keeps the area's own
  resref under ENGINE_MODE==3 (Q13 — CGameArea::Unmarshal 1BF2A2-1BF2DD). The embedded AR3006
  name at ARE+8 is only used by BGEE/IWD:EE.
- CMemINI::Load checks override before the BIF, so a brand-new override INI loads even with no
  base file (VERIFIED via RE).

## Reinstalls must not add it twice

- Uninstall → reinstall is safe: WeiDU BACKUP restores the vanilla file, and the next install
  starts from vanilla (weidu_overview.md — VERIFIED pattern).
- Reinstall **without** uninstall is the danger: `COPY_EXISTING` reads the existing override copy
  (patched!), and a second APPEND duplicates the section. Two guards (pick one; not run):
  - marker line + INDEX_BUFFER check before appending (idempotent install);
  - unique section names so a duplicate is detectable — and make the section's spec_var global
    gate re-runs harmless anyway (a second identical section with the same spec_var will respect
    create_qty/spec_qty semantics — CSpawn RE; not traced in depth).
- Vanilla-game updates are not a concern: PST:EE 3.2.2.0 is the build we target (game_versions.md).