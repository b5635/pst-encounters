# Planescape Torment Encounters

Random ambushes on the streets of Sigil, for Planescape: Torment: Enhanced Edition.

Walk from one street area to another and sometimes you get jumped on the way, like in Baldur's Gate II. You end
up in a Hive back alley and have to fight your way out. Once they're all dead, walk off the edge of the map and
you're back where you were.

**[Download](https://github.com/b5635/pst-encounters/releases/latest)** | [Website](https://b5635.github.io/pst-encounters/)

## What's in it

- 11 ambush groups: knife gangs, Collectors, a hedge wizard with animated armour or elementals, Xaositects,
  tieflings, cranium rats and wererats, a necromancer with skeletons, bounty hunters, shadows and ghouls, and
  yuan-ti flesh traders
- 8 new back-alley maps
- Tougher groups show up as you level, and some only come out at night
- Groups mix up their members, so the same gang isn't identical every time
- Optional: a tougher Mausoleum, with skeleton guardians, a skeleton priest and mage, a ghast, a necromancer, and two Bone Fiends at
  Strahan's side ([before and after](https://b5635.github.io/pst-encounters/pst_encounters/mausoleum.html),
  [watch a clip](https://www.youtube.com/shorts/-VniRwP0V60))
- Optional: about one in three of the Hive Thugs that respawn in the streets is a level 3 priest or wizard instead
  ([more](https://b5635.github.io/pst-encounters/pst_encounters/hive.html),
  [watch a clip](https://www.youtube.com/shorts/AIkZKpZfAzo))
- Optional: about one in three of the generic Dustmen who respawn in the Mortuary and Hive is a level 1 priest or wizard
  (the guards are level 2), and two of the generic Dustmen in the Mortuary yard are fixed casters; they keep the same
  dialogue, scripts and items ([more](https://b5635.github.io/pst-encounters/pst_encounters/dustmen.html))
- Optional: the Tenement of Thugs gains a level 5 Starved Dog mage in place of two veterans, and two bigger groups of
  weaker Starved Dog recruits in its empty rooms
  ([more](https://b5635.github.io/pst-encounters/pst_encounters/tenement.html))
- Optional: the generic Collectors that respawn in the Hive are level 2 mages, still in the Collector's robe
  ([more](https://b5635.github.io/pst-encounters/pst_encounters/collectors.html))
- Optional: six of the Trash Warrens' thugs are a level 4 mage, a level 4 priest or a level 5 bariaur brute, and one
  in three Buried Village thug spawns is a Village Mage
  ([more](https://b5635.github.io/pst-encounters/pst_encounters/trashwarrens.html))
- Optional: the Weeping Stone Catacombs gain skeletons and Large Shadows, a level 9 Ancient Skeleton Mage with a
  full level 9 wizard's spells (levels 1-5, including Blacksphere and Enoll Eva's Duplication), and a level 9 Ancient Skeleton
  Priest; the Varg packs sometimes field one instead,
  and the Underchamber's cranium rats become Skeleton Fiends
  ([more](https://b5635.github.io/pst-encounters/pst_encounters/catacombs.html))
- Optional: in Ravel's Maze, one in four wandering trigits can be a fire, air, earth, water or magma elemental, or a
  shambling mound
- Optional: Krystall and Rotten William in the Alley of Dangerous Angles are now level 6; Krystall carries Bone, Blood
  and Corpse Fly Charms, Rotten William Heart, Blood and Clot Charms, Murk and an Adder's Tear, and one in four Razor
  Angels and
  Darkalley Shivs is a level 2 mage
  ([more](https://b5635.github.io/pst-encounters/pst_encounters/alley.html))
- Optional: the Undersigil's spawn tables become level-gated encounters with the game's worms and fiends, beetles,
  lizardmen with a shaman, orogs, salamanders, minotaurs, a marilith and a black-clad human band
  ([more](https://b5635.github.io/pst-encounters/pst_encounters/undersigil.html))

## Install

1. Download the zip for your system from the [latest release](https://github.com/b5635/pst-encounters/releases/latest).
2. Unzip it into your game folder, next to `Torment.exe`.
3. Run `setup-pst_encounters` and pick how often you want ambushes: rare, normal, frequent or very frequent.
4. It also asks about the Mausoleum, the Hive casters, the Tenement of Thugs, the Dustman casters, the Collector mages, the Trash Warrens and village thugs, the Catacombs, Ravel's Maze, the Alley of Dangerous Angles and the Undersigil. Say yes or no to each, they work with or without the ambushes.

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
