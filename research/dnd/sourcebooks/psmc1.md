# Monstrous Compendium: Planescape Appendix I (`psmc1`)

| Status | in progress |
|---|---|
| Read up to | PDF p. 130 (complete — reading pass 1, 2026-12-16) |
| Printed page | PDF page minus 1 (VERIFIED: footers "33"/"64"/"92" on PDF p. 34/65/93; credits page PDF p. 2 carries printed "1") |
| OCR quality | #text-layer throughout; stat label/value runs are separated and reordered (see book_text_quality.md) — prose safe, stats need image verification |

Reading pass 1 extracted names, pages, prose one-liners and PST cross-references. Stat values,
terrain, frequency and organization are deliberately NOT cited here: this book's text layer
separates labels from values, so they wait for the image-verified pass (`book_text.py page psmc1 N
OUT.png`), after which they go into `creature_lore_database.json`. Progress 2026-12-16: Deva (p007, three-column
astral/monadic/movan table) and Solar (p011 prose + p012 table) transcribed → `psmc1-deva`,
`psmc1-solar`; Planetar table = p010 (rendered, unread).

Entry detection: `book_entries.py` found 68 FREQUENCY-label hits; some are false positives
(p003 intro term glossary, p051 githzerai continuation, one duplicate on p065) and several real
entries have garbled labels (nupperibo p027, incarnate p059, balor p097, solar p011). Names below
are confirmed from the book's running heads, overview sentences, and the "Monsters by plane"
section (PDF p. 129); entries marked ~ need one confirming page read.

## Contents with pages

Alphabetical, PDF pages (printed = PDF − 1). Family sections from the running heads.

- aasimon: Agathinon p006, Deva p007, Planetar p010, Solar p011, (lords section p013-016: "animal lords" confirmed p016; other lord names garbled ~)
- baatezu: Abishai p019, Amnizu p020, Barbazu p021, Cornugon p022, Erinyes p023, Gelugon p024, Hamatula p025, Lemure p026, Nupperibo p027, Pit fiend p029, Spinagon p030, Baku p031
- others: Bariaur p033, Bebilith p035, Bodak p037, Einheriar p039, Foo creature p041, Gehreleth family p043 (Gehreleth p043, Farastu p044, Kelubar p045, Shator p046), Githyanki p047, Githzerai p049, Grue (air/water, ildriss) p053, Hordling p055, Imp p057, Incarnate p059, Larva p063, Maelephant p065, Mediator p069
- mephits: intro p071, air p072, ? (heavy, rocky) p073, radiant? p074, water/ice p075, dust/salt p076, lightning/mineral p077, magma p078, mist/steam? p079, ? p080 (~ subtypes need confirming reads)
- night hag p081, Nightmare p083, Per p085, Shadow fiend p087, Slaad p089
- tanar'ri: intro p093-094, Alu-fiend p095, Babau p096, Balor p097, Bar-lgura p098, Chasme p100, Glabrezu p102, Hezrou p103, Manes p104, Molydeus p106, Nabassu p107, Nalfeshnee p108, Rutterkin p109, Succubus p110, Vrock p111, Marilith p112
- Tiefling p113, Vargouille p115, Yeth hound p117, (art/map plate p119-120)
- yugoloth: Arcanaloth p121, Dergholoth p122, Hydroloth p123, ? (scout yugoloth) p124, Piscoloth p126, Ultroloth p127, Yagnoloth p128
- back matter: "Monsters by plane" p129, back cover p130

## Creatures

One line per entry: name (normalized from OCR where noted), PDF page, one-line from the overview
paragraph (verbatim, trimmed; "..." = sentence continues). Stats: not transcribed (text layer
unsafe) — image pass pending. PST tags re-verified by the main session against
`research/creatures/planescape/cre_full.csv` and `allowed_creatures.md` on 2026-12-16
(PARTIALLY VERIFIED — re-check before use in specs): GEHERL/GEHERLX/GHRIST, GLABREZ/GLABREZX,
INCAR1, TPAINT, VARG exist as PST CREs; sprite rows Deva MASL/MASG, Planetar MPLN, Solar
MSOL/MSOG, Fiend Green (used-by Nabassu), Fiend Red and Slayer MSLY (used-by Pit Fiend), Imp
MIMP (used-by Imp/Quasit/Dust Mephit), Marilith MTAN/MTA2 and Salamander, Frost MSA2 exist in
the allowed list. The reading subagent also claimed "ANNAD" for Tiefling — NOT FOUND in any
index; dropped. Reuse directions ("sprite X ← creature Y") are INFERRED suggestions per
allowed_creatures.md rule 3, not facts.

- **Agathinon** — p006; "Agathinon, the aasimon warriors, only appear in their natural form on the Upper Planes... Elsewhere an agathinon assumes another form at will." Assumes the form of magical objects too.
- **Deva** — p007; "Devastatingly powerful warriors, they have the wherewithal... constantly, are champions of good." Astral devas attend to matters in the Lower Planes (p008). [allowed sprite: Deva MASL/MASG]
- **Planetar** — p010; "Planetars are powerful spirits that directly serve the powers of the Upper Planes... tall, commanding humanoids... smooth emerald skin, white feathered wings." Vorpal two-handed sword only their kind can wield. [allowed sprite: Planetar MPLN]
- **Solar** — p011; (running head p011 "AASIMON—SOLAR"; overview not cleanly extracted ~) [allowed sprite: Solar MSOL/MSOG]
- **Abishai** — p019; "Abishai are common to the first and second layers of Baator."
- **Amnizu** — p020; "The amnizu are gruesome and unseemly: short (4 feet..."
- **Barbazu** — p021; (overview garbled in extraction; running head p021 "baatezu, lesser - BARBAZU" confirms the entry)
- **Cornugon** — p022; "Cornugons are elite defense forces."
- **Erinyes** — p023; "Erinyes, most unusual of the baatezu, do not appear grue[sque]..."
- **Gelugon** — p024; "Gelugons are ferocious baatezu that live in frigid Caina." [allowed sprite: Salamander, Frost ← Gelugon]
- **Hamatula** — p025; "Hamatula are doubly unique among the baatezu because..."
- **Lemure** — p026; "The lowliest denizens of Baator, lernures [lemures] are..."
- **Nupperibo** — p027; (label garbled; running head p027 "baatezu, least - nupperibo"; prose p027 "they encounter in Baator, heedless of their own safety")
- **Pit fiend** — p029; "The most terrible baatezu, pit fiends are giant winged hum[anoids]..." [allowed sprites: Fiend Red/Raver/Slayer ← Pit Fiend]
- **Spinagon** — p030; (running head p030 "baatezu, least - spinagon"; prose mentions "forks or other nasty weapons")
- **Baku** — p031; (running head p031 "BAKU"; p032 "look like an elephant's, but the rear feet have leonine pads")
- **Bariaur** — p033; "Bariaur have uncanny senses of smell and hearing, and..."
- **Bebilith** — p035; "bebiliths are huge arachnids that roam the Abyss, preying on..."
- **Bodak** — p037; "Bodaks are humanoids with gray, pearly skin and hair[-less]..." (p038 "Bodaks wander the Abyss")
- **Einheriar** — p039; "...the term has come to refer to any humanoid spirits employed..." (celestial armies)
- **Foo creature (foo dogs)** — p041; "Foo creatures are powerful creatures that..." (p042 "Foo dogs lair in the Astral Plane, Ethereal...")
- **Gehreleth** — p043-044; sidebar "The Three Bodies of Evil by Carlvan" covers gehreleth society; "Gehreleths inhabit Carceri, part of the killing grounds..." (p044); three races follow. [PST roster: GEHERL / Ghrist]
- **Farastu** — p044; "Farastu gehreleths secrete a black, tarlike substance..." (p044 "nongehreleth they encounter. They often fight to the death" — they hunt non-gehreleth)
- **Kelubar** — p045; "Kelubar are slimy, ebon humanoids, shorter than farastu..." ("slime gehreleths", acidic)
- **Shator** — p046; "Shator are 6' tall, squat and broad... The greatest of the gehreleths, shators are the most intelligent and cunning..." (writers; p046 "Gehreleths are spawned from the decaying bodies of...")
- **Githyanki** — p047-048; (p047 "Astral or Prime Material"; p048 "companions to the githyanki... determined randomly using the table" — companion table ~)
- **Githzerai** — p049; "Githzerai are the monastic, chaotic neutral counterparts to the [githyanki]..." (p049 "as commonly encountered on the plane of Limbo"; p050 "obsessed with their...")
- **Grue (air/water, ildriss)** — p053; "The ildriss, or wind terror, is a grue from the Elemental Plane [of Air]..." (p054 "Outcasts on the Elemental Plane of Air, air grues...")
- **Hordling** — p055; "Hordlings are the uncounted hordes of the Gray Wastes." (random damage/defenses TABLES p055-056)
- **Imp** — p057; "Imps are diminutive evil creatures who roam the world and..." (p058 master-imp link) [allowed sprite: Imp ← Imp/Quasit/Dust/Fire Mephit]
- **Incarnate** — p059-060; (p060 "The touch of an incarnate drains 2 points of Constitution"; p061 "Justice: Lawful good; Mount Celestia (fewest in number...)") [PST roster: INCAR1-3]
- **Larva** — p063-064; (p063 "Among the odder treasures of Castle Neutomas is a..."; p064 "Larvae have no will of their own and simply lie in...")
- **Maelephant** — p065; "...pachyderm heads that have a viciously barbed trunk." (p066 "The frightening but fascinating maelephants guard the Lower [Planes]...")
- **Mediator** — p069; "Mediators are proxies of the powers of neutrality." (p070 creation cosmology)
- **Mephits** (family) — intro p071 "Mephits are nasty messengers created by powerful planar crea[tures]"; entries: air p072 ("Most maneuverable in flight of all mephits"), ? p073 ("These heavy, rocky mephits have stolid, humorless personali[ty]~"), radiant? p074 (~), water/ice p075 (head; "thin, finny humanoids... sea-green"), dust/salt p076 (head; "salted wound requires a save vs..."), lightning/mineral p077 (head; "black lightning; its hands and feet are oversized, bulbous"), magma p078 ("Magma mephits, or lava mephits, are the least intelligent of..."), mist/steam? p079 (head "Mist"; "Plane of Steam, the only known plane that has spawned two..."), ? p080 (~). Paraelemental pair list at p129: smoke, magma, ooze, ice, lightning, radiant, mineral, steam, dust, salt, ash.
- **Night hag** — p081; (running head p081 "NIGHT HAG"; overview not cleanly extracted ~)
- **Nightmare** — p083; "Nightmares, the evil steeds of the Lower Planes, serve as..." (p083 "lower-planar creature they encounter (and sometimes lower...")
- **Per** — p085; "Pers [Per] guard the portals of the Upper Planes." (p129 lists per on good-plane worlds)
- **Shadow fiend** — p087; "Shadow fiends have no known language, although it is..." (p088 "A rough sketch of a shadow fiend")
- **Slaad** — p089; "The slaadi are bipedal frog-like beings who dwell on the Outer [Planes]..." (p091 "The blue slaad, feeding on carrion, grows to self-sufficienc[y]")
- **Alu-fiend** — p095; (running head p095 "TANAR'RI, LESSER - alu-fiend"; p094 "In Sigil the streets teem with denizens of a thousand planes")
- **Babau** — p096; "Babaus are greater tanar'ri that roam the layers of the Abyss..."
- **Balor** (printed "halors" in OCR) — p097; "Greatest and most terrible of the true tanar'ri, the halors [balors]..." [allowed sprite: Tanar'ri MTAN ← Balor]
- **Bar-lgura** — p098; "The bar-lgura are hulking, brutish creatures that roam the..." (p099 mentions cambion offspring ~)
- **Chasme** — p100; "The chasme are abominable crosses between human and..." (p100 "Chasme wings have been used in brews to create potions of flying")
- **Glabrezu** (printed "Glahrezu" in OCR) — p102; "Glahrezu [Glabrezu] are the tanar'ri that typically respond to summon[ings]..." [PST roster: GLABREZ, GLABREZX]
- **Hezrou** — p103; "The hezrou, among the least powerful of the true tanar'ri, are..." (p103 "attacking all non-tanar'ri they encounter")
- **Manes** — p104; "Manes are the most pathetic beings on the lower layers of the..."
- **Molydeus** — p106; "The only guardian tanar'ri, the molydeus enforces the war..." (Blood War)
- **Nabassu** — p107; (running head p107 "TANAR'RI, greater - NABASSU"; p108 "nee [nabassu?] have the following spell-like powers" — actually nalfeshnee head p108; nabassu overview ~) [allowed sprite: Fiend, Green ← Nabassu]
- **Nalfeshnee** — p108; "...have the following spell-like powers: alter self, bind, call [lightning]..." (running head p108 "TANAR'RI, TRUE - nalfeshnee")
- **Rutterkin** — p109; "The rutterkin are pathetic, malformed tanar'ri." (p109 "by the tanar'ri, who had never before encountered beings...")
- **Succubus** — p110; "Beautiful and seductive, the succubi are the temptresses of..."
- **Vrock** — p111; "The vrock serve as elite fighting troops in the Blood War."
- **Marilith** (printed "wastrilith" in OCR) — p112; "...that even unintelligent creatures serve them." (running head p112 "TANAR'RI, greater - wastrilith [marilith]~") [allowed sprites: Marilith MTAN/MTA2]
- **Tiefling** — p113; "Tieflings are the offspring of the planes, as varied as the..." (p114 "even roasted insects, which most races find disturbing") [PST roster: TPAINT]
- **Vargouille** — p115; "These horrid creatures are products of the Lower Planes." (p116 "the bite damage is permanent, unless powerful magic...") [PST roster: VARG (Lesser Vargouille)]
- **Yeth hound** — p117-118; "...dark places." (p117 "the encounter with a pack of yeth hounds"; p118 "he withstands the baying for the rest of that encounter")
- **Arcanaloth** — p121; (running head p121 "yugoloth, greater - arcanaloth")
- **Dergholoth** — p122; "Dergholoths are native to the Gray Waste but inhabit Carceri..."
- **Hydroloth** — p123; "Hydroloths are elite fighting forces commonly used in yugo[loth]..."
- **? (scout yugoloth)** — p124-125; "are as plentiful as they are lowly and wretched" (p124); "creatures serve as scouts because they can travel the Lower [Planes]" (p125) — name needs a confirming read ~
- **Piscoloth** — p126; "Piscoloths are the sergeants and overseers of yugoloth merce[naries]..." (running head p126 "yugoloth, lesser - piscoloth")
- **Ultroloth** — p127; "Ultroloths are the strange, enigmatic rulers of the yugoloths." (gaze of fascination; gate one of each weaker yugoloth per day; p127 "No nonmagical attack affects an ultroloth")
- **Yagnoloth** — p128; "Yagnoloths are princes of sorts. Yugoloth territories are divided into regions..." (p128 "yagnoloths cannot gate additional yugoloths into a battle")

## Places, people, factions

- **Baator** — abishai on the first/second layers (p019); gelugons in frigid Caina (p024); lemures "lowliest denizens of Baator" (p026); nupperibo encountered in Baator (p027); pit fiends "most terrible baatezu" (p029).
- **The Abyss** — bebiliths (p035), bodaks wander it (p038), babaus roam its layers (p096).
- **The Blood War** — cornugons as baatezu elite defense (p022); vrock as tanar'ri elite troops (p111); molydeus "the only guardian tanar'ri... enforces the war" (p106); tanar'ri recruiting through Sigil (p094, p129).
- **Carceri** — gehreleth family "inhabit Carceri, part of the killing grounds" (p044); dergholoths native to the Gray Waste but inhabit Carceri (p122).
- **Sigil** — "In Sigil the streets teem with denizens of a thousand planes" (p094); "In Sigil, City of Doors, many seek the door to a better life" (p119, over the art/map plate).
- **The Gray Waste** — hordlings "uncounted hordes of the Gray Wastes" (p055); dergholoths native there (p122).
- **Astral/Ethereal** — foo dogs lair there (p042); githyanki "Astral or Prime Material" (p047); astral devas (p008).
- **Limbo** — githzerai "as commonly encountered on the plane of Limbo" (p049).
- **Mount Celestia / good planes** — incarnates "Justice: Lawful good; Mount Celestia (fewest in number)" (p061); per guard portals of the Upper Planes (p085); p129 good-plane list: aasimon, einheriar, incarnate (good), marut, mediator (translator), per, spirit of the air.
- **Yugoloth society** — territories divided into regions governed by yagnoloths (p128); mercenary companies with piscoloth sergeants (p126); ultroloth rulers (p127); "No lower-planar mercenary dares disobey an ultroloth" (p127).
- **People (in-world authors)** — "The Three Bodies of Evil by Carlvan" sidebar quoted through p043 for gehreleth society; an ad for "Gorad Drummerhaven" on p034.
- **Monsters by plane** (p129) — the book's own cross-reference: astral plane (astral dragon, astral dreadnought, astral wind, foo, githyanki, kodragon...), each elemental plane (aerial servant, djinni, efreeti, marid, dao, air/earth/fire/water elementals...), para/quasi-elemental mephit pairs, the Abyss, Acheron, Arborea?, Arcadia, Baator, Beastlands, Bytopia, Carceri, Elysium, Gehenna, Gray Waste, Limbo, Mechanus, Mount Celestia, Outlands and Sigil — plus "throughout good/neutral/evil-aligned planes" lists. (Plane-name spellings above are OCR-garbled in the text layer; read the page image before citing names.)

## Encounter tables and scenes

- **Hordling tables** — "TABLE - DAMAGE" (p055) and a defenses table (p056): hordlings roll for damage type and defenses. Values not transcribed (image pass, use the #rows block per rule 3).
- **Githyanki companions** — p048: companions "determined randomly using the table" (~).
- **XP note** — p003: "XP values in this book have been [scaled]..." (intro glossary).
- No random encounter tables in the book proper; p129 "Monsters by plane" is the book's own encounter-aid section.

## Ideas for the game (INFERRED)

1. **p129's "throughout neutral planes" list is a ready-made Sigil pool**: cranium rat, foo creature, imp, incarnate (any), mediator (any), mephit, quasit, spirit of the air, nabassu fledgling, succubus, yeth hound (p129). These are exactly the kind of creatures add_neutral Sigil areas could carry without breaking canon.
2. **Gehreleth–farastu is a built-in encounter pair**: farastu hunt "nongehreleth... fight to the death" (p044) and inhabit Carceri (p044) — a Carceri-flavored area (cf. the leave_alone Carceri areas in the stage-3 docs) could use this predator/prey dynamic. PST already has Gehreleth (GEHERL/Ghrist).
3. **Vargouille packs + yeth hounds** (p115-118) fit the Hive's dark squares and the Mortuary's crypts — both are low-challenge, atmosphere-first encounters matching the add/add_neutral verdicts there.
4. **Maelephants "guard the Lower [Planes]"** (p066) — guardian role for a threshold encounter (a door, a vault) in a leave_alone scene's periphery.
5. **Incarnates as agents of "Justice: Lawful good"** (p061) — thematically fits the Transcendent One's judgments and the Lady's mystery; PST already ships INCAR1-3, so this is a reuse hint, not a port.
6. **Mephit paraelemental families** (p071-080) are planar messengers/tricksters — cheap urban Sigil encounters (alleys, the Marketplace); the imp entry (p057) supports familiar-type companions for planar-tripwire areas.
7. **Yugoloth hierarchy as contract structure** (p121-128: ultroloth rulers, yagnoloth governors, piscoloth sergeants) — Curst/Carceri are leave_alone for now, but if a future encounter wants a fiend-broker, the book supplies rank-and-file without inventing lore.
8. **Hordling random tables** (p055-056) are a generation mechanic worth stealing for any chaotic-wastes-style encounter (Outlands gray waste edges), independent of the creature itself.