# Planescape Torment Encounters

New encounters for Planescape: Torment: Enhanced Edition. For now that means random ambushes, the way Baldur's Gate II does them. When you walk from one
of Sigil's street areas into another, there's a small chance someone jumps you on the way. You hear the "waylaid" sting
from BG2, the screen switches to a back street of the Hive, and you fight. Walk off the edge of the map and you're back
where you were.

## What's in it

- 10 new back-street maps, generated to look like PST's own Hive art.
- 11 ambush groups: knife gangs, Collectors who'd rather not wait for you to die, a hedge wizard with animated
  armour or elementals, Xaositect mobs, tiefling gangs, cranium rats and wererats led by a priest, a necromancer
  with skeletons, orog and planar bounty hunters, shadows and ghouls at night, and yuan-ti flesh traders.
- Groups aren't fixed lists. Each has a boss or two and a pool of followers, so the same group shows up a bit
  different from one fight to the next.
- People are PST's own bodies with new stats. The yuan-ti, orogs, skeletons and elementals use sprites from
  BG2:EE, the animated armour from IWD:EE.
- Casters only use spells PST already has.
- The tougher groups only show up once the Nameless One is high enough level, and some only come out at night.

## Options

- Rare, normal, frequent or very frequent ambushes (about 1 in 20, 1 in 10, 1 in 5 or 1 in 2 trips). Pick one.
  There's also "guaranteed", an ambush on every trip. That one is for testing.

## HD (PST:EE Forever only)

If you play with PST:EE Forever's HD art, there are two optional downloads:

- `pst_encounters-hd-areas.zip`: HD versions of the 10 ambush maps.
- `pst_encounters-hd-creatures.zip`: HD sprites for the golem and the yuan-ti.

Install this mod first, then unzip them into the game folder (next to `Torment.exe`). Forever picks them up on its own.
Without them, or without Forever, you get the normal maps and sprites.

The ported creatures have their floor shadows with or without Forever. Forever's lighting swaps them for its own
shadows, same as PST's creatures. New Forever builds already know about this mod. With an older one, install Forever
first so this mod can tell it which shadows to hide, or those creatures get two shadows.

## Forcing an ambush

For testing, screenshots or videos. Stand on any map outside a fight, open the console and enter:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",161)')
```

You get one ambush by that group, at any hour and any level, and then things go back to normal.

| Code | Group |
|---|---|
| 10 | Cutthroats |
| 20 | Collectors |
| 30 | Hedge wizard (31 animated armour, 32 earth elementals, 33 air elementals) |
| 50 | Xaositects |
| 60 | Rat swarm |
| 80 | Shadows |
| 90 | Ghouls |
| 130 | Yuan-ti flesh traders |
| 140 | Tieflings |
| 150 | Necromancer |
| 160 | Bounty hunters (161 orogs, 162 mixed company) |

To pick the map too, set `XQ_FORCEMAP` first, for example to 9501 for AR9501.

## Notes

- Ambushes never fire the first time you enter a street area, or while you're already fighting.
- Your attackers wait about three seconds before they turn hostile, long enough to read the line.
- You can't leave until every attacker is dead. Then walk off any open edge of the map.
- The BG2 sound and the BG2 creature sprites are included for personal use. They belong to Beamdog and Wizards of the
  Coast.
