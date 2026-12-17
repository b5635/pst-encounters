# BG2 family → PST-spell mappings (stage 6.4 draft)

status: done (2026-12-17) — all 61 BG2 families dispositioned; the no-source families are resolved in
the new section below (three got printed sources this pass, the rest are game-file-only or owner
supply-source calls)
date: 2026-12-16, updated 2026-12-17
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

**Update 2026-12-17 (no-source pass):** those 4 families are now dispositioned — Golem Mini resolves
onto the mm Golem entry's Clay column (the CRE is race GOLEM_CLAY, named "Lesser Clay Golem", record
[mm-clay-golem](../dnd/creature_lore_database.json)); Greatcat Panther resolves onto mm "Cat, Great"
p36 (Leopard column) + game-file CREs; Burning Man and Dancing Sword have **no printed source in any
held book** (word-boundary grep of all 17 books, 2026-12-17) and are carried game-file-only with
owner drop / supply-source options — see the new section. The grab-bag flags moved too: **Yochlol now
has a printed source** ([psmc2-yochlol](../dnd/creature_lore_database.json), psmc2 p112-114,
image-verified) and is mapped; Hakeashar/Nishruu stay no-source but carry rich game-file evidence
(BG2 CREs HAKSU/NISHRUSU with wizard lists + the NISHRUU item + the NISHRU01 script).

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

## No-source family resolutions (2026-12-17 pass)

Method note: absence claims were re-checked with `Select-String` over the cached page files
(`research/.cache/books/<id>/p*.txt`) after `book_text.py grep` proved unreliable — it missed psmc2
p113-114 ("yochlol") entirely. Word-boundary results below are ground truth. No web pass was made:
the project's culture is book-first (CONVENTIONS: other editions add flavour, never stats; books not
held are never cited as read), so every remaining gap is either resolved by a held-book proxy or left
as an owner supply-source call.

- **Fiend Red `0X1104` (Pit Fiend) — RESOLVED with a printed source.** The project's earlier "no
  stat block located" note checked psmc1 p017-023 (baatezu hierarchy prose) only. The full entry is
  on **psmc1 PDF p029 / printed 28** (footer "• 28 •"): stat block AC -5, HD 13, THAC0 7, 6 attacks,
  MR 50%, XP 9,000 (the psmc1 text layer garbles the XP cell as "2 1,000"; the image shows 9,000),
  plus COMBAT prose (wing buffets 1d4, claws 1d6, bite 2d6 + poison + disease whether or not the
  poison save succeeds, tail 2d4 + constriction until a Strength check, club 1d6+1), nine
  once-per-round spell-like powers (detect magic, detect invisibility, fireball, hold person,
  improved invisibility, polymorph self, produce flame, pyrotechnics, wall of fire), wish 1/year,
  gate in two lesser or one greater baatezu 1/round, symbol of pain 1/day (-4 attack, -2 Dex,
  2d10 rounds), fear aura 20 ft, regeneration 2 hp/round, +3 weapons to hit. Image-verified
  2026-12-17 ([psmc1-pit-fiend](../dnd/creature_lore_database.json), render
  `research/.cache/books/render_stage7/psmc1_p029.png`). **Mapping:** fireball → Fiery Rain
  SPWI313; wall of fire → Conflagration SPWI902; produce flame → Seeking Flames SPWI117;
  pyrotechnics → Blindness SPWI115 (weak blinding-flash reading); hold person → Horror SPWI213
  (partial — nearest freeze/control); symbol of pain → Litany of Curses SPIN101; fear aura → Horror
  SPWI213. Dropped: wish; gate/summon (known PST gap); detect magic / detect invisibility / improved
  invisibility / polymorph self (grep-verified absent from the 168-spell pool, 2026-12-17);
  poison+disease bite; tail constriction (no grapple mechanic). Passive: regeneration, +3-to-hit,
  MR 50%, fear aura. Game-file corroboration: iwdee DEMPITSU (hp 80 / ac -5 / th 7) with a REGHP2R
  regenerate item + DEMPITSU script. [INFERRED choices await owner.]
- **Golem Mini `0X7F40` — RESOLVED by proxy.** The single CRE is OHBGOL01 "Lesser Clay Golem",
  race GOLEM / GOLEM_CLAY (hp 72 / ac 7 / th 11 / xp 0; items GOLFLE + OHBGOL01; scripts OHB_T302 +
  OHBNONIN; op267 protection-from-display-string effect). The mm Golem entry (pp164-171) Clay
  column therefore applies — record [mm-clay-golem](../dnd/creature_lore_database.json). "Mini"/
  "Lesser" is game flavour (a smaller clay golem); the printed lore layer is the Clay column. No new
  ability mapping beyond the Clay column's golem mechanics.
- **Greatcat Panther `0X7F0A` — RESOLVED by proxy + game file.** mm "Cat, Great" p36 has no panther
  column (Leopard column = nearest; record [mm-cat-great](../dnd/creature_lore_database.json));
  psmc1 PDF p013-014 / printed 12-13 "Cat Lord" is a **unique** Beastlands entity (human form;
  black-panther cat form with fiery red eyes) — flavour only, not a panther stat block; conflict
  p089 mentions Malar appearing as a great cat — flavour. Game file: BG2 CREs on the sprite are
  Panther (CATJAG01/CATJAGSU/CATJAGWP/CATPAN01: hp 33 / ac 6 / th 17 / xp 420), Jaguar (JAGUARSU:
  hp 36 / ac 4 / th 16), **Guenhwyvar** (C6GUEN/C6GUEN2: hp 45 / ac 2-4 / th 13 / xp 1.4k — the
  summonable figure-panther), **Faldorn** (CEFALD02 — story NPC riding a cat) and **Fell Cat**
  (GORCAMB6/GORCAMB7/HGFEL01: hp 100 / ac -1 / th 7 / xp 9k; items P3-12M4 + RINGDEMN). Mapping:
  Panther/Jaguar = passive big-cat melee (mm Cat, Great); Guenhwyvar/Faldorn/Fell Cat = unique story
  bodies → leave behind or rule-4 recolor (owner). IWD side carries the same sprite with Panther +
  Panther Spirit (BDSUM00 summon script).
- **Burning Man `0X7314` — NO printed source; game-file-only.** Word-boundary grep of all 17 held
  books: zero hits (the rl3 p057 "Burning mansion" line is an OCR artifact on the **hearth fiend**
  entry — hearth fiends jump between fires — not a Burning Man entry). Game file: BG2 GOLBUR01
  "Burning Man", race GOLEM / ELEMENTAL_FI (hp 120 / ac 0 / th 3 / xp 12k; items IMMUNE2 + GOLBUR01
  ability item; script GOLBUR01). Because the CRE is golem-class elemental-fire, the **mm Elemental
  entry (pp98-106) Fire column is the nearest printed proxy**; the GOLBUR01 item contents are
  UNKNOWN (ITM not extracted this pass). Owner options: drop, or port as a fire-elemental variant
  with game-file stats and the mm Elemental Fire lore layer (label PARTIALLY VERIFIED: game side
  verified, book side proxy).
- **Dancing Sword `0X7F19` — NO printed creature source.** "Dancing sword" is an AD&D **magic item**
  (DMG — not held); the only held-book mention is psmc1 PDF p106 (the molydeus' enchanted axe "has
  the powers of a vorpal weapon and a dancing sword") — flavour. Game file: the MDSW sprite carries
  magic-item riders — SWORD01 "Magical Sword" (items MORSWORD + IPSION x50; script MORSWORD, or
  BDSUM00 on the IWD side), SWORD02 "Ras" (SW1H33A), SWORD03 "Sword" (SW1H33A + WALLPASS + NOCIRC),
  SWORD68 "Spectral Blade" (SW1H68A), BG2 BONEBLD "Bone Blade" (xp 2.5k / hp 50 / ac -10 /
  **th 254** — a value that reads as "always hit"; items BONEDAG + SHALT01 + IMMUNE1; op101 + op292
  backstab-protection effects; script CHALDIE). These are plot/items bodies, not beasts. Owner
  options: drop the family, or port one animated-sword construct using game-file stats with
  abilities labeled INFERRED (no book citation exists).
- **Yochlol (Tanarri grab-bag member) — RESOLVED with a printed source.** psmc2 PDF p112-114 /
  printed 111-113, entry "TANAR'RI, YOCHLOL (LESSER)", image-verified 2026-12-17
  ([psmc2-yochlol](../dnd/creature_lore_database.json)): four body forms (amorphous slime with 8
  tentacles + single red eye / giant black spider / humanoid / gaseous cloud), AC 10 (4 as spider),
  HD 6+6, THAC0 15, 8 tentacles at 1d4+4, spider poison (save vs poison or die), spell-like at will
  as 6th-level casters (charm person, spider climb, stone shape, web — p114) + modest psionics,
  struck only by cold iron or +2, immune to nonmagical fire/poison/electricity, MR 50%, XP 11,000;
  Handmaiden of Lolth, Queen of Spiders. hellbound p055/056/082/110/111/113 mention yochlol (Blood
  War context). Game file: BG2 YOCHLO01 on 0x1100 (xp 11k / hp 84 / ac -3 / th 6; dialog YOCKLOL;
  script YOCHLOL) + GORTAN3 on 0x7F29 (xp 19k / hp 54 / ac 0 / th 5; scripts GORTAN + DEMYOCH); the
  allowed Yochlol sprite row (MOTY 0x7F43) carries no CRE in either game. Mapping: tentacles
  passive; spider poison → Adder's Kiss SPWI201 (same precedent as the Imp stinger); charm person →
  Friends SPWI114 (weak stand-in); dropped: spider climb / stone shape / web / gaseous form /
  psionics; immunities passive. [INFERRED — owner.]
- **Hakeashar / Nishruu (Mist Creature grab-bag members) — still no-source, but with game-file
  evidence and a printed cross-reference.** psmc3 PDF p128 index prints "hakeashar (MA2)" — a
  cross-reference to a source the project does not hold; Nishruu has no cross-reference in any held
  book; word-boundary grep: zero stat-block hits for both. Game file (BG2, on the Mist Creature
  sprite 0x7F35): HAKSU "Hakeashar" (MIST / OGRE_MAGE, hp 92 / ac 8 / th 9; known_spells SPWI112/
  211/213/217/308/317; items NISHRUU + IMMUNE1; script NISHRU01) and NISHRUSU "Nishruu" (MIST /
  OGRE_MAGE, hp 72 / ac 10 / th 11; same spell list; item NISHRUU; script NISHRU01) — i.e. the two
  magic-eating mists exist in-game as OGRE_MAGE-class casters sharing a NISHRUU ability item and
  script. Owner options: supply the MA2 source, port from game file with book-side UNKNOWN
  (PARTIALLY VERIFIED), or drop. The rest of the Mist Creature family (Spellhaunt psmc2 p097,
  Vampiric Mist mm p254) is already mapped.

## Remaining / owner items

- **No-source families: resolved 2026-12-17** (section above). What remains for owner: Burning Man
  and Dancing Sword (no printed source — drop vs game-file port vs supply-source), Hakeashar/
  Nishruu (same, plus the psmc3 p128 "MA2" cross-reference), and the Greatcat Panther unique bodies
  (Guenhwyvar / Faldorn / Fell Cat: leave behind vs rule-4 recolor).
- The Snake family's column assignment was resolved 2026-12-16 via the mm p320 comparison; the
  SNAKEG01 ambiguity and Boalisk stat-bulking remain flagged for owner.
- Owner judgment on the 4 specials + the Rabbit-family quest-object oddities.
- The INFERRED choices above (Otyugh disease, Kuo-Toa priest variant, Water Weird drowning,
  Shambling Mound entangle, Snake variant identification, Orog tier assignment, Observer eye-ray
  mapping, frost-salamander aura-as-passive, deva/solar spell-like→PST per-spell verification) plus
  this pass's new INFERRED choices (pit-fiend spell-like→PST; yochlol poison→Adder's Kiss, charm→
  Friends; bombardier acid cloud→Acid Storm SPWI701) await owner review, same as the IWD draft.
- Spot-check carry-over families' hidden BG2 casters: **DONE round 23** —
  [caster_variants_bg2.csv](caster_variants_bg2.csv), 22/40 shared families, 134 CREs; named uniques
  (Sunnis, Zaaman Rul, Chan, Unseeing Eye, Dormamus, The Winged, Thassk Kun, Velithuu, Nilthiri,
  Borok-Tosst, Joolon) flagged for owner.
- **Stage-5 close-out (2026-12-17):** the BG2 keep pool (718 CREs) is fully dispositioned — family
  mappings above + [s63_curation.csv](s63_curation.csv) + the round-16 humanoid-flag judgments (11
  leave / 4 drop / 9 keep) + the round-23 caster check. Nothing further is stage work; what remains
  is owner review (this list) and gate G1.