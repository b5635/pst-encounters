# Family report (stage 6.4)

| Status | in progress |
|---|---|
| Stage | 6.4 (IWD/BG2 sprite-family porting analysis) |
| Feeds | [creature_porting/porting_feasibility.json](../creature_porting/porting_feasibility.json) (stage 12, Phase B — not written yet; Phase lock) |
| Sources | family rows ([iwdee_families.csv](iwdee_families.csv) / [bg2ee_families.csv](bg2ee_families.csv)), [allowed_creatures.md](allowed_creatures.md), [planescape/pst_spells.csv](planescape/pst_spells.csv) (168 PST spells), [dnd/creature_lore_database.json](../dnd/creature_lore_database.json) (77 image-verified records: mm + psmc1/2/3) |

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

## Remaining

- **6.3 second pass** first: dedup / townsfolk / cutscene flags + the 24 BG2 humanoid flags, and a
  representative CRE per family, so the report covers survivors only.
- Then the full per-family pass over the IWD (73) and BG2 (61) families — IWD first per PLAN.md,
  using [cross_game_families.csv](cross_game_families.csv) (Q66: 40 shared sprites) to collapse the
  two tables where a sprite appears in both games. **IWD lore coverage measured 2026-12-16**
  (`tools/iwd_family_lore_match.py` → [iwd_family_64_draft.csv](iwd_family_64_draft.csv)):
  **56/73 IWD families are lore-backed (round-18 re-run at 81 records; round 14 read 52/73; the first run read 38/73)** (image-verified mm abilities + page cite — ready for the
  ability→PST-spell mapping); **17/73 CSV rows still need a lore lookup (three are covered manually in iwd_64_mappings_draft.md — Greatcat Leopard, Wizard Eye, Fiend Green = DEMNABSU; leaving 14 true gaps incl. Animated Plate ×3, Beetle Black/Copper, Remorhaz, Golem Ice, Fiend Red (Pit Fiend, prose-only source), Deva Monadic Fallen); the first run's 35, splitting into IWD/Planescape
  signature creatures whose lore sits in psmc1/2/3 or IWD sources rather than mm (Remorhaz,
  Orog ×3, Greatcat ×2, Salamander Fire/Frost, Golem Ice, Planetar ×2, Deva Monadic ×2, Fiend
  Green/Red, Giant Fire/Frost/Verbeeg) and a few generic mm creatures the stat pass hadn't captured
  yet (Animated Plate ×3, Dancing Sword, Wizard Eye, Shambling Mound, Snake, Beetle ×4, Ettin,
  Boar Arctic, Groundhog, Rabbit). Caveat: a family can span more than one lore record — e.g.
  "Umber Hulk Vodyanoi" is Umber Hulk **and** Vodyanoi (both mm p352) — the matcher takes the best
  single match, so multi-creature families need their records merged by hand. The round-15/16/18 draft updates cover **59/73** families (the 56 lore-backed + Greatcat Leopard and Wizard Eye mapped manually + Fiend Green verified as Nabassu).
- **Ability→PST-spell mapping first draft DONE 2026-12-16** → [iwd_64_mappings_draft.md](iwd_64_mappings_draft.md):
  all 38 lore-backed rows mapped (26 unique mm records + the Vodyanoi merge). Includes a full
  168-spell PST pool check — analogues confirmed present (Cloudkill `SPWI501`, Vampiric Touch
  `SPWI309`, Adder's Kiss `SPWI201`, Power Word Kill `SPWI909`); confirmed gaps (polymorph, wind,
  summon/gate, sleep, hallucination, exact level-drain) force the Air Elemental / Imp-polymorph /
  Vodyanoi-eel drops. Awaiting owner review of the INFERRED choices + design-choice caster lists.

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