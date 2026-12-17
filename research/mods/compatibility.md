# Compatibility

| Status | done |
|---|---|
| Stage | 8.4 |
| Built from | PST-UB-Reloaded, Fixpack, Forever repo, web |
| Done when | each mod has a verdict and an install order |

Verdicts rest on file evidence (inst_diff.py → [clean_vs_live.csv](clean_vs_live.csv), tp2/tph/
ini/README reads — 2026-12-17), not on an install run (no weidu.exe available). Details:
[existing_mods.md](existing_mods.md) and
[compatibility_strategy.md](../technical/weidu/compatibility_strategy.md).

## Table

| Mod | Overlap with us | Risk | Order | What we do |
|---|---|---|---|---|
| PST-UB-Reloaded 2.5 | Curst areas + CREs (AR0700-0702, CSTCPR*/CRSTADMN), Tenement CRE patches (SDTHUG*), 15 ARE + 11 BCS + 2 INI patched, BGEE.LUA bestiary, ANIMATE.IDS +0xF063, Q! markers, 5 ITMs | Medium — shared surfaces: Curst ARE/BCS/INI, BGEE.LUA, ANIMATE.IDS | **Before us** (owner's live order already established) | New files under our prefix only; INI copy+append with marker guard; merge-not-replace on BGEE.LUA/ANIMATE.IDS if we ever touch them; avoid CSTCPR*/CRSTADMN resrefs |
| PST Revoiced 1.0 | Whole voice namespace (VV*×15,972 + VT*×2,123 WAVs), TLK STRING_SET edits | Low — bulk voices + strref edits; collides only if we edit the same strrefs or resrefs | After UB (owner's live order) | New strings via tra/@refs only; no STRING_SET on vanilla strrefs; prefix-check any WAV resref |
| PST:EE Forever v0.1.12 | PF* UI overlays (31 files in clean — OLDER than live), PORTRT6/7.BMP, version.dll proxy, SONGS/SONGLIST (attribution unconfirmed) | Low — we touch no DLL, no PF*/PORTRT* names | Independent (unzipped over the game; not WeiDU) | Never base work on clean's PF* copies (version drift verified); no DLL work; PF* namespace untouched |
| PST-Fix v4.13 / PST-UB v4.12 (classic) | None — classic PST only | None for us | N/A (not our game) | Lineage reference only |
| **Our mod (planned)** | — | — | **After UB-Reloaded**; order vs Revoiced/Forever free | Prefix TBD — candidates verified unused 2026-12-17: PSTX (recommended), ENCM, PEEC, XTOR, PSEN; owner decides. All content = new files under the prefix or guarded appends; uninstall = WeiDU BACKUP restore |

- Install-order invariant: our mod's patches (if any) must apply **after** UB-Reloaded so shared
  tables (BGEE.LUA, ANIMATE.IDS) are already in their patched state when we merge.
- Uninstall safety: WeiDU BACKUP/restore for UB/Revoiced/us; Forever manual. Save-with-mod-
  installed → uninstall leaves dangling save references (CRE/BAM tolerance UNKNOWN — sandbox
  test planned; BCS tolerance already VERIFIED via Q14).