# Caster spells: the list to pick from

| Status | in progress |
|---|---|
| Date | 2026-12-28 |
| Built from | PST:EE's SPL files and their own descriptions (`spl_effects.py`), `cre_full.csv` (who has a spell), Forever's `SPELL_AREAS.md`, tests in game |
| Done when | the owner agrees with the list |

New casters pick their spells here. The same list is `SPELL_LIST` in `modgen.py`: the build stops at a spell that is not on it, and
the editor only offers these. To add one, cast it with `casters.lua` or the component's own test, then add it in both places.

## Allowed

| Spell | Level | From caster level | Who | Notes |
|---|---|---|---|---|
| 1103 Curse | 1 | 1 | all | -1 to hit and saves for 30 s, no save. Does not add up, so one each |
| 1204 Spiritual Hammer | 2 | 3 | all | the priests' standard attack |
| 1301 Call Lightning | 3 | 5 | all, outdoors | hits everyone near: `SELF_HIT` |
| 2107 Magic Missile | 1 | 1 | all | never misses, no save. The best basic attack |
| 2115 Blindness | 1 | 1 | all | save negates. One each, not at somebody already blind |
| 2101 Chromatic Orb | 1 | 1 to 5 | all | see below. From level 6 it knocks out, from 7 it paralyses for 30 to 100 s, from 10 it turns to stone |
| 2201 Adder's Kiss | 2 | 3 | all | acid, no save |
| 2207 Ice Knife | 2 | 3 | all | needs an attack roll, hits everyone near: `SELF_HIT` |
| 2213 Horror | 2 | 3 | all | save negates. Not at somebody already fleeing |
| 2218 Infernal Orb | 2 | 3 | tieflings | fire, attack roll at +3 |
| 2212 Swarm Curse | 2 | 3 | cranium rats | vermin; stops the party's casters |
| 2301 Ball Lightning | 3 | 5 | all | save for half |
| 2309 Vampiric Touch | 3 | 5 | necromancers | touch, so only in melee reach |
| 2402 Confusion | 4 | 7 | all | save negates |
| 2405 Force Missiles | 4 | 7 | all | hits everyone near: `SELF_HIT` |
| 2401 Blacksphere | 4 | 7 | the Ancient Skeleton Mage only | owner, 2026-12-28. Aimed, radius 480 px (360 up to level 9), all but friends; no `SELF_HIT` row because the caster and its friends are safe. Cast in game by `XQCSAM` twice, `catacombs.lua` [VERIFIED] |
| 2502 Cone of Cold | 5 | 9 | the Ancient Skeleton Mage only | owner, 2026-12-28. Cone from the caster, foes only; no `SELF_HIT` row. Cast in game by `XQCSAM` once, `catacombs.lua` [VERIFIED] |
| 1101 Blessing | 1 | 1 | the living | needs friends nearby |
| 1201 Aid | 2 | 3 | the living | +1 to hit and saves, up to 8 hp |
| 2102 Armor | 1 | 1 | the living | sets AC 6, so only for AC 7 or worse |
| 2216 Blur | 2 | 3 | all | -3 to be hit. Better than Armor once they can cast it |
| 2408 Shroud of Shadows | 4 | 7 | dark mages | the template's own spell (`CHOSMAGE`) |
| 1102, 1202 Cure Light, Moderate Wounds | 1, 2 | 1, 3 | the living | on itself under half hp |

### Chromatic Orb misses a lot, and that is the spell

It needs an attack roll, and then a save against spells cancels all of it, damage too. Cast in game on 2026-12-26 [VERIFIED]:

| Who | Orbs | Missed | Saved | Landed |
|---|---|---|---|---|
| Cranium rat casters (level 3, thac0 16) at the Nameless One | 60 | 35 | 14 | 11 (18 %) |
| The Nameless One at them | 32 | 0 | 10 | 22 (69 %) |

Same spell, same code: the player has the better thac0 and saves. So give it as one spell among others, next to Magic Missile.

## Not allowed

| Spell | Why |
|---|---|
| 1106 Protection from Evil | banned by the owner. It only works against evil attackers, which the party rarely is, and an evil skeleton has no business with it |
| Cures, Blessing, Aid on undead | healing magic harms undead in AD&D, it does not mend them [INFERRED] |
| 2202, 2203 Black-Barbed Curse and Shield | the seeds and branches of Ravel's maze, says the spell |
| 2118, 2119, 2121, 2219, 2311 Scripture of Steel, Submerge the Will, Reign of Anger, Power of One, Zerthimon's Focus | Zerthimon's teachings, for githzerai |
| 2117, 2217, 2313 Seeking Flames, Ignus' Terror, Fiery Rain | Ignus' teachings [INFERRED: Ignus has all three] |
| 2310 Ax of Torment | only Trias has it |
| 2113 Missile of Patience | the game's joke spell |

## Maybe later

Not cast by our creatures yet, so not on the list: 2111 Shield, 2304 Cloak of Warding, 2305 Elysium's Tears, 1303 Prayer,
1401 Cure Serious Wounds.
