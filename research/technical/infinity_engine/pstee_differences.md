# How PST:EE differs from BG2:EE and IWD:EE

| Status | done |
|---|---|
| Stage | 8.1 |
| Built from | IESDP, engine dumps, sandbox |
| Done when | every claim is tested on PST:EE or marked as not tested |

PST:EE = GOG build 3.2.2.0, x64; `pstee_clean` and the owner's live game share the same
Torment.exe (SHA-256 match — game_versions.md). "TBC" = the PST:EE Forever research project
(`D:\pst-ee-forever`, read-only); its runtime findings are marked VERIFIED there. In-game sandbox
tests are blocked on the owner's port-test run (stage 2.1); nothing below was verified by playing.

## Version and engine flags

- `CChitin::ENGINE_MODE == 3` marks PST:EE; mode!=3 = BGEE/IWD:EE behavior (TBC_RESEARCH.md §6).
  VERIFIED there; we rely on it for the INI-naming difference below.
- Engine-level PST:EE-specific behaviors documented in this project:
  - **INI naming**: PST:EE keeps the ARE's own resref for `<ARE>.INI`; BGEE/IWD:EE use the resref
    embedded at ARE+8 (CGameArea::Unmarshal, Linux 1BF2A2-1BF2DD — Q13, full story in
    [spawning.md](../area_system/spawning.md)). VERIFIED (code).
  - **ARE actor script slots** are General/Class/Race/Default/Specific, not the BG2
    combat/movement/team slots (are.py; SCRLEV.IDS). VERIFIED.
  - **CRE header offsets** differ from classic PST (A7_Compatibility.tph: script_name
    0x324→0x280, dialog 0x370→0x2cc, attributes 0x2e0→0x96, dialog_radius 0x2dc→0x92).
    VERIFIED (mod source).
  - **Quest journal and bestiary are Lua-driven**: BGEE.LUA / engine.lua / ui_bestiaryimage.lua.
    Quests go through buildQuestsTable()/onSetGlobal() instead of the classic quests.ini
    (A7_PSTEEFunctions.tph, A7_ADD_QUEST_PSTEE — converts classic quest definitions into PSTEE
    Lua entries; classic PST supports a scope keyword PST:EE does not). Bestiary entries are Lua
    tables with global-driven images (getBestiaryImage(), Infinity_GetScriptVarInt — UB-Reloaded
    Bestiary_pstee.tph). Classic PST uses quests.ini plus an engine-patched bestiary
    (Bestiary_pst.tph, x86 patches at exe offsets 0x232B40/0x362A20). VERIFIED (mod source +
    SETUP-PST-UB-RELOADED.DEBUG: BGEE.LUA copied to override).
  - **Script target syntax** differs: PSTEE `Faction(LastTrigger,SENSATE)` /
    `Team(LastTrigger,TEAM_1)` / `Help([ANYONE])`; classic `Help([0.SENSATE])` /
    `Help([0.0.TEAM_1])`; target strings carry one fewer component (general `0` vs `0.0`, race
    `0.0` vs `0.0.0`, class, specific, gender — one level shorter each). Coordinate parameters:
    PST `[x,y]` brackets, PSTEE two separate numbers. VERIFIED (A7_Compatibility.tph).
  - **`SetGlobalTimer(name,scope,value)` is buggy in PSTEE**: it computes the value from real time
    instead of game time; UB-Reloaded works around it with SetGlobalTimerRandom(name,scope,min,max)
    (min≈max). INFERRED still present in 3.2.2.0 (mod reports it; we have not re-tested).
  - **PARTY-join code path is dead** in PST:EE (TBC §6). VERIFIED there.
- Script command renames (classic → PSTEE, A7_Compatibility.tph): NearSavedLocation →
  NearSavedLocationPST, CreatePartyGold → GiveGoldForce, FadeToBlack() → FadeToColor([20.0],0),
  Face(-1) → RandomFace(), RestParty(-1,10,0) → RestPartyEx(0,10,FALSE),
  StartSong(CHAR_X,[0.0],3) → PlaySong(9..15) (Annah 9, Dak'kon 10, Morte 11, Nordom 12, Grace 13,
  Vhailor 14, Ignus 15). VERIFIED (mod source).

## Hardcoded spells and projectiles

- TBC (TBC_RESEARCH.md §10.2): `ForceSpell` fails silently below the SPL header's minimum caster
  level (Ax 5, Cloudkill and Cone of Cold 9); `ReallyForceSpellLevel` casts at a given level. Our
  SPL derivation confirms the gate lives at ext header level_required@0x10 (SPWI501/502 = 9,
  SPWI310 "Ax of Torment" = 5 — spl_effects.py check anchors MATCH). VERIFIED (both sides).
- A script is read again every 15 ticks while an action runs, and a different matching block replaces the queue
  (`CGameAIBase::ProcessAI`). A cast block that sets its own timer first and then plays `PlaySequence(2)` stops matching, so
  its spell is dropped. Put `SetInterrupt(FALSE)` before the timer and `SetInterrupt(TRUE)` after the spell. In a 45 s test
  the nine mod casters went from 8 spells to 24. VERIFIED (Forever's runtime log, 2026-12-22).
- `ReallyForceSpell` (181) skips the casting time: `CGameAIBase::ForceSpellPST` goes straight to the projectile for it, while
  `ForceSpell` (113) waits ROUND_LENGTH * speed / 8 ticks and plays the casting animation itself, so no `PlaySequence(2)` before
  it. Neither needs the spell memorised. In game: 0 ticks against 14 for a priest's speed 1 spell. VERIFIED (2026-12-22).
- `Spell` (31) uses up a memorised spell, also when the cast is cut short, and first walks into the spell's range (a necromancer
  420 px away needed over 100 ticks to start Vampiric Touch, a touch spell). VERIFIED in game (2026-12-22).
- `See(O)` is false when the target is not in the creature's field of view, beyond about 3 cells: `CGameSprite::EvaluateStatusTrigger`
  (lin 4F6690) asks `CVision::InView` with its facing. `LOS(O,N)` has no such check and ignores invisibility. VERIFIED in the
  code; in game, the trigger without that check saw party members that `See` in a script did not (2026-12-23).
- `Enemy()` takes hold after the script pass, so with `Continue()` behind it the later blocks still see a neutral creature with no
  enemies. An idle creature gets a pass every 16 ticks; while an action runs the next one can be 256 ticks away
  (`CGameAIBase::ProcessAI`, lin 191D80), so a `MoveToObject` picked by mistake goes all the way. VERIFIED (2026-12-23).
- `Spell` waits for the caster's round (casting aura) by itself, standing still: no timer is needed between spells. VERIFIED in
  game (2026-12-23).
- Call Lightning (radius 120 px), Ice Knife (60) and Force Missiles (72) hit everyone round the target, the caster too
  (Forever's `docs/SPELL_AREAS.md`). A Bounty Hunter Priest (36 HP) next to its target took 43 from its own bolt. `Range(O,N)`
  counts 16x12 px cells and is true up to N + 1. VERIFIED (2026-12-22).
- The casting voice (Forever's chants) goes by the CRE's GENDER.IDS byte at 0x275. A new body on a template keeps the
  template's gender. VERIFIED (2026-12-22, XQNECR on the Dustman female body).
- Cloudkill/Ax/CoC hit only enemies of the caster (PST hardcoded projectiles — TBC §10.2).
  VERIFIED there.
- Projectile classes found by TBC runtime RE: Swarm Curse = CPsSpellSwarmCurse; clouds/Pacify/
  Tasha's = CProjectileArea; Cloudkill = CPsSpellCloudKill (one cinematic sweep — the PRO's
  10×75-tick repeat is unused, S135 measured 2026-11-29); Pacify = hardcoded CPsSpellPacify target
  selection (first 2-8 non-good, non-undead, level≤6 creatures in radius 2160 — NOT the clicked
  target; SPELL_TEST_PLAN.md); cinematic spells CPsSpellAbyssalFury / CelestialHost /
  Conflagration / DeathBolt (EEEX_FINDINGS.md). VERIFIED there.
- Data side (spl_effects.csv, 2026-12-17): of 573 ext headers — 231 carry no projectile (field 0/1
  sentinel), 147 resolve to a PROJECTL entry **with** a PRO file, 100 resolve to an entry
  **without** a PRO (engine hardcoded/generic class — e.g. Swarm Curse SPWI212), and 95 point at
  PROJECTL numbers that do not exist at all (Cloudkill 230→229 missing, CoC 243→242, Blade Storm
  232→231, Rune of Torment 300→299, Blacksphere 301→300, PRAYERB/G 456/457, the SPIN/SPPR series)
  — the engine falls back to hardcoded or no projectile (TBC class RE covers Cloudkill/Ax/CoC).
  VERIFIED (data) + VERIFIED there (fallback for the tested spells).

## PRO files

"54 exist, the engine notes say none. Which is it?" — both, read precisely:

- The original PST 1.1 CHITIN.KEY contains **zero** PRO resources (key parse, 2026-12-17: type
  0x3fd count = 0). VERIFIED.
- PSTEE data ships 54 PRO files (game_versions census). VERIFIED.
- IESDP pro_v1.htm applies to BG2/BG2:ToB/BGEE only — there is no PST page. VERIFIED (doc).
- TBC_RESEARCH.md:434 "PST:EE has no PRO files" is best read as: **PST:EE projectiles are not
  PRO-driven** — the engine uses C++ projectile classes, and S135 measured that CPsSpellCloudKill
  ignores the PRO's repeat data. VERIFIED there.
- The 54 files are therefore data artifacts of the original-PST design: PROJECTL.IDS + SPL
  projectile fields still reference them (147 ext headers resolve to a PRO; 35 distinct PROs are
  reachable from SPL fields; 19 are not — 13 orphans (spin101/102/103/107, sppr105, spwi204/215/
  402/408/501/505/702, mobskull) + bolt01/ignusfi/ntoken (ITM projectiles per IDS comments) +
  spwi305b (sub-spell meteor) + ghost/stormbld (stale numbers 60/61 superseded by the EE
  renumbering). VERIFIED (data).
- **UNKNOWN (Q67)**: whether PST:EE reads any PRO at runtime (e.g. trap projectiles spwi001-010,
  Chromatic Orb spwi101). Test: sandbox — cast and observe projectile rendering vs PRO data.
  Not run (stage 2.1 gate).
- Mod implication: new custom PRO files will not create new projectile behavior in PST:EE
  (INFERRED from the TBC class RE + S135). Design encounters around class-based projectiles.

## IDS and 2DA files with other meanings

- **PROJECTL.IDS off-by-one**: SPL ext+0x26 stores the IDS number + 1 (the same off-by-one as
  BG2 — IESDP spl_v1 BG2 note; confirmed for PSTEE by 7 exact spell-name matches: SPWI101
  24→23 spwi101, SPWI108 222→221, SPWI212 218→217, SPWI603 231→230, SPWI406 228→227, SPWI604
  246→245, SPWI010 299→298). VERIFIED.
- **Conversion artifacts**: 24 unique spell:field pairs point at PROJECTL numbers that do not
  exist (gaps at 203/204, 215/216, 225, 229, 231, 235, 242/243, 246/247, 258, 262/263, 265,
  267/268, 287, 299+…). INFERRED: EE renumbered PROJECTL but left some SPL fields on old numbers
  (or added fields without IDS entries). The IDS `//` comments can be stale (e.g. "61 stormbld
  used by spwi702.spl" — spwi702 actually points at 232→231, missing). VERIFIED (data) /
  INFERRED (cause).
- **2DA rule tables**: PST:EE loads its rule tables at startup (CRuleTables init, Linux
  sub_14F350 — RModCHR/RModRep/Profs/SkillDex/AbClasRq…). VERIFIED (code). No tool yet.
- Other IDS with surprising content: EA.IDS (creature attitude byte — 7 entries), SCRLEV.IDS
  (script levels — 8), MISSILE.IDS (289 missile types; relation to spell projectiles UNKNOWN),
  SPLSTATE.IDS (149 PST spell states incl. HOPELESSNESS), SPECIFIC.IDS (186 creature specifics),
  FACTION.IDS (17), TEAM.IDS (59), ACTION.IDS (508), TRIGGER.IDS (279). VERIFIED (file reads,
  2026-12-17).

## Effects (opcodes) that are missing or behave differently

- PST spells use 82 distinct opcodes (spl_effects.csv), all within the PSTEE range 0-383. No
  opcode used by a PST spell is missing from PST:EE (0 problems across 2,185 FB rows). VERIFIED.
- 7 opcodes used by PST data but not flagged pst/pstee in IESDP front matter: op12 HP:Damage
  (172 rows), op25 Poison, op41 Sparkle, op73 Damage Mod (52), op109 Hold (41), op232 Color Glow
  Dissipate (25), op278 Shroud of Flame. IESDP curation gap — the engine supports them (PST's own
  data uses them). VERIFIED (data + flag_gap_summary).
- ForceSpell minimum-level gate: silent failure below ext level_required (TBC §10.2 + our anchors).
  VERIFIED.
- SetGlobalTimer real-time bug (see above). INFERRED.
- PST-only SPL ext-header friendly bit (IESDP spl_v1 note). VERIFIED (doc).

## Open questions

| Q | Question | Stage |
|---|---|---|
| Q67 | Does PST:EE load any of the 54 PRO files at runtime (trap projectiles spwi001-010, Chromatic Orb spwi101), or is every projectile class-based? Test: sandbox — cast and observe rendering vs PRO data. Not run (stage 2.1 gate). | 8.1 |