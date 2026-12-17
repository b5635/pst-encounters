# Resource formats

| Status | done |
|---|---|
| Stage | 8.1 |
| Built from | IESDP, engine dumps, sandbox |
| Done when | every claim is tested on PST:EE or marked as not tested |

One short section per format the project touches. PST:EE = GOG build 3.2.2.0, ENGINE_MODE==3.
Tools live in `research/tools/`; "IESDP" = the cached docs under `research/iesdp-master/`.
None of this was verified by playing the game (sandbox blocked on the stage-2.1 port-test run);
every claim is file-, code- or doc-level and carries its label.

## ARE

Area files. PST:EE = V1.0 (`are.py` corrected the IESDP are_v1 offsets against AR0400): actor
records (resref, position, script slots General/Class/Race/Default/Specific), doors (offset 0xA8,
count 0xA4), entrances (stride 0x68), containers (0xC0), animation (0x4C), notes (48 bytes, text
via dialog.tlk strref); section order varies (found by header offset); the explored mask lives in
the save, not the ARE. ARE+8 holds a referenced resref (AR3006A/C/D → "AR3006") that non-PSTEE
engines use for INI naming (Q13 — see
[pstee_differences.md](../infinity_engine/pstee_differences.md)). 208 areas, 1,135 actors.
Tool: `are.py` (all/check modes; cross-checks area_index.csv). Patch risk: binary; prefer the
INI/CRE channels; UB-Reloaded patches ~21 AREs already. IESDP: are_v1.htm (its V9.1 header does
not apply to PST:EE).

## CRE

Creature files. 1,093 in PSTEE (4 are V1.1). Tool: `cre.py` → creature_seed.csv (name, anim,
level, HP, AC, THAC0, XP, scripts) and cre_full.csv (every field). PST:EE vs classic PST header
offsets differ (A7_Compatibility.tph: script_name 0x324→0x280, dialog 0x370→0x2cc, attributes
0x2e0→0x96, dialog_radius 0x2dc→0x92) — VERIFIED via mod source; classic-PST patch offsets do not
apply. IESDP cre_v1.htm carries PST:EE-specific entries (.cache/cre_v1.txt). CRE `effects` =
passive modifiers only; active abilities ride ability items (Q65, stage 6). Patch risk: ported
CREs need animation/slot conversion first (stage-2 port kit).

## BAM

Animation frame data. 2,704 in PSTEE. `bam.py`: all 40,656 BAMs across the three games parse (PST
first-cycle decode clean on every file; BG2/IWD sampled 393 clean); `preview NAME` renders frame
sheets. Animation IDs are registered in ANIMATE.IDS (142 entries: 0xf000 Abishai_Black, 0xF101
STAR_Iron_Golem, …). Patch risk: none for us — we reuse PST animations; genuinely new animations
are F-file work (see [animation_installation.md](../weidu/animation_installation.md)).

## BCS

Creature scripts. 2,222 in PSTEE. `scripts.py` → script_index.csv (2,582 referenced scripts: who
runs them, globals read/set, CreateCreature targets). Missing-file behavior: silently empty slot,
no fallback, no crash (CAIScript::Read + dimmGetResObject 1017 — Q14). The 360 "exists=no" rows
are mostly a script_name artifact (Q14); 25 real missing files are missing in the original game
too (legacy). Patch risk: none if we add new scripts under our own prefix.

## DLG

Dialog files. 854 in PSTEE (3,950 DLGs indexed across the three games — `dlg.py`). WeiDU compiles
.d → .dlg (UB-Reloaded precedent). Patch risk: strref allocation; UB-Reloaded and PST Revoiced
both edit dialog/TLK strings.

## ITM

Item files. 730 in PSTEE. `itm_spl.py` → itm_spl_index.csv (res, game, type, version, name,
itemtype, spell_type, level, price, weight, stack, icon, ext_count, abilities, refs, problems).
Item abilities reference SPLs (refs column); ITM+0x2A is a projectile field (PROJECTL —
bolt01.itm / ignusfi.itm / ntoken.itm per PROJECTL.IDS comments). Patch risk: low for an
encounter mod; we install no items in the current scope.

## SPL

Spell files. 168 in PSTEE; 163 carry feature blocks (5 are header-only). Layout derived this
stage (`spl_effects.py` → spl_effects.csv: 2,185 FB rows, 82 distinct opcodes, range 0-383,
0 problems):

- Main header (114 B): name strref@0x08, flags@0x18 (bit10 hostile), type@0x1C (1 wiz / 2 priest
  / 4 innate), school@0x25, 0x24 "Min Level" UNUSED (all zeros) in PST, completion sound resref
  @0x10-0x17, spell level@0x34, ext offset@0x64, ext count@0x68, FB table offset@0x6A, cast-FB
  offset@0x6E, cast-FB count@0x70.
- Extended header (40 B): location@0x02, target@0x0C (1 living actor / 4 point), target_count
  @0x0D, range@0x0E, **level_required@0x10** (the ForceSpell minimum-caster-level gate —
  SPWI501/502 = 9, SPWI310 "Ax of Torment" = 5, TBC-verified), casting_time@0x12 (tenths of a
  round; ≥10 breaks AI casting — 0 of 163 PST spells reach it), times/day@0x14, fb_count@0x1E,
  **fb_offset@0x20 = an index into the FB table (×48), NOT absolute** (proved via the SPPR201
  chain), projectile@0x26 = PROJECTL.IDS number + 1 (off-by-one, 7 exact spell-name anchors).
- Feature block (48 B): opcode@0x00, target@0x02, power@0x03, p1@0x04, p2@0x08, timing@0x0C
  (3 delay-limited / 4 delay-permanent / 7 permanent-after-duration), dispel@0x0D, duration@0x0E,
  prob1/2@0x12/13, res@0x14, dice_maxlvl@0x1C, minlvl@0x20, save_type@0x24, save_bonus@0x28.
- `check` anchors all MATCH: SPWI201 op374 timing4 dur3 (TBC "3 ticks out"), SPPR201 op369 ×23
  dur5, op174 cast-FB dur15, SPWI501/502 lreq 9.
- Known tool bug: `itm_spl.py` parse_spl parses FB offsets as absolute — wrong (index semantics).
  itm_spl_index.csv exposes no FB rows, so stage-1.5 data is unaffected; spl_effects.csv is the
  correct FB extractor. itm_spl.py is a shared tool — do not edit; noted for the owner.
- IESDP: spl_v1.htm has no hex offset table (layout derived from files + TBC anchors). PST-only:
  the ext-header friendly bit (IESDP note).

## EFF

Effect records (inside CRE/ITM/SPL). CRE effects parsed by `cre.py` (passive modifiers, Q65).
EFF V2 + 0xA0 is a projectile override (PROJECTL-related). Opcodes: PST spells use 82 distinct
ones (spl_effects.csv); 7 are used by PST data but not flagged pst/pstee in IESDP front matter
(op12 HP:Damage 172 rows, op25, op41, op73, op109, op232, op278) — an IESDP curation gap; the
engine supports them. Patch risk: opcode behavior differences PST vs PSTEE (see
[pstee_differences.md](../infinity_engine/pstee_differences.md)).

## 2DA

Tabular rule tables. PST:EE loads its rule tables at startup (CRuleTables init, Linux sub_14F350:
RModCHR, RModRep, Reputati, NoDecode, Profs, ProfsMax, SKillRac, SkillDex, SkillBrd, SkillShm,
AbRaceRq, AbRaceAdj, AbClasRq, AbClsMod, AbDCScRq…). VERIFIED (code). No dedicated parser tool
yet (future work). Patch risk: global rule changes affect every creature; avoid.

## IDS

Text resource-index files with `//` comments. ~84 in PSTEE (full list via `ie.py` names). Key
ones: PROJECTL.IDS (81 entries, numbers 23-298 with gaps; SPL ext+0x26 = number+1 — off-by-one
VERIFIED; 26 entries have no PRO file; the original PST key had zero PRO resources), ANIMATE.IDS
(142 animation IDs), EA.IDS (7: 1 INANIMATE / 2 PC / 3 FAMILIAR / 4 ALLY / 128 NEUTRAL / 255
ENEMY…), SCRLEV.IDS (8 script levels: 0 OVERRIDE / 1 AREA / 2 SPECIFICS / 4 CLASS / 5 RACE…),
ACTION.IDS (508 BCS actions), TRIGGER.IDS (279 triggers), FACTION.IDS (17), TEAM.IDS (59),
SPECIFIC.IDS (186), SPLSTATE.IDS (149 PST spell states incl. HOPELESSNESS), MISSILE.IDS (289
missile types — relation to spell projectiles UNKNOWN). Patch risk: IDS edits affect resource
resolution game-wide; we add none.

## INI

Two distinct kinds: (1) spawn INIs (CMemINI sections; 182 original, all survive; PSTEE adds
AR3006.INI, which is inert — see [spawning.md](../area_system/spawning.md)); (2) F####.ini
animation-type definitions (103 files: F000 = Abishai, `animation_type=F000`, `attack1=cat1abs`…;
loaded by CGameAnimationType::Unmarshal / CGameAnimationTypePlanescapeCharacter::SetNewAnimation —
**not** spawn files). PSTEE loads `<ARE>.INI` (Q13). CMemINI::Load checks override first. Tools:
`spawn.py`, `are.py`. Patch risk: whole-file replacement semantics (copy+append; guard
reinstalls).

## WED

Region/edge data (stage-1.7 `map.py`: all WED/TIS/PVRZ parse, 0 problems). The WED resref is
embedded at ARE+8 (used by non-PSTEE engines for INI naming). area_index.csv `regions` column
counts WED regions per area. Patch risk: n/a — we do not edit geometry.

## TIS

Tileset files (`map.py`, 0 problems). Tile graphics referenced by WED/ARE. Patch risk: n/a.

## MOS

Not analyzed in stage 1 (no tool); PST:EE relevance UNKNOWN. Low priority.

## PVRZ

Compressed image resources (`map.py`, 0 problems). UI/tileset art. Patch risk: n/a.

## WAV

RIFF WAV sounds. 2,903 in PSTEE. PST Revoiced 1.0 replaces voices with 18,108 override WAVs
(COPY_LARGE) — the voice namespace is crowded; any sound additions must use unused resrefs. See
[sound_installation.md](../weidu/sound_installation.md).

## PRO

Projectile resources. 54 in PSTEE; the original PST 1.1 CHITIN.KEY contains **zero** PRO resources
(key parse, 2026-12-17: type 0x3fd count = 0) — all 54 are EE-era additions. IESDP pro_v1.htm
says "Applies to: BG2/BG2:ToB/BGEE" only — no PST page. TBC runtime RE: PST:EE projectiles are
C++ classes (CPsSpellCloudKill ignores the PRO's 10×75-tick repeat — S135, measured 2026-11-29).
Whether PST:EE reads any PRO at runtime = UNKNOWN (Q67 — see
[pstee_differences.md](../infinity_engine/pstee_differences.md)). BG2EE 243 / IWD:EE 375 PROs are
in use (those engines read them — game_versions census). Mod implication: shipping new PRO files
will not create new projectile behavior in PST:EE (INFERRED from the TBC class RE).

## VVC

Voice resource (VVC01 referenced in the port-test notes). Not analyzed; PST:EE layout UNKNOWN.
Low priority unless we port voices.

## GAM/SAV

Save games. Per-area state blobs; the INI/CSpawnFile is never serialized (Q7 evidence: Unmarshal
re-reads the INI every load); the explored mask lives in the save (are.py). No parser tool. Mod
implication: spawn changes affect old saves (spawning.md, Old saves). Patch risk: n/a
(engine-managed).

## CHR

Not analyzed; PST:EE role UNKNOWN (no tool, no cached IESDP page in this workspace).