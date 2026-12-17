# Testing an install

| Status | in progress |
|---|---|
| Stage | 8.3 |
| Built from | WeiDU docs, PST-UB-Reloaded TP2, sandbox |
| Done when | each example was run in the sandbox |

**Sandbox-run blocker:** no `weidu.exe` in the workspace or owner installs (searched 2026-12-17 —
see weidu_overview.md). The test matrix below is a plan; nothing in it has been run yet.

## Clean install, with UB, reinstall, uninstall

- Reference logs from the owner's live install (all VERIFIED files): WeiDU.log (order: UB #0,
  UB #60, Revoiced #0), SETUP-PST-UB-RELOADED.DEBUG (36 KB — every file operation),
  SETUP-PST_REVOICED.DEBUG.
- Our matrix (plan — not run):
  1. Clean sandbox (copy of pstee_clean — already exists, SHA-256 of Torment.exe matches).
  2. Install our mod; verify file-level checks below.
  3. Install UB-Reloaded 2.5 on top (owner's order) — verify no file collisions (inst_diff).
  4. Reinstall our mod without uninstall — verify the INI marker guard (area_patching.md).
  5. Uninstall — verify BACKUP restore (no leftover override files, chitin.key/WeiDU.log clean).
- Blocker: steps 2-5 need a WeiDU binary (owner provision or approval to run the setup exes —
  the exes are full-mod installers and would pollute the port-test sandbox).

## File-level checks

- `inst_diff.py` (new tool, research/tools/): compares pstee_clean vs the live install —
  override file sets (added/removed/size-changed) + chitin.key resource-type counts →
  mods/clean_vs_live.csv. Built 2026-12-17; see resource_conflicts.md for results.
- Post-install re-runs: `are.py check` (ARE cross-check), `spawn.py` (every INI section parses),
  `cre.py` (new CREs parse), `ie.py` census (resource counts before/after).
- Collision checks: new resrefs vs script_index.csv + `ie.py` names (no vanilla or mod-name
  collisions); new strrefs via tra (no manual TLK offsets).

## In-game smoke test

- Stage-2.1 port-test procedure (port_test.md — owner gate): the kit creature boots, renders,
  animates. That gate is still waiting on the owner.
- Extended encounter smoke (plan — not run):
  - new spawns appear in a **fresh** save and in an **old** save (Q7 verdict);
  - no crash on area transitions in/out of patched areas;
  - spec_var gates behave (kill → respawn cycle; old save with the global set → no double spawn);
  - BCS fires (script slot occupied — script_index shows the new script as `users`);
  - bestiary entry renders if we add one (BGEE.LUA patch — coordinate with UB-Reloaded's patches);
  - no visible projectile weirdness (Q3/Q67 — class-based projectiles).
- All of the above is pending the owner's sandbox run.