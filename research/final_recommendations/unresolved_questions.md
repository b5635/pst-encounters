# Unresolved questions

| Status | done |
|---|---|
| Stage | 12 |
| Built from | RESEARCH_STATUS question table + the 2026-12-17 engine log |
| Done when | the open questions are copied here with what each could affect |

The live list is in [RESEARCH_STATUS.md](../RESEARCH_STATUS.md). Copied here at the end of stage 12,
with what each could affect. Question texts are quoted from the RESEARCH_STATUS question table;
where the 2026-12-17 engine log resolved a question that the table still shows open, that is noted
(the table rows are stale — RESEARCH_STATUS is read-only for this worker, so the discrepancy is
flagged here, not edited).

## Open — technical (RESEARCH_STATUS question table)

| Q | Asks | What it could affect |
|---|---|---|
| Q2 | Which BG2/IWD weapon effects (opcodes) work in PST:EE? | the skeleton fiend's 2 attacks, the troll's 3, the panther's 3 — ported weapons may need item/script adjustment |
| Q5 | How many creatures come only from scripts (CreateCreature)? 60 orphan INI sections no group runs | the Rubikon stray rotation and any script-spawn placement; the orphan sections are unclaimed spawn ground |
| Q6 | What are the lettered areas (AR0103C/AR0104C...): story states or reused rooms? PARTIAL 2026-12-16 (lettered INIs = spawn + resurrection files) | the leave-alone list's accuracy; whether lettered rooms can host anything |
| Q8 | Three PST CREs have odd animation INI section names (`12`, `74`) | the PST body table's accuracy for humanoid candidates |
| Q9 | How do ported sprites look beside Forever's HD sprites; light and shadow? | every ported family's visual quality; the bamshadow/Forever sync work |
| Q10 | Are BG2:EE's sprite copies the same as IWD:EE's? PARTIAL (E400.INI one-byte move_scale diff; port test ran the IWD copy) | which source game ships; the comparison table's best-version calls |
| Q11 | Can a ported body play a casting sequence for a PST spell? | the wizard eye, the troll chieftain variant, the skeleton-monster caster variant |
| Q12 | Which PST spells can the AI use well? PARTIAL (59 nameless SPLs = internal mechanics spells) | caster design across the roster (which spells to memorise) |
| Q15 | 240 PST + 81 BG2 + 50 IWD resources are missing (mostly icons) | ported items (the troll's TROLLREG/TROLLIMM first); sandbox test |
| Q16 | 30 PST CREs reference 4 missing dialog files (DN family) | the AR1500 skeleton plot and the crypt-custodian encounter's interaction with talk-less skeletons |
| Q17 | CRE attitude byte not decoded — all attitude/condition cells UNKNOWN | placement targeting (who is hostile to whom today) |
| Q67 | Does PST:EE read ANY PRO at runtime? (opened 2026-12-17, pstee_differences.md) | engine assumptions behind spell/projection behaviour |

## Open — placement and design

| Q | Asks | What it could affect |
|---|---|---|
| Q55 | Safe distances between a new encounter and a protected scene (UNKNOWN until playtested) | every placement; the story-conflict caveats |
| Q58 | Ordering questions (batch-local) | component/install ordering; encounter sequencing |
| Q60-Q62 | Join-location questions (batch-local) | humanoid candidates that could become companions |
| Q63 | Scope semantics (batch-local) | ARE/INI patch scope |
| Q18-Q50 | Batch-local questions, one set per area batch (hive Q18-20, mortuary Q21-24, underHive Q25-27, catacombs Q28-30, LowerWard Q31-34, Clerks Q35-38, Curst Q39-42, Outlands Q43-44, Fortress Q45-46, Rubikon Q47-48, dwellings Q49-50) | the placement specifics per area; Q47/Q48 gate the Rubikon rotation (M3) |

## Resolved since the question table was written (2026-12-17 engine log — table rows stale)

| Q | Resolution |
|---|---|
| Q1 | ANSWERED 2026-12-17: 5 sprites run (goblin, clay golem, otyugh, yuan-ti x2); the imp draws invisible |
| Q3 | RESOLVED: the 54 PRO files are EE-era additions (original PST key has zero PROs); Q67 opened |
| Q4 | RESOLVED: CSpawnFile::Execute iterates ALL `events=` groups (IESDP "last group" note absent from code) — AR0500/AR0610/AR1600/AR0900 multi-group areas all run |
| Q7 | RESOLVED: INI re-read every area load, never serialized to GAM — new INI sections appear in visited areas and old saves |
| Q13 | RESOLVED: ENGINE_MODE 3 keeps the ARE resref — PST:EE reads `<ARE>.INI`; AR3006D needs a fresh INI |
| Q14 | RESOLVED: missing BCS = silently empty slot, no fallback, no crash; spawn.py's 336/360 "missing scripts" were artifacts, 25 real |

## Owner queue (decisions, not research)

- **G2a roster pick** — the owner picks creatures and encounters in writing (M0).
- **Game-file-only families** (Burning Man, Dancing Sword, Hakeashar, Nishruu, Groundhog, Animated
  Plate x3, Golem Ice) — no held-book source; owner hold since 2026-12-17.
- **Named uniques** (Guenhwyvar, Faldorn, Fell Cats, Bhaal, Melissan, Demogorgon/Raver/Slayer
  specials) — owner queue.
- **The 93-vs-105 sprite-count discrepancy** between allowed_creatures.md and the family data
  (flagged in [g1_summary.md](../creatures/cross_game_comparison/g1_summary.md)).
- **Stage 0.2** — the Never-Imagineington NI download question (RESEARCH_STATUS stage 0, doing).
- **Q10 source-game choice** — ship IWD copies or BG2 copies (one-byte diff).