# Creatures

Build and install steps are in [README.md](README.md). List every creature: `python -I research/tools/roster.py`.

Each creature is one `cre(...)` call in `research/tools/mapgen/modgen.py`:

```python
cre('XQCUT', 'Hive Cutthroat', 'THUGV1', anim=0xF006, hp=20, ac=7, th=18, lvl=3, st=15, dx=16, xp=85, wpn='IDAG1D6',
    loot=1)
```

## What the fields mean

| Field | Meaning |
|---|---|
| 1st: `'XQCUT'` | its code. Starts with `XQ`, 8 characters at most, used once |
| 2nd: `'Hive Cutthroat'` | the name the player sees |
| 3rd: `'THUGV1'` | template: the PST creature it is copied from. Everything not set here comes from it |
| `anim` | another body. Left out = the template's body |
| `hp`, `lvl`, `xp` | hit points, level, XP for killing it. Saving throws follow from the level (`SAVES`) |
| `ac`, `th` | armour class and thac0. **Lower is better** |
| `att` | PST's attack byte: 1-5 are that many attacks per round, 6-10 are 0.5-4.5 (`7` is 1.5). 1 if left out. The editor shows and sets attacks per round and writes this byte |
| `st`, `dx`, `co` | strength, dexterity, constitution |
| `wpn` | weapon, see below |
| `ai` | script. Left out = `XQMELEE`, walks up and hits (ambushes only, an optional part needs its own). A caster has its own code here |
| `loot` | 1 trinkets and coppers, 2 silver, 3 gold and scrolls, 4 a lot of coppers. Left out = nothing |
| `colors` | four palette numbers, see below |
| `keep=True` | keeps the template's weapon, items and abilities. **`wpn`, `loot`, `st`, `dx` and `co` do nothing then** |
| `rearm='ISWD2D8'` | with `keep=True`: swap the template's weapon for this one and keep the rest (the Pit Fiend) |
| `own=('st', 'dx', 'co')` | with `keep=True`: use the row's own values for these after all (the Marilith) |
| `extra=dict(res_fire=100)` | resistances the template does not have. Monsters have theirs in `GEAR`, see [below](#what-a-monster-is-immune-to) |
| `port=True` | the body is a BG2 or IWD sprite |
| `wanim` | the weapon drawn on some ported skeletons and yuan-ti: `S0` sword, `AX` axe, `MC` mace |
| `race`, `gen` | race and general type bytes. Copy them from a similar creature |
| `tomb=True`, `hive=...`, `ten=True`, `cat=True`, `tw=...`, `rav=True`, `alley=...` | only for the Mausoleum, the Hive casters, the Tenement of Thugs, the Catacombs, the Trash Warrens and village thugs, Ravel's Maze or the Alley of Dangerous Angles; never in ambushes |
| `keepdlg=True` | keep the template's dialogue; the creature still gets its own name and death variable (the Village Mage) |
| `keepname=True`, `keepdv=True` | keep the template's names or death variable (Krystall and Rotten William) |
| `mind=dict(cls=1, int=16)` | class (1 mage, 3 cleric) and intelligence or wisdom, when the template is a fighter (the Mercykiller casters) |
| `items=(...)` | add these items, one charge each, in inventory slots 1, 2, ... The Alley leaders use theirs; for a boss it is the loot. Only for somebody who comes once per save, `check.py` stops it for the rest |
| `alley=dict(cls=2, int=16)` | mark it as an Alley creature and set those class/skill bytes (Krystall is a fighter; the mages are wizards with intelligence 16) |
| `hold` | its hit can paralyse for this many seconds (the ghast) |

## How strong is strong?

PST's own people, hp / ac / thac0, from [cre_full.csv](../creatures/planescape/cre_full.csv):

| Who | hp / ac / thac0 |
|---|---|
| Hive Thug | 16 / 8 / 19 |
| Rotten William | 22 / 7 / 17 |
| Clerk's Ward Thug | 30 / 5 / 16 |
| Thug Boss | 60 / 5 / 13 |

A plain follower sits near the Hive Thug, a leader between Rotten William and the Thug Boss. Tougher ones wait for party leader
level 8 or 9. In the game the hp can be a bit higher than in the table, because the engine adds the constitution bonus. Strength 19 and 20 add
+7 and +8 damage, so be careful with those.

## Change a creature

Edit the numbers in its `cre(...)` line. Example, "the Hive Boss is too hard": `hp=36` to `hp=28`, `th=16` to `th=17`.
The same creature can come in several groups, so look at the last column of `roster.py`.

If the numbers in the game do not follow the table, look in `mod/editor_changes.json`. What the owner changed in `editor.bat` goes on top
of the table and wins.

## What a monster is immune to

A ported monster is built on PST's thug, so it only has what we give it. `GEAR` in `modgen.py` holds one row per monster: `imm` (the weapon it takes to
hurt it), `mind` (what does not work on it: sleep, charm, hold, fear, poison), `regen`, `wpn` (a weapon that burns or freezes) and resistances. The build stops when a ported
creature has no row and is not in `GEAR_NONE`.

They are worn items, as PST's own Cornugon and Shadow have them: `PLUS1IM`, `PLUS2IM` and `PLUS3IM` are the game's, the `XQI...` ones are ours and are
made in `lib/gear.tpa`. Nobody can see, steal or loot them. Take values from the original's CRE and ITM files and the 2nd edition book, and write the source in the row.

`python -I research/tools/gear_audit.py` reads the installed game and compares every creature with the table. `gear.lua` tries fear on seven of them in the game.

## Weapons

`IDAG` pierces, `IMAC` crushes, `ISWD` slashes. Put one of these dice after it:

`1D4 1D6 1D7 1D8 1D10 1D12 2D8 2D10 3D6 3D8 3D10 4D10`

So `ISWD1D8` is fine and `ISWD1D5` or `ISWD2D6` does not exist (`check.py` says so). Match the picture: knives pierce, clubs crush. The notes above
the first `cre(...)` say what each body holds.

## Colours

`colors=[a, b, c, d]` recolours a PST body. Copy a set from a creature with the same body and change one or two numbers. Look at the result:

```powershell
python -I research/tools/mapgen/pages.py
```

It writes `docs/pst_encounters/img/cre_<code>.png` for every creature.

- Leaders and casters should look different from their followers. Xaositects wear one odd colour each.
- Ported sprites ignore `colors`. The Collector body has nothing to recolour, and the Dustman body only its hair.

## Add a creature

1. Choose a body: a PST body ([pst_bodies.csv](../creatures/planescape/pst_bodies.csv)) or a sprite the mod already has. A new BG2 or IWD
   sprite is a bigger job: [sprites_and_sound.md](sprites_and_sound.md).
2. Copy the `cre(...)` line of the closest creature we have and change the code, name and numbers.
3. Is it a female PST body? It must be in `FEMALE_BODIES`, or it shouts with a man's voice.
4. Caster? Do [casters.md](casters.md#add-a-caster) too.
5. A creature in `cre(...)` alone never appears. Put it in a group ([groups.md](groups.md)) or an area ([areas.md](areas.md)).
6. Build, check, install. `roster.py <code>` must not say `nowhere`.

Do not use the bodies of named characters such as Mantuok or Hargrimm (owner). No dashes in names except Yuan-ti.

## Remove a creature

Take it out of every group, `TOMB` and `HIVE_CRE` first, then delete its `CASTERS` row and its `cre(...)` line. If you miss a place, the build stops or
`check.py` names it.
