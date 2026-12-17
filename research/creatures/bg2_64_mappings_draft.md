# BG2 family → PST-spell mappings (stage 6.4 draft)

status: in progress
date: 2026-12-16
companion to [iwd_64_mappings_draft.md](iwd_64_mappings_draft.md) (the IWD half of the same pass)

## Method + relationship to the IWD draft

Same method as the IWD draft: per family, list the signature abilities (cited mm/game = **VERIFIED**),
then per ability pick **map** (nearest of the 168 `pst_spells.csv`, cite the spl resref; the choice =
**INFERRED**) / **dropped** (no PST analogue) / **passive** (not a spell — regeneration, immunities,
mounted attacks). Lore-first; rule 6 = PST spells only, nothing ported.

The cross-game join in [cross_game_families.csv](cross_game_families.csv) is by **anim_id**, but the
same creature can use a different sprite per game (IWD Sahuagin `0XE261` vs BG2 Sahuagin `0X7F09`;
IWD Umber Hulk `0XE0D0`/`0XE25B` vs BG2 Umber Hulk `0X7F11`). So carry-over is matched by **creature
type**, not anim_id. **26 of the 61 BG2 families are the same creature type as a lore-backed IWD
family already mapped in the IWD draft** — those carry over (BG2 CREs add role/size variants, not new
abilities; a BG2-specific caster variant would need its own check). Mapped so far (2026-12-16): **2 genuinely new BG2-only** (Otyugh, Kuo-Toa Large) + **9 filled from
the mm stat-pass gaps** (Salamander Fire, Demilich, Giant Fire + Water Weird, Ettin, Shrieker, Shambling Mound, Greatcat Leopard, Snake) + **7 filled from the psmc stat pass**
(Salamander Frost, Deva Monadic, Solar, Wizard Eye, Orog ×3 — see below). That leaves **4 needing
a lore lookup first** (all with no cached book source — owner judgment), **6 animals**, and **4 rule-4 specials**.

## New BG2-only mappings (2)

### Otyugh — `0X7F08` — mm p283 (image-verified) [VERIFIED]
Signature abilities (mm p283 special attacks/defenses): **Grab** (ridged tentacles), **disease** (on
its bite), **never surprised**.
- Grab (tentacles) → **passive** (mounted attack, not a spell)
- disease (bite) → **dropped** as a spell — no PST disease analogue in the 168-spell pool; it is a
  special attack, so at most a passive contamination effect if ported [INFERRED]
- Never surprised → **passive**
- **Net: no PST-spell mapping.** Port as a melee/contamination monster; its telepathy + lair-guarding
  lore is flavour, not mechanics.

### Kuo-Toa Large — `0X7F28` — mm pp215-216 (image-verified) [VERIFIED]
BG2 family = Kuo-toan Captain/Leader/Monitor/Prince + Master Whip (role variants of one creature).
mm abilities: tribal melee (dagger/spear/harpoon/net), **immune to poison and paralysis** (prose
p216); ruled by priest/thief kings. The BG2 Large family carries **no spell-like abilities** in the
family data.
- melee warriors → **passive**
- poison/paralysis immunity → **passive**
- priest/thief-king variant → if a BG2 priest variant ever casts, map to a PST priest spell or drop;
  none flagged in this family [INFERRED]
- **Net: no PST-spell mapping in the BG2 Large family.**

## Newly mapped from the mm stat-pass gaps (3 families, 2026-12-16)

The mm stat records for these three families are now transcribed and image-verified (see
[creature_lore_database.json](../dnd/creature_lore_database.json): `mm-salamander`, `mm-demilich`,
`mm-fire-giant`).

### Salamander Fire — `0XE900` — mm p103 (image-verified) [VERIFIED]
Signature abilities (mm p103): **heat damage** (spear + body, 1-6 extra), **tail constriction**
(2-6 + heat), **immune to fire**, **immune to sleep/charm/hold**, **only hit by +1 or better weapons**
(or 4+1-HD+ creatures), **+1 damage per die from cold**, AC split (upper 5 / lower 3).
- heat + constriction → **passive** (natural attacks, not spells)
- immunities, "+1 to hit", cold weakness, AC split → **passive**
- **Net: no PST-spell mapping** (a melee/heat monster).
- Note: the same mm lore unblocks the IWD salamander families. The frost salamander `0XE910` has no mm
  entry; its psmc3 stat block was transcribed 2026-12-16 (`psmc3-frost-salamander`) — see round 3 below.

### Demilich — `0X7F0E` — mm pp222-223 (image-verified) [VERIFIED]
Signature abilities (mm pp222-223): **howl** (death ray, 20-ft radius, save vs death or die
permanently), **gem soul-trap** (5-8 gem teeth drain life essence), **curse** (always hit / never
save / no XP), **energy-storing dust form** (unturnable), skull AC -6 / 50 hp.
- howl (death ray, save vs death) → **map** to Power Word: Kill `SPWI909` — the nearest PST death
  effect; the howl is an area death ray vs PW:Kill's single-target instant kill [INFERRED]
- gem soul-trap → **dropped** (no PST analogue)
- curse → **dropped** (no clear PST curse analogue in the 168-spell pool; re-check at the 6.3 second
  pass) [INFERRED]
- dust form (energy store, unturnable) → **passive**
- **Net: 1 map (howl → PW:Kill `SPWI909`, INFERRED); rest dropped/passive.**

### Giant Fire (Fire Giant) — `0X7F3E` — mm p137 (image-verified) [VERIFIED]
Signature abilities (mm p137): **hurling rocks** 2-20 (2d10) to 200 yards, **immune to nonmagical
fire/heat** (and red dragon breath), **resistant to magical fire** (-1 hp/die), **oversized weapons**
(double man-sized damage + STR bonus), **shamans/witch doctors** cast priest spells (Elemental /
Healing / Charm / Protection / Divination / Combat spheres).
- hurling rocks → **passive** (natural ranged attack, not a spell)
- fire immunity/resistance → **passive**
- shaman priest casting → **map** to a PST priest spell or **drop** if a BG2 shaman variant exists
  (design choice); no casters flagged in the family data [INFERRED]
- **Net: mostly passive; a shaman variant (if present) maps to PST priest spells.**
- Note: this family also carries the story NPC Yaga-Shura → **leave that CRE behind** (ground rule).

## Newly mapped from the mm stat-pass gaps (round 2: 6 families, 2026-12-16)

The mm stat records for these six families are now transcribed and image-verified (see
[creature_lore_database.json](../dnd/creature_lore_database.json): `mm-water-weird`, `mm-ettin`,
`mm-shrieker`, `mm-shambling-mound`, `mm-cat-great`, `mm-snake`). Three more former "mm stat-pass
gaps" (Greatcat Panther, Wizard Eye, Dancing Sword) turned out to have **no mm entry** and moved to
the no-mm-entry list below.

### Water Weird — `0XEF10` — mm p104 (image-verified) [VERIFIED]
Signature abilities (mm p104): **drowning pull** (looks like common water; those hit save vs
paralyzation or are pulled into the water, then save each round or drown), **serpentine form** (over
2 rounds, attacks as a 6 HD creature), **resistances** (only 1 hp from piercing/slashing, half fire,
cold = slow), **re-forms in 2 rounds** at 0 hp, **purify water kills**, **50% chance to usurp a water
elemental**.
- drowning pull + serpentine form → **dropped** — no PST analogue (PST gap list: no aquatic/grapple
  spells; a paralyzation save is not a hold spell) [INFERRED]
- resistances, re-form, usurp → **passive**
- **Net: no PST-spell mapping** (a water ambush monster).

### Ettin — `0XE010` — mm p135 (image-verified) [VERIFIED]
Signature abilities (mm p135): **two clubs** (2d8/3d6) or fists (1d10/2d6), **surprised only on a 1**
(two heads), **infravision 90 ft**.
- melee attacks → **passive**
- two-heads surprise rule, infravision → **passive**
- **Net: no PST-spell mapping** (a pure melee giant).

### Shrieker — `0XEA00` — mm p120 (image-verified) [VERIFIED]
Signature abilities (mm p120): **no attack**; special defense **Noise** (the shriek — an alarm, not a
weapon).
- shriek → **dropped/passive** — a natural noise with no PST spell analogue (in the port a
  sound/ability effect, not a ported spell)
- **Net: no PST-spell mapping** (a harmless alarm fungus).

### Shambling Mound — `0X7302` — mm p293 (image-verified) [VERIFIED]
Signature abilities (mm p293 + pp294-295): **entangle/suffocation** (hit by both arms → entangled,
suffocate in 2d4 rounds unless it breaks free), **immune to blunt / half piercing-slashing / immune to
fire / cold half-none**, **lightning grows it +1 HD**, **regrows limbs / heals in damp foliage**,
**-3 to surprise rolls**.
- entangle/suffocate → **dropped** — no clean PST analogue (PST gap list: no polymorph/grapple; an
  "Ensnare"-type entangle would need checking) [INFERRED]
- resistances, lightning growth, regeneration → **passive**
- **Net: no clean PST-spell mapping; the entangle is the one judgment call (owner review).**

### Greatcat Leopard — `0X7F0B` — mm p36 "Cat, Great" (Leopard column, image-verified) [VERIFIED]
Signature abilities (mm p36): **bite + 2 rear claws** (1-3/1-3/1-6, rear claws 1-4), **surprised only
on a 1**.
- melee attacks, surprise rule → **passive** (a pure animal)
- **Net: no PST-spell mapping** (passive animal).
- Note: the mm "Cat, Great" entry has NO Panther column — **Greatcat Panther `0X7F0A` has no mm
  entry** (a panther is mentioned only in passing on p56); it stays needs-lore.

### Snake — `0X7F13` — mm p320 (image-verified) [entry VERIFIED / columns resolved 2026-12-16, flags remain]
The mm "Snake" entry is a 9-variant table (Amphisbaena, Boalisk, Constrictor ×2, Heway, Poison ×2,
Sea Giant, Spitting) with shared traits (solitary, day, carnivore, neutral, MR nil, **fear fire -6
morale**). **CRE check done 2026-12-16** (bg2ee cre_full.csv, anim 0x7F13): the sprite carries Snake
(1 HD, AC 10), Giant Snake (5 HD, AC 3-5, 2 attacks), **Boalisk** (8 HD, AC 5, THAC0 17, chaotic evil
— name-matches the mm Boalisk column), Speaking Snake (4 HD) and quest Snake/Spirit Snakes. So the
column comparison vs mm p320 (2026-12-16): Speaking Snake (4 HD / AC 5 / THAC0 17 / 420 xp) =
**Poison (Giant) column exactly**; SNAKEG01 "Giant Snake" (5 HD / AC 5 / THAC0 17 / 650 xp) =
Spitting or Constrictor (Giant) — ambiguous, flagged; the Boalisk CRE (8 HD / 41 hp / 1,400 xp) is
beefier than the mm Boalisk column (5+1 / 975, Elder 2,000) — BG2 customization on a name-matched
column; GORSNAKE (100 hp / AC 3 / THAC0 0 / 22,000 xp) + quest spirit snakes = custom/quest, no mm
column; basic Snake (1 HD / AC 10) = custom baseline.
- poison (venom) → **dropped** (no clean PST poison analogue — gap list)
- constriction (grab) → **dropped** (grapple, no PST analogue)
- gaze / hypnotic stare / spit poison → **dropped/passive** (no PST analogue)
- fear fire → **passive**
- **Net: no clean PST-spell mapping (venom and constriction both PST gaps); column assignment
  resolved 2026-12-16 via the mm p320 comparison, with the SNAKEG01 ambiguity and the Boalisk
  stat-bulking flagged for owner.** [INFERRED]

## Carry-over from the IWD draft (26 families)

These BG2 families are the same creature type as a lore-backed IWD family; the ability→PST-spell
judgment lives in [iwd_64_mappings_draft.md](iwd_64_mappings_draft.md) under the creature named.

| BG2 family (anim_id) | creature type | IWD reference |
|---|---|---|
| Troll `0X7F00` | Troll | IWD Troll (regeneration → passive) |
| Beholder `0X7F02`, Beholder Small `0X7F15` | Beholder | IWD Beholder (rays mostly dropped) |
| Imp `0X7F03` | Imp / mephits | IWD Imp (mm p201-206) |
| Golem Clay `0X7F07`, Golem Iron `0X7F04` | Golems | IWD Golem Clay/Iron (mm p166-167) |
| Elemental Fire `0X7310` + Small `0X7311` + Purple `0X7312` | Fire Elemental | IWD Elemental Fire (mm p100) |
| Elemental Air `0X7320` + Small `0X7321` | Air Elemental | IWD Elemental Air (mm p99) |
| Elemental Earth `0X7300` + Small `0X7301` | Earth Elemental | IWD Elemental Earth (mm p99) |
| Efreeti Noble `0X7F41` | Efreeti | IWD Efreeti (mm p126) |
| Minotaur `0XE070` | Minotaur | IWD Minotaur (mm p252) |
| Lizard Man Elite `0XE500` | Lizard Man | IWD Lizard Man Elite (mm p227) |
| Myconid Red `0XE600`, Myconid Blue `0XE610` | Myconid | IWD Myconid (mm p264) |
| Skeleton Warrior `0XEB10`, Monster `0XEB00`, Fiend `0XEB20` | Skeletons | IWD Skeletons (mm p315-317) |
| Yuan-Ti `0XED00`, Yuan-Ti Elite `0XED10` | Yuan-ti | IWD Yuan-ti (mm p369) |
| Sahuagin `0X7F09`, Sahuagin Large `0X7F23` | Sahuagin | IWD Sahuagin (mm p306) |
| Umber Hulk `0X7F11` | Umber Hulk | IWD Umber Hulk (mm p352, gaze → Confusion) |

Note: carry-over families may hide BG2-only caster/role variants (e.g. a Sahuagin priest carrying
BG2 priest spells). The family data flags none for these rows, but the 6.3 representative CRE per
family should be spot-checked before Phase B.

## Newly mapped from the psmc stat pass (round 3: 7 families, 2026-12-16)

Image-verified psmc/mm stat blocks appended to the lore DB (`psmc3-frost-salamander`, `psmc1-deva`,
`psmc1-solar`, `psmc2-observer`, `mm-orog`). PST mappings below are INFERRED pending owner review:

- **Salamander Frost `0XE910`** → psmc3-frost-salamander (psmc3 p045 / print 44). Cold aura (1d8/round
  within 20 ft) + cold claws/bite; immune to cold, +1 hp/die from fire, 1 hp/turn above freezing. PST
  has cold spells (Ice Knife SPWI207, Cone of Cold SPWI502, Fire and Ice SPWI506, Stygian Ice Storm
  SPWI705) but no aura analogue: the aura is a passive/innate creature effect, not a ported spell
  (rule 6). **Net: no PST-spell mapping** (passive aura + melee). [INFERRED]
- **Deva Monadic `0X7F3C`** → psmc1-deva (psmc1 p007 / print 6; three-column astral/monadic/movan
  table, monadic column as the record's stats). Spell-like powers (cure disease, dispel magic, heal,
  protection from evil, remove curse, detect lie, light, invisibility, tongues) overlap the PST pool —
  verify per spell at mapping time; immunities/MR/flight passive. **Net: existing PST spells only.**
  [INFERRED]
- **Solar `0X7F3B`** → psmc1-solar (psmc1 p012 / print 11; overview + art on p011). Spell-like list
  overlaps the PST pool partially (heal, resurrection, dispel magic, holy word, imprisonment, wish —
  verify); immunities/regeneration/vorpal/slaying-arrows passive; ki-rin/phoenix/titan summons →
  **dropped** (summon/gate is a known PST gap). [INFERRED]
- **Wizard Eye `0X7F38`** → psmc2-observer (psmc2 p071 / print 70). The Observer is the lore source
  for the MEYE sprite. Eyestalk-eye effects map to PST spells where present (magic missile, fear,
  domination, true seeing — verify; enervation / finger of death / Otiluke's freezing sphere check
  against the pool); the telekinetic forceful-hand + missile-deflection effects → **dropped/passive**;
  blood drain passive; psionics → **dropped** (no PST psionic framework). [INFERRED]
- **Orog `0XE700` / Orog Elite `0XE710` / Orog Chieftain `0XE720`** → mm-orog (mm p281 / print 281,
  the "Orc" entry's Orog column + p282 prose tiers: base 3 HD / leader 4 HD / chief 5 HD). Pure melee
  (+1 to damage): **Net: no PST-spell mapping.** [INFERRED tier assignment]

## Round 4: Tanarri + Mist Creature dispositioned from the located sources (2026-12-16)

Two grab-bag families moved off the needs-lore list with image-verified records (`psmc1-nabassu`,
`psmc2-spellhaunt`, `mm-vampiric-mist`), dispositioned per member:

- **Tanarri `0X1100`** — Balor/Marilith = mm (already mapped); **Nabassu = psmc1 p107** (fledgling +
  mature phases: energy drain and gate/summons → dropped, PST level-drain/gate gaps; vampiric touch →
  SPWI309 [INFERRED]; death gaze / paralysis aura / thief abilities → passive or dropped); **Yochlol =
  no cached source** (flag); story demons (Fear/Greed/Pride/Selfishness/Maadrazel/Tahazzar) and the
  Planetar-on-demon oddity → leave behind / flag per rule 4.
- **Mist Creature `0X7F35`** — **Spellhaunt = psmc2 p097** (magic drain → dropped, no PST analogue;
  spell immunity passive); **Vampiric Mist = mm p254** (blood drain / envelopment → passive or dropped;
  THAC0 and MR print "See below" and the entry prose never resolves them — recorded as printed);
  **Hakeashar + Nishruu = no cached source** (the psmc3 index tags Hakeashar "(MA2)", a book we do not
  hold) → flag.

## Needs a lore lookup first (4 families)

All four have **no cached book source** — owner judgment, not a lookup:

- **Burning Man `0X7314`** — no entry in mm, mc1 or any cached book.
- **Golem Mini `0X7F40`** — same.
- **Greatcat Panther `0X7F0A`** — the mm "Cat, Great" table p36 has no panther column (a panther is
  only mentioned in passing on p56); the Cat Great entry is the nearest proxy.
- **Dancing Sword `0X7F19`** — a magic item, not a creature entry; no creature stat block in any cached
  book.

## Animals (6 families)

Rabbit `0X7F17`, Groundhog `0X7F20`, Moose `0X7F16`, Deer `0X7F18`, Pheasant `0X7F21`, Boar Arctic
`0XE265` — benign wildlife, no spell-like abilities. Mapping = **passive** (or NOT APPLICABLE); the
porting question is placement, not abilities. Caveat: the Rabbit family also carries quest objects
(Ghost/Shadow Portal/Wheel of Obliteration) on its sprite — those CREs are not animals (6.3 flag).

## Specials — rule-4 story bodies (4 families)

Demogorgon `0X1300`, Raver `0X7F2E`, Slayer `0X7F32` (carries Bhaal), Melissan `0X7F3D`. These are
**special sprites reusing a body only** (rule 4) and/or **named story creatures**: Melissan and Bhaal
are named story NPCs → **leave behind** (ground rule); Demogorgon is a demon lord (any use risks an
invented lord — rule 4 / abyss-book caution); Raver/Slayer are unique BG2 bodies. Mapping = **owner
decision**, not a per-ability spell map.

### Round-23 caster spot-check (6.3 item closed)

`tools/caster_variants_check.py` → [caster_variants_bg2.csv](caster_variants_bg2.csv): of the 40
carry-over (shared) families, **22 hide BG2 CREs with known_spells/memorized in BG2** — 134 caster
CREs. Biggest: Imp `0X7F03` (61), Troll `0X7F00` (13, shaman tier incl. Nilthiri), Efreeti Noble
`0X7F41` (12, Dormamus), Deva Monadic `0X7F3C` (7, The Winged), Lizard Man Elite `0XE500` (6,
shamans), Skeleton Fiend `0XEB20` (5, Bone Fiend), Minotaur `0XE070` (5), Orog `0XE700` (4 — the
shaman tier confirms the INFERRED tier map), Beholder `0X7F02` (3, Unseeing Eye), Wizard Eye
`0X7F38` (2), Salamander Fire/Frost (Thassk Kun / Velithuu), Skeleton Monster (Skeleton Cleric),
Yuan-Ti Elite (Borok-Tosst), Greatcat Leopard (Joolon). Named unique casters riding shared sprites
(owner call: leave behind vs port): Sunnis, Zaaman Rul, Chan, Unseeing Eye, Dormamus, The Winged,
Thassk Kun, Velithuu, Nilthiri, Borok-Tosst, Joolon. Mapping impact: carry-over families ported
WITH caster members need the same spell-mapping pass as dedicated caster families; the family rows'
ability columns missed these.

## Remaining / owner items

- Owner judgment on the 4 no-source families (Burning Man, Golem Mini, Greatcat Panther, Dancing Sword)
  and on the flagged grab-bag members (Yochlol, Hakeashar, Nishruu — no cached book source). The Snake
  family's column assignment was resolved 2026-12-16 via the mm p320 comparison; the SNAKEG01
  ambiguity and Boalisk stat-bulking remain flagged for owner.
- Spot-check carry-over families' representative CREs for hidden BG2 caster variants (6.3).
  **DONE round 23**: `tools/caster_variants_check.py` → [caster_variants_bg2.csv](caster_variants_bg2.csv)
  — 22/40 shared families hide BG2 casters (134 CREs); see the round-23 note above; named uniques
  flagged for owner.
- Owner judgment on the 4 specials + the Rabbit-family quest-object oddities.
- The INFERRED choices above (Otyugh disease, Kuo-Toa priest variant, Water Weird drowning, Shambling
  Mound entangle, Snake variant identification, Orog tier assignment, Observer eye-ray mapping,
  frost-salamander aura-as-passive, deva/solar spell-like→PST per-spell verification) await owner
  review, same as the IWD draft.