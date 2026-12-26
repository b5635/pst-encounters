# Factions as the game shows them

| Status | done |
|---|---|
| Stage | 4.3 |
| Built from | Book side: `dnd/sourcebooks/cage.md` faction table (VERIFIED 2026-12-16) + factol book confirmations. Game side: `tools/faction_scan.py` (2026-12-24) over the decoded DLG/CRE/ARE/spawn/BCS/global indexes — see "How the game side was gathered" |
| Done when | every faction the player can meet is covered |

## The canonical fifteen (book-derived — cage, PDF p. 15 / printed 14)

From *In the Cage: A Guide to Sigil*'s "quick and dirty" factol/HQ table. OCR column-scrambled;
pairs reconstructed from adjacency and marked where uncertain. Stat values never transcribed.
The game-side sections below fill this frame in.

| Faction (nickname) | Factol (cage / factol book) | Building | Ward |
|---|---|---|---|
| Athar (the Lost) | (not recovered) | Shattered Temple | Lower |
| Believers of the Source (Godsmen) | Ambar Vergrove (factol PDF 17-20; half-elf ranger) | Great Foundry | Lower |
| Bleak Cabal | Lhar (factol PDF 27+; half-orc fighter) | the Gatehouse | Hive |
| Doomguard (Dissensionists, the Sinkers) | (not recovered) | Armory | The Lady's |
| Dustmen (the Dead) | Skall (factol PDF ~44-50; a LICH, 19th-level wizard, founder) | Mortuary | Hive |
| Fated | Rowan Darkwood | Hall of Records | Clerk's |
| Fraternity of Order (Guvners) | Hashkar | City Courts | The Lady's |
| Free League (Indeps) | none | Great Bazaar | Market |
| Harmonium | Sarin | City Barracks | The Lady's |
| Mercykillers (the Reds) | Alisohn Nilesia (factol PDF 101-103; 19-yr-old tiefling wizard; **Mallin = FORMER factol**, his body disposed of by the Dustmen on Athas) | Prison | The Lady's |
| Revolutionary League | none | none | none |
| Sign of One (Signers) | Darius | Hall of Speakers | Clerk's |
| Society of Sensation (Sensates) | Erin Darkflame Montgomery (factol PDF 131-132) | Civic Festhall | Clerk's |
| Transcendent Order (Ciphers) | Rhys | Great Gymnasium | Guild |
| Xaositects (Chaosmen) | Karan (factol PDF 151-157; a githzerai who "quits" the factolship 2-3×/day) | "in the Hive" (cage PDF p. 114) | the Hive |

Recovered 2026-12-16 from the factol book: Godsmen, Bleak Cabal, Dustmen, Mercykillers, Sensates,
Xaositects factol names. This resolves the cage table's "Karan nearby — uncertain" note: **Karan is
the Xaositect factol, not a Godsmen** (cage PDF p. 15 vs factol PDF 151-157).

PST confirmations from the factol book (VERIFIED, pages cited in [sourcebooks/factol.md](../../dnd/sourcebooks/factol.md)):
Dustmen HQ = Mortuary (Hive); Bleak Cabal HQ = **the Gatehouse with a "Mad Bleaker wing"** (the
strongest confirmation — Bleakers "tend to the hungry and the homeless, the orphans and the mad");
Godsmen HQ = Great Foundry (Lower); Sensates HQ = Civic Festhall; Mercykillers' arrest→convict→
punish triumvirate + "never release a lawbreaker until his sentence has been carried out" tenet.
Notable flavor: the **Dead Truce** (vampires/liches/ghosts recognize Dustmen and do not harm them —
factol PDF p.50/printed 49, and a live PST mechanic — see the Dustmen section); the Harmonium's
unofficial Indeps purge; Nilesia's Lady-of-Pain heresy dream; Karan's rotating factolship.

Defunct: the **Expansionists** (Vartus Timlin mazed by the Lady; references moved to the Hall of
Records vault) and the **Communal** (the Lady "removed" them) (cage PDF p. 15 / printed 14).
Cross-book note: the pscs Campaign book names **Erin Darkflame Montgomery** (Sensates) and
**Duke Rowan Darkwood** in its Sigil history — matching this table's "Erin"/"Rowan Darkwood"
([sourcebooks/pscs.md](../../dnd/sourcebooks/pscs.md)).

## How the game side was gathered (2026-12-24)

`research/tools/faction_scan.py` sweeps the decoded PST data for each faction's formal name and
every nickname: 854 DLG (state + transition text), 1,093 CREs (creature_seed names), 208 ARE
(actor placements), 1,089 INI spawn sections, 2,582 BCS texts, and 27,204 global rows. Outputs,
all in this folder:

- [faction_mentions.csv](faction_mentions.csv) — 346 rows: faction, dlg, hit count, areas, context snippets.
- [faction_creatures.csv](faction_creatures.csv) — 114 rows: faction, CRE, names, race/class, dialog, ARE areas, first-meet areas.
- [faction_scripts.csv](faction_scripts.csv) — 11 rows: BCS keyword hits with context.
- [faction_globals.csv](faction_globals.csv) — 11 faction globals: files, values seen, kinds.

False positives filtered by hand (VERIFIED text-only rescan): "decipher" ≠ Cipher (Transcendent
Order), the contract-signer "signer" ≠ Signer (Sign of One), "ill-fated"/"fated meeting" ≠ Fated.
Counts above are after filtering. A faction with zero hits everywhere is marked **absent** with the
zero-hit evidence — PST simply does not use it.

## PST-side hooks (corrected 2026-12-24)

- **Correction — Keldor.** The earlier draft of this file called him "Keldor Fell … a Dustmen
  factotum". Wrong: Keldor (`pstee_clean:KELDOR.CRE`) is "Keldor of Durian, one of the factotums
  of the Godsmen" (`pstee_clean:DKELDOR.DLG`, VERIFIED), placed in AR0503 (Foundry Assembly Hall,
  `pstee_clean:AR0503.ARE`). He administers the Godsmen oath and the renounce paths for the other
  joinable factions. Dustman initiation is run by Factor Emoric (`pstee_clean:DEMORIC.DLG`, AR0205).
  "Fell" is a different CRE (the dabus-LIKE human — see uncaged note in
  [sourcebooks/uncaged.md](../../dnd/sourcebooks/uncaged.md)). (VERIFIED)
- **Correction — Fall-from-Grace.** She is Sensate, not Xaositect: "I am a member of the Society of
  Sensation" (`pstee_clean:DGRACE.DLG`, VERIFIED). `Chaotic_Grace_1/2` are her chaos-reaction lines
  ([companions](../story/companions.md)), not Xaositect membership. The Xaositect side of PST is the
  Starved Dogs gang + Barking-Wilder (Xaositects section below).
- **The joinable question answered.** Five `Join_*` ladders exist (Godsmen, Dustmen, Sensates,
  Anarchists=Revolutionary League, Chaosmen) — the player can join five factions in PST; the other
  ten are met-or-not only ([faction_globals.csv](faction_globals.csv), VERIFIED).
- **Mercykillers / Call_MK** — the `Call_MK` system gates the AR0600 `harm_sarge` + `harm_guard1-4`
  spawns, but those CREs are **Harmonium** (SARGE "Harmonium Sergeant", PATROL "Harmonium Officer"
  — `pstee_clean:AR0600.INI [harm_sarge]`, VERIFIED). What "MK" stands for is unknown — Q68 below.
  (The earlier note called this "the Call_MK faction-punishment system" without a faction; the
  spawns settle it as Harmonium-side, the name remains unexplained.)

## One section each — the game side

Verdict key: **full** = HQ + named NPCs + joinable/quests; **partial** = named NPCs and quests but
no book HQ; **flavor** = mentioned only, never met as a member; **absent** = zero hits.

### Athar — ABSENT

Zero hits in 854 DLGs, 1,093 CREs, 2,582 BCS texts and 208 AREs (faction_scan + text-only rescan,
VERIFIED). No Shattered Temple among the 208 areas ([area_index.csv](../areas/area_index.csv)).
No CRE, no `Join_` global, no mention. The player never meets the Athar in PST.
Book side: Shattered Temple, Lower Ward (cage table) — PST does not use it.

### Believers of the Source (Godsmen) — FULL, joinable

- **Where**: the Great Foundry — AR0502 (Worker Area), AR0503 (Assembly Hall), AR0511 (Sandoz's
  Area), AR0512/0513 (Cannon Rooms), AR3013A-D (Bookshelf Rooms) (area names,
  [area_index.csv](../areas/area_index.csv), VERIFIED); gate presence at AR0500 (Lower Ward):
  GFGUARD "You are in front of the Great Foundry, home to the Believers of the Source"
  (`pstee_clean:GFGUARD.DLG`). Matches the cage table (Great Foundry, Lower).
- **Who**: Keldor of Durian (KELDOR, AR0503 — "I am Keldor of Durian, one of the factotums of the
  Godsmen", DKELDOR); Thildon the yard supervisor (THILDON, AR0502); Bedai-Lihn the engineer
  (BEDAI, AR0503) — the murder-mystery suspect and would-be Anarchist ("I was going to seek out the
  Anarchists - they have the only answers", DBEDAI); Nihl Xander the Dreambuilder (XANDER, AR0503);
  Saros and Sarossa, Sandoz's children (SAROS/SAROSSA, AR0503 — the G_Test2/3 ladders); Alissa
  Tield the superintendent (GFSUPE, AR0502); Nadilin the orders clerk (GFCLERK, AR0502); Godsman
  guards GFGUARD/GFIGRD (AR0500/0502/0503) + 8x GGUARD in AR0503 (ARE); smiths GODSMAN1-8
  (FSMITH, AR0502/0503) and workers GFWRK1-8. All PST human bodies (race HUMAN,
  [creature_seed.csv](../../creatures/planescape/creature_seed.csv), VERIFIED).
- **Friends/enemies**: "scored points with the Harmonium and the Mercykillers" (DKELDOR). Killing
  godsman flips the ladder hostile: AR0500.BCS reads `GLOBALKilled_Godsman` and sets
  `Join_Godsmen` 6/7 (AR0500.BCS, VERIFIED). GFWEAPS on the Chaos Ship / tanar'ri incident.
- **What the player can change**: `Join_Godsmen` 0-7 (the oath — "Will you accept the oath of the
  Godsmen, and join us?" DKELDOR; values 0-7 across 23 files, [faction_globals.csv](faction_globals.csv),
  VERIFIED); the G_Test1/2/3 Foundry murder-mystery ladders (G_Test1 set in DFORGE — referenced by
  AR0502 — plus FSMITH/DKELDOR/DTHILDON/GFSUPE); `F_Ass` 0-5, the Foundry job ladder (gates the
  guards' "We've a job that needs doing" lines together with `Join_Godsmen`=3 and the Sabotage/
  Sandoz globals — GFIGRD triggers, VERIFIED; meaning INFERRED); `AR0502Foundry_Death_CutScene`
  (AR0502.BCS). Factol Ambar Vergrove never appears (VERIFIED absence).

### Bleak Cabal — FLAVOR

- **Where**: no Gatehouse among the 208 areas (VERIFIED, area_index). The Gatehouse is *named*:
  Yvana (AR0608 Art Store) — "This painting is a copy from the wall of one of the Gatehouse's -
  Sigil's largest asylum - cell walls" (`pstee_clean:DYVANA.DLG`) — matching the factol book's
  Bleak Cabal HQ ("Mad Bleaker wing"). DSOSTONE makes a similar vault/gatehouse comparison.
- **Who/mentions**: DKELDOR ("The Bleak Cabal scoff at the idea that we evolve toward something
  more"); DSCWASTE ("Bleaker philosophy"). No CRE, no `Join_` global (VERIFIED).
- **Name trap**: Hargrimm the Bleak (HARGRI — spawned by `pstee_clean:AR1500.INI [hargrima]`/
  `[hargrimb]`, gated on `From_1400`/`From_1700`) is "the high priest … of the Silent King"
  (DHARGRI, VERIFIED) — "the Bleak" is an epithet, not Bleak Cabal membership; his dialog is Dead
  Nations / Dead Truce. Same class of trap as FELL/Dabus. Annah's faction affiliation is never
  stated in PST (VERIFIED: DANNAH contains no "Bleak Cabal" text) — the book says Bleak Cabal;
  that is book-side only.

### Doomguard — FLAVOR

- Mentions only: DBEDAI (Bedai-Lihn's father "a Free Leaguer, was killed in a disagreement with
  one of the Doomguard. The killer was never brought to justice"; "That'd make us no better than
  the Doomguard"); DSANDOZ + DSAROSSA ("Only the Doomguard and the Dustmen believe in utter
  decay"); GFWEAPS ("that Chaos Ship the Doomguard built a few years back with the tanar'ri").
- No Armory among the 208 areas (VERIFIED, area_index), no CRE, no joinable, no `Join_` global.
  The player never meets a Doomguard.

### Dustmen — FULL, joinable, the largest presence

- **Where**: the Mortuary AR0200-0203 (book: Mortuary = Hive, cage x3 + factol — PST matches);
  AR0205 Gathering Dust Bar (their Hive tavern — DGHIVEF1 "Dustmen stay out o' most o' the taverns
  in the Hive, except …" + the DDUSTFB/DDUSTMBA bar variants); AR0300 marketplace (Ash-Mantle);
  AR1500 Dead Nations (Hargrimm the Bleak — Silent King priest, not a faction member).
- **Who**: Factor Emoric (EMORIC, AR0205 — the initiation master: "I would like to join the
  Dustmen faction", DEMORIC, `Dustman_Initiation`, with an Anarchist-infiltration branch); Mortai
  Gravesend (MORTAI, AR0205 — sells the after-death body contract: "the Dustmen faction may claim
  your remains"); Sere the Skeptic (SERE, AR0205 — Anarchist-recruitable: `Recruit_Sere` +
  `Join_Anarchists`=1 in DSERE); Norochj (initiate bodyguard, AR0205); Old Copper-Eyes (COPPER —
  the contract, DCOPPER); Awaiting-Death (AWAIT, AR0205); Dhall the Scribe (DHALL — a githzerai,
  AR0202); Ei-Vene (EIVENE — a tiefling fighter, AR0202); Soego (DNSOEGO + the wererat form
  SOEGO2, AR0201/AR1500); Death-of-Names (DEATHON, AR0200 memorial); MOURN1-4 (the mourners at the
  AR0200 kiosk — "We 'mourn the living'"); DUSTHGG gate guard; and 53 name-matched CREs
  ([faction_creatures.csv](faction_creatures.csv)) — the DUST* family, 0201GD1/2 guards, the
  0203*MD/FD Mortuary residents. Bodies: PST human robes (e.g. `cl_2_Dustman_Male` 0xF014) plus
  tiefling/githzerai/wererat/skeleton-priest variants (creature_seed, VERIFIED).
- **Friends/enemies**: the **Dead Truce** is a live mechanic — "no undead may injure a Dustman
  unless first attacked" (DHARGRI; DEMORIC x7; DKELDOR; DSCOFF; DSPLINT) — and AR1201.BCS gates the
  Fortress shadow waves on `Global("Dead_Truce")` (VERIFIED). Enemies: the corpse-racket crews sell
  back what the Dustmen buried (DCOLSRGR "selling corpses the Dustmen already buried back to them");
  Vaxis the zombie (VAXIS, AR0202) "sellz 'em to Dustmen … Think he'z puttin' berks in dead-book"
  (DVAXIS).
- **What the player can change**: `Join_Dustmen` 0-3 (Emoric initiation; the renounce paths in
  DKELDOR/DSPLINT/DBARKING/DEMORIC set 2); Dustman contract items and quest lines (DANGYAR,
  DWANGYAR, DZ1041 "I signed a contract with a Dustman"); the `Undead_Alert` Mortuary alert chain
  ([area_states.csv](../story_state/area_states.csv)). Factol Skall (a lich) never appears
  (VERIFIED absence).

### Fated — FLAVOR

- Mentions: DANARCH1 ("the soul-crushing demands of the Fated"); DANNAH ("that lump a copper
  isn't enough ta whet a Fated's appetite"); DEBB (the "grasping little spider … should have been
  one of the Fated"). DABLE lectures them, and Able Ponder-Thought's own job ties a PST NPC to
  their HQ: "I passed my Administrator exam just recently, and have achieved the status of an 'A9,'
  a research consultant in the Hall of Records" (DABLE, AR0600, VERIFIED) — the Hall of Records is
  the Fated HQ per the cage table; PST has no Hall of Records area (VERIFIED, area_index).
- False positives excluded: DHARGRI "fated meeting" and DTHORNCO "ill-fated" are the ordinary
  adjective (VERIFIED text-only rescan).
- No CRE, no joinable, no `Join_` global. The player never meets a Fated as a faction member;
  Able's Hall-of-Records job is the closest tie (INFERRED).

### Fraternity of Order (Guvners) — FLAVOR

- Mentions in 14 dlgs: DABLE lectures them ("the Fraternity of Order believes that the multiverse
  is governed by laws"; "the symbol of the Fraternity of Order"); DHAMRYS ("The Fraternity of
  Order is their proper faction name. They are dedicated to la[w]"); street slang "guvner" —
  DTHUGP1 x6 + DTHUGS1 x2 (Hive thugs sneer it, AR0108/AR0300/AR0400); DANNAH ("the Dusties and
  the Guvners and the Sensates"); DYVES (the Kossacs story: captured by Harmonium nets, tried by
  the Guvners — "Confinement for thrice-thirty days"); DPHAROD ("You spoke the chant like a
  Guvner"); DSCOFF ("mockeries of law the Guvners seem to uphold"); DKESAI, DMEBBETH ("a Guvner's
  set of laws"), DRAVEL, DMORTE, DHARLOTN, DLAZLO.
- No City Courts among the 208 areas (VERIFIED, area_index), no CRE, no joinable, no `Join_`
  global. Factol Hashkar never appears (VERIFIED absence).

### Free League (Indeps) — FLAVOR

- Mentions: DLAZLO (AR0504 — "me and me Da … are Indeps … we're a faction that's not really a
  faction"); DBEDAI (his father "a Free Leaguer, was killed in a disagreement with one of the
  Doomguard"); DHGDRIX (Drixel's list "Cross-traders, knights-of-the-post, Indeps, Anarchists,
  Xaositects, tanar'ri fiends … all had best beware the Harmonium's shadow"); DHIVEF1 carries the
  `Know_Indeps` knowledge global.
- No Great Bazaar among the 208 areas (VERIFIED, area_index), no dedicated Indep CRE, no joinable.

### Harmonium — PARTIAL (strong street presence), not joinable

- **Where**: AR0500 (Lower Ward — Foundry gate: HGUARD, DSGUARD1-4, FHGUARD, MHGUARD, VORTEN,
  DXANTHIA); AR0504 (marketplace — CORVUS "I help keep the peace here at the market", DRIXEL,
  DANZE "Harmonium bashers are the law 'ere in Sigil"); AR0600 (Clerk's Ward — SARGE sergeant,
  PATROL, HGUARD, UCHO, plus HBDYGRD "Matter-Of-Course" a black abishai in Harmonium service);
  AR0605; AR0701 (Curst — CRSTHARM); AR0402/AR0902 (EBB — gated on `Spawn_Ebb`). (ARE +
  spawn_index, VERIFIED.)
- **Who**: Corvus (CORVUS, AR0504) and Drixel (DRIXEL, AR0504) — market guards; Measure Three
  Vorten (VORTEN, AR0500 — the Anarchist hit target: "You were supposed to take out that
  sanctimonious Harmonium prig Vorten", DANARCH1); Ebb Creakknees (EBB — retired "Third Measure of
  the Harmonium", now a tout, AR0402); Marquez (the ex-Measure Three at the Traitor's Gate Tavern,
  AR0704 — DMARQUEZ referenced by AR0704; he quit over what he learned, DTBARSE "Go over there and
  talk to Marquez. He's the ex-Harmonium fellow."); Skatch (SKATCH — "Measure Two Skatch … My men
  and I are here recruiting", the slaver, AR0701 Curst); the Harmonium Slaver HARSLAV (no CRE
  dialog; DHARSLAV text — the "recruiters" are slavers; referenced by AR0701); Matter-Of-Course
  (HBDYGRD); SARGE + PATROL (the Call_MK harm response, below). Bodies: PST human officer bodies —
  "the great helms and identical Harmonium armor it's difficult to tell one from another"
  (DHGUARD) — plus one abishai (HBDYGRD) (creature_seed, VERIFIED).
- **Friends/enemies**: the order party ("We keep order on Sigil's streets", DHGDRIX); the slaver
  scandal (the Marquez/Skatch/HARSLAV evidence chain — the Harmonium buys slaves? INFERRED from
  the DTBARSE/DMARQUEZ lines, which stop short of naming the crime); the Indeps-purge flavor from
  the factol book.
- **What the player can change**: no `Join_` global (VERIFIED). `Call_MK`=1 gates the AR0600
  `harm_sarge` + `harm_guard1-4` spawns (SARGE + 4 PATROL, both Harmonium — VERIFIED spawn_index);
  `Call_MK` is set by 30 dlg actions (DABLE and the Clerk's Ward café/poet dlgs) plus BCS chains
  (0500GILT/0504ALEK/0600ABLP/0601DADV/0607IANN/0611GONC/0612KILN/0706BFIN — VERIFIED
  global_values). What "MK" stands for is UNKNOWN — Q68. Also: the Vorten assassination option
  (Anarchist quest) and the slaver-plot evidence.
- The book's City Barracks is not a PST area (VERIFIED, area_index) — officers patrol streets
  instead. Factol Sarin never appears (VERIFIED absence).

### Mercykillers (the Reds) — PARTIAL (Vhailor + the bar trio), not joinable

- **Who/where**: Vhailor (VHAIL, AR0702 Curst Prison — "I am VHAILOR. I am a MERCYKILLER."
  DVHAIL x22, VERIFIED; the companion form VHAILF is created for the rooftop per
  [companions](../story/companions.md)). SCMKRS "Mercykiller Patron" x3 instances in AR0402
  (Smoldering Corpse Bar), carrying DMERKIL1/2/3 — Caleb the new recruit ("I'm here with Tarner
  and Ilsidon to catch my first criminal … Vhailor? I think he was one of those old-time
  Mercykillers. I want to be like him someday"), Tarner ("Vhailor was the best of all of us"), the
  grizzled one ("We're the Red Death … Mercykillers. We're the justice folks"). The trio's state
  triggers key on `Murder`>12 and `Vhailor`>0 (DMERKIL1-3, VERIFIED global_values): they appear on
  the murder-mystery / Vhailor thread.
- **Lore via lectures**: DABLE ("Mallin, their last [factol] … drawn and quartered - by two dozen
  Mercykillers after a murderous rampage in a Lower Ward pub" — matching the factol book's
  Mallin = former factol); DYVES (Carus — "the oldest Mercykiller known to the faction"; the
  amber-poured sobbing woman executed); DHAMRYS ("The Mercykillers stand for justice. To them
  justice is everything"); DBEDAI (the Anarchist woman "executed by the Mercykillers"); DVRISCH
  ("Mercykillers … found and executed her"); DINCAR1 ("Those Mercykiller dogs will hunt you across
  the planes"); DRATBONE ("They patrol the streets a' Sigil"); DEBB (AR0402 color: "some
  Mercykillers waitin' around for a criminal, pair o' abishai on furlough").
- The factol book's triumvirate + "never release a lawbreaker until his sentence has been carried
  out" tenet matches the trio's "catch my first criminal" line (PARTIALLY VERIFIED — the tenet is
  book-side; the trio's behavior is game-side).
- **What the player can change**: no `Join_` global. Vhailor companion + his sentencings
  (`Belief_Kill_Vhailor` read by DVHAIL — [companions](../story/companions.md)); the trio's
  `Know_Killer` is set by DMERKIL1. The book's Prison is not a Sigil-area in PST (VERIFIED,
  area_index) — the faction appears in Curst's prison and the bar. Factol Alisohn Nilesia never
  appears (VERIFIED absence).

### Revolutionary League — PARTIAL (cells + a printing shop), no factol/HQ (matches the book's "none")

- **In-game naming**: "They are also called the Anarchists. Not many know this, but the
  Revolutionary League is actually quite widespread in Sigil" (DABLE, VERIFIED). So PST's
  `Join_Anarchists` ladder **is** the RL line.
- **Who/where**: Scofflaw Penn (SCOFF, AR0509 "(Anarchists') Printing Shop" — "We are the
  Revolutionary League. Do you know what we stand for?" "We stand for the overthrow of Sigil's
  order."; he recruits: `Join_Anarchists`=1; "If you're connected to Vaxis, you'd be the
  Revolutionary League"); Ebb (DEBB — "leader pro tem for this cell of the Revolutionary League
  … I'm here to whip them into shape", AR0402/AR0902); Grimscalp (DANSKULL — "Used to be an
  Anarchist - one of the Revolutionary League. We had secrets and cells; we were going to topple
  …", referenced by AR0508 Lothar's Home Skull Room); DREVLEG (the generic RL-member dlg — an
  orphan: not referenced by any ARE/INI/BCS, VERIFIED).
- **The AR0510 cell** (Lower Ward Warehouse, Vault of the Ninth World): Leena/Conall/Otis
  (ANARCHY1-3 — password "eclipse", the `Know_An_Pass`/`Know_Anarchists` ladders;
  `0510ANAR.BCS` DestroySelf on `Know_Anarchists`=2 or `Join_Anarchists`=2 — the cell scatters
  when exposed, VERIFIED). Giltspur's hint (DGILTSP): "the warehouse Vault of the Ninth World.
  There are Anarchists there. Tell them the password".
- **Curst**: CFANARCH/CMANARCH ("Curst Anarchist", DANARCH) + CRSTANC1-6 "Anarchist"/Curst Citizen
  (AR0902 Carceri Warehouse, DPLACE); Vaxis (VAXIS the zombie, AR0202 — the `Good_Vaxis` chain,
  the corpse-racket front); Sere (Recruit_Sere); Bedai-Lihn (would-be member — Thildon's
  accusation: "the lad's an Anarchist … member of the Revolutionary League", DTHILDON).
- **Friends/enemies**: opposed to the old order; falsely arrested political prisoners (DSCOFF);
  Vorten (Harmonium) is their hit target (DANARCH1); the cell scatters when exposed (0510ANAR).
- **What the player can change**: `Join_Anarchists` 0-2 (1 = joined via Penn; 2 = renounced/
  betrayed — the Keldor renounce path, Corvus's report DHGCORV "I will see that these anarchists
  are dealt with", Penn's expulsion "Yes. Throw me out"); `Know_Anarchists`/`Know_An_Pass`;
  ACHIEVEM `BD_ACH_017` (Join_Anarchists=1 — VERIFIED faction_scripts); the Curst anarchist
  thread (DEBB reads `AR0900_Visited` + `Join_Anarchists`).

### Sign of One — FLAVOR

- Mentions: DDOLORA x1 ("was emblazoned with a symbol you dimly recall as the 'Sign of One'" — a
  vision); DPOST x1 (AR0200 graffiti "By Order of The Hall of Speakers" — the Signers' HQ named on
  a poster). False positives excluded: DCOPPER x2 + DMORTAI x1 "signer" = the contract signer;
  the DCHIGH/DHAPGOOD/DHENS matches live only in trigger text (VERIFIED text-only rescan — not in
  spoken lines).
- No Hall of Speakers among the 208 areas (VERIFIED, area_index), no CRE, no joinable. Factol
  Darius never appears (VERIFIED absence).

### Society of Sensation (Sensates) — FULL, joinable

- **Where**: the Civic Festhall — AR0601 (Main Hall), AR0602 (Resting Quarters), AR0603 (Public
  Sensorium), AR0604 (Private Sensorium), Clerk's Ward per the cage table (PST matches); street
  presence at AR0600 (Eli Havelock ELI, Salabesh SALABSH, the SENSATE generic, AELWYN); the
  Brothel of Slating Intellectual Lusts AR0605 (Grace's school); patrons at AR0608/0611/0612
  (PATRON3/6/7). (ARE + area_index, VERIFIED.)
- **Who**: Splinter (SPLINTER, AR0601 doorman — the membership gate: "approved by Splinter";
  `Sensate_Access` + `PCs_Key` gate the private quarters — DFSTCLRK "You'd have to be a member of
  the Society of Sensation, sir, approved by Splinter"); CLERK1/2 Sensate Guides (AR0603 — the
  sensory-stone teaching); Lady Thorncombe (THRNCMB, AR0603 mage); Quell (QUELL, AR0604 mage);
  Jumble Murdersense (JUMBLE, AR0601 — his card reads "Jumble Murdersense - Xaositect Xorceror
  X-traordinare", a Sensate with a Xaositect joke card); FSTCLRK (the aasimar room clerk, AR0602);
  3PLANES "Three-Planes-Aligned" (a githzerai whose short_name is literally "Sensate", AR0601);
  Qui-Sai (QUISAIF the gensai); Ghysis the Crooked (DGHYSIS); Death's Advocate (DADVOC);
  Fall-from-Grace (GRACE, AR0605 — "I am a member of the Society of Sensation. Our faction believes
  that one should experience as much as possible", DGRACE, VERIFIED; the companion; her school for
  aspiring Sensates — DECCO/DSADJULI/DMARISSA/DVIVIAN/DNENNY: "the women here are aspiring
  Sensates … they come to me in search of instruction"); the Deionarra tie: DIANNIS "She had
  recently joined the Society of Sensation, the Sensates" (the Nameless One's love). Bodies: human
  + aasimar (SENSAF1/FSTCLRK) + gensai (Qui-Sai) + githzerai (3PLANES) (creature_seed, VERIFIED).
- **Friends/enemies**: the "unwanted Sensates, the ones that do not truly believe in the faction"
  (DYVES — the outcasts, with the Ysgard Gilded Hall note); the aspiring Sensates at the Brothel;
  the sensory stones DF_SS_01-10 + the `Sensation01-19` localscope globals at AR0603 (the drowning
  stone DF_SS_DE, the Ravel stone DF_SS_RA).
- **What the player can change**: `Join_Sensates` 0-2 (Splinter approval = 1; the renounce paths
  in DKELDOR/DSPLINT/DBARKING/DEMORIC set 2; `0600SEN1-6.BCS`: on `Die()` move Join_Sensates 1→2 —
  VERIFIED faction_scripts); `Sensate_Access` 0/1 (PCs_Key); ACHIEVEM `BD_ACH_019`
  (Join_Sensates=1). Public vs private sensorium access is membership-gated (DFSTCLRK). Factol
  Erin Darkflame Montgomery never appears (VERIFIED absence).

### Transcendent Order — ENDGAME PRESENCE ONLY

- The Transcendent One (TRANSCUT + the TRANS/TRANS2-5/TRANSF CREs, DTRANS/DTRANSF) speaks on the
  Fortress of Regrets rooftop at the end: DTRANS is gated on `Transcendent_Final_Speech` +
  `Fortress_Party_Roof` (VERIFIED dlg_index globals), the AR1204 rooftop scene per
  [companions](../story/companions.md)/[timeline](../story/story_timeline.md). The speech: "SO YOU
  HAVE COME." … "TRANSCENDED AND BECOME SOMETHING GREATER."; he comments on the party's choices
  ("THE MERCYKILLER SPIRIT WAS … CONVENIENT" — on Vhailor).
- No Gymnasium among the 208 areas (VERIFIED, area_index); the word "Transcendent" never appears
  in any spoken line (VERIFIED text-only rescan — the earlier "Cipher" hits were all "decipher"
  noise). The TRANS* CREs exist in creature_seed but have no ARE/INI placement found — how the
  rooftop speaker is represented is UNKNOWN (Q69).
- Not joinable, no `Join_` global. The book factol Rhys is never named (VERIFIED absence).

### Xaositects (Chaosmen) — PARTIAL (Hive gangs), joinable via Barking-Wilder

- **Where/who**: the Starved Dogs "Barking" gang — a Xaositect-flavored Hive gang: AR0403 Tenement
  of Thugs (SDTHUG1 x6, SDTHUG2 x5, SDTHUG3 x4, SDVET x6, SDMAGE, SDSENTRY — 23 CREs placed) plus
  AR0400 (SDTHUG4/5/6 x3) (ARE, VERIFIED); Fane (FANE "Starved Dog Leader" — DFANE "I'm a MEAN
  person. MEAN! MEAN! … You Xaositects are all alike" — CRE + dlg exist, no ARE/INI placement
  found — placement UNKNOWN, Q70); Barking-Wilder (BARKING, AR0400 Smoldering Corpse Area — the
  Chaosmen route: "S-tect-I-soax. CHAOS-men"; sets `Join_Chaosmen`=1/3 + `Join_Chaosmen_2`=1 —
  VERIFIED global_values); Tiresias (TIRES, AR0403 blind thug — "I *am* a fellow member of the
  Xaositect faction"; he warns of the Starved Dogs); Sybil (SYBIL, AR0403 — "a band of barmy
  Xaositect thugs that plague this part of the Hive").
- **Lines**: DANNAH x13 ("A Chaosmen, barmy, dangerous! Thick as flies"; "Some call 'em
  Xaositects, but it's no matter to them"); DMORTE x16 ("this berk's an *Anarchist.* Posing as a
  zombie's got to be a first for those addled sods" — the zombie-disguise quest, where the
  Anarchist and Xaositect threads overlap); DPHAROD ("those Chaosmen Hivers" + "those Chaosmen had
  a special gate" — the Under-hive gate; destination not traced — PARTIALLY VERIFIED).
- **Friends/enemies**: the Starved Dogs attack on sight (Sybil/Tiresias warnings); Corvus
  (Harmonium) — "I will see that these anarchists are dealt with" (DHGCORV — the Harmonium-vs-cell
  hostility); the cell scatters when exposed (0510ANAR DestroySelf).
- **What the player can change**: `Join_Chaosmen` 0-3 (1 via Barking-Wilder; 2 via the renounce
  paths in DKELDOR/DSPLINT/DEMORIC/DBARKING; 3 via Barking's special route), `Join_Chaosmen_2`
  0/1 (DBARKING), `Know_Chaosmen`; no Xaositect achievement in ACHIEVEM (VERIFIED absence — the
  achievements cover Anarchists 017 + Sensates 019). The book factol Karan is never named
  (VERIFIED absence). The cage's "violet torches / walking Limbo portal" Hive description: PST's
  Xaositect presence is the gangs; no portal traced (PARTIALLY VERIFIED — the Pharod "special
  gate" line only).
- **Naming note**: in PST, "Anarchist" = the Revolutionary League cells (VERIFIED: DABLE "They are
  also called the Anarchists" + Penn + the AR0510 cell), while the Xaositect faction proper is the
  Hive chaos gangs. The two join ladders are separate (`Join_Anarchists` vs `Join_Chaosmen` —
  VERIFIED faction_globals).

## Faction values in the files

From [faction_globals.csv](faction_globals.csv) + [global_values.csv](../scripts/global_values.csv)
(all VERIFIED extractions; value meanings marked where INFERRED):

- **Join ladders** (values_seen / files): `Join_Godsmen` 0-7 (23 files), `Join_Dustmen` 0-3
  (23), `Join_Anarchists` 0-2 (14), `Join_Chaosmen` 0-3 (10), `Join_Sensates` 0-2 (15),
  `Join_Chaosmen_2` 0/1 (DBARKING). Meanings: 0 = not a member; 1 = joined through the faction's
  own NPC (Keldor/Emoric/Splinter/Penn/Barking-Wilder); 2 = renounced or betrayed (the renounce
  lines in DKELDOR/DSPLINT/DBARKING/DEMORIC; Corvus's report; Penn's expulsion); 3 = special
  (Barking-Wilder's own route; full Dustmen initiation). Godsmen 6/7 = the killed-godsman hostile
  state (AR0500.BCS `Killed_Godsman`) — INFERRED for 7, VERIFIED for 6's trigger.
- **`Dead_Truce`** 0/1 — set by DEMORIC/DBARKING/DKELDOR/DSCOFF/DSPLINT; read by AR1201.BCS
  (the Fortress shadow waves) — VERIFIED.
- **`F_Ass`** 0-5 — the Foundry job ladder (DBEDAI/DKELDOR/GFIGRD/GFWEAPS/0503BEDI); gates the
  guards' "job that needs doing" lines together with `Join_Godsmen`=3 and the Sabotage/Sandoz
  globals (VERIFIED triggers; the exact quest meaning INFERRED).
- **`G_Test1/2/3`** — the Foundry murder-mystery ladders (DFORGE/DKELDOR/DTHILDON/FSMITH/GFSUPE +
  DSANDOZ/DSAROS/DSAROSSA/DSGUARD; G_Test2 reaches 12, G_Test3 reaches 8) — VERIFIED values.
- **`Know_*` knowledge globals**: `Know_Dustmen`, `Know_Chaosmen`, `Know_Anarchists`,
  `Know_Indeps`, `Know_An_Pass` (the "eclipse" password flag), `Know_Killer` (the Mercykiller
  trio) — raised by conversation, gate dialogue options (story_globals.csv + dlg_index
  globals_read, VERIFIED).
- **Achievements**: ACHIEVEM.BCS — `BD_ACH_017` (Join_Anarchists=1), `BD_ACH_019`
  (Join_Sensates=1) — VERIFIED faction_scripts.
- **karma** (Law/Good/Murder/Lady ranges) is the global punishment ladder
  ([global_values.csv](../scripts/global_values.csv)); it is not faction-specific but feeds
  `Call_MK` (see the Harmonium/Mercykillers sections and Q68).

## Open questions (new, 2026-12-24)

| Q | Question | Where it came from |
|---|---|---|
| Q68 | `Call_MK` — the `harm_` spawns are Harmonium (SARGE + PATROL), but the global's name suggests Mercykillers. What does "MK" stand for, and which faction owns the punishment response? The name is never expanded in any game text. | spawn_index AR0600 + global_values; Harmonium section |
| Q69 | How is the Transcendent One represented on the AR1204 rooftop? The TRANS/TRANS2-5/TRANSF/TRANSCUT CREs exist but have no ARE/INI placement and no script creates them. | DTRANS + creature_seed; Transcendent Order section |
| Q70 | Where does Fane (the Starved Dog leader) appear? His CRE + DFANE exist, but no ARE/INI placement and no script create was found. | faction_creatures.csv; Xaositects section |