# Planescape: The Eternal Boundary (`eternal`)

| Status | in progress |
|---|---|
| Read up to | PDF p. 40 — full book read (prose p002-p033, maps p034-p039; p006/p026/p030 are art pages with no text) |
| Printed page | PDF page minus 1 (N=1; footers verified: PDF p. 14 = "13", p. 18 = "17", p. 19 = "18", p. 25 = "24") |
| OCR quality | clean prose (`#ocr` throughout; spot-check pages 18, 22, 25 clean per book_text_quality.md). Map pages OCR into fragment strings; read for layout only |

**What the book IS:** a 40-page AD&D 2e Planescape **adventure module** (product 2601, TSR, © 1994,
designer L. Richard Baker III — PDF p. 1-2 / printed UNKNOWN). Designed for 4-6 characters of
levels 1-3 (PDF p. 4 / printed 3), set in Sigil. Three chapters: The Hive, The Mortuary,
The Eternal Boundary (Citadel of Fire). Plot: Green Marvent's mercenary band the **Illuminated**
fakes the deaths of Hive barmies/bubbers, "cremates" them through a Mortuary portal to an abandoned
efreeti palace (**Citadel of Fire**) on a rock island in the Elemental Plane of Fire, revives and
brainwashes them with a staged "divine intervention", and returns them to Sigil weekly via a Lower
Ward portal as loyal faction agents (PDF p. 3, 27 / printed 2, 26). Gatefold Map One = Hive overview;
Map Two = the Black Sail; Citadel of Fire and Mortuary maps in back (PDF p. 34-39).

## Contents with pages

| Section | PDF pages | printed |
|---|---|---|
| Cover | p001 | — |
| Contents + credits | p002 | — |
| An Introduction: background, adventure summary, preparing for play | p003-p004 | 2-3 |
| Factions overview + per-faction AGENDA blurbs | p004-p005 | 3-4 |
| NPC: Derioch Ysarl | p005 | 4 |
| NPC: Shadowknave, Mordrigaarz Antill, Toranna the Gray | p007 | 6 |
| NPC: Imogen; It Begins; Faction Start / Nonfaction Start | p008 | 7 |
| Chapter I: The Hive (intro, Hive locations, 7 encounters) | p009-p014 | 8-13 |
| Chapter II: The Mortuary (starts PDF p. 15 / printed 14, matches contents) | p015-p025 | 14-24 |
| — chapter intro + City of Sigil | p015-p016 | 14-15 |
| — Funeral Dirge / The Factol's Hand | p016 | 15 |
| — The Black Sail / Eliath's Chant | p017-p018 | 16-17 |
| — The Dancing Man Returns / Shadows Abroad in Sigil | p018 | 17 |
| — The Mortuary dungeon (Areas 1-34) | p019-p025 | 18-24 |
| Chapter III: The Eternal Boundary (Citadel of Fire, Areas 1-16 + finale) | p027-p033 | 26-32 |
| Maps: Hive area (Gatehouse/Night Market/Mortuary/Blood Pit/Butcher's Block) | p034 | — |
| Map: The Black Sail tavern | p035 | — |
| NPC asterisk table + MONSTER GROUPS stat page | p036 | — |
| Map: The Citadel of Fire | p037 | — |
| Map: The Mortuary, main floor | p038 | — |
| Map: The Mortuary, upper floor + Overvault | p039 | — |
| Back cover (trademark page) | p040 | — |
| Art/map pages, no text | p006, p026, p030 | — |

## Creatures

Name, page, one-line use. Details go in `creature_lore_database.json`.
**Stats: not transcribed (image pass pending)** — the book has full stat blocks (NPC "asterisk
table" + MONSTER GROUPS, PDF p. 36, and inline NPC stats in Ch. I-II); per rule 1 none are cited
here. Monster-group entries on p. 36: Collectors/craftsmen, Bleakers/Doomguards, Xaositect
mercenaries, Shadowknave's bashers/Illuminated guards, Dustmen elite guards, **Dustman Captain
(githzerai F3/W3, with ESP)**, Dustmen average, Dustmen/Illuminated priest, plus the Dancing Man,
Tylaric Stormwing, Mourner Tom, Xaositect priest, Eliath, Zaren, Hurfang (hobgoblin chief), Trent,
Brandal (PDF p. 36).

PST-match status checked against `research/creatures/planescape/cre_full.csv` (1,093 PST CREs)
and `research/creatures/allowed_creatures.md` (105 BG2/IWD sprites). **PARTIALLY VERIFIED.**

**Undead (the module's monster core — all Mortuary/Citadel guards):**
- **Skeleton** — laborers "throughout the building" (PDF p. 20 / printed 19); Area 11 guards (four,
  PDF p. 22 / printed 21); Area 6 four huge "animated hill giant skeletons" in bronze armor (PDF p.
  21 / printed 20); Area 26 "monster skeletons" (PDF p. 24 / printed 23); Area 33 six battle-axe
  skeletons (PDF p. 25 / printed 24); vault Option 2 animating skeletons (PDF p. 21 / printed 20).
  — PST HAS them: `cl_3_Skeleton_Worker` (Skeleton Worker, DN_SKEL*/SKELW* family),
  `Skeleton_Armored` (Giant Skeleton: SKELAR/SKELG/ROYALGD), `cl_3_Skeleton_Priest` (Hargrimm the
  Bleak, HARGRI). PST-native, zero port cost. BG2/IWD spares if wanted: Skeleton Warrior MSKA
  (0xEB10), Skeleton Monster MSKT (0xEB00), Skeleton Fiend MSKB (0xEB20).
- **Zombie** — laborers, embalmers' helpers, Area 2 door-warden's two, Area 21 six, Area 22 six,
  Area 25 portal-watch zombie, Area 30 four, Area 32 four (PDF p. 20-25 / printed 19-24).
  — PST HAS them: `cl_4_Zombie_Male`/`cl_4_Zombie_Female` (Zombie Worker family, incl. DUSTMAN-
  faction ZOMMBAR/ZOMFBAR "Zombie Bodyguard" — the module's Dustmen-zombie laborers map 1:1).
  PST-native.
- **"Juju zombie"** — Areas 29 and 32 night guards (PDF p. 25 / printed 24). Planescape-specific
  undead; **no PST CRE and no allowed_creatures match (grep "juju" = 0 hits)** → would need a new
  CRE on a PST zombie body (allowed by project rules) or substitution with plain zombies.
  PARTIALLY VERIFIED (absence).
- **Ghoul + ghast** — vault Option 1: "eight ghouls led by a ghast" (PDF p. 21 / printed 20);
  catacomb wandering-monster suggestion "ghouls, mummies, or wraiths" (PDF p. 19 / printed 18).
  — PST HAS ghouls: `cl_4_Ghoul_Male`/`cl_4_Ghoul_Female` (GHOULM*/GHOULF*, incl. Acaste "Ancient
  Ghoul" on `Ghoul_Queen_Acaste`, GHOULSG). Ghast/mummy: no PST CRE found; not in
  allowed_creatures.md → UNKNOWN.
- **Wight, wraith, spectre** — "freewilled undead such as wights and wraiths stay out of the more
  public areas" (PDF p. 20 / printed 19); vault Option 3 "a spectre and 1d6 wraiths" (PDF p. 21 /
  printed 20). — grep of cre_full.csv found **no** PST wraith/wight/spectre/mummy/lich CREs.
  allowed_creatures.md rule 3: a large shadow sprite may play a wraith/allip; Demilich MDLI
  (bg2ee/iwdee 0x7F0E) exists. Port plan needed — INFERRED hook only.
- **Lich** — Factol **Skall**, "a powerful lich named Skall (monster/W19/Du/NE)", Dustmen factol for
  centuries, uses illusions to present different faces (PDF p. 24 / printed 23). No PST lich CRE;
  Demilich MDLI is the nearest allowed sprite. Boss NPC, likely not a port target.

**Demons / extra-planar:**
- **Glabrezu / hezrou** — Skall's "very powerful tanar'ri familiar (a glabrezu or hezrou is
  appropriate)" guarding Area 31 (PDF p. 25 / printed 24). — PST HAS glabrezu: `Glabrezu` sprite
  (GLABREZ, GLABREZX, AGRIL "Agril-Shanak", BOXDMN2, and Ilquix the disguised bar patron).
  Hezrou: no PST CRE; allowed_creatures has generic Tanarri MTAN (bg2ee/iwdee 0x1100).
  PARTIALLY VERIFIED.
- **Stone golem** — Area 12 Upper Terrace: "huge stone statue" that is actually a stone golem placed
  by Marvent, orders from Imogen only, attacks fire elementals (PDF p. 31 / printed 30).
  — PST has a stone-golem body: GHOULSG "Ghoul Stone Golem / Stone Statue" on
  `Ghoul_Male_Stone_Golem` sprite (a recolor/reuse hook), plus PST Iron Golem (IRONGOLM/COAX,
  `STAR_Iron_Golem`). allowed_creatures hook: Golem Clay MGLC (bg2ee/iwdee 0x7F07, "Used by" lists
  **Stone Golem**, Clay Golem, Flesh Golem). PARTIALLY VERIFIED — good port hook.
- **Fire elementals** — the threat the golem fights; "denizens of the plane of Fire" may threaten
  the Citadel (Areas 8, 12; PDF p. 29, 31 / printed 28, 30). — no PST CRE; allowed_creatures has
  Elemental Fire MFIE (bg2ee/iwdee 0x7310), MFIS small, MELF. Port hook exists. PARTIALLY VERIFIED.
- **Efreeti** — background only: the Citadel "was once the palace of an efreeti prince" (PDF p. 27 /
  printed 26). No efreeti in PST; allowed_creatures has Efreeti Noble MDJL/MDJL_E1 (bg2ee/iwdee
  0x7F41). Hook exists if a Citadel efreeti is ever wanted. PARTIALLY VERIFIED.

**Humanoids / others:**
- **Hobgoblin** — the Citadel's hired mercenary garrison: Area 2 guard platform with ballista, Area
  4 kitchen detail, Area 5 quarters (chief **Hurfang**), Area 14 (PDF p. 28-32 / printed 27-31).
  Enlisted by Marvent in Plague-Mort (PDF p. 29 / printed 28). — **No PST CRE and no
  allowed_creatures match (grep = 0 hits)** → new CRE on a PST humanoid body per project rules, or
  recolor an existing guard body. Owner decision needed. PARTIALLY VERIFIED (absence).
- **Githzerai** — Imogen, F5/M5 Illuminated commander (PDF p. 8 / printed 7); a Dustman dorm race
  roll "4 = Githzerai" (PDF p. 23 / printed 22); the Dustman Captain monster group is githzerai
  (PDF p. 36). — PST HAS them: `cl_4_Githzerai` (Dak'kon, GITH/GITH2 townspersons, BURGHER,
  CRSDSTL, KIINA, HAILCII, KELLERA, GAOHA, 3PLANES, ANAZI) + Githyanki (GITHSOL*, GITHANG).
  PST-native, zero port cost. Note: PST's own Dustman Captain is githzerai too — nice overlap.
- **Tiefling** — Bendon Mawl (PDF p. 8 / printed 7); Dustman dorm race roll "5 = Tiefling" (PDF p.
  23 / printed 22). — PST HAS them: `cl_1_Annah`, `cl_4_Tiefling_Goat`, `cl_4_Male_Tiefling`
  (Annah, Brasken, Sev'Tai, Lower Ward Townspersons, Jhelai, Kimasxi, etc.). PST-native.
- **Lizard man** — Black Sail bouncer, "tough", stays out of sight (PDF p. 17 / printed 16).
  — NOT in PST CREs; **port hooks in allowed_creatures.md: Lizard Man MLI2 (iwdee 0xE510), Lizard
  Man Elite MLIZ (bg2ee/iwdee 0xE500), Lizard King MLI3 (iwdee 0xE520)**. PARTIALLY VERIFIED.
- **Ogre** — Trunfeld Three-teeth, Butcher's Block keeper, "remarkably bright for an ogre",
  information broker (PDF p. 11 / printed 10). — NOT in PST CREs; NOT in allowed_creatures.md
  (no ogre sprite) → new CRE on a PST body or cut. PARTIALLY VERIFIED (absence).
- **Gnome** — Felgar, Blood Pit tapster (PDF p. 11 / printed 10). PST gnome CREs: not checked
  (pattern missed) — UNKNOWN.
- **Gargoyle** — Area 7 Grand Stair: two gargoyle statues are a flame-breathing trap (PDF p. 29 /
  printed 28). Trap statues, not living creatures in the text; no PST/allowed match anyway.
- **Abyssal lord names chanted** — Baphomet, Pazrael, Fraz Urbłłu [sic, Fraz-Urb'luu], Juiblex,
  Laogzed, Zuggtmoy (PDF p. 12 / printed 11). Names only, no stat blocks. **Tripwire: the Abyss.**
- "shadow fiend eating souls" — only a drunk gnome's false rumor, a Guvner unseating the Lady of
  Pain (PDF p. 11 / printed 10). Not a real creature in the text.

## Places, people, factions

**Places (Sigil — PST territory):** the Hive ward (PDF p. 9 / printed 8); **Gatehouse** — Bleak
Cabal almshouse, deliberately unmapped "wrong track" (PDF p. 10 / printed 9); **Gatehouse Night
Market** (PDF p. 11 / printed 10); **Butcher's Block** alehouse — Shadowknave's lodging (PDF p. 11 /
printed 10); **Blood Pit** arena (PDF p. 11 / printed 10); **the Mortuary** — Dustmen HQ in the
Hive, ringed by "Sigil's Unctean" slums [OCR garble of the surrounding district name] (PDF p. 16 /
printed 15); **Black Sail** tavern in the **Lower Ward** near **the Armory**, between two armories
(PDF p. 17 / printed 16); **Sign of the Crooked Sword** tavern (PDF p. 8 / printed 7); Lower Ward
portal sites: the return portal from the Citadel lands in "a dark alleyway in the Lower Ward" (PDF
p. 31 / printed 30), weekly recruit shipments use "the Lower Ward portal" (PDF p. 27 / printed 26);
Gymnasium and Market Ward named as PC-ward prep (PDF p. 16 / printed 15); traders from **Ribcage**
at the Black Sail (PDF p. 17 / printed 16). **PST-area flags: Hive, Mortuary, Gatehouse, Lower Ward,
Armory/Great Foundry country, Ribcage (Clerk's Ward district) — this adventure runs through PST
map territory end to end.**

**Places (other planes):** Plague-Mort, Outland burg — Illuminated home base, also has a Mortuary
portal destination (graveyard, Area 25) and a Xaos portal (Area 34) (PDF p. 3, 24-25 / printed 2,
23-24); Xaos, Outland burg — Mordrigaarz's home, Dustmen smuggle-out portal (PDF p. 7, 25 / printed
6, 24); Toril, prime — Eliath's and Toranna's birthworld (PDF p. 7, 17 / printed 6, 16); Elemental
Plane of Fire — the Citadel: black-stone asteroid, 100-yard breathable-air zone kept by an enchanted
gem on the temple altar; former efreeti prince's palace (PDF p. 27, 31 / printed 26, 30);
**Negative Energy Plane** — Area 29's eastern closet is a portal to "the citadel of the Dustmen on
the Negative Energy Plane" (PDF p. 25 / printed 24); Oerth / Furyondy — Tylaric's home (PDF p. 18 /
printed 17); Isle of Black Trees, legendary demi-plane, the MacGuffin (PDF p. 8 / printed 7).
**Tripwire flags: the Abyss (demon-lord names, Tylaric's backstory), Carceri + Mechanus + Arcadia +
Limbo + Pandemonium (all named as Mortuary interment-chamber portal destinations, Area 5 PDF p. 20 /
printed 19 and Area 23 PDF p. 23 / printed 22; Area 24 buries a Dustman via a Pandemonium portal),
Elysium/Gray Waste/Beastlands/Ysgard/Acheron also named. No Baator, Fortress of Regrets, Rubikon,
Dream World references found.**

**People:** Green Marvent (sorcerer, Illuminated leader, PDF p. 3 / printed 2); the Shadowknave
(half-elf wizard, Sigil agent, PDF p. 7 / printed 6); Toranna the Gray (priest of **Cyric** posing
as Dustman, runs Mortuary interments, PDF p. 7 / printed 6); Imogen (githzerai, Citadel commander,
PDF p. 8 / printed 7); Mordrigaarz Antill (Xaositect, potential ally, PDF p. 7 / printed 6); Derioch
Ysarl (Bleak Cabal mage, PDF p. 5 / printed 4); Bendon Mawl (tiefling, Faction Start quest-giver,
PDF p. 8 / printed 7); Gedramak Ironfist (Signer dwarf, Nonfaction Start quest-giver, PDF p. 8 /
printed 7); Eliath (madman → brainwashed Doomguard, PDF p. 17 / printed 16); Tylaric Stormwing (the
Dancing Man's sane identity, PDF p. 18 / printed 17); Factol **Skall** (lich, Dustmen factol, PDF p.
24 / printed 23); **Komosahl Trevant** (human W12, second-ranking Dustman, PDF p. 24 / printed 23);
Trunfeld Three-teeth, Felgar, Mourner Tom, Zaren (see Creatures/above). Citadel staff: **Alver Kend**
(Illuminated priest, receiving platform, PDF p. 28 / printed 27); **Brandal** (chief priest, runs
the "divine interventions", PDF p. 29, 31 / printed 28, 30); **Margram** (his acolyte, PDF p. 29 /
printed 28); **Hurfang** (hobgoblin chief, PDF p. 31 / printed 30); **Trent** (Captain of the
Guards, PDF p. 31 / printed 30); the four treated barmies **Alvion, Clarent, Shillman, Ulfwood**
(PDF p. 32 / printed 31). Deity/name mentions: Lathander (PDF p. 17 / printed 16), Saint Cuthbert
(PDF p. 18 / printed 17), Cyric (PDF p. 7 / printed 6), wizards Talmizar (*The Gray Realm*) and
Rhaunades (PDF p. 17-18 / printed 16-17).

**Factions:** involved — Bleak Cabal, Dustmen (unwittingly used, then hostile), Xaositects,
Guvners/Harmonium/Mercykillers, Society of Sensation, Collectors (corpse-looting faction, PDF p. 12
/ printed 11), Doomguard, Sign of One, Ciphers (PDF p. 4 / printed 3). Neutral — Transcendental
Order, Athar, Believers of the Source, Fated, Free League, Revolutionary League (PDF p. 4 / printed
3). Each involved faction gets an AGENDA blurb (PDF p. 4-5 / printed 3-4). The Illuminated are a
prime-material mercenary band from Plague-Mort, not a Planescape faction; their symbol is a lidless
eye (PDF p. 29 / printed 28).

## Encounter tables and scenes

- **Chapter I encounter lineup** (PDF p. 9 / printed 8): "The Dancing Man", "The Collectors", "The
  Bleakers" — any order; "A Shadow in Sigil" on long wandering; "The Chaosmen" if the search drags.
  **A reusable Hive random-encounter skeleton.**
- **Hive flavor-encounter list** (PDF p. 10 / printed 9): Harmonium patrol of five 0-level
  fighters; beggar + 1st-level-thief cutpurse duo; beggar with 10 more who pelt garbage if stiffed;
  insulting drunk; peddler with a worthless "amulet"; gang of ten 0-level thugs shaking down 1d6
  gp/character; sedan-chair VIP with guards. **GOLD for Hive ambient encounters.**
- **The Dancing Man** (PDF p. 12 / printed 11): barmy chanting Abyssal lord names; feigned-dead by
  the Shadowknave offscreen; "found stone dead without a mark on him".
- **The Collectors** (PDF p. 12 / printed 11): six corpse-looters led by Mourner Tom; non-combat;
  info on the death pattern; point PCs to the Mortuary.
- **The Bleakers / The Cabal's Chant** (PDF p. 12-13 / printed 11-12): Derioch confronts the PCs in
  a tavern, can be talked down, becomes an unreliable ally.
- **The Chaosmen / The Chaosman Chant** (PDF p. 13-14 / printed 12-13): Mordrigaarz + mercenaries +
  priest alley ambush; surrender/interrogate/fight; word-transposed dialogue; free info.
- **A Shadow in Sigil** (PDF p. 14 / printed 13): Shadowknave + 4 hired swords feign-death a bubber
  in an alley; fight until 2 down then retreat; if captured he blames the Dustmen; following them
  sets up the Butcher's Block ambush.
- **Chapter II lineup** (PDF p. 15 / printed 14): Funeral Dirge → The Factol's Hand → The Black
  Sail → The Mortuary dungeon, with The Dancing Man Returns and Shadows Abroad in Sigil as
  interstitial random meetings.
- **Funeral Dirge** (PDF p. 16 / printed 15): open Mortuary visit; six Dustmen guards; Toranna
  confirms the "incineration" and shows the portal; alerts the Shadowknave after.
- **The Factol's Hand** (PDF p. 16-17 / printed 15-16): Bendon Mawl summons; Black Sail rumor;
  supplies oil of elemental invulnerability + potion of invisibility.
- **The Black Sail** (PDF p. 17 / printed 16): Lower Ward tavern scene; bribeable maid; lizardman
  bouncer; Eliath with four Doomguards; trailing/ambush sub-encounters.
- **Eliath's Chant** (PDF p. 17 / printed 16): cover story breaks; the "second chance" tale;
  Talmizar/Rhaunades leads (dead end + sequel hook, DM note PDF p. 18 / printed 17).
- **The Dancing Man Returns** (PDF p. 18 / printed 17): Tylaric Stormwing, sane and recruited;
  Abyss backstory; Saint Cuthbert "vision". Joinable NPC.
- **Shadows Abroad in Sigil** (PDF p. 18 / printed 17): night subduing ambush at the PCs' lodging
  (hoods, capture rules, surprise bonuses, armor-donning penalty). **GOLD: capture scene feeding
  the Mortuary dungeon (prisoners to Area 11).**
- **The Mortuary dungeon** (PDF p. 19-25 / printed 18-24): 34 areas on the gatefold map (main floor
  PDF p. 38, upper floor + Overvault PDF p. 39). Entry options: sneak (2 doors), play dead
  (funeral procession; bodies to Area 22), bluff, or get captured (Illuminated → Area 11; Dustmen →
  Area 10 "until Factol Skall"). Hundreds of keyed portals; Fire portal in the Overvault (Area 30),
  key = red glass bead (consumed on use). Catacombs below, unmapped, DM-expandable.
  - **Interment-chambers table** (Area 5, PDF p. 20 / printed 19): 1d6 — nothing / funeral
    decorations (Upper Plane colors or "infernal trappings") / prepared body / two passive cleaning
    zombies / 1d4-Dustmen interment party that apprehends intruders.
  - **Storage-rooms table** (Area 9, PDF p. 21 / printed 20): 1d6 — empty / supplies / food+drink+
    rats / weapons+armor / burial materials / 2d6 zombies or skeletons on order (25% "attack
    intruders").
  - **Vault options** (Area 10, PDF p. 21 / printed 20): ghouls+ghast / animating skeletons with -4
    turning + sarcophagus skeleton warrior / spectre + 1d6 wraiths with flee chance. Niche treasure
    rolls (10% jewelry, 5% armament, 1d20 magical).
  - **Toranna's vault** (Area 11, PDF p. 22 / printed 21): 4 skeleton guards; her cache — Mortuary
    map with Fire portal circled, journal of ~40 diverted bodies (incl. Eliath, Tylaric), Marvent's
    letter (mark behind right ear; revive in six or eight hours), "Shadowknave at the Blood Pit, 8
    o'clock" note, potions/oil/scroll. PCs' prison if captured.
  - **Dormitory class/race tables** (Area 18, PDF p. 23 / printed 22): 1d6 class (Fighter/Thief/
    Priest/Mage) × 1d6 race (Human/Githzerai/Tiefling/Other) — quick NPC generation.
  - Notable areas: 6 Central Chamber (passive giant skeletons + hidden flame tongue loot), 24
    Burial Party (Pandemonium portal), 25 Active Portal (keyless Plague-Mort graveyard portal,
    escape route), 26 Faction Armory (monster skeletons, dart-trap magic-weapon trunk), 27 Council
    Chamber (poison crossbow + trapdoor), 28 Secretary's Office (Komosahl Trevant — "shouldn't win
    any fight here"), 29 Factol's Office (juju zombies, Negative Energy Plane portal, Skall), 30
    Overvault (Toranna mid-crime with a feign-dead barmy; 4 zombies + assistant), 31 Factol's
    Quarters (glabrezu/hezrou familiar), 32 Faction Laboratory, 33 Shrine (6 axe skeletons), 34
    Guard Chamber (permanent Xaos portal, escape route).
- **Chapter III: Citadel of Fire** (PDF p. 27-33 / printed 26-32): rock island in the Elemental
  Plane of Fire, 100-yard air bubble (gem in the Area 10 temple altar; shatter it = "The Flames"
  escape clock, one turn). Three approach plans: assault / masquerade as a deader (marked bodies go
  to Area 16 cells) / bluff. Areas 1-16 (map PDF p. 37): 1 Receiving Platform (Alver Kend + 3
  guards), 2 Guard Platform (hobgoblins + ballista), 3 Lower Gallery (illusion-dressed "Hall of
  Judgment", glyph trap), 4 Lower Hall (the "divine performance" stage), 5 Guard Quarters
  (hobgoblins), 6 Kitchen, 7 Grand Stair (flame-gargoyle trap), 8 Battle Landing, 9 Guard Tower
  (archers, 75% cover), 10 Upper Hall/temple (Brandal + Margram; the air gem; secret passage with
  sepia snake sigil), 11 Empty Quarters, 12 Upper Terrace (**stone golem** statue, 4 mercenaries),
  13 Marvent's Portal (obsidian doorway to a Lower Ward alley; passwall-keyed), 14 Officer's
  Quarters (Hurfang + Trent), 15 Imogen's Quarters (dart-trap trunk, spellbook, escape passage), 16
  Guest Chambers (nine cells; the four treated barmies Alvion, Clarent, Shillman, Ulfwood).
  - **The Illuminated** (PDF p. 33 / printed 32): Imogen's mobile reaction force, timed 1-3 turns
    after suspicion; surrender → cells + execution order in two days; fight → she mobilizes the
    stone golem if beaten.
  - **The Flames** (PDF p. 33 / printed 32): atmosphere-collapse chase sequence.
  - **Finishing the adventure** (PDF p. 33 / printed 32): rescue barmies + destroy gem + escape via
    portal; jailbreak option; +1,000 XP bonus per survivor (DM note).
- **Stat reference pages** (PDF p. 36): NPC asterisk table + MONSTER GROUPS — full stat blocks for
  every recurring NPC and the eight monster groups. **Stats: not transcribed (image pass pending).**

## Ideas for the game (INFERRED)

- INFERRED: The adventure is set almost entirely in **PST's own areas** — Hive, Gatehouse, Night
  Market, Mortuary, Lower Ward portals, Black Sail near the Armory (PDF p. 9-17, 31) — so its
  scenes, NPCs and encounter skeletons map directly onto PST:EE geography. The Mortuary dungeon
  (PDF p. 19-25) overlaps PST's own Mortuary location; treat as companion lore, not a duplicate map.
- INFERRED: The Hive flavor-encounter list (PDF p. 10 / printed 9) is a ready template for ambient
  Hive random encounters: patrol, beggar-cutpurse, thugs, drunk, peddler, sedan chair.
- INFERRED: The "false death / feign-death barmy who comes back wrong" motif (Dancing Man, PDF p.
  12; Tylaric, PDF p. 18) fits PST's dead-walking themes and could seed encounters with zero new
  monsters — e.g. a "dead" Hive denizen who returns serene and purposeful, watching the PM.
- INFERRED: Port-hook scoreboard (all PARTIALLY VERIFIED, see Creatures):
  - **Free (PST-native):** skeleton, zombie, ghoul, githzerai, tiefling, glabrezu, stone-golem body
    (GHOULSG recolor), Dustman-captain-is-githzerai overlap.
  - **Allowed-sprite hooks:** Lizard Man MLI2/MLIZ (Black Sail bouncer), Skeleton Warrior/Monster/
    Fiend MSKA/MSKT/MSKB (Mortuary "monster skeletons"), Stone Golem via Golem Clay MGLC, Fire
    Elemental MFIE (Citadel ambient), Efreeti Noble MDJL (Citadel lore), Demilich MDLI (Skall-adjacent).
  - **No hook — owner decision:** hobgoblin (Citadel garrison — biggest creature presence in Ch.
    III), ogre (Trunfeld), juju zombie, ghast, mummy, wraith/spectre/wight (shadow-sprite reuse per
    allowed_creatures rule 3 is the only route).
- INFERRED: The Mortuary's portable encounter tables (interment chambers 1d6, storage rooms 1d6,
  vault options, dormitory class/race tables — PDF p. 20-23) are small, reusable generators for a
  PST Mortuary/Hive encounter mod without touching stats.
- INFERRED: Chapter III's Elemental Plane of Fire / Citadel of Fire is tripwire-plane material
  (background lore, portal destinations), not a PST:EE location; the Negative Energy Plane Dustmen
  citadel mention (Area 29, PDF p. 25 / printed 24) is a nice lore tie for Dustmen content.
- INFERRED: Faction AGENDA blurbs (PDF p. 4-5 / printed 3-4) give per-faction reactions to a
  "barmies dying in the Hive" event — useful template for faction-reaction encounters in a mod
  (Bleak Cabal witch-hunt, Xaositects fanning chaos, Sensates protective of members).