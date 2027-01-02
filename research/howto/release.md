# Website, readme and releases

## Which texts to update

| You changed | Also update |
|---|---|
| creature numbers, spells, groups | the website: `python -I research/tools/mapgen/pages.py` |
| loot on a boss | `ITEMS` in `weblook.py` if the item is new, `LOOT` in `webhome.py`, the website |
| a group added or removed, a new kind of enemy | `mod/pst_encounters/readme.md` and the website |
| the Mausoleum | `mausoleum_redo.md`, the readme, the website, `ROOMS` in `tombpage.py` |
| the spell list | [caster_spells.md](../encounters/caster_spells.md) |
| a decision by the owner | [decisions.md](decisions.md), and one line in the log of [RESEARCH_STATUS.md](../RESEARCH_STATUS.md) |
| the look of the editor | `python -I research/tools/editor/screenshots.py` |

`pages.py` writes all of `docs/` but the sprite galleries. Do not edit those pages by hand; [docs/README.md](../../docs/README.md) says which script writes what. Run the `humanizer` skill on everything players read.

## Make a release

Only when the owner asks for one. Pushing the tag publishes it for everybody.

1. Change `VERSION ~v0.3.0~` in `tp2()` in `modgen.py`. Build, check, install, test.
2. Run `pages.py` and look over the readme.
3. Commit and push.
4. Tag it with **exactly** the text of `VERSION`. The tag's message becomes the release notes:
   ```powershell
   git tag -a v0.3.1 -m "What changed, in plain words"
   ```
   ```powershell
   git push origin v0.3.1
   ```
5. GitHub builds the packages with WeiDU 2.49 and publishes them. It refuses when the tag and `VERSION` differ. See if it worked: `gh run list --limit 3`.

If creatures or maps were added, the two HD zips need a rebuild too (`hd_pack.py`). They live in `E:\pst-ee-forever-assets`, another repo. Ask the owner.
