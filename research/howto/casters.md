# Casters

Build and install steps are in [README.md](README.md). `python -I research/tools/roster.py` shows every caster's spells.

## Change what a caster casts

Edit its row in `CASTERS` in `modgen.py`:

```python
'XQHEDG': dict(attack={2107: 2, 2115: 1, 2207: 1}, buff={2111: 1}, heal={}, ally={2211: 1}),
```

`2107: 2` means Magic Missile, twice. 1xxx are priest spells (`SPPRxxx`), 2xxx wizard spells (`SPWIxxx`). The hundreds digit is the spell level.

- `attack`: cast at the nearest enemy in random order until used up. After that it fights by hand.
- `buff`: on itself, once each, at the start of the fight. Every buff takes a round in which it does not attack, so one is
  usual and two is for a boss.
- `ally`: Strength, Improved Strength or Aid (`ALLY_SPELLS`) on the fighter who stands beside it, before the fight. Leave it out
  if there is none. See [Buff an ally](#buff-an-ally).
- `heal`: on itself, under half its hp.
- `undead=True`: undead get no cures, Blessing or Aid. `pack=True` is for the cranium rat casters only.

Easier fight: lower the counts or take out the strongest attack spell. The CRE and its script both follow from this row.

Pick only from [caster_spells.md](../encounters/caster_spells.md). The build stops with a clear message at a spell that is not on the
list, is too high for the caster's level, is there twice when once is enough, or is not meant for that creature.
Protection from Evil and Desert Hell are banned. Hold Undead is cast only at Morte or Vhailor (`PARTY_UNDEAD`), and never by an
undead caster or one with undead beside it, because it holds them too. Change the row, never the check.

## Buff an ally

These are touch spells. Cast in a fight, the caster would run after a fighter who runs at the party. So they are cast before it:
in an ambush during the 3 seconds everybody stands still (`XQ_HOLD`), in the Undersigil while nobody is in sight. The other
components' casters cannot do it; the build stops.

1. Give the caster's row `ally={2211: 1}`.
2. Name the fighters in `ALLIES`, best first. Take creatures of the FIGHTER class with less than 18 strength: Strength gives them 1d8 but
   never 19. Improved Strength goes up to 21 and lasts 5 seconds a level.
3. Nothing else. In an ambush `beside()` puts one of them next to the caster, and the script names him by his code.

If the group rolls no such fighter, the spell is not cast. With two of the same code in the group the game may look at the
other one, who stands too far away; then it is not cast either.

## Change a caster's level

The `lvl` field does not change hp, AC, THAC0, xp or STR/DEX/CON. If you raise or lower a caster, update those numbers to
match a same-level caster already in the mod. For a level 9 wizard the 2e slots are 4/3/3/2/1; the mod's level 9 human
wizard benchmark is `XQHEDG2` (hp 36, AC 7, THAC0 18, xp 900, STR 9, DEX 15, CON 13). The 5th-level wizard choices now
are Fire and Ice (2506; it also hits the caster's own side, so `ALONE` keeps it until nobody of that side is in sight) and Enoll Eva's Duplication (2504; bosses only, currently `XQCSAM`), plus
Cone of Cold (2502; `XQCSAM` only). The engine gates wizard spells at caster level 12 for spell level 6, 14 for 7, 16
for 8 and 18 for 9; use those in `SPELL_LIST` so a caster cannot memorise a spell the engine will not cast.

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

They are made by `baf_caster` (ambushes), `baf_tomb_caster` (Mausoleum), `baf_hive_caster` (Hive), `baf_dust_caster`
(Dustmen), `baf_collector_caster` (Collectors), `baf_trash_caster` (Trash Warrens thugs) and `baf_cat_caster` (Catacombs).
The blocks at the front are `BAF_COMMON`, `TOMB_COMMON`, `HIVE_COMMON`, `DUST_COMMON`, `COLL_COMMON`, `TRASH_COMMON` and
the Catacombs' own. Try to solve it in the tables first. One cast looks like this, and it should stay like this:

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

## Dustman casters (component 13)

`DUST_GROUPS` lists the game's generic Dustman templates in groups that are one creature in everything carried over
(name, body, dialogue, stats, items, team and faction; checked against `cre_full.csv` at build time) and the level and
mage/priest codes of the copy made from the first template. The copy keeps the group's dialogue, name, body, gender and
items; only its class, level and memorised spells change. Plain Dustmen are level 1, the Dustman Guards (hp 7 and 8) are
level 2. `DUST_INI` names the INI sections changed: `orig x4, mage, priest` makes one in three a caster (`4` in
`tpa_dust()` is the number of plain copies). `DUST_ARE` also makes two of the six generic Dustmen placed in the Mortuary
yard (`AR0200`) fixed casters: the male `DUSTMB` at (1149,2990) becomes the mage `XQDM1` and
the female `DUSTFB` at (1166,3208) the priest `XQDP2`. Only the actor's CRE changes, so its place, facing and own scripts
stay; the four mourners and every other placed Dustman are left alone. The CRE's override is `baf_dust_caster`; the game's
own Dustman script stays in a lower slot for talk, patrol, running away and fighting by hand. `DUST_COMMON` takes the turn
on `AttackedBy`/`Help` before the game's script can start `Attack`, and sets the same side-effect globals as the game's own
scripts (`Mortuary_Alert` and the bar's area-scoped `0205_Angry`). The spells are in `CASTERS` like every other caster.
The four shared caster tests do not cover the Dustmen (they are neutral until the game's own script is attacked);
`dust_casters.lua` and `dust_casters_tb.lua` are their script checks.

## Collector mages (component 14)

`COLL_MAGES` holds the three level 2 variants and their spells; `COLL_TPL` is the game's generic `COLLECTH`, and
`tpa_collector()` changes `cre_file = collecth` in the 22 respawning sections in `COLL_AREAS` to
`xqcmag,xqcmg2,xqcmg3`. Each copy keeps the Collector's name, body, colour, items, saves and dialogue; only its class
(1 = mage), intelligence, level, combat script and memorised spells change. `baf_collector_caster` uses `COLL_COMMON`:
it stays neutral and does not cast until attacked, then does not call `Help` because the Collector's team is unaligned;
the game's per-section default script still sits below for patrol. The same override ends with the ordinary
`AttackReevaluate` fallback. Tests: `collector_mages.lua`, `collector_mages_tb.lua`, `collector_attack.lua` and
`collector_spawns.lua`.

## Catacombs casters (component 15)

`CAT_SPAWN`, `CAT_ARE_REPLACE`, `tpa_catacomb()` and `baf_cat_caster` make the Catacombs component's casters. The component
has its own skeleton copies and a Large Shadow from IWD `SUMSHAD` (hp 24, ac 7, thac0 17, level 4, 420 xp, ported body
0xEA20). The two bosses are level 9: the Ancient Skeleton Mage is a class 1 wizard on the Skeleton Monster body, unarmed,
with the 2nd edition level 9 wizard slots 4/3/3/2/1 filled with allowed spells (Shield, Magic Missile x2, Blindness;
Adder's Kiss, Ice Knife, Horror; Ball Lightning x3; Blacksphere; Enoll Eva's Duplication); the Ancient Skeleton Priest
is a class 3 priest on the Skeleton Warrior body with the allowed undead priest spells at levels 1-3 (Curse, three
Spiritual Hammer, two Call Lightning, Prayer; PST has no usable level 4 or 5 priest spell for the undead). Their `ai` is their
own code, their scripts are in `baf/cat`, and they are hostile from the start without the ambush or Mausoleum bookkeeping.
`catacombs.lua` is their test.
`SPELL_LIST` now allows 2401 Blacksphere and 2502 Cone of Cold only for `XQCSAM` (owner, 2026-12-28); neither has a
`SELF_HIT` row because Blacksphere takes all but friends and Cone of Cold only foes.

## Trash Warrens casters (component 16)

`TRASH_ARE`, `TRASH_CRE`, `TRASH_COMMON` and `baf_trash_caster` make the casters among the six replaced Trash Warrens
thugs in AR0108: `XQTWMG` (level 4 mage, Collector body, Blur, 2 Magic Missiles, Blindness, Ice Knife) and `XQTMPR`
(level 4 priest, male Hive dweller with red hair and brown clothes like the Trash thugs, Blessing, Curse, 2 Spiritual
Hammers, Cure Light Wounds). Both use the `TWTHUG1A` template's team, faction and ARE dialogue; only class, body,
stats, override script
and memorised spells differ. They stay neutral until attacked or called by another `THUGS` creature (the AR0108 thugs
can be talked to, so `TRASH_COMMON` has no spontaneous aggro). The game's own thug scripts stay in the area's slots
below the override for help, running and walking back. `baf_trash_caster` uses the Hive casters' spell blocks, so
attack spells stop under half hp and the priest heals itself there. On the Hive dweller bodies the four colour rows are
hair, main clothing, skin, accent (`XQTMPR` is 64, 77, 41, 199: red hair, the thugs' brown clothing and Hive skin; the
earlier note that row 2 was the top and row 3 the bottom had them swapped, which turned the skin blue or orange).

`XQVMAG` (Village Mage) is a mage like it on the game's `BVTHUG1` template, with Shield, 2 Magic Missiles, Adder's Kiss and Ice
Knife, so it has the village thugs' dialogue
(`DTHUGS1`) and the 0109 spawn scripts. `keepdlg=True` keeps that CRE dialogue, because `tpa_warrens()` puts it in the
three Buried Village INI spawns (`VILLAGE_THUGS`, AR0109's `thug1`..`thug3`): `cre_file = bvthugN,bvthugN,xqvmag`, so
the engine picks a thug two times in three. The three placed village thugs (BVTHUG5..7) are not changed. Tests:
`trash_casters.lua` (neutral, then the spells of the Trash Warrens mage and priest and the heal), `village_mage.lua`
(the Village Mage alone; now that both mages have Blindness, the second mage cannot blind an already blind party) and
`trash_warrens.lua` (actor counts in AR0108); the four shared caster tests do not cover these neutral casters.

## Alley mages (component 18)

`ALLEY_GANGS` and `tpa_alley()` put two new level 2 wizards into the Alley's gang spawn lists. `XQRAMAG` is the Razor
Angel Mage (Hive dweller male body, Razor Angel colours); `XQDAMAG` is the Darkalley Shiv Mage (townie wizard body,
Shiv colours). Both are class 1, intelligence 16, 10 hp, AC 8, THAC0 20 and 65 XP. `XQRAMAG` has Magic Missile and
Blindness memorised; `XQDAMAG` has Shield and Magic Missile.
`ALLEY_COMMON` in `alley_common()` is neutral until attacked or called (`AttackedBy`/`Help` or the area's
`0301_Good_Angry`/`0301_Bad_Angry` globals) and calls `Enemy`; `baf_alley_mage` adds the usual spell blocks while
hostile. The gang's own general and default scripts stay below. `baf_alley_mage` is the same spell-block builder as
the other neutral casters, so the shared caster tests are the regression tests for it; `alley.lua` checks both mage
kinds cast twice in the Alley itself.

## Undersigil casters (component 19)

The component's casters are the Lizardman Shaman (`XQLIZS`, level 5 priest), the Undersigil Clerics (`XQUCL1/2`, level 6
priests) and the male and female Undersigil Battlemages (`XQUBM1/2`, level 9 wizards). They are spawned by the
component's area tables; see [areas.md](areas.md#b9-undersigil). The battlemages use the level 9 Hedge Wizard Adept
benchmark (hp 36, AC 7, THAC0 18, xp 900, DEX 15, CON 13) and have different level 1-4 spell sets; the male opens with
Blur and the female with Shroud of Shadows. The male gives the marauder or raider beside him Strength while nobody is in sight.
Both have Fire and Ice in the 5th-level slot (`ALONE`). They have 13 spells each. Tests: `undersigil_casters_approach.lua` and `undersigil_casters_tb.lua`; the shared
`casters.lua` and `casters_own.lua` include them. `undersigil_casters_tb.lua` keys the shared "Undersigil Battlemage"
display name to 13.

## Curst casters (component 20)

`XQCOFF` is the Curst Officer: a level 9 wizard (hp 36, AC 7, THAC0 18, 3,250 xp, DEX 15, CON 13), the same benchmark as
the Hedge Wizard Adept, on the upper-class townie male body (0xF040) in brown and dark grey, skin PAL32 row 41
(lighter than the Mages' row 39; owner 2026-12-30). It has Shield, Magic
Missile x2, Blindness, Adder's Kiss, Ice Knife, Horror, Ball Lightning x2, Tasha's Unbearable Derisive Laughter, Confusion,
Force Missiles and Fire and Ice (4/3/3/2/1). `XQCRMA`, `XQCRMB` and `XQCRMC` are the Curst Mages: level 6 wizards (hp
24, AC 8, THAC0 19, 400 xp) on the Merchant body (0xF02A), with Shield, Magic Missile x2, Blindness and Ice Knife. They
are copied from `CRSTTHG`, `CRSTTHG2` and `CRSTTHG3` so each keeps one of the three Curst Thug dialogues. `XQCCAP` is
the single Curst Guard Captain: the game's `CRSTCAPT` template on the Curst Guard body (0xF009), grey armour (PAL32
row 85), level 12 cleric with class 3 and WIS 16, hp 65, AC 1, THAC0 11, one attack, 5,000 xp. It has Curse, Spiritual
Hammer x2, Call Lightning, Halo of Lesser Revelation, Blessing, Aid, Prayer, Cure Serious Wounds x2, Cure Critical
Wounds and Heal. The body has no casting animation. The spells are in `CASTERS` and memorised in the CREs like every
other caster. See [areas.md](areas.md#b10-curst).

The game's Curst guards and thugs are neutral until attacked, called or, for the guards, until they see the party;
`CURST_COMMON` in `baf_curst_caster()` takes that turn itself (and copies the AR0702 `ChangeTeam(Myself,49)`) so the
actor's own general/default scripts cannot start `Attack` before the first spell. The ordinary spell blocks follow,
gated on `Allegiance(Myself,ENEMY)`; they leave melee to the actor's scripts and, for the creatures made by
CreateCreature, to CRE default `0702GARD`. The Captain's extra blocks heal `LastHelp` when a team-49 or team-31 guard
calls for help and is under half hit points, using the same `heal` spells that also let it heal itself. Tests:
`curst_casters.lua` (the three kinds cast; the Captain heals a hurt guard that calls Help). See
[testing.md](testing.md).

## Wererat shamans (component 21)

`XQWSHM` is the new level 4 priest: the game's wererat (hp 25, AC 6, THAC0 17, 270 xp) with class 3 and WIS 16, blue
clothing. It has Blessing, Curse, Cure Light Wounds and two Spiritual Hammers (the level 4 priest's 3/2 slots). It is
neutral until the game's wererat scripts turn it hostile; `baf_wrat_caster()` wraps the usual spell blocks in
`Allegiance(Myself,ENEMY)` and has no fallback because the section's general/default scripts still fight by hand. It
keeps `DWERERAT`. See [areas.md](areas.md#b11-wererat-shamans). Test: `wererats.lua`.

## Wererat mages (component 22)

`XQWRMG` is the new level 5 wizard in Lothar's dungeon: the game's wererat (hp 25, AC 6, THAC0 17, 270 xp) with class
1, INT 16 and red clothing. It has Shield, Magic Missile x2 and Blindness; Adder's Kiss and Black-Barbed Curse; Ball
Lightning (the level 5 wizard's 4/2/1 slots). It is neutral until the actor's 0508WRAT script turns it hostile;
`baf_wrat_caster()` wraps the usual spell blocks in `Allegiance(Myself,ENEMY)` and has no fallback because that script
still fights by hand. It keeps `DWERERAT` and its wererat items. See
[areas.md](areas.md#b12-wererat-mages). Test: `wererat_mages.lua`.

## Escaped prisoners (component 24) and Dead Nations (component 25)

`XQEYUA` (level 10 priest): Blessing and Prayer, Curse, Halo, four Spiritual Hammers, two Cure Serious and a Cure Critical for itself.
`XQESOR` (level 9 mage): Shield, then ten attack spells up to Fire and Ice. `XQDNPR` and `XQDNMG` have the Catacombs' level 4 sets and only
cast while hostile. See [areas.md](areas.md#b14-escaped-prisoners).

## Pit Fiend (component 23)

`XQBPIT` in the Outlands, and `XQBPTF` in the attack on Fhjull, has Horror, Blindness, two Ball Lightnings, and Fire and Ice, then fights by hand. `baf_baat_caster()` is
the Undersigil's caster script with a shorter sight (`BAAT_SIGHT`) and Baator's own clean-up variable. It stays at its
spot until it sees the party. `XQBPTF` casts only after the party has hit one of the attackers. See [areas.md](areas.md#b13-baator-and-the-outlands). Tests: `baator_pitfiend.lua`, `baator_places.lua`.
