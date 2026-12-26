# Edition differences

| Status | done |
|---|---|
| Stage | 7 |
| Built from | books + the research-library audit below |
| Done when | every non-2E fact used anywhere is listed |

## 2E rules as PST:EE applies them

PST:EE runs the Infinity Engine's AD&D 2nd-edition ruleset. The concrete mechanics the research
library actually works with are recorded from the CRE/script dumps, not from the books:

- **THAC0 / attack rolls, saving throws, AC, HP, XP** — the CRE fields and engine behaviors are
  documented in [creature_system.md](../technical/creature_system/creature_system.md) and the
  scripting docs from the Linux 3.2.2.0 dumps (VERIFIED engine-side; the mapping to "2E rules" is
  the engine's own implementation — PARTIALLY VERIFIED as a book claim, VERIFIED as an engine
  observation).
- The library-wide rule ([CONVENTIONS.md](../CONVENTIONS.md) rule: "Everything is AD&D 2nd Edition
  unless marked `[3E]` or `[5E]`. Other editions may add flavour, never stats.") means every stat,
  page and mechanic in the research docs is 2E unless it carries an edition tag. (VERIFIED — the
  rule exists; its enforcement is the audit below.)

## Notes from other editions, marked

**Audit result (2026-12-24): zero non-2E facts are in use.** A workspace-wide grep of
`research/**/*.md` for `[3E]`, `[5E]`, "3.5", "second/third/fifth edition" found exactly one hit —
the CONVENTIONS rule itself. No research document currently uses a 3.x/5e stat, rule or page as
fact. So the list this doc exists to keep is **empty** — that is the verified answer, not an
omission.

Edition-status flags for the books themselves (from the sourcebook notes; these are about the
books' own editions, not about facts used):

- **mc1** — printed-page offset UNKNOWN (the OCR text layer has no printed page numbers; verified
  by sampling). Its front-matter tables (Terrain Guide, Monster Summoning I-VIII, regional
  wilderness tables) read as generic AD&D tables, but the book's own edition is not confirmed by
  the notes — PARTIALLY VERIFIED; flag for the image pass before any mc1 stat is used.
- **rl12** — a Ravenloft book; the notes treat its d6 encounter chart as design guidance only and
  record no Sigil lore. Edition not stated in the notes — UNKNOWN.
- **mm** — AD&D 2e, printed-page offset N=0 verified (the notes' stat-image pass). VERIFIED.
- All other 17 books (psmc1-3, pscs, cage, factol, uncaged, eternal, wells, hellbound, law,
  conflict, abyss) are 2e-era Planescape/D&D materials per the catalog
  ([sourcebook_catalog.md](sourcebook_catalog.md)); no [3E]/[5E] markings apply to anything taken
  from them. VERIFIED (catalog) / PARTIALLY VERIFIED (per-book edition confirmation is by catalog,
  not by an image pass on every book).

**Rule kept:** if a future research fact comes from a non-2E source, it gets an explicit `[3E]` or
`[5E]` tag at the point of use and is added to this doc's list. Until then this doc stays an empty
list plus the audit method above.