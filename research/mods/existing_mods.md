# Existing mods

| Status | in progress |
|---|---|
| Stage | 8.4 |
| Built from | PST-UB-Reloaded, Fixpack, Forever repo, web |
| Done when | each mod lists what it adds and changes, from its files |

The two search sections below are **web-gated**: web_search is down this session (HTTP 401 on the
search endpoint, 2026-12-17 — environment issue, not to be retried blindly). Forum/ModDB scans
are deferred until web access returns; local file evidence covers the rest. Status stays
`in progress` until then.

## PST-UB-Reloaded 2.5

Argent77's PST:EE port of PST-UB v4.12 (content lineage: Skardavelnate AIP 2008 → Qwinn
WeiDUization → Argent77 PSTEE revision). Installed in the live game: components #0 (All
Recommended) + #60 (Misc), WeiDU.log. VERIFIED (tp2 + WeiDU.log + DEBUG log + inst_diff).

- **Components** (TP2, all VERIFIED): #1 Deionarra's Truth (Q!DTRUTH; compiles Deionarra.d; XP
  table), #6 Yemeth's Pendant (Q!YEMETH), #7 Elyce's Company (Q!ELYCE), #8 Curst Citizens
  (Q!CRSTMN; 7 new CREs CSTCPR1-3/CSTCSER/CSTCSUS… from CRSTFEM), #9 Curst Prisoners (Q!CRSTPR),
  #10 Carl Parfidor (Q!CARLP; new CRE CRSTADMN.CRE), #11 Morte-Ingress's Teeth Banter (Q!MTEETH;
  items FTEETH/ITEETH), #12 Alley Thugs (Q!THUGS), #13 Items (Q!ITEMS; ARKRING/EYEVECNA/GSALVE),
  #14 Party Comments and Banters (Q!SOUNDS; classic exe patch + PSTEE data), #20 Mebbeth
  (Q!MEBBTH), #22 Lower Ward (Q!LOWERW), #25 Bestiary Entries (Q!BESTIA; BGEE.LUA edits + the new
  Alu-fiend animation), #19 Lothar's Abode (Q!LOTHAR), #23 Tenement of Thugs (PSTEE-only,
  Q!TENMNT; SDMAGE/SDSENTRY/SDTHUG1-3 → initially neutral), #26 Spell Keys (PSTEE-only, Q!SPKEYS),
  #50 Expanded Deionarra's Truth (Q!XPDEIO), #15 Cheat Items + Debug Console (Q!CITEMS),
  #60 Misc (Q!MISC).
- **Change surface** (inst_diff — VERIFIED 2026-12-17): 15 AREs (AR0101/0109/0207/0400/0402/
  0403/0500/0508/0605/0700/0701/0702/0903/1400/1900), 11 area BCSs (AR0100/0200/0207/0300/0400/
  0500/0600/0601/0701/0702/1400), 2 INIs (AR0207 replaced whole, AR0301 new), 38 CREs, 62 DLGs
  (incl. 11 DZF* banter DLGs referencing DMORTE — attribution INFERRED), 40 BCSs, 5 ITMs
  (ARKRING/EYEVECNA/FTEETH/GSALVE/ITEETH), IDS ANIMATE (+`0xF063 cl_4_Alufiend_Female`) +
  SONGLIST/SONGS (attribution unconfirmed), 2DA DEATH/ITEMDIAL/MAPNAME/SONGLIST (attribution
  INFERRED), 19 Q!*.xxx markers, BGEE.LUA + UI.MENU patches ( bestiary).
- **Signature example — new animation type:** the Alu-fiend entry needed an animation PST lacks:
  ANIMATE.IDS `0xF063 cl_4_Alufiend_Female` + F063.INI (`animation_type=F000`, "aaf" sound set) +
  a CRE. VERIFIED (diff + file reads) — see animation_installation.md.
- **Conflict surface for us:** Curst areas/CREs (AR0700-0702 + CSTCPR*/CRSTADMN names), Tenement
  CRE patches (SDTHUG*), BGEE.LUA (if we add bestiary entries — merge, not replace), ANIMATE.IDS
  (merge), Q! marker namespace.

## Qwinn's Fixpack and UB (classic)

- E:\Black Isle\Torment install: **PST-Fix v4.13** (#0 all + #1 dialogue spelling/grammar) then
  **PST-UB v4.12** (#0 all recommended), WeiDU.log. Headers: BACKUP PST-Fix/backup +
  PST-UB/backup, AUTHOR pescalona@verizon.net, 2012. PARTIALLY VERIFIED (headers + log; component
  lists not exhaustively read — classic game is not our target).
- Relevance: lineage only — the cut content these restore is what UB-Reloaded re-ports to PSTEE.
  The classic exe patches (Q_EnginePatcher pattern search/replace, 2CD/4CD SOURCE_SIZE gates) do
  not apply to PSTEE and we avoid exe patching entirely.

## PST:EE Forever

- The `D:\pst-ee-forever` project's mod, v0.1.12. Install model: **DLL proxy** — version.dll +
  pst_forever.dll + pst_forever_config.exe + pst_forever/ folder (assets/cache/config_media/logs/
  sounds) + override PF*.* + PORTRT6/7.BMP, unzipped over the game (README.txt). Not WeiDU; no
  TP2/BACKUP; manual uninstall. VERIFIED (repo files + live listing).
- Features (pst_forever.ini — VERIFIED): examine/menu/quest/journal/bestiary voice-over (needs
  Revoiced's VT*.WAV), UI overlays (PFHPBAR/PFMVBAR page+trip+sprint icons, PFSVOK/PFSVBAD save
  indicators, PFSPRINT/PFTRIP…), quest/bestiary via BGEE.LUA.
- **Version drift (VERIFIED, inst_diff):** clean's 31 Forever files are older than live —
  PFSPRINT/PFTRIP/PFWITHDR.BAM differ (5,204 → 17,492 bytes). The sandbox inherits the old copy.
- Conflict surface: PF*/PORTRT* namespaces + the DLL proxy. We touch neither → low risk.

## Creature or encounter mods for PST:EE (search)

- **Web-gated, not done.** web_search 401 this session; no local PST:EE creature/encounter mod
  found beyond the four above (owner disk scan: only UB-Reloaded, Revoiced, Forever, classic
  Fixpack/UB). Beamdog forums / ModDB / GitHub scan deferred — retry when web access returns.
  UNKNOWN until then.

## Mods that port IWD or BG2 creatures

- **No local example.** Nothing on the owner's disks ports BG2/IWD creatures into PST (UB-
  Reloaded restores PST content; Revoiced is voices; Forever is UI/voice; Fixpack is fixes).
  The external IWD-in-BG2 / BG2-in-IWD port scene is web-gated (same 401) — UNKNOWN.
- In-PST precedents for adding creature content come from UB-Reloaded instead: per-game copy
  branches (`copy/pstee/`), new CREs under new names (CRSTADMN, CSTCPR*), a new animation type
  (0xF063/F063), and FIND_FREE_ANIM_SLOT. Our project would be the first documented cross-game
  creature port for PST:EE (INFERRED — no local counterexample; forum scan pending).