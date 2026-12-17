# Resource conflicts

| Status | done |
|---|---|
| Stage | 8.4 |
| Built from | PST-UB-Reloaded, Fixpack, Forever repo, web |
| Done when | made by a script comparing clean and live installs |

Made by `research/tools/inst_diff.py` (new, 2026-12-17) comparing the `pstee_clean` and live
PST:EE installs → [clean_vs_live.csv](clean_vs_live.csv) (18,318 differing files). Re-run with
`python -I research/tools/inst_diff.py`. Key facts: **chitin.key is byte-identical** between the
two installs (mods never edit it; 14,587 resources each); the override grows 31 → 18,346 files.

## Files changed by each mod that we also want to change

Nothing on our wanted-change list collides outright, provided we follow the rules below. The
overlap surfaces, per inst_diff:

| Surface | Changed by | Our rule |
|---|---|---|
| Curst areas: AR0700/0701/0702 ARE + BCS, AR0207.INI (replaced whole), AR0301.INI (new) | UB-Reloaded | Our Curst encounter plans append via copy+append with a marker guard (area_patching.md); never replace these INIs |
| Curst/Tenement CREs: CSTCPR1-3, CSTCSER, CSTCSUS, CRSTADMN (new), SDTHUG1-3/SDMAGE/SDSENTRY (patched) | UB-Reloaded | Never reuse these resrefs; our CREs take our prefix |
| Area scripts: AR0100/0200/0207/0300/0400/0500/0600/0601/0701/0702/1400 .BCS | UB-Reloaded | If we hook the same area scripts, EXTEND on top of UB's version (install after UB) |
| BGEE.LUA / UI.MENU (bestiary) | UB-Reloaded (+ Forever voice features) | Merge-not-replace via INDEX_BUFFER/REPLACE_TEXTUALLY if we add bestiary entries |
| ANIMATE.IDS (+0xF063), F063.INI | UB-Reloaded | Merge, don't replace; FIND_FREE_ANIM_SLOT for any new type |
| IDS SONGLIST/SONGS, 2DA DEATH/ITEMDIAL/MAPNAME/SONGLIST | Forever or UB Sounds (attribution unconfirmed) | We add none of these tables |
| Voices: VV*/VT* WAVs ×18,095 + TLK STRING_SET | Revoiced | New strings via tra only; prefix-check any new WAV resref |
| PF* UI files (31 in clean — OLDER; live updated: PFSPRINT/PFTRIP/PFWITHDR.BAM), PORTRT6/7.BMP, PFBAR* MOS | Forever | Never touch; never base work on clean's copies (version drift) |

## Names used by others

Stems from inst_diff (VERIFIED): `Q!` (UB markers, 19 files), `CSTCPR`/`CSTCSER`/`CSTCSUS`/
`CRSTADMN`, `SDTHUG`/`SDMAGE`/`SDSENTRY`, `DZF` (11 banter DLGs — attribution INFERRED), `VV`/
`VT` (Revoiced), `PF`/`PORTRT` (Forever), `AR0301`/`F063`/`0xF063 cl_4_Alufiend_Female` (UB),
`EYEVECNA`/`FTEETH`/`ITEETH`/`ARKRING`/`GSALVE` (UB items), `JRALUKN` (MOS, attribution open),
`SONGLIST`/`SONGS`/`ANIMATE`/`DEATH`/`ITEMDIAL`/`MAPNAME` (tables).

**Candidates confirmed unused** against every clean + live resource and mod file: `PSTX`
(recommended), `ENCM`, `PEEC`, `XTOR`, `PSEN`. Owner picks; the prefix then gets checked again at
build time (inst_diff re-run).

## Areas already changed

- File-level truth (inst_diff, VERIFIED): **15 AREs** — AR0101, AR0109, AR0207, AR0400, AR0402,
  AR0403, AR0500, AR0508, AR0605, AR0700, AR0701, AR0702, AR0903, AR1400, AR1900; **11 area
  BCSs** (list above); **2 INIs** (AR0207, AR0301); plus CRE/DLG/BCS additions whose areas are
  attributed in area_index.csv.
- Area-level tally: area_index.csv `changed_in_live_install` marks **21 areas** changed in the
  live install (stage 3 — the two views reconcile: area_index counts any ARE/INI/BCS/DLG change
  per area; the file diff splits them by resource).
- Our encounter-site picks must cross-check both lists before locking (stage 10+ design gate).