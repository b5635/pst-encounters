# Ways to put a creature on the map

| Status | done |
|---|---|
| Stage | 8.2 |
| Built from | IESDP, engine dumps, sandbox |
| Done when | every claim is tested on PST:EE or marked as not tested |

Evidence note: engine claims cite the Linux PST:EE 3.2.2.0 disassembly (queried through the
read-only `D:\pst-ee-forever` checkout). That is code-level verification against the exact build
we ship against. Nothing here was verified by playing the game — in-game sandbox tests are blocked
on the owner's port-test run (stage 2.1), and each section says so where it matters.

## ARE actors

- PST:EE areas are ARE V1.0 (`are.py` corrected the IESDP are_v1 offsets against AR0400,
  2026-12-16). All 208 areas parse; 1,135 actor records in total. VERIFIED (are.py).
- Actor records carry the CRE resref, map position, orientation, and per-actor script slots
  General/Class/Race/Default/Specific — **not** the BG2 combat/movement/team slots (are.py header;
  matches SCRLEV.IDS levels). VERIFIED (are.py + SCRLEV.IDS).
- Actor bit 0: IESDP says "CRE attached (0=yes, 1=no)"; in all 1,135 PST:EE actors bit 0 behaves
  differently (are.py header note). PARTIALLY VERIFIED (pattern across every actor; engine
  semantics not disassembled).
- Section order in the file varies; every section is found by its header offset. Door offset 0xA8,
  door count 0xA4; the explored mask lives in the save, not the ARE. Entrance stride 0x68,
  container 0xC0, door 0xC8, animation 0x4C, note 48 bytes (text via dialog.tlk strref).
  VERIFIED (are.py).
- ARE actors are the static placement. Spawn points are tracked per area in area_index.csv
  (`are_actors`, `are_spawn_points`; e.g. AR0100: 33 actors, 0 spawn points). INI sections can
  place creatures at named points (`points`, `point_select` columns in spawn_index.csv; example
  AR0100 row `spec=[0.0.0.0.0.0.103]`). VERIFIED (data).
- UB-Reloaded 2.5 patches AREs in binary for about 21 areas (SETUP-PST-UB-RELOADED.DEBUG: AR0109,
  AR1400, AR0207, AR0903, AR0101, AR0400, AR0700 …; area_index.csv `changed_in_live_install`
  column tracks the per-area result). VERIFIED (DEBUG log).
- Recommendation: do not hand-edit AREs. New spawns go through INIs (next section); ARE edits only
  when a static placement change is unavoidable, and then via the are.py offsets on a test area.

## INI spawn sections

- **Q13 verdict (code level):** PST:EE reads `<ARE resref>.INI` — CGameArea::Unmarshal (Linux
  1BF2A2-1BF2DD) keeps the area's own resref as the INI name when ENGINE_MODE==3. BG2:EE/IWD:EE
  (ENGINE_MODE!=3) instead substitute the resref embedded at ARE+8 (the WED/parent name — the
  IESDP rule). In-game confirmation not run. VERIFIED (code).
- Consequences for modders (VERIFIED from key/data diffs, 2026-12-17):
  - All 182 original INIs survive in PSTEE; PSTEE adds AR3006.INI plus the 103 F####.ini
    animation files (286 INI total).
  - AR3006.INI is inert in PST:EE: no AR3006.ARE exists, so nothing loads it under the ARE-name
    rule (the Vlask gang it describes is live via AR3006A.INI).
  - Lettered areas load their own INI: AR0103C.ARE → AR0103C.INI (Q6: the lettered INIs are the
    spawn + resurrection files of the lettered ARE).
  - AR3006D has no INI in either game — a mod adding spawns there must create AR3006D.INI
    (override works: CMemINI::Load checks override first, Linux 1BF2DD).
- Every attribute the engine reads (keys registered by CSpawn::Read per the RE; documented in
  ini_spawn.htm; all 1,089 sections in spawn_index.csv parsed with 0 failures): `trigger`,
  `group`, `interval`, section name, `cre` (+ cre_exists/cre_missing validation), `create_qty`,
  `spec_qty`, `spec_var` (+ `spec_var_op`/`spec_var_val`/`spec_var_inc`), `spec` (point list),
  `dialog`, `scripts` (the `script_*` keys), `ai`, `points`, `point_select`, `booleans`
  (find_safest_point, check_view_port), `extras`. VERIFIED (data: every section parses;
  semantics: CSpawn RE + ini_spawn.htm).
- `script_name` is a **string** (creature name; per ini_spawn.htm it also seeds the death
  variable), not a resource — every other `script_*` key is a resref. Q14 detail in
  [scripting.md](../scripting/scripting.md). VERIFIED (ini_spawn.htm + CAIScript::Read RE).
- INI files are re-read from disk on every area load (see Old saves). CMemINI::Load checks
  override before the BIF, so an override INI **replaces** the game's INI wholesale — to add a
  section you must copy the original first (see [area_patching.md](../weidu/area_patching.md)).
  VERIFIED (CGameArea::Unmarshal RE; UB-Reloaded replaces whole INIs from inlined files — DEBUG
  log, AR0207.INI).

## Timed events

**Q4 verdict: PST:EE runs every `events=` group, not only the last one.** CSpawnFile::Execute
(Linux 44B000) iterates all groups parsed from the INI; ParseData (Linux 448170) stores every
group. The IESDP note that only the last group is used does not exist in this build's code.
VERIFIED (code, Linux 3.2.2.0); in-game confirmation not run.

- The first tick of a timed group only stamps the time; the group then fires on its interval.
- Data: spawn_index.csv shows multiple groups per area (AR1600 has 9, including one repeated
  `team_4_spawn` — harmless because spec_qty gates re-spawns). VERIFIED (data).
- Mod implication: multiple timed groups in one INI are safe in PST:EE; there is no need to merge
  into a single "last" group.

## Scripted CreateCreature

- 84 BCS scripts call CreateCreature (script_index.csv `creates` column of the 2,582-script
  corpus). Top targets: Worm ×600, Patrol ×400, GeherlX ×360, Nupper1 ×168, Lemure1 ×168,
  AbishaB1 ×120, Sarge ×102, AbishaG1 ×96. VERIFIED (data).
- Examples: 0400ABSH / 0400CUT2 spawn Damthug1-3 (abishai ambush); 0110CUT1 spawns Annah
  (cutscene); 0500GILT spawns Sarge + Patrol (quest guards). VERIFIED (script_index).
- Q5 (open): the 64 Rubikon maze rooms have no creature in ARE or INI, so their constructs must
  come from scripts (INFERRED); spawn.py also found 60 orphan INI sections no group runs — more
  script-spawn candidates. UNKNOWN until a sandbox trace.
- CreateCreature-spawned creatures appear through the same actor path as INI spawns
  (CSpawn::ExecuteSpawn handles the INI side; the script side was not separately traced), and
  persist with the save until the area resets. PARTIALLY VERIFIED (not traced).

## Respawn variables

- `spec_var` (+ `spec_var_op`/`val`/`inc`) is the INI respawn gate: a section runs only while its
  global condition holds (CSpawn::Execute checks spec_var on each tick — .cache/re_execspawn.txt).
  VERIFIED (code) for the check itself; operator semantics per spec_var_op values as tabulated in
  spawn_index.csv.
- Live examples: AR0100 `GLOBAL::0100_Respawn` (dabus respawn), AR3006 `GLOBAL::Spawn_Vlask`,
  AR0109 `GLOBAL::Barr_Dead`, commented-out `GLOBAL::0109_Respawn`. VERIFIED (data).
- Stage 4 already tabulated the respawn case systems:
  [area_states.md](../../planescape/story_state/area_states.md) — three VERIFIED case systems plus
  a 20-system event-spawn table built from spawn_index spec_var.
- Mod rule (recommendation): every new spawn section gets its own spec_var global (never reuse a
  vanilla global) so old saves and story state stay consistent and re-runs cannot double-spawn.

## Old saves

**Q7 verdict: yes — new INI sections appear in areas the player has already visited, including
old saves.** Evidence (CGameArea::Unmarshal, Linux 1BF2A2-1BF2FF): on every area load the engine
destroys the cached CSpawnFile at area+0x1110 and re-reads the INI from disk via CMemINI::Load
(1BF2DD); the INI is never serialized into the GAM. An override INI added by a mod therefore takes
effect the next time the area loads, even in a save made before the mod was installed.
VERIFIED (code); in-game confirmation not run.

- Creatures that already spawned are unaffected: actor state lives in the save and spec_var
  globals persist, so a gated section that already ran stays ran.
- Practical consequence: installing the mod mid-game is safe for spawns, but a section whose
  spec_var global is already set in an old save will not fire there. Test fresh and mid-game saves
  in the sandbox before shipping. (Test plan, not yet run.)

## Comparison and recommendation

| Mechanism | What it is | Best for | Risk |
|---|---|---|---|
| ARE actors | static placement in the area file | nothing new — vanilla placements only | binary edits; UB-Reloaded already patches ~21 AREs |
| INI spawn sections | conditional/timed spawns, re-read every load (Q7) | our encounters — the main channel | override replaces the whole INI; copy+append and guard reinstalls |
| BCS CreateCreature | story/scripted spawns (84 scripts today) | cutscene/quest creatures only | not area-load driven; invisible to spawn_index |

Recommendation (input for stage 10+ mod design):

1. New encounters = new INI sections in an override INI named `<ARE>.INI` (the PST:EE rule, Q13).
   Areas with no INI (e.g. AR3006D) get one created; lettered areas use the lettered name
   (AR0103C.INI).
2. Copy the original INI to override first, then append — never ship a hand-rebuilt INI.
   UB-Reloaded's whole-file replacement (inlined AR0207.INI) is the anti-pattern: it breaks if the
   vanilla INI differs. See [area_patching.md](../weidu/area_patching.md).
3. Gate every section with its own spec_var global; respect the stage-4 do_not_touch protect
   lists (130 hard-protect dialog flags).
4. Multiple timed groups are fine (Q4). Avoid the AR1600 duplicate-group edge.
5. Do not collide with UB-Reloaded's Curst additions (CSTCPR1-3, CSTCSER, CSTCSUS, CRSTADMN…) —
   see [existing_mods.md](../../mods/existing_mods.md).
6. Everything above is code/data-verified on 3.2.2.0; the in-game half (sandbox spawn tests,
   old-save test) waits on the owner's port-test run.