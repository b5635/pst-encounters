# MC1 Monstrous Compendium (`mc1`)

| Status | done |
|---|---|
| Read up to | Light pass, NOT a read-through: front matter pp1-7 read in full (cover, "How To Use This Book", alphabetical index, terrain/summoning tables), first 1-2 lines of every page p1-p154 mapped for entry headings, targeted greps for project creatures and for every MM-"no entry" candidate. No entry read end-to-end except spot checks (Beholder p13, Golem p63 heads/tails). |
| Printed page | Offset UNKNOWN — the text layer contains NO printed page numbers (no footers/headers survived OCR; verified by head/tail sampling of pp5, 10, 20, 50, 100, 150, 153-154 and a numeric-line grep over pp1-29, which found only in-table values). Entries run PDF p8 ("Aerial Servant", first alphabetical entry) to p144 ("Zombie"); IF the first entry page is printed p1 then N=7, but this is INFERRED, unverified. Cite mc1 as "PDF p. N / printed UNKNOWN" until an image pass confirms. Do not confuse with `mm` (N=0, verified). |
| OCR quality | text layer; stat label/value runs separated and reordered like `psmc1` (see `book_text_quality.md`) — prose safe, stats need image verification |

Book identity (VERIFIED from cover/credits OCR): the cover reads "Advanced Dungeons & Dragons **2nd Edition**
Monstrous
Compendium VOLUME ONE" — this is the 1989 2e MC1, NOT a 1e book (the task brief assumed 1e; the text says
otherwise). Credits colophon at the foot of PDF p3: © 1989 TSR, ISBN 0-88038-738-6, code "2102XXX1501"
(matches catalog id TSR 02102). Its stats are therefore already 2e, like the project's needs — but the
Monstrous Manual (`mm`, 1993) later superseded the MC volumes and reworked most of this content.

## Contents with pages

Structure map (entry headings from the first-line scan of all 154 page files; PDF pages):

| PDF pp | Content |
|---|---|
| 1 | Cover (2nd Edition Monstrous Compendium Volume One; Jeff Easley cover art) |
| 2 | "How To Use This Book" — the MC stat-field key (CLIMATE/TERRAIN … XP VALUE), looseleaf format note |
| 3 | "Alphabetical Index to Monstrous Compendium I" — variant→main-entry→Comp.-volume cross-refs (e.g. "Eye of the Deep → Beholder", "Quasit → Imp", "Vodyanoi → Umber hulk"); OCR shows Name/Section/Comp. columns, no usable page numbers. Credits colophon printed at page foot. |
| 4-7 | Encounter/guideline tables: Terrain Guide + Monster Summoning I-VIII, Aquatic Monster Summoning, Conjured Animals (p4); regional wilderness tables — Arctic/all-terrain (p5), "Inhabited or Patrolled Areas" (p6), Waterborne/salt water (p7) |
| 8-144 | The A-Z monster entries, alphabetical, one family per entry, multi-creature column format (see below). Last named entry: Zombie p144. |
| 145 | Unlabeled stat-label column (OCR fragment; no creature heading — unresolved, likely a summary/chart sheet) |
| 146-154 | Art pages and back matter; p154 = back cover (TSR order info, © 1989) |

Format: the 1e/2e "Monstrous Compendium" looseleaf format — pages carry SEVERAL related creatures side by
side as stat-block COLUMNS (e.g. p13 "Beholder | Eye of the Deep", p92-95 "Men" with ~15 human NPC types as
columns, p50-52 Genie family djinn/dao/efreeti), followed by Combat / Habitat-Society / Ecology prose per
creature. Close variants get a subsection after the main entry (stated on p2). Unlike `mm` (one entry per
creature/family, strictly alphabetical, 385 pp), mc1 packs families onto shared pages and adds material
`mm` dropped — most notably the "Men" entry (pp92-95: bandits, sailors, thieves, berserkers, etc. with
per-type treasure/alignment columns), which has no MM counterpart.

## Creatures

RELEVANCE VERDICT (light pass): **mc1 adds NOTHING the project needs beyond `mm`.** Every project creature
with an mc1 entry also has an `mm` entry (see the `mm.md` relevance index, which is the primary lookup).
Checked against `allowed_creatures.md` (105 sprites) and PST `cre_full.csv` spot-checks:

| Project creature (sprite family) | mc1 PDF page(s) | vs mm |
|---|---|---|
| Beholder, Elder Orb, Spectator, Hive Mother, Gauth, Death Tyrant | 13 (Beholder entry) | mm 21-26 covers the whole Beholder-kin family; mc1's only extra is the **Eye of the Deep** aquatic variant (p13) — NOT in mm and NOT on the sprite list |
| Air/Earth/Fire/Water Elemental (+ aerial servant) | 44-46 (aerial servant p8) | mm 98-106 |
| Efreeti, Noble Efreeti (Genie: djinn, dao, efreeti) | 50-52 | mm 126-129 |
| Clay/Flesh/Iron/Stone Golem | 63-65 (General / Lesser / Greater) | mm 164-171 |
| Lizard Man, Lizard King, advanced lizard man | 83 | mm 227 |
| Skeleton (monster skeleton; giant skeleton via index → Comp. X, i.e. not in this vol.) | 122 | mm 315-317 |
| Troll, two-headed troll, scrag troll | 130-131 | mm 349-351 |
| Umber Hulk, Vodyanoi (aquatic umber hulk) | 132 | mm 352-353 |
| Demilich (Lich entry) | 80-81 | mm 222-223 |
| Ghoul (incl. Lacedon aquatic ghoul) | 53 | mm 131; Lacedon itself is mc1-only but not a project creature |
| Tanar'ri, Marilith, Baatezu, Nabassu, Glabrezu, Yochlol, Demogorgon, Slayer, Orcus | **ABSENT** (grep-verified; "slayer" hits on pp136/140 are the common noun) | mm is the ONLY book source (Tanar'ri 337-339, Baatezu 11-13) |
| Every mm-"no entry" project need: Animated Plate, Burning Man, Dancing Sword, Deva/Planetar/Solar, Ice/Magic/Adamantite Golem, Panther, Melissan, Raver, Tiefling, Modron, Dabus | **ABSENT** (grep-verified; only incidental mentions of deer/pheasant/panther/wizard-eye spell in prose) | no gain over mm |

mc1-only curiosities (none on the 105-sprite list, recorded so nobody re-hunts them): Eye of the Deep (p13),
Lacedon (p53), scrag troll (pp130-131), Dweomerling (Mud-man, p98), Elothere giant boar (p14), Gorgimera
(Chimera, p25), rakshasa Rukh variant (p114), koalinth hobgoblin (p68), and the **"Men" entry (pp92-95)** —
the only mc1 content with residual project interest (human NPC-type lore for PST's new human CREs), though
PST's own bodies/CREs and Planescape books remain the better sources for that.

## Places, people, factions

Not applicable (monster reference). Planar content is incidental inside entries only (genies and the
Elemental Planes / City of Brass pp50-52, elementals pp44-46). No Planescape factions or Sigil content —
the book predates the Planescape campaign setting's integration and contains no fiend/celestials-from-the
spheres entries.

## Encounter tables and scenes

- pp4-7 (front matter): Terrain Guide; Monster Summoning I-VIII tables; Aquatic Monster Summoning;
  Conjured Animals table; regional wilderness encounter tables (arctic, inhabited/patrolled areas,
  waterborne/salt water). Purpose and pages only, no values — image pass if ever needed.
- Per-entry encounter data lives in each stat block's NO. APPEARING / FREQUENCY / TREASURE fields and the
  Habitat/Society prose, as in mm.

## Ideas for the game (INFERRED)

- INFERRED: **Deprioritize mc1.** `mm` (2e) supersedes it for every stat/lore need of this project: all
  ~40 allowed-sprite families with entries have mm pages, and every creature mc1 covers that the project
  needs is covered at least as well by mm. mc1 is only a fallback for 1e/early-2e variants mm dropped
  (Eye of the Deep, Lacedon, scrag troll) — none of which are on the sprite list — and for the "Men"
  entry, which is at best marginal for PST's human CREs.
- INFERRED: Do NOT use mc1 for fiends (tanar'ri, baatezu, marilith) or Planescape natives — it has none;
  mm and the Planescape books (`psmc1-3`, `factol`) are the sources.
- INFERRED: If any mc1 page is ever rendered (e.g. for Eye of the Deep curiosity), respect the layout
  quirk: stat label/value runs are separated and reordered in the text layer (like `psmc1`), and
  multi-creature pages mix stat columns straight-across (p13 Beholder|Eye of the Deep, p92 Men columns) —
  transcribe stats column-by-column from the image only, never from the text layer.
- INFERRED: Printed-page offset is UNKNOWN (no footers in OCR). Before citing any mc1 page in a port spec,
  confirm the offset in an image pass; until then cite "PDF p. N / printed UNKNOWN".
- Stat values: NEVER transcribe from this text layer into the database — image pass only (rule 1).