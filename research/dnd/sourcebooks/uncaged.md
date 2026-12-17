# Uncaged: Faces of Sigil (`uncaged`)

| Status | in progress |
|---|---|
| Read up to | Whole book covered at summary level. Full/partial reads: front matter PDF 1–4; PDF 21 (Cirily), 25 (Djhek'nlarr), 37 (Fell), 55 (Koe), 69 (Morvun/Phineas), 81 (Qaida), 99 (Shemeshka tail), 105 (Unity-of-Rings), 115 (Xideous), 130 (locations-by-ward). All other pages checked by grep only (character names, faction terms, ward/place terms, stat-block header lines). ~25 page operations total. NOT yet read in full: profile bodies of Autochon, Black Marian, Kesto, Wooly Cupgrass, Adamok Ebon, Estavan, Farrow, Grixitt, Harys, Iarmid, Jemorille, Kylie, Lissandra, Ly'kritch, Milori, Sly Nye, Omt, Parakk, Patch, Rule-of-Three, Ruskin, Saure, Seamus, Tarholt, Tripicus, The Us, Verden, Will of the One, Ylem, Zadara; appendix PDF 123–126; index PDF 128–129; introduction PDF 5–8 |
| Printed page | PDF page minus 1 (N=1, VERIFIED via footers: PDF 5→printed 4, PDF 10→9, PDF 37→36, PDF 81→80, PDF 129→128; TOC printed numbers match footer positions, e.g. Fell ".36" = PDF 37 footer 36, Milori ".64" = PDF 65 footer 64). Front matter: cover/credits PDF 1–2 unnumbered; TOC = printed 2–3 (PDF 3–4); introduction begins printed 4 at PDF 5 |
| OCR quality | clean prose (spot-check: PDF 111, 33, 113 per book_text_quality.md). Stat blocks show label/value separation — **Stats: not transcribed (image pass pending)**; no stat values cited below |

All page citations below are **printed** pages; PDF = printed + 1. Key entries also give the PDF page.

## Contents with pages

Structure: a CHARACTER GAZETTEER of Sigil — 40 named individuals/groups, alphabetical (A'kin → Zadara),
each on a two-page spread: portrait page + profile with in-character framing device, background, hooks,
and a stat block (stat lines visible in OCR, e.g. "(Px [Aoskar]/∅ dabus/HD 7/Sign of One/N)" on PDF 38 /
printed 37; values NOT transcribed). No ward-based or faction-based grouping; ward tie comes from each
profile's "Location" line and from the back-matter "Locations by Ward" list.

- Cover / credits: PDF 1–2 (credits note "Dabus Pictograms: Diesel"; © 1996 TSR)
- Contents: PDF 3–4 / printed 2–3
- An Introduction: PDF 5–8 / printed 4–7 — "a cautionary Tale of the dangers of Sampling minds", overview
  of the faces, their relationships, and notes on working them into a campaign. Mentions Aoskar, "the
  self-appointed 'god of portals'" and a temple dedicated to his worship (PDF 8 / printed 7). Opens with
  in-character Festhall memory-sensorium flavor text (PDF 5 / printed 4)
- Character profiles (printed start pages; PDF = +1): A'kin 8, Autochon the Bellringer 10, Black Marian 12,
  Kesto Brighteyes 16, Cirily 20, Wooly Cupgrass 22, Djhek'nlarr 24, Adamok Ebon 28, Estavan 30, Farrow 32,
  Fell 36, Judge Gabberslug 38, The Grixitt 42, Harys Hatchis 44, Iarmid 46, Jemorille the Exile 50, Koe 54,
  Kylie 56, Lissandra the Gate-Seeker 60, Ly'kritch 62, Milori 64, Morvun and Phineas 68, "Sly" Nye 72,
  Omt 74, Parakk the Ratcatcher 76, Patch 78, Qaida 80, Rule-of-Three 84, Alluvius Ruskin 86, Saure 90,
  Seamusxanthuszenus 92, Shemeshka the Marauder 96, Tarholt 100, Tripicus 102, Unity-of-Rings 104,
  The Us 106, Verden 108, The Will of the One 110, Xideous 114, Ylem 116, Zadara 118
- Appendix: PDF 123–126 / printed 122–125 — "a passing Glance at a handful of other Faces in the Cage"
  (e.g. Tussa bariaur Transcendent, PDF 125 / printed 124; Thelinagra, Brot the Mad, Kunk, P. Cad Peadle,
  Setus, Wip Wildfang, M'borr, Omott, Prisine, Terwolfe, Jeremo, Sylvester Goldwax) + "Ties that bind the
  principal Faces" relationship diagram (PDF 126 / printed 125)
- Index: PDF 128–129 / printed 127–128
- Back matter: PDF 130 / printed 129 — **"Locations by Ward"**: every character/shop mapped to Lady's Ward,
  Clerk's Ward, Market & Guildhall Wards, Lower Ward, Hive Ward, "Anywhere in Sigil", "Outside the Cage"
  (directly usable as an encounter-placement table). Also "Other Sources": A'kin/Estavan/Kylie/Lissandra in
  Dragon #213; A'kin/Kesto in Harbinger House; Autochon/Black Marian/Harys/Rule-of-Three/Shemeshka/Tartholt
  in In the Cage; Estavan/Seamus in Something Wild; Factol's Manifesto cross-ref: Duke Rowan Darkwood's plan
  to overthrow the Lady and "the Signers' scheme to resurrect Aoskar" (PDF 130 / printed 129)
- PDF 131: back cover blurb (mentions Fell, the dabus who turned his back on the Lady of Pain; Djhek'nlarr)

## Creatures

Name, page, one-line use. Details go in `creature_lore_database.json`. All PST tags below are grep matches
against `research/creatures/planescape/cre_full.csv` (case-insensitive passes) — **PARTIALLY VERIFIED**
(no image pass; beware name overlaps with human NPCs). None of the book's planar species appear in
`research/creatures/allowed_creatures.md` (grep: no matches), but per that file's rule creatures PST
already has are free to use, and unique humanoids can be new CREs on PST bodies.

- **Cranium rat** — Parakk the Ratcatcher hunts them (p. 76–77); index lists "cranium rat ..6, 76, 77, 92, 106"
  (p. 127). PST CREs: RAT, RAT2–RAT5, SPELRAT, plus the Many-as-One collective (MANYA, MANYAS1, MANYB,
  MANYC). **Direct match — PST already has cranium rats.**
- **The Us** — "a secret Swarm of vermin" hiding in the Slags/Hive tunnels (p. 106–107; TOC p. 2–3). PST: no
  vermin/swarm CRE; the Many-as-One cranium-rat collective (MANY* rows) is the closest existing analogue.
  New CRE or swarm-style reuse — INFERRED.
- **Dabus** — Fell, the defrocked dabus (p. 36–37); Milori translates dabus symbols (p. 64–66); dabus
  pictograms in the book's design credits. PST CREs: DABUS, ADABUS (race=DABUS, anim 0xF00C). **Direct match.**
  ⚠ Name-collision RESOLVED by parent file-check 2026-12-16 (the subagent's "identical creature" claim
  does NOT hold): cre_full.csv's CRE `FELL` is **race=HUMAN, anim 0xF04D** — "Dabus" is its *short_name*
  (description tag), not its race or long_name (long_name="Fell"). It is therefore NOT a dabus by the
  file data. But its dialog DFELL.json (108 states) describes a dabus-LIKE figure: "You see a dabus...
  but something about it strikes you as odd. It has the same shock of white hair, the same greenish cast
  to its skin, the same pair of goat horns... then you suddenly realize this one…", and Annah stiffens at
  the sight of him — so PST's Fell is a dabus-adjacent character explicitly contrasted with a true dabus.
  FELL has no BCS script reference (no script_index users) — ARE-placed or dormant. The name + dabus-theme
  overlap with Uncaged's Fell (defrocked dabus, Aoskar's proxy) is a real pattern, but "same character" is
  UNKNOWN (uncaged is a 1996 book, PST a 1999 game). Do NOT treat FELL as a dabus sprite; investigate
  DFELL's story role before any reuse.
- **Gehreleth** — Xideous (p. 114–116). PST CREs: GEHERL, GHRIST. **Direct match.**
- **Githyanki** — Djhek'nlarr, female githyanki fugitive (p. 24–27). PST CREs: GITHANG (Yi'minn),
  GITHSOL1–5, ANIZIUS (note: these use the githzerai body sprite cl_4_Githzerai). **Direct match.**
- **Githzerai** — Parakk (p. 76–79). PST CREs: DAKKON (+EG/F), GITH, GITH2, ANAZI, GAOHA, KIINA, KELLERA,
  CRSDSTL, BURGHER, DHALL, 3PLANES. **Direct match.**
- **Tiefling** — Kylie (p. 56–59), "Sly" Nye (p. 72–73, Xaositect-tagged tiefling lawyer), Alluvius Ruskin
  (p. 86–89). PST CREs: ANNAH (+variants), BRASKEN, TPAINT (XAOSITECT tag), JHELAI, KIMASXI, LWTIEFF/LWTIEFM
  families, SEVTAI, THIEF11/12, SDVET (XAOSITECT), EIVENE (DUSTMEN tag on tiefling body). **Direct match —
  tiefling bodies exist, incl. faction-tagged.**
- **Aasimar** — Iarmid (p. 46–48, Transcendent Order); Qaida (p. 80–83, aasimar daughter of a planetar,
  raised by tieflings, masks her aura — p. 80). PST CREs on aasimar bodies (mostly cl_4_Aasimar_Female):
  AELWYN, FSTCLRK (Festhall Room Clerk, SENSATE), NEML, SAROSSA (GODSMAN), SENSAF1, VRSCHKA, XANTHIA,
  BPATRON2. **Direct match (bodies exist).**
- **Bariaur** — Wooly Cupgrass (p. 22–23); Tussa, appendix (p. 124). PST CREs: BARIA, BARIH, SBAUR, WARR5.
  **Direct match.**
- **Modron** — Ylem, "a modron that Thinks itself a slaad" (p. 116–117). PST CREs: MODRON, MODENG, MODMAZ,
  MODMDO, NORDOM (+variants), BPATRON6/7/8. **Direct match.**
- **Deva** — Unity-of-Rings, "the movanic deva" (p. 104). PST CREs: TRIAS, TRIASA/B/C (long_name "Deva",
  human bodies). **Direct match (bodies exist).**
- **Dustmen** — Qaida (p. 80–83, though her race is aasimar); Factol Skall of the Dustmen mentioned at the
  Court of Woe (p. 38). PST: dozens of DUSTMEN/DUSTMAN-tagged CREs (DUSTGD*, DUSTMB*, DUSTFB*, MORTAI
  Gravesend, SOEGO/SOEGO2/SOEGO3, zombie/skeleton workers tagged DUSTMAN, COPPER, ASHMAN, AWAIT, MOURN1–4,
  DEATHAD/DEATHON, POST). **Direct faction match — the Dustmen are heavily present in PST.**
- **Tanar'ri** — Judge Gabberslug (stat line "nalfeshnee", PDF 42 / p. 41), Rule-of-Three (p. 84–85). PST:
  tanar'ri bodies exist only via GRACE/Fall-from-Grace (TANARRI race, succubus) and (per factol.md) ILQUIX
  glabrezu; **no nalfeshnee CRE found**. PARTIAL.
- **No PST match found** (no cre_full.csv rows, none in allowed_creatures.md either): yugoloth (A'kin),
  arcanaloth (Shemeshka), bladeling (Adamok Ebon), ogre mage (Estavan), nalfeshnee, rilmani (Jemorille),
  asuras (Koe), lillend (Milori), fensir troll (Morvun/Phineas), linqua (Omt/Omott), shadow fiend
  (Ly'kritch), dust mephit (Seamusxanthuszenus), titan (Zadara), slaad (Ylem's imagined half), razorvine
  (Patch — no vine CRE found), gu'ha/"Gautiere" (Saure; OCR of the race word is uncertain, UNKNOWN).
  All are unique NPCs; per project rules new humanoids may use PST bodies anyway.

## Places, people, factions

Core section. One line per notable character: role/faction, area tie, hook, pages (printed; PDF = +1).
The book's back-matter list (p. 129 / PDF 130) maps nearly all of these to wards — reproduced in condensed
form in the entries below.

### PST overlaps (explicit)

**No PST named NPCs appear in the book.** Grep for Annah, Dakkon, Grace, Morte, Nordom, Vhailor, Ignus,
Deionarra, Keldor, Fall-from-Grace, Pox across all 131 cached pages: zero hits. What the book does share
with PST is *figures and places of PST Sigil*:

- **dabus** — Fell, the dabus who "turned stag on the Lady of Pain": banished from the dabus warrens, runs
  a tattoo/phrasebook shop on Redwind Road in the Market Ward, bricking over ooze portals in the Hive,
  "speaks" at Signer safehouses (p. 36–37, 129). Milori the lillend is the city's dabus translator, selling
  *The Dabus-Common Phrasebook* (p. 64–66). PST has dabus CREs (DABUS, ADABUS) — see Creatures ⚠ FELL note.
- **The Mortuary** — Qaida's quarters and Ly'kritch's lair are both in/beneath the Mortuary's catacombs
  (p. 62–63, 80–83, 129); Dustman corpse-contracts run through the Mortuary (p. 91); Parakk's journal
  entries mention cleaning out the Mortuary (p. 77).
- **Gatehouse asylum (Bleak Cabal, Hive)** — Morvun and Phineas perform for the asylum's patients outside
  its doors (p. 68–71); Xideous writes his book "from a cell" inside it (p. 114–116, 129); Kylie the tout
  delivers messages there (p. 57–58).
- **Civic Festhall** — Ly'kritch grabs victims in the sensoriums (p. 62, 129); Tripicus lectures there
  (p. 102, 129); Milori's shop sits beside it in the Clerk's Ward (p. 64–65); the introduction opens in the
  Festhall's memory-recording sensoriums (p. 4). Index cross-refs "Great Gymnasium" at pp. 31, 46, 48, 59
  (p. 127) — the Festhall's Great Gymnasium is a PST area; PARTIALLY VERIFIED (name match only, no image pass).
- **The Hive / the Slags** — Fell bricking ooze portals (p. 36–37); The Us hiding in Slags tunnels (p. 106–107);
  Parakk's Hive tenement (p. 77–78); Morvun/Phineas busking Hive corners (p. 68–71).
- **The Lady's Mazes / Ravel territory** — Djhek'nlarr sells illegal maps of the Lady's Mazes and shepherds
  dupes into them (p. 24–27); Zadara/Lissandra material also references Maze secrets (p. 118, 120–121).
  PST's Ravel's Maze is a distinct location — whether these Mazes overlap it is UNKNOWN from this book.
- **Aoskar / the Signers** — the Will of the One (Sign of One splinter) wants to resurrect Aoskar, "the dead
  god of portals", by channeling his essence into Omott the linqua (p. 74–75, 110–113, 125); Fell is Aoskar's
  proxy/symbol (stat line tagged "[Aoskar]…Sign of One", p. 37); the Lady banished Aoskar and blasted him
  "only after Fell, one of her own, took" [the step] (p. 112); Aoskar's "Great Temple of Doors" and his
  withered husk floating on the Astral (p. 37, 112). Factol's Manifesto cross-ref: "the Signers' scheme to
  resurrect Aoskar" (p. 129). PST-side Aoskar/Sign-of-One content: UNKNOWN from this book — verify against
  PST text before tying tripwires.
- **Faction presence**: Dustmen (Qaida p. 80; Factol Skall mentioned p. 38), Transcendent Order (Iarmid p. 46;
  Tussa appendix p. 124), Xaositects ("Sly" Nye p. 72–73; Milori translates Xaositect babble p. 64), Bleak
  Cabal (Morvun/Phineas "Bleakniks" p. 68; Gatehouse-run asylum p. 68), Mercykillers (Farrow's persona p. 32;
  they "hate" the Court of Woe p. 38; Harys was once a Mercykiller p. 44), Harmonium (Factol Sarin's wanted
  notice for Djhek'nlarr p. 24; Wip Wildfang patrols, p. 125 appendix), Free League (Djhek'nlarr's stat tag,
  p. 25), Fated/Indeps/Sensate referenced in passing (p. 49, 98).

### Characters with strong PST-area ties (best NPC/encounter hooks)

- **Fell** — dabus outcast; tattoo shop, Market Ward (Redwind Road); blocks ooze portals in the Hive;
  Aoskar's proxy; feared by citizens, ostracized by dabus; symbol-maker whose picture-symbols can be made
  real (p. 36–37 / PDF 37–38). Hook: silent, enigmatic dabus vendor/ally in Hive or at Signer safehouses.
- **Qaida** — "radiant" aasimar Dustman (planetar-fathered, tiefling-raised, evil but trusted; masks her
  aura), quarters in the Mortuary, catacombs beneath it; sells/collects Dustman Contracts at the Speckled
  Rat and White Casket (Lower Ward); profile is a mimir-skull interview with a stolen talking skull
  (p. 80–83 / PDF 81–84; locations p. 129). Hook: unsettling Dustman fixer with a talking-skull collection.
- **Judge Gabberslug** — tanar'ri (nalfeshnee) judge presiding over the **Court of Woe**, a Dustman tribunal
  in an abandoned Lower Ward house "a walk from the Mortuary"; house of dead and undead; Mercykillers hate it
  (p. 38–42 / PDF 39–43). Hook: bizarre undead-courtside encounter near the Mortuary.
- **Ly'kritch** — shadow fiend that grabs victims in the Civic Festhall sensoriums and possesses their bodies;
  lair in the Mortuary catacombs; "prowls Sigil in the bodies of possessed sods" (p. 62–63, 129 / PDF 63–64).
  Hook: Festhall stalking/possession encounter.
- **Morvun and Phineas** — fensir troll twins, "Bleakniks" (Bleak Cabal artists), song "Death #56"; perform
  outside the **Gatehouse** asylum, at the Weary Head pub (Hive), murders/wrecks/funerals; once hired by
  Harys Hatchis as a gloom-ambush marketing stunt (p. 68–71 / PDF 69–72; p. 129). Hook: bleak ambient duo
  outside the Gatehouse.
- **Xideous** — gehreleth writing a revised *Book of Keeping* from a **Gatehouse** cell; hates yugoloths;
  collects true names via runners — "that slip of a tiefling, Kylie" — and gnome Kesto Brighteyes supplies
  torn pages (p. 114–116 / PDF 115–117; p. 129). Hook: inmate-correspondent quest chain.
- **Kylie** — young tiefling tout with a monitor lizard? (a "Dib" companion on her shoulder, p. 57); delivers
  messages to the Gatehouse, where "a gehreleth holed up in the Gatehouse pays well"; sends lost tourists to
  the Hall of Information (p. 56–59 / PDF 57–60; p. 129). Hook: Gatehouse/Clerk's Ward guide-and-runner NPC.
- **Djhek'nlarr** — female githyanki (Free League tag) selling illegal maps of the **Lady's Mazes**; she
  engineers victims' falls into Mazes and follows the psychic trail; Harmonium wanted notice by Factol Sarin
  (p. 24–27 / PDF 25–28; p. 129). Hook: maze-map con artist / Harmonium warrant encounter.
- **Parakk the Ratcatcher** — githzerai "hunts" **cranium rats** from a Hive tenement; serves a hundred
  masters; journal-formatted profile mentioning the Mortuary (p. 76–79 / PDF 77–80; p. 129). Hook: Hive
  pest-catcher NPC; pairs with existing PST cranium-rat CREs.
- **The Us** — secret swarm of vermin in the Slags tunnels, gaining wisdom and power through numbers
  (p. 106–107 / PDF 107–108; p. 129). Hook: Slags swarm encounter (see Creatures).
- **Farrow** — shadow elf spy whose shattered mind runs as multiple personalities, each a faction persona
  (incl. a Mercykiller persona; also "Sylvester Goldwax", who spies on the Will of the One, p. 125); hides
  in the Hall of Records' secret files (p. 32–35 / PDF 33–36; p. 129). Hook: Clerk's Ward spy web.
- **Unity-of-Rings** — movanic deva charity-worker gliding "above the Great-Foundry", soup at Allesha's
  Pantry, would-be faction "Ring-givers" with Jeremo as factol (p. 104–105 / PDF 105–106; p. 129). Hook:
  Great Foundry-area ambient celestial (PST has the Great Foundry; deva bodies exist via TRIAS).
- **Tripicus** — ursinal scholar lecturing at the Civic Festhall, study in the Lady's Ward, researches on the
  Prime; profile near the Great Foundry reference (p. 102–103 / PDF 103–104; p. 129). Hook: Festhall lecturer.
- **Cirily** — "fiery eladrin" (TOC p. 2) fomenting an anti-prime faction, the **Planarists**; speaks at the
  Hall of Speakers and the Trianym; profile is a mimir interview with Qaida (p. 20–21 / PDF 21–22; p. 129).
  Hook: anti-prime agitation flavor for the (prime) Nameless One's city.
- **Milori** — lillend diplomat/translator of dabus symbols and Xaositect syntax; shop beside the Civic
  Festhall, Clerk's Ward; sells *The Dabus-Common Phrasebook*; knows Fell (p. 64–66 / PDF 65–67; p. 129).
  Hook: Clerk's Ward translator NPC, dabus-flavor gate.
- **Shemeshka the Marauder** — arcanaloth spymistress of Fortune's Wheel; a quarter of Sigil's coin ends up
  in her coffers; she milked wizard Ramander's portal-toll racket until the Lady throws him in a Maze
  (p. 96–99 / PDF 97–100; p. 129). Hook: late-game information broker.
- **Saure** — (race word OCR'd "Gautiere", likely a planar species — UNKNOWN) Athar champion, quarters in the
  Lower Ward's Shattered Temple; causes scenes at temples and collects corpses (p. 90–91 / PDF 91–92; p. 129).
  Hook: Athar agitator in the Lower Ward.
- **The Will of the One** — Sign of One splinter (Prisine, Terwolfe, live in the Hall of Speakers) trying to
  resurrect Aoskar through Omott the linqua; opposed by other Signers; Fell is their symbol (p. 110–113,
  125 / PDF 111–114, 126; p. 129). Hook: Sigil-wide sect questline touching Signer content.
- **Omt (Omott)** — linqua "Shorn from its god", visiting Sigil's temples; the Will of the One's intended
  vessel for Aoskar's essence (p. 74–75, 125 / PDF 75–76, 126). Hook: wandering god-vessel NPC.
- **Ylem and Patch** — modron/slaad-identity-confused Ylem and Patch, "a sentient Growth of razorvine"
  clinging to Ylem's tower in the Hive (p. 78–79, 116–118 / PDF 79–80, 117–119; p. 129). Hook: odd-couple
  Hive encounter.

### Other notable faces (quick reference, with ward ties from p. 129)

- **A'kin** — yugoloth shopkeeper, "The Friendly Fiend" trinket shop, Lower Ward (p. 8–9).
- **Autochon the Bellringer** — master of couriers, Palace of the Jester, Lady's Ward; bargained with dark
  forces and paid dear (p. 10–11).
- **Black Marian** — priestess who hears the future at the Singing Fountain; kip at the Dusty Wig (p. 12–13).
- **Kesto Brighteyes** — gnome bookseller, "The Parted Veil", Lower Ward; supplies torn pages to Xideous
  (p. 16–19).
- **Wooly Cupgrass** — bariaur liquid-taster with a laboratory in the Market/Guildhall Wards (p. 22–23).
- **Adamok Ebon** — bladeling hunter; drinks at the Fat Candle, rests at the Feathernest Inn (p. 28–29).
- **Estavan** — ogre mage merchant lord of the Planar Trade Consortium, Clerk's Ward office near the Hall of
  Information; visits Yeoman on Bytopia (p. 30–31).
- **The Grixitt** — portal-destroying terrorist; backstory involves "beloved Factol Timlin" thrown into a
  Maze and her faction forced from Sigil (p. 42–43 / PDF 43–44).
- **Harys Hatchis** — con-man "Crier of Commerce", shop in the Market/Guildhall Ward; harassed the Clerk's
  Ward and the Festhall with stinkweed; hired the fensir twins once (p. 44–45).
- **Iarmid** — aasimar of the Transcendent Order running the spa "The Other Place" (Market/Guildhall) (p. 46–48).
- **Jemorille the Exile** — rilmani of the Spire attending Fortune's Wheel under the guise "Colcook" (p. 50–51).
- **Koe** — rogue asuras arming fiends (to fund the Blood War's other side); funded by titan Zadara; meets
  contacts at the Great Bazaar (p. 54–55).
- **Lissandra the Gate-Seeker** — Anarchist charting Sigil's doors so the knowledge rests with the people
  (p. 60–61).
- **"Sly" Nye** — Chaotic tiefling (Xaositect) lawyer of the City Court, Lady's Ward; relaxes at the Dusty Wig
  (p. 72–73).
- **Rule-of-Three** — tanar'ri "wise man/beggar" at the Styx Oarsman, Lower Ward (p. 84–85).
- **Alluvius Ruskin** — seeming tiefling selling keys/pathways at Tivvum's Antiquities (p. 86–89).
- **Seamusxanthuszenus** — dust mephit seller of unwholesome goods; portal shop "Parts and Pieces" (p. 92–93).
- **Tarholt** — dwarf trader (left the family smithy); occasionally at Traban's Forge; trades the Outlands
  (p. 100–101).
- **Verden** — elf prolonging her life by stealing others'; works the Azure Iris above Fortune's Wheel
  (p. 108–109).
- **Zadara** — titan matriarch funding Koe's arms circle; home in the Lady's Ward; Shemeshka's rival (p. 98,
  118–121).
- Appendix minor faces (p. 122–125, 129): Brot the Mad (Hall of Information), Kunk (Petitioner's Square),
  P. Cad Peadle (rigs Fortune's Wheel), O'pok's museum, Fhas'kir (Face of Gith bashers), Elia Remi, Sister
  Cade's church, Chinzpeter's clothing shop, Tivvum's Antiquities, Traban's Forge, Allesha's Pantry,
  Thelinagra's studio, Stone & Cog company (Tcha, Phyton, Sken Leafwood — Hive housing), Tussa (bariaur
  Transcendent, greenhouse), Setus, Wip Wildfang (Harmonium), M'borr, Leyruss Arn, Prisine & Terwolfe
  (Will of the One), Jeremo, Sylvester Goldwax (Farrow persona), Ramander the Wise (In the Cage NPC).

## Encounter tables and scenes

No random encounter tables found. Scenario/scene material:

- Introduction's "cautionary Tale of the dangers of Sampling minds" (PDF 5–8 / printed 4–7) — not read in
  full; may contain a usable scene.
- In-character framing devices per profile: Qaida's stolen-mimir interview (p. 80), Cirily's mimir interview
  (p. 20), Djhek'nlarr's Harmonium wanted notice (p. 24), Morvun/Phineas song lyrics "Death #56" (p. 68),
  Parakk's journal (p. 76–77), Xideous's foreword (p. 114).
- **"Locations by Ward" table, p. 129 / PDF 130** — the book's most directly usable table: every character
  and shop mapped to ward; a ready-made placement sheet for scattering this book's faces through PST's Sigil
  areas.
- "Ties that bind the principal Faces" relationship diagram, p. 125–126 / PDF 126.

## Ideas for the game (INFERRED)

All bullets INFERRED; pages cited from this book. PST-area placement subject to the mod's area rules.

- **Gatehouse asylum (Hive)**: Morvun and Phineas busking for the patients outside the doors (p. 68–71) as
  an ambient bleak-duo encounter, plus Xideous the gehreleth writing from a cell (p. 114–116) as a hidden
  quest-giver whose "runners" (Kylie, p. 56–59) thread into Clerk's Ward. Both are flavor-safe additions.
- **Mortuary**: Qaida the aasimar Dustman with quarters in the Mortuary and contracts at the Speckled Rat /
  White Casket (p. 80–83, 129) as a Dustman-side contact; Ly'kritch's catacomb lair beneath the Mortuary
  (p. 62–63) as an *optional* dark hook — caution: don't overwrite PST's own Mortuary content.
- **Lower Ward near the Mortuary**: Judge Gabberslug's Court of Woe — a tanar'ri judge over a Dustman
  tribunal of dead and undead (p. 38–42) — as a one-off portal location/encounter; Mercykiller hostility to
  it (p. 38) gives faction flavor.
- **Civic Festhall / Clerk's Ward**: Ly'kritch snatching victims in the sensoriums (p. 62) as a random
  encounter hook; Milori the dabus-translator beside the Festhall (p. 64–66) and Tripicus lecturing there
  (p. 102) as ambient NPCs; the Great Gymnasium name-cross-ref (p. 127) suggests checking Festhall pages.
- **Hive ooze portals**: Fell bricking up ooze portals (p. 36–37) can flavor existing ooze-portal encounters,
  and Fell himself as a rare dabus merchant/ally at Signer safehouses (p. 129) — dabus bodies exist in PST
  (DABUS/ADABUS CREs). Note: PST's `FELL` CRE is NOT a dabus (race=HUMAN; see Creatures ⚠) but a dabus-like
  character in DFELL's 108-state dialog — investigate that dialog's story role before reusing the name.
- **Cranium rats / Slags**: Parakk the Ratcatcher (p. 76–79) as a Hive NPC and The Us vermin-swarm (p. 106–107)
  as a Slags encounter — PST already has cranium-rat CREs and the Many-as-One collective (MANY* rows), so no
  new sprite work is needed for the rats.
- **Aoskar thread**: the Will of the One's plan to resurrect Aoskar through Omott (p. 74–75, 110–113, 125),
  with Fell as the movement's symbol (p. 37), as a Sigil-wide sect questline — but verify first what PST's own
  Sign-of-One/Aoskar content says (UNKNOWN from this book) before wiring tripwires.
- **Lady's Mazes**: Djhek'nlarr's illegal maze maps and her victims' psychic trails (p. 24–27) as a hook into
  maze content (Ravel's Maze overlap UNKNOWN), with a Harmonium warrant (Factol Sarin, p. 24) as the pursuit.
- **Anti-prime sentiment**: Cirily's Planarists (p. 20–21) as background agitation a prime-character player
  can bump into at the Hall of Speakers — cheap, lore-friendly texture for "prime in Sigil" moments.
- **Great Foundry**: Unity-of-Rings the deva gliding above the Great Foundry, soup at Allesha's Pantry
  (p. 104–105) as an ambient celestial; deva bodies exist in PST (TRIAS rows).
- **Information economy**: Shemeshka's spy web and the Ramander portal-toll racket (p. 96–99) as a
  late-game broker/plot; Farrow's faction-personality spy network (p. 32–35, 125) as a Clerk's Ward web.
- **Placement sheet**: p. 129's Locations-by-Ward list is directly reusable for scattering references,
  shop names, and cameo mentions across PST's Sigil wards without inventing new locations.