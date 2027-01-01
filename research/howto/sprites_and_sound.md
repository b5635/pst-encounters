# Sprites and sound

Build and install steps are in [README.md](README.md).

## Which sprites may be used

- Every body PST has: [pst_bodies.csv](../creatures/planescape/pst_bodies.csv). Not those of named characters.
- BG2 and IWD sprites from [allowed_creatures.md](../creatures/allowed_creatures.md) and no others. People are always PST bodies.

The ones already in the mod are in `PORTS` in `research/tools/mapgen/ports.py`. Using one of those for another creature needs no port: set `anim` and `port=True`.

## Add a BG2 or IWD sprite

1. Find its row in the allowed list and its animation id.
2. Add a row to `PORTS` in `ports.py`: `0xE700: ('MNO1', 'OROG', 'bg2ee')` is id, BAM prefix, name, game.
3. Run `python -I research/tools/mapgen/ports.py`. It fills `mod/pst_encounters/ports/` and moves the shadow. A sound whose name PST already uses is skipped.
4. Add its armour code to `PORT_ARMOR` in `modgen.py` (1 leather, 2 plate, 3 stone, 4 bone, 5 hide, 6 spirit, 7 metal, 9 shadow, 10 fire). Without it, hits make no sound. The build stops if it is missing. Code 6 (spirit) is silent: its HIT_01G..HIT_04G files are 367-byte WAVCs (16 KB uncompressed). The build refuses it. A creature that should sound like PST's own shadows uses 9, and so do the air and water elementals; a fire elemental uses 10 (PST's Ignus).
5. Does it hold a weapon that is a separate layer? Then the creature needs `wanim`, or its hands are empty. Skeletons `MSKT` have no mace, and `MSKB` has no layer at all.
6. Add a picture row to `PORTED` in `cresprites.py`.
7. Sync the shadow table, below.

## Shadows and Forever

`ports.py` writes `mod/pst_encounters/lib/bamshadow.tsv`. PST:EE Forever has a copy, and `check.py` fails while the two differ.
This is the only thing you may change in that repo:

```powershell
Copy-Item mod/pst_encounters/lib/bamshadow.tsv D:\pst-ee-forever\data\bamshadow_mods.tsv
```

Then, in `D:\pst-ee-forever`:

```powershell
python -I tools/sprite_depth/sprite_depth.py shadows
```

```powershell
python -I -m pytest -q tests/tools/test_sprite_depth.py
```

## Good to know

- PST bodies take `colors`. Ported ones do not.
- A recoloured copy of a BAM under a new name loses Forever's HD version, which goes by the BAM's name. Use `colors`.
- `bam.py` scrambles compressed frames in its previews. For a picture use `pages.py` or the editor.
- The HD sprites and maps are separate downloads (`hd_sprites.py`, `hd_pack.py`), kept in `E:\pst-ee-forever-assets`. `hd_pack.py --import` can delete other files there, so ask first.
- The ambush sound is `mod/pst_encounters/sounds/XQWAYLAY.WAV`. It is already 8.5 dB louder than the original.
- An area script plays sounds with `PlaySoundNotRanged`. The ordinary `PlaySound` depends on a place on the map, and an area has none.
- The casting voice follows the gender in the CRE. For a female body see `FEMALE_BODIES` in [creatures.md](creatures.md#add-a-creature).
- Blood and sparks belong to Forever (`data/hitmat.2da`), not to this mod. Changing them needs the owner's OK.
- A ported animation id has no RESDATA material that Forever reads: Forever needs its own ANIM row for the id in `data/hitmat.2da`, or it counts the creature as FLESH and it bleeds. The mod's `armor` code is for the engine's hit sound, not that lookup.
