# Hand-painted walk maps

Made with `walkpaint.bat` (repo root), which runs `research/tools/mapgen/walkpaint.py`.

- `<AREA>.png`: your painting of that map's walkable area. One pixel per search-map cell (a cell is 16 x 12 art
  pixels, so 80 x 80 for the 1280 x 960 maps). White (255) = walkable, black (0) = blocked. When it exists,
  `areagen.py` uses it in place of the generated walk map.
- `_ai/<AREA>.png`: a copy of the generated (AI) walk map, saved the first time a map is opened in the painter and
  never overwritten. It is what "Start from AI original" loads and what the yellow outline shows.
- `_trash/`: paintings you removed with "Delete my painting". Nothing here is deleted for good.

After saving a painting, press "Apply this map to the mod" in the painter (or run `walkpaint_apply.bat AR95xx`) to
rebuild that area, copy it into the mod and remake the maps page. "Apply all maps to the mod" rebuilds every map.

Maps listed in `OPT_OUT` in `research/tools/mapgen/mapset.py` are left out of the mod for now but keep their area
names, so their paintings stay matched and are used again if they go back in. The painter hides them until then.

To go back to the AI walk map: press "Delete my painting" in the painter (or move `<AREA>.png` out of this folder),
then run `walkpaint_apply.bat AR95xx` again.
