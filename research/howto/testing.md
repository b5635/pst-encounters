# Testing in the game

Test in the GOG install, after `deploy.ps1`. Only one game can run at a time. If Torment is already running, ask: the owner or another chat may be using it.

## See one ambush

```powershell
research\tools\force_ambush.ps1 orog
```

Names: cutthroats, collectors, hedge, armour, earth, air, xaositects, rats, shadows, ghouls, yuanti, tieflings, bones, hunters, orog, mixed, mercykillers.
`bones` is the Necromancer. `-Map 9507` picks the map, `-Night` makes it night, `-Save 000700082` picks the save. The game stays open to play.

By hand in the game's console:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",161)')
```

The number is the group's id * 10, plus 1, 2 or 3 for one version of it. Every build prints the whole list. `XQ_FORCEMAP` with 9501 and so on picks the map.
`C:Eval` does nothing while the game's Debug Mode is off.

## Fights play naturally

Owner's rule, 2026-12-27, for every video and every test of how a fight plays:

- Never change hit points, levels, stats or dice, the party's or the enemies'. No `PSTF_SetHp`.
- Between fights you may refresh spells, give items and put them in the quick slots. Never during a fight.
- Use a real save. Jumping the party to the next room to skip the walk is fine.
- The party plays itself with `PSTF_TBC_AUTOPARTY='2'`, which uses spells, items, trip and block. `'1'` only attacks the nearest enemy.
- If the party loses, try again or improve the AI in PST:EE Forever (`docs/PARTY_AI.md` there).
- The enemies are hostile first. The party never jumps on a group that stands about peacefully.
- No Swarm Curse and no Fly Charm (`CFLYCHRM`) in the videos. `natural_clip.lua` takes the charm away before the fight.

`mausoleum.lua`, the four shared caster tests and the Hive, Dustman and Collector caster tests are script checks. They
raise hit points so that every caster lives long enough to use every spell. `alley.lua` is a script check too: it
lowers the copied leaders' hit points to reach their healing thresholds. Don't film with any of them or judge
difficulty by them.

## Automatic tests

They need PST:EE Forever with `lua=1` under `[dev]`. **The exact command is at the top of each file** in `research/tools/ingame/`. Run it from `D:\pst-ee-forever`.
For example:

```powershell
tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\casters_own.lua -Timeout 200 -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'casters_own: ok|TEST FAIL'
```

Run only the row of what you changed (owner, 2026-12-30).

| You changed | Run |
|---|---|
| numbers, names, groups | `ambush_groups.lua` (every group once, over all 8 maps: the right people come, turn hostile and act), or force the group once and look |
| code all casters share (`caster_blocks()`, `baf_caster()`, `SEES`, `SELF_HIT`), or a caster with no test of its own | `casters.lua`, `casters_own.lua`, `casters_approach.lua`, `rats.lua`, in real time and turn-based |
| the Mercykillers' `Murder` gate, `baf_area()`'s blocks | `mercykillers.lua` (real time) |
| leaving an ambush (`BAF_LEAVE`, `BAF_FLEE`, `GO_BACK`, the exits in `areagen.py`) | `flee.lua` (real time and turn-based; run line in its header) |
| Hive casters | `hive_casters.lua`, `hive_casters_tb.lua`. For the ratio: `hive_spawns.lua` |
| Tenement of Thugs | `tenement.lua` and `tenement_recruits.lua` (real time, save 000700032; no hit points or stats changed; `tenement.lua` with `with_ini.ps1 -Set 'gameplay.enemy_items=0'`), `tenement_sybil.lua` (script check, save 000700032, the same `with_ini`; it lowers the copied Sybil to reach her Blood Charm), `tenement_alarm.lua` (save 000000045) |
| Dustman casters | `dust_casters.lua`, `dust_casters_tb.lua` |
| Collector mages | `collector_mages.lua`, `collector_mages_tb.lua`, `collector_attack.lua`; for the spawn list `collector_spawns.lua` in a copy with only this component (no ambushes) |
| Catacombs | `catacombs.lua` (AR1402, AR1403, AR1404; the party is held, the Ancient Skeleton Mage is watched through all 13 memorised spells and the Ancient Skeleton Priest casts its own) and `catacombs_varg.lua` (AR1400's Varg spawn lists field one of the new creatures) |
| Trash Warrens and village thugs | `trash_casters.lua` (neutral, then the Trash Warrens mage and priest cast; the priest heals), `village_mage.lua` (the Village Mage casts its spells alone) and `trash_warrens.lua` (AR0108 actor counts) |
| Ravel's Maze | `ravels_maze.lua` (the six placed creatures, once each; the 13 `trig7`..`trig19` sections are nearly all trigits) |
| Alley of Dangerous Angles | `alley.lua` (the two leaders' stats, their Bone/Blood/Corpse Fly and Heart/Blood/Clot/Murk/Adder's Tear use, and both gang mages). Run it with `tools\with_ini.ps1 -Set 'gameplay.enemy_items=0' -Run { ... }` so Forever's enemy-items feature does not use the items before the script does |
| Undersigil | `undersigil_waves.lua` (the three sets of spawn points take turns and the last wave is cleared), `undersigil.lua` (the level-gated spawn tables in AR2000, run with a low-level save and with 000000990 for the level-9 pool), `undersigil_creatures.lua` (every new creature code's name), `undersigil_casters_approach.lua` (its three casters stay back and cast, real time) and `undersigil_casters_tb.lua` (the same casters in turn-based combat) and `undersigil_marilith.lua` (the boss stands at her place once from level 9 and attacks; with a low-level save nobody is there) |
| Curst | `curst.lua` (the AR0700/AR0701/AR0702 actor counts, in a save that has not visited Curst), `curst_captain.lua` (the Captain at his post, turn-based, nothing about the fight touched) and `curst_casters.lua` (the Officer, Mage and Captain cast; the Captain heals a hurt guard that calls for help) |
| Wererat shamans | `wererat_spawns.lua` (the real spawn lists of AR1600 bring shamans) and `wererats.lua` (the level 4 shaman stays neutral, casts its four spells, then heals itself under half hp) |
| Wererat mages | `wererat_mages.lua` (the level 5 mage stays neutral, then casts its seven spells) and `lothar.lua` (three mages and seven wererats in the real AR0508, in the sandbox) |
| Baator and the Outlands | `baator.lua` (the new creatures' names, the AR1000 waves over eight visits, the three groups placed there, the once-only AR1100 squads), `baator_places.lua` (the marilith at the Pillar, the pit fiend outside Fhjull's home and in the attack on him, both cutscenes) and `baator_pitfiend.lua` (the Pit Fiend stays back and casts; real time and turn-based) ; `baator_pitfiend_tb.lua` is the turn-based run |
| a new BG2/IWD sprite, or its row in Forever's `data/hitmat.2da` | `blood.lua` (hits the ones that are not flesh and reads the material Forever gives them) |
| `PORT_ARMOR` (hit sounds of the BG2/IWD sprites) | `hitsounds.lua` (hits one creature per sprite and listens for its HIT_03 file) |
| What monsters are immune to | `research/tools/gear_audit.py` (files of the install) and `gear.lua` (fear on seven monsters) |
| Escaped prisoners | `escaped.lua` (who stands in the real AR0708) and `escaped_casters.lua` (the Yuan-ti and the Sorceress use all their spells) |
| Dead Nations | `dead_nations.lua` (who stands in the real AR1500, the alarm after a hit, the casters' spells, Acaste's paralysis) |
| Mausoleum | `mausoleum.lua`. The necromancer: `mausoleum_necromancer.lua` |
| placed enemies | `placed.lua` |

A pass ends with `<name>: ok`, a failure with `TEST FAIL` and the reason. Say in your report which tests you ran and what they printed. If you ran none, say that.

## Before and after a test

- `itest.ps1` changes "Last Save" in `Baldur.lua` and the auto-save, and some tests change Forever's settings. Copy `Baldur.lua`, the auto-save and
  Forever's `pst_forever.ini` and `config_tool.ini` first, and put them back afterwards.
- The game remembers whether turn-based mode was on. Set it back too.
- The logs are overwritten at every start. Copy what you need.
- Mausoleum creatures kill themselves in a save where Strahan is dead. Use save 000700026.

## If no ambush comes

Check in this order: is the GOG game running and not the sandbox? Is a component from 0 to 4 in `WeiDU.log`? Was the area visited before (a first visit never counts)? Are both the
area you left and the one you entered among the eight in `SIGIL`? Buildings, AR0109 and AR0401 are not.
Was it a trip between the Lower Ward and the Clerk's Ward (`SAFE_TRIPS`)? Those are always safe.
