# The Well of Worlds (`wells`)

**What the book IS:** an AD&D 2nd edition **PLANESCAPE accessory — a collection of nine
short adventures** ("Being a Collection of Adventures in which Player Characters of all
Levels may explore the Wonders of the Multiverse", title page PDF p. 3). TSR product 2604,
© 1994 TSR, designer **Colin McComb** (PDF p. 3). Every adventure is planar-travel driven:
portals, a gate-town sliding into the Abyss, the Mazes of Sigil, Baator, Carceri, the
Blood War, and PrimeMaterial gates. Not fiction, not a sourcebook — scenarios plus a
magic-items appendix and a poster map (Avernus color side; planar location key on the
reverse) (PDF p. 8 / printed 7).

| Status | in progress |
|---|---|
| Read up to | PDF p. 125. All nine chapter fact pages + DM-notes openings read in full; stat blocks for the whole book mapped by grep; ~35 pages read in full. NOT yet read: most mid-chapter body/encounter pages (Ch. II pp. 29-34, III pp. 36-37/40/43-45, IV pp. 50-52/56, V pp. 58-61/64/70-71, VI pp. 74-88, VII pp. 91-94/99-106, VIII pp. 108-113/115-116, IX pp. 118-121) and the appendix item descriptions proper (PDF pp. 126-130, tables only skimmed). |
| Printed page | PDF page minus 1 (N=1; verified: Ch. II opener PDF p. 25 / printed 24 per contents; Ch. III PDF p. 35 footer "34"; Ch. VII PDF p. 90 footer "89"; Ch. IX PDF p. 117 footer "116") |
| OCR quality | clean, incl. tables (spot-check `wells` pp. 127, 41, 45) |

## Contents with pages

From the Table of Contents (PDF p. 4 / printed 3) plus chapter openers located in the text.
Chapter page numbers are printed pages from the contents; PDF = printed + 1.

- Front matter: cover PDF p. 1, price/inside PDF p. 2, title/credits PDF p. 3, contents PDF p. 4 (printed 3).
- **An Introduction** — planar adventuring, adventure format, NPC stat shorthand, maps: PDF pp. 5-8 / printed 4-7.
- **Ch. I: To Baator and Back** — prime PCs step through a portal into Avernus (Baator), then on to Sigil; printed 8-23 (PDF pp. 9-24).
- **Ch. II: The Mazes** — a sword hunt through one of the Mazes of Sigil; printed 24-33 (PDF pp. 25-34).
- **Ch. III: Loveletter** — a baatezu hires the party to deliver a love letter to a tanar'ri (Abyss); printed 34-45 (PDF pp. 35-46).
- **Ch. IV: Blood Storm** — a Blood War chapter impinges on PCs; secret treaty meeting on a Prime city; printed 46-55 (PDF pp. 47-56).
- **Ch. V: Hard Time** — rescue a blood wrongfully imprisoned in **Carceri**; printed 56-71 (PDF pp. 57-72).
- **Ch. VI: Epona's Daughter** — rescue a captured nic'epona (planar steed) on the Prime; printed 72-87 (PDF pp. 73-88).
- **Ch. VII: Recruiters** — the gate-town **Plague-Mort** slides toward the Abyss; printed 88-105 (PDF pp. 89-106; opener PDF p. 89 is an art page, no OCR text).
- **Ch. VIII: The Hunt** — "the hunters become the hunted in the Beastlands" (synopsis); lodge reached via Outlands portal; printed 106-115 (PDF pp. 107-116).
- **Ch. IX: People Under the Falls** — secret Prime gate; slaad army preparing to invade the Upper Planes through a conduit in the River Oceanus; printed 116-123 (PDF pp. 117-124).
- **Appendix: Magic** — new magic items; printed 124+ (PDF p. 125+).

## Creatures

Stats: not transcribed (image pass pending). PST tags checked against
`research/creatures/planescape/cre_full.csv` and `research/creatures/allowed_creatures.md`
— all PARTIALLY VERIFIED. Beware: PST's "Cursed Erinyes" (RKCHSR2) is a *human* NPC on a
thug body, not the baatezu erinyes — name-overlap trap.

**Ch. I (Avernus):**
- Spinagon (least baatezu) — guard of the portal, p. 11/10 (text), stat block p. 16/15. Not in PST.
- Lemure (2, stranded on the Prime after a summoner abandoned them) — p. 14/13. **PST has LEMURE/LEMURE1 (sprite Lemure) — real match.**
- Hexla the Mad Witch (planar ♀ half-elf W7, Free League, from the Outlands; cave-dweller in Avernus) — p. 18/17. Humanoid NPC; PST-body candidate.
- Owlbear — p. 13/12 (mound lair). Not in PST, no sprite hook found.
- Green slime — p. 13/12. Not in PST; no allowed sprite.
- Giant bloodworm — river predator, 20 ft, blood drain; p. 21/20. Not in PST; no allowed sprite.
- Petitioners of Avernus (chose the plane by evil lives) — p. 10/9.

**Ch. II (Mazes of Sigil):**
- Harmonium warrior (5) — p. 31/30. **PST has Harmonium CREs (e.g. HBDYGRD) — real match.**
- Fated warrior (5) — p. 33/32. PST has Fated members; generic-warrior statline new.
- Mercykiller warrior (5) — p. 33/32. PST has Mercykillers; same note.
- NPCs: Vartus Timlin (vanished ex-leader of the "Expansionist" faction), his sword **Lightbringer** — p. 28/27; Kayle, Rendela — p. 33/32 (mercy).

**Ch. III (Abyss / love letter):**
- Kas'rarlin, a greater baatezu appearing as a **cornugon** (HD 10) — p. 38/37. **PST has CORNUGON (sprite Cornugon) — real match.**
- Erinyes (lesser baatezu) — p. 39/38. Not in PST (see name trap above).
- Barbazu (3) — p. 39/38. Not in PST.
- Modified elasmosaur — p. 41/40. Not in PST.
- Eyewing (4) — p. 41/40. Not in PST; **sprite hook: Beholder Small (MBES, "Gauth") or Beholder (MBEH) in allowed_creatures.md — reuse as eyewing is INFERRED.**
- Chasme (greater tanar'ri, giant fly with human head) — p. 42/41. Not in PST.
- Balor — p. 42/41 and p. 53/52. Not in PST; **sprite hook: Tanarri (MTAN, bg2ee 0x1100 — "Used by" lists Balor).**
- Molydeus (2, guardian tanar'ri, snake-and-dog heads) — p. 42/41. Not in PST.
- Succubus (Chiryn of the tower; Latana of Plague-Mort) — stat blocks p. 46/45, p. 98/97. **PST has Fall-from-Grace, a succubus (sprite Fall_From_Grace) — real match.**

**Ch. IV (Blood Storm, Prime city + Blood War):**
- Pit fiend "Gallus, a greater baatezu" — p. 53/52. Not in PST; **sprite hooks: Fiend Red (MTAN_RD, "Used by" Pit Fiend), Raver (MRAV), Slayer (MSLY) — all list Pit Fiend in allowed_creatures.md.**
- Balor — p. 53/52 (see above).
- **Marilith** "Riza, a true tanar'ri" (♀) — p. 53/52. Not in PST; **strong sprite hook: Marilith (MTAN bg2ee 0xE020/0xE090; MTA2 iwdee "Yxunomei").**
- Hamatula (lesser baatezu) — p. 55/54. Not in PST.
- Wight (20, then 15) — p. 54/53, p. 55/54. Not in PST CREs; **sprite hook: Wight Yellow (MWI3, iwdee 0xEC20, "Used by" Wight).**
- Ghast (20, then 15) — p. 54/53, p. 55/54. Not in PST; no obvious allowed sprite.

**Ch. V (Carceri):**
- Tanaaka (petitioner ♀ hill giant) — p. 63/62. Giant bodies in PST: UNKNOWN (check pst_bodies.csv).
- Krell, a yugoloth (**arcanaloth**, ♀) — p. 63/62. Not in PST.
- Giant petitioner (temple servitor type) — p. 65/64. See giant note.
- Villager (50) of **Straifling** (petitioner human/half-elf/elf F1/W1/T1) — p. 66/65. Humanoid; PST-body candidate.
- Zeracuk (petitioner dwarf O sage; knows the gate to Sigil in Crius's temple) — p. 69/68. Dwarf body in PST: UNKNOWN.
- Guard (planar ♀ human F4) — p. 67/66, p. 69/68. PST-body candidate.
- **Crius, a titan** ("Titan of Weight and Density", HD 30, unkillable by a party) — p. 72/71. Not in PST, no allowed sprite.
- Gehreleths (mentioned as threats facing Crius's guards) — p. 67/66. **PST has GEHERL/Ghrist (sprite Garolyth) — real match.**

**Ch. VI (Prime, Epona's Daughter):**
- **Nic'epona** (planar steed; Keltea p. 76/75, Myerai p. 85/84) — planar horse/centaur-type; book points to the Planescape Monstrous Supplement for the creature (p. 73/72). Not in PST.
- Troll — p. 80/79. Not in PST CREs; **sprite hook: Troll (MTRO, bg2ee/iwdee 0x7F00).**
- GNOME (100) — p. 80/79. Not in PST; PST gnome bodies: UNKNOWN.
- Kepahl (dual broad swords; NPC statline) — p. 86/85. Human NPC.
- MacDougal (keep owner, Prime) — p. 80/79 (mentioned). Human NPC.

**Ch. VII (Plague-Mort, gate-town to the Abyss):**
- Gaz the Hound (**tiefling** F/T 8/9, Fated, CE; gate toll-guard) — p. 95/94. **PST tiefling bodies exist (Annah cl_1_Annah; cl_4_Male_Tiefling; cl_4_Tiefling_Goat) — real body match.**
- Marquis Cambion (tanar'ri-heritage noble; "Marquis Fearson" named as working with his balor father to push Plague-Mort into the Abyss) — p. 96/95. Not in PST. (Cambion=Fearson link: INFERRED from same page.)
- Succubus Latana — p. 98/97 (see Ch. III).
- Haarsa, a lesser tanar'ri appearing as an **alu-fiend** — p. 98/97. Not in PST; tiefling-body candidate.
- Bar-lgura — p. 98/97. Not in PST.
- Bostrak (petitioner ♂ human P11, Xaositect apostate priest) — p. 98/97. Human NPC.
- Griffon (3), hippogriff (4), wyvern — Plague-Mort stable beasts — p. 96/95. Not in PST; no allowed sprites.
- Arch-Lector of Plague-Mort, "Hounds" of the city — p. 91/90, p. 96/95.

**Ch. VIII (The Hunt; Outlands lodge / Beastlands):**
- Jehnath (planar ♂ human F1, Fated student; the "prey") — p. 110/109. Human NPC.
- Harway (servant/steward who escorts the PCs) — p. 110/109. Human NPC.
- The Warden (**tiefling** ranger R12 NG, antlered, deer mask; protects Beastlands animals from sport hunters) — p. 114/113. Tiefling body match as above.
- HOUND (40) and LARGE HAWK (40) — hunt beasts with stat blocks, p. 114/113. Not in PST; no allowed sprites (Rabbit/Deer/Moose exist as small animals but are not hounds/hawks).

**Ch. IX (People Under the Falls):**
- **Slaadi**: green slaad (3, then 17) p. 122/121 & p. 123/122; blue slaad (30) p. 123/122; gray slaad p. 124/123. Ecology box p. 117/116: five varieties (red lowest, death highest), rank tattoos, reincarnation one rank lower for a year and a day; book says slaadi reside in Limbo. **Not in PST CREs; no slaad sprite in allowed_creatures.md — not portable as-is.**
- Spectre — p. 123/122. Not in PST; **possible sprite hook: Shadow Large (MSH2) per rule 3 (shadow can be another undead) — INFERRED.**

**Appendix:** magic items only, no creatures (PDF pp. 125-130; item descriptions not yet read).

## Places, people, factions

**Planar travel / portals — the book's core mechanic (emphasis):**
- Ch. I: a prime mage's hidden lab contains an etched circle that opens a **one-way extraplanar conduit to Baator** (the book meant a trap); the fiend **Ar'kle-mens** (red abishai) guards the return portal with spinagon guards; stepping back through lands the PCs in **the Bazaar in Sigil**, and his portal device crumbles to dust in Sigil because "his magic is not nearly powerful enough to stand against the Lady of Pain" (PDF pp. 11/10, 23-24/22-23).
- Ch. III: a **crystal planar-transit device** — "a lattice of light... sealed within a room of crystal. Nightmare landscapes rush by outside" (p. 38/37).
- Ch. VII: **gate-town slide mechanic** — when a town's prevailing attitude mirrors the neighboring plane's alignment exactly, "the town vanishes through the gate" and a new town is established around the gate; Mount Celestia takes its town with trumpets and aasimons, **Baator takes Ribcage** "with military precision" (p. 90/89). Plague-Mort is sliding into the **Abyss**.
- Ch. VIII: a guest-room **portal activated by tracing its arch with a deer-antler fragment**, leading to a family hunting lodge on the **Outlands** (p. 110/109).
- Ch. IX: a **secret gate opens on the Prime** (under/near a falls); slaadi plan to invade the Upper Planes through **a conduit established in the River Oceanus** (p. 117/116).
- Intro: the planes have no compass directions; travel is "straight ahead, backward, or to the right or left" (p. 8/7).

**Sigil ties (PST home base):** arrival at the Bazaar with fiends walking the streets alongside mortals, "centaurlike beings with the bodies of rams" (p. 24/23); the **Mazes of Sigil** as dungeon (Ch. II); a gate to Sigil hidden in Crius's Carceri temple (p. 69/68); Timlin vanished into the Mazes, faction "Expansionist" now defunct (p. 28/27).

**Tripwire-plane ties:**
- **Baator/Avernus**: Ch. I in full — starless red sky, random fireball bursts, petitioner screams, bloodworm river, baatezu bargains (pp. 10-11/9-10).
- **Carceri**: Ch. V — rescue quest, town of **Straifling**, "dreaded Colothys" and "Mountains of Trials" (chapter blurb p. 57/56), titan Crius, gehreleths and yugoloths as local threats (pp. 57-72/56-71).
- **Outlands**: Plague-Mort gate-town (Ch. VII); Hexla's home plane (p. 18/17); Ch. VIII lodge.
- **The Abyss**: Ch. III (succubus Chiryn's tower), Ch. VII (Plague-Mort's gate), Ch. IV (tanar'ri from the Abyss).
- **Limbo / River Oceanus**: Ch. IX slaad conduit (p. 117/116).
- **Beastlands**: Ch. VIII hunt setting (p. 107/106).
- **Prime Material**: Ch. I wizard's mound; Ch. IV city with a desecrated church + Abyssal-dedicated graveyard (Blood War "diomatic missions" on neutral ground, p. 49/48); Ch. VI MacDougal's keep; Ch. IX falls complex.

**Factions named:** Harmonium, Fated, Mercykillers (Ch. II, p. 25/24 & p. 31-33/30-32); Bleak Cabal, Fated, Doomguard, Society of Sensation, Xaositects (interests in Plague-Mort, p. 90/89); Free League (Hexla, p. 18/17); the vanished **Expansionists** (Timlin's faction, p. 28/27). Intro discusses factol-led party hooks (pp. 5-8/4-7).

**People (all from text):** Ar'kle-mens (red abishai portal-guard), Hexla, Cari (prime who vanished through the circle, p. 11/10), Kas'rarlin (cornugon-templed greater baatezu), Chiryn (succubus), Vartus Timlin + Lightbringer, Kayle, Rendela, Gallus (pit fiend), Riza (marilith), Crius (titan), Tanaaka, Krell, Zeracuk, Straifling folk, Keltea & Myerai (nic'epona), MacDougal, Kepahl, Gaz, Latana, Haarsa, Bostrak, the Marquis Cambion / Marquis Fearson, the Arch-Lector, Jehnath, Harway, the Warden.

## Encounter tables and scenes

- **Table 1: Magical Item Inventory** — appendix inventory table with XP/GP values, PDF p. 126 / printed 125. Not transcribed (values; image pass pending).
- **Table 2: Sickles and Scythes** — appendix weapon table (magic sickle/scythe entries), PDF p. 127 / printed 126. Not transcribed.
- No random-encounter tables found in the body (grep for "Table" hits only the TOC and the two appendix tables).
- Recurring scene shapes (summarized, no stat values): Ch. I portal chase — abishai pursue PCs across the Avernus plain to the escape portal (pp. 22-24/21-23); Ch. II Maze key-race — PCs vs Harmonium/Fated/Mercykiller teams for the sword and a portal out (p. 31/30 sequence); Ch. III courier run through planar transit to the Abyss (pp. 38-42/37-41); Ch. IV buried-dead awakening at the treaty site (wights/ghasts, pp. 54-55/53-54); Ch. V titan's temple dungeon with man-size door inserts (p. 66/65); Ch. VI keep rescue; Ch. VII town-slide investigation + gate tolls (p. 95/94); Ch. VIII reversed hunt (pp. 110-114/109-113); Ch. IX waterfall descent + slaad complex (pp. 122-124/121-123).

## Ideas for the game (INFERRED)

All INFERRED; pages cited.

- **Avernus portal chain as a tripwire hook**: the one-way prime lab portal (Ch. I) is a ready-made "cursed portal" for PST's prime side, and the chase-to-the-portal structure maps onto PST's Baator tripwire. PST already has **Red Abishai (ABISHAR/ABISHAR1, sprite Abishai_Red)** and **Lemure** — a portal-guarded-by-abishai encounter needs no new sprites (pp. 11, 14, 24 / 10, 13, 23).
- **Carceri content**: Ch. V's Straifling/Crius/Colothys material is directly usable for the Carceri tripwire; **gehreleth already exists in PST (GEHERL, sprite Garolyth)** (pp. 57-72 / 56-71, 66-67 / 65-66).
- **Outlands / gate-town slide**: Plague-Mort's alignment-slide mechanic (p. 90/89) could back an Outlands encounter: a town near an Abyssal gate going evil, Hound toll-guard (tiefling — PST tiefling bodies exist), cambion recruiters. Strong faction hook (Bleak Cabal, Doomguard, Fated, Sensates, Xaositects all named, p. 90/89).
- **Mazes of Sigil**: Ch. II's factional sword-race through a personal Maze is a clean Sigil-side encounter template; Harmonium/Fated/Mercykiller warrior statlines (pp. 31-33/30-32) align with factions PST already models.
- **Port hooks from allowed_creatures.md** (reuse must be logged per rule 5): Marilith Riza → Marilith sprites (MTAN/MTA2, "Yxunomei"); pit fiend Gallus → Fiend Red (MTAN_RD) / Raver (MRAV) / Slayer (MSLY); balor → Tanarri (MTAN 0x1100); wights → Wight Yellow (MWI3); trolls (Ch. VI) → Troll (MTRO); eyewings → Beholder Small (MBES, Gauth reuse, INFERRED); spectre → Shadow Large (MSH2, rule-3 reuse, INFERRED); succubi → PST's own Fall_From_Grace sprite (no port needed).
- **Not portable**: slaadi (no PST CRE, no allowed sprite), nic'epona, titan, yugoloths, erinyes, barbed devil, chasme, molydeus, hamatula, alu-fiend/barlgura/cambion (as tanar'ri types), spinagon, owlbear, griffon/hippogriff/wyvern, giant bloodworm. Tieflings, petitioners, and human NPCs are fine as new CREs on PST bodies (per project rules).
- **Appendix items**: plane-of-origin item lore (p. 125/124) may inform Sigil vendor stock, but PST ports no new items/spells — low priority.