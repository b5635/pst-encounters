# Family report (stage 6.4)

| Status | done |
|---|---|
| Stage | 6.4 (IWD/BG2 sprite-family porting analysis) |
| Feeds | [creature_porting/porting_feasibility.json](../creature_porting/porting_feasibility.json) (stage 12, Phase B — not written yet; Phase lock) |
| Sources | family rows ([iwdee_families.csv](iwdee_families.csv) / [bg2ee_families.csv](bg2ee_families.csv)), [allowed_creatures.md](allowed_creatures.md), [planescape/pst_spells.csv](planescape/pst_spells.csv) (168 PST spells), [dnd/creature_lore_database.json](../dnd/creature_lore_database.json) (**88 image-verified records**: mm + psmc1/2/3 + mc1 cross-check) |

## Final coverage (2026-12-17 — stage 6.4 complete)

All **134 families** (IWD 73 + BG2 61; 40 sprites shared across both games per
[cross_game_families.csv](cross_game_families.csv)) are dispositioned. The per-family
ability→PST-spell tables live in the two drafts — [iwd_64_mappings_draft.md](iwd_64_mappings_draft.md)
(73/73) and [bg2_64_mappings_draft.md](bg2_64_mappings_draft.md) (61/61) — each family row carrying
its source CREs, cited abilities, per-ability map/dropped/passive outcome, AI, sprite, sounds and
rule-3 reuse candidates. This section is the consolidated status.

**Disposition counts** (per the drafts' own tallies): IWD — 59 families mapped with book records
before this pass, **+5 resolved with printed sources 2026-12-17** (Remorhaz → mm p301; Beetle Black
→ mm p18 Bombardier/Boring columns; Boar Arctic → mm p241 Boar, Wild; Rabbit → mm p241 Rabbit row;
Fiend Red → psmc1 p029 Pit Fiend), **+3 by proxy/partial** (Greatcat Panther → mm Cat, Great
Leopard column; Deva Monadic Fallen → psmc1-deva + IWD game-file flip; Beetle Copper → mm p18 table
as the generic beetle source), **+6 game-file-only owner flags** (Groundhog, Dancing Sword,
Animated Plate Bronze/Green/Dark, Golem Ice) = **73/73**. BG2 — 26 carry-overs + 20 mapped + 7
psmc stat-pass families + the 6 animals + 4 rule-4 specials, **+7 no-source families dispositioned
2026-12-17** (Fiend Red sourced; Golem Mini → mm-clay-golem proxy; Greatcat Panther → proxy + game
file; Burning Man / Dancing Sword / Hakeashar / Nishruu / Mist-Creature oddities → game-file-only
owner flags) = **61/61**.

**No-source resolution detail** (this pass; full cites in the two drafts):

- **Got printed sources (the project's earlier "no source" claims were wrong):** Fiend Red
  (psmc1 p029 — the earlier note had checked p017-023 hierarchy prose only), Remorhaz (mm p301),
  Yochlol (psmc2 p112-114 — the earlier `book_text.py grep` absence claim was wrong; Select-String
  over cached pages is the ground truth), Beetle Black (mm p18 Bombardier/Boring columns), Boar
  Arctic (mm p241), Rabbit (mm p241). Seven new lore records were added (DB 81 → 88): psmc1-pit-fiend,
  mm-remorhaz, psmc2-yochlol, mm-beetle-bombardier, mm-beetle-boring, mm-boar-wild, mm-rabbit.
- **Resolved by proxy (held-book records):** Golem Mini (CRE is race GOLEM_CLAY "Lesser Clay
  Golem" → mm-clay-golem), Greatcat Panther (mm-cat-great Leopard column; Cat Lord psmc1 p013-014
  = unique flavor only), Beetle Copper (mm p18 table as generic beetle source), Deva Monadic Fallen
  (psmc1-deva + the IWD design flip is game-file: DEVAEVIL script/dialog + priest spell lists).
- **Still no printed source — game-file evidence + owner call:** Burning Man (BG2 GOLBUR01, race
  GOLEM/ELEMENTAL_FI; zero word-boundary hits in all 17 books; nearest printed proxy = mm Elemental
  Fire column pp98-106), Dancing Sword (DMG magic item, not held; only held mention = psmc1 p106
  molydeus-axe flavor; game CREs are magic-item riders), Hakeashar/Nishruu (BG2 CREs HAKSU/NISHRUSU
  with wizard lists + NISHRUU item + NISHRU01 script; psmc3 p128 index cross-references "hakeashar
  (MA2)" — a book the project does not hold), Groundhog (not in the mm Mammal table; trivial
  critters hp 4 / ac 7 / xp 15), Animated Plate ×3 (no stat block in any held book; psmc3 p090
  "animated objects" is the Ravid narrative; game file rich: IMMUNE2/SEEALL/BDCONSTR items, op233
  proficiencies, EFSPAWN1 spawn scripts, dialog bosses Vexing Thoughts / Lethias), Golem Ice (mm
  Golem entry has no ice column; game file: 5 "Ice Golem Sentry" CREs + ICEGOLEM item + SPAWN
  scripts).
- **Web pass deliberately not made:** the project's culture is book-first (CONVENTIONS: other
  editions add flavor, never stats; books not held are never cited as read), so every remaining gap
  is either a held-book proxy or an owner supply-source call — a web hunt would only add
  un-citable community facts.

**Owner queue after this pass** (unchanged items stay as flagged): the six game-file-only families
(drop vs port-from-game-file vs supply a held book — Burning Man, Dancing Sword, Hakeashar,
Nishruu, Groundhog, Animated Plate ×3, Golem Ice); the Greatcat Panther unique bodies (Guenhwyvar /
Faldorn / Fell Cat: leave behind vs rule-4 recolor); the 4 rule-4 specials (Melissan/Bhaal named
story NPCs → leave behind; Demogorgon/Raver/Slayer owner call); all INFERRED map/dropped/passive
choices in both drafts (this pass added: pit-fiend spell-like→PST set, yochlol poison→Adder's Kiss
+ charm→Friends, bombardier acid cloud→**Acid Storm SPWI701** — PST does have an acid spell,
correcting the earlier "no acid analogue" assumption, remorhaz no-spell-mapping); and the
SNAKEG01 ambiguity + Boalisk stat-bulking flags.

## Method — how a family's abilities map to PST spells

Rule 6 of the port: **no spell is ported — every creature casts spells PST already has.** So the
6.4 "abilities → PST spell" pass is *not* an opcode replication. Per the Q65 scope finding
([porting_triage.md](porting_triage.md) Q65), a creature's signature abilities are **not** in the
CRE `effects` column (passive modifiers only) nor always in `known_spells` (only true casters carry
those); they live in book lore and, game-side, in ability items and class scripts. The report
therefore works per family:

1. **List the family's signature abilities**, each cited to a book page (creature_lore_database /
   sourcebooks) or a game file. Cited ability = **VERIFIED**.
2. **For each ability, pick one of three outcomes** (the mapping itself is a design judgment =
   **INFERRED**):
   - **map** → the nearest spell already in [pst_spells.csv](planescape/pst_spells.csv) (cite the
     `spl` resref). The PST spell's existence is VERIFIED; the choice of *that* spell as the match is
     INFERRED.
   - **dropped** → PST has no analogue; the ability is not reproduced (note it).
   - **passive** → the ability is not a spell at all (regeneration, immunities, a breath that is
     really a mounted attack); it would be a regime/ability in the port, not a spell. Label
     NOT APPLICABLE as a spell.
3. **Record the other 6.4 fields** per family: stats (hp/xp/ac ranges from the family row), AI,
   sprite (bam/anim), sounds (from the family row), and *which other creatures the sprite could
   play* — each reuse cited to a book page or game file, else **INFERRED** (allowed_creatures.md
   rule 5).

PST spell pool for mapping (168 spells; the ability-relevant ones): fire — Seeking Flames (SPWI117),
Fiery Rain (SPWI313), Fire and Ice (SPWI506), Conflagration (SPWI902); cold — Ice Knife (SPWI207),
Cone of Cold (SPWI502), Stygian Ice Storm (SPWI705); lightning — Ball Lightning (SPWI301), Chain
Lightning Storm (SPWI604), Call Lightning (SPPR301); rays/missiles — Magic Missile (SPWI107),
Chromatic Orb (SPWI101), Infernal Orb (SPWI218), Force Missiles (SPWI405), Deathbolt (SPWI803);
control — Horror (SPWI213), Confusion (SPWI402), Hold Undead (SPWI307), Pacify (SPWI108);
anti-magic — Antimagic Shell (SPWI601); innate ability-spells — Kiss, Litany of Curses, Sensory
Touch, Skull Mob, Stories-Bones-Tell.

## Proof of concept — three families, three outcome paths

### Beholder (IWD+BG2 sprite 0x7F02) — *mostly dropped, a few map*

Abilities (VERIFIED, [mm p21](../dnd/sourcebooks/mm.md)): ten eye-stalks each firing a different
ray or spell-like power, a central anti-magic ray, and a bite.

| Ability | Outcome | PST match (INFERRED) |
|---|---|---|
| Central anti-magic ray | map (partial) | Antimagic Shell SPWI601 — a zone, not a gaze; closest PST analogue |
| Death ray | map | Deathbolt SPWI803 (or Power Word, Kill SPWI909) |
| Fear ray | map | Horror SPWI213 |
| Charm ray | map (weak) | Friends SPWI114 — only a weak stand-in |
| Slow / hold / petrification / other rays | dropped | no PST analogue |
| Bite | passive (mounted attack) | NOT APPLICABLE as a spell |

**Port read:** the iconic multi-ray attack cannot be faithfully rebuilt from PST spells; the port
would carry the sprite + a few mapped spells (Deathbolt, Horror, Antimagic Shell) and drop the rest.

### Troll (IWD+BG2 sprite 0x7F00) — *passive, no spell mapping*

Ability (VERIFIED, [mm p349](../dnd/sourcebooks/mm.md)): regeneration — regrows limbs and hit points
unless burned or acid-damaged; fears fire and bright light.

| Ability | Outcome | PST match |
|---|---|---|
| Regeneration | passive | NOT APPLICABLE as a spell — a passive regime/ability in the port |
| Fire/acid weakness | passive (design note) | NOT APPLICABLE as a spell |

**Port read:** a melee regenerator; the 6.4 spell mapping yields *no spells* — regeneration is a
passive the port implements outside the spell system. (Sound/anim from the family row.)

### Fire Mephit (BG2; played by the **Imp sprite 0x7F03**) — *maps to nearest AoE*

The mephits are not a separate sprite: in BG2:EE every mephit CRE (ELEMEP01-08, MEPFIR01, FAMFIRE,
…) carries the IMP animation 0x7F03, and [allowed_creatures.md](allowed_creatures.md) already lists
"fire mephit" and "dust mephit" under the **Imp** sprite's *Used by* — a ready-made rule-3 reuse
(the Imp sprite playing a different creature). (The IWD mephit on this sprite is the Dust Mephit.)

Ability (VERIFIED, [mm p202](../dnd/sourcebooks/mm.md)): breathes a 15-foot jet of flame or a
120-degree fan of flames.

| Ability | Outcome | PST match (INFERRED) |
|---|---|---|
| Flame jet / fan of flames | map | Fiery Rain SPWI313 (L3 fire AoE) — nearest PST fire-area spell; Conflagration SPWI902 as the high-end alternative |

**Port read:** the breath maps cleanly onto an existing PST fire-area spell; no new spell needed.
The sprite is the Imp's — so porting a fire mephit is a rule-3 reuse of a sprite already on the
allowed list, not a new sprite.

## Report template (for the full pass)

Per surviving family (after the 6.3 second pass picks the representative CRE):

```
### <Family> (anim <id>, sprite <bam>)
- Source CRE(s): <cre_list>   |  hp/xp/ac: <ranges from family row>
- Signature abilities: <each cited mm/game source>  [VERIFIED]
- Ability → PST spell: <map/dropped/passive per ability>  [INFERRED]
- AI: <inferred from CRE scripts/flags>   |  Sounds: <sound ids from family row>
- Sprite could also play: <other creatures, each cited or INFERRED>
- Port note: <one-line feasibility read>
```

## Remaining (historical — all closed 2026-12-17)

- ~~**6.3 second pass** first~~ — **DONE**: the 24 BG2 humanoid flags were judged (11 leave / 4 drop
  / 9 keep), dedup/townsfolk/cutscene flags curated into [s63_curation.csv](s63_curation.csv)
  (374 redundant CREs), and the carry-over caster spot-check closed round 23
  ([caster_variants_bg2.csv](caster_variants_bg2.csv) — 22/40 shared families hide 134 BG2 caster
  CREs; named uniques flagged for owner).
- ~~The full per-family pass over IWD (73) and BG2 (61)~~ — **DONE 2026-12-17**: both drafts cover
  every family ([iwd_64_mappings_draft.md](iwd_64_mappings_draft.md) /
  [bg2_64_mappings_draft.md](bg2_64_mappings_draft.md)); the 14 IWD no-source families and the 4 BG2
  no-source families are dispositioned (Final coverage above). The IWD lore-coverage history
  (38 → 52 → 56 → 59 lore-backed rows across rounds 14/16/18, measured by
  [iwd_family_64_draft.csv](iwd_family_64_draft.csv) via `tools/iwd_family_lore_match.py`) is kept as
  provenance; the matcher's known false-negatives (Greatcat Leopard ↔ mm "Cat, Great", Wizard Eye ↔
  psmc2 Observer) and multi-creature families (e.g. Umber Hulk **and** Vodyanoi, both mm p352 — the
  matcher takes one record, so merges are manual) are documented there.
- ~~Ability→PST-spell mapping first draft~~ — **DONE**: all lore-backed rows mapped in both drafts
  with the full 168-spell PST pool check (analogues confirmed present: Cloudkill `SPWI501`,
  Vampiric Touch `SPWI309`, Adder's Kiss `SPWI201`, Power Word Kill `SPWI909`, Acid Storm
  `SPWI701`; confirmed gaps: polymorph, wind, summon/gate, sleep, hallucination, exact
  level-drain, detect/invis, wish — the last four verified by grep 2026-12-17). Awaiting owner
  review of the INFERRED choices + the design-choice caster lists (Troll chieftain, Yuan-ti,
  Efreeti, Marilith) + PST-native spell effect verification (Adder's Kiss, Submerge the Will,
  Tasha's Laughter) from spell descriptions.

## BG2 pass — family heterogeneity (6.4 prep, 2026-12-16)

`tools/bg2_family_lore_match.py` → [bg2_family_64_draft.csv](bg2_family_64_draft.csv): **28/61 BG2
families lore-backed** at the first run (below IWD's 38/73), **33 need a lore lookup first**; the
matcher re-run after the 3 new mm records reaches 32/61, but **Salamander Frost → Salamander is a
false positive** (frost-salamander lore is psmc3, not mm — the manual draft keeps it on needs-lore).
Round 11 (2026-12-16) added 6 more mm records (Water Weird/Ettin/Shrieker/Shambling Mound/Cat Great/
Snake) and Round 12 added 5 psmc/mm records (psmc3-frost-salamander/psmc1-deva/psmc1-solar/
psmc2-observer/mm-orog) and Round 13 added 3 more (psmc1-nabassu/psmc2-spellhaunt/mm-vampiric-mist);
the manual draft maps those families and is authoritative (the matcher's
fuzzy tokens miss "Cat, Great" ↔ "Greatcat" and the psmc records). Bigger issue: **27/61
families are heterogeneous** (≥5 distinct CRE names on one sprite; `grab_bag` column = the review
queue). Name dump classified (`.cache/bg2_grabbag_names.txt`, ephemeral):

**A. True grab-bags — need per-CRE / sub-family handling; most lack mm lore:**
- **Imp (0X7F03, 62 CREs)** — Imp + Quasit + 13-15 mephits (Air/Dust/Earth/Fire/Ice/Lightning/Magma/Mineral/Mist/Ooze/Radiant/Salt/Smoke/Steam) + uniques Cespenar/Pooky. Mephits have mm lore; each elemental type is effectively an elemental.
- **Tanarri (0X1100, 50 CREs)** — Balor/Nabassu/Yochlol/Tanar'ri/Lesser Demon Lord + story uniques (Fear, Greed, Pride, Selfishness, Maadrazel, Tahazzar…) + **a Planetar on a demon sprite**. Only Balor has a clean mm record here.
- **Mist Creature (0X7F35, 14 CREs)** — Planescape mists: Hakeashar, Nishruu, Spellhaunt, Vampiric Mist… no mm lore; psmc source.
- **Golem Clay (0X7F07)** / **Golem Iron (0X7F04)** — each spans Clay/Stone/Flesh/Juggernaut/Sand/Brain/Adamantite golems + uniques (Glut, Jailkeep, Sewage) + Modron + **a Balor on each sprite**.
- **Wizard Eye (0X7F38)** — Wizard Eye/Eagle Eye/Observer/Seeker/Sentinel/Vigilant/Gorgon Eye/Eye of the Dead.
- **Solar (0X7F3B)** + **Deva Monadic (0X7F3C)** — the celestial hierarchy (Solar/Planetar/Deva/Astral Deva/Monadic) + fallen variants. No mm lore; psmc/MC1 source.

**B. Role/size/element variants of one creature — fine per-family:** Sahuagin (Baron/Priestess/Guard
roles + named), Troll (Fire/Desert/Snow/Freshwater/Giant + Shaman), Minotaur (named), Lizard Man
Elite (Captain/Chieftain/Shaman), Kuo-Toa Large (Captain/Leader/Monitor/Prince), elemental size tiers
(Lesser/Greater/Elder), Giant Fire, Demilich, Salamander Frost.

**C. Mixed — primary creature + oddities/story uniques sharing the sprite:** Beholder (beholder-kin
Death Tyrant/Observer/Spectator/Elder Orb/Hive Mother + story uniques Director/Vaxall/Unseeing Eye),
Skeleton Fiend (Bone Golem/Bone Fiend/Death Shade), Greatcat Leopard/Panther (real cats +
Guenhwyvar/Faldorn), Snake (+ Basilisk/spirits), Dancing Sword (animated weapons), Rabbit (Rabbit/
Chinchilla + quest objects Ghost/Shadow Portal/Wheel of Obliteration), Slayer special (Bhaal/Pit
Fiend/Slayer — rule-4 special body).

**Sprite-mismatch oddities (VERIFIED from triage data)** — BG2's own data already reuses sprites
across creature types (rule 3), so porting must treat a sprite as body-only: Balor on Golem-Clay
**and** Golem-Iron; Planetar on Tanarri; Gelugon (ice devil) on Salamander Frost; ghosts + quest
objects on elemental/animal sprites; unique elemental lords (Yan-C-Bin, Imix, Ogremoch, Zaaman Rul)
on the elemental sprites.

**Implication for the BG2 6.4 pass:** category B maps per-family like IWD; category A needs
sub-family splitting + lore lookups (Mist Creatures / celestials / most Tanar'ri are not in mm);
category C maps the primary creature + flags the oddities.

**BG2 mapping draft DONE 2026-12-16** → [bg2_64_mappings_draft.md](bg2_64_mappings_draft.md): all 61
BG2 families dispositioned — **26 carry over** from the IWD draft (same creature type; carry-over is
matched by creature, not anim_id, since IWD Sahuagin `0XE261` ≠ BG2 Sahuagin `0X7F09`), **20 mapped**
(2 genuinely new — Otyugh `0X7F08` + Kuo-Toa Large `0X7F28`, both melee/passive; + 9 mm stat-pass
gaps filled 2026-12-16 — Salamander Fire `0XE900` passive, Demilich `0X7F0E` howl → PW:Kill
`SPWI909` [INFERRED] + gems/curse dropped, Giant Fire `0X7F3E` mostly passive / shaman maps-or-drops,
+ Water Weird `0XEF10` drowning → dropped [INFERRED], Ettin `0XE010` passive melee, Shrieker
`0XEA00` shriek = noise passive, Shambling Mound `0X7302` entangle → dropped [INFERRED], Greatcat
Leopard `0X7F0B` passive animal, Snake `0X7F13` variant pending CRE check [INFERRED]; + 7 psmc
stat-pass families 2026-12-16 — Salamander Frost `0XE910` cold aura passive, Deva Monadic `0X7F3C`
spell-likes → existing PST spells, Solar `0X7F3B` ki-rin/phoenix/titan summons dropped, Wizard Eye
`0X7F38` = psmc2 Observer, Orog ×3 `0XE700/E710/E720` passive melee; + Tanarri `0X1100` + Mist
Creature `0X7F35` dispositioned per-member 2026-12-16 — Nabassu psmc1 p107 / Spellhaunt psmc2 p097 /
Vampiric Mist mm p254, with Yochlol/Hakeashar/Nishruu flagged no-cached-source),
**4 need a lore lookup** (all no cached book source: Burning Man/Golem Mini/Greatcat Panther/Dancing
Sword — owner), **6 animals**
(passive), **4 rule-4 specials** (Melissan/Bhaal = named story NPCs → leave behind). Awaiting owner
review of the INFERRED choices. creature_lore_database.json now **76 records** (the 73 above +
psmc1-nabassu p107, psmc2-spellhaunt p097, mm-vampiric-mist p254 — all image-verified).

**Update 2026-12-17 (no-source pass):** the 4 "need a lore lookup" families are dispositioned —
Yochlol turned out to have a printed source (psmc2 p112-114; the earlier grep absence claim was
wrong), Golem Mini resolves onto mm-clay-golem, Greatcat Panther onto mm-cat-great + game file, and
Burning Man / Dancing Sword stay no-source as game-file-only owner flags. The 14 IWD no-source
families are dispositioned the same way (5 printed sources, 3 proxies, 6 game-file-only).
creature_lore_database.json now **88 records**; both drafts are done; see Final coverage above.