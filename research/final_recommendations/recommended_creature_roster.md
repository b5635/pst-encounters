# Creature roster

| Status | done |
|---|---|
| Stage | 12 |
| Built from | all stages |
| Done when | it answers brief 16 B |

Brief 16 B asks, per creature: why it belongs in Planescape, where it could appear, which original
game resources to use, whether its animation/sounds/abilities work, what adjustments are needed,
and its technical dependencies. The six ported families below answer all eight (details and full
stat rows in [../creature_porting/individual_creatures/](../creature_porting/individual_creatures/)
and [../creature_porting/recommended_creatures.md](../creature_porting/recommended_creatures.md)).
This is a **proposal** — the owner picks at G2a.

**The honest answer on "does it work" for all six:** animation — the mechanism is proven (port
test drew 5 sprite types incl. clay golem and yuan-ti x2; 16 ported sprites draw and fight in the
sandbox — Q1, RESEARCH_STATUS logs 2026-12-17/18), but none of these six exact sprites has been
drawn in PST yet; sounds — the ids exist in the source INIs (counts below), none heard in game yet
(the armor-hit sounds were "not yet heard in game", log 2026-12-18); abilities — melee and passive
abilities ride the engine and work; spells work only through PST's own 168 (rule), and two open
questions touch two families (Q9 HD look, Q11 casting sequences on ported bodies).

## Ported monsters

### 1. Skeleton Warrior (`0XEB10`, IWD)

- **Why it belongs:** the catacombs are the dead's country and PST's emptiest verdict-`add` ground
  (AR1402/1403/1405); skeleton lore is fully sourced (mm p315-317); the Mortuary's Dead Truce makes
  undead ground story-safe (factol p.50).
- **Where:** ENC-AR1403-01 spike-trap gallery (AR1403, 4x, off the trap cells).
- **Resources:** iwdee:LSKARMMS (xp 56, hp 7, AC 7, thac0 19, 1 attack); family 0XEB10 (22 IWD
  CREs, 15 sound ids); BG2 side 14 CREs for comparison.
- **Animation:** untested exact sprite; mechanism proven (Q1). **Sounds:** 15 ids, not heard yet.
  **Abilities:** melee only — engine-basic, works.
- **Adjustments:** script swap (SEES pattern, no See); name XQSKW; trash-tier stats as source.
- **Dependencies:** ported 0xEB10 files (INI/BAM/ANIMATE.IDS), bamshadow.tsv + Forever sync,
  mapgen pipeline, check.py.

### 2. Skeleton Monster (`0XEB00`, IWD)

- **Why it belongs:** same catacomb ground; the sealed crypt (AR1405) is empty today and the
  skeleton family is the region's own lore (mm p315).
- **Where:** ENC-AR1405-01 sealed crypt (5x, variable-gated); optional troll guardian add-on.
- **Resources:** iwdee:KTSKT1 (xp 65, hp 8, AC 7, thac0 19); family 0XEB00 (10 CREs, 15 sounds;
  the family's hp 200/xp 50000 maxima are story-unique outliers — not ported); casting-variant
  spell pool listed in the family row (SPWI105 etc.).
- **Animation/Sounds/Abilities:** as above; the optional casting variant needs the casters.lua
  runs + a SELF_HIT check for any blast-everyone spell.
- **Adjustments:** script swap; XQSKM; caster variant only if the owner picks it.
- **Dependencies:** as family 1, plus casters.lua/casters_own.lua/casters_approach.lua/rats.lua
  if a caster is built.

### 3. Skeleton Fiend (`0XEB20`, IWD)

- **Why it belongs:** the elite skeleton (AC -4, thac0 9, 2 attacks — above PST's own skeletons)
  gives the Mosaic Crypt a custodian worth sealing; mm p315-317; Boneguard is IWD's own elite type.
- **Where:** ENC-AR1402-01 crypt custodian (3x + PST HARGRI skeleton priest, 0xF03B).
- **Resources:** iwdee:BON8005 (xp 4000, hp 50, AC -4, thac0 9); family 0XEB20 (7 CREs, 18
  sounds); the priest uses PST's own HARGRI memorised pool (SPPR102/103/202/204/301/401).
- **Animation/Sounds/Abilities:** as above; the priest's Call Lightning (SPPR301) is a
  blast-everyone spell — SELF_HIT row required (CLAUDE.md; SPELL_AREAS.md).
- **Adjustments:** script swap (LDSHKSUM summon behaviour dropped — summon/gate is a PST gap);
  XQSKF; priest casts via HaveSpell+Spell with SetInterrupt, as 1500HARG.BCS does.
- **Dependencies:** as family 1, plus the mandatory caster test runs.

### 4. Greatcat Panther (`0X7F0A`, BG2)

- **Why it belongs:** big cats are book-native (mm "Cat, Great" p36; psmc1 p089 Malar-as-great-cat
  flavour); a stray that followed a portal into Sigil is the premise of the whole city; passive
  big-cat melee (bg2_64_mappings_draft.md resolution).
- **Where:** ENC-AR3013D-01 bookshelf stray (1x, feed-and-leave); optional Rubikon rotation add.
- **Resources:** bg2ee:CATJAG01 (xp 420, hp 33, AC 6, thac0 17, 3 attacks, S18/D11 — matches the
  draft's game-file note exactly); family 0X7F0A (15 BG2 CREs, 8 sounds); unique bodies
  (Guenhwyvar/Faldorn/Fell Cats) left behind (owner queue).
- **Animation/Sounds/Abilities:** as above; passive-by-default must hold in both modes (the
  HUNTER/WTASIGHT scripts are dropped, not ported).
- **Adjustments:** script swap; XQCMP; aggression = passive (design choice, candidate's
  noncombat path).
- **Dependencies:** as family 1.

### 5. Troll (`0X7F00`, shared — IWD rep)

- **Why it belongs:** mm p349; the Wells module's port hooks include Troll; regeneration is the
  family's signature and it survives the PST-spells-only rule as a passive item effect
  (family_report POC).
- **Where:** optional guardian for ENC-AR1405-01 (owner adds at G2a); no other candidate places
  one today.
- **Resources:** iwdee:CDTROLL1 (xp 1400, hp 50, AC 4, thac0 13, 3 attacks, items TROLL01/
  TROLLREG/TROLLIMM/TROLLBOO/MONHP1); family 0X7F00 (5 IWD CREs, 11 sounds); BG2 49 CREs
  (best version on max hp — comparison.md).
- **Animation/Sounds/Abilities:** as above; regeneration = passive item effect (verify in sandbox
  that TROLLREG's effect survives CRE conversion); chieftain variant casts from the priest pool
  (SPPR303 Prayer example, iwd draft) — design choice.
- **Adjustments:** script swap; XQTROL; chieftain optional.
- **Dependencies:** as family 1, plus caster runs if the chieftain is built.

### 6. Wizard Eye (`0X7F38`, IWD)

- **Why it belongs:** the Observer (psmc2) is Planescape's own spy; the sensorium scene
  (ENC-AR0603-01) teaches the multiverse without a fight; a 2-hp flying eye is a scene creature,
  not a threat.
- **Where:** optional for ENC-AR0603-01 sensorium vision; no combat placement.
- **Resources:** iwdee:WIZEYE — the family's only CRE (xp 0, hp 2, AC 6, 0 attacks; effects op268
  fog-of-war + op144 button; 3 sounds).
- **Animation/Sounds/Abilities:** as above; **op268 in PST:EE is the open question** — PST's
  visibility model is untested for that opcode (ENGINE_MODE 3, pstee_differences.md); sandbox test
  decides keep-or-drop. op144 (UI button) drops.
- **Adjustments:** script swap (hover, SEES, no attacks); XQWEYE; SPECTRAL_UNDEAD race — check it
  does not trip faction/Dead Truce interactions in the Festhall.
- **Dependencies:** as family 1, plus the owner's sandbox test for op268.

## Humanoids on PST bodies

PLAN rule 2: humans and humanoids are new CREs on PST's own bodies — no sprite ports. The
candidates already field them; the roster lists the bodies and places (all VERIFIED bodies from
`pst_bodies.csv` / `cre_full.csv`):

| Who | PST body / rep CRE | Place | Notes |
|---|---|---|---|
| Dustmen patrol | 0xF014 (0201GD1 Dustman Guard, xp 35) | Mortuary floors (AR0200-0206) | Dead Truce: they spare undead and expect the same (factol p.50); pair with Undead_Alert |
| Harmonium + Mercykiller paper-check | 0xF057 HGUARD (xp 3000), 0xF02B SCMKRS (xp 120) | ENC-AR0600-01 | the ward's own patrol rails; Call_MK already summons Mercykillers |
| Godsman smith | 0xF01F | ENC-AR0513-01 forge test | foundry lore (Factol's Manifesto) |
| Curst thug | 0xF054 CRSTTHG (xp 300) | ENC-AR0705-01 silo, ENC-AR3011A-01 dwelling | Curst_Murder ladder logic |
| Tiefling lodger | 0xF055 BVTIEFM (xp 175) | ENC-AR3008A-01 | tiefling bodies VERIFIED in-game (modgen group 14) |
| Curst townie traveller | 0xF00A | ENC-AR0903-01 | Carceri rumours (Planes-of-Conflict) |
| Ghoul envoy | 0xF01A GHOUL2 (xp 175) | ENC-AR1700-01 | dialogue extension at the area edge; the eight protected ghouls stay untouched |
| Xaositect squat | 0xF006 + 0xF05C | ENC-AR0306C-01 | the mod's Xaositects group already fields these (cage pp.100/113) |
| Hive thug stashes | 0xF006 BATHUG02 (xp 35) | ENC-AR0108-01, ENC-AR3013A-01, ENC-AR0300-01 | the city's own enforcers; no new resources at all |

Already in the mod (extend, don't re-port): cutthroats (1), collectors (2), hedge wizard with
animated armour/earth/air elementals (3), Xaositects (5), rat swarm (6), shadows night (8), ghouls
night (9), yuan-ti flesh traders (13), tieflings (14), necromancer skeletons (15), bounty hunters
with orogs (16) — `modgen.py`; the owner dropped groups 4/7/10/11/12 and fire elementals
(2026-12-18), and those stay dropped.