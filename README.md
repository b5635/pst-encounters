# Planescape Torment Encounters

Random street ambushes for Planescape: Torment: Enhanced Edition.

Every so often, when you walk from one of Sigil's street areas to another, somebody jumps you on the way, the
way it happens in Baldur's Gate II. You hear the "waylaid" sting, the screen cuts to a back street in the Hive,
and you fight. Win, walk off the edge of the map, and you're back where you were.

**[Download the latest release](https://github.com/b5635/pst-encounters/releases/latest)**

There's also a [website](https://b5635.github.io/pst-encounters/pst_encounters/) with every map, every encounter
and how the maps were made.

## What you'll run into

- **8 new back-street maps.** They were made with an image model trained on PST's own Hive and Ward art, so they
  sit next to the original areas without looking out of place.
- **11 kinds of ambush:** knife gangs, Collectors who'd rather not wait for you to die, a hedge wizard with
  animated armour or elementals, Xaositect mobs, tiefling gangs, cranium rats and wererats led by a priest, a
  necromancer with skeletons, orog and planar bounty hunters, shadows and ghouls at night, and yuan-ti flesh
  traders.
- **No two fights quite the same.** Each group has a boss or two and a pool of followers, so the same gang turns
  up a bit different each time.
- **Harder groups come later.** The tougher ones only appear once the Nameless One is high enough level, and some
  only come out at night.
- **Casters that run dry.** Enemy casters only use spells PST already has, with a set number memorised. Once those
  are gone they fight by hand. In a rat swarm one rat does the casting while the rest hang back, and when it dies
  or runs out, they all rush you.
- **A few new faces.** People use PST's own bodies with new stats. The yuan-ti, orogs, skeletons and elementals
  use sprites from Baldur's Gate II: EE, and the animated armour comes from Icewind Dale: EE.

A few ground rules: ambushes never happen the first time you enter a street area or while you're already in a
fight, your attackers give you about three seconds to read their line before they turn hostile, and you can't
leave until every one of them is dead.

## Installing

You need Planescape: Torment: Enhanced Edition. The installer won't run on any other game.

1. Grab the file for your system from the [latest release](https://github.com/b5635/pst-encounters/releases/latest):
   `win-`, `mac-` or `lin-pst_encounters-<version>.zip`. If you use Project Infinity, take the `.iemod` instead.
2. Unzip it into your game folder, the one with `Torment.exe` in it.
3. Run `setup-pst_encounters.exe` on Windows, `setup-pst_encounters.command` on macOS, or `./setup-pst_encounters`
   from a terminal on Linux.
4. Pick how often you want to be ambushed:
   - Rare: about 1 trip in 20
   - Normal: about 1 in 10
   - Frequent: about 1 in 5
   - Very frequent: about 1 in 2
   - Guaranteed: every single trip. This one is meant for testing, not for playing.

## PST:EE Forever

The mod works with or without PST:EE Forever. The ported creatures get
proper floor shadows either way. Recent Forever builds already know about this mod. If yours is older, install
Forever first so this mod can tell it which shadows to hide, otherwise those creatures end up with two.

If you play with Forever's HD art, there are optional HD versions of the ambush maps and of some of the ported
creatures. The [HD section of the mod's readme](mod/pst_encounters/readme.md#hd-pstee-forever-only) explains
how to install them.

## Uninstalling

Run the setup program from your game folder again and choose to uninstall. It's best to do this from a save
where you're not in the middle of an ambush, since the ambush maps go away with the mod.

## Testing a particular ambush

You can force any of the eleven groups, and pick the map, from the game's console. The commands are listed in
[the mod's readme](mod/pst_encounters/readme.md#forcing-an-ambush).

## What's new

Each version's changes are on the [releases page](https://github.com/b5635/pst-encounters/releases). Found a
bug or something that feels off? [Open an issue](https://github.com/b5635/pst-encounters/issues).

## Credits

- The "waylaid" sound and the Baldur's Gate II and Icewind Dale creature sprites belong to Beamdog and Wizards of
  the Coast. They're included for personal use.
- The installer is [WeiDU](https://github.com/WeiDUorg/weidu). The release packages follow the layout of
  InfinityTools' [WeiduModPackager](https://github.com/InfinityTools/WeiduModPackager).
- File format details come from the Gibberlings3 [IESDP](https://github.com/Gibberlings3/iesdp).

## Poking around the repo

If you want to look under the hood: the mod itself is in [`mod/pst_encounters/`](mod/pst_encounters/), the
website is in [`docs/`](docs/), and [`research/`](research/) holds the notes and scripts it was all built with
([`research/HANDOFF.md`](research/HANDOFF.md) is the place to start). Pushing a `v*` tag builds the release
packages automatically.
