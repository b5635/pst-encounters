# IWD family report — ability → PST-spell mappings (draft)

Status: done (2026-12-17) — all 73 IWD family rows dispositioned; the 14 no-source families are
resolved in the new section below (5 with printed sources, 3 by proxy/partial, 6 game-file-only
owner flags)
Built: 2026-12-16 · method + labels per [family_report.md](family_report.md) · data: [iwd_family_64_draft.csv](iwd_family_64_draft.csv) (38 lore-backed family rows → 26 unique mm records) + full [pst_spells.csv](planescape/pst_spells.csv) dump.
Round-15 update (2026-12-16): 16 more family rows added — 14 unblocked by the mm/psmc stat passes + IWD matcher re-runs (Salamander Fire/Frost, Fire Giant, Ettin, Orog ×3, Water Weird, Shambling Mound, Shrieker, Snake, Deva Monadic, Planetar ×2) + 2 matcher false-negatives mapped manually (Greatcat Leopard ↔ mm "Cat, Great", Wizard Eye ↔ psmc2 Observer) → **54 of 73 families covered**; round-16 adds Fiend Green (verified by CRE name as DEMNABSU = Nabassu) → 55; round-18 adds Giant Frost, Giant Verbeeg, Beetle Fire, Beetle Rhinoceros (mm p140/p147/p18) → **59 of 73**.

**Rule 6**: no spell is ported. Every ability below is either **map** (nearest existing PST spell, `spl` cited), **dropped** (no PST analogue), or **passive** (not a spell — natural attack, immunity, movement, social trait → NOT APPLICABLE as a spell). Ability existence = VERIFIED (mm page cited). Every map/dropped/passive *choice* = INFERRED (design judgment — owner reviews). PST spell existence = VERIFIED (pst_spells.csv).

## PST pool findings (VERIFIED — full 168-spell list checked 2026-12-16)

Useful analogues confirmed present: Cloudkill `SPWI501`, Vampiric Touch `SPWI309`, Adder's Kiss `SPWI201`, Power Word Kill `SPWI909`, Submerge the Will `SPWI119`, Friends `SPWI114`, Horror `SPWI213`, Ignus' Terror `SPWI217`, Confusion `SPWI402`, Pacify `SPWI108`, Hold Undead `SPWI307`, Blindness `SPWI115`, Tongues of Flame `SPWI116`, Shroud of Shadows `SPWI408`, Blacksphere `SPWI401`, Howl of Pandemonium `SPWI603`. PST innate spells available for special families: Litany of Curses `SPIN101`, Skull Mob `SPIN102`, Stories-Bones-Tell `SPIN103`, Sensory Touch `SPIN104`, Kiss `SPIN107`.

Confirmed **gaps** (no PST analogue — abilities that hit these must drop): polymorph, wind/air spells, summoning/planar-binding/gate, sleep, hallucination, exact level-drain, aquatic/water-breathing.

Caveat: spell *effects* for PST-native spells (Adder's Kiss, Submerge the Will, Tasha's Derisive Laughter `SPWI308`) are inferred from names only — check descriptions before finalizing any mapping that leans on them.

## Mapping table

One row per ability. "Family rows" lists the anim_ids covered.

| Creature (mm cite) | Ability | Outcome | PST spell | Note |
|---|---|---|---|---|
| Skeleton (p315) | immunities (sleep/charm/hold/cold), half edged/piercing | passive | — | rows 0XEB00, 0XEB20 |
| Skeleton, Warrior (p317) | magic weapons only, MR 90%, circlet control | passive | — | row 0XEB10; circlet lore → stage-4 story hook |
| Shadow (p312) | strength drain (chilling touch) | **map** | Vampiric Touch `SPWI309` | INFERRED; drain analogue. Victims rising as shadows = spawn behavior (stage 4) |
| Shadow (p312) | 90% undetectable, immunities | passive | — | |
| Wight (p360) | energy drain (level drain per blow) | **map** | Vampiric Touch `SPWI309` | INFERRED; PARTIAL — PST has no exact level-drain, VT is HP/thac0 drain. Flag for owner |
| Wight (p360) | silver/+1 to hit, immunities, light aversion | passive | — | row 0XEC20 |
| Troll (p349) | regeneration | passive | — | POC done (family_report.md); row 0X7F00 |
| Troll (p349) | shaman-chieftain casts priest spells | map (variant) | priest pool, e.g. Prayer `SPPR303`, Aid `SPPR201` | design choice; chieftain variant only |
| Earth Elemental (p99) | smash, ruins fortifications, weak vs air/water | passive | — | natural attack; rows 0X7300, 0XE24B, 0X7301 |
| Fire Elemental (p100) | burning touch (melee), burns flammables | passive | — | natural melee; Seeking Flames `SPWI117` only as owner-chosen visual flavor. Rows 0XE24C, 0X7310, 0X7311 |
| Fire Elemental (p100) | fire immunity | passive | — | |
| Air Elemental (p99) | focused air blast; whirlwind cone | **dropped** | — | PST has no wind spells (VERIFIED gap) — signature loss; rows 0X7320, 0X7321 |
| Water Elemental (p100) | fights beneath waves, capsizes ships | passive | — | situational natural; row 0XE24D |
| Iron Golem (p166) | poisonous gas breath (every 7th round) | **map** | Cloudkill `SPWI501` | INFERRED; clean cloud-poison analogue. Rows 0XE250, 0X7F04 |
| Iron Golem (p166) | +3 weapons only; electricity slows, fire heals | passive | — | |
| Clay Golem (p167) | slow shuffle; resist spells; berserk risk | passive | — | row 0X7F07 (IWD rows only — BG2 side is a golem grab-bag, see porting_triage) |
| Marilith (p337) | fixed list of powers cast once/round | map (design) | caster pool, e.g. Vampiric Touch `SPWI309`, Fiery Rain `SPWI313`, Horror `SPWI213` | exact list = owner design choice; row 0XE25C |
| Marilith (p337) | gate in more tanar'ri | **dropped** | — | PST has no summon/gate spells (VERIFIED gap) |
| Marilith (p337) | constriction; +2 weapons, never surprised, illusion/mind immunity | passive | — | |
| Efreeti (p126) | innate spell-like magic (fire genie) | map (design) | fire pool: Seeking Flames `SPWI117`, Tongues of Flame `SPWI116`, Fiery Rain `SPWI313`, Ignus' Terror `SPWI217`, Fire and Ice `SPWI506` | mm p126 stat-block list not in digest — image-verify if owner wants the exact 2e list; row 0X7F41 |
| Imp (p201) | stinger poison (instant kill on failed save) | **map** | Adder's Kiss `SPWI201` (poison) or Power Word Kill `SPWI909` (instant-death) | INFERRED; both name-based — verify descriptions. Recommend Adder's Kiss (thematic, lower level) |
| Imp (p201) | polymorph into spider/raven/rat/goat | **dropped** | — | PST has no polymorph (VERIFIED gap) |
| Imp (p201) | telepathic link with master; immunities; silver/magic only | passive | — | row 0X7F03 (IWD side 3 CREs; BG2 mephit/quasit reuse = BG2 pass) |
| Lizard Man (p227) | nil (darts mundane) | NOT APPLICABLE | — | rows 0XE500, 0XE510 |
| Lizard King (p227) | skewer (double damage on big hit) | passive | — | natural; row 0XE520 |
| Minotaur (p252) | grapple/charge/butt; maze immune; scent track | passive | — | row 0XE070 |
| Cyclops (p133) | hurls boulders 150 yds (4d10) | passive | — | natural ranged attack — engine projectile, no spell needed; row 0XE000 |
| Yuan-ti (p369) | spells (temple casters) | map (design) | poison/plot pool: Adder's Kiss `SPWI201`, Submerge the Will `SPWI119`, Horror `SPWI213`, Confusion `SPWI402` | exact list = owner design choice; rows 0XED00, 0XED10 |
| Histachii (p370) | berserk 1/day (+2 attacks); immune hold/charm | passive | — | row 0XE040; origin = yuan-ti venom on humans → lore hook to Yuan-ti family |
| Sahuagin (p306) | blood frenzy (extra bite damage) | passive | — | natural; rows 0XE261, 0XE262. BG2 priest-spell CREs = BG2 pass |
| Umber Hulk (p352) | confusion gaze (four eyes) | **map** | Confusion `SPWI402` | INFERRED; clean analogue; rows 0XE0D0, 0XE25B (hulk half) |
| Umber Hulk (p352) | burrow through stone, ambush | passive | — | |
| Vodyanoi (p352) | NO confusion gaze (two eyes) | NOT APPLICABLE | — | merge note: family 0XE25B spans both records |
| Vodyanoi (p352) | summon 1-20 electric eels 1/day | **dropped** | — | PST has no summon spells (VERIFIED gap); Ball Lightning `SPWI301` is adjacent electric flavor only |
| Yeti (p368) | paralysis stare (save or freeze 3 rounds) | **map** | Horror `SPWI213` | INFERRED; PST has no sleep/stare-paralysis spell — Horror is the closest freeze-in-place fear effect |
| Yeti (p368) | chilling squeeze (+2-16 cold); invisible in snow; cold immune | passive | — | natural + passive; row 0XE25D |
| Harpy (p184) | song charms listeners toward lair | **map** | Friends `SPWI114` | INFERRED; weak charm (POC precedent). Owner alternatives: Submerge the Will `SPWI119`, Tasha's Derisive Laughter `SPWI308` (vocal mind-affecting — verify descriptions); row 0XE252 |
| Myconid (p264) | pacifier spore cloud | **map** | Pacify `SPWI108` | clean name match; rows 0XE600, 0XE610 |
| Myconid (p264) | hallucinator spore cloud | **map** (weak) | Confusion `SPWI402` | INFERRED; PST has no hallucination spell — Confusion is the nearest mental-effect; alternative: dropped |
| Myconid (p264) | distress/rapport/reproducer/animator spores; poisonous skin | passive | — | social/telepathic traits, not combat spells |
| Beholder (p21) | 10 eye-ray powers + central anti-magic eye | see POC | Deathbolt `SPWI803` (death), Horror `SPWI213` (fear), Antimagic Shell `SPWI601` (anti-magic), Friends `SPWI114` (charm, weak); rest dropped | POC in family_report.md; row 0X7F02 |
| Salamander, Fire (p103) | heat 1-6 (special attack); +1 or better to hit | passive | — | natural heat — no PST aura/touch analogue (same call as the frost cold aura); owner may flavor with Fiery Rain `SPWI313` or Seeking Flames `SPWI117`; row: IWD Salamander Fire |
| Salamander, Frost (psmc3 p045) | cold aura 1d8/round within 20 ft | passive | — | PST cold pool (Ice Knife `SPWI207`, Cone of Cold `SPWI502`, Fire and Ice `SPWI506`, Stygian Ice Storm `SPWI705`) has no aura analogue; row: IWD Salamander Frost ×12 |
| Fire Giant (p137) | hurls rocks 2d10 to 200 yds (heated rocks from lava pools) | passive | — | natural ranged attack — engine projectile, no spell needed; row: IWD Giant Fire |
| Fire Giant (p137) | fire resistance (immune nonmagical fire/heat/red-dragon breath; magical fire −1 hp/die) | passive | — | |
| Fire Giant (p137) | band shaman / witch-doctor (priest 7th; Elemental/Healing/Charm/Protection/Divination/Combat spheres) | map (variant) | priest pool, e.g. Prayer `SPPR303`, Aid `SPPR201` | design choice; variant only (~1/5 of bands); row: IWD Giant Fire |
| Ettin (p135) | two heads (surprised only on 1); two club attacks | passive | — | natural melee; row: IWD Ettin |
| Orog (p281) | +1 to damage; elite/chieftain tiers (4-5 HD, plate mail, higher THAC0/damage) | passive | — | passive melee; rows: IWD Orog / Orog Elite / Orog Chieftain; tier assignment INFERRED |
| Water Weird (p104) | drowning pull (appears as common water, drags victims beneath) | **dropped** | — | PST has no aquatic/drowning analogue (VERIFIED gap); row: IWD Water Weird |
| Shambling Mound (p293) | entangle + suffocation (victim hit by both arms) | **dropped** | — | no PST entangle/grapple analogue; plant resistances passive; row: IWD Shambling Mound |
| Shrieker (p120) | shriek (the "noise" special defense) | passive | — | a noise, not a spell; row: IWD Shrieker |
| Snake (p320) | poison / constriction / gaze / hypnotic stare / spit poison (variant columns) | **dropped** or passive | — | no PST poison/grapple/gaze analogue; fear-fire (−6 morale) passive; row: IWD Snake (column assignment resolved 2026-12-16 via mm p320: Speaking Snake = Poison (Giant) exactly; SNAKEG01 = Spitting or Constrictor (Giant) ambiguous; Boalisk CRE stat-bulked vs the mm column; GORSNAKE + quest spirits custom — see bg2 draft) |
| Deva, Monadic (psmc1 p007) | spell-likes: cure disease 3/day, cure light wounds 7/day, detect lie, detect snares & pits 7/day, dispel magic 7/day, heal 1/day, remove curse, remove fear, tongues, protection from evil, light, invisibility 10-ft | map (design) | PST priest/wizard pool where present (verify per spell against pst_spells.csv) | spell-likes only; row: IWD Deva Monadic |
| Deva, Monadic (psmc1 p007) | smiting; immunities (cold, electrical, magic missile, petrification, poison, fire, gas); +1 or better; MR 60%; fearless | passive | — | |
| Deva, Astral / Movan variants (psmc1 p007) | astral Disruption; movanic parry + regeneration | **dropped** / passive | — | Disruption = energy-drain-flavored → dropped (level-drain gap); movanic traits passive; row: IWD Deva Monadic (variants) |
| Planetar (psmc1 p010) | spell-likes: blade barrier 3/day, holy word, raise dead 3/day, restoration, true seeing (always), wind walk 7/day, limited wish, etc. | map (design) | PST pool where present (verify per spell); wind walk = movement — verify | priest-style list; row: IWD Planetar |
| Planetar (psmc1 p010) | vorpal personal sword (+6 attack / +10 damage); regenerate 4 hp/round; never surprised + auto detect illusions; immunities; MR 75% | passive | — | |
| Planetar, Fallen (psmc1 p010) | same stat block, evil alignment | map (design) / passive | — | fallen variant = the Planetar rows with an evil design flip; row: IWD Planetar Fallen |
| Cat, Great — Leopard column (p36) | passive animal (natural claw/bite attacks) | passive | — | matcher false negative (no token overlap with the mm "Cat, Great" table name); row: IWD Greatcat Leopard |
| Observer (psmc2 p071) | eye-rays: fear 50 yd, death 30 yd, Otiluke's freezing sphere 8d4+16, magic missile ×3, domination/enervation 30 yd | map (design) | Horror `SPWI213` (fear), Deathbolt `SPWI803` (death), Cone of Cold `SPWI502` (freezing sphere, cold pool); others design | telekinetic forceful-hand + missile deflection + psionics **dropped**; row: IWD Wizard Eye (matcher false negative) |
| Nabassu (psmc1 p107) | energy drain (touch), gate-in summons (manes/cambions/nabassu 3/day, 45%), ethereal 2/day, 10' paralysis aura; death gaze + thief abilities (fledgling) | **dropped** / passive | Vampiric Touch `SPWI309` (mature vampiric touch, INFERRED) | energy drain + gate = PST gaps (level-drain, summon); death gaze/thief abilities/immunities passive; row: IWD Fiend Green — CRE verified 2026-12-16 as DEMNABSU = Nabassu (name match) |
| Giant, Frost (p140) | hurls rocks 2d10 (3-200 yds); catches large missiles 40% | passive | — | natural ranged attack — engine projectile; row: IWD Giant Frost |
| Giant, Frost (p140) | impervious to cold; oversized weapons double damage + Str | passive | — | |
| Giant, Frost (p140) | band shaman (priest 7: healing/charm/protection/divination/weather) or witch doctor (priest/wizard 7/3: unseen servant, shocking grasp, detect magic, ventriloquism, deeppockets, ESP, mirror image, invisibility) | map (variant) | priest/wizard pool where present (verify per spell) | variant only (20% per band, 80% under a jarl); tamed winter wolves/yeti/white dragons = dropped (summon gap) or owner flavor; row: IWD Giant Frost |
| Giant, Verbeeg (p147) | melee + hurled spears (Str bonus table); nil special attacks/defenses | passive | — | natural melee/missile — engine projectile; row: IWD Giant Verbeeg |
| Giant, Verbeeg (p147) | tribe shaman (priest 7; chieftain Str 18/00) | map (variant) | priest pool where present (verify per spell) | variant only (2% cumulative per giant); row: IWD Giant Verbeeg |
| Beetle, Giant — Fire column (p18) | nil special (passive animal) | passive | — | row: IWD Beetle Fire |
| Beetle, Giant — Rhinoceros column (p18) | nil special (passive animal; two gore attacks) | passive | — | row: IWD Beetle Rhinoceros |

## Coverage

**59 of 73 family rows** are covered: the original 38 lore-backed rows (26 unique mm records + the Vodyanoi merge record) plus the round-15 additions — 14 families unblocked by the mm/psmc stat passes and matcher re-runs (Salamander Fire/Frost, Fire Giant, Ettin, Orog ×3, Water Weird, Shambling Mound, Shrieker, Snake, Deva Monadic, Planetar ×2) and 2 matcher false-negatives mapped manually (Greatcat Leopard ↔ mm "Cat, Great", Wizard Eye ↔ psmc2 Observer) — plus Fiend Green, verified 2026-12-16 by CRE name (DEMNABSU = Nabassu) and mapped to psmc1 p107. Variant rows collapse onto one creature mapping each: Elemental Earth ×3, Elemental Fire ×3, Elemental Air ×2, Skeleton ×2 (+ Warrior ×1), Lizard Man ×2 (+ King ×1), Yuan-ti ×2, Sahuagin ×2, Myconid ×2, Golem Iron ×2, Umber Hulk ×2 (one row also spans Vodyanoi), Orog ×3, Planetar ×2, Salamander ×2.

## No-source family resolutions (2026-12-17 pass)

Method note: absence claims re-checked with `Select-String` over the cached page files after
`book_text.py grep` proved unreliable (it missed psmc2 p113-114 "yochlol" entirely). Word-boundary
results below are ground truth. No web pass made: book-first culture (CONVENTIONS), so every
remaining gap is either a held-book proxy or an owner supply-source call.

**Resolved with a printed source (5):**

- **Remorhaz `0XE253`** → [mm-remorhaz](../dnd/creature_lore_database.json): mm p301 standalone
  entry (image-verified; cross-checked against mc1 p117 text layer for the four cells the mm render
  left ambiguous: HD 7-14, 21'-42', XP 4,000 +1,000/HD over 7, morale Elite (13-14)). Mapping: heat
  lash / melt metal / swallow whole / AC split / MR 75% → passive or dropped; net **no PST-spell
  mapping** (melee heat monster). Game file: 4 CREs (REMORHA/REMORHAS/REMORHH/RNDREMOR, hp 150 /
  ac -2 / th 7 / xp 10k; items REMORHA + CDREM + KOSSUTH; EFATKMEL on RNDREMOR).
- **Beetle Black `0XE220`** → [mm-beetle-bombardier](../dnd/creature_lore_database.json) +
  [mm-beetle-boring](../dnd/creature_lore_database.json): the mm p18 "Beetle, Giant" table has no
  black column, but the IWD CREs are literally named **Bombardier Beetle** and **Boring Beetle** —
  the Bombardier and Boring columns are the printed analogue (Boring column XP 175 matches the
  CYBBEET2 CRE's xp 175). Mapping: acid cloud → **Acid Storm SPWI701** (PST does have an acid
  spell — the earlier "no acid analogue" assumption was wrong; grep 2026-12-17 found Acid Storm
  SPWI701 wizard 7); fire-cloud defense → dropped; burrow/tunnel → passive.
- **Boar Arctic `0XE265`** → [mm-boar-wild](../dnd/creature_lore_database.json): the earlier
  "NO MM entry: Boar" claim was wrong — the Mammal table (mm p241) has a **Boar, Wild** row (AC 7,
  HD 3+3, xp 175; attack-to-the-death until -7 hp; the giant boar is an alothere). The family's
  CREs (Boar Spirit CYBSPRIT hp 21 / ac 6 / xp 64 + dialog; Polar Bear POLARBE hp 80 / ac -1 /
  xp 15k; Dire Wolf CYDIREW hp 43 / ac 5 / xp 2k) are recolors on the boar body (rule 3). Mapping:
  passive animal; Boar Spirit = dialog-neutral scene.
- **Rabbit `0X7F17`** → [mm-rabbit](../dnd/creature_lore_database.json): the Mammal table (p241)
  has a **Rabbit** row (AC 7, HD 1/2, xp 15; earlier "no-source" claim corrected). The sprite also
  carries quest CREs: Ghost CYGHOST (hp 60 / ac -6 / xp 8k; dialogs CYGHOST/CYGHOSTB), Shadow
  Cavern SHADOWCA (hp 140 / ac -2 / xp 14k), Shadow Portal CYSHADPO (hp 110 / ac -3 / xp 10k;
  scripts CYSHADPO + EFATKMEL) — sprite plays them (rule 3). Mapping: rabbit passive; the undead/
  quest CREs = leave alone or rule-4 recolor; if ever ported, the undead part needs its own mm
  Undead citation (future pass).
- **Fiend Red `0X1104`** → [psmc1-pit-fiend](../dnd/creature_lore_database.json): the full entry is
  on **psmc1 PDF p029 / printed 28** (the project's earlier "no stat block located" note had
  checked p017-023 hierarchy prose only). Image-verified 2026-12-17. Mapping (same as the BG2
  draft): fireball → Fiery Rain SPWI313; wall of fire → Conflagration SPWI902; produce flame →
  Seeking Flames SPWI117; pyrotechnics → Blindness SPWI115 (weak); hold person → Horror SPWI213
  (partial); symbol of pain → Litany of Curses SPIN101; fear aura → Horror SPWI213; dropped: wish,
  gate/summon, detect/invis/polymorph (grep-verified absent), poison+disease bite, tail
  constriction; passive: regeneration, +3-to-hit, MR 50%, fear aura. Game-file corroboration:
  iwdee DEMPITSU (hp 80 / ac -5 / th 7) + REGHP2R item + DEMPITSU script.

**Resolved by proxy / partial (3):**

- **Greatcat Panther `0X7F0A`** → mm "Cat, Great" p36 Leopard column
  ([mm-cat-great](../dnd/creature_lore_database.json)) as the nearest printed big-cat source (no
  panther column); psmc1 p013-014 Cat Lord = unique Beastlands flavor, not a stat block; conflict
  p089 Malar-as-great-cat = flavor. IWD CREs: Panther CATJAGSU (hp 33 / ac 6 / th 17 / xp 420) +
  Panther Spirit BDSHA06B (hp 32 / ac 6; BDSUM00 summon script — a summonable spirit). Mapping:
  passive big-cat melee; Panther Spirit = summon mechanic (game file).
- **Deva Monadic Fallen `0X7F3C`-adjacent** → psmc1-deva record (base aasimon source) + game file:
  5 CREs (FADEVA/FALENDEV/FALENDEV1/FALDEVA/FALLDEV, xp 32k / hp 140 / ac 2 / th 5) with priest
  memorized lists (SPPR311;SPWI115;SPWI302;SPWI401;SPWI901;SPPR313;SPWI409;SPPR405;SPWI414),
  items RINGDEMN/IMMUNE3/DEVAEVIL etc., scripts DEVAEVIL + WTASIGHT, dialog DEVAEVIL. The "fallen"
  flip is IWD design (no book source for a fallen deva); owner: leave alone (story NPC) or recolor,
  spell list → PST priest pool per-spell.
- **Beetle Copper `0XE200`** → no copper column in the mm p18 table; the family is generic
  "Beetle" CREs (CYBEET + CYBEET2..8: hp 12-15 / ac 6 / th 12 / xp 120 — game-customized). The mm
  p18 Beetle, Giant table is the printed beetle source; nearest column by AC/THAC0/XP is Water
  (AC 6, THAC0 12, XP 120) but its HD (9) differs — treat as a game-customized generic beetle
  ported with the mm table's lore layer. Owner: port or drop.

**No printed source — game-file-only owner flags (6):**

- **Groundhog `0X7F20`** → absent from the mm Mammal table (no groundhog/ferret row; word-boundary
  grep zero hits). Game file: trivial critters (CYGRDHO/CYFERRE/CYFERRE2/CYFERRE3: hp 4 / ac 7 /
  th 20 / xp 15; race ANIMAL/FERRET). Owner: leave-alone quest flavor critters or drop; no spell
  mapping (passive animal).
- **Dancing Sword `0X7F19`** → "dancing sword" is an AD&D **magic item** (DMG — not held); only
  held-book mention = psmc1 p106 molydeus-axe flavor. IWD game file: SWORD01 "Magical Sword"
  (items MORSWORD + IPSION x50; scripts NONE / MORSWORD). Owner: drop, or game-file port with
  abilities labeled INFERRED.
- **Animated Plate Bronze/Green/Dark `0X7F15`-family** → no printed source (the psmc3 p090
  "animated objects" prose is the Ravid narrative, not a stat block; word-boundary grep zero).
  Game file is rich: golem-class armored CREs with IMMUNE2/SEEALL/BDCONSTR/PLAT items, op233
  proficiency effects, EFSPAWN1 spawn scripts, and dialog bosses (Vexing Thoughts CDVEX xp 0 /
  hp 800 / ac -10; Lethias LETHIAS/CYLETHI xp 12k / hp 90 / ac -5 — a Drow riding animated plate).
  Owner: drop, or game-file port (PARTIALLY VERIFIED: game side verified, book side UNKNOWN).
- **Golem Ice `0XE0F0`** → the mm Golem entry (pp164-171) has **no ice column** (word-boundary
  grep: no ice-golem stat block in any held book). Game file: 5 CREs ("Ice Golem Sentry"
  CYICEG/DLGOLEM/GOLEMIC/RNDIGOLM/SAGOLEM, hp 110-150 / ac -2 to -4 / th 4 / xp 14k; items
  ICEGOLEM + SPAWN; scripts SWCLGWIT/EFSPAWN1/EFATKMEL). Owner: use the mm Golem entry as the
  family-mechanics source with the ice variant labeled game-flavor (PARTIALLY VERIFIED), or drop.
- **Hakeashar / Nishruu** — IWD side carries none (the CREs are BG2-only, on the Mist Creature
  sprite 0x7F35); see the BG2 draft's resolution section for the game-file evidence (HAKSU/NISHRUSU
  with wizard lists + NISHRUU item + NISHRU01 script) and the psmc3 p128 "hakeashar (MA2)"
  cross-reference. Owner: supply the MA2 source, port game-file-only, or drop.
- **Burning Man** — IWD side carries none (the CRE GOLBUR01 is BG2-only); see the BG2 draft.

## Remaining

1. **Owner review** of the INFERRED choices — especially: Wight drain (PARTIAL), Imp stinger (Adder's Kiss vs PW:Kill), Yeti stare (Horror), Harpy song (Friends vs SPWI119/SPWI308), Air Elemental signature loss, plus this pass's new choices (pit-fiend spell-like→PST; bombardier acid cloud→Acid Storm SPWI701; remorhaz no-spell-mapping).
2. **Design-choice lists** for the three caster families (Troll chieftain, Yuan-ti, Efreeti, Marilith) — exact PST spell assignments.
3. ~~**14 NEEDS-LORE families** remain outside the table~~ — **DONE 2026-12-17**: all 14
   dispositioned in the resolutions section above (5 with printed sources, 3 by proxy/partial,
   6 game-file-only owner flags). Round-18 had moved Giant Frost, Giant Verbeeg, Beetle Fire and
   Beetle Rhinoceros onto the table; round-16 moved Fiend Green (DEMNABSU = Nabassu).
4. PST-native spell **effect verification** (Adder's Kiss, Submerge the Will, Tasha's Laughter) from spell descriptions before finalizing.
5. Owner supply-source calls for the six game-file-only families (Groundhog, Dancing Sword,
   Animated Plate ×3, Golem Ice) — drop vs port-from-game-file vs supply a held book.