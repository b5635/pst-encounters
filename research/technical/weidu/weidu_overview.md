# WeiDU overview

| Status | in progress |
|---|---|
| Stage | 8.3 |
| Built from | WeiDU docs, PST-UB-Reloaded TP2, sandbox |
| Done when | each example was run in the sandbox |

**Sandbox-run blocker (all weidu docs):** no `weidu.exe` exists in the workspace or in any owner
install (searched 2026-12-17: workspace, both GOG PST:EE roots, E:\PST, E:\Black Isle\Torment).
Every example below is therefore quoted verbatim from PST-UB-Reloaded 2.5 or PST Revoiced 1.0 —
both confirmed installed on PST:EE 3.2.2.0 (WeiDU.log + SETUP-PST-UB-RELOADED.DEBUG + override
contents) — and marked not run. Running the setup exes would install the full mods and pollute the
port-test sandbox copy; owner decision needed. Status stays `in progress` until an example is run.

## Install, uninstall, backups

- WeiDU **v25100** ran the PST-UB-Reloaded 2.5 install on PST:EE 3.2.2.0 x64
  (SETUP-PST-UB-RELOADED.DEBUG header line "WeiDU v 25100 Log"). VERIFIED (log).
- Backups: `BACKUP ~weidu_external/backup/PST-UB-reloaded~` (UB-Reloaded) and
  `BACKUP ~PST_Revoiced/backup~` (Revoiced) — originals are stored under the backup folder and
  restored on uninstall. The live game has weidu_external/backup + weidu_external/lang.
  VERIFIED (tp2 headers + folder listing).
- WeiDU.log = install-order log (top = oldest). Live game order: PST-UB-RELOADED #0 (All
  Recommended Components v2.5), PST-UB-RELOADED #60 (Miscellaneous Restorations v2.5), then
  SETUP-PST_REVOICED #0 (PST Revoiced v1.0). VERIFIED (WeiDU.log).
- The installer reads chitin.key at start (DEBUG: live key = 250 BIFFs, 14,587 resources).
  VERIFIED (log).
- Classic lineage (E:\Black Isle\Torment\WeiDU.log): PS:T Ultimate WeiDU Fixpack v4.13 (#0 + #1
  dialogue spelling) then PST-UB v4.12 (#0). Authors: Qwinn (Paul Escalona), 2012; UB content by
  Skardavelnate (AIP 2008), WeiDUized by Qwinn, revised for PST:EE by Argent77 (UB-Reloaded).
  VERIFIED (WeiDU.log + tph headers).

## TP2 layout and components

- Header block (UB-Reloaded): BACKUP / SUPPORT / VERSION ~v2.5~ / ASK_EVERY_COMPONENT / ALWAYS
  (outer flags IS_PSTEE = GAME_IS ~pstee~, IS_PST = GAME_IS ~pst~; INCLUDE the compatibility
  layer; TRA charset handling) / README / LANGUAGE blocks (9 languages, English fallback).
  VERIFIED (tp2).
- Component pattern used by every UB-Reloaded component:
  `BEGIN @N // label` + `DESIGNATED n` (install-order hint) + `LABEL ~A7-PST-UB-RELOADED-...~`
  (unique cross-mod label) + `REQUIRE_PREDICATE GAME_IS ~pst pstee~ @50` (gate with message) +
  `FORBID_COMPONENT ~PST-UB-reloaded.tp2~ 0 @16` (mutual exclusion with the bundle) +
  `COPY_EXISTING ~SCALPEL.itm~ ~override/Q!TAG.xxx~` (marker copy — see tp2_reference.md) +
  `INCLUDE ~%MOD_FOLDER%/X/tph/X.tph~` (the real work lives in the .tph). VERIFIED (tp2).
- TRA/charset: LAF HANDLE_CHARSETS with a per-language charset table (cp1252/cp1250/cp1251/
  cp936), UTF-8 source tra files, noconvert/reload arrays, English fallback folder when a
  translation is incomplete. VERIFIED (tp2).
- Two components are PSTEE-only: Tenement of Thugs (#23) and Spell Keys (#26), gated
  `REQUIRE_PREDICATE GAME_IS ~pstee~ @51`. VERIFIED (tp2).

## GAME_IS and version checks for PST:EE

- `GAME_IS ~pstee~` and `GAME_IS ~pst~` — WeiDU v25100 treats PST:EE and classic PST as distinct
  games. VERIFIED (tp2 + REQUIRE_PREDICATE usage).
- Version gating for classic PST is by exe size: SOURCE_SIZE 5718077 = 2CD v1.1, plus a 4CD
  v1.1 value (Sounds.tph — VERIFIED via mod source). The PST:EE exe is 8,028,040 bytes (game root
  listing); PSTEE branches gate on GAME_IS, not size.
- Mod-folder variables `%MOD_FOLDER%` and `%LANGUAGE%` are built-ins; paths are written as
  `~%MOD_FOLDER%/utils/...~`. VERIFIED (tp2).