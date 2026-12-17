# Sourcebook catalogue

| Status | in progress |
|---|---|
| Stage | 7 |
| Built from | `book_text.py`, [inventory](../00_environment/source_material_inventory.md), per-book OCR verdicts in [book_text_quality.md](../00_environment/book_text_quality.md) |
| Done when | each book has its date, page offset, contents and reading progress |

Reading order is fixed by [PLAN.md](../PLAN.md) stage 7: psmc1, psmc2, psmc3, pscs, cage, factol,
uncaged, eternal, wells, hellbound, law (Baator first), conflict (Carceri and Outlands first),
abyss, mm, mc1, rl12, rl3. Per-book notes live in [sourcebooks/](sourcebooks/README.md), one file
per book.

Year column: regex-extracted from the first ten cached pages, UNVERIFIED — confirm against the
copyright page while reading each book; "?" means the extraction was garbled or absent. Printed
offset: only psmc1 is verified so far (printed = PDF − 1).

## Table

| id | title (cache filename) | year | printed offset | OCR quality | read up to |
|---|---|---|---|---|---|
| psmc1 | Monstrous Compendium: Planescape Appendix I | 1994 (VERIFIED, p002) | PDF − 1 (VERIFIED, footers) | text layer; stats separated/reordered | pass 1 done 2026-12-16 (notes written; stats pass pending) |
| psmc2 | Monstrous Compendium: Planescape Appendix II | 1995 (VERIFIED, back cover ISBN 0-7869-0173-X) | PDF − 1 (VERIFIED, 6 footers) | mixed; OCR beats text layer | pass 1 done 2026-12-16 (32 entries; notes written; stats pass pending) |
| psmc3 | Planescape: Monstrous Compendium Appendix III | 1998 (VERIFIED, p002 credits, TSR 2635, Monte Cook) | PDF − 1 (VERIFIED, footers 122-128) | ocr; labels/values interleave; body prose legible | pass 1 done 2026-12-16 (48 entries; notes written; stats pass pending) |
| pscs | Planescape Boxed Set: Campaign Setting | 1994 (VERIFIED, © 1994 Zeb Cook/David Wise credits, PDF p. 69/103) | FOUR booklets, per-booklet offsets: DM Guide N=2, Player's Guide N=68, Campaign book N=101, Monstrous Supplement N=198 (all VERIFIED via footers/contents anchors) | clean (3 pages checked) | pass 1 done 2026-12-16 (boxed-set structure + Sigil/wards/factions-roles/planes tripwires read; 13 of 15 faction entries + Outlands gate-towns + Inner Planes pending) |
| cage | In the Cage: A Guide to Sigil (tsr02609) | 1995 (unverified) | PDF − 1 (VERIFIED: footers p005="4", p010="9"; contents Index printed 127 = PDF 128) | clean; p128 index unreadable (not cited) | pass 1 done 2026-12-16 (36 page-reads; Mortuary=Hive confirmed 3 ways; faction/HQ table + Aoskar lore; ward-chapter long tail unread — see notes "Not yet read"); next: factol |
| factol | Planescape: The Factol's Manifesto (2611.00) | ? (unverified) | PDF − 1 (VERIFIED at 5 chapter starts vs TOC) | clean prose; stat-block label/value separation — values not cited | pass 1 done 2026-12-16 (~46 page-reads; 15 factol speeches alphabetical; Dustmen/Bleak Cabal/Godsmen/Sensates/Mercykillers/Xaositects PST-HQ confirmations; factol names recovered; Revolutionary League + chapter middles unread); next: uncaged |
| uncaged | Uncaged: Faces of Sigil (tsr02624) | 1996 (unverified) | PDF − 1 (VERIFIED: footers + TOC agreement) | clean prose; stat values not cited | pass 1 done 2026-12-16 (~25 page-reads; 40 alphabetical profiles summarized; p.129 Locations-by-Ward placement table; FELL-CRE collision resolved — PST FELL is race=HUMAN dabus-LIKE, not a dabus; ~30 profile bodies unread); next: eternal |
| eternal | Planescape: The Eternal Boundary (2601.00) | 1994 (unverified) | PDF − 1 (VERIFIED footers) | clean; p006/p026/p030 art pages; stat page p036 values not cited | pass 1 done 2026-12-16 (FULL 40p read; AD&D 2e adventure module L.R. Baker III, levels 1-3, Hive→Mortuary→Citadel of Fire; first book with allowed-sprite PORT HOOKS: Lizard Man/Skeleton Warrior-Monster-Fiend/Stone Golem/Fire Elemental/Efreeti Noble/Demilich; Mortuary 1d6 tables + Citadel dungeon; hobgoblin garrison/ogre/juju-zombie/ghast/wraith need owner decision); next: wells |
| wells | The Well of Worlds (2604) | 1994 (unverified) | PDF − 1 (VERIFIED: contents + footers pp. 35/90/117) | clean; two appendix item-value tables (values not cited); no body random-encounter tables | pass 1 done 2026-12-16 (NINE short adventures, planar-travel driven, Colin McComb; Avernus→Sigil Bazaar portal chain; gate-town slide Plague-Mort→Abyss (Outlands); Carceri Straifling/Crius; Abyss crystal-transit; Limbo/Oceanus slaad conduit; port hooks Marilith/Pit Fiend/Balor/Wight/Troll/Eyewing/Spectre; "Cursed Erinyes"=human-NPC name trap; ~40 body pages unread); next: hellbound |
| hellbound | Planescape: Hellbound — The Blood War (2621.00) | 1996 (unverified; Dark of the War ©1996 TSR, McComb & Cook) | **BOXED SET — 3 products, two offsets: Chant of the War PDF−0 / Dark of the War PDF−33 / War Games PDF−116** | clean prose; no stat values cited | pass 1 done 2026-12-16 (boxed set = 3 products in one PDF; Dark Eight pit fiends/Malsheem/Lords of Nine; Carceri battlefields Moldrus's Gap + **Stones of Draetilus gates Othrys→Sigil**; **validates PST AR1001 Blood War composition**; port hooks Tanarri/Fiend/Marilith/Salamander-Frost/Demogorgon/Raver/Slayer; **no yugoloth sprite — owner decision**; magic chapters + scenario interiors unread); next: law |
| law | Planes of Law (tsr02607) | 1995 (unverified) | **BOXED-SET COMPILATION — 7 sections, each restarting printed numbering at 1: Monstrous Supplement N=2 / Mount Celestia N=35 / Mechanus N=70 / Baator N=105 / Arcadia N=139 / Acheron N=173 / campaign guide N=207** | clean; p309 rotated sidebar image-only; stat blocks not cited | pass 1 done 2026-12-16 (~60p read; Baator core: Sigil portals shift in a pattern, **Cursed Gate in Ribcage** best entry, Lord Paracs counterfeit-invitation racket, **baatezu building a life-size Sigil model beyond Dis** p121, Tiamat guards Dis, Dark Eight/Malsheem, Lords of the Nine; Mechanus: modron hierarchy poster + Great March + Orrery, Nordom absent; 13 Monstrous Supplement creatures; PST matches abishai×3/cornugon/lemure/nupperibo/modrons; port hooks MIMP imp + MMY2/MMYC myconid; Mount Celestia=A 5th plane); next: conflict |
| conflict | Planes of Conflict (2615) | ? | **BOXED SET — 5 booklets, per-booklet offsets: Liber Benevolentiae N=2 / Liber Malevolentiae N=68 / Player's Guide to Conflict N=134 / Adventures in Conflict N=168 / Monstrous Supplement N=201** | p216/217 clean; p243 microtext image-only | pass 1 done 2026-12-16 (Carceri read in full: layers Othrys/Cathrys/Minethys/Colothys/Porphatys/Agathys; **the Vault** = two-way portal from Sigil's Prison (Mercykiller HQ); **Bastion of Last Hope** = Revolutionary League/Anarchist safe-house (PST Join_Anarchists); gehreleths the only true natives, tieflings planars on all 6 planes; **cross-book discrepancy vs hellbound on an Othrys→Sigil gate — flagged unresolved**; 15 MS creatures, none match a PST CRE; port hooks Tanarri/Imp/Troll/MSA2-Gelugon); next: abyss |
| abyss | Planescape: In the Abyss (2605) | ? | PDF − 1 (VERIFIED footers every page; single booklet, not a compilation) | clean; folded-map inserts p35-38 | pass 1 done 2026-12-16 (FULL 38p read; the only ADVENTURE in the set — pit fiend Willum hires PCs in Sigil to recover a sentient "ship of chaos" (vrock-mind entropy weapon) on layer one; Plains of Infinite Portals hex-crawl + Twelvetrees ship yard; NO named demon lords; **Glabrezu G'oud'neejh "helpful fiend who compromises you" = ready encounter hook on PST glabrezu CREs**; succubus↔Fall-from-Grace name-overlap caution; port hooks Tanarri/Marilith/Efreeti/Imp/Raver-Slayer; stat pass pending); next: mm |
| mm | AD&D Monstrous Manual (2nd edition) | ? (unverified; "1989 extracted" suspect for a 2e book) | PDF − 0 (VERIFIED: footers = PDF page on pp6/20/50/100/133/200/283/300/340/370/380; index cross-refs agree) | clean; OCR quirk — some entry names read AFTER the stat labels (pp133/135/283/352), heading scans allow for it | pass 1 done 2026-12-16 (REFERENCE INDEX, not a read-through: A-Z entries pp6-374 + appendices 375-379 + index 380-384; **~40 allowed-sprite families have entries** — Beholder-kin 21-26, Elementals 98-106, Golems 164-171, Tanar'ri 337-339, Troll 349-351, Efreeti 126-129, Cyclops 133, Umber Hulk 352-353, Histachii 370; **NO entry for Demogorgon/celestials/Modron/Tiefling/Burning Man/Animated Plate**; PST spot-checks abishai/lemure/cornugon→Baatezu 11-13, glabrezu→337-338, giant skeleton→316; **stat pass COMPLETE 2026-12-16: 59 image-verified records → creature_lore_database.json** (all project-relevant families; index page-range errors corrected) |
| mc1 | MC1 Monstrous Compendium Vol. 1 (tsr02102) | 1989 VERIFIED (cover OCR + colophon; **2nd edition**, not 1e) | **UNKNOWN — printed page numbers do not survive in the text layer (N=7 inferred only; cite "printed UNKNOWN")** | text layer; stat tables separated/reordered like psmc1 — image pass must transcribe column-by-column from rendered pages | pass 1 done 2026-12-16 (LIGHT pass; **adds nothing beyond mm** — every project creature with an mc1 entry also has an mm entry; tanar'ri/baatezu + celestials + Demogorgon + all mm-"no-entry" needs grep-verified absent; mc1-only curiosities not on the 105-sprite list; "Men" NPC entry pp92-95 the only marginal residual); **deprioritized — mm is the primary reference** |
| rl12 | Monstrous Compendium: Ravenloft Appendices I and II (product 2162) | 1996 (compilation of 2122 + 2139 loose-leaf appendices) | PDF − 1 (VERIFIED by 12 footers) | clean; l/1 swaps + stat-label garble; 124/130 pages native text | pass 1 done 2026-12-16 (LIGHT pass; **adds no stats the project needs** — all allowed-sprite families already in mm; optional extras: Elemental-Ravenloft blood/grave/mist/pyre pp20-22, Golem-Ravenloft bone/doll/gargoyle/glass/mechanical/zombie pp26-31, Ghoul Lord p24; Ravenloft-unique creatures not on sprite list; Doppleganger Plant = name collision; **idea value: d6 vampire-hunt beat chart (pp7-8) fits PST mystery encounters + Appendix II tragic lesser-villains fit PST tone**); **deprioritized — stats/ideas only, not Sigil proof** |
| rl3 | Monstrous Compendium Appendix III: Creatures of Darkness (Ravenloft) | ? (unverified; 2e, foreword W.W. Connors) | PDF + 1 (VERIFIED six footers p4="5"…p125="126"; **OPPOSITE sign from rl12's PDF−1** — do not mix) | all 126p #ocr+#rows, no text layer; V→U swaps ("Uampire"), dropped decorative headings | pass 1 done 2026-12-16 (LIGHT pass; **adds no creature stats the project needs** — all overlapping families have canonical MM entries; ~50 unique Creatures-of-Darkness match no allowed sprite; Doppleganger-Ravenloft ≠ rl12's Doppleganger-Plant; NO encounter tables by design; horror idea value: Mist Ferryman/Will O'Mist/Living Tattoo/Fear Check mechanic — IDEAS only); **deprioritized** |

Ravenloft books (rl12, rl3) are another setting: per PLAN.md they are used for stats and ideas,
not as proof that something lives in Sigil.

## What each book is good for

- **psmc1/psmc2/psmc3** — planescape creature entries with ecology and the Blood War families;
  feed `creature_lore_database.json` (stats via the image-verified pass) and the area docs'
  lore cells. psmc1's "Monsters by plane" (p129) is a ready-made ecology map for the area
  verdicts.
- **pscs** — the core setting text: the planes, the factions, Sigil itself. The canon baseline
  every area-doc lore cell should defer to.
- **cage** — Sigil guide: wards, fractions, locations. Maps directly onto the stage-3 area docs
  (Hive, Lower Ward, Clerk's Ward...).
- **uncaged** — the faces of Sigil: named NPCs and their factions; companion to cage for
  `planescape/factions/factions_in_game.md` and story-state work.
- **factol** — faction leaders and their agendas; feeds faction research and companion reaction
  material (stage 4.3).
- **eternal, wells** — adventure modules with poster maps and stat blocks; scenario structure
  references for encounter design (stage 11), not canon proof.
- **hellbound** — the Blood War as a force: fiend society, war zones; frames any baatezu/tanar'ri
  encounter in Sigil or on a tripwire.
- **law** — Baator, Acheron, Arcadia, Mechanus, Mount Celestia: the law-aligned planes. Read for
  the Baator tripwire areas (stage 3h/3g docs) first.
- **conflict** — Carceri, the Outlands, Arborea and the chaotic/neutral planes: read for the
  Carceri and Outlands areas first (stage 3g/3h).
- **abyss** — the Abyss itself: tanar'ri homeland, demonic layers; for the Abyss-adjacent lore
  and any future demon encounter.
- **mm** — the Monstrous Manual: baseline stats for classic monsters that also appear in
  planescape contexts; cross-reference when porting stats.
- **mc1** — Monstrous Compendium Volume 1: classic entries (beholder, etc.); baseline stats,
  same caveats as psmc1's text layer.
- **rl12, rl3** — Ravenloft creature stats and horror ideas only (other setting; never cited as
  Sigil ecology).