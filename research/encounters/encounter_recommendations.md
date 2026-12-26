# Encounter recommendations

| Status | done |
|---|---|
| Stage | 11 |
| Built from | stages 3, 4, 9, 10 |
| Done when | the owner can pick from it without opening the JSON |

This document is self-contained: everything needed to pick is here. The machine-readable records
(live in [encounter_candidates.json](encounter_candidates.json)) add only the exact placement
fields, which are null for all 26 until the search-map position check runs (Q55). Every entry is
`decision: proposed` — picking is the owner's at G2a. XP values are real: PST creatures from
`cre_full.csv`, ported creatures from the family xp ranges (`iwdee/bg2ee_families.csv`).

## Best ideas first

The eight below are my ranked shortlist — chosen for story value, low conflict risk, and proof
value (what each one teaches the build). Full records for all 26 are in the By-region table.

**1. ENC-AR1402-01 — Crypt custodian (AR1402, Weeping Stone Catacombs, verdict `add`).**
3 Skeleton Fiends (proposed port, IWD family 0XEB20, rep BON8005, 1300-4000 xp each) + 1 skeleton
priest on PST's HARGRI body (0xF03B, 1200 xp). The crypt was sealed for a reason; the seal is new.
A miniboss that lets the crypt's own spike traps fight too. Risk: the three detectable trap regions
stay detectable (Table A). Why first: the verdict-`add` crypts are the cleanest new ground in the
game, and this is the skeleton port's proof (mm pp315-317).

**2. ENC-AR0206-01 — The wrong body (AR0206, Open Tomb, verdict `add_neutral`).**
2 zombies (PST DN_ZOMM1, 65 xp each = 130 XP total). A body logged as interred is not in its
niche. Rare one-shot; can become a talk scene with the mourners instead of a fight. Risk: the
three Trigger Point regions and the container (2 items) stay protected (Table B). Why: the
Mortuary is the story's strongest undead ground (Dead Truce, factol p.50) and this needs zero
ports — pure PST bodies.

**3. ENC-AR1301-01 — Rubikon stray rotation (AR1301-AR1364, verdict `add_neutral`, 64 empty rooms).**
1 stray per room from a rotation of 2-3 — a lost modron (PST body 0xF02D) or a stray cat — most
rooms silent (PLAN ground rule 8). The maze is a machine; occasionally a part goes missing. Risk:
Q47 (which rooms the cube quest paths through) and Q48 (MODMDO's meaning) open before placement;
the four special rooms stay out. Why: 64 empty rooms are the largest untouched space in the game,
and modron lore is ready-made (Planes-of-Law hierarchy; Nordom absent from the book).

**4. ENC-AR0606-01 — Cellar below the Brothel (AR0606, verdict `add_neutral`).**
3 shadows (PST SHADOW, 0xF039, 420 xp each = 1260 XP) at night only. The cellar lights go out;
the mod's Shadows group (group 8) is already night-gated, so the pattern exists. Risk: 13 Trigger
Point regions, the container and 12 items stay protected (Table B). Why: shadows are PST's own
body, the night gate is proven, and the Brothel cellar is classic PST darkness.

**5. ENC-AR0705-01 — The silo (AR0705, Curst, verdict `add_neutral`).**
3 Curst large thugs (PST CRSTTHG, body 0xF054, 300 xp each = 900 XP) guarding a stash; a frightened
witness can talk instead of fight. Curst is murder-dense — the Curst_Murder ladder (15 murders
slides the town) is the area's own logic (area_states, VERIFIED). Risk: the Pentragram region stays
protected (Table B). Why: the silo is empty (0 actors) and the town's murder economy makes a
guarded stash feel native.

**6. ENC-AR0306B-01 — Nest in the walls (AR0306B, verdict `add`).**
4 cranium rats (PST RAT2, 65 xp each) + 1 wererat leader (WERERAT, 270 xp) = 530 XP. Smokeable
without a fight. Risk: the two containers stay untouched (Table A — verify contents first). Why:
a verdict-`add` room, PST bodies only, zero ports, and the Hive's vermin ecology is already
established (AR1600's seven wererat teams).

**7. ENC-AR3013D-01 — Bookshelf room, the stray (AR3013D, verdict `add`).**
1 greatcat panther (proposed port, BG2 family 0X7F0A, rep CATJAG01, 0-420 xp) that followed a
portal into the foundry. Feed it and it leaves. Risk: the five containers per bookshelf room stay
(Table A); the unique bodies (Guenhwyvar/Faldorn/Fell Cats) stay behind (owner queue). Why: it is
the smallest possible port proof in a verdict-`add` loot room, and cats in Sigil are a book-native
sight (mm Cat, Great).

**8. ENC-AR0513-01 — The forge test (AR0513, verdict `add`).**
1 Godsman smith (PST body 0xF01F) apologising for his experiment + 1 animated plate — the mod's
existing XQPLAB (hedge-wizard group, same 0XE240 sprite family). The object is lost, not hostile;
it can be redirected instead of destroyed. Risk: the single container stays (Table A); NOTE the
owner dropped the Foundry golem group 2026-12-18 — this uses animated plate (already in the mod),
not golems. Why: it puts the Godsmen's foundry (Factol's Manifesto) to work with zero new ports.

## By region

| Region | Id | Area | Title | Type | XP |
|---|---|---|---|---|---|
| Catacombs and Nations | ENC-AR1402-01 | AR1402 | Crypt custodian | miniboss | 1200 (sum of cre_full.csv xp x count) + 3xiwdee:BON8005 at 1300-4000 xp/CRE (family range) |
| Catacombs and Nations | ENC-AR1403-01 | AR1403 | Spike-trap gallery | static | 4xiwdee:LSKARMMS at 0-4000 xp/CRE (family range) |
| Catacombs and Nations | ENC-AR1405-01 | AR1405 | The sealed crypt | static | 5xiwdee:KTSKT1 at 65-50000 xp/CRE (family range) |
| Catacombs and Nations | ENC-AR1700-01 | AR1700 | Ghoul envoy | neutral | 175 (sum of cre_full.csv xp x count) |
| Clerk's Ward and mazes | ENC-AR0603-01 | AR0603 | Sensorium vision | neutral | UNKNOWN (no creatures) |
| Clerk's Ward and mazes | ENC-AR0606-01 | AR0606 | Cellar below the Brothel | static | 1260 (sum of cre_full.csv xp x count) |
| Clerk's Ward and mazes | ENC-AR0600-01 | AR0600 | Mercykiller walk | patrol | 6120 (sum of cre_full.csv xp x count) |
| Curst and Carceri | ENC-AR0705-01 | AR0705 | The silo | ambush | 900 (sum of cre_full.csv xp x count) |
| Curst and Carceri | ENC-AR0903-01 | AR0903 | The stranded traveller | neutral | 1x new CRE on pst_body:0xF00A (UNKNOWN; baseline: PST CREs on the same body, set at port time) |
| Hive | ENC-AR0306B-01 | AR0306B | Nest in the walls | territorial | 530 (sum of cre_full.csv xp x count) |
| Hive | ENC-AR0306C-01 | AR0306C | The chaos squat | faction | 3x new CRE on pst_body:0xF006 (UNKNOWN; baseline: PST CREs on the same body, set at port time); 1x new CRE on pst_body:0xF05C (UNKNOWN; baseline: PST CREs on the same body, set at port time) |
| Hive | ENC-AR0300-01 | AR0300 | Marketplace flash-fight | ambush | 105 (sum of cre_full.csv xp x count) |
| Lower Ward | ENC-AR0513-01 | AR0513 | The forge test | rare | 1x new CRE on pst_body:0xF01F (UNKNOWN; baseline: PST CREs on the same body, set at port time); 1x pst_encounters:XQPLAB (XP already defined by the mod's existing port; not re-derived here) |
| Lower Ward | ENC-AR3013A-01 | AR3013A | Bookshelf room - hidden compartment | territorial | 70 (sum of cre_full.csv xp x count) |
| Lower Ward | ENC-AR3013B-01 | AR3013B | Bookshelf room - the nest | territorial | 325 (sum of cre_full.csv xp x count) |
| Lower Ward | ENC-AR3013C-01 | AR3013C | Bookshelf room - the ledger | neutral | UNKNOWN (no creatures) |
| Lower Ward | ENC-AR3013D-01 | AR3013D | Bookshelf room - the stray | rare | 1xbg2ee:CATJAG01 at 0-420 xp/CRE (family range) |
| Lower Ward | ENC-AR0504-01 | AR0504 | Bounty board | neutral | UNKNOWN (no creatures) |
| Mortuary and Mausoleum | ENC-AR0206-01 | AR0206 | The wrong body | rare | 130 (sum of cre_full.csv xp x count) |
| Rubikon | ENC-AR1301-01 | AR1301 | Rubikon stray rotation | rare | 1x new CRE on pst_body:0xF02D (UNKNOWN; baseline: PST CREs on the same body, set at port time) |
| Small dwellings (across wards) | ENC-AR3004C-01 | AR3004C | Dwelling - the nest | territorial | 260 (sum of cre_full.csv xp x count) |
| Small dwellings (across wards) | ENC-AR3007B-01 | AR3007B | Dwelling - the haunting | rare | 420 (sum of cre_full.csv xp x count) |
| Small dwellings (across wards) | ENC-AR3008A-01 | AR3008A | Dwelling - the lodger | neutral | 175 (sum of cre_full.csv xp x count) |
| Small dwellings (across wards) | ENC-AR3011A-01 | AR3011A | Dwelling - the hoard | territorial | 600 (sum of cre_full.csv xp x count) |
| Under the Hive | ENC-AR0108-01 | AR0108 | Trash-warren stash | territorial | 140 (sum of cre_full.csv xp x count) |
| Under the Hive | ENC-AR2000-01 | AR2000 | What followed you through | rare | 840 (sum of cre_full.csv xp x count) |

## By type

| Type | Count | Ids |
|---|---|---|
| ambush | 2 | ENC-AR0705-01, ENC-AR0300-01 |
| faction | 1 | ENC-AR0306C-01 |
| miniboss | 1 | ENC-AR1402-01 |
| neutral | 6 | ENC-AR0603-01, ENC-AR3013C-01, ENC-AR1700-01, ENC-AR0903-01, ENC-AR3008A-01, ENC-AR0504-01 |
| patrol | 1 | ENC-AR0600-01 |
| rare | 6 | ENC-AR0206-01, ENC-AR0513-01, ENC-AR3013D-01, ENC-AR1301-01, ENC-AR2000-01, ENC-AR3007B-01 |
| static | 3 | ENC-AR1403-01, ENC-AR1405-01, ENC-AR0606-01 |
| territorial | 6 | ENC-AR0306B-01, ENC-AR3013A-01, ENC-AR3013B-01, ENC-AR0108-01, ENC-AR3004C-01, ENC-AR3011A-01 |

The mix is deliberate: 6 neutral/talk outcomes and 6 territorial lairs against 8 fights — PST is a
dialogue game, and the area docs show its empty rooms are empty because story lives elsewhere
(see [region_ecology.md](region_ecology.md)). The `rare` and `miniboss` entries are the port
showcases; the `territorial` and `static` entries are the PST-body workhorses.