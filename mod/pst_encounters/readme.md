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
- One cranium rat in each swarm casts spells while the rest keep back. When it dies or runs out, they all rush you.
- Casters only use spells PST already has. They have a set number memorised, and once those are gone they fight by hand.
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

To test a certain encounter (v0.2 and later):

1. Load a game and stand on any map, outside a fight.
2. Open the console with Ctrl+Space. If nothing happens, add `SetPrivateProfileString('Program Options','Debug Mode','1')`
   to `Baldur.lua` in your Planescape: Torment documents folder and restart the game.
3. Paste one of these lines and press Enter.

You get one ambush by that group, at any hour and any level, and then things go back to normal.

Cutthroats:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",10)')
```

Collectors:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",20)')
```

Hedge wizard, any kind:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",30)')
```

Hedge wizard with animated armour:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",31)')
```

Hedge wizard with earth elementals:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",32)')
```

Hedge wizard with air elementals:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",33)')
```

Xaositects:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",50)')
```

Rat swarm:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",60)')
```

Shadows:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",80)')
```

Ghouls:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",90)')
```

Yuan-ti flesh traders:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",130)')
```

Tieflings:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",140)')
```

Necromancer:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",150)')
```

Bounty hunters, either kind:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",160)')
```

Bounty hunters, orog band:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",161)')
```

Bounty hunters, mixed company:

```
C:Eval('SetGlobal("XQ_FORCE","GLOBAL",162)')
```

To pick the map too, enter this first. The maps are 9501, 9502, 9503, 9505, 9506, 9507, 9509 and 9510.

```
C:Eval('SetGlobal("XQ_FORCEMAP","GLOBAL",9501)')
```

## Notes

- Ambushes never fire the first time you enter a street area, or while you're already fighting.
- Your attackers wait about three seconds before they turn hostile, long enough to read the line.
- You can't leave until every attacker is dead. Then walk off any open edge of the map.
- The BG2 sound and the BG2 creature sprites are included for personal use. They belong to Beamdog and Wizards of the
  Coast.
