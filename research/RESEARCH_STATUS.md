# Research status

**Phase: A, research.** Next gate: G1 (the owner reads the research summary). Stages are explained in [PLAN.md](PLAN.md).

Task states: `todo`, `next`, `doing`, `done`, `blocked`.

## Next concrete tasks

1. Stage 1.1 and 1.2: `are.py` and `spawn.py`, checked on AR0400 (32 ARE actors, 66 INI sections).
2. Stage 0.1: make the sandbox copy and prove that it keeps its own saves.
3. Stage 2.1: port test with one IWD sprite (class `monster_icewind`). The project depends on the answer.

Book text (`.cache/books/`): 17 books. 11 are complete. Still being OCRed when this was written: `mm` (385 pages), `cage` (138), `factol` (170),
`law` (320), `uncaged` (131), `conflict` (246). Compare with `.venv\Scripts\python -I tools\book_text.py list`. If one has fewer pages, run
`build ID`: it continues where it stopped. The OCR spot-check (0.4) is still to do.

## Stages

| Stage | State | Notes |
|---|---|---|
| 0 Setup | doing | audit, reader, seeds, book text, library done. Left: 0.1-0.4 |
| 1 Extractors | next | |
| 2 Port test | todo | needs 0.1. One sprite can be tried before stage 1 is finished |
| 3 PST areas | todo | needs 1.1-1.3, 1.7. 11 batches |
| 4 Story state | todo | needs 1.3, 1.6 |
| 5 BG2 creatures | todo | needs 1.4, 1.5. 4,735 CREs |
| 6 IWD creatures | todo | needs 1.4, 1.5. 1,062 CREs. Do before 5 where they overlap |
| 7 Books | todo | can start now. 17 books |
| 8 Engine, WeiDU, mods | todo | needs 0.1 |
| 9 Comparison, G1 summary | todo | needs 2-8 |
| 10 Ecology | locked | after G1 |
| 11 Encounters | locked | after G1 |
| 12 Port specs, final report | locked | after G1 |
| 13 Implementation plan | locked | after G2a |
| 14 Implementation | locked | after G2 |

### Stage 3 batches

| Batch | Region | State |
|---|---|---|
| 3a | [hive](planescape/areas/hive.md) | todo |
| 3b | [mortuary](planescape/areas/mortuary.md) | todo |
| 3c | [under the Hive](planescape/areas/under_the_hive.md) | todo |
| 3d | [catacombs and nations](planescape/areas/catacombs_and_nations.md) | todo |
| 3e | [Lower Ward](planescape/areas/lower_ward.md) | todo |
| 3f | [Clerk's Ward and mazes](planescape/areas/clerks_ward_and_mazes.md) | todo |
| 3g | [Curst and Carceri](planescape/areas/curst_and_carceri.md) | todo |
| 3h | [Outlands and Baator](planescape/areas/outlands_and_baator.md) | todo |
| 3i | [Fortress of Regrets](planescape/areas/fortress_of_regrets.md) | todo |
| 3j | [Rubikon](planescape/areas/rubikon.md) | todo |
| 3k | [small dwellings](planescape/areas/small_dwellings.md) | todo |

### Stage 7 books

`psmc1`, `psmc2`, `psmc3`, `pscs`, `cage`, `factol`, `uncaged`, `eternal`, `wells`, `hellbound`, `law`, `conflict`, `abyss`, `mm`, `mc1`, `rl12`, `rl3`: all `todo`, in this order.

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q1 | Do BG2/IWD sprites really run in PST:EE? The code is there, it was never run | 2 |
| Q2 | Which BG2/IWD weapon effects (opcodes) work in PST:EE? Spells are settled: none are ported | 2 |
| Q3 | What are the 54 PRO files for, if the engine notes say PST:EE has none? | 8.1 |
| Q4 | Does PST:EE run only the last group in `events=`, as IESDP says of the EE games? | 8.2 |
| Q5 | How many creatures come only from scripts (CreateCreature and similar)? The 64 Rubikon maze rooms have no creature in ARE or INI, so their constructs must come from scripts (INFERRED) | 1.3 |
| Q6 | What are AR0103C.INI and AR0104C.INI and the other lettered areas: story states or reused rooms? | 3a |
| Q7 | Do new INI sections appear in an area the player has already visited? | 8.2 |
| Q8 | Three PST CREs have an animation INI with odd section names (`12`, `74`) in animation_seed.csv. What are they? | 1.4 |
| Q9 | How do ported sprites look beside the Forever mod's HD sprites, and do they get light and shadow? | 2.4 |
| Q11 | Can a ported body play a casting sequence when it casts a PST spell, and does the spell's look and timing hold up? | 2.3 |
| Q12 | Which PST spells can the AI use well? 59 SPL files have no name string: what are they for? | 1.5, 8 |
| Q10 | Are BG2:EE's copies of the IWD sprites the same files as IWD:EE's? If so, one source game may be enough | 6 |

## Questions for the owner

1. May a session download Near Infinity (free Infinity Engine editor, official GitHub release)? Useful, not required.

## Log

| Date | What |
|---|---|
| 2026-12-16 | Audit of games, tools and books. `ie.py`, `census.py`, `book_text.py`, `check.py` written. Seed tables for 208 areas and 6,890 creatures. Plan, skeletons and handoff written |
| 2026-12-16 | Owner: no ported spells, PST spells only. `pst_spells.csv` added (168 files). Git history deleted and repo started fresh, nothing committed yet |
| 2026-12-16 | `sprites.py` draws 411 distinct BG2 and IWD sprites on three local pages. Owner picked what stays: [allowed_creatures.md](creatures/allowed_creatures.md) holds the 105 sprites the mod may use, and nothing else may be ported. Recolors and reuse as other creatures are allowed |
| 2026-12-16 | Owner added five books: In the Cage, Uncaged, The Factol's Manifesto, Planes of Law, Planes of Conflict. Registered in `book_text.py` |
