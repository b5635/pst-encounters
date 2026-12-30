# Caster spells: the list to pick from

| Status | in progress |
|---|---|
| Date | 2026-12-29 |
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
| 2502 Cone of Cold | 5 | 9 | the Ancient Skeleton Mage only | owner, 2026-12-28. Nobody has it since 2026-12-29. Cone from the caster, foes only; no `SELF_HIT` row. Cast in game by `XQCSAM` once, `catacombs.lua` [VERIFIED] |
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

### Allowed 2026-12-29

Owner-approved 2026-12-29. Every one up to level 5 has a caster except Cure Critical Wounds, which needs a living priest of level 9.
None has been cast by our scripts in game yet. Level 6-9 rows use the engine's minimum caster levels (12/14/16/18), and no
caster is that high.

| Spell | Level | From caster level | Use | Who | Notes |
|---|---|---|---|---|---|
| 1105 Halo of Lesser Revelation | 1 | 1 | attack | all | enemies in a 40-ft radius: +2 AC (easier to hit) for 20 s/level; no save; reveals invisible creatures |
| 1303 Prayer | 3 | 5 | buff | all | 60-ft aura: allies +1 attack, damage and saves, enemies -1; 5 s/level |
| 1401 Cure Serious Wounds | 4 | 7 | heal | the living | heals 17 hp |
| 1501 Cure Critical Wounds | 5 | 9 | heal | the living | heals 27 hp |
| 1601 Heal | 6 | 11 | heal | the living | restores all hp; cures blindness and disease |
| 2111 Shield | 1 | 1 | buff | all | AC 3 vs all attacks and +1 saves for 25 s/level; self |
| 2202 Black-Barbed Curse | 2 | 3 | attack | all | 4-16 piercing, no save |
| 2203 Black-Barbed Shield | 2 | 3 | buff | all | +2 AC and 1-6 melee damage to attackers; self |
| 2209 Pain Mirror | 2 | 3 | buff | all | next hit also damages hostiles within 10 ft; self |
| 2211 Strength | 2 | 3 | buff | all | touch; a fighter gains 1d8 STR, a mage 1d4, never up to 19; 1 hour/level. On an ally, before the fight |
| 2304 Cloak of Warding | 3 | 5 | buff | all | absorbs 3-12 + 1/level damage; 5 s/level |
| 2305 Elysium's Tears | 3 | 5 | attack | all | up to 10 meteors; 1-2 blunt + 1-4 fire each; 3-ft splash |
| 2307 Hold Undead | 3 | 5 | attack | the living, with no undead beside them | holds 1-3 undead up to caster level; 3+ HD get a save. Cast only at Morte or Vhailor (`PARTY_UNDEAD`); it takes the caster's own undead too |
| 2308 Tasha's Unbearable Derisive Laughter | 3 | 5 | attack | all | 30-ft radius; male living creatures with INT>4 save or -2 attack/AC/damage |
| 2406 Improved Strength | 4 | 7 | buff | all | touch; a mage gains 1d4+4 STR, more for a fighter, max 21; 5 s/level. On an ally, before the fight |
| 2504 Enoll Eva's Duplication | 5 | 9 | buff | bosses; currently XQCSAM only | target's next attacks and spells duplicate once; 60 s |
| 2506 Fire and Ice | 5 | 9 | attack | all | two 3-18 fire/cold blasts in a 30-ft radius; save half; does not hit the caster but does hit its side: `ALONE` |
| 2602 Globe of Invulnerability | 6 | 12 | buff | all | blocks 1st-4th level spells from entering; 5 s/level |
| 2604 Chain Lightning Storm | 6 | 12 | attack | all | 7-70 damage to hostiles; save half |
| 2701 Acid Storm | 7 | 14 | attack | all | 1-6 per 5 s/level in a 20-ft radius; save half |
| 2702 Blade Storm | 7 | 14 | attack | all | 1-8/level, THAC0 11, 10 yd/level radius; save half |
| 2704 Guardian Mantle | 7 | 14 | buff | all | physical attacks fail unless the attacker saves at -4; 50 s + 5 s/level |
| 2705 Stygian Ice Storm | 7 | 14 | attack | all | 8-64 cold, no save; confusion unless the target saves |
| 2802 Meteor Storm Bombardment | 8 | 16 | attack | all | 10-120 damage in a 50x50 ft area; save half |
| 2803 Deathbolt | 8 | 16 | attack | all | death, or 10-60 damage on a save |
| 2805 Power Word, Blind | 8 | 16 | attack | all | blinds up to 100 hp in a 15-ft radius |
| 2902 Conflagration | 9 | 18 | attack | all | 2-12 per 5 s; no save on the target, splash save half; `SELF_HIT` |
| 2905 Elysium's Fires | 9 | 18 | attack | all | 8 meteors, 5-20 damage each; save half |
| 2909 Power Word, Kill | 9 | 18 | attack | all | kills one creature of 120 hp or less, no save |
| 2912 Abyssal Fury | 9 | 18 | attack | all | opens a portal under one target and drags it into the Abyss |

The allowed Black-Barbed Shield is `2203`; `BDBBSHLD` is a separate level 4 resource with the same name.

## Not allowed

| Spell | Why |
|---|---|
| 1106 Protection from Evil | banned by the owner. It only works against evil attackers, which the party rarely is, and an evil skeleton has no business with it |
| 2505 Desert Hell | banned by the owner, 2026-12-29 |
| Cures, Blessing, Aid on undead | healing magic harms undead in AD&D, it does not mend them [INFERRED] |
| 2118, 2119, 2121, 2219, 2311 Scripture of Steel, Submerge the Will, Reign of Anger, Power of One, Zerthimon's Focus | Zerthimon's teachings, for githzerai |
| 2117, 2217, 2313 Seeking Flames, Ignus' Terror, Fiery Rain | Ignus' teachings [INFERRED: Ignus has all three] |
| 2310 Ax of Torment | only Trias has it |
| 2113 Missile of Patience | the game's joke spell |


