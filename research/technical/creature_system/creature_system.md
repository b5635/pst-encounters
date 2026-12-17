# How creatures work

| Status | in progress |
|---|---|
| Stage | 8.2 |
| Built from | IESDP, engine dumps, sandbox |
| Done when | every claim is tested on PST:EE or marked as not tested |

Engine-level sections filled from the stage-8 pass (2026-12-17): code-level evidence from the
Linux PST:EE 3.2.2.0 disassembly (read-only `D:\pst-ee-forever`), the stage-1 parsers, and the
PST-UB-Reloaded 2.5 mod source. In-game sandbox tests are blocked on the owner's port-test run
(stage 2.1); sections that need playtesting say so. Creature *content* research (which creatures,
stats, families) is stages 5-7 — see creatures/porting_triage.md.

## CRE fields that matter in PST:EE

- `cre.py` parses every field of all 1,093 PST CREs (4 are V1.1) → creature_seed.csv +
  cre_full.csv. VERIFIED (data).
- PST:EE vs classic PST header offsets differ (A7_Compatibility.tph — VERIFIED via mod source):
  script_name 0x324→0x280, dialog 0x370→0x2cc, attributes 0x2e0→0x96, dialog_radius 0x2dc→0x92.
  Classic-PST patch offsets do not apply to PST:EE.
- ARE actor script slots are General/Class/Race/Default/Specific — not the BG2
  combat/movement/team slots (are.py; SCRLEV.IDS levels 0 OVERRIDE / 1 AREA / 2 SPECIFICS /
  4 CLASS / 5 RACE…). VERIFIED.
- CRE `effects` = passive modifiers only; active abilities (rays, breath, spell-like) ride
  ability items (SelectedAbility) + class scripts (Q65, stage 6 — VERIFIED for Beholder/death
  tyrant; generalize with care).
- EA field = the creature attitude byte per EA.IDS (7 entries: 1 INANIMATE / 2 PC / 3 FAMILIAR /
  4 ALLY / 128 NEUTRAL / 255 ENEMY…). creature_seed.csv counts: 128:NEUTRAL ×999, 255:ENEMY ×78,
  2:PC ×5, 1:INANIMATE ×5, 4:ALLY ×2, 0:? ×4. VERIFIED (EA.IDS + data); the engine's exact
  in-combat attitude semantics are not disassembled (UNKNOWN).

## EA, faction and team

- EA: see above. The 0:? rows (4 creatures) have no EA.IDS entry — leftover or custom value
  (UNKNOWN).
- Factions: FACTION.IDS lists 17 (0 UNALIGNED, 1 UNKNOWN, 2 DUSTMEN, 3 GODSMAN, 4 SENSATE…).
  Stage 6 recovered the six factol names (factions_in_game.md). VERIFIED (IDS + stage 6).
- Teams: TEAM.IDS lists 59 (2 DUSTMAN, 3 DABUS, 4 HARLOTS, 5 THUGS…). INI spawns can be team-
  gated (AR1600 `team_4_spawn`). VERIFIED (IDS + spawn_index).
- PSTEE script target syntax for factions/teams differs from classic PST (A7_Compatibility:
  `Faction(LastTrigger,SENSATE)` vs `Help([0.SENSATE])`; `Team(LastTrigger,TEAM_1)` vs
  `Help([0.0.TEAM_1])`). VERIFIED (mod source).

## XP

- The CRE xp field is tabulated for all 1,093 PST creatures (creature_seed.csv). VERIFIED (data).
- Which field pays out on death and who receives it (killer's party?) — IESDP cre semantics;
  not disassembled and not playtested. PARTIALLY VERIFIED (doc) / UNKNOWN (engine).
- PST-specific XP quirks (if any): UNKNOWN — playtest-gated.

## Death, loot, corpses

- Death variables: `script_name` (an INI string attribute) also seeds the creature's death
  variable per ini_spawn.htm. VERIFIED (doc); engine link not traced.
- Loot = CRE inventory (ITM resrefs in cre_full.csv). VERIFIED (data).
- Corpse/remains behavior: not analyzed. UNKNOWN.
- All of this section is playtest-gated (sandbox blocked on stage 2.1).

## Dialogue and barks

- CRE dialog field: PSTEE offset 0x2cc (classic 0x370 — A7_Compatibility); dialog radius 0x92
  (classic 0x2dc). VERIFIED (mod source).
- 854 DLGs in PSTEE; 3,950 indexed across the three games (`dlg.py`). Stage 4 built
  first_meetings_dlg.csv (130 hard-protect / 100 soft-protect entries). VERIFIED (data).
- Bark triggering (ambient one-liners): not analyzed. UNKNOWN.

## Bestiary entries and the turn-based portrait card

- **PST:EE bestiary is Lua**: BGEE.LUA entries keyed by desc strrefs, with optional
  global-driven images — getBestiaryImage() reads a global via Infinity_GetScriptVarInt and picks
  `imageKnown<N>` (UB-Reloaded Bestiary_pstee.tph — VERIFIED via mod source). UI.MENU carries the
  Lua UI logic; the mod replaces getBestiaryImage() wholesale.
- UB-Reloaded restores/adds entries by patching BGEE.LUA with REPLACE_TEXTUALLY (examples:
  desc0=3598 → desc1=64131 + global='Annah'; desc0=3534 → global='Dhall'; …). VERIFIED (mod
  source).
- Classic PST uses a different mechanism (Bestiary_pst.tph — x86 engine patches at 0x232B40 /
  0x362A20). VERIFIED (mod source); not relevant to us except as lineage.
- Mod implication: a ported creature that should appear in the bestiary needs a BGEE.LUA entry +
  strref allocation — the same surface UB-Reloaded patches, so install order/merge matters
  (see [compatibility.md](../../mods/compatibility.md)). The turn-based portrait card itself:
  not analyzed (UNKNOWN).

## AI script slots

**Q14 verdict (code level):** missing BCS files are silently ignored — no crash, no fallback,
empty script slot. Evidence: CSpawn::ExecuteSpawn loads each slot independently — if the resref
is non-empty it calls CAIScript::Read → SetScript(level); CAIScript::Read resolves through
dimmGetResObject(resref, 1017=BCS) and a missing file yields an empty script. There is **no**
class/general fallback convention in PST:EE. VERIFIED (code, Linux 3.2.2.0); in-game confirmation
not run.

- Slot levels (SCRLEV.IDS + ExecuteSpawn): OVERRIDE, AREA, SPECIFICS, CLASS, RACE, GENERAL,
  DEFAULT (AREA takes +1 in the level enum). INI `script_*` keys override the CRE's slots.
- `script_name` is a **string** (creature name; also seeds the death variable per ini_spawn.htm),
  not a file — spawn.py wrongly included it among resref keys, which produced 336 of the 360
  "missing scripts" rows in script_index.csv. The other 25 "missing" files are real but were also
  missing in the original game (legacy). VERIFIED (ini_spawn.htm + data + RE).
- Corpus: 2,582 referenced scripts (script_index.csv); 2,222 BCS files exist in PSTEE.
- Ported-creature implication: BG2/IWD BCS scripts will not run against PST creatures as-is
  (different slot set, different action set — ACTION.IDS 508 entries). A ported creature without
  a PST BCS simply fights with default AI (empty slots) — safe but inert. New BCS must be written
  (or converted) against PST's actions; see [scripting.md](../scripting/scripting.md) and
  [script_integration.md](../weidu/script_integration.md).

### Q12 — which PST spells can AI use

Mechanical facts from spl_effects.csv (163 spells with feature blocks; 5 header-only), 2026-12-17:

- **Casting time is never an AI hazard**: 0 of 163 spells have casting_time ≥ 10 (the IESDP
  "breaks AI casting" threshold). VERIFIED (data).
- **Minimum-caster-level gate**: 43 spells have ext level_required ≥ 5 (full list in the CSV;
  highlights: Cloudkill/Cone of Cold 9, Blacksphere/Confusion/Force Missiles 7, Heal 11,
  Antimagic Shell/Globe/Howl/Chain Lightning Storm 12, Meteor Storm/Deathbolt/Ignus' Fury/
  Mechanus Cannon 16, Celestial Host/Conflagration/PW:Kill/Rune of Torment 18, BSTORM 14).
  ForceSpell fails silently below the gate (TBC §10.2 + our anchors) — a ported low-level caster
  given a high-level spell will do nothing. VERIFIED (data + TBC).
- **Targets** (ext header): 103 spells target a living actor, 37 a point, 15 self, 2 party,
  6 have no ext header. Point-targeted (37) are the safe AI-friendly damage/control set;
  self-targeted (15) buffs are trivially AI-safe. VERIFIED (data).
- **Saves**: every one of the 163 spells has at least one save-required feature block — no
  spell is save-free end to end. VERIFIED (data).
- **Hardcoded targeting quirks** (TBC runtime RE, not data): Pacify picks its own targets
  (first 2-8 non-good non-undead level≤6 in radius 2160, not the clicked target); Cloudkill/Ax/CoC
  hit only enemies of the caster. Ported casters using these get the hardcoded behavior, not
  point-target behavior. VERIFIED there.
- PST's own creatures casting spells: known_spells is tabulated in cre_full.csv (stage 6 used
  it for caster variants), but scripts.py does not extract CastSpell/ForceSpell targets from
  BCS — "which spells PST AI already casts" is not indexed yet (future tooling; noted in the
  log). UNKNOWN.