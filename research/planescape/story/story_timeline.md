# Story timeline

| Status | in progress |
|---|---|
| Stage | 4.1 |
| Built from | DLG, BCS, GLOBAL variables — compiled from `dlg_index.csv` (journal-entry leaders, globals_set/read), `story_globals.csv`, the `Fortress_*` family, the area docs' story-globals tables (stage 3), and a spot-read of `DPESTAL.json` (trigger_text field). Values come from dlg trigger text where shown; elsewhere UNKNOWN pending the condition pass (Q57) |
| Done when | each step has the variable and value that marks it |

**Reading notes.** PST is nonlinear; the step order below is a loose progression INFERRED from
where globals are set/read and which areas the docs place them in — the index carries no ordering.
Every variable is cited to its setting dialog/script; `dlg` = dialog file, `script` = BCS file.
The value column is the honest weak point: dlg JSONs do carry `trigger_text` (e.g.
`Global("Evil_Book_Spoken","GLOBAL",0)`), so values ARE extractable — that pass is Q57 and also
serves area_states Q52/Q55.

## Main story, step by step

| # | Step | Area | Variable(s) and value | What it opens or closes |
|---|---|---|---|---|
| 1 | Awakening in the Mortuary; the placed Annah, Pox, Baen, Sev'Tai, Death-of-Names | AR0200 | UNKNOWN (opening globals not yet traced) | opens the game; Annah present but not joined (mortuary.md:75) |
| 2 | The Mortuary gate cutscene | AR0201 | `Gate_Cut_Scene`: tested `=1`, SET1→SET2 (scope AR0201, set by DSOEGO); `Gate_Open`: `=0`/`=1`, SET1 | closes the Mortuary intro; leaves the tomb complex |
| 3 | Dustmen initiation (Norochj) | Mortuary/Under-the-Hive | `Dustman_Initiation` `=0…=5`, SET1-6 (six stages); `Mausoleum_Quest`, `Norochj` `=0`/`>0` SET1, `Mochai_Norochj_Pickpocket` (set by DNOROCHJ, j=43) | opens the Dustmen line + mausoleum quest |
| 4 | Mebbeth's mage training | Hive | `Mebbeth_Quest`, `Mage_Training`, `Mebbeth_Art_Answer`, `Mebbeth_Fail`, `BD_UNITYRINGS` (set by DMEBBETH, j=22) | opens spell training / unity rings |
| 5 | Able's incarnation research (Clerk's Ward) | AR0600 | `Able`, `CW_Able_Morte` (AR0600), `CW_Able_Nordom` (AR0600), `CW_Research_Incarnations` (set by DABLE, j=25) | opens the reincarnation-research thread |
| 6 | Ravel and his maze | AR0600/AR0610 | `Ravel`, `Ravel_Annah`, `Ravel_Curst_Portal`, `Ravel_Cu…` (set by DRAVEL, j=17); maze plot globals `BBPlot1-3` (clerks_ward_and_mazes.md:293) | opens Ravel's quest + the Curst portal hint |
| 7 | Dead Nations / the Silent King | AR1500/AR1501 | `DN_Appeal`, `DN_Prisoner`, `DN_Reason`, `1500_Destroy_Duplicate` (AR1500), `DN_Rats` (AR1500); `1501_Undead_Alert` `=0`/`=1` SET1 (set by DHARGRI, j=38; also DS_KING); `AR1500Undead_Alert` `=1`/EX/SET1 — binary, set on `AttackedBy` (VERIFIED); `Know_Hargrimm`, `Know_Silent_King` (set by DSOEGO); throne globals `Silent_King`, `Throne_Movie` (catacombs_and_nations.md:233) | opens the land-of-the-dead endgame branch |
| 8 | Keldor / faction joining | Clerk's Ward | `Dead_Truce`, `G_Test1/2/3`, `Gilt_Miss`, `Join_Anarchists`, `Join_Chaosmen`, `F_Ass` (set by DKELDOR, j=37) | opens faction-joining choices |
| 9 | The talking book | catacombs origin; Vrischika link | `E_Book` `=0…=8`, `<4` (set by DPESTAL and DVRISCH); `Evil_Book_Spoken` `=0`/`=1` SET1 (trigger `Global("Evil_Book_Spoken","GLOBAL",0)` — VERIFIED from DPESTAL.json); `Book_Advice` `=0…=15` (read); `PM_Killed` (read, identity UNKNOWN) | opens the book's advice/abilities line; evil-spoken branch |
| 10 | Deionarra's fate | various | `Deionarra_Fate_Quest` `=0`/`>0` SET1; `Deionarra_Death_Truth` `=0`/`=1`/`<2`/`>0`/`>1`, SET1/SET2; `Deionarra_Sight`; `Iannis` `=0`/`>0…>2`/`<2`/`<3`, SET1-3; `Iannis_Confessed` (set by DIANNIS, j=46); reads `Choke_Memory`, `Deionarra`, `Evil_Iannis_2`; `Deionarra_SS_Grace` (set by DGRACE) | opens the central personal-quest line |
| 11 | The Fell / Grace line | Hive | `Fell`, `Fell_Arm`, `Fell_Work`, `Fell_Ravel_Warning` (set by DGRACE; identity UNKNOWN), `Grace_Pre…`, `Chaotic_Grace_1/2` (read by DGRACE), `Annah_Talked_Grace` | opens Fall-from-Grace's thread |
| 12 | Endgame — Fortress of Regrets | AR1200-AR1204 | `Absorb` `=0…=7` + `>0`, SET1-7 (eight stages); `Crystal_Name_Answer` `=0`, SET1; `Crystal_Escape_Answer` `=0`/`=1`, SET1; `BD_HIGH_WIZ_DTRANS`; `BD_T1DEATH` SET1 (write-once) (set by DTRANS); reads `1200_Cut_Scene_2` `=0`/`=1` SET1, `Belief_Kill_Vhailor` `=1` SET1; battles `Fortress_Ignus_Battle`, `Fortress_Vhailor_Battle` `=0`/`=1`/`>0` (AR1201); per-companion rooftop flags `Fortress_Annah` (1204A1), `Fortress_Dakkon` (1204D1), `Fortress_Grace` (1204G1), `Fortress_Morte` (1204M1), `Fortress_Nordom` (1204N1), `Fortress_Vhailor` (1204V1) — ladder `=0`→`>0`→`=1`→`>2`→`=3`→`=4`, SET2/3/4 (VERIFIED); `Fortress_Party`, `Fortress_Party_Roof` (AR1204) | closes the game; each companion gets a rooftop decision scene |

## Values recovered (Q57 pass 1, 2026-12-16)

`conditions.py` extracted every global comparison from the DLG trigger/action text and the
decompiled BCS bodies into [global_values.csv](../scripts/global_values.csv) — 27,204 rows, 930
globals compared with more than one distinct (op, value). Ops: `=`/`>`/`<` (tests), `EX`
(existence), `SET`, `INC` (IncrementGlobal), `TIMER` (SetGlobalTimer). Scope `(def)` = the 2-arg
numeric BCS form (no scope argument). Verified ladders for the steps above:

- **Step 2** — `Gate_Cut_Scene`: SET1 → SET2, tested `=1`, all scope AR0201; `Gate_Open`: `=0`/`=1`, SET1.
- **Step 7** — `1501_Undead_Alert`: `=0`/`=1`, SET1 (binary).
- **Step 9** — `Evil_Book_Spoken`: `=0`/`=1`, SET1; `E_Book`: `=0…=8`, `<4`; `Book_Advice`: `=0…=15`.
- **Step 10** — `Deionarra_Fate_Quest`: `=0`/`>0`, SET1; `Deionarra_Death_Truth`: `=0`/`=1`/`<2`/`>0`/`>1`, SET1/SET2; `Iannis`: `=0`/`>0…>2`/`<2`/`<3`, SET1-3.
- **Step 3** — `Dustman_Initiation`: `=0…=5`, SET1-6 (six stages).
- **Step 12** — `Fortress_*` (all six companions + Ignus): ladder `=0` → `>0` → `=1` → `>2` → `=3` → `=4`, SET2/SET3/SET4 (rooftop scene stages 0-4); `Fortress_Ignus_Battle`/`Fortress_Vhailor_Battle`: `=0`/`=1`/`>0`; `Absorb`: `=0…=7` + `>0`, SET1-7 (eight stages); `Crystal_Name_Answer`: `=0`, SET1; `Crystal_Escape_Answer`: `=0`/`=1`, SET1; `1200_Cut_Scene_2`: `=0`/`=1`, SET1; `BD_T1DEATH`: SET1 (write-once).
- **Progress tracker** — `Current_Area`: tested `=100`, `=101`…`=1300`, `<800`, `<1205` (area codes as values; the endgame steps 1200-1204 are explicitly tested).
- **Karma** — `Law`: `>-36`…`<35` range tests; `Good`: `>-21`/`>14`/`<-20`/`<15`; `Murder`: `=0`/`>0`/`>12`/`>20`; `Lady`: `>47`/`>48`/`<48`/`<49`, SET50.
- **Companion banters** — `Morte_Talked_Annah`: `=0…=15`; `Nordom_Talked_Morte`: `<2…<13`; banter completion is a 0-15 counter per pair.
- **Quest counters** — `Dakkon_Teach`: `=0…=19`, `<19`; `Mebbeth_Quest`: `=1…=11`, `<6`/`<11`; `G_Test2`/`G_Test3` (Keldor): multi-stage `<`/`=` ladders; `Join_Godsmen`: `=0…=3`, `<1/<3/<4/<6`; `Curst_Key`: `=0…=2`, `<2…<6`.

## Companion arcs (cross-ref [companions.md](companions.md), stage 4.3)

- **Dak'kon** (DDAKKON, j=40): `BD_DAKKON_FAITH`, `BD_DAKKON_MORALE`, `BD_TWO_DEATHS`,
  `Dakkon_Circle`, `Dakkon_Gi…` (githzerai), `Anazi_Help`.
- **Annah** (DANNAH, j=7): `Annah`, `Annah_AR0400_Cut_Scene` (first meeting, AR0400),
  `Annah_Accuse`, `Annah_Accuse_Grace`, `Annah_Prejudice_Morale`, `0110_Cut_Scene`.
- **Morte** (DMORTE, j=25; 743 states, 1663 transitions — the largest dialog): `BD_MorteStory`,
  `Aelwyn`, `Adyzoel` (AR0400), `BariA` (AR0400), `Fortress_Morte`, `Able`, `Grace_T…`.
- **Nordom** (DNORDOM, j=12): `Fortress_Nordom`, `Know_Director_Truth`, `Know_Mechanus`,
  `Know_Sour…` (Mechanus line).
- **Vhailor** (DVHAIL, j=7): `Belief_Kill_Vhailor`, `Fortress_Vhailor`, `Annah_Accuse`,
  `Grace_Pre…`.
- **Banter sets** (companion-to-companion): BGRACE / BMORTE / BNORDOM set
  `Grace_Talked_Nordom`, `Morte_Talked_Nordom`, `Nordom_Talked_Annah` etc. — the banter matrix
  for 4.3's "banter risks".

## Side quests that matter for encounters

- **KAPUTZ death flags** (33 globals, `*_Dead_KAPUTZ` / `*_DEAD_KAPUTZ`): Hargrim, Jasilya,
  Kester, Chekka, Crumple, Grosuk, Berrog, Burgher, Aethel, Apprent, Agril, plus
  `Kill_Githyanki`, `Kill_Githzerai`, `Kill_Special_Abashai`. Read by DBURGHER, DRAUK, DQUISHO,
  DTEK, DCANDRI and others — killing an NPC flips a flag that changes later dialogs. Any new
  encounter that kills a named NPC must NOT set these (they are quest state, not loot state).
- **Curst murder system**: `Curst_Murder`, `Curst_Force_Spawn` + the `AR0900*_Dead` flags
  (`AR0900Gehreleth_Dead`, `AR0900Guard_Dead`, `AR0900Looter_Dead`, `AR0900Thug_Dead`,
  `AR0900Townie_Dead`) — see [area_states.md](../story_state/area_states.md).
- **Undead alert**: `AR1500Undead_Alert` / `1501_Undead_Alert` — see area_states.md.
- **Lower Ward alarm**: `Alarm2` / `Alarm2_Timer` — see area_states.md.

## Points of no return

| Point | Area | Variable and value | Why |
|---|---|---|---|
| Mortuary gate cutscene | AR0201 | `Gate_Cut_Scene` (scope AR0201): tested `=1`, SET1→SET2 (DSOEGO; BCS 0201CUT1 sets 1); `Gate_Open`: tested `=0`/`=1`, SET1 (VERIFIED) | leaves the tomb complex |
| Annah first meeting | AR0400 | `Annah_AR0400_Cut_Scene`: SET1 (BCS 0110CUT4)→SET2 (DANNAH), tested `=1`; `0110_Cut_Scene`: SET1 (DPHAROD)→SET2 (DANNAH), tested `=1` (VERIFIED) | joins Annah; the ambush trigger region is protected (do_not_touch.md) |
| Ravel's maze plot | AR0610 | `BBPlot_Secret_1`/`_2`/`_3`: each tested `=0`/`=1`, SET1 (DBBPLOT1/2/3) (VERIFIED) | the maze cutscene chain (3 Cutscene Triggers + 3 Portal Triggers, clerks_ward_and_mazes.md:293) |
| Fhjull's assault | AR1101 | `AR11011101_Leaving`: SET1 (1101TRIG, AR1101); `AR11011101_CutScene_2`: SET1 (1101TRG2) (VERIFIED) | the ten-fiend assault cutscene (outlands_and_baator.md) |
| Fortress endgame | AR1200-AR1204 | `1200_Cut_Scene_2` `=0`/`=1` SET1; `Absorb` `=0…=7` SET1-7; `BD_T1DEATH` SET1 (write-once); `Fortress_*` rooftop ladder `=0`→`>0`→`=1`→`>2`→`=3`→`=4` SET2/3/4 (step 12, VERIFIED) | the final chapter; every companion rooftop flag is terminal |
| KAPUTZ flags | game-wide | 33 `*_KAPUTZ`/`*_DEAD_KAPUTZ` globals, value `1` on NPC death (e.g. `Crumple_Dead_KAPUTZ` INC→1 by CRUMPLE; `Kill_Special_Abashai_KAPUTZ` SET1) (VERIFIED) | permanent NPC-death markers read by later dialogs |

## Open questions (stage 4.1)

1. **Q57** Value extraction: **pass 1 DONE 2026-12-16** — `conditions.py` →
   `planescape/scripts/global_values.csv` (27,204 rows from DLG trigger/action text + decompiled
   BCS bodies; all Global/GlobalGT/GlobalLT/SetGlobal/IncrementGlobal/SetGlobalTimer forms, 1-arg/
   2-arg/3-arg, GLOBAL-prefix normalized). Verified ladders are in "Values recovered" above.
   Remaining: (a) ~~weave the ladders into every step cell of the tables above~~ **DONE 2026-12-16** —
   the step table and the points-of-no-return table are both filled from global_values.csv (every
   `values UNKNOWN` cell resolved; the maze globals are really `BBPlot_Secret_1/2/3`, Fhjull's assault
   is `AR11011101_Leaving`/`AR11011101_CutScene_2`, the KAPUTZ value is `1` on death); (b) ~~the ARE/INI
   side~~ **RESOLVED 2026-12-16**: `spawn_index.csv` `spec_var` already carries the INI global
   gating (797/1,089 sections) — `Curst_Force_Spawn`'s consumer found (AR0900 `forced_generics`
   invasion wave); see [area_states.md](../story_state/area_states.md) event-spawn table; (c)
   negated `!Global(...)` tests are captured in the context column but not flagged in the op
   column.
2. **Q58** Step ordering is INFERRED (nonlinear game; index has no sequence). Confirm against a
   playthrough or the journal text (journal_entries counts exist but the text is not indexed).
3. **Q59** Identities pinned from dlg text 2026-12-16 (round 25); `PM_Killed` (who is
   PM?), `Fell`/`Fell_Arm`/`Fell_Work` = Fall-From-Grace's companion quest flags (ladder 0→1→2…→10, DFELL main + 0404FELL BCS `Fell=10`, mirrored in DGRACE/DANNAH/DDAKKON) VERIFIED; `Gilt_Miss` = Giltspur the Auctioneer's mission ladder 0-7 with gold/XP rewards at steps 1/3/5/7 (DGILTSP; advanced by DSCOFF/DKELDOR/DBARKIS) VERIFIED; `Know_Source` = Nordom's source-knowledge flag (DMORTE sets =1; DNORDOM reads/writes) VERIFIED. `PM_Killed` stays UNKNOWN: no setter in the BCS or DLG-action caches (owner/Near Infinity).