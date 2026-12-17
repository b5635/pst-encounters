# Monstrous Compendium: Planescape Appendix III (`psmc3`)

| Status | in progress |
|---|---|
| Read up to | PDF p. 130 (whole book touched): 30 unique pages read directly (35 read ops, budget met) — front matter pp. 1-6, 30 entry/appendix/index pages spot-read; remaining entry pages covered by cached digests + running heads + index. |
| Printed page | PDF page minus 1 (N=1 VERIFIED: footers "122"-"128" on PDF pp. 123-129) |
| OCR quality | #ocr: labels and values interleave out of order; the stylized Planescape T reads as "+"/"É" (FRÉQUENCY, BZAS+RA); body prose legible (see book_text_quality.md). É/→T normalized silently in names below; noted per-entry where it matters. |

Book: PLANESCAPE® MONSTROUS COMPENDIUM APPENDIX III (TSR 2635, ©1998), by Monte Cook. Subtitle (PDF p. 2): "Being a Guide to
previously Unknown Inner-Planar Creatures, both Malevolent and Benign, and Including selected Revised Entries from older
Sources." Back cover (PDF p130): "128 pages of monsters that lurk on the Inner Planes, the Astral Plane, and the Ethereal
Plane… an appendix of inner-planar creatures that're more like animals than monsters."

Front matter inspected (do not assume contents): p001 cover, p002 title/credits, pp. 3-5 "USE THIS BOOK" + stat-field
explanations + "Creatures of the Inner Planes" essay, p006 full-page art. **No contents list in the front matter.** The
index is in the BACK matter, PDF pp. 126-129 (printed 125-128); p130 is the back cover. The index covers the whole PS1/PS2/PS3
series; entries of this book are tagged "(PS3)", appendix creatures "(PS3, in Appendix)".

## Contents with pages

Alphabetical; PDF pages (printed = PDF − 1). Main entries located by running heads + digest pages + index; Appendix from
the index's "(PS3, in Appendix)" tags.

Front matter / essays:
- Using This Book (stat fields; FREQUENCY odds: "Very rare" 4%, "rare" 11%, "uncommon" 20%, "common" 65%) — PDF p003
- "Creatures of the Inner Planes" essay (what an elemental is; free-willed inner-planar societies) — PDF pp. 5-6
- Ecology of the Inner Planes (Earth section from PDF p008) — PDF pp. 7-14

Creature / sect entries (index-confirmed names):
- Animental — PDF p015
- Archomental (Ben-hadar, Chan, Cryonax, Imix, Ogremoch, Olhydra, Sunnis, Yan-C-Bin, Zaaman Rul) — PDF pp. 17-22 (evil 17-20, good 21-22)
- Belker — PDF p023
- Bzastra — PDF p025
- Chososion — PDF p027
- Darklight — PDF p029
- Devète — PDF p031 (index prints "devète"; running head garbled "DEVE十E")
- Devourer — PDF p033
- Dharum suhn — PDF p035
- Egarus — PDF p037
- Entrope — PDF p039
- Facet — PDF p041
- Fire bat — PDF p043
- Frost salamander — PDF p045
- Fundamental — PDF p047
- Garmorm — PDF p049
- Homunculus, elemental — PDF p051
- Immoth — PDF p053
- Khargra — PDF p055
- Klyndes — PDF p057
- Magran — PDF p059
- Menglis — PDF p061
- Nathri — PDF p063
- Ooze sprite — PDF p065
- Opposition (sect) — PDF p067
- Paraelemental — PDF p069
- Ice paraelemental — PDF pp. 71-72 (feature spread inside the Paraelemental entry; index folds it under "paraelemental (PS3)")
- Phirblas — PDF p073
- Primal (sect) — PDF p075
- Psurlon — PDF p077
- Quasielemental, negative — PDF pp. 79-82
- Quasielemental, positive — PDF pp. 83-86
- Rast — PDF p087
- Ravid — PDF p089
- Ruvoka — PDF p091
- Salamander, lesser — PDF pp. 93-94 (resolved: one two-column entry covers BOTH variants, heads "NOBLE"/"LESSER")
- Salamander, noble — PDF pp. 93-94 (same entry)
- Scile — PDF p095
- Shad — PDF p097
- Shocker — PDF p099
- Sislan — PDF p101
- Suisseen — PDF p103
- Terithran — PDF p105
- Thoqqua — PDF p107
- Trilloch — PDF p109
- Tsnng — PDF p111
- Ungulosin — PDF p113
- Vacuous — PDF p115
- Wavefire — PDF p117
- Xag-ya / Xeg-yi — PDF pp. 119-120 (resolved: ONE combined entry for both creatures; head garbled "YA/XEG-YI"; index lists them separately)
- Xill — PDF pp. 121-122 (p122 still Xill prose: High Clan, Deep Ethereal hatchery rumor)

Appendix essay ("inner-planar creatures that're more like animals than monsters") — PDF pp. 123-125 (printed 122-124;
opens on p123 with "Not everything is a monster."). Organized plane-by-plane (Earth, Ice, Air, Fire, Water,
Smoke, Ash, Dust, Lightning, Mineral, Radiance, Salt, Steam, Vacuum, Positive/Negative Energy, Astral, Ethereal); prose
only, NO stat blocks. PS3 creatures treated here (index "(PS3, in Appendix)"): blazon, descriat, fabere, faribma,
frostmite, gelterfish, giggag, harriat, hlach, javoose, khirth, mrebb, rabbiun, saasin, scape, sloggosh, sootbeast,
tabbitbug, tosh, ulish, varisoh, verd, waiveras, windblown. Also mentioned though not PS3-original: denzelian (MC14),
astral streaker (IC), astral whales (Ast), tweens (MC14), plus unnamed mercury beast (Mineral) and calden (Steam insects).

Back matter: INDEX — PDF pp. 126-129 (printed 125-128); back cover p130.

## Creatures

Name, page, one-line use. Details go in `creature_lore_database.json`.
One-liners: for spot-read entries, quoted from the entry page prose/vignette; for the rest, the cached digest overview
(verbatim, trimmed — many are mid-sentence fragments because the digest grabbed the first text line near the entry name;
kept verbatim per citation rules, do not "fix" them).
Stats: not transcribed (image pass pending) for every entry.
PST tags: grepped `research/creatures/planescape/cre_full.csv` (1094 CREs) — **zero matches for any psmc3 name**; no
`[PST roster: …]` tags. Sprite matches from `research/creatures/allowed_creatures.md` only (PARTIALLY VERIFIED).

- **Animental** — PDF p015; one-line: "In general, an animental fights in the same manner as the actual beast it represents. In almost every way, however, it's slightly superior to its prime-material counterpart." (elementally-infused animals; Inner Planes; "Common (animals), rare (monsters)"; some animental humanoids "rounded up by dao slavers"). Stats: not transcribed (image pass pending).
- **Archomental** — PDF pp. 17-22; one-line: entry is a per-prince stat-block series opening with Imix ("ARCHOMENTAL (EVIL)… IMIX, Plane of Fire, Unique", PDF p017); prose: "…one of the Paraelementals), there are those elemental beings" (digest fragment, p017) and "…mentals that somehow grew in power and stature." (p021). The Elemental Princes of Good or Evil: Ben-hadar, Chan, Cryonax, Imix, Ogremoch, Olhydra, Sunnis, Yan-C-Bin, Zaaman Rul — index p126; Cryonax also named on p071 (ice paraelemental servants). `[allowed sprite: Golem Ice MGIC ← Cryonax; Elemental Earth MEAE ← Sunnis; Water Weird MWWE ← Olhydra; Elemental Fire MFIE ← Zaaman Rul]` PARTIALLY VERIFIED (allowed_creatures.md rows 77, 57, 128, 61). Stats: not transcribed (image pass pending).
- **Belker** — PDF p023; one-line: "…cause my form looks a bit fiendish and I have large black" (first-person quote; digest fragment). Stats: not transcribed (image pass pending).
- **Bzastra** — PDF p025; one-line: "…tra have formed a complex society of clever, free-thinking" (digest fragment; name OCR'd "BZAS+RA", T normalized). Stats: not transcribed (image pass pending).
- **Chososion** — PDF p027; one-line: "…turbed, the beast is likely to react with violence." (digest fragment). Stats: not transcribed (image pass pending).
- **Darklight** — PDF p029; one-line: "Struck only by +1 weapons, invisibility," (digest grabbed a stat line; fragment). Stats: not transcribed (image pass pending).
- **Devète** — PDF p031; one-line: "…your own being is lost to the artifice of time (although, truly," (digest fragment; time-themed). Stats: not transcribed (image pass pending).
- **Devourer** — PDF p033; one-line: "What's more, the creature can capture a berk's entire life essence – truly a fate far worse than death." (Ethereal or Astral; Very rare; Solitary; skeletal horror — a trapped spirit appears "within the rib cage of the skeletal horror" and "can't be restored by a raise dead spell"). Stats: not transcribed (image pass pending).
- **Dharum suhn** — PDF p035; one-line: stat-block header fields only — "Elemental Plane of Earth; Uncommon; Clan; diet none; Neutral (lawful); Huge; spellcasters" (numeric stats not transcribed). Stats: not transcribed (image pass pending).
- **Egarus** — PDF p037; one-line: "…locals'd given it the name 'egarus' (chant is, the word's a" (digest fragment; planar-slang name origin). Stats: not transcribed (image pass pending).
- **Entrope** — PDF p039; one-line: "…'bubbles' of foreign elements are introduced into alien" (digest fragment). Stats: not transcribed (image pass pending).
- **Facet** — PDF p041; one-line: "War is imminent on the Inner Planes, but most folks don't" (digest; opening line). Stats: not transcribed (image pass pending).
- **Fire bat** — PDF p043; one-line: "…method of reproduction (see 'Ecology,' below), fire bats have" (digest fragment). Stats: not transcribed (image pass pending).
- **Frost salamander** — PDF p045; one-line: "Its long, icy-blue serpentine body sports six powerful clawed limbs, a long tail, and a reptilian head." (Paraplane of Ice; Rare; Solitary; "An intense cold encircles a frost salamander, more intense even than that produced by an ice paraelemental"; also: "they're smart enough to be angered – and insulted – at being called salamanders"). `[allowed sprite: Salamander Frost MSA2 ← Frost Salamander]` PARTIALLY VERIFIED (allowed_creatures.md row 110). Stats transcribed 2026-12-16 (image-verified, PDF p045) → creature_lore_database.json `psmc3-frost-salamander`.
- **Fundamental** — PDF p047; one-line: "…immunity to one element (that is, it doesn't serve as armor)." (digest fragment; positive/negative-energy being). Stats: not transcribed (image pass pending).
- **Garmorm** — PDF p049; one-line: "The garmorm communicates only through its song." (digest; complete sentence). Stats: not transcribed (image pass pending).
- **Homunculus, elemental** — PDF p051; one-line: "…immunity to one element (that is, it doesn't serve as armor)." (digest fragment). Stats: not transcribed (image pass pending).
- **Immoth** — PDF p053; one-line: "Immoths speak their own language and some speak planar common as well." (Paraplane of Ice; Rare; Solitary; giant with icy talons and a whiplike tail "coated with a virulent contact poison… a partially frozen brown syrup" with a multistage affliction). Stats: not transcribed (image pass pending).
- **Khargra** — PDF p055; one-line: "The khargra's 1-foot-wide mouth is filled with tiny" (digest fragment). Stats: not transcribed (image pass pending).
- **Klyndes** — PDF p057; one-line: "Shadow form, immune to heat, needs" (digest fragment). Stats: not transcribed (image pass pending).
- **Magran** — PDF p059; one-line: "…feet of it falls into a trancelike state." (digest fragment). Stats: not transcribed (image pass pending).
- **Menglis** — PDF p061; one-line: "The menglis has the ability to separate an object into its" (digest fragment; separates objects into components). Stats: not transcribed (image pass pending).
- **Nathri** — PDF p063; one-line: "Color, sound, movement. Touch, feel, see. The ether is all" (opens the prose — how Nathri perceive; Ethereal Plane; Uncommon; Clan; Chaotic neutral; small humanoids, poison attack per stat block). Back cover p130's "Things that eat color, leaving a victim fully transparent" may refer to them (~ unconfirmed which creature the blurb names). Stats: not transcribed (image pass pending).
- **Ooze sprite** — PDF p065; one-line: "…age only according to their enchantment (a +1 weapon in-" (digest fragment; name OCR'd "⊕⊕ZE SPRI+E"). Stats: not transcribed (image pass pending).
- **Paraelemental** — PDF p069; one-line: "The four kinds of paraelementals are" (digest fragment; general entry, Ice/Magma/Ooze/Smoke). Stats: not transcribed (image pass pending).
- **Ice paraelemental** — PDF pp. 71-72; one-line: "From the plane of absolute cold, this tall, humanoid creature is utterly – dangerously – frigid. Its body is translucent white, made of icy crystals covered in patches of frost." ("A good many ice paraelementals have turned from their neutrality to serve the evil lord Cryonax, one of the Princes of Elemental Evil"; drains warmth from fire rather than consuming it). Stats: not transcribed (image pass pending).
- **Phirblas** — PDF p073; one-line: "…words appear very quickly in the air above the phirblas, and" (digest fragment). Stats: not transcribed (image pass pending).
- **Psurlon** — PDF p077; one-line: "…of the githyanki's foes are actually the psurlons." (digest fragment). Stats: not transcribed (image pass pending).
- **Quasielemental, negative** — PDF pp. 79-82; one-line: "…ble to how they mix to form the Paraelemental Planes." (digest fragment). Stats: not transcribed (image pass pending).
- **Quasielemental, positive** — PDF pp. 83-86; one-line: "…ones that come from Lightning, Mineral, Radiance, and" (digest fragment). Stats: not transcribed (image pass pending).
- **Rast** — PDF p087; one-line: stat-block header fields only — "Quasiplane of Ash; Uncommon; Pack (1d6+1); carnivorous; Neutral" + SPECIAL ATTACKS "Paralyzation, blood drain"; entry opens with a vignette ("Uidin moved closer to the giant cinder… a black swarm of creatures flew around…") — flying swarm beasts of Ash. NAME-OVERLAP WARNING: allowed_creatures.md "Dancing Sword MDSW" row lists "Ras" in Used by; no evidence links BG2EE's "Ras" to this Ash swarm — do NOT tag (UNRESOLVED overlap). Stats: not transcribed (image pass pending).
- **Ravid** — PDF p089; one-line: "The ravid is a creature native to the Positive Energy Plane." (digest; complete sentence). Stats: not transcribed (image pass pending).
- **Ruvoka** — PDF p091; one-line: "Ruvoka are druids as well as warriors, though they're not limited by any druidic strictures." (Inner Planes; Very rare; Solitary (tribal); Neutral; elemental weapons "enchanted and imbued with elemental energy", e.g. kaltori tridents forged on the plane of Fire; running head OCR'd "RUVKOVA", index name "ruvoka" governs). Stats: not transcribed (image pass pending).
- **Salamander, lesser** — PDF pp. 93-94; one-line: "Lesser salamanders are immune to fire-based attacks, and sleep, hold, and charm spells." (RESOLVED: one two-column entry covers lesser AND noble on the same spread, heads "LESSER"/"NOBLE"; lesser = Plane of Fire, Uncommon, Solitary, "use iron weapons… forged entirely of red-hot iron"; "usually encountered in huge numbers, often led by a normal salamander"). Stats: not transcribed (image pass pending).
- **Salamander, noble** — PDF pp. 93-94; one-line: same entry as lesser (noble column: Plane of Fire, Very rare, Tribe). `[allowed sprite: Salamander Fire MSAL ← Salamander Noble]` PARTIALLY VERIFIED (allowed_creatures.md row 109 lists "Salamander Noble" in Used by). Stats: not transcribed (image pass pending).
- **Scile** — PDF p095; one-line: "Struck only by +1 or better weapons," (digest grabbed a stat line). Stats: not transcribed (image pass pending).
- **Shad** — PDF p097; one-line: stat-block header fields only — "Elemental Plane of Earth; Rare; Tribal; Neutral; small-medium humanoids" + SPECIAL DEFENSES "Contortion, save bonus, immunities" (digest fragment: "…surprisingly intelligent."). NOT the MM shadow — index lists "shad (PS3)" and "shadow (MM)" separately. Stats: not transcribed (image pass pending).
- **Shocker** — PDF p099; one-line: "Shockers come in two distinct varieties." (digest; complete sentence). Stats: not transcribed (image pass pending).
- **Sislan** — PDF p101; one-line: "…was soon out of sight." (digest fragment, useless — page read optional). Stats: not transcribed (image pass pending).
- **Suisseen** — PDF p103; one-line: "Water within water; element within, element without." (vignette opener; Elemental Plane of Water; Common; organization None; Neutral (neutral evil); large membrane-bearer with a drowning attack, per stat block header). Stats: not transcribed (image pass pending).
- **Terithran** — PDF p105; one-line: "When the magic is strong enough to be felt even in the Deep" (digest fragment; Deep = Ethereal?). Stats: not transcribed (image pass pending).
- **Thoqqua** — PDF p107; one-line: "Chant has it that the thoqqua – also known as a rockworm" (digest fragment). Stats: not transcribed (image pass pending).
- **Trilloch** — PDF p109; one-line: "…starving people, they asked, 'What has transpired, to bring" (digest fragment). Stats: not transcribed (image pass pending).
- **Tsnng** — PDF p111; one-line: "…battle, once a fight breaks out it's easy to see that there are" (digest fragment). Stats: not transcribed (image pass pending).
- **Ungulosin** — PDF p113; one-line: "…ural creatures of the sea – that is, it forms a body by con-" (digest fragment; back cover p130: "Spirits that form bodies by forcing hundreds of smaller animals to act as one" — likely the Ungulosin). Stats: not transcribed (image pass pending).
- **Vacuous** — PDF p115; one-line: "…Planes are full of leaks." (digest fragment). Stats: not transcribed (image pass pending).
- **Wavefire** — PDF p117; one-line: "Struck only by +1 or better weapons," (digest grabbed a stat line; "Wavefires can be struck only by weapons of +1 or" — running-head body text p118). Stats: not transcribed (image pass pending).
- **Xag-ya / Xeg-yi** — PDF pp. 119-120; one-line: "The two creatures are similar and yet opposite in appearance and nature – so much so that it makes a body wonder if their geneses didn't have something in common." (RESOLVED: ONE combined entry for both, Energy Planes; Uncommon; Solitary; "both are spherical beings with multiple tendrils of energy writhing about them, almost like the tentacles of an octopus"; xag-ya "appears silvery…"). Stats: not transcribed (image pass pending).
- **Xill** — PDF pp. 121-122; one-line: "Yes, I'm sure you have, the xill interrupted." (dialogue digest line; entry covers High Clan xill of the Deep Ethereal — dark rumor of "a vast hatchery/nursery where human slaves are bred and grown like cattle to serve as hosts for xill eggs"; "The High Clans rarely leave the Ethereal, but… many High Clan xill trade goods and information"). Stats: not transcribed (image pass pending).

### Appendix creatures (PDF pp. 123-125 / printed 122-124) — prose essay, no stat blocks, no stats to transcribe

Two-column layout (p123: left col = intro + EARTÍ + IcE; right col = FIRE + WateR + MaGMA + Ooze start). Intro: "Not
everything is a monster. This is true anywhere a body goes. Even the Inner Planes are home to beasts that some folks'd
just call 'animals' – inoffensive, nonaggressive creatures without much intelligence" (PDF p123).

One line each: plane, short description from the essay (quoted where vivid). "PS3-app" = index tag "(PS3, in Appendix)".

- **Waiveras** (PS3-app, Fire) — PDF p123; "a multilegged black lizard that feeds only on tiny insects and the eggs of fire snakes"; quite common.
- **Scape** (PS3-app, Fire) — PDF p123; "a hairless rodent known for its ability to teleport itself at will"; eats carrion "well-cooked by the environment".
- **Giggag** (PS3-app, Earth) — PDF p123; "hardy, thick-bodied insects that feed on carrion and refuse".
- **Faribma** (PS3-app, Earth) — PDF p123; "tunneling, blue-skinned worms, sometimes up to 5 feet in length, that feed on nothing but rich soil".
- **Tosh** (PS3-app, Earth) — PDF p123; "tiny burrowing animal… armor-plated… prey upon giggag and other small creatures, building nests among the boulders and stalagmites".
- **Frostmite** (PS3-app) — PDF p123; "a particularly common parasite"; infests planewalkers who enter the lair of a yeti "or some other similar beast".
- **Saasin** (PS3-app, Air) — PDF p123; "long, snakelike creatures with many pairs of wings. These docile creatures feed on nothing at all, sustained merely by motion."
- **Windblown** (PS3-app, Air) — PDF p123; "odd beasts that look like wide leaves or pieces of paper tossed about by the wind. Fact is, they're actually colonies of fungi blown around by breezes"; survive by being "tossed up against other living creatures"; effect on a victim: "a bit of dry chafing and itching or a very slight rash… considered a simple nuisance rather than a threat."
- **Gelterfish** (PS3-app, Magma paraplane) — PDF p123; "a thick-skinned, black fish that's seemingly immune to heat. It slowly 'swims' through the magma of the paraplane, though what it breathes or eats no one knows."
- **Blazon** (PS3-app, Magma paraplane) — PDF p123; "an animate burning rock about 6 inches across that avoids all beings larger than it. Efreet and intelligent fire elementals keep blazon as pets and even sentries, as they can be trained to keen like alarms when intruders approach an area."
- **Sootbeast** (PS3-app, Smoke paraplane) — PDF p124; "10 feet long, its shaggy black hair thick with soot, and its grimy, toothless mouth continually belches out smoke… as blind as they are stupid".
- **Khirth** (PS3-app, Dust) — PDF p124; "small brown bats"; larval worms feed on dust mephit secretions, "spin cocoons and later emerge in their batlike forms".
- **Tabbitbug** (PS3-app, Dust) — PDF p124; "a 2-foot-long centipede-like beast that constantly builds and re-builds complex sand-castle homes".
- **Verd** (PS3-app, Dust) — PDF p124; "a roundish, red-furred rodent that rolls itself into a ball as protection from whipping sandstorms… immune to the quasiplane's endless decay and disintegration".
- **Descriat** (PS3-app, Ash) — PDF p124; "a mammalian creature that a few primes have likened to something called a platypus. It feeds upon cinders and soot and radiates a type of powerful, elemental heat" (touch burns; damage value not transcribed).
- **Ulish** (PS3-app, Ash) — PDF p124; "a scaly, piscine animal known for its curiosity… follows newcomers to Ash… surrounds and befuddle[s] a group of planewalkers… makes a poor meal".
- **Mrebb** (PS3-app, Lightning) — PDF p124; "Orblike beings… 5- to 10-foot-diameter spheres… never struck by the quasiplane's lightning bolts… their tendrils reach out and grab anything that comes close, hurling it into the lightning".
- **? (unnamed mercury beast)** (Mineral) — PDF p124; "a bizarre beast made of mercury flows through the tiny cracks and crevices… supposedly avoids all other life, though, so it's difficult to prove its existence". Not in index; not given a name in text.
- **Varisoh** (PS3-app, Radiance) — PDF pp. 124-125; "Brilliant, multicolored, eyeless birds… roost in a place simply called the Refuge of Color… the only naturally occurring solid 'ground' on Radiance… ruled by a godlike king and queen, but their names and nature remain a mystery".
- **Hlach** (PS3-app, Salt) — PDF p125; "a leechlike parasite… nearly transparent… attach themselves to the denizens… (especially the facets and salt quasielementals) and drain nutrients and energy".
- **Sloggosh** (PS3-app, Salt) — PDF p125; "Rime-encrusted mammals… wade in herds… gigantic animals feed on salt, as well as tiny fish… from the Elemental Plane of Water… 'a moose with no antlers and a particularly wide mouth'".
- **Fabere** (PS3-app, Steam) — PDF p125; "float like gigantic balloons… gentle beasts feed on steam and use it to propel themselves, filling and expelling it from their hollow bodies".
- **Javoose** (PS3-app, Steam) — PDF p125; "spindly, octopoidal creatures that also float… flailing their numerous arms almost comically… eat only tiny creatures like the calden – 6-inch-long flying insects".
- **Harriat** (PS3-app, Astral) — PDF p125; "looks much like a human brain with a single pseudopod emerging from its base. The harriat feeds on stray thoughts and never bothers other living creatures, though it's often finicky as to the sort of thoughts it eats".
- Vacuum / Positive / Negative Energy planes: "Virtually nothing that could be considered a normal 'animal' lives on the Quasielemental Plane of Vacuum"; "neither of these planes really has an environment suited to the proliferation of life" (PDF p125).
- Not PS3-original, mentioned in the essay: **denzelian** (MC14; PDF p123; "rock-eater", stone-like amorphous mass "at least 10 feet across", devours rock ~a foot per week, avoids metals; mine owners hire planewalkers to fetch one to dig tunnels), **astral streaker** (IC; PDF p125; message bird "often captured… (especially githyanki)"), **astral whales** (Ast; PDF p125), **tweens** (MC14; PDF p125; "amorphous energy beasts that do little but mimic the actions of other[s]").
- Ooze paraplane (PDF pp. 123-124): "teems with worms and insects. Near the border with the [Elemental] plane of Water, a few unlucky fish try to swim in the swampy mud. However, some eels and poisonous rays can actually endanger the lives of travelers and natives alike." — creatures unnamed in text.
- **Rabbiun** (PS3-app) — ~ PENDING: not found in pages read; likely in the unread remainder of PDF p125 (Ethereal-section tail) or a caption. Only unresolved index-tagged appendix creature.

## Places, people, factions

Sects / factions:
- **Opposition (sect)** — PDF p067 (index p128 "Opposition (sect) (PS3)"); digest p067: "Strength comes from adversity."
- **Primal (sect)** — PDF p075 (index p128 "Primal (sect) (PS3)"); sidebar "THE PRIMALS" PDF p076; digest p075: "loremasters are said to be ancient by any race's reckoning".

People / powers:
- Archomental princes (Elemental Princes of Good or Evil): Ben-hadar, Chan, Cryonax, Imix, Ogremoch, Olhydra, Sunnis, Yan-C-Bin, Zaaman Rul — index PDF p126; entry PDF pp. 17-22 (opens with Imix, p017). Cryonax named again p071 (ice paraelementals serve him); Imix stat-block p017 (numbers not transcribed).
- Dao slavers (round up animental humanoids) — PDF p015.
- Efreet and intelligent fire elementals (keep blazon as pets/sentries) — PDF p123.
- Githyanki (psurlons are their foes, PDF p077; capture astral streakers as message birds, PDF p125).
- Yeti-like beasts (frostmite hosts) — PDF p123.
- "Godlike king and queen" of the Refuge of Color, Radiance — "their names and nature remain a mystery, if they exist at all" — PDF pp. 124-125.
- Xill High Clans (Deep Ethereal; human slave-hatchery rumor) — PDF p122.
- Author: Monte Cook; editors Ray Vallese, Michele Carter — PDF p002.

Places:
- Planes: Inner Planes; Paraelemental (Ice, Magma, Ooze, Smoke), Quasielemental (Ash, Dust, Lightning, Mineral, Radiance, Salt, Steam, Vacuum), Positive/Negative Energy Planes — PDF p003; Positive Energy Plane (Ravid) PDF p089; Energy Planes (Xag-ya/Xeg-yi) PDF p119; "the Deep" / Deep Ethereal (Terithran p105; Xill p122); Ethereal Plane (Nathri p063); Astral Plane (Devourer p033, Harriat p125).
- The Refuge of Color — only naturally occurring solid "ground" on Radiance — PDF pp. 124-125.
- Mechanus, Mount Celestia, the Abyss — PDF p003 ("from Mechanus to Limbo", "shining cities of Mount Celestia", "fetid swamps of the Abyss").
- Ecology rule of the book: "Creatures of one element hate creatures of all other elements." — PDF p007.
- "Egarus" as planar-slang name — PDF p037; sidebar: egarus lives in a vacuum — "Nothing lives in a vacuum (well, the egarus, the vacu-…)" — PDF p007.

## Encounter tables and scenes

No encounter tables or random-generation tables found in any page read (35 of 130 pages spot-read; entry pages not all
opened — a full-text sweep of the ~70 unread entry pages is NOT done, so this is "none found", not "none exist").

- Front matter is prose — the psmc2 worker's random-encounter tables are NOT here (PDF p005 is the "Creatures of the
  Inner Planes" essay). VERIFIED by reading pp. 1-6.
- Closest thing to encounter guidance: the FREQUENCY odds scale, PDF p003 — "Very rare" = 4% chance, "rare" = 11%,
  "uncommon" = 20%, "common" = 65% (encountering the creature on its home plane).
- Each main entry opens with a short italic vignette/scene (e.g. rast "Uidin moved closer to the giant cinder…", PDF
  p087; frost salamander "Enough of what the frost salamander isn't…", PDF p045; suisseen "Water within water…", PDF
  p103; xill dialogue, PDF p121) — usable as ready-made scene hooks.
- Humor sidebar, PDF p123: "YOU MEAN YOU DON'T KILL EVERYTHING? A CLUELESS WARRIOR looking for morsels to eat…" (text
  partly garbled in OCR: "¿IDDFSDFD B∪+ HEYRE S").
- No #rows table blocks observed outside duplicated prose in the index/appendix pages read.

## Ideas for the game (INFERRED)

All INFERRED; book facts cited. PST-side feasibility (sprites/bodies) must be checked against allowed_creatures.md and
pst_bodies.csv before any of these become port specs.

1. **Animentals as "elemental-infused PST animals"** (PDF p015) — the entry's template ("fights in the same manner as
   the actual beast it represents… slightly superior to its prime-material counterpart") maps directly onto PST's own
   creature roster: e.g. an animental rat/dog/klornuth in the Hive or Lower Ward forges, built on PST bodies. The
   "rounded up by dao slavers" line (p015) suggests a slaver-tripwire to the Elemental Plane of Earth.
2. **Devourer as Ethereal/Astral tripwire** (PDF p033) — a skeletal horror that traps spirits "within the rib cage"
   beyond raise dead is a natural Ethereal-Plane encounter and pairs with PST's death-magic mechanics (saving throw
   versus death magic in the book matches PST's save system).
3. **Nathri + Ethereal color-eating** (PDF p063; back cover p130 "Things that eat color, leaving a victim fully
   transparent") — visual-horror set piece for an Ethereal crossing; the clan structure (Uncommon, Clan) supports a
   hunting-party encounter rather than a solo monster.
4. **Xill High Clans as Deep Ethereal menace** (PDF pp. 121-122) — the human slave-hatchery rumor is a dark plot tripwire;
   "many High Clan xill trade goods and information" allows a parley encounter. No xill sprite is in the allowed list,
   so this would be a PST-body/recolor build or rumor-only. INFERRED.
5. **Cold chain: Cryonax cult → ice paraelementals → frost salamanders** (PDF pp. 45, 71) — p071 says ice
   paraelementals serve Cryonax; frost salamanders are its Ice-paraplane predators. Sprite hooks exist for the bottom
   two links (Salamander Frost MSA2; Golem Ice MGIC ← Cryonax) — a Mortuary-crypt or Lower Ward "cold spot" encounter
   chain is the most port-ready thread in this book (PARTIALLY VERIFIED sprites).
6. **Fire chain: salamander lesser/noble + fire bats + blazon** (PDF pp. 43, 93, 123) — Foundry/Ruined-Foundry-flavor
   encounters; Salamander Fire MSAL ← "Salamander Noble" is an allowed sprite (row 109). Blazon as "animate burning rock
   … trained to keen like alarms" (p123) is a ready-made trap/alarm creature for a Curst or derelict-foundry hook. INFERRED.
7. **Rast swarms of Ash** (PDF p087) — paralyzing blood-draining flying swarms suit the Lower Ward ash-haze or a
   tripwire to the Quasiplane of Ash; check swarm feasibility on PST bodies before planning (swarm mechanics unknown).
   Do not confuse with BG2EE's "Ras" (name overlap, unresolved).
8. **Vacuum/leak hazards: vacuous + egarus** (PDF pp. 115, 007) — "Planes are full of leaks" (p115 digest) and the
   p007 sidebar ("Nothing lives in a vacuum (well, the egarus…)") support Sigil ward-house portal-leak encounters:
   a breach that vents a room toward Vacuum, with egarus as the only thing that follows. INFERRED.
9. **Psurlons as Clerk's Ward paranoia** (PDF p077, "of the githyanki's foes are actually the psurlons") — mind-affecting
   infiltrators fit Clerk's Ward conspiracy encounters and an Outlands tripwire. INFERRED.
10. **Sect flavor: Opposition ("Strength comes from adversity", p067) and Primal/loremasters (p075)** — light
    encounter flavor for Sigil (Clerk's Ward arguers; a Primal veneration of the Inner Planes as the source of all,
    usable around the Foundry's creator-god mythos or a Curst archive cult). INFERRED.
11. **Appendix critters as Sigil ambient life** (PDF pp. 123-125) — windblown (rash-causing fungus colonies, p123),
    harriat ("feeds on stray thoughts… finicky as to the sort of thoughts it eats", p125 — a comic encounter that could
    feed on a dead character's lingering thoughts near the Mortuary), blazon alarms (p123): cheap "animals, not monsters"
    beats per the appendix's own framing ("Not everything is a monster", p123). INFERRED.
12. **Ecology rule as encounter design constraint** (PDF p007) — "Creatures of one element hate creatures of all other
    elements" gives a cheap, lore-safe rule for mixed-element encounters in Sigil's planar crossroads (e.g., fire bats
    vs. frost salamanders fighting on sight wherever a Hive wardhouse leaks both elements). INFERRED.