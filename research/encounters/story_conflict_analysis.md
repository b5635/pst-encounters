# Story conflicts

| Status | done |
|---|---|
| Stage | 11 |
| Built from | [do_not_touch](../planescape/story/do_not_touch.md) |
| Done when | each encounter was checked against the list |

All 26 candidates in [encounter_candidates.json](encounter_candidates.json) were checked against
[do_not_touch.md](../planescape/story/do_not_touch.md) — Table A (the nine `add` rooms: containers
and traps stay) and Table B (the `add_neutral` protect lists). The table below is the check:
protected scenes nearby, and what the encounter does about them. Every candidate is `decision:
proposed`; none is placed until the owner picks (G2a) and the search-map position check runs.

**Standing caveat (Q55, UNKNOWN).** Safe distances between a new encounter and a protected scene
are not known until playtested — the area docs give trigger-region footprints, not comfort
distances. Every placement carries that caveat; the mitigations below are design choices, not
measured guarantees.

| Encounter | Area | Protected scenes nearby (do_not_touch) | What the encounter does about it |
|---|---|---|---|
| ENC-AR0306B-01 | AR0306B | do_not_touch Table A: the two containers in AR0306B stay untouched (verify contents first) | noncombat path: the nest can be smoked out without fighting (talk/throw torch) |
| ENC-AR0306C-01 | AR0306C | do_not_touch Table A: the one container in AR0306C stays | noncombat path: leave an offering and the squat leaves you alone; talk path: chaos rhetoric; provoking the squat starts the fight |
| ENC-AR0206-01 | AR0206 | do_not_touch Table B: the three Trigger Point regions and the container (2 items) stay protected | noncombat path: the zombie is a Dustman's failed collection - a talk scene with the mourners possible |
| ENC-AR1402-01 | AR1402 | do_not_touch Table A: the three detectable trap regions stay detectable; keep enemies off the trap cells or let the traps fight too | one-shot; placement held off protected cells (search-map check pending, Q55) |
| ENC-AR1403-01 | AR1403 | do_not_touch Table A: the spike-trap regions stay; place enemies off trap cells | one-shot; placement held off protected cells (search-map check pending, Q55) |
| ENC-AR1405-01 | AR1405 | do_not_touch Table B: the 13 Trigger Point regions, the 1 door and the 2 containers (4 items) stay protected | one-shot; placement held off protected cells (search-map check pending, Q55) |
| ENC-AR0705-01 | AR0705 | do_not_touch Table B: the Pentragram region in AR0705 stays protected | noncombat path: a frightened witness in the silo can talk instead of fight |
| ENC-AR0603-01 | AR0603 | do_not_touch Table B: the sensor and the seat rows stay protected; Respawn_0603 gates the area | noncombat path: vision only; the party can refuse the memory; talk path: a sensorium vision scene - no combat |
| ENC-AR0606-01 | AR0606 | do_not_touch Table B: the 13 Trigger Point regions, the 1 container and 12 items stay protected; night gate only | one-shot; placement held off protected cells (search-map check pending, Q55) |
| ENC-AR0600-01 | AR0600 | do_not_touch Table B: named merchants, gith, guards, slaves, Bedai, the rails and the rush-crowd gates stay protected; place on a free rail | noncombat path: pay the bribe or talk your way through; talk path: papers, please - bribe or talk out, blades only if resisted |
| ENC-AR0513-01 | AR0513 | do_not_touch Table A: the single container stays; NOTE the owner dropped the Foundry golem group 2026-12-18 - this idea uses animated plate (already in the mod), not golems | noncombat path: the object can be redirected instead of destroyed; talk path: the smith apologises for the experiment; it is not hostile, it is lost |
| ENC-AR3013A-01 | AR3013A | do_not_touch Table A: the five containers per room stay (verify contents first) | one-shot; placement held off protected cells (search-map check pending, Q55) |
| ENC-AR3013B-01 | AR3013B | do_not_touch Table A: the five containers stay | noncombat path: fire smoke clears the nest without a fight |
| ENC-AR3013C-01 | AR3013C | do_not_touch Table A: the five containers stay | noncombat path: hand the ledger over and the foreman owes you; talk path: a hiding godsman will talk before he fights |
| ENC-AR3013D-01 | AR3013D | do_not_touch Table A: the five containers stay | noncombat path: feed the stray and it leaves; it is not a man-eater by default (stage-11 check) |
| ENC-AR1301-01 | AR1301 | the four special rooms are leave_alone (rubikon.md: AR13EN engineering room MODENG+MODMAZ, AR13FD Nordom, AR13FY MODMDO+Exit4 region, AR13WZ CBOSS+6 CHIGH); Q47 (which of the 64 rooms the cube quest paths through - all walkable candidates, the AR1300 script has no room list) and Q48 (MODMDO's 'major dome' meaning) open before placement | noncombat path: most rooms stay silent; the stray can be talked to (modron logic) |
| ENC-AR1700-01 | AR1700 | do_not_touch Table B: the eight dialog ghouls, the wounded troglodyte, 15 containers stay protected - place the envoy at the area's edge | noncombat path: talk only; leaving unharmed is the win; talk path: ghoul parley - territory, the wounded, the surface world |
| ENC-AR0108-01 | AR0108 | do_not_touch Table B: Anamoli and the collectors, the Southern Trap region and the secret door stay protected | one-shot; placement held off protected cells (search-map check pending, Q55) |
| ENC-AR2000-01 | AR2000 | do_not_touch Table B: the Horse Trigger region, Sohmien, the 5 doors, 14 containers (15 items) stay protected | noncombat path: the collector can be talked out of collecting the party |
| ENC-AR0903-01 | AR0903 | do_not_touch Table B: the villager and the fr0109 door stay protected; the live install's changes matter (stage-3 note) | noncombat path: talk/rumour only; talk path: layer rumours; a warning about the guardians |
| ENC-AR3004C-01 | AR3004C | Q49 (empty-dwelling semantics) open; no protected scenes listed for this shell in do_not_touch Table B | noncombat path: smoke the nest out |
| ENC-AR3007B-01 | AR3007B | Q49 open; night gate only; no protected scenes listed for this shell | one-shot; placement held off protected cells (search-map check pending, Q55) |
| ENC-AR3008A-01 | AR3008A | Q49 open; no protected scenes listed for this shell | noncombat path: talk; sheltering the lodger has consequences (stage-11 design); talk path: the lodger's news: who is hunting whom in the ward |
| ENC-AR3011A-01 | AR3011A | Q49 open; no protected scenes listed for this shell | one-shot; placement held off protected cells (search-map check pending, Q55) |
| ENC-AR0504-01 | AR0504 | do_not_touch Table B: the seven merchants and the shopper dialog families (help/neuter/angry/clueless) stay protected | noncombat path: talk only; talk path: the fixer describes the hunters - foreshadows the travel-group roll |
| ENC-AR0300-01 | AR0300 | HIGH: do_not_touch Table B protects the eight merchants, Dabus, the Dustmen presence, Grace/Morte - place on free floor away from stalls; safe distances UNKNOWN until playtested (Q55) | noncombat path: the crowd closes in; the muggers can be talked down |

**Two candidates carry elevated risk and are flagged for the owner:**

- **ENC-AR0300-01 (Marketplace flash-fight)** — AR0300 protects eight merchants, Dabus, the Dustmen
  presence and the Grace/Morte scenes (Table B). A crowd mugging is the highest-conflict proposal
  here; it is kept only because the area's verdict is `add_neutral` and the thugs can be talked
  down. If the owner prefers zero risk in the market, drop this one first.
- **ENC-AR1700-01 (Ghoul envoy)** — AR1700's eight dialog ghouls and the wounded troglodyte are
  protected (Table B). The envoy is designed as a dialogue extension placed at the area's edge,
  never a spawn among the eight; if that cannot be held in playtesting, drop it.

**What was checked and found clear:** the nine `add` rooms' containers/traps (Table A) are named in
each candidate's risks and kept untouched; the Rubikon rotation stays out of the four special
rooms (AR13EN/AR13FD/AR13FY/AR13WZ, all `leave_alone`); the dwelling proposals touch no protected
scene (no Table B entries exist for those shells — Q49 open); the Fortress of Regrets and the
Dream World receive no candidates at all (fixed story beats).