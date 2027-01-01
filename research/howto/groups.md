# Ambush groups

Build and install steps are in [README.md](README.md). List the groups: `python -I research/tools/roster.py groups`.

## How an ambush works

1. The party walks straight from one Sigil street area into another (`SIGIL` lists the eight). Coming out of a building does not count, nor does the first visit
   to an area or a trip in `SAFE_TRIPS` (Lower Ward to Clerk's Ward and back), and nothing happens during a fight.
2. The game rolls the chance. If it hits, the party goes to a random ambush map.
3. The map's script picks a group by weight, then one of 3 fixed line-ups of that group for the leader's level.
4. The enemies stand still for 3 seconds, then attack. From then on a click on an open edge (travel cursor) takes the whole party back to where it was, enemies dead or not.

The 3 line-ups are rolled when you **build**, so the player's game holds fixed lists.

## A group in `G`

```python
grp(1, 'Cutthroats', 12, None,
    fl([('XQKNIF', 1, 6)], [('XQCUT', 3, 6), ('XQBRAV', 1, 6)], (2, 3), second=())),
```

`grp(id, name, weight, gate, flavours...)`

- weight: chance compared to the other groups. 12 comes twice as often as 6.
- gate: `None` always, `'night'` only at night, `'murder'` only while the game's `Murder` count is above `MURDER` (12; below that
  the group is left out of the draw and nothing takes its place), or a number: from that leader level on (7, 8 or 9). When the group cannot come, Cutthroats come in its place.

`fl(bosses, followers, size, second=..., always=..., grow=..., name=...)` is one version of the group. Groups with several pick one at random.

- An entry is `('CODE', weight, from level)` or `('CODE', weight, from level, up to level)`. The level is 6 (means 6 **or lower**), 7, 8 or 9 (means 9 and up).
- size: how many followers, lowest and highest.
- `second`: who can be the second boss. Left out = same as the bosses. `()` = never one.
- `always`: exactly one creature from this list on top.
- `grow`: extra followers at higher levels. Left out = `GROW`. Strong groups use `grow=ONLY9`.
- `casters`: at most this many casters; one too many becomes the first creature in the follower list. Left out = no limit.

Number of enemies = boss + maybe a second boss + `always` + size + grow, 10 at most (`MAXN`).

## Common changes

| Want | Change |
|---|---|
| Fewer or more enemies in one group | its size, for example `(2, 3)` to `(1, 2)` |
| Fewer or more in all groups at high level | `GROW` and `ONLY9` (level: extra followers) |
| Fewer second bosses | `SECOND` (level: chance from 0 to 1) |
| Group comes more or less often | its weight |
| A creature only from level 8 | the third value of its entry: `('XQSKF', 1, 8)` |
| Only at night | gate `'night'` |

Make sure level 6 has somebody: a group whose followers all start at 8 sends only its boss before that.

## Add a group

1. All its creatures must exist ([creatures.md](creatures.md)).
2. Add a `grp(...)` to `G` with an **unused id**. Next free: 18. Ids 4, 7, 10, 11 and 12 belonged to dropped groups, so do not reuse them.
3. Write a comment under it: why this group is on a Sigil street, with a book page or game file, or the label `INFERRED`.
4. Add the same reason to `WHY` in `research/tools/mapgen/pages.py` under that id, or the website shows the group without one.
5. Add its name and code to the `ValidateSet` and `$codes` in `research/tools/force_ambush.ps1`. The code is id * 10.
6. Update the number of groups in `mod/pst_encounters/readme.md`, plus its list of console codes.
7. Build, check, install, and force it once in the game ([testing.md](testing.md)).

## Remove a group

Delete its `grp(...)` and leave a comment with its id, the date and who decided. Keep group 1: it stands in for the others (`FALLBACK`).
Do steps 4 to 6 above in reverse. The website and `hd_pack.py` skip creatures no group uses.

## How often ambushes happen

The player picks this in the installer. To change it on the owner's PC, install another `-Component` with `deploy.ps1`:

| Component | Chance per trip |
|---|---|
| 0 rare | 5 % |
| 1 normal | 10 % |
| 2 frequent | 20 % |
| 3 very frequent | 50 % |
| 4 guaranteed, for testing | 100 % |

To change the numbers themselves, edit `xq_chance` and `xq_stay` in `tp2()` (together 100) and the texts 11 to 15 in `tra()`.
