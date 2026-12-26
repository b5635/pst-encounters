# Coverage by area

| Status | done |
|---|---|
| Stage | 11 |
| Built from | stages 3, 4, 9, 10 |
| Done when | all 208 areas appear, with their verdict and encounter ids |

The table below covers **all 208 areas** (verified against `area_index.csv` by
[../tools/gen_phase_b_data.py](../tools/gen_phase_b_data.py): 0 missing, 0 extra). It holds 145
rows because the Rubikon maze rooms appear as one range row — `AR1301-AR1364` covers 64 rooms —
and the four special Rubikon rooms (AR13EN/AR13FD/AR13FY/AR13WZ) have their own rows. Verdicts are
the stage-3 verdicts from the area docs (VERIFIED); "Now" is the area's clean-game actor/INI
counts from the same docs; "Proposed" lists candidate ids from
[encounter_candidates.json](encounter_candidates.json) (all `decision: proposed` — the owner picks
at G2a); "After" says what changes if the owner picks.

| Area | Name | Verdict | Now (ARE actors / INI sections) | Proposed | After |
|---|---|---|---|---|---|
| AR0100 | Hive, Area leading to Ragpicker's Square | add_neutral | 33 / 30 | - | unchanged |
| AR0101 | Ragpicker's Square | leave_alone | 4 / 12 | - | unchanged |
| AR0102 | Ragpicker's Square, Midwife's Hut | leave_alone | 1 / 0 | - | unchanged |
| AR0103 | Hive, Mortuary Area, Anygar's Kip | leave_alone | 2 / 0 | - | unchanged |
| AR0103C | ? | leave_alone | 1 / 3 | - | unchanged |
| AR0104A | ? | leave_alone | 1 / 0 | - | unchanged |
| AR0104C | ? | leave_alone | 0 / 1 | - | unchanged |
| AR0105 | Pharod's Vault | add_neutral | 0 / 0 | - | unchanged |
| AR0106 | Ojo's House | leave_alone | 1 / 0 | - | unchanged |
| AR0107 | Buried Village, Seamstress' House | leave_alone | 1 / 0 | - | unchanged |
| AR0108 | Trash Warrens | add_neutral | 47 / 0 | ENC-AR0108-01 | 47 ARE / 0 INI + proposed |
| AR0109 | Buried Village | leave_alone | 10 / 17 | - | unchanged |
| AR0110 | Pharod's Court | leave_alone | 1 / 0 | - | unchanged |
| AR0200 | Hive, Mortuary Area | add_neutral | 54 / 33 | - | unchanged |
| AR0201 | Mortuary, 1st floor | leave_alone | 6 / 14 | - | unchanged |
| AR0202 | Mortuary, 2nd floor | leave_alone | 8 / 26 | - | unchanged |
| AR0203 | Mortuary, 3rd floor | add_neutral | 6 / 26 | - | unchanged |
| AR0205 | Gathering Dust Bar | leave_alone | 8 / 13 | - | unchanged |
| AR0206 | Hive, Mortuary Area, Open Tomb | add_neutral | 0 / 0 | ENC-AR0206-01 | 0 ARE / 0 INI + proposed |
| AR0207 | Mausoleum, 1st Section | leave_alone | 3 / 0 | - | unchanged |
| AR0208 | Mausoleum, 2nd Section | leave_alone | 1 / 29 | - | unchanged |
| AR0209 | Mausoleum, Inner Sanctum | leave_alone | 1 / 6 | - | unchanged |
| AR0300 | Hive, Marketplace | add_neutral | 48 / 70 | ENC-AR0300-01 | 48 ARE / 70 INI + proposed |
| AR0301 | Alley of Dangerous Angles | add_neutral | 3 / 33 | - | unchanged |
| AR0302 | House of Vermin and Disease Control | leave_alone | 1 / 0 | - | unchanged |
| AR0303 | House of Vermin and Disease Control, Control Cellar | leave_alone | 1 / 0 | - | unchanged |
| AR0304 | Small Dwelling | leave_alone | 1 / 0 | - | unchanged |
| AR0305 | Arlo's Kip | leave_alone | 5 / 0 | - | unchanged |
| AR0306A | ? | leave_alone | 1 / 0 | - | unchanged |
| AR0306B | ? | add | 0 / 0 | ENC-AR0306B-01 | 0 ARE / 0 INI + proposed |
| AR0306C | ? | add | 0 / 0 | ENC-AR0306C-01 | 0 ARE / 0 INI + proposed |
| AR0400 | Hive, Smoldering Corpse Area | add_neutral | 32 / 66 | - | unchanged |
| AR0401 | Alley of Lingering Sighs, Leads to Pregnant Alley | leave_alone | 1 / 0 | - | unchanged |
| AR0402 | Smoldering Corpse Bar | leave_alone | 17 / 1 | - | unchanged |
| AR0403 | Tenement of Thugs | leave_alone | 28 / 0 | - | unchanged |
| AR0404 | Fell's Tattoo Parlor | leave_alone | 1 / 0 | - | unchanged |
| AR0405 | Alley of Lingering Sighs, Pregnant Alley | leave_alone | 0 / 0 | - | unchanged |
| AR0500 | Lower Ward | add_neutral | 24 / 30 | - | unchanged |
| AR0501 | Inside the Siege Tower | leave_alone | 1 / 0 | - | unchanged |
| AR0502 | Godsmen Foundry, Worker Area | leave_alone | 4 / 26 | - | unchanged |
| AR0503 | Godsmen Foundry, Assembly Hall | leave_alone | 23 / 0 | - | unchanged |
| AR0504 | Lower Ward, Marketplace | add_neutral | 18 / 12 | ENC-AR0504-01 | 18 ARE / 12 INI + proposed |
| AR0505 | Pawn Shop (a.k.a. Failed Shop) | leave_alone | 2 / 3 | - | unchanged |
| AR0506 | Coffin Maker's Shop | leave_alone | 2 / 0 | - | unchanged |
| AR0507 | Lothar's Home, First Floor | add_neutral | 0 / 0 | - | unchanged |
| AR0508 | Lothar's Home, Skull Room | leave_alone | 11 / 0 | - | unchanged |
| AR0509 | (Anarchists') Printing Shop | leave_alone | 1 / 1 | - | unchanged |
| AR0510 | Lower Ward, Warehouse (Vault of the Ninth World) | leave_alone | 4 / 0 | - | unchanged |
| AR0511 | Godsmen Foundry, Sandoz's Area | leave_alone | 3 / 0 | - | unchanged |
| AR0512 | Godsmen Foundry, Cannon Room | leave_alone | 13 / 0 | - | unchanged |
| AR0513 | Godsmen Foundry, Cannon Room 2 | add | 0 / 0 | ENC-AR0513-01 | 0 ARE / 0 INI + proposed |
| AR0600 | Clerk's Ward | add_neutral | 30 / 39 | ENC-AR0600-01 | 30 ARE / 39 INI + proposed |
| AR0601 | Civic Festhall, Main Hall | leave_alone | 10 / 66 | - | unchanged |
| AR0602 | Civic Festhall, Resting Quarters | leave_alone | 12 / 0 | - | unchanged |
| AR0603 | Civic Festhall, Public Sensorium | add_neutral | 1 / 22 | ENC-AR0603-01 | 1 ARE / 22 INI + proposed |
| AR0604 | Civic Festhall, Private Sensorium | leave_alone | 10 / 0 | - | unchanged |
| AR0605 | Brothel of Slating Intellectual Lusts | leave_alone | 18 / 1 | - | unchanged |
| AR0606 | Brothel of Slating Intellectual Lusts, Cellar | add_neutral | 1 / 0 | ENC-AR0606-01 | 1 ARE / 0 INI + proposed |
| AR0607 | Advocate's Home | leave_alone | 1 / 0 | - | unchanged |
| AR0608 | Clerk's Ward, Art Store | leave_alone | 5 / 0 | - | unchanged |
| AR0609 | Curiosity Shoppe | leave_alone | 2 / 1 | - | unchanged |
| AR0610 | Ravel's Maze | leave_alone | 1 / 38 | - | unchanged |
| AR0611 | Clerk's Ward, Tailor | add_neutral | 1 / 5 | - | unchanged |
| AR0612 | ? | leave_alone | 3 / 0 | - | unchanged |
| AR0613 | Small Dwelling | unsure | 0 / 0 | - | unchanged |
| AR0700 | Curst, 1st Area | leave_alone | 64 / 11 | - | unchanged |
| AR0701 | Curst, 2nd Area | leave_alone | 63 / 5 | - | unchanged |
| AR0702 | Curst, Prison | leave_alone | 85 / 3 | - | unchanged |
| AR0703 | Curst, Warehouse | leave_alone | 7 / 0 | - | unchanged |
| AR0704 | Curst, Traitor's Gate Tavern | leave_alone | 50 / 0 | - | unchanged |
| AR0705 | Curst, Grain Silo | add_neutral | 0 / 0 | ENC-AR0705-01 | 0 ARE / 0 INI + proposed |
| AR0706 | Clerk's Ward, Linguist's Home | leave_alone | 3 / 0 | - | unchanged |
| AR0706B | ? | leave_alone | 1 / 0 | - | unchanged |
| AR0707 | Curst, Small Dwelling | leave_alone | 3 / 0 | - | unchanged |
| AR0708 | Curst, Underground | leave_alone | 41 / 0 | - | unchanged |
| AR0800 | Curst Gone | leave_alone | 0 / 0 | - | unchanged |
| AR0900 | Carceri | leave_alone | 72 / 23 | - | unchanged |
| AR0901 | Carceri, Curst Administration | leave_alone | 50 / 6 | - | unchanged |
| AR0902 | Carceri, Warehouse | leave_alone | 6 / 1 | - | unchanged |
| AR0903 | Carceri, Small Dwelling | add_neutral | 1 / 0 | ENC-AR0903-01 | 1 ARE / 0 INI + proposed |
| AR0904 | Carceri, Small Dwelling 2 | leave_alone | 1 / 0 | - | unchanged |
| AR1000 | Baator | leave_alone | 2 / 4 | - | unchanged |
| AR1001 | Baator, Pillar of Skulls | leave_alone | 1 / 12 | - | unchanged |
| AR1100 | Outlands, Near Fhjull's Home | add_neutral | 13 / 11 | - | unchanged |
| AR1101 | Outlands, Fhjull's Home | leave_alone | 1 / 10 | - | unchanged |
| AR1200 | Fortress of Regrets, Entrance | leave_alone | 1 / 0 | - | unchanged |
| AR1201 | Fortress of Regrets, Main Hall | leave_alone | 0 / 45 | - | unchanged |
| AR1202 | Fortress of Regrets, Crystal Room ("Trial of Impulse") | leave_alone | 0 / 2 | - | unchanged |
| AR1203 | Fortress of Regrets, Incarnation Room ("Maze of Reflections") | leave_alone | 3 / 1 | - | unchanged |
| AR1204 | Fortress of Regrets, Fortress Roof (TTO's area) | leave_alone | 0 / 0 | - | unchanged |
| AR1301-AR1364 | 64 maze rooms, 3 layouts per IESDP | add_neutral | 0 / 0 | ENC-AR1301-01 (rotation over all 64 rooms) | 0 ARE / 0 INI + proposed |
| AR13EN | Rubikon/Modron Maze, Engineering Room | leave_alone | 6 / 0 | - | unchanged |
| AR13FD | Rubikon/Modron Maze, Nordom's Room | leave_alone | 1 / 0 | - | unchanged |
| AR13FY | Rubikon/Modron Maze, Main Entry Point | leave_alone | 1 / 0 | - | unchanged |
| AR13WZ | Rubikon/Modron Maze, Wizard's Lair | leave_alone | 7 / 0 | - | unchanged |
| AR1400 | Weeping Stone Catacombs | add_neutral | 2 / 28 | - | unchanged |
| AR1401 | Weeping Stone Catacombs, Shattered Crypt | leave_alone | 0 / 10 | - | unchanged |
| AR1402 | Weeping Stone Catacombs, Mosaic Crypt | add | 0 / 0 | ENC-AR1402-01 | 0 ARE / 0 INI + proposed |
| AR1403 | Weeping Stone Catacombs, Dismembered Crypt (the one w/spike traps) | add | 0 / 0 | ENC-AR1403-01 | 0 ARE / 0 INI + proposed |
| AR1404 | Weeping Stone Catacombs, Dismembered Crypt, Underchamber | add_neutral | 3 / 0 | - | unchanged |
| AR1405 | Weeping Stone Catacombs, Crypt of the Embraced | add_neutral | 0 / 0 | ENC-AR1405-01 | 0 ARE / 0 INI + proposed |
| AR1500 | Dead Nations | leave_alone | 44 / 69 | - | unchanged |
| AR1501 | Dead Nations, Throne Room of the Silent King | leave_alone | 0 / 4 | - | unchanged |
| AR1600 | Warrens of Thought | leave_alone | 6 / 129 | - | unchanged |
| AR1601 | Warrens of Thought, Many-as-One's chamber | leave_alone | 1 / 14 | - | unchanged |
| AR1700 | Drowned Nations | add_neutral | 23 / 6 | ENC-AR1700-01 | 23 ARE / 6 INI + proposed |
| AR1800 | Weeping Stone Catacombs, Nameless One's Tomb | leave_alone | 0 / 0 | - | unchanged |
| AR1900 | Player's Maze | leave_alone | 0 / 1 | - | unchanged |
| AR2000 | Undersigil | add_neutral | 6 / 0 | ENC-AR2000-01 | 6 ARE / 0 INI + proposed |
| AR3001 | Small Dwelling (looks like barracks, Curst) | leave_alone | 0 / 8 | - | unchanged |
| AR3002A | Small Dwelling (in Sigil, Hive Marketplace) | leave_alone | 1 / 0 | - | unchanged |
| AR3003 | Small Dwelling (In Sigil, Hive Marketplace,#2) | leave_alone | 1 / 0 | - | unchanged |
| AR3004A | Small Dwelling (In Sigil, Ragpicker's Square, w/many Rats) | leave_alone | 5 / 0 | - | unchanged |
| AR3004B | Small Dwelling (Buried Village) | leave_alone | 1 / 0 | - | unchanged |
| AR3004C | Small Dwelling (Buried Village) | add_neutral | 0 / 0 | ENC-AR3004C-01 | 0 ARE / 0 INI + proposed |
| AR3005A | Small Dwelling (Buried Village, #2, w/many Rats) | leave_alone | 6 / 0 | - | unchanged |
| AR3005B | ? | leave_alone | 1 / 0 | - | unchanged |
| AR3005C | ? | add_neutral | 0 / 0 | - | unchanged |
| AR3006A | Small Dwelling (In Sigil, Ragpicker's Square, #2, Portal Trap) | leave_alone | 0 / 3 | - | unchanged |
| AR3006C | Small Dwelling (Buried Village, #3, Quint's Home) | leave_alone | 1 / 0 | - | unchanged |
| AR3006D | Small Dwelling (Alley of Dangerous Angles, Aola's Home) | leave_alone | 1 / 0 | - | unchanged |
| AR3007A | Small Dwelling (Alley of Dangerous Angles, #2, Gamlin's Home) | leave_alone | 1 / 0 | - | unchanged |
| AR3007B | Small Dwelling (Alley of Dangerous Angles, #2) | add_neutral | 0 / 0 | ENC-AR3007B-01 | 0 ARE / 0 INI + proposed |
| AR3007C | Small Dwelling (Alley of Dangerous Angles, #2, Hive Dweller's Home) | leave_alone | 1 / 0 | - | unchanged |
| AR3008A | Small Dwelling (In Sigil, Ragpicker's Square, #3) | add_neutral | 0 / 0 | ENC-AR3008A-01 | 0 ARE / 0 INI + proposed |
| AR3008B | Small Dwelling (In Sigil, Clerk's Ward, Boot Shiner's Home) | leave_alone | 1 / 0 | - | unchanged |
| AR3008C | Small Dwelling (In Sigil, Clerk's Ward) | add_neutral | 0 / 0 | - | unchanged |
| AR3008D | Small Dwelling (In Sigil, Clerk's Ward, Aspiring Sensate Artists' Home) | leave_alone | 1 / 0 | - | unchanged |
| AR3008E | Small Dwelling (In Sigil, Clerk's Ward, Lazy Scribe's Home) | leave_alone | 1 / 0 | - | unchanged |
| AR3008F | Small Dwelling (In Sigil, Clerk's Ward, Harlot's Home) | leave_alone | 1 / 0 | - | unchanged |
| AR3009 | Small Dwelling (In Sigil, Smoldering Corpse Area, Ku'atraa's Home [1st guy in FedEx quest]) | leave_alone | 1 / 0 | - | unchanged |
| AR3010A | Small Dwelling (In Sigil, Ragpicker's Square, #4, Jarym's Home) | leave_alone | 1 / 0 | - | unchanged |
| AR3010B | Small Dwelling (In Curst) | add_neutral | 0 / 0 | - | unchanged |
| AR3011A | Small Dwelling (In Curst, #2) | add_neutral | 0 / 0 | ENC-AR3011A-01 | 0 ARE / 0 INI + proposed |
| AR3011B | Small Dwelling (In Curst, #2) | add_neutral | 0 / 0 | - | unchanged |
| AR3011C | Small Dwelling (In Curst, #2) | add_neutral | 0 / 0 | - | unchanged |
| AR3012 | Small Dwelling (In Sigil, Alley of Dangerous Angles, #3, Rauk's Home [Lim-lim of doom quest]) | leave_alone | 6 / 0 | - | unchanged |
| AR3013A | Godsmen Foundry, Bookshelf Room | add | 0 / 0 | ENC-AR3013A-01 | 0 ARE / 0 INI + proposed |
| AR3013B | Godsmen Foundry, Bookshelf Room | add | 0 / 0 | ENC-AR3013B-01 | 0 ARE / 0 INI + proposed |
| AR3013C | Godsmen Foundry, Bookshelf Room | add | 0 / 0 | ENC-AR3013C-01 | 0 ARE / 0 INI + proposed |
| AR3013D | Godsmen Foundry, Bookshelf Room | add | 0 / 0 | ENC-AR3013D-01 | 0 ARE / 0 INI + proposed |
| AR3014 | Curst, Distillery | leave_alone | 0 / 1 | - | unchanged |
| AR3015 | Carceri, Barracks | add_neutral | 3 / 0 | - | unchanged |
| AR3016 | Carceri, Distillery | leave_alone | 3 / 1 | - | unchanged |
| AR3017 | The Dream World | leave_alone | 1 / 20 | - | unchanged |

## Left alone, and why

100 areas are `leave_alone`. The reasons below are the area docs' own verdict lines and
do-not-disturb notes (extracted by
[../tools/gen_phase_b_stage11_fragments.py](../tools/gen_phase_b_stage11_fragments.py)) — not new
judgments. The pattern across the 100: every actor is a named story NPC or a protected scene, the
area is a fixed story beat, or the area is a sealed/lettered shell with its own spawn logic
(Q6). The full do-not-touch protection lists are in
[../planescape/story/do_not_touch.md](../planescape/story/do_not_touch.md).

| Area | Why left alone (from the area doc's own verdict / do-not-disturb) |
|---|---|
| AR0101 | quest hub: Marrow-Friend, Yellow-Fingers, Nodd, Ratbone all carry dialog |
| AR0102 | single-NPC scene (Old Mebbeth) |
| AR0103 | Anygar scene, two scripted NPCs |
| AR0103C | Sharegrave scene, guards on GLOBALShare_Spawn |
| AR0104A | interior with 2 containers and 1 NPC |
| AR0104C | smith scene with dialog |
| AR0106 | single-NPC house |
| AR0107 | Marta scene with items and containers |
| AR0109 | village hub: guard/thug tension, Barr_Dead state, rail patrols, live install touches it |
| AR0110 | Pharod alone in his court; the game-over beat lives here |
| AR0201 | Soego scene, giant skeletons, Xachariah, Deionarra vision, the portal |
| AR0202 | Dhall/Ei-Vene/Vaxis scenes, placed Morte, the Fortress of Regrets portal, 23 containers |
| AR0205 | faction bar: named Dustmen, Factor Emoric, the two zombie bodyguards |
| AR0207 | already a fight room (two armored skeletons + a ghoul) and the owner's live install touches it |
| AR0208 | trap corridors (MisTrap1-4, detectable), trap-skeleton spawns, the Doomsday state |
| AR0209 | Strahan Runeshadow's sanctum with skeleton respawns |
| AR0302 | Phineas T. Lort scene |
| AR0303 | Thesik (wererat) scene with 5 items |
| AR0304 | single dweller |
| AR0305 | scene kip: Nestor, sleeping Baurier, bodyguards, trap script |
| AR0306A | single NPC room |
| AR0401 | Dabus + Sybil creation scenes, puzzle/trap/trigger regions, 8 doors |
| AR0402 | bar scene: placed party members, Mercykiller patrons, Ebb respawn |
| AR0403 | gang-held tenement: existing fights, trap regions, Sybil/Tiresias scenes |
| AR0404 | Fell's single-NPC parlor |
| AR0405 | the pregnant-woman quest scene ("Face" trigger region) |
| AR0501 | the tower interior with an invulnerable Coax and the Portal Trigger |
| AR0502 | the foundry plot: smiths and workers on teams 10/11, guards, and a death cutscene |
| AR0503 | assembly hall: Saros, Bedai-Lihn, Xander, Sarossa, Keldor, guards and smiths |
| AR0505 | Miccah and Brokah scene plus the call-harmonium trigger |
| AR0506 | Hamrys and Dimtree; the freed-Hamrys beat lands here from AR0500 |
| AR0508 | Lothar's skull room: ten wererats, five skull traps, Mantuok's creation |
| AR0509 | Scofflaw Penn and the messenger loop |
| AR0510 | the vault scene: VAULT9 and three anarchists |
| AR0511 | Sandoz and two guards behind a self-opening door |
| AR0512 | the cannon: Kel'lera, eight workers, four guards, a firing lever |
| AR0601 | the Festhall: Thorncombe, Eli, Qui'Sai and 66 respawn customers/sensates |
| AR0602 | the sleep scene: six sensates and six guests asleep or pacing |
| AR0604 | the private session: seven PSMs and the sensor |
| AR0605 | the brothel: Madam Odessa, nine harlots, customers |
| AR0607 | the advocate alone with 13 trigger regions |
| AR0608 | small shop: three merchants, a gith and a guard |
| AR0609 | Vrischika and Standish; the sell-a-companion gate reads party state |
| AR0610 | Ravel's Maze: trigit and shadow spawn groups, 12 traps, 3 cutscene triggers |
| AR0612 | the PK split event: three actors and a timer-gated creation |
| AR0700 | the town square: 64 actors, two cutscene waves, four patrol rails |
| AR0701 | the guard posts: Anizius, Siabha, Jasilya, Kiri, Skatch, the captain and the watchmen |
| AR0702 | the prison: 55 guards, Vhailor, the prisoners, 34 trap and machinery regions |
| AR0703 | six warehouse workers with individual dialogs and a merchant |
| AR0704 | the tavern: Tainted Barse, Chek'ka Plute, the whores, the drinkers, the lodgers |
| AR0706 | three Curst townsmen with goon dialogs; the linguist's home |
| AR0706B | Finam the Linguist and his ashes region |
| AR0707 | three townsmen with goon dialogs (DCGOON2/3) |
| AR0708 | the underground garrison: lemu x10, nupperibo x10, two abishai, Trelon x15, plus gas/lightning/mosaic traps |
| AR0800 | the plane-shifted Curst: the box demon beat and the gate heads |
| AR0900 | the Hells-side Curst: execution scene, slavers, chaos mages, the denizen respawn web |
| AR0901 | the administration: Sohmien's herd x10, twenty guards, twelve looters, the dying guard, Fhjull |
| AR0902 | six anarchists (DANARCH) and the Ebb spawn |
| AR0904 | one townsman with a goon dialog (DCGOON3) |
| AR1000 | the Damsel in Distress ambush: bait, green abishai, cornugon and lemu spawns on four globals |
| AR1001 | the Pillar itself and the blood-war patrol cutscene (lemu x8, abishai x3, cornugon) |
| AR1101 | Fhjull's home: the fiend-assault cutscene (cornugon, abishai x3, lemu x6) |
| AR1200 | Deionarra's scene at the fortress door |
| AR1201 | the shadow army: 45 INI sections, 28 clock/machine/info-trigger regions |
| AR1202 | the Trial of Impulse: Ignus and Vhailor are created here |
| AR1203 | the three Incarnations and the Deionarra beat |
| AR1204 | the ending roof: the absorb cutscene and the party state |
| AR13EN | the engine room: MODENG and five MODMAZ modrons with dialogs |
| AR13FD | Nordom's room: Nordom alone |
| AR13FY | the maze mouth: MODMDO with DMAJORD and the Exit4 region |
| AR13WZ | the construct lair: CBOSS and six CHIGH constructs |
| AR1401 | the varg hunt: ten vargs spawn on HC_Varg and one on its kill |
| AR1500 | the skeleton city: 44 placed actors with dialogs, a merchant, Soego, and six spawn families |
| AR1501 | the throne movie and the Silent King beat |
| AR1600 | the rat war: 129 INI sections of wererat teams and rat swarms on six leader globals |
| AR1601 | the Many-as-One collective: three yieldable bodies and a respawn web |
| AR1800 | the endgame trap gauntlet: 23 trap regions plus the Central Coffin scene |
| AR1900 | the Player's Maze: ten portal regions, a shadow spawner, and the Lady/Modron exit beat |
| AR3001 | a guard barracks: eight CrstGrd enter-spawns on bracketed specs |
| AR3002A | one hive dweller each, thug scripts (3002ATHG, 3003THG) |
| AR3003 | - (see the area doc's section) |
| AR3004A | rat nests: five and six cranium rats are the residents |
| AR3004B | AR3004B/AR3005B/AR3006C leave_alone (named villagers); AR3004C/AR3005C add_neutral (empty shells) |
| AR3005A | - (see the area doc's section) |
| AR3005B | - (see the area doc's section) |
| AR3006A | the Vlask gang trap: three enter-spawns on Spawn_Vlask |
| AR3006C | - (see the area doc's section) |
| AR3006D | AR3006D/AR3007A/AR3007C leave_alone (named residents); AR3007B add_neutral (empty shell) |
| AR3007A | - (see the area doc's section) |
| AR3007C | - (see the area doc's section) |
| AR3008B | - (see the area doc's section) |
| AR3008D | - (see the area doc's section) |
| AR3008E | - (see the area doc's section) |
| AR3008F | - (see the area doc's section) |
| AR3009 | Ku'atraa, the first guy in the FedEx quest |
| AR3010A | AR3010A leave_alone (Jarym); AR3010B/AR3011A-C add_neutral (empty shells) |
| AR3012 | Rauk and five mage-in-training apprentices |
| AR3014 | Kester's distillery: one enter-spawn on 3014_Spawn |
| AR3016 | the distiller mob: three townsmen and an unnamed distiller spawn |
| AR3017 | the dream: one Pillar of Skulls and twenty enter-spawn dream vignettes on five dream triggers |

**The 9 `add` areas** (AR0306B, AR0306C, AR0513, AR3013A-D, AR1402, AR1403) are empty by
construction — do_not_touch Table A protects their containers/traps, and every proposal there keeps
those untouched. **The 35 `add_neutral` areas** get proposals only where a candidate fits; the
other 26 keep their clean-game density (PLAN ground rule 8: not every area needs more). **The 1
`unsure` area** (AR0613, the sealed shell with zero entrances, Q36) gets nothing until Q36 is
answered.