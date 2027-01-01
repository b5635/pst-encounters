# Planescape Torment Encounters

Random ambushes on the streets of Sigil, for Planescape: Torment: Enhanced Edition.

Walk from one street area to another and sometimes you get jumped on the way, like in Baldur's Gate II. You end
up in a Hive back alley and have to fight your way out. Once they're all dead, walk off the edge of the map and
you're back where you were.

**[Download](https://github.com/b5635/pst-encounters/releases/latest)** | [Website](https://b5635.github.io/pst-encounters/)

## What's in it

- 12 ambush groups: knife gangs, Collectors, a hedge wizard with animated armour or elementals, Xaositects,
  tieflings, cranium rats and wererats, a necromancer with skeletons, bounty hunters, shadows and ghouls, and
  yuan-ti flesh traders
- 8 new back-alley maps
- Tougher groups show up as you level, and some only come out at night
- Groups mix up their members, so the same gang isn't identical every time

## Optional parts

The installer asks about each of these on its own. They work with or without the ambushes. The levels are roughly what our own saves had in each place.
Each name links to a page with the map, who was there before and who you meet now.

| Part | Nameless One's level | What changes |
| --- | --- | --- |
| [Mausoleum](https://b5635.github.io/pst-encounters/pst_encounters/mausoleum.html) | 3-4 | Armed skeletons, guardians, two priests, a mage, a ghast and two Bone Fiends in place of plain skeleton workers |
| [Hive casters](https://b5635.github.io/pst-encounters/pst_encounters/hive.html) | 3+ | One Hive Thug in three is a priest or a wizard |
| [Dustman casters](https://b5635.github.io/pst-encounters/pst_encounters/dustmen.html) | 3+ | One nameless Dustman in three casts a spell or two |
| [Collector mages](https://b5635.github.io/pst-encounters/pst_encounters/collectors.html) | 3+ | The nameless Collectors are level 2 mages, and still peaceful |
| [Alley of Dangerous Angles](https://b5635.github.io/pst-encounters/pst_encounters/alley.html) | 3-5 | Both gang leaders are level 6 with one-use charms, and one gang member in four is a mage |
| [Tenement of Thugs](https://b5635.github.io/pst-encounters/pst_encounters/tenement.html) | 6-8 | Two Starved Dog Veterans are mages, and two empty rooms hold six recruits each |
| [Trash Warrens and village thugs](https://b5635.github.io/pst-encounters/pst_encounters/trashwarrens.html) | about 6 | Two mages, two priests and two bariaur brutes among the thugs, and sometimes a mage in the Buried Village |
| [Catacombs](https://b5635.github.io/pst-encounters/pst_encounters/catacombs.html) | 6-7, more for the crypts | Two empty crypts get undead and a level 9 boss each, and Skeleton Fiends replace three rats |
| [Dead Nations](https://b5635.github.io/pst-encounters/pst_encounters/deadnations.html) | about 7 | Four of the 17 nameless skeletons are priests or mages, and Acaste can paralyse you |
| [Wererat shamans](https://b5635.github.io/pst-encounters/pst_encounters/wererats.html) | about 7 | One wererat in four in the Warrens of Thought is a priest |
| [Wererat mages](https://b5635.github.io/pst-encounters/pst_encounters/wereratmages.html) | about 8 | Three of the ten wererats in Lothar's dungeon are mages |
| [Undersigil](https://b5635.github.io/pst-encounters/pst_encounters/undersigil.html) | 8+ | Beetles, lizardmen, orogs, salamanders, minotaurs and humans join the worms and Trelons, and one marilith waits from level 9 |
| [Ravel's Maze](https://b5635.github.io/pst-encounters/pst_encounters/ravel.html) | 11-12 | Five elementals and a shambling mound, one of each, and now and then another among the trigits |
| [Curst](https://b5635.github.io/pst-encounters/pst_encounters/curst.html) | 12-13 | Some guards in the town and its prison are mage officers, and a captain guards Vhailor |
| [Escaped prisoners](https://b5635.github.io/pst-encounters/pst_encounters/escaped.html) | 12-13 | Nine escaped prisoners, among them a minotaur, a yuan-ti priest and a sorceress, in place of four Trelons |
| [Baator and the Outlands](https://b5635.github.io/pst-encounters/pst_encounters/baator.html) | 14 | Horned devils and fire elementals join the fiends, a marilith waits at the Pillar of Skulls, a pit fiend comes for Fhjull |

## Install

1. Download the zip for your system from the [latest release](https://github.com/b5635/pst-encounters/releases/latest).
2. Unzip it into your game folder, next to `Torment.exe`.
3. Run `setup-pst_encounters` and pick how often you want ambushes: rare, normal, frequent or very frequent.
4. Say yes or no to each of the optional parts.

Needs the Enhanced Edition. Works with PST:EE Forever. To uninstall, run the setup again and choose uninstall.

## The editor

![The Buried Village in the editor, with spawn zones on the map](docs/editor/img/area.jpg)

The repo comes with the tool we use to work on the mod. It shows every area of the game and where its enemies spawn, and
you can place enemies from the game or the mod, or change the stats and spells of the mod's creatures.

| Place enemies | Change stats and spells |
| --- | --- |
| ![Placing a Hive Cutthroat](docs/editor/img/place.jpg) | ![Editing the Hedge Wizard](docs/editor/img/edit.jpg) |
| Look up any creature | See who spawns where |
| ![Fhjull's stats and items](docs/editor/img/game.jpg) | ![Dustman Guard spawn points](docs/editor/img/spotlight.jpg) |

[More screenshots and how to run it](https://b5635.github.io/pst-encounters/editor/)

## Contribute

Make your change in the editor and send a pull request with `mod/editor_changes.json`, or open an
[issue](https://github.com/b5635/pst-encounters/issues) with your idea. The
[editor page](https://b5635.github.io/pst-encounters/editor/#contribute) has the details.

## Bugs

Open an [issue](https://github.com/b5635/pst-encounters/issues). The [mod's readme](mod/pst_encounters/readme.md)
has console commands for forcing a specific ambush if you want to test one.

## Credits

The "waylaid" sound and the Baldur's Gate II and Icewind Dale sprites belong to Beamdog and Wizards of the Coast.
Installed with [WeiDU](https://github.com/WeiDUorg/weidu).
