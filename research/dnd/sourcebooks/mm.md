# AD&D Monstrous Manual 2e (`mm`)

| Status | in progress |
|---|---|
| Read up to | Reference index, NOT a read-through: all 385 pages machine-scanned for entry headings and creature terms; targeted partial reads of pp1-14, 36-38, 98-105, 132-135, 164-171, 240-244, 274-283, 293-295, 337-339, 352, 375-385 heads |
| Printed page | PDF page minus 0 (offset N=0, VERIFIED: footers on pp6, 20, 50, 100, 133, 135, 200, 283, 300, 340, 370, 380 equal the PDF page number; the index cross-references agree, e.g. "Cyclops .. 133" = PDF p133, "Histachii .. 370" = PDF p370) |
| OCR quality | clean (per `book_text_quality.md`; full stat blocks legible in text and image) |

## Contents with pages

Structure map (all pages VERIFIED by heading scan / footers / index cross-refs):

| PDF pp | Content |
|---|---|
| 1 | Cover |
| 2 | Credits (Tim Beach, Doug Stewart; art by DiTerlizzi, Butler, Simons, Baxa, Nelson, Easley) |
| 3 | Introduction |
| 4-5 | "How to Use This Book" — flight maneuver classes (p4), size categories and the stat-block field key (p5) |
| 6-374 | The A-Z monster entries (see below) |
| 375-376 | Appendix I: Instructions for the Blank Monster Form (monster-design guidance) |
| 377-378 | Appendix II: Monster Summoning tables |
| 379 | Appendix III: NPCs (NPC parties) |
| 380-384 | "Monstrous Manual Index" — organized by size category and alphabetically; gives variant→entry cross-references with printed pages (e.g. "Green Abishai (Baatezu) .. 11", "Giant Skeleton (Skeleton, Giant) .. 316", "Sylph (Elemental, Air Kin) .. 101") |
| 385 | Back cover (ISBN 978-0-7869-6446-8) |

How entries are organized: strictly alphabetical, one entry per creature or creature family.
Anchors (verified headings): Aboleth 6, Aurumvorax 10, Baatezu 11, Beholder and Beholder-kin 21-26,
Cat Great/Small 36-38, Cyclops 133, Giant Desert 134, Ettin 135, Elemental 98-106, Golem 164-171,
Harpy 184, Lycanthrope 232-240, Mammal 241-245, Minotaur 252, Mist Vampiric 254, Myconid 264,
Ogre 272 / Ogre Half- 274, Orc 281, Otyugh 283, Plant 291-295, Rat 300, Remorhaz 301, Sahuagin 306,
Skeleton 315-317, Snake 320-323, Tanar'ri 337-339, Tasloi 340, Titan 343, Troll 349-351,
Umber Hulk/Vodyanoi 352-353, Wight 360, Yeti 368, Yuan-ti 369-370, Yugoloth 371, Zaratan 372, Zombie 373-374.
Dragons occupy pp65-88 (Chromatic from 65, Gem from 71, Metallic from 75, Dragon Turtle 88), dragonets 89-92,
giants 132-149. Family entries ("Beholder and Beholder-kin", "Baatezu", "Tanar'ri", "Elemental", "Golem",
"Fungus", "Plant", "Mammal", "Lycanthrope", "Snake", "Yuan-ti") carry several creatures in one entry with
subsections.

Typical entry layout (for the image pass; NO stat values here):
1. Entry name heading.
2. Stat-block table with 21 fields (key on p5): CLIMATE/TERRAIN, FREQUENCY, ORGANIZATION, ACTIVITY CYCLE,
   DIET, INTELLIGENCE, TREASURE, ALIGNMENT, NO. APPEARING, ARMOR CLASS, MOVEMENT, HIT DICE, THAC0,
   NO. OF ATTACKS, DAMAGE/ATTACK, SPECIAL ATTACKS, SPECIAL DEFENSES, MAGIC RESISTANCE, SIZE, MORALE, XP VALUE.
3. Prose sections: Combat / Habitat-Society / Ecology.
Multi-variety entries share ONE table with a column per variety (p133 "Cyclops | Cyclopskin",
p352 "Umber Hulk | Vodyanoi", p241 Mammal columns). OCR layout caveat: on several pages the stat-block
labels are read BEFORE the variety name (straight-across read), so in the text files the entry name can
appear after the "CLIMATE/TERRAIN:" line (p133, p135, p283, p352) — heading detection must account for this.

## Creatures

Relevance index: project creature → Monstrous Manual PDF page(s). Page locations only; stat values are
transcribed later in the image-verification pass (rule 1). Sources: `allowed_creatures.md` (105 sprites)
and PST `cre_full.csv` (`long_name`).

### Allowed-sprite creatures WITH a Monstrous Manual entry

| Project creature (sprite family) | MM PDF page(s) | Notes |
|---|---|---|
| Beholder, Elder Orb, Spectator, Hive Mother | 21-26 | "Beholder and Beholder-kin" family entry; Spectator ~23-24, Death Tyrant 24-26, Hive Mother 25, Elder Orb 26 |
| Death Tyrant | 24-26 | inside Beholder-kin entry |
| Gauth (Beholder Small) | 23 | inside Beholder-kin entry |
| Gas Spore (Beholder Small) | 120-121 | inside the "Fungus" entry, not Beholder-kin |
| Bombardier / Boring / Fire / Rhinoceros Beetle | 18-19 | "Beetle, Giant" entry (boring and bombardier beetle on 18; fire and rhinoceros beetle on 19) |
| Cyclops | 133 | "Cyclops" entry with a Cyclopskin column; index "Cyclops (Giant) .. 133" |
| Demilich (also Flaming Skull, Kangaxx reuse) | 222-223 | inside the "Lich" entry |
| Efreeti, Noble Efreeti (Efreeti Noble sprite) | 126-129 | "Genie" family entry — **the stat table (djinni/dao/efreeti/marid/jann columns) is all on p126**; dao prose p127, marid prose p128, jann prose p129 (stat-image pass correction) |
| Air / Earth / Fire / Water Elemental, lesser and greater | 98-106 | "Elemental" family entry: generic info 98, air elemental 99, earth elemental 99-100, fire elemental 100, water elemental 100 |
| Aerial Servant (Elemental Air Small) | 101 | "Elemental, Air Kin" subsection (with sylph) |
| Ettin (and Ettin Ghost reuse) | 135 | standalone entry, alphabetically between Giant Desert (134) and Giant Firbolg (136) |
| Tanar'ri, Fiend Blue/Green/Red sprites | 337-339 | "Tanar'ri" family entry; nabassu only mentioned on 337 (no stat block found) |
| Fire Giant, Fire Giant Mage (Giant Fire; Yaga-Shura special = reuse) | 137 | "Giant, Fire" |
| Frost Giant (Giant Frost) | 140-141 | "Giant, Frost" |
| Verbeeg (Giant Verbeeg) | 147 | "Giant, Verbeeg" |
| Clay / Flesh / Iron / Stone Golem | 164-171 | "Golem" family entry: general 164-165, clay ~164+167, flesh ~164+167, iron ~164+166, bone golem 165+168, stone 166+171, "Golem, Stone Variants" 171 (incl. juggernaut) |
| Lion, Leopard, Mountain Lion (Greatcat) | 36-37 | "Cat, Great" entry (also cheetah, jaguar); "Cat, Small" 38 |
| Harpy (and Fiendish/Infernal Harpy, Harpy Queen) | 184-185 | standalone entry |
| Histachii | 370 | "Yuan-ti, Histachii" — notable: a BG2/IWD sprite WITH an MM entry |
| Imp (and Quasit reuse) | 201 | quasit described inside the Imp entry (p201) |
| Mephit — Fire/Ice/Lava/Mist/Smoke/Steam (Imp sprite) | 202-203 | "Imp, Mephit" entry. **Correction (stat-image pass, 2026-12-16)**: the p202 stat table columns are Fire/Ice/Lava/Mist/Smoke/Steam — **there is NO Dust Mephit** (Dust is a later-edition creature); the "Dust Mephit" previously listed here was an index error, and the entry prose runs 202-203 (not 202-206) |
| Kuo-toan Captain/Monitor/Leader, Master Whip (Kuo-Toa) | 215-216 | standalone entry; **p217 is Lamia, not Kuo-toa** (stat-image pass correction) |
| Lizard Man, Lizard King, Lizard Man Elite/Shaman/Captain | 227 | "Lizard Man" entry; lizard king appears on 227 |
| Marilith (Marilith sprite; Yxunomei, Y'tossi) | 337-338 | inside "Tanar'ri"; detailed treatment on 338 |
| Minotaur (and Blind Minotaur) | 252-253 | standalone entry |
| Poison Mist, Ice Mist (Mist Creature) | 254-255 | nearest entry: "Mist, Vampiric"; Hakeashar (Planescape) has NO entry |
| Myconid, Red/Blue Myconid, Myconid King | 264-265 | "Myconid (Fungus Man)" |
| Shrieker, Spore Colony | 120-121 | inside the "Fungus" entry |
| Otyugh, Greater Otyugh | 283 | index "Otyugh .. 283" (also "Neo-Otyugh (Otyugh) .. 283" cross-ref) |
| Orog, Elite/Neo-Orog Orog, Orog Chieftain/Elite | 274-275, 281-282 | NO standalone entry; orog discussed inside "Ogre, Half-" (274-275) and "Orc" (281-282) |
| Remorhaz | 301 | standalone entry |
| Sahuagin (all three sprite variants) | 306-307 | standalone entry |
| Salamander, Fire Salamander (Salamander Fire) | 103 | "Elemental, Fire Kin" subsection; frost/ice salamander: NO entry (gelugon only mentioned pp11-12 inside Baatezu) |
| Shadow (Shadow Large; Myrkul's Sending, Severed Soul) | 312 | standalone entry; **p313 is Shedu, not Shadow** (stat-image pass correction) |
| Shambling Mound, Shambler | 293-295 | inside "Plant, Intelligent" (hangman 293; shambling mound detailed 294-295) |
| Skeleton, Skeleton Warrior, Tattered/Armored Skeleton, Temple Guardian | 315-317 | Skeleton 315, "Skeleton, Giant" 316, "Skeleton, Warrior" 317 |
| Bone Golem (Skeleton Fiend sprite) | 168 | inside "Golem" entry (Bone/Doll page) |
| Snake, Giant Snake, Boalisk (Snake; Snake Water = reuse) | 320-321 | boalisk described inside the "Snake" entry (320); "Snake, Winged" 322 |
| Troll, Giant Troll, Spirit Troll | 349-351 | standalone entry with two-headed/giant troll variants |
| Umber Hulk, Umber Hulk Elder (reuse) | 352-353 | standalone entry |
| Vodyanoi (Umber Hulk Vodyanoi sprite) | 352 | "Vodyanoi" shares the Umber Hulk stat-block page (columns "Umber Hulk \| Vodyanoi"); related to umber hulk in the text |
| Water Weird, Greater Water Weird (Water Weird sprite) | 104 | "Elemental, Water Kin" subsection |
| Wight, Imbued Wight (Wight Yellow) | 360 | standalone entry; **p361 is Will o'wisp, not Wight** (stat-image pass correction) |
| Yuan-ti, Yuan-ti Elite, Greater Yuan-ti | 369-370 | "Yuan-ti" entry; histachii subsection 370 |
| Yeti, Yeti Chieftain, Berg Yeti (Tundra Yeti) | 368 | standalone entry |
| Rabbit (also Ghost, Shadow Cavern/Portal reuse) | 244 | "Mammal, Small" section of the Mammal entry (241-245) |
| Groundhog | 244 | appears as "Woodchuck" in "Mammal, Small" |

### Allowed-sprite creatures with NO Monstrous Manual entry (lore must come from elsewhere)

| Project creature | Notes |
|---|---|
| Animated Plate Bronze/Dark/Green | MM has no animated object/armor entry; use PST/BG2 sources |
| Boar Arctic/Wild (Boar Spirit) | no boar entry; nearest is "Lycanthrope, Wereboar" 235 |
| Burning Man | no entry |
| Dancing Sword (Magical Sword, Bone Blade, Ras, Sword) | no entry (dancing sword is a magic item, not a creature entry) |
| Demogorgon | no entry (check Monstrous Compendium volumes / BG2 sources) |
| Deva Monadic, Fallen Deva, Planetar, Fallen Planetar, Solar | no entries — the Planescape celestials are not in the MM |
| Melissan (special) | no entry |
| Raver / The Ravager (special) | no entry; the sprite's Pit Fiend use → Baatezu entry 11-13 |
| Slayer (also Pit Fiend, Bhaal, Ka'rashur reuse) | no entry |
| Yochlol | no entry |
| Golem Ice (Ice Golem, Cryonax), Magic Golem, Adamantite/Guardian Golem, Golem Mini | no entries; "Lesser Clay Golem" (Golem Mini) can borrow Clay Golem 164+167 |
| Panther, Fell Cat, Panther Spirit, Guenhwyvar (Greatcat Panther) | no panther entry; nearest "Cat, Great" 36-37 (panther mentioned only in passing on 56) |
| Deer, Moose, Pheasant | no entries (incidental mentions only, e.g. moose 332, pheasant 183) |
| Wizard Eye / Observer / Eye of the Beholder / Eye of the Dead | no standalone entry; "wizard eye" mentioned inside "Homonculous" (192); floating-eye relatives in Beholder-kin 21-26 |
| Ettin Ghost, Snake Water, Umber Hulk Elder, Giant Fire Yaga-Shura (special), Beholder Small, Fiend sprites | sprite-reuse rows — lore taken from the base creature's entry above |

### PST creature spot-checks (`cre_full.csv` long_name)

| PST creature | MM PDF page(s) | Notes |
|---|---|---|
| Tiefling ("Tiefling Painter" x1) | NONE | Planescape-specific; use Planescape books |
| Succubus | not a PST CRE; MM: mentioned on 337 only | no MM entry/stat block (inside Tanar'ri) |
| Glabrezu, Greater Glabrezu | 337-338 | inside "Tanar'ri" |
| Modron (x8) | NONE | Planescape-specific |
| Black / Green / Red Abishai | 11-12 | inside "Baatezu"; abishai detailed on p12 (index "Green Abishai (Baatezu) .. 11") |
| Lemure (x2) | 11-12 | inside "Baatezu" hierarchy |
| Cornugon (x3) | 11 | mentioned in the Baatezu hierarchy on p11; no dedicated description found |
| Dabus (x2) | NONE | Planescape-specific |
| Giant Skeleton (x3) | 316 | "Skeleton, Giant" (index cross-ref confirms) |
| Zombie (x19), Zombie Worker (x50), Nameless Zombie, Zombie Bodyguard | 373-374 | "Zombie" entry |
| Ghoul (x19), Knifed Ghoul | 131 | "Ghoul" entry |
| Cranium Rat (x6) | 300 | generic rat lore only; cranium rat itself is PST-specific |

## Places, people, factions

Not applicable (monster reference). Planar content is incidental inside creature entries only: baatezu and
the Nine Hells (p12), tanar'ri and the Abyss (pp337-338), elementals and the Inner Planes (p98, which
refers the reader to the Manual of the Planes), githyanki (p153). No Planescape factions or Sigil content
(the book predates/ignores them). One curiosity to flag: the "Arcane" entry (pp8-9) — an obscure race of
12'-tall blue giant magic-item merchants (sell spelljamming helms, invisibility + dimension door). Not a
project creature, but it is the only Spelljammer-adjacent entry found; recorded here so nobody "discovers"
it twice.

## Encounter tables and scenes

- Appendix II: Monster Summoning tables (pp377-378): summoning tables by creature type plus "Special
  Encounters" rolls — purpose and pages only, no values (image pass if ever needed).
- Appendix I (pp375-376): instructions for the blank monster form — monster-creation design guidance.
- Appendix III (p379): NPC parties.
- Per-entry encounter data lives in each stat block's NO. APPEARING / TREASURE / FREQUENCY fields and in
  the Habitat/Society prose (e.g. orc lair contents p282) — values to be read in the image pass only.

## Ideas for the game (INFERRED)

- INFERRED: This book is the canonical lore/stat REFERENCE for the stage-12 porting spec and the
  `creature_lore_database` image pass. The relevance tables above are the lookup table: for each allowed
  sprite family they say whether MM lore exists and on which page(s) to render.
- INFERRED: ~40 allowed-sprite families have entries; roughly a dozen do not (celestials, Demogorgon,
  modron, tiefling, burning man, animated plate, slayer, yochlol, ice golem, panther, deer/moose/pheasant,
  wizard eye). For those, lore comes from the Planescape books (`psmc1-3`, `factol`, etc.) or BG2 sources —
  mark "no MM entry" in the port spec so nobody hunts for it here.
- INFERRED: Family entries mean one page range covers several project sprites (e.g. pp21-26 covers
  Beholder, Spectator, Death Tyrant, Hive Mother, Elder Orb, Gauth; pp164-171 covers five golem types).
  The image pass should render the whole family range once per sprite family.
- INFERRED: The index (pp380-384) is the fastest way to locate a variety's stat block (it gives
  variant→entry→page cross-refs like "Giant Skeleton (Skeleton, Giant) .. 316"); its dot-leader OCR is
  garbled, so use it as a pointer and verify on the entry page.
- INFERRED: PST's baatezu/tanar'ri/undead CREs (abishai, lemure, cornugon, glabrezu, giant skeleton,
  zombie, ghoul) can cite MM pages directly; PST's Planescape natives (modron, dabus, tiefling) cannot.
- Stat values: NEVER transcribe from this text layer into the database — image pass only (rule 1).