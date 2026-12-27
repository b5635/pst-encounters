# Casters

Build and install steps are in [README.md](README.md). `python -I research/tools/roster.py` shows every caster's spells.

## Change what a caster casts

Edit its row in `CASTERS` in `modgen.py`:

```python
'XQHEDG': dict(attack={2107: 2, 2115: 1, 2207: 1, 2213: 1}, buff={2102: 1}, heal={}),
```

`2107: 2` means Magic Missile, twice. 1xxx are priest spells (`SPPRxxx`), 2xxx wizard spells (`SPWIxxx`). The hundreds digit is the spell level.

- `attack`: cast at the nearest enemy in random order until used up. After that it fights by hand.
- `buff`: once, at the start of the fight.
- `heal`: on itself, under half its hp.
- `undead=True`: undead get no cures, Blessing or Aid. `pack=True` is for the cranium rat casters only.

Easier fight: lower the counts or take out the strongest attack spell. The CRE and its script both follow from this row.

Pick only from [caster_spells.md](../encounters/caster_spells.md). The build stops with a clear message at a spell that is not on the
list, is too high for the caster's level, is there twice when once is enough, or is not meant for that creature.
Protection from Evil is banned. Change the row, never the check.

## Add a caster

1. Make its `cre(...)` line ([creatures.md](creatures.md)). Set `ai` to **its own code**: `cre('XQNEW', ..., ai='XQNEW')`.
2. Use a body with a casting animation: `own art` in the `can_cast` column of [pst_bodies.csv](../creatures/planescape/pst_bodies.csv). Without one it still casts, but looks stiff.
3. Add a row with the same code to `CASTERS`. Copy a caster of about the same level.
4. Put it in a group as a boss, or in an area.
5. Add it to the lists in the tests: `LISTS` in `casters.lua`, `MAX` and `LIST` in `casters_own.lua`, `LIST` in `casters_approach.lua` (all in `research/tools/ingame/`).
   `MAX` is the number of spells it has in total.
6. Build, check, install, run the tests ([testing.md](testing.md)).

Changing the spells of an old caster also means updating those lists.

## Allow another spell

Ask the owner first. Then:

1. Read what it does: `python -I research/tools/spell_text.py SPWI207`.
2. Look it up in `D:\pst-ee-forever\docs\SPELL_AREAS.md`. If the "Takes" column says **everyone**, it also hits the caster and needs a row in
   `SELF_HIT`: the distance from which it is safe. Copy the value of a spell with the same radius.
3. Touch spell (range 1)? Add it to `TOUCH`.
4. It blinds, scares or confuses? Add it to `STATE_OF`, so it is not wasted on somebody who already has it.
5. Add it to `SPELL_LIST` (use, lowest caster level, highest or `None`, who), to `caster_spells.md`, and to `SPELLS` in `pages.py`.
6. Give it to a caster and run `casters.lua`.

Spells come from PST only. None are ported from BG2 or IWD.

## If you have to change the scripts

They are made by `baf_caster` (ambushes), `baf_tomb_caster` (Mausoleum) and `baf_hive_caster` (Hive). `BAF_COMMON`, `HIVE_COMMON` and
`TOMB_COMMON` are the blocks at the front. Try to solve it in the tables first. One cast looks like this, and it should stay like this:

```
IF
  LOS(NearestEnemyOf(Myself),40)
  !StateCheck(NearestEnemyOf(Myself),STATE_INVISIBLE)
  HaveSpell(2107)
THEN
  RESPONSE #100
    SetInterrupt(FALSE)
    FaceObject(NearestEnemyOf(Myself))
    Spell(NearestEnemyOf(Myself),2107)
    SetInterrupt(TRUE)
END
```

| Rule | What happens otherwise |
|---|---|
| `HaveSpell` + `Spell`, never `ForceSpell` or `ReallyForceSpell` | endless spells, or spells with no casting time |
| `SetInterrupt(FALSE)` and `(TRUE)` round every cast | most casts are lost |
| `LOS` + not invisible (`SEES`), never `See` | the caster does not notice somebody beside it and runs into melee |
| No `Continue()` after `Enemy()` | it walks into melee before the first spell |
| No timer between attack spells | it runs up to hit in the meantime. `Spell` waits for its round by itself |
| `AttackReevaluate(target,30)`, never `Attack`, in a caster | `Attack` runs until the target is dead, so it never casts again |
| A block that only sets a variable or calls `Help()` ends in `Continue()` | in turn-based mode it hits first instead of casting |

`check.py` catches several of these. After any script change run all caster tests.
