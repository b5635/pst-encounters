# Scenes encounters must not disturb

| Status | in progress |
|---|---|
| Stage | 4.4 |
| Built from | DLG, BCS, trigger regions (stage 1 indexes) — compiled from the "Do not disturb" lines and verdict tables of the 11 stage-3 area docs (each row cites its source) |
| Done when | every scripted scene and first meeting in areas with verdict add is listed |

**Scope note.** The nine `add`-verdict areas are empty by construction (0 actors, 0 INI sections),
so they contain no scripted scenes or first meetings — their protection list is traps and
containers only (Table A). The substantive list is Table B: the `add_neutral` areas, where
additions ARE allowed but must not disturb what is already scripted. `leave_alone` and `unsure`
areas are off-limits entirely (the area docs say why per area); this doc does not repeat them.

**Safe distance / safe time.** UNKNOWN for every row: the ARE packets give trigger-region counts
and names, not radii or timings, and nothing here has been playtested. Where a row names trigger
regions, the region footprint is the safe-distance proxy until an ARE pass measures it (Q55).

## Table A — the nine `add` areas (no scenes; protect traps and containers)

| Area | Name | Protect | Source |
|---|---|---|---|
| AR0306B | Hive, maze-adjacent empty room | the two containers (verify contents first); empty usable space between market and alleys | [hive.md](../areas/hive.md):408 |
| AR0306C | Hive, maze-adjacent empty room 2 | the one container | hive.md:428 |
| AR0513 | Godsmen Foundry, Cannon Room 2 | the single container; room mirrors AR0512 | [lower_ward.md](../areas/lower_ward.md):355 |
| AR3013A-D | Godsmen Foundry, Bookshelf Room ×4 | the five containers per room (loot caches); shelf-block pockets are the room's shape | lower_ward.md:375 |
| AR1402 | Weeping Stone Catacombs, Mosaic Crypt | the three detectable trap regions; 1 container, 3 items | [catacombs_and_nations.md](../areas/catacombs_and_nations.md):122 |
| AR1403 | Weeping Stone Catacombs, Dismembered Crypt | the spike-trap regions; 1 container, 4 items | catacombs_and_nations.md:134 |

## Table B — `add_neutral` areas: what must not be disturbed

One row per area; items condensed from the area docs' "Do not disturb" lines. Variables are
named where the source names them. First meetings (placed NPCs with dialogs) are part of the
protect lists.

### Hive (hive.md)

| Area | Trigger / position | Variable | Protect |
|---|---|---|---|
| AR0100 | portal quests | Mar/DeadLim creations | Mhult/Fleece/One-Ear/Porphiron scenes; Dabus respawns; Mar/DeadLim creations (:96) |
| AR0300 | market stalls | — | the eight merchants and their dialogs; Dabus; the Dustmen faction presence; Grace/Morte quest NPCs (:271) |
| AR0301 | gang turf | gang spawn globals | Blackrose/Krystall/Rotten William and their dialogs; the gang spawn globals (:296) |
| AR0400 | ambush trigger region; Annah cutscene | Annah cutscene flag | Mourns-for-Trees/Damsel/Jhelai/Amarysse scenes; the Annah cutscene flag; the ambush trigger region (:449) |

### Mortuary (mortuary.md)

| Area | Trigger / position | Variable | Protect |
|---|---|---|---|
| AR0200 | PortalTrigger1 (`reset_trap`) | — | Death-of-Names, Pox, Baen, Sev'Tai, the placed Annah, the mourners; the PortalTrigger1 region (:75) |
| AR0203 | Furnace Mouth, Storage regions | — | the Furnace Mouth and Storage regions, the 20 containers and 19 items (:150) |
| AR0206 | 3 Trigger Point regions | — | the three Trigger Point regions and the 2 items in the 1 container (:194) |

### Under the Hive (under_the_hive.md)

| Area | Trigger / position | Variable | Protect |
|---|---|---|---|
| AR0105 | Portal Trigger + 23 Trigger Point regions | — | the Portal Trigger region, the 23 other Trigger Point regions, the 10 containers and 12 items (:64) |
| AR0108 | Southern Trap region (detectable); secret door | — | Anamoli and the collectors (quest-adjacent); the Southern Trap region; the secret door (:94) |
| AR2000 | Horse Trigger region; 5 doors | — | Sohmien and the Horse Trigger region; Door Infotext; the 14 containers and 15 items; the 5 doors (:165) |

### Lower Ward (lower_ward.md)

| Area | Trigger / position | Variable | Protect |
|---|---|---|---|
| AR0500 | Portal Dialogue region | spawn globals | the sixteen named NPCs, the guards and slaves; the Portal Dialogue region; the spawn globals (:88) |
| AR0504 | shopper dialog families | — | the seven named merchants and the shopper dialog families (help/neuter/angry/clueless) (:175) |
| AR0507 | Trigger Point 3/4/5 | — | Trigger Point 3/4/5; a 117-cell hallway — nothing worth adding (:236) |

### Clerk's Ward and mazes (clerks_ward_and_mazes.md)

| Area | Trigger / position | Variable | Protect |
|---|---|---|---|
| AR0600 | rails; rush-crowd gates | Rail globals, Call_MK | the named merchants and gith, the guards and slaves, Bedai, the rails, the rush-crowd gates (:89) |
| AR0603 | seat rows; sensor | Respawn_0603 | the sensor and the seat rows (:153) |
| AR0606 | 13 Trigger Point regions | — | the 13 Trigger Point regions; the 1 container and 12 items (:215) |
| AR0611 | wandering-patron gate; 11 Trigger Point regions | — | Goncalves, the wandering-patron gate, the 11 Trigger Point regions (:315) |

### Curst and Carceri (curst_and_carceri.md)

| Area | Trigger / position | Variable | Protect |
|---|---|---|---|
| AR0705 | Pentragram region | — | the Pentragram region (:207) |
| AR0903 | fr0109 door | — | the villager and the fr0109 door; the live install's changes (:372) |
| AR3015 | — | — | Sohmien and the guards (:428) |

### Catacombs and nations (catacombs_and_nations.md)

| Area | Trigger / position | Variable | Protect |
|---|---|---|---|
| AR1400 | Glyve region; 57 trigger regions | — | the two wererats, the Glyve region, the 57 trigger regions, the 14 containers (:80) |
| AR1404 | — | — | the 5 containers and 6 items (:165) |
| AR1405 | 13 Trigger Point regions; 1 door | — | the 13 Trigger Point regions and the 1 door; the 2 containers and 4 items (:185) |
| AR1700 | — | — | the eight dialog ghouls, the wounded troglodyte, the 15 containers and 15 items (:307) |

### Outlands and Baator (outlands_and_baator.md)

| Area | Trigger / position | Variable | Protect |
|---|---|---|---|
| AR1100 | 0800/1000 portal trigger regions | Portal_Open | the two packs, the 0800/1000 portal trigger regions, Portal_Open (:117) |

### Rubikon (rubikon.md)

| Area | Trigger / position | Variable | Protect |
|---|---|---|---|
| AR1301-AR1364 (64 rooms) | Exit4-style door links | AR1300 visited flag | the door links and the AR1300 visited flag — the maze tracks party position (:62); one stray per room at most (stage-3 verdict) |

### Small dwellings (small_dwellings.md)

The nine `add_neutral` verdicts here are the empty shells (AR3004C, AR3005C, AR3007B, AR3008A,
AR3008C, AR3010B, AR3011A-C): nothing is inside them, so there is nothing to disturb — protect
the doors and exits instead (their reachability is Q49 in [small_dwellings.md](../areas/small_dwellings.md)).
AR3007B takes one quiet inhabitant at most (small_dwellings.md:186).

## First meetings and cutscene flags worth remembering

- The placed-Annah scenes: AR0200 (Death-of-Names introduction) and the AR0400 cutscene flag —
  first meetings, not random spawns.
- Morte's introduction chain runs through the Mortuary (AR0202's Morte-related global is in a
  `leave_alone` area, but AR0200's placed Annah is not).
- Cutscene-flag globals found so far: Annah cutscene flag (AR0400), Pregnant_Quest (AR0405),
  No_Anarchy (AR0902), Mob_Dead (AR3016), Game_Over (AR0110), Portal_Open (AR1100),
  BD_FixEngineRoom (AR13EN), the absorb cutscene globals (AR1204), BBPlot1-3 (AR0610),
  Silent_King/Throne_Movie (AR1501), Doomsday (AR0208), the Leaving flag (AR1101).
  Any new encounter must check these before it fires in the same area.

## Dialog-attached encounters in add/add_neutral areas (Q56 sweep, VERIFIED 2026-12-16)

`tools/first_meetings.py` sweeps every add/add_neutral area (verdicts parsed from the 11 stage-3
docs, including the combined multi-area verdict lines and the AR3013A-D range header) for dialogs
from THREE sources: the ARE actor `dlg=` field, the INI `dialog=` column, and — the one the area
docs missed — the CRE's own `dialog` field (the ARE `dlg=` is often `-` while the DLG rides on the
CRE: ANNAH→DANNAH, POX→…, etc.). Result: [first_meetings.csv](first_meetings.csv), 591 rows.
Round-24 DLG sweep: `tools/dlg_firstmeet_sweep.py` → [first_meetings_dlg.csv](first_meetings_dlg.csv)
characterizes every dialog referenced from the add/add_neutral areas from the DLG cache — 231 entries
(230 real dialogs + the `NONE` placeholder): **130 hard-protect** (they write story globals via
SetGlobal/IncrementGlobal/SetGlobalTimer or carry cutscene flags — e.g. DACTORCW's `MK_Counter` /
`Call_MK` Q51 chain, DABLE's 15 research flags, DANAZI ×4, the Mebbeth quest chain D300MER*, the
ABISHAI Hive quips) and **100 soft-protect** (ambient chatter). Hard-protect dialogs must not be
moved, renamed, or have states reordered; soft-protect ones only need area-level leave-alone
discipline.

- **24 of the 42 add/add_neutral areas have NO dialogs at all** — including all nine `add` areas
  (AR0306B/C, AR0513, AR3013A-D, AR1402, AR1403 — empty by construction, confirmed dialog-free)
  and the empty-shell `add_neutral` areas (AR3004C, AR3005C, AR3007B, AR3010B, AR3011A-C, AR3015).
  These are the safest places to add: no dialog-attached creature is present.
- **Dialog-heavy areas where additions must not step on scripted dialogue** (dialog count):
  AR0300 (49), AR0500 (45), AR0504 (31), AR0600 (31 — DABLE/DAELWYN/DCW* cast), AR0400 (26 —
  DBARIA/DDRUNK/DDAMSEL, the Bar Brawl cast), AR0200 (23 — DANNAH, DBAEN, DDABUS, DDEATHON,
  DDUST* — exactly the protect-list NPCs), AR0203 (16), AR0100 (15), AR0108 (13), AR0301 (9),
  AR1700 (8), AR1400 (4), AR0603 (3), AR0611 (2), AR0606/AR1100/AR1404/AR2000 (1 each).
- Data notes: `DPLACE` = a placeable-object dialog (AR1100/AR1400/AR2000); `NONE` = a CRE whose
  dialog field is literally `NONE` (AR1400/AR1404) — noise, not a dialog. The `AR1301-AR1364`
  token in the run summary is rubikon.md's range header, not a real area.
- Limitation: this lists dialogs ATTACHED to creatures/placeables present in the area. Dialogs
  fired by an area script with no creature present would only appear via the BCS `Dialogue()` scan
  (0 hits in these areas — their dialogs are all CRE-attached). Telling first-meeting dialogs from
  ongoing ones still needs the DLG state-trigger pass (the remaining half of Q56).

## Open questions (stage 4.4)

1. **Q55** Safe distances and times: measure trigger-region footprints from the ARE packets
   (`.cache/area_packets/`) or in-game; nothing here is playtested.
2. **Q56** First meetings — **mostly answered 2026-12-16**: the dialog-attached-encounter sweep
   above (first_meetings.csv, 591 rows) lists every dialog present in the add/add_neutral areas.
   Remaining: distinguish first-meeting dialogs from ongoing ones via the DLG `state_triggers`
   pass (a dialog whose first state triggers on area entry / TalkedTo is a first meeting).