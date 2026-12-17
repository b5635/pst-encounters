# Installing a creature

| Status | in progress |
|---|---|
| Stage | 8.3 |
| Built from | WeiDU docs, PST-UB-Reloaded TP2, sandbox |
| Done when | each example was run in the sandbox |

**Sandbox-run blocker:** no `weidu.exe` available (searched 2026-12-17 — see weidu_overview.md).
Patterns are attested by PST-UB-Reloaded 2.5 on this exact engine build; our own examples are not
run.

## CRE, name strings, items, PST spells (no SPL is installed)

- **New CRE precedent (UB-Reloaded Parfidor):**
  `Copied [PST-UB-reloaded/Parfidor/copy/pstee/CRSTADMN.CRE] to [override/CRSTADMN.CRE]`
  (DEBUG log; source file 1,116 bytes) — a per-game copy branch (`copy/pstee/` vs `copy/pst/`).
  VERIFIED (log + folder).
- **CRE-add precedent (CurstCitizens):** 7 new Curst citizens — export CRSTFEM.CRE → rename
  CSTCPR1.CRE → override, and so on for CSTCPR2/3, CSTCSER, CSTCSUS… (tph comments — "SKARDAVNELNATE's
  Restored Curst Citizens", WeiDUized by Qwinn, revised by Argent77). VERIFIED (mod source).
- **Existing-CRE patch precedent (Tenements):** `COPY_EXISTING ~SDMAGE.CRE~ ~override~
  ~SDSENTRY.CRE~ ~override~ ~SDTHUG1.CRE~ …` flipping thugs to initially neutral so their aggro
  scripting and pickpocketing work. VERIFIED (mod source).
- Name strings: CRE names live in dialog.tlk as strrefs (resolved by `spell_text.py`/`dlg.py`).
  New strings via tra files + `@N` refs (WeiDU appends to the TLK at install); edits to existing
  strings via `STRING_SET` (Revoiced pattern — hundreds of `STRING_SET n @m` lines). VERIFIED
  (Revoiced tp2) / WeiDU-docs-level for the tra append.
- Items: none installed — current scope is encounters + creatures; loot items are deferred
  (owner scope decision).
- **PST spells only** (CLAUDE.md hard rule: "No spell is ported"): ported creatures cast PST's own
  168 SPLs via known_spells / ability items. Spell choice data: spl_effects.csv + the Q12
  AI-usability classification in creature_system.md (0/163 spells have an AI-breaking casting
  time; 43 are min-level gated; Pacify/Cloudkill/Ax/CoC have hardcoded targeting — TBC).

## Order of steps

1. Pick the creature from `creatures/allowed_creatures.md` (owner-only list).
2. Animation: map the BG2/IWD sprite onto a PST animation via the stage-2 port kit (`portkit.py`,
   E400/MGO1 goblin on THUGV1 — stage 2.1). Genuinely new animation types need an F####.ini slot
   (animation_installation.md).
3. CRE conversion: PST:EE header offsets (A7_Compatibility table — script_name 0x280, dialog
   0x2cc, attributes 0x96, dialog_radius 0x92), EA per EA.IDS, script slots per SCRLEV.IDS
   (General/Class/Race/Default/Specific), known_spells from the PST SPL set, effects = passive
   modifiers only (Q65).
4. BCS: write or convert against ACTION.IDS (508 actions) — or ship without one (empty slots =
   default AI, safe; Q14).
5. Install: copy under our own prefix into override (see compatibility_strategy.md); strrefs via
   tra.
6. Test in the sandbox: re-run `are.py check` / `spawn.py` / `cre.py`, then the port-test
   procedure (port_test.md — owner gate).

## Example

- Real example (UB-Reloaded, DEBUG log): component Parfidor → `COPY_EXISTING
  ~PST-UB-reloaded/Parfidor/copy/pstee/CRSTADMN.CRE~ ~override/CRSTADMN.CRE~` equivalent — one new
  CRE, no SPL, no item. Our equivalent: `<PREFIX>xxx.CRE` files copied the same way, with the
  conversion steps 1-4 above applied at build time (our tooling, not WeiDU, does the CRE surgery —
  stage-2 port kit precedent). Not run in sandbox (no WeiDU binary).