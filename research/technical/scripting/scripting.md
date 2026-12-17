# Scripting

| Status | in progress |
|---|---|
| Stage | 8 |
| Built from | IESDP, engine dumps, sandbox |
| Done when | every claim is tested on PST:EE or marked as not tested |

Engine-level sections filled from the stage-8 pass (2026-12-17): official PST:EE tables read
straight from the game (ACTION.IDS, TRIGGER.IDS, SCRLEV.IDS, EA.IDS), the CSpawn/CAIScript RE
(Linux 3.2.2.0, read-only `D:\pst-ee-forever`), the stage-1 script corpus (script_index.csv), and
the PST-UB-Reloaded 2.5 compatibility layer. In-game sandbox tests are blocked on the owner's
port-test run (stage 2.1).

## PST actions and triggers we need

- **ACTION.IDS is the official PST:EE BCS action table: 508 entries** (0 NoAction(),
  1 ActionOverride(O:Actor*,A:Action*), 2 AddWayPoint(P:WayPoint*), 3 Attack(O:Target*),
  5 BackStab(O:Target*)…). VERIFIED (file read, 2026-12-17). Encounter AI design must pick from
  this table, not from BG2/IWD action lists.
- **TRIGGER.IDS: 279 triggers** (0x0001 Acquired(S:ResRef*), 0x0002 AttackedBy(O:Object*,
  I:Style*AStyles), 0x0003 Help(O:Object*), 0x0004 Joins(O:Object*), 0x0005 Leaves(O:Object*)…).
  VERIFIED (file read).
- PSTEE renames vs classic PST (A7_Compatibility.tph — VERIFIED via mod source): NearSavedLocation
  → NearSavedLocationPST, CreatePartyGold → GiveGoldForce, FadeToBlack() → FadeToColor([20.0],0),
  Face(-1) → RandomFace(), RestParty(-1,10,0) → RestPartyEx(0,10,FALSE),
  StartSong(CHAR_X,[0.0],3) → PlaySong(9..15).
- `SetGlobalTimer(name,scope,value)` is buggy in PSTEE (computes from real time, not game time);
  UB-Reloaded works around it with SetGlobalTimerRandom(name,scope,min,max), min≈max. INFERRED
  still present in 3.2.2.0 (mod reports it; not re-tested by us).
- Triaging the 508 actions / 279 triggers down to the encounter-relevant set (aggro, flee, help,
  spellcast, pathing) is future work for stage 10+ design. Not done.

## Reading and writing story variables

- Globals are the story-state channel: SetGlobal/IncrementGlobal etc. script_index.csv tabulates
  globals_read/globals_set across the 2,582-script corpus. VERIFIED (data).
- global_values.csv (stage 4): 27,204 rows, 1,280 flagged negated — six match sites (DLG
  state/transition triggers, BCS if/then, G2N, COND2, G1) with `!` capture (conditions.py).
  VERIFIED.
- PSTEE Lua side: quest journal conditions compare `sv("VAR")` with ==/ >/</!= (GLOBAL scope
  only — the classic scope keyword is not supported by PSTEE); bestiary images read globals via
  Infinity_GetScriptVarInt. VERIFIED (A7_PSTEEFunctions.tph + Bestiary_pstee.tph).
- Quest journal conversion pattern: A7_ADD_QUEST_PSTEE turns a classic quests.ini definition
  (title/descAssigned/descCompleted/assignedChecks/completeChecks + condition keywords EQ/GT/LT/NE)
  into PSTEE Lua (buildQuestsTable createQuest/createEntry lines + onSetGlobal
  setEntryActive/setEntryDone lines), patched into BGEE.LUA with INDEX_BUFFER + INSERT_BYTES +
  WRITE_ASCIIE. VERIFIED (mod source).
- INI spawn gating uses the same globals: spec_var (+ op/val/inc) — see
  [spawning.md](../area_system/spawning.md). VERIFIED (CSpawn RE + data).

## AI scripts

**Q14 verdict (code level): a missing BCS file is silently ignored — empty script slot, no crash,
no fallback.** CSpawn::ExecuteSpawn loads each slot independently: non-empty resref →
CAIScript::Read → SetScript(level); CAIScript::Read resolves via dimmGetResObject(resref,
1017=BCS) and a missing file yields an empty script. There is no class/general fallback
convention in PST:EE. VERIFIED (code, Linux 3.2.2.0); in-game confirmation not run.

- Slot levels (SCRLEV.IDS + ExecuteSpawn): 0 OVERRIDE, 1 AREA, 2 SPECIFICS, 4 CLASS, 5 RACE,
  plus GENERAL/DEFAULT (AREA takes +1 in the level enum). INI `script_*` keys override the CRE's
  slots at spawn time. VERIFIED.
- `script_name` is a **string** (creature name; per ini_spawn.htm it also seeds the death
  variable), not a file. spawn.py wrongly treated it as a resref key — that produced 336 of the
  360 "missing scripts" rows in script_index.csv. The other 25 "missing" files are real but were
  missing in the original game too (legacy). VERIFIED (ini_spawn.htm + data + RE).
- Corpus: 2,582 referenced scripts (script_index.csv); 2,222 BCS files in PSTEE; 84 scripts call
  CreateCreature (top targets: Worm ×600, Patrol ×400, GeherlX ×360, Nupper1/Lemure1 ×168…).
  VERIFIED (data).
- What BG2/IWD scripts would need: PST's slot set (SCRLEV.IDS) and PST's action table
  (ACTION.IDS, 508) — no direct port. PSTEE target syntax is also one component shorter than
  classic PST (general `0` vs `0.0`, race `0.0` vs `0.0.0`, …) and faction/team targets use
  `Faction(LastTrigger,X)` / `Team(LastTrigger,X)` instead of `Help([0.X])` / `Help([0.0.X])`
  (A7_Compatibility.tph — VERIFIED). A ported creature without a PST BCS fights with default AI
  (empty slots) — safe but inert.

## Parley, flee, call for help

- Call for help: the Help **action** — PSTEE `Help([ANYONE])` vs classic `Help([0.X])`
  (A7_Compatibility — VERIFIED); trigger 0x0003 Help(O:Object*) exists too (TRIGGER.IDS —
  VERIFIED).
- Flee: an IE-family action; PST usage is not extracted — scripts.py does not tabulate action
  distribution across the corpus (future tooling). UNKNOWN.
- Parley (talking during combat): PST's social-combat design shows up in creature stance and
  scripting — e.g. UB-Reloaded's Tenement of Thugs fix makes thugs initially neutral so their
  aggro scripting and pickpocketing work (Tenements.tph — VERIFIED via mod source). Engine-level
  parley mechanics: not analyzed. UNKNOWN, playtest-gated.

## Scripts and turn-based combat

- TBC runtime RE (TBC_RESEARCH.md §10.2-10.3 — VERIFIED there): turn waits cap at 120 ticks
  while the caster has projectiles in flight and while onsets are pending, plus 25 ticks after an
  action ends (a projectile appears up to a second after the cast animation); a projectile of a
  waiting combatant does not move (WatchProjectiles hooks each projectile class); AIUpdate is
  vtable slot 3 for every projectile class.
- Free actions (TBC IsIdleAction list, verbatim): 0, 17, 30, 33, 36, 61, 63, 83, 84, 86, 130,
  151, 262, 269, 292, 311, 342, 346, 368. VERIFIED there.
- IsForcedCast actions 113/114/181/337 and UseItem action 34 (TBC §10.3, earlier read this
  session). VERIFIED there.
- Implications for our BCS: actions resolve on turn boundaries; projectile waits shape turn
  pacing (cap 120 ticks); timers must avoid the SetGlobalTimer real-time bug (use the
  SetGlobalTimerRandom workaround pattern). PST:EE turn-based mode = ENGINE_MODE 3 (TBC §6).
- Concrete turn-based BCS test cases: not written yet (sandbox blocked on stage 2.1).