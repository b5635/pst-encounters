# PST encounters

Goal: a lore-friendly encounter and creature expansion for Planescape: Torment EE. New monsters come from
BG2:EE and IWD:EE with their sprites, sounds and stats. Humans and other humanoids are new CREs on PST's own bodies.
No spell is ported: every creature casts spells PST already has.

## Which page to read first

- **Changing the mod** (creature, fight, spell, area, script, text, install, release): [research/howto/README.md](research/howto/README.md).
  It has the steps, a table that says what to edit for each kind of request, and what to do when the request is vague. This is most requests.
- **Something is broken in the game**: [research/howto/pitfalls.md](research/howto/pitfalls.md).
- **Research** ("continue the project"): [research/HANDOFF.md](research/HANDOFF.md).

Short version: edit `research/tools/mapgen/modgen.py`, never the files it writes into `mod/pst_encounters/`. Then build, check, install.
`python -I research/tools/roster.py` lists every creature and group with its code.

Hard rules:

- **Phase lock.** This is about the research project. The mod in `mod/pst_encounters/` has passed gate G2 (owner, 2026-12-17), so changes to it
  that the owner asks for are fine. For everything else, do the phase named in `research/RESEARCH_STATUS.md` and nothing later, and write no mod code before the owner
  passes G2 in writing. Throwaway tests in the sandbox copy are allowed (PLAN.md stage 2).
- **Never write inside a game folder** (paths in `research/00_environment/game_versions.md`). The only game copy that
  may change is `sandbox/`. Exception: installing this mod in the owner's GOG install, next rule.
- **Always install after a change to the mod** (owner, 2026-12-26), without asking: run `modgen.py` and `check.py`, then
  `powershell -File research/tools/deploy.ps1 -Game 'C:\GOG Games\Planescape Torment - Enhanced Edition' -Component N`. N is the
  ambush frequency already in that folder's `WeiDU.log`; pass `-NoMausoleum` / `-NoHiveCasters` / `-NoTenement` /
  `-NoDustmanCasters` / `-NoCollectorMages` / `-NoCatacombs` / `-NoTrashWarrens` / `-NoRavelsMaze` / `-NoAlley` / `-NoUndersigil` / `-NoCurst` / `-NoWereratShamans` / `-NoWereratMages` / `-NoBaator` / `-NoEscapedPrisoners` / `-NoDeadNations` for each of 10-25 that is not in it.
  The script closes a running game: if Torment is running, ask first. Check `WeiDU.log` afterwards.
- **Always deploy and test** (owner, 2027-01-01): after the build and `check.py`, install as above and run the in-game test for
  what changed (the list below). Do not stop at unit tests and `check.py`.
- **Fights play naturally** (owner, 2026-12-27), in every video and every test of how a fight plays. Never change hit points, levels, stats or dice,
  the party's or the enemies' (no `PSTF_SetHp`). Refreshing spells, giving items and filling quick slots is allowed between fights, never
  during one. The party plays itself with PST:EE Forever's `PSTF_TBC_AUTOPARTY='2'`. Details: [research/howto/testing.md](research/howto/testing.md).
- **Only listed creatures.** BG2 and IWD creatures come only from
  [research/creatures/allowed_creatures.md](research/creatures/allowed_creatures.md). Recolors and using a sprite as another
  creature are fine. Only the owner adds to or removes from the list.
- **Never invent** stats, coordinates, page numbers or resource names. Every fact cites its file or book page and
  carries a label: VERIFIED, PARTIALLY VERIFIED, INFERRED, UNKNOWN, NOT APPLICABLE.
- Books and extracted book text stay local. Decoded game data, area maps, the sprite galleries and the mod's
  bundled ports and sounds (`mod/pst_encounters/ports/`, `mod/pst_encounters/sounds/`) are committed
  (owner, 2026-12-16 and 2026-12-20, who struck the "sounds and raw game files stay local" clause for the mod;
  see `.gitignore`). Notes are summaries in our own words.
- **Creature rules** (bugs players hit in v0.2; `check.py` fails on the first three):
  - Casters have their spells memorised in the CRE (`CASTERS` in `modgen.py`) and cast them with `HaveSpell(n)` + `Spell`, as
    PST's own Hargrimm does (`1500HARG.BCS`), so they run out. Never `ForceSpell` (needs no memorised spell, never runs out) or
    `ReallyForceSpell` (also skips the casting time). Keep `SetInterrupt(FALSE)` / `(TRUE)` round every cast.
  - Pick spells only from [research/encounters/caster_spells.md](research/encounters/caster_spells.md) (`SPELL_LIST` in `modgen.py`, which
    stops the build otherwise). Protection from Evil (owner, 2026-12-26) and Desert Hell (owner, 2026-12-29) are banned. The undead get no cures, Blessing or Aid.
  - A spell whose blast hits everyone (Call Lightning, Ice Knife, Force Missiles) gets a row in `SELF_HIT` in `modgen.py`, so it
    is cast only when the target is too far away for the blast to reach the caster. Before giving a caster a new
    spell, look it up in `D:\pst-ee-forever\docs\SPELL_AREAS.md`: "everyone" in the Takes column = needs a row.
  - Buffs for an ally (`ally` in `CASTERS`, `ALLIES`) are cast before the fight only, on a fighter who already stands beside the caster.
    In a fight the caster would run after him into melee.
  - No `See` in creature scripts: PST creatures only see what is in front of them, and casters whose target stood beside them ran up
    to melee. Use `SEES` in `modgen.py` (`LOS` + not invisible). No `Continue()` after `Enemy()`, and no timer between attack
    spells: `Spell` waits for the caster's round by itself.
  - A block that only does bookkeeping while the caster is hostile (`SetGlobal`, `Help`) ends in `Continue()`, or it costs the caster a script
    pass (16 ticks) before its first spell. Turn-based Forever took that for "chose nothing" and had the Hive casters hit first.
  - A CRE's gender must fit its body, not its template: the casting voice goes by it. A new female body goes into
    `FEMALE_BODIES` in `modgen.py`.
  - A creature that replaces one of the game's own faces the way the original did (the `:n` of its `spawn_point`, or the ARE
    actor's orientation; owner, 2026-12-26). `check.py` compares the Mausoleum's with the game. Pictures of it must show that facing too.
  - Test only what changed (owner, 2026-12-30): after a change to one creature or area, run that creature's or area's own tests from the list
    below and nothing else. The shared four, `research/tools/ingame/casters.lua`, `casters_own.lua`, `casters_approach.lua` and `rats.lua` (real time and
    turn-based; run lines in their headers), are only for a change to code that all casters share (`caster_blocks()`, `baf_caster()`, `SEES`,
    `SELF_HIT`), or for a creature that has no test of its own. For the Hive casters `hive_casters.lua` and `hive_casters_tb.lua`, and for
    the Collector mages also `collector_mages.lua`, `collector_mages_tb.lua` and `collector_attack.lua` (spawn list:
    `collector_spawns.lua`, in a copy with only this component); for the Catacombs also `catacombs.lua` and
    `catacombs_varg.lua`; for the Trash Warrens and village thugs also `trash_casters.lua` (AI and spells), `village_mage.lua` (the Village Mage on its own) and `trash_warrens.lua` (the AR0108 actor counts); for Ravel's Maze also `ravels_maze.lua` (the 13 wandering trigit sections and their six new creatures); for the Alley of Dangerous Angles also `alley.lua` (the two leaders, their item use and both gang mages); for the Undersigil also `undersigil_waves.lua` (the spawn points rotate, old waves are cleared), `undersigil_marilith.lua` (she comes once and attacks), `undersigil.lua` (the level-gated spawn tables in AR2000), `undersigil_creatures.lua` (every new creature code's name), `undersigil_casters_approach.lua` (its casters stay back and cast) and `undersigil_casters_tb.lua` (its casters in turn-based combat); the shared spell tests `casters.lua` and `casters_own.lua` include its three casters. For the Wererat shamans also `wererats.lua` and `wererat_spawns.lua` (the real spawn lists). For Curst also `curst.lua` (the AR0700/AR0701/AR0702 actor counts) and `curst_captain.lua` (the Captain in a natural fight at his post) and `curst_casters.lua` (the Officer, Mage and Captain cast; the Captain heals a hurt guard that calls for help). For the Wererat mages also `wererat_mages.lua` and, in the sandbox, `lothar.lua`. For the Tenement of Thugs `tenement.lua`, `tenement_recruits.lua` and `tenement_alarm.lua`. For the ambush groups `ambush_groups.lua` (every group over all 8 maps). For Baator and the Outlands also `baator.lua` (the AR1000 waves and the AR1100 squads), `baator_places.lua` (the Pillar and Fhjull) and `baator_pitfiend.lua` and `baator_pitfiend_tb.lua` (the Pit Fiend stays back and casts, real time and turn-based). For the escaped prisoners `escaped.lua` (the AR0708 actor counts) and `escaped_casters.lua`; for the Dead Nations `dead_nations.lua` (the AR1500 counts, the alarm, the casters and Acaste's hit) and `acaste_tb.lua` (turn-based: her hit costs exactly one turn).
- What a monster is immune to (weapons, sleep, charm, hold, fear, poison, elements) is in `GEAR` in `modgen.py`, with its source (owner, 2026-12-31). After a change there run
  `research/tools/gear_audit.py` on the install, and `gear.lua`.
- A new optional component gets a row in `PARTS` in `modgen.py` (the editor's modded filter reads it) and an entry in `partpages.py` (its website page) and in `AREAS` in `weblook.py` (the menu and its card on the main page).
- Put repeated work in a script under `research/tools/`. Run `python -I research/tools/check.py` before ending a session.
- `D:\pst-ee-forever` is a separate project: read it, do not change it. One exception (owner, 2026-12-18): Forever
  ships this mod's ported-creature shadow table. Whenever `research/tools/mapgen/ports.py` changes
  `mod/pst_encounters/lib/bamshadow.tsv` (new or dropped ports, a changed BAM, a different shadow entry), update Forever
  in the same session: copy the file to `D:\pst-ee-forever\data\bamshadow_mods.tsv`, run
  `python -I tools/sprite_depth/sprite_depth.py shadows` there, then `python -I -m pytest -q tests/tools/test_sprite_depth.py`.
  Touch nothing else in that repo. `check.py` fails while the two copies differ.
