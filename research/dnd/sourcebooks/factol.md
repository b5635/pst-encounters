# Planescape: The Factol's Manifesto (`factol`)

| Status | in progress |
|---|---|
| Read up to | Front matter PDF 1–6; Athar 7–9; Godsmen 17–20; Bleak Cabal 27, 30; Fated 67; Guvners 69; Free League 79; Harmonium 99–100 (tail); Mercykillers 101–103; Sign of One 121–122; Sensates 131–132; Transcendent Order 143–146; Doomguard 47–48 (tail); Xaositects 151–157. ~46 page reads. NOT yet read: Athar/Godsmen/Bleak/Doomguard/Fated/Guvner/Free League/Revolutionary League chapter middles, Harmonium speech opening, Sign of One/Sensates/Transcendent/Xaositect chapter middles, all HQ maps, back matter |
| Printed page | PDF page minus 1 (N=1, VERIFIED: Sensates speech starts PDF 131 / TOC printed 130; Transcendent Order PDF 143 / 142; Xaositects PDF 151 / 150; Free League TOC 78, Sign of One TOC 120 both fit N=1). Front matter: TOC = printed 1; introduction begins printed 2 at PDF 3. |
| OCR quality | clean prose (spot-check: p63, p106, p161). Text layer drops some line starts; stat blocks have label/value separation — do not cite stat values from text. |

## Contents with pages

Structure: an anonymous editor's introduction (the book is framed as a banned underground tome), then one
first-person speech per faction factol (alphabetical), each chapter ≈ 10 PDF pages: speech opening, factol
stat block + profile, faction history/plans, "Within the Ranks" material. 15 factions; the Free League
(Indeps) and Revolutionary League (Anarchists) have no factol, and the Clueless (Outsiders) no faction
(PDF p. 5 / printed 4).

- Front cover / credits: PDF 1
- Contents: PDF 2 / printed 1
- Introduction (anonymous "editor", faction hierarchy, "Factions at a Glance" sidebar listing all 15
  factions with factol, HQ, home plane, allies/enemies): PDF 3–6 / printed 2–5. The Glance sidebar
  (PDF 5–6 / printed 4–5) is the key quick-reference.
- ATHAR ("Who claim the Gods are Frauds") — speech by factol Terrance: PDF 7–~17 / printed 6–16 (est. end).
  (TOC shows "8" for Athar but the speech text is plainly on PDF 7; TOC digit possibly misread.)
- BELIEVERS OF THE SOURCE (Godsmen) — factol Ambar Vergrove (Glance OCR "Amhar Vergrove"): speech opens
  PDF 17 (READ), stat block PDF 20: est. PDF 17–26
- BLEAK CABAL — factol Lhar: speech on PDF 27 (READ), stat block PDF 30 (READ): est. PDF 27–36
- DOOMGUARD — factol Pentar: est. PDF ~37–48 (chapter tail READ at PDF 47–48; stat block PDF 42)
- DUSTMEN — factol Skall: speech PDF 49–50 (READ), stat block PDF 52 (READ): est. PDF 49–58
- FATED — factol Duke Rowan Darkwood: est. PDF ~57–68 (ranks text READ at PDF 67)
- FRATERNITY OF ORDER (Guvners) — factol Hasbkar: speech opens PDF 69 (READ, TOC printed 68 ✓): est. PDF 69–78
- FREE LEAGUE (Indeps, no factol): opening scene PDF 79 (READ), TOC printed 78 ✓: est. PDF 79–88
- HARMONIUM — factol Sarin: est. PDF ~87–100 (chapter tail READ at PDF 99–100; stat block PDF 92)
- MERCYKILLERS — factol Alisohn Nilesia: speech PDF 101–102 (READ), stat block PDF 103 (READ): est. PDF 101–110
- REVOLUTIONARY LEAGUE (Anarchists, no factol): NOT READ; est. PDF ~111–120 (factotum stat PDF 117)
- SIGN OF ONE — factol Darius (Glance OCR "Da~ius", PDF 6): speech opens PDF 121 (READ), TOC printed 120 ✓: est. PDF 121–130
- SOCIETY OF SENSATION — speech opens PDF 131 ("Darkflame Montgomery, factol of the Sensates"); factol
  stat/factotum material PDF 137: PDF 131–142 / printed 130–141
- TRANSCENDENT ORDER — speech by factol Rhys opens PDF 143: PDF 143–150 / printed 142–149
- XAOSITECTS (Chaosmen) — factol Karan: speech opens PDF 151, stat block PDF 155: PDF 151–~163 / printed 150–162
- Back matter / back cover: PDF ~164–170

Read vs. not: see "Read up to" in header and per-section notes; ranges marked (est.) are inferred from
stat-block positions and TOC numbers, not yet confirmed by reading every page.

## Creatures

Name, page, one-line use. Details go in `creature_lore_database.json`. All PST tags below are grep
matches against `research/creatures/planescape/cre_full.csv` only — **PARTIALLY VERIFIED** (no image
pass; beware name overlaps with human NPCs). None of the book's creatures appear in
`research/creatures/allowed_creatures.md` (grep: no matches for glabrezu/githzerai/tiefling/bariaur/
modron/lich/arcanaloth/tanar'ri/vrock) — but per that file's rule 2, creatures PST already has are free
to use, and new humanoids can use PST bodies.

- **Shemeshka the Marauder**, arcanaloth spy — named in the introduction as the editor's hired
  researcher who leaked the book to the Mercykillers (PDF p. 3 / printed 2). PST CRE match: NONE found
  (no arcanaloth rows in cre_full.csv). Lore-wise she is a known Sigil figure; PST usage UNKNOWN from
  this book alone.
- **Skall**, lich factol of the Dustmen (PDF p. 52 / printed 51) — unique NPC, not a port candidate;
  "no player character or party should attempt combat with Skall."
- **Glabrezu** — Skall's familiar, "a glabrezu tanar'ri" (PDF p. 52 / printed 51). PST CREs: GLABREZ,
  GLABREZX, AGRIL (Agril-Shanak), BOXDMN2 (Fiend from Moridor's Box), ILQUIX (bar patron in glabrezu
  form). PARTIALLY VERIFIED — PST already has glabrezu; usable without new sprites.
- **Fosnatu'u**, tanar'ri — trapped spirit in a thigh-bone in the chamber of bones beneath the Armory;
  possessed factol Augy (PDF p. 19 / printed 18). PST CRE match: NONE (no tanar'ri/vrock rows found).
- **Karan**, githzerai factol of the Xaositects (PDF p. 155 / printed 154). Githzerai PST CREs: DAKKON,
  GITH/GITH2, HAILCII'N, Kii'na, CRSDSTL (Distiller), GAOHA, Kellera (a Godsmen on a githzerai body),
  ANAZI (Sick Githzerai). PARTIALLY VERIFIED — githzerai bodies exist in PST (note: several "githzerai"
  CREs use human-ish sprites/bodies; check pst_bodies.csv before reuse).
- **Alisohn Nilesia**, tiefling factol of the Mercykillers (PDF p. 103 / printed 102); **Addle-pated**,
  tiefling Bleaker cook (PDF p. 30 / printed 29). Tiefling PST CREs: ANNAH (+ variants), BRASKEN,
  TPAINT (Tiefling Painter, a XAOSITECT), many tiefling townspersons. PARTIALLY VERIFIED — tiefling
  bodies exist in PST, incl. faction-tagged ones (INDEP, XAOSITECT, SENSATE tags in cre_full.csv).
- **Quadi**, bariaur Indep (PDF p. 79 / printed 78). Bariaur PST CREs: BARIA, BARIH, SBAUR, WARR5,
  PTHUG1 (Painted Thug, tagged XAOSITECT on a bariaur body). PARTIALLY VERIFIED.
- **Modrons** — Harmonium secret: the third layer of Arcadia slipped into Mechanus; "keep the modrons
  from moving in to cement the layer" (PDF p. 100 / printed 99). Modron PST CREs: MODRON, MODENG,
  MODMAZ, MODMDO, NORDOM (+variants), BPATRON6/7/8. PARTIALLY VERIFIED.
- **Vrock** — mentioned in Karan's speech ("I talked to a vrock last week Or last month?", PDF p. 151 /
  printed 150). PST CRE match: NONE found.
- **Undead of the Dead Truce** — "vampires, liches, and ghosts" that recognize Dustmen and "do not harm
  us" (PDF p. 50 / printed 49). Generic; no specific CRE cited.
- **"Vmuilles or slugs"** — descent-forms for failed spirits in the Godsmen speech (OCR garbled, PDF p.
  17 / printed 16). Meaning UNKNOWN; do not use without image check.
- **Dabus** — the Lady's agents, referenced in the Doomguard trial (PDF p. 47 / printed 46) and Nilesia's
  dream ("she is without her usual dabus", PDF p. 101 / printed 100). No PST CRE implied.

## Places, people, factions

The "Factions at a Glance" sidebar (PDF p. 5–6 / printed 4–5) lists all 15 factions with factol, Sigil HQ,
home field, allies and enemies — a dense quick-reference (factol names below are cited from there unless a
speech confirms them). Chapter order is alphabetical by faction.

### DUSTMEN (the Dead) — READ (PDF p. 49–52 / printed 48–51)

- Factol: **Skall** — male **lich** (former human), 19th-level wizard, neutral evil; founder of the faction
  and its longest-reigning factol (PDF p. 51–52 / printed 50–51). Stats: not transcribed (image pass
  pending). Special (prose, PDF p. 52 / printed 51): frightful hue (flee in terror), chilling touch,
  animate dead by touch, and "coldfire" (flame of negative energy from the Negative Energy Plane);
  he keeps a **glabrezu tanar'ri as a familiar** (PDF p. 52 / printed 51). "No player character or party
  should attempt combat with Skall; those who do should not win" (PDF p. 52 / printed 51).
- Speech (PDF p. 49–50 / printed 48–49), first-person: "life" is a grand falsehood; all stages of existence
  are levels of death; members must forget passions ("Without passion, a body has no pain"); the goal is
  the **True Death**, which occurs on planes unknown to us; hope itself blocks the ideal state. He pities
  the Sensates (clinging to "life"), faults the Believers of the Source for wanting to "ascend in the
  wrong direction," calls petitioners stuck at a dead end, proxies unfortunate, and "the powers the worst
  of all" for encouraging the sham of life (PDF p. 49 / printed 48).
- In-world claims touching PST:
  - **Dead Truce**: "lesser walking dead" — vampires, liches, ghosts — recognize any Dustman as a fellow
    Dead and "do not harm us, according to the tenets of our Dead Truce" (PDF p. 50 / printed 49). A
    planar-truth claim directly relevant to Mortuary/undead encounters.
  - Dustmen HQ: **Mortuary (Hive Ward)** (Glance, PDF p. 6 / printed 5) — matches PST's Mortuary as the
    Dustmen base. CONFIRMS PST placement.
  - Skall spends more time at faction HQ **on the Negative Energy Plane** than in Sigil (PDF p. 52 /
    printed 51); home field: Negative Energy Plane (Glance).
  - Editor's note: Dustmen "seem interested in creating problems for the Godsmen in the **Hall of
    Speakers**" lately (PDF p. 51 / printed 50). NOTE: this book's Glance puts the Hall of Speakers as
    Sign of One HQ (Clerk's Ward) and Godsmen HQ as Great Foundry (Lower Ward) — the Hall of Speakers
    mention may be an in-world faction squabble or OCR slip; flag as ambiguous.
  - Faction politics (PDF p. 51 / printed 50): Dustmen admire Bleak Cabal and Doomguard; disdain
    Sensates, Godsmen, Signers (they value "the two great falsehoods of self and life"); Mercykillers
    unwelcome as allies because they "fail to acknowledge that they're already dead" and speed up death.
  - Glance allies/enemies (PDF p. 6 / printed 5): allies Bleak Cabal, Doomguard; enemies Society of
    Sensation, Sign of One.

### XAOSITECTS (Chaosmen) — READ (PDF p. 151–157 / printed 150–156)

- Factol: **Karan** — male **githzerai** planar, 9th-level fighter, chaotic neutral (stat block PDF p. 155 /
  printed 154; stats not transcribed). He "ain't the typical factol... he's not factol all the time — only
  when he wants to be"; he quits two or three times a day, and a "small hunch of other Xaositects" each
  claim to be factol and step in when he's tired of the job (PDF p. 155 / printed 154). He remembers
  nothing of his own background (Ed. note, PDF p. 155 / printed 154). Leads by example, "more active than
  any other factol," mercurial "as the winds of Limbo," magnetism he can turn to intimidation; has a
  short attention span — normal talk, then babble, then a speech "that sounds like it should be
  understandable, but isn't" (PDF p. 155–156 / printed 154–155). Has standard githzerai abilities
  including a *major creation* spell-like power (PDF p. 155 / printed 154).
- Speech (PDF p. 151 / printed 150), deliberately incoherent first-person pitch: "leaving a cutter alone
  to do his own thing. That's what we're about"; "Chaos is the only way... Become a myriad one"; lists
  every faction with contempt ("DUSTMAN, BLEAKER, Doomguard, sod... Gumer, Cipher, Harmonium").
- In-world claims touching PST:
  - HQ: **Hive (Hive Ward)** (Glance, PDF p. 6 / printed 5). The Hive Ward "in other words, its perfect
    for the Xaositects"; "A basher can always find a Xaositect in the Hive, whether he wants to or not"
    (PDF p. 156 / printed 155). Karan and the big bosses wander the area talking to people
    (PDF p. 156 / printed 155). Relevant to Fall-from-Grace (a Xaositect) and Hive encounters.
  - **Quake Lavender** — female half-elf planar, 9th-level **wild mage**, Xaositect factor; runs one of
    the Hive's main houses/taverns where Xaositects congregate; every few days she and her employees
    rearrange/repaint the walls, change the name, sometimes move the place (always "the same block");
    once/day she can throw a magical effect as a wand of wonder with no control (PDF p. 156–157 /
    printed 155–156). Stats/spell list: not transcribed (image pass pending). A ready-made chaotic
    Sigil location NPC.
  - Factol Sarin (Harmonium) "has more than once rejected the idea of burning down the Hive" — the
    Xaositects "rule here" in their district until the Hardheads figure out how to handle them
    (PDF p. 156 / printed 155).
  - Outsiders ("a Hardhead, an annoying Clueless, or just anybody the Chaosmen don't like at the time")
    "might pay the music for a trip to the Hive" (PDF p. 156 / printed 155) — i.e., the Hive is
    Xaositect territory where strangers are in danger.
  - Glance (PDF p. 6 / printed 5): home field Limbo; allies Doomguard, Bleakers; enemies Harmonium,
    Guvners. History: Xaositects appeared in Sigil ~150 years before this book, after the Great
    Upheaval, under their current name (PDF p. 153 / printed 152).

### MERCYKILLERS (Red Death) — READ (PDF p. 101–103 / printed 100–102)

- Factol: **Alisohn Nilesia** (OCR also "Aliisohn Nilesia" PDF p. 101; stat header garbled "NILBSIA") —
  female **tiefling** planar, 8th-level wizard, lawful evil, only **19 years old**; "quite mad and more
  than a little dangerous" (PDF p. 103 / printed 102). Stats: not transcribed (image pass pending).
  Born in the **Prison** she now commands, daughter of a thief who died in childbirth; grew up learning
  "the chapter and verse of every law in Sigil — as well as the Red Death's punishment for each
  infraction"; joined at 11, served as **Justice Dispenser** (wrote duties/orders for all Mercykillers);
  detractors got lethal assignments or exile to **Acheron**, where "a mysterious illness has struck many
  of the exiles" since she became factol (Ed. note) (PDF p. 103 / printed 102).
- Former factol: **Mallin** — "grown old and careless," his heart no longer burned with the righteous
  flame; the new factol had the Dustmen dispose of his body **on Athas** (Dark Sun) (speech, PDF p. 101
  / printed 100).
- Speech (PDF p. 101–102 / printed 100–101), first-person: doctrine — "Every crime must be punished
  according to the law. There is no such thing as 'extenuating circumstance' to negate or soften that
  punishment." The **Lady of Pain appears in her dreams** (never to anyone else in recorded history)
  and asks: "What would thou do, Factol Alisohn Nilesia, if I committed a crime?" Her dream-vision
  concludes a winged snake engulfing the Lady: "The Lady's time has come... She has come to me to die.
  And I cannot be more pleased than to bring one so deserving as the Lady to justice." This is rank
  heresy in-world — a major characterization beat (PDF p. 101–102 / printed 100–101).
- Ideology/organization (PDF p. 103 / printed 102): "Justice is everything... absolute and perfect, but
  it's got to be correctly applied"; punishing the guilty perfectly would cleanse the multiverse of
  evil. Founded ~600 years ago (during the Great Upheaval) by merging two factions: the **Sons of Mercy**
  (lawful good loophole-finders for the wrongfully accused) and the **Sodkillers** (lawful evil hired
  avengers). Charter = the **Eight Tenets of Justice**, incl. "I will not pass judgment on good or evil,
  only on law-abiding and law-breaking" and "I will never release a lawbreaker until his sentence has
  been carried out" (full tenets on PDF p. 103 / printed 102 — paraphrased here, not stats).
- In-world claims touching PST:
  - HQ: the **Prison (The Lady's Ward)** (Glance block, PDF p. 6 / printed 5 — column text is scrambled
    in the text layer; the Prison/Mercykiller pairing also matches Nilesia's birth there, PDF p. 103).
    Home field: Acheron (same Glance block). NOTE: PST's Mercykiller activity centers on the Prison and
    the Call_MK punishment system; this book's "Hardheads arrest, Guvners convict, Red Death punishes"
    triumvirate (PDF p. 103 / printed 102) matches PST's division of labor seen in the Mercykiller
    questlines. CONFIRMS the punishment-system framing.
  - Tenet VIII — "never release a lawbreaker until his sentence has been carried out" (PDF p. 103 /
    printed 102) — directly flavors any PST encounter where a Mercykiller prisoner must be escorted or
    a sentence enforced (e.g., Call_MK outcomes).
  - Doomguard sympathize with Mercykillers because long incarceration = entropy (PDF p. 103 / printed
    102). Regular run-ins with Signers, Sensates, Anarchists (PDF p. 103 / printed 102).
  - Nilesia's growing involvement with Duke Rowan Darkwood (Fated) makes her faction "inclined to look
    favorably on the Takers" (PDF p. 103 / printed 102).

### HARMONIUM (Hardheads) — partial (PDF p. 99–100 / printed 98–99, chapter tail only)

- Factol: **Sarin** (Glance, PDF p. 6 / printed 5). Speech opening NOT read; only the chapter's tail.
- From the tail (PDF p. 99–100 / printed 98–99):
  - Unofficial purge: a small group of Notaries and Measures (internal Harmonium cells) works to
    exterminate the Indeps — "they arrest folks just for being Indeps, then **prepare them for the
    Dustmen**" — not officially sanctioned by factol Sarin (PDF p. 99 / printed 98). (Hand-off of
    prisoners to the Dustmen/Mortuary is an in-world claim worth noting for PST.)
  - Sarin's troublemaker list: Doomguard and Bleakers near the top; the Doomguard "control the **Armory**
    — a big problem"; Sarin avoids direct confrontation because fighting them directly "promotes
    entropy"; he works around their authority instead (PDF p. 100 / printed 99).
  - Secret ("The DM's Dark"): a Harmonium conversion plan on **Arcadia** knocked the entire **third
    layer of Arcadia into Mechanus** (good/evil balance shifted to neutral); the Hardheads want it back
    and keep modrons from cementing it; also pushing to make the Outlands town of **Fortitude** slip
    into Arcadia at a gathering called the **Harmonious Ascension** (see adventure *Fires of Dis*, Ed.
    note) (PDF p. 100 / printed 99). Planar-truth claims; no direct PST tie-in but usable tripwire
    flavor (Outlands).

### BELIEVERS OF THE SOURCE (Godsmen) — READ (PDF p. 17–20 / printed 16–19)

- Factol: **Ambar Vergrove** (Glance spells it "Amhar Vergrove", PDF p. 5; stat header OCR "AIIIBAR
  VBRCReVB", PDF p. 20) — male **half-elf** planar, 19th-level ranger, neutral good (PDF p. 20 /
  printed 19). Stats: not transcribed (image pass pending). Epigraph calls him "not your typical
  factol" and notes he lives "in an iron palace" (PDF p. 17 / printed 16). He writes poems, songs and
  three volumes of philosophy that few Believers read through; his concerts "pack the house" (Ed. note,
  PDF p. 18 / printed 17). Backstory: born in **Fayde/Faerie** (a place "on the Outlands named Fayde
  to some, Faerie to others" — OCR garbled, PDF p. 20 / printed 19) to an elf mother, Galina, and an
  unknown half-human father; his consort Caye and mother were slain by warriors sent by her kin (the
  "Quybier" — OCR'd proper noun, flag UNKNOWN). A poet-judge's speech scene ends the fragment read
  (PDF p. 20 / printed 19).
- Speech (PDF p. 17 / printed 16), first-person: "We can all be gods... All beings are sacred, haloed
  by the divine." The multiverse is a **forge**: each life shapes the soul, evolving "from gnome to
  prime, to planar, to power — and then into the unknown sublime"; reincarnation turns the wheel;
  difficulties are "opportunities." Warning: "Sentient spirits can and do descend the great ladder of
  evolution, to be reborn as vmouilles or slugs" (OCR'd descent-forms, flag). "Evolve enough, and a
  body becomes a god."
- Faction history (PDF p. 18–19 / printed 17–18): first factol **Perrine**, a mingle-hurler and
  philosopher, pre-Upheaval; doctrine of "sequel observance" (attend to consequences of every action).
  **Augy of Faunel** — reincarnated a thousand times, remembering past lives — solidified the society
  as a faction and named it; as factol she snuck into the **chamber of bones beneath Sigil's Armory**
  to read "the rotting memories of berks in the dead-book," was caught by a trapped spirit of the
  **tanar'ri Fosnatu'u**, who took control of her mind; a friend, Roscoe, sent the tanar'ri back to its
  thigh-bone prison but "sent Augy on to begin Life No. 1,001." The **Doomguard** used the spy incident
  to ramp against the Godsmen (ascension vs. entropy). Later vogue: **Luce**'s "Music of the
  Multiverse" resonances; Godsmen abandoned the **Great Foundry** ("the factol's headquarters — Ed.")
  to cultivate the sensitivity; "Empyrean harmonies became the rage in Sigil."
- In-world claims touching PST:
  - HQ: **Great Foundry (Lower Ward)** (Glance, PDF p. 5 / printed 4) — matches PST's Godsmen base at
    the Great Foundry. CONFIRMS PST placement. Also "covert bloodshed raged between the City Barracks
    and the Great Foundry" (Hardheads vs. Godsmen, PDF p. 19 / printed 18).
  - **Dead-book** memories can be "read" from thigh-bones (Dustmen/Fated instrument); the Armory has a
    secret **chamber of bones** beneath it (PDF p. 19 / printed 18) — the Armory is also noted (Harmonium
    chapter) as Doomguard-controlled (PDF p. 100 / printed 99).
  - **Basdank** — female human/… Believers of the Source **factor** (OCR "human/D5/3e...", garbled),
    shapeshi[f]ter druid with a considerable following, attacks her own faction for ranking dogs/zebras
    below half-elves, tieflings and humans on the ladder (PDF p. 19 / printed 18). Internal-faction
    schism hook.
  - Glance (PDF p. 5 / printed 4): allies Athar, Doomguard (temporary); enemies Bleak Cabal, Dustmen.
    Home field: Ethereal demiplanes. Dustmen factor Komosahl Trevant mocks Ambar (PDF p. 18 / printed
    17); Dustmen "no friends of the Dead" tension echoed at PDF p. 19.

### BLEAK CABAL (Beakers, the Madmen) — READ (PDF p. 27, 30 / printed 26, 29)

- Factol: **Lhar** (signed "Factol Lhai", OCR variant; Glance "Lhar", PDF p. 5) — male **half-orc**
  planar, 8th-level fighter, chaotic neutral (stat block PDF p. 30 / printed 29). Stats: not transcribed
  (image pass pending). Born in the Hive "the worst part of Sigil" to a blind human father and an "OK"
  (grotesque-looking) mother, outcasts on their Prime; disdains magic items "fearing they can warp the
  user"; wield[s] a bastard sword... (+2 attack/damage) (PDF p. 30 / printed 29). Factol for "just over
  three years — ...considered quite long by my people"; only one other factol ever lasted longer, "and
  you've no doubt heard the stories of what happened to her" (speech, PDF p. 27 / printed 26).
- Speech (PDF p. 27 / printed 26), first-person: the multiverse makes no sense, but the Cabal is "saner
  than any of you" because we don't try to convert it into logic or anarchy; other factions' "rigid
  angers" and "lies and false values" drive their castoffs to the Cabal — "the core of mercy and
  despair." "'Truth' is always the enemy of delusion, and delusion is a self-administered hypnotic."
  Pities the Sensates ("a frivolous social club for shallow hedonists"). Offers to let the reader touch
  his mind: "most who try reading a Bleaker's thoughts fail." "Sanity is sorrow, despair... There's no
  faith, no hope, no trust... not the primes, not the petitioners... not the proxies and not even the
  powers have The Answer." But: "the world is merciless. And yet, that's the very reason why mercy is
  most needed, why we tend to the hungry and the homeless, the orphans and the mad." Inner meaning as
  "my salvation, my hope, my anchor"; "a madness of my own making."
- In-world claims touching PST:
  - HQ: **The Gatehouse (Hive Ward)** (Glance, PDF p. 5 / printed 4) — and PDF p. 30 confirms the
    Gatehouse as faction headquarters ("outside the faction headquarters he's highly respected by the
    homeless and hungry of the Hive") and describes the **"Mad Bleaker wing of the Gatehouse."** This
    CONFIRMS PST's placement of the Bleak Cabal at the Gatehouse asylum — the strongest placement
    confirmation in the book.
  - **Addle-pated** ("Addle") — male tiefling planar, 0-level NPC, Bleak Cabal, chaotic good; head (and
    only) cook at the **Cold Bowl** soup kitchen, "only a dozen blocks from the Gatehouse," in "the
    grimiest, most dispiriting part of the Hive"; years ago he stayed long in the Mad Bleaker wing of
    the Gatehouse and came out "giddy, manic"; helps at **Allesha's Pantry**, another Hive soup kitchen;
    returns to the Gatehouse weekly for sessions with "those who care for barmy Bleakers" (stat block +
    prose, PDF p. 30 / printed 29). Stats: not transcribed. Ready-made Gatehouse-adjacent NPCs.
  - Bleakers "live shorter lives than other faction members" (PDF p. 27 / printed 26).
  - Glance (PDF p. 5 / printed 4): home field Pandemonium; allies Doomguard, Dustmen, Revolutionary
    League; enemies Fraternity of Order, Harmonium, Mercykillers.

### SIGN OF ONE (Signers) — partial (PDF p. 121–122 / printed 120–121, speech opening)

- Factol: **Darius** (speech + caption, PDF p. 121–122 / printed 120–121; Glance OCR "Da~ius", PDF p.
  6). Stat block not read.
- Speech (PDF p. 121 / printed 120): framed as a talk to schoolchildren touring the **Hall of
  Speakers** — "I'm Factol Darius... This is where we make Sigil's laws" (the Speaker's Podium, named
  for the big wooden lectern). Doctrine: "Because I'm the center of the multiverse. Therefore, I can
  control everything in it" — and every Signer can too; demonstration via the needle-threading
  imagination exercise ("the mind is a powerful tool. The results it envisions frequently come to
  pass"). Caption page (PDF p. 122 / printed 121): "Factol Darius contemplates a [st]atue of **Aoskar**"
  (OCR "jure of Aoskar") — Aoskar named in the Hall of Speakers scene.
- In-world claims touching PST: HQ **Hall of Speakers (Clerk's Ward)** (Glance, PDF p. 6 / printed 5).
  NOTE tension: the Godsmen chapter and the Dustmen Ed. note also place Godsmen/Darkwood activity at the
  Hall of Speakers (PDF p. 19, 51, 18) — in this book the Hall of Speakers hosts faction council/speeches
  broadly, not only Signers. PST placement of the Hall of Speakers (Clerk's Ward) is consistent; the
  "we make Sigil's laws" claim is in-world. Statue "The Power of the One" — "a woman holding an entire
  world on her back" (PDF p. 121 / printed 120).

### SOCIETY OF SENSATION — partial (PDF p. 131–132 / printed 130–131, speech opening)

- Factol: **Darkflame Montgomery** (speech; OCR gives the name with garbled preceding initials "E M
  Darkflame Montgomery", PDF p. 131–132 / printed 130–131 — title/initial UNKNOWN). Stat block not read
  (a Sensate factotum stat appears at PDF p. 137, unread).
- Speech (PDF p. 131–132 / printed 130–131): first-person by researcher **Rathvold Rathson**, who meets
  the factol in "a small antechamber in the glorious complex known as the **Civic Festhall**" (PDF p.
  131 / printed 130). She sets recruitment terms — "my faction. That's my terms, cutter. Take 'em or
  leave!" — and he agrees; she makes him "the single most important thing in her life, even if only for
  the [course] of a conversation." Ed. note: the chapter is dedicated to Rathvold Rathson's memory — he
  "was found dead not long after turning over his findings," and several pages of his notes were stolen
  before incorporation (PDF p. 132 / printed 131).
- In-world claims touching PST: HQ **Civic Festhall** (PDF p. 131; Glance entry not fully read — the
  Sensate block's HQ line is cut off in the text layer at PDF p. 6). CONFIRMS the Civic Festhall as
  Sensate HQ, matching PST (and the Mebbeth-adjacent Festhall questlines). Bleak Cabal factol's speech
  mocks the Sensates as "a frivolous social club for shallow hedonists" (PDF p. 27 / printed 26); the
  Dustmen speech calls them "the most pathetic of creatures" clinging to "life" (PDF p. 49 / printed
  48). Glance (PDF p. 6 / printed 5): home field Arborea; allies Signers, occasionally Indeps and
  Guvners; enemies Doomguard; often Mercykillers, Dustmen.

### FREE LEAGUE (Indeps, no factol) — partial (PDF p. 79 / printed 78, opening scene)

- No factol (Glance, PDF p. 6 / printed 5: "Factol: None"; also PDF p. 5 / printed 4). Speech material
  not read past the opening.
- Opening (PDF p. 79 / printed 78): narrative scene — **Quadi**, a **bariaur** Indep, is cornered and
  beaten by three Harmonium patrolmen in an alley (razorvine on the wall; the Indep emblem "a dragon
  devouring itself" shaved into his coat). "Because you're an Indep, that's why... Your kind's got no
  business here in Sigil!" and "We're getting rid of you weaklings — all of you. We're tired of you
  letting every crus-hading berk and his brother into the Bazaar." Quadi charges. This dramatizes the
  Harmonium chapter's unofficial Indeps purge (PDF p. 99 / printed 98).
- In-world claims touching PST: HQ **Great Bazaar (Market Ward)**; home field Outlands; allies Fated
  (sometimes); enemies Harmonium (Glance, PDF p. 6 / printed 5). Relevant to Join_Anarchists/Free
  League-adjacent PST quests and Market Ward encounters.

### FRATERNITY OF ORDER (Guvners) — partial (PDF p. 69 / printed 68, speech opening)

- Factol: **Hasbkar** (Glance, PDF p. 6 / printed 5). Rest of chapter NOT read.
- Speech (PDF p. 69 / printed 68): a dry bureaucratic briefing in numbered sections — "Our Goal... we
  dedicate ourselves to law and knowledge. Laws are representations of [p]ower... Knowledge is [p]ower
  ... Conclusion: Knowledge of law, then, is the ultimate power." Taxonomy of law: **Rules** (minor,
  "man-made" laws — establishing a Rule means discovering a law that already exists; "all laws exist at
  all times"), **Laws** (laws of nature, "often considered laws the powers make" — immutable except by
  the powers, but magic can manipulate them once understood), and the **Great Axioms of the Multiverse**
  (utterly immutable, cannot be manipulated, only learned; "Every person, every power, every animal,
  every object, every place — they all fall subject to Axioms").
- In-world claims touching PST: HQ **City Court (The Lady's Ward)**; home field Mechanus; allies
  Mercykillers, Harmonium; enemies Xaositects, Revolutionary League (Glance, PDF p. 6 / printed 5).
  Portal/lore-keeper framing relevant to PST's portal lore and the Curst/Outlands tripwires.

### FATED (Takers) — not read except ranks tail (PDF p. 67 / printed 66)

- Factol: **Duke Rowan Darkwood** (Glance, PDF p. 5 / printed 4). Speech NOT read.
- From the chapter tail (PDF p. 67 / printed 66): Taker membership — "All beings — save those who're
  lawful good — are allowed to join"; initiation weekly at the **Rowan Academy of Training**, recruits
  culled from "the faction's exhaustive records of past applicants," mental (university-entrance-exam)
  then physical tests. Faction benefit: **plane knowledge** proficiency — knowing "what the gates to
  neighboring planes look like, how to find them, and when to use them," the plane's powers "where they
  are located," and determining direction "to find any portal or destination" (stat values not
  transcribed). HQ **Hall of Records (Clerk's Ward)**; home field Ysgard (Glance, PDF p. 5 / printed 4).
  Also: Nilesia's faction looks favorably on the Takers (PDF p. 103 / printed 102); Dustmen factor
  Trevant prefers "transcripts of Factol Darkwood's Fated blather at the Hall of Speakers" (PDF p. 18 /
  printed 17).

### ATHAR (the Lost) — partial (PDF p. 7–9 / printed 6–8, speech opening)

- Factol: **Terrance** (Glance, PDF p. 5 / printed 4: "Factol: Terrance"; speech self-identifies as
  "the factol of the Athar", PDF p. 7 / printed 6).
- Speech opening (PDF p. 7–9 / printed 6–8): first-person account of receiving a shaken young priest at
  the Shattered Temple; the factol's test of "the window in your case" — divine strength is really the
  supplicant's own ("That strength was yours, is yours"); references **Yen-Wang-Yeh** and the **Palace
  of Judgment**; the Athar's far-reaching surveillance ("we'd learned of his crisis in faith a while
  ago"). Doctrine from Glance (PDF p. 5 / printed 4): "The gods are frauds; the unknowable truth lies
  beyond the veil." HQ **Shattered Temple (Lower Ward)**; home field Astral; allies Believers of the
  Source. (Lower Ward HQ noted; not cross-checked against PST map here.)

### TRANSCENDENT ORDER (Ciphers) — partial (PDF p. 143–146 / printed 142–145)

- Factol: **Rhys** — speech opens PDF p. 143 / printed 142 ("I am myself and my circumstances...
  Understand yourself, and you'll be in touch with the multiverse"); Ed. note: her entire collected
  public writing is "only one short page" (PDF p. 144 / printed 143). Profile: tiefling, acts on
  intuition, "seems to have a sixth sense for danger"; "folks' memories of Rhys's previous evil
  tendencies give the factol a tough reputation to shake" — she migrated to true neutral as she
  understood the philosophy (PDF p. 146 / printed 145). Stat block header (PDF p. 145 / printed 144,
  OCR "15th-115th-level fighterlmage" — garbled): stats not transcribed.
- Glance (PDF p. 6 / printed 5): HQ **Great Gymnasium (Guildhall Ward)**; home field Elysium; allies
  "Most factions"; enemies Harmonium (suspicion). Factol selection: when a factol dies or leaves, "the
  first two levels of master... just decide. No meetings, no arguments, no lobbying" (PDF p. 150 /
  printed 149, end of chapter). The Order "exists in the now" and "concern[s] themselves with...
  themselves" (PDF p. 145 / printed 144).

### DOOMGUARD (Sinkers) — not read except chapter tail (PDF p. 47–48 / printed 46–47)

- Factol: **Pentar** (Glance, PDF p. 5 / printed 4). Speech NOT read.
- From the tail (PDF p. 47 / printed 46): joining trial involves the **dabus** (the Lady's faceless
  agents) trimming razorvine — applicants must protect razorvine on an overgrown Cage building for a
  full day against interference, "communication difficult and combat most likely fatal (especially if
  the Lady of Pain takes offense at a berk messing with her agents)"; passers get a Doomguard-forged
  sword. Faction abilities (values not transcribed): sword training bonus; an "entropic blow" against
  opposite-aligned foes; sensing the cause of destruction from debris. Also: Doomguard control the
  **Armory** in Sigil (PDF p. 100 / printed 99); they once rampaged against the Godsmen over the
  chamber-of-bones spying incident (PDF p. 19 / printed 18); they sympathize with Mercykiller
  incarceration-as-entropy (PDF p. 103 / printed 102). Glance: allies Bleak Cabal, Dustmen; enemies
  Fraternity of Order, Harmonium (PDF p. 5–6 / printed 4–5).

### REVOLUTIONARY LEAGUE (Anarchists, no factol) — NOT READ

- No factol (Glance, PDF p. 6 / printed 5: "Factol: None"); HQ "Mobile"; home field Carceri (same).
  Est. PDF ~111–120; a Revolutionary League factotum stat appears at PDF p. 117 (unread). Relevant to
  PST's Anarchist questline and the Carceri tripwire — flagged for a future pass.

### Introduction details (PDF p. 3–6 / printed 2–5)

- The book is framed as a banned underground tome: "banned — outlawed by the Guvners, confiscated by
  the Hardheads, and burned by the Red Death"; only the Anarchists and Indeps "sanctioned" it (PDF p. 3
  / printed 2). The anonymous editor hired **Shemeshka the Marauder, an arcanaloth spy** (named here —
  "it's with no little pleasure that I expose her name here"), who met him "in the Hive," then leaked
  the manuscript to the Mercykillers, whose "bloodhound has been ceremonially bound to my trail"; the
  editor fears "the leafless tree" and "the Wyrm" (PDF p. 3 / printed 2). Other underground tomes
  named: the Fated's *Secret History of Sigil*, the Sensates' *Kamahexotica* (OCR), the Signers'
  *Cyclopaedia* (OCR) (PDF p. 3 / printed 2).
- Faction hierarchy: namer → factotum → factor → factol; "two factions have no official leader: the
  Free League (Indeps) and the Revolutionary League (Anarchists)... the Clueless (Outsiders) have no
  faction either" (PDF p. 4–5 / printed 3–4). Keldor Fell is a Dustmen **factotum** in PST — the
  factotum rank is "full-time factioneers... soldiers and scholars, diplomats or enforcers, or even
  spies" (PDF p. 4 / printed 3).
- Great Upheaval ~630 years before this book: the Lady mandated only 15 factions (PDF p. 4 / printed
  3); details "recounted in the chapter on the Free League" (ibid.).

## Encounter tables and scenes

No encounter tables were found in the pages read. The book's mechanical content is: per-factol and
per-NPC stat blocks (values NOT transcribed — image pass pending), faction abilities described in prose
(Doomguard entropic blow PDF p. 47; Fated plane knowledge PDF p. 67; Harmonium *dictate* priest spell
PDF p. 99 — spell text present but values not transcribed), and the Eight Tenets of Justice (PDF p.
103 / printed 102). Full-color HQ maps are advertised on the back cover ("detailed, full-color maps",
PDF p. 170) — map pages not read.

Scene material (speech formats usable as encounter/scene seeds), pages only:

- Athar: the shaken priest's visit, the stuck window, the "Fhurling Bridge" (OCR) gargoyle (PDF p. 7–9
  / printed 6–8).
- Godsmen: Augy's possession by Fosnatu'u in the chamber of bones (PDF p. 19 / printed 18); Ambar's
  Outlands backstory and the judge's accusation scene (PDF p. 20 / printed 19).
- Bleak Cabal: the factol's offer to let the reader touch his mind (PDF p. 27 / printed 26).
- Fated: initiation tests at the Rowan Academy (PDF p. 67 / printed 66).
- Guvners: the numbered-lecture briefing (PDF p. 69 / printed 68).
- Free League: Quadi's arrest in the alley (PDF p. 79 / printed 78).
- Harmonium: the Arcadia third-layer secret and the Fortitude/Harmonious Ascension plot (PDF p. 100 /
  printed 99).
- Mercykillers: Nilesia's recurring dream of the Lady's death (PDF p. 101–102 / printed 100–101).
- Sign of One: schoolchildren tour of the Hall of Speakers, needle exercise (PDF p. 121–122 / printed
  120–121).
- Sensates: Rathvold Rathson's recruitment interview at the Civic Festhall (PDF p. 131–132 / printed
  130–131).
- Transcendent Order: Rhys's one-page collected wisdom (PDF p. 143–144 / printed 142–143).
- Xaositects: Karan's recruitment pitch (PDF p. 151 / printed 150); Quake Lavender's shifting tavern
  (PDF p. 156–157 / printed 155–156).
- Doomguard: the razorvine trial against the dabus (PDF p. 47 / printed 46).

## Ideas for the game (INFERRED)

All bullets INFERRED; page citations support the book content they draw on.

1. **Dead Truce → Mortuary/undead encounters.** Undead "do not harm us, according to the tenets of our
   Dead Truce" and recognize any Dustman as fellow Dead (PDF p. 50 / printed 49). A PST encounter could
   show a vampire/spectre sparing a Dustman NPC (e.g., Keldor Fell's contacts) while attacking others,
   or a dialogue option invoking the Truce. (Mortuary = Dustmen HQ confirmed, PDF p. 6 / printed 5.)
2. **Eight Tenets → Call_MK flavor.** "I will never release a lawbreaker until his sentence has been
   carried out" and "no... extenuating circumstance" (PDF p. 101, 103 / printed 100, 102) justify
   escort/execution/punishment encounters in the Mercykiller questline; the arrest→convict→punish
   triumvirate (PDF p. 103 / printed 102) mirrors what PST's Call_MK system shows.
3. **Bleak Cabal mercy → Gatehouse color.** Bleakers "tend to the hungry and the homeless, the orphans
   and the mad" (PDF p. 27 / printed 26); the Gatehouse has a "Mad Bleaker wing" and Bleakers staff its
   care (PDF p. 30 / printed 29). Addle-pated (cheerful tiefling ex-patient soup-kitchen cook, PDF p.
   30) is a ready Gatehouse-adjacent NPC for Hive/Lower Ward encounters and the Gatehouse asylum
   placement is confirmed (PDF p. 5, 30 / printed 4, 29).
4. **Xaositects rule the Hive.** "A basher can always find a Xaositect in the Hive, whether he wants to
   or not"; strangers "might pay the music for a trip to the Hive" (PDF p. 156 / printed 155). Flavor
   for Hive random encounters and Join_Charmen-adjacent quests; Karan's rotating factolship (PDF p. 155
   / printed 154) can color Fall-from-Grace dialogue.
5. **Quake Lavender's tavern** (PDF p. 156–157 / printed 155–156) — a Hive house whose walls, name and
   layout change every few days, run by a wild-mage factor — could be a recurring chaotic Hive location
   or a wild-magic encounter seed.
6. **Godsmen ladder → Foundry encounters and Join quests.** "Evolve enough, and a body becomes a god";
   failed spirits descend "to be reborn as vmouilles or slugs" (OCR; PDF p. 17 / printed 16). Reincarnation/
   test-of-lives doctrine (PDF p. 17, 19 / printed 16, 18) flavors Great Foundry dialogue (HQ confirmed,
   PDF p. 5 / printed 4) and the Godsmen joining quest's philosophy trials.
7. **Chamber of bones beneath the Armory** (PDF p. 19 / printed 18) — a secret Doomguard-controlled
   (PDF p. 100 / printed 99) Lower Ward dungeon seed: thigh-bones that hold "rotting memories" of the
   dead-book, guarded by a trapped tanar'ri spirit.
8. **Nilesia's heresy thread.** The Mercykillers' factol dreams the Lady of Pain will die by a winged
   snake (PDF p. 101–102 / printed 100–101), and exiled detractors are struck by "a mysterious illness"
   on Acheron (Ed. note, PDF p. 103 / printed 102) — usable as a faction-schism or Acheron tripwire
   hook; handle the Lady-heresy carefully in PST terms.
9. **Sign of One mind-over-matter → Clerk's Ward flavor.** The needle-threading lesson and "The Power
   of the One" statue in the Hall of Speakers (PDF p. 121–122 / printed 120–121) can flavor faction
   initiation mini-tasks or Clerk's Ward ambient dialogue; the schoolchildren-tour format is a scene
   template.
10. **Sensate recruitment terms.** "My terms, cutter. Take 'em or leave!" at the Civic Festhall anteroom
    (PDF p. 131–132 / printed 130–131) — the Festhall's total-presence recruitment style can flavor
    Mebbeth-adjacent and Festhall quest encounters (HQ confirmed, PDF p. 131 / printed 130).
11. **Harmonium's unofficial Indeps purge** — arrests "just for being Indeps," then handing them to the
    Dustmen (PDF p. 99 / printed 98; dramatized at PDF p. 79 / printed 78) — danger flavor for
    Market Ward/Great Bazaar encounters and any Free-League-sympathetic quest; also a reason Clueless
    PCs avoid the Bazaar.
12. **Guvner law taxonomy & Fated plane knowledge** (PDF p. 69 / printed 68; PDF p. 67 / printed 66) —
    Rules/Laws/Axioms lecture material for Guvner dialogue, and the plane-knowledge "gate-finding"
    proficiency supports portal-lore keepers around the Curst/Outlands tripwires.