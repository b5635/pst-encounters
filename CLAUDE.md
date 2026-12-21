# PST encounters

Goal: a lore-friendly encounter and creature expansion for Planescape: Torment EE. New monsters come from
BG2:EE and IWD:EE with their sprites, sounds and stats. Humans and other humanoids are new CREs on PST's own bodies.
No spell is ported: every creature casts spells PST already has.

Start every session with [research/HANDOFF.md](research/HANDOFF.md). It says what to read and what to do next.

Hard rules:

- **Phase lock.** Do the phase named in `research/RESEARCH_STATUS.md` and nothing later. No mod code before the owner
  passes gate G2 in writing. Throwaway tests in the sandbox copy are allowed (PLAN.md stage 2).
- **Never write inside a game folder** (paths in `research/00_environment/game_versions.md`). The only game copy that
  may change is `sandbox/`.
- **Only listed creatures.** BG2 and IWD creatures come only from
  [research/creatures/allowed_creatures.md](research/creatures/allowed_creatures.md). Recolors and using a sprite as another
  creature are fine. Only the owner adds to or removes from the list.
- **Never invent** stats, coordinates, page numbers or resource names. Every fact cites its file or book page and
  carries a label: VERIFIED, PARTIALLY VERIFIED, INFERRED, UNKNOWN, NOT APPLICABLE.
- Books and extracted book text stay local. Decoded game data, area maps, the sprite galleries and the mod's
  bundled ports and sounds (`mod/pst_encounters/ports/`, `mod/pst_encounters/sounds/`) are committed
  (owner, 2026-12-16 and 2026-12-20, who struck the "sounds and raw game files stay local" clause for the mod;
  see `.gitignore`). Notes are summaries in our own words.
- Put repeated work in a script under `research/tools/`. Run `python -I research/tools/check.py` before ending a session.
- `D:\pst-ee-forever` is a separate project: read it, do not change it. One exception (owner, 2026-12-18): Forever
  ships this mod's ported-creature shadow table. Whenever `research/tools/mapgen/ports.py` changes
  `mod/pst_encounters/lib/bamshadow.tsv` (new or dropped ports, a changed BAM, a different shadow entry), update Forever
  in the same session: copy the file to `D:\pst-ee-forever\data\bamshadow_mods.tsv`, run
  `python -I tools/sprite_depth/sprite_depth.py shadows` there, then `python -I -m pytest -q tests/tools/test_sprite_depth.py`.
  Touch nothing else in that repo. `check.py` fails while the two copies differ.
