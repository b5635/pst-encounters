# Who lives where

| Status | done |
|---|---|
| Stage | 10 |
| Built from | stages 3, 4, 9, 10 |
| Done when | each region says who lives there, why, what they eat, and how the story changes it |

Each region answers the four questions with labels: **VERIFIED** = checked in the stage-3 area docs
or game data, **INFERRED** = conclusion from cited evidence, **UNKNOWN** = no held source (written
as such, never invented). Area docs live in [../planescape/areas/](../planescape/areas/); story
state in [../planescape/story_state/area_states.md](../planescape/story_state/area_states.md);
protected scenes in [../planescape/story/do_not_touch.md](../planescape/story/do_not_touch.md).
The nine empty small-dwelling shells (AR3004C, AR3005C, AR3007B, AR3008A, AR3008C, AR3010B,
AR3011A-C; Q49 open) sit across the wards and are treated in
[area_encounter_coverage.md](area_encounter_coverage.md).

## Hive

**Who lives there (VERIFIED).** Thugs in clusters and at the Smoldering Corpse Bar (AR0400's
THUGV1 is the port-test body), the eight marketplace merchants of AR0300 (present in both ARE and
INI respawn — hive.md), Dabus and the Dustmen presence at the market, Grace and Morte's scenes,
collectors (AR0103C guards spawn COLLECT on Share_Spawn globals), Pharod's court at AR0110,
Anamoli and the Trash Warrens below (see Under the Hive), cranium rats and wererats as vermin
(pst_bodies 0xF008/0xF048), and Xaositect squatters (lore: In the Cage pp. 100/113, cited in
`modgen.py`). Portal crowds at AR0100 (5 entrances, area_index).

**Why (INFERRED, cited).** The Hive is Sigil's warren — the poor district (In the Cage notes,
stage 7): trade at the market, enforcers for hire, vermin in the damp, and the Mortuary's
back door (Cage notes: Mortuary = Hive x3). Every population there serves the city's poverty:
thugs, collectors, merchants, and the dead's logistics (Dustmen).

**What they eat (UNKNOWN).** No held book note states the Hive populations' diet; the vermin
ecology (rats) is INFERRED from habitat, not sourced. Left UNKNOWN per CONVENTIONS.

**How the story changes it (VERIFIED).** Pharod's court is the game-over beat (AR0110 BCS sets
GLOBALGame_Over — hive.md/under_the_hive.md); Share_Spawn globals raise the collector guards; the
AR0300 marketplace fight scenes (merchants, Dabus) are protected — see do_not_touch Table B.

## Mortuary and Mausoleum

**Who lives there (VERIFIED).** Dustmen mortuaries and grave-guards (AR0200-AR0207; factol notes:
Mortuary = Dustmen, confirmed), the interred dead — the AR1500 skeleton family is in the
catacombs batch but the Mortuary holds the interment records, and the Undead_Alert chain fires
per-floor globals (area_states.md). The Eternal module walks this ground: Hive -> Mortuary ->
Citadel of Fire (stage 7 log, FULL 40p read).

**Why (VERIFIED/INFERRED).** The Dustmen hold the Mortuary by the Dead Truce: undead spare
Dustmen, Dustmen keep the dead's records (Factol's Manifesto p. 50, stage 7 log). The Mortuary is
where Sigil stores what it cannot destroy — the module's interment/storage 1d6 tables (eternal
notes) are the book's own census of the place.

**What they eat (NOT APPLICABLE / UNKNOWN).** Dustmen are death-minded ascetics, not eaters in any
held source; the interred do not eat. No diet claim is made — UNKNOWN where a living population
would need one.

**How the story changes it (VERIFIED).** The Undead_Alert chain sets one global per floor
(area_states.md); AR0201/02/03 INIs pair every enter-spawn with a `repetitive` int=36000 mirror
(mortuary.md); the Fortress of Regrets portal hangs off AR0202 (`to1200`, anyone_activates);
AR0207 is changed in the owner's live install (leave_alone).

## Under the Hive

**Who lives there (VERIFIED).** Six thug clusters (CMP1-6) plus a 7-creature reinforcement wave
on AR0108Trash_Warren_Spawn, Anamoli and the collectors, the Southern Trap region and a secret
door (AR0108); rail guards at AR0109 that swap on GLOBAL::Barr_Dead, plus two odd 17-CRE rail
sections (Q25); Pharod's court (AR0110); Sohmien the horse and AR2000Destroy_Cattys in the
Undersigil (AR2000, Q27).

**Why (INFERRED, cited).** The warrens are the Hive's underbelly: vermin, thieves and the city's
discarders live where the city's weight lands (In the Cage notes; the Trash Warrens' own name,
VERIFIED in area docs). The Undersigil (AR2000) is the sump below all of it — horse, script spawns,
destruction triggers (under_the_hive.md).

**What they eat (UNKNOWN).** Thug and vermin diets are not stated in held sources; UNKNOWN.

**How the story changes it (VERIFIED).** Share_Spawn raises the AR0103C guards; Barr_Dead swaps
the AR0109 guard; Game_Over fires at Pharod's court; the Undersigil holds script spawns
(CreateCreature-confirmed, Q5). Reinforcement waves on globals are the region's own escalation
pattern (AR0108Trash_Warren_Spawn).

## Catacombs and Nations

**Who lives there (VERIFIED).** Wererats: AR1600's 129 INI sections are seven wererat teams of 15
rat summons each on Team_N_Leader globals; AR1400 holds two wererats, the Glyve region and 57
trigger regions (catacombs_and_nations.md). Vargs hunt in AR1401 (ten on GLOBAL::HC_Varg). The
skeleton plot of AR1500 lives in 1500INIT (spawns DN_MERCH "Skeleton Merchant" + DN_SKEL1-8 +
DOUBTFUL/PUZZLED/RIDDLING; Q16 — four referenced dialogs do not exist). AR1700 (Drowned Nations)
holds eight dialog ghouls and a wounded troglodyte. AR1800 is a 23-trap-region gauntlet. The empty
crypts AR1402/AR1403 (verdict add) and the sealed AR1405 (add_neutral, 13 trigger regions) hold
nothing today.

**Why (VERIFIED/INFERRED).** The catacombs are the dead's country: skeletons and ghouls on mm
pp315-317/p184-territory, wererats as the vermin with a society of their own (PST's own CREs,
0xF048). The trap gauntlets (AR1800, AR1402/1403) say the dead were warded, not buried (INFERRED
from the trap regions, VERIFIED in area docs).

**What they eat (UNKNOWN / INFERRED).** Ghouls are the dead-eaters in the books (mm ghoul
territory), but no held note states a diet page — UNKNOWN rather than a guess. Wererats and vargs:
predators, INFERRED from habitat, not sourced.

**How the story changes it (VERIFIED).** 1500INIT runs the skeleton plot; HC_Varg runs the hunt;
Team_N_Leader runs the wererat teams; the AR1500 plot is the region's quest spine (Q16 dialogs
missing — the skeletons may simply talk-less in game).

## Lower Ward

**Who lives there (VERIFIED).** AR0500 carries eight scripted spawn families — shadows, gith
ambush, red abishai hunt, wererat steal, bedai, hamrys, distraction, customers — plus five 18-CRE
rail sections (Q33); the foundry plot globals (Alarm1/Alarm2, Sabotage, Murder, Lady, Good, Law)
all set in AR0502's BCS; AR0502 guard5 has an empty cre (Q32). AR0513 and the four bookshelf rooms
AR3013A-D are empty (verdict add; do_not_touch Table A protects five containers per room).

**Why (VERIFIED/INFERRED).** The Lower Ward is Sigil's industry: the Great Foundry and its Godsmen
smiths (Factol's Manifesto notes; foundry plot globals VERIFIED in AR0502 BCS). The spawn families
are the ward's street life — merchants, customers, hunt parties (INFERRED from the family names in
the area doc).

**What they eat (UNKNOWN).** Not stated in held sources; UNKNOWN.

**How the story changes it (VERIFIED).** The foundry plot runs on globals (Alarm2 is the area's
event-spawn system, area_states.md); the AR0500 families respawn on their own scripts; the
bookshelf rooms are empty by construction — any arrival there is new life, not a replacement.

## Clerk's Ward and mazes

**Who lives there (VERIFIED).** AR0600 runs an eight-rail patrol system plus Type_Creature and
repeated CWRush crowd creations; the Call_MK global summons Mercykillers (area_states.md); AR0610
is a 38-section spawn machine (trigit + five shadow packs); AR0613 is a sealed shell with zero
entrances (Q36, verdict unsure); AR1900's exit beats are Lady/Modron_Cube. Named merchants, gith,
guards, slaves and Bedai are protected (do_not_touch Table B).

**Why (VERIFIED/INFERRED).** The Clerk's Ward is the ward of records and bureaucracy (Uncaged
p. 129 Locations-by-Ward table, stage 7 log); the Civic Festhall (Sensates confirmed, factol
notes) sits here with its Public Sensorium — memories on tap (uncaged notes: sensorium victims,
Ly'kritch). Law has a physical presence: Harmonium rails and Mercykiller summons.

**What they eat (UNKNOWN).** Not stated in held sources; UNKNOWN.

**How the story changes it (VERIFIED).** Respawn_0603 gates the ward; Call_MK raises Mercykillers;
the CWRush crowds are the ward's pulse (repeated creations VERIFIED in the AR0600 BCS); the
sensorium is a story scene, not a spawn.

## Curst and Carceri

**Who lives there (VERIFIED).** Curst is dialog-dense: 64/63/50 actors in the three street areas
with 12-CRE patrol rails; AR0702 prison holds 55 guards + Vhailor + 17 prisoners; AR0708
underground is a lemuure/nupperibo garrison; AR0900 (Carceri) sets 20 globals and respawns the
original Curst denizens (int=30); AR0901 holds Sohmien's herd x10 and Fhjull.

**Why (VERIFIED).** Curst is the gated town in Carceri (Planes-of-Conflict notes: the layer list
Othrys/Cathrys/Minethys/Colothys/Porphatys/Agathys; the Vault two-way portal from Sigil, stage 7
log). The town's own law is murder-counted: the Curst_Murder ladder slides the town toward Carceri
after 15 murders (area_states.md, VERIFIED).

**What they eat (UNKNOWN).** Not stated in held sources; UNKNOWN.

**How the story changes it (VERIFIED).** The Curst_Murder ladder is the region's story engine;
AR0900's int=30 respawn re-populates the denizens after the slide (area_states.md respawn table);
the AR0903 villager and the fr0109 door are protected (do_not_touch Table B).

## Outlands and Baator

**Who lives there (VERIFIED).** AR1000 holds the Damsel ambush; AR1001 is the Blood War patrol —
12 fiends (hellbound validates the composition, stage 7 log); AR1100 holds the Gronk/Grillig
packs (protected, do_not_touch Table B); AR1101 is the ten-fiend Fhjull assault. PST's fiend
bodies here are the lower tier: abishai, cornugon, lemuure, nupperibo, gehreleth, glabrezu
(pst_bodies.csv).

**Why (VERIFIED/INFERRED).** Baator's front line runs through Sigil's doors: the Blood War is
active in-game (AR1001, VERIFIED) and the books place the war at Malsheem and the Dark Eight
(hellbound notes). The Outlands (AR1100) are the ring around Sigil — wilder, pack country
(INFERRED from the area doc's pack creatures).

**What they eat (UNKNOWN).** Fiend diets are not stated in held sources; UNKNOWN.

**How the story changes it (VERIFIED).** The Damsel ambush (AR1000) and the Fhjull assault (AR1101)
are set-piece story beats; the AR1001 patrol is a standing warning that the Blood War is not
distant (area_states.md event-spawn table).

## Rubikon

**Who lives there (VERIFIED).** The 64 maze rooms AR1301-AR1364 are empty in the clean game
(verdict add_neutral; 3 layouts — AR13G1 x22, AR13G2 x21, AR13G3 x21 — sharing the AR1300 script,
3 WEDs, 5 BCS, 27 ITM, rubikon.md). Four special rooms hold the modrons: AR13EN (engineering room,
MODENG + five MODMAZ with dialogs), AR13FD (Nordom alone), AR13FY (MODMDO with DMAJORD, the Exit4
region), AR13WZ (CBOSS + six CHIGH constructs). Globals: AR1300_Visited, No_Cube_Here.

**Why (VERIFIED/INFERRED).** Rubikon is the Modron Maze in Mechanus's country: the modron hierarchy
and the Great March (Planes-of-Law notes: hierarchy poster, Orrery; Nordom absent from the book —
stage 7 log). The maze is a machine, and machines have maintenance crews (INFERRED from MODENG/
MODMAZ dialogs).

**What they eat (NOT APPLICABLE).** Modrons are clockwork beings of Mechanus (Planes-of-Law
hierarchy, stage 7 log); constructs (CBOSS/CHIGH) do not eat. No diet claim applies.

**How the story changes it (VERIFIED).** The player comes for the Modron cube quest and Nordom
(rubikon.md); Q47 (which rooms the cube quest paths through — all 64 are walkable candidates, the
AR1300 script has no room list) and Q48 (MODMDO's "major dome" meaning) are open; any stray
population proposed for the 64 empty rooms is new life by design (PLAN ground rule 8: not every
area needs more — a rotation, not 64 fights).

## Fortress of Regrets

**Who lives there (VERIFIED).** AR1201 runs five shadow waves plus 24 enter-spawns; AR1202 holds
Ignus and Vhailor; AR1203 holds the Incarnations; AR1204 is the ending. The portal hangs off the
Mortuary's AR0202 (`to1200`, anyone_activates — mortuary.md).

**Why (VERIFIED/INFERRED).** The Fortress is the dead-city where the party's regrets stand made
flesh (story_timeline.md steps; the Incarnations are the game's own statement of it). Shadows
populate it because the Fortress is where the dead crowd closest (INFERRED from the shadow waves,
VERIFIED in the area doc).

**What they eat (UNKNOWN).** Shadows and Incarnations are not eaters in any held source; UNKNOWN.

**How the story changes it (VERIFIED).** The five shadow waves and 24 enter-spawns are the region's
escalation (area doc); the Incarnation fights and the ending are fixed story beats — the Fortress
is the most story-locked region in the game and a natural leave-alone for new life (no candidate
proposes anything here; see area_encounter_coverage.md).