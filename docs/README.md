# Website

This folder is the mod's website, served by GitHub Pages at https://b5635.github.io/pst-encounters/.

- [index.html](index.html) is the main page. It shows off the mod.
- [pst_encounters/](pst_encounters/) has a page for the ambushes, one for every area component, and
  [Development](pst_encounters/development.html): the editor, the ambush maps, how a map is made, the maps that were
  left out, and the sprite gallery. `maps.html`, `process.html` and `unused.html` only forward there.
- [editor/](editor/) shows the encounter editor and how to run it. `research/tools/editor/screenshots.py` retakes its pictures.
- [site/](site/) is the look of all of them: one stylesheet, one script, the fonts (both under the SIL Open Font License)
  and the red circle.
- The [sprite galleries](sprite_gallery/) show every Baldur's Gate II: EE and Icewind Dale: EE creature sprite
  the mod could use, plus the ones that were filtered out or are the wrong size. The sprites belong to the owners
  of those games.

Everything but the galleries is written by `research/tools/mapgen/pages.py`, so change the script and not the page.

| Script | Writes |
|---|---|
| `weblook.py` | the header, footer and shared pieces; `AREAS` is the list of area pages with their card on the main page; `ITEMS` names the loot |
| `webhome.py` | the main page, Development, the editor page and the forwards |
| `pages.py` | the ambushes, the creature cards, and everything else when you run it |
| `partpages.py`, `tombpage.py` | the area pages and the Mausoleum |

For the mod and how to install it, see the [main readme](../README.md).
