# Companions

| Status | in progress |
|---|---|
| Stage | 4.3 |
| Built from | DLG, BCS, CRE — companion dialog globals (`dlg_index.csv` globals_set/read), the `Fortress_*` endgame family, banter banner dlgs (BGRACE/BMORTE/BNORDOM/BANNAH/BVHAILOR), area docs (stage 3) |
| Done when | all seven are covered |

**Counting note.** The game data shows SIX joinable companions — each owns a `Fortress_*` rooftop
flag (Annah, Dak'kon, Fall-from-Grace, Morte, Nordom, Vhailor; set by scripts 1204A1/D1/G1/M1/N1/V1
in AR1204, VERIFIED names). The skeleton's "seven" is covered by adding the seventh `Fortress_*`
flag: **Ignus** (`Fortress_Ignus`, `Fortress_Ignus_Battle` in AR1201) — an endgame BOSS, not a
joinable companion. All seven Fortress flags are covered below.

**Banter system.** Banner dialogs BGRACE / BMORTE / BNORDOM / BANNAH / BVHAILOR set
`X_Talked_Y` globals (e.g. `Grace_Talked_Nordom`, `Morte_Talked_Nordom`, `Nordom_Talked_Annah`,
`Morte_Talked_Grace`). These fire on companion proximity — new encounters must not fire in the
same area/window as an active banter (banter risk per companion below).

## Annah

- **Joining**: first meeting is a cutscene in AR0400 (Smoldering Corpse Area):
  `Annah_AR0400_Cut_Scene` SET1 (BCS 0110CUT4) → SET2 (DANNAH); `0110_Cut_Scene` SET1 (DPHAROD) → SET2 (DANNAH) (VERIFIED, Q57). She is placed
  in the Mortuary (AR0200) before that (mortuary.md:75). Joining dlg: DANNAH (j=7).
- **Reactions**: `Annah_Accuse`, `Annah_Accuse_Grace`, `Annah_Prejudice_Morale`,
  `Annah_Talked_Grace`, `Annah_Talked_Morte` (set by DANNAH/DGRACE/DMORTE).
- **Conflicts**: with Fall-from-Grace — `Annah_Accuse_Grace` (set by DANNAH, read by DANNAH).
- **Enemies**: UNKNOWN from data (her race/hostile flags not traced).
- **Endgame**: `Fortress_Annah` (set by 1204A1, AR1204 rooftop scene).
- **Banter risks**: BANNAH banner; `Nordom_Talked_Annah`, `Morte_Talked_Annah`, `Grace_Talked_Annah`.

## Dak'kon

- **Joining**: location UNKNOWN from data (joining dlg DDAKKON; his githzerai circle line
  `Dakkon_Circle` suggests the Lower Ward/Foundry area — INFERRED, unconfirmed).
- **Reactions**: `BD_DAKKON_FAITH`, `BD_DAKKON_MORALE` (set by DDAKKON, j=40; morale read by
  BALDUR, DANNAH, DGRACE, DIGNUS, DNORDOM, DVHAIL…), `BD_TWO_DEATHS`, `Dakkon_Gi…`, `Anazi_Help`.
- **Conflicts**: faith/morale collapse is his arc (`BD_TWO_DEATHS`); `Belief_Kill_Vhailor` is read
  by DVHAIL with `BD_DAKKON_MORALE` in scope (interaction UNKNOWN).
- **Enemies**: githyanki-adjacent (`Kill_Githyanki_KAPUTZ` flag exists; link unconfirmed).
- **Endgame**: `Fortress_Dakkon` (1204D1, AR1204).
- **Banter risks**: no B* banner sets Dak'kon lines in the index — UNKNOWN.

## Fall-from-Grace

- **Joining**: location UNKNOWN from data (DGRACE, j=51 — the second-largest journal holder).
- **Reactions**: `Fell`, `Fell_Arm`, `Fell_Work`, `Fell_Ravel_Warning` (the Fell line; identity
  UNKNOWN — Q59), `Chaotic_Grace_1/2` (read; chaos reactions), `Know_Grace_ExSlave` (set by
  DVRISCH — she was an ex-slave, VERIFIED global name), `Deionarra_SS_Grace`.
- **Conflicts**: `Annah_Accuse_Grace` (Annah vs Grace); `Grace_Pre…` (prejudice line, set by
  DVHAIL).
- **Enemies**: UNKNOWN.
- **Endgame**: `Fortress_Grace` (1204G1, AR1204).
- **Banter risks**: BGRACE banner sets `Grace_Talked_Nordom/Morte/Annah`.

## Morte

- **Joining**: location UNKNOWN from data; his skull is found in the Mortuary area (INFERRED from
  AR0200-0205 content, unconfirmed). DMORTE is the largest dialog in the game: 743 states, 1663
  transitions, j=25.
- **Reactions**: `BD_MorteStory`, `Aelwyn` (his dead lover — INFERRED from name; unconfirmed),
  `Adyzoel` (AR0400), `BariA` (AR0400), `Able`, `Grace_T…`, `Annah_Talked_Morte`.
- **Conflicts**: UNKNOWN.
- **Enemies**: UNKNOWN.
- **Endgame**: `Fortress_Morte` (1204M1, AR1204).
- **Banter risks**: BMORTE banner sets `Morte_Talked_Nordom/Annah/Grace`; `CW_Able_Morte` (AR0600).

## Nordom

- **Joining**: location UNKNOWN from data; his line runs to Mechanus (`Know_Mechanus`,
  `Know_Director_Truth`, `Know_Sour…` — set by DNORDOM, j=12; "Director" identity UNKNOWN — Q59).
- **Reactions**: the `Know_*` family above; `CW_Able_Nordom` (AR0600).
- **Conflicts**: UNKNOWN.
- **Enemies**: UNKNOWN (modron vs githyanki lore suggests it; unconfirmed in data).
- **Endgame**: `Fortress_Nordom` (1204N1, AR1204).
- **Banter risks**: BNORDOM banner sets `Nordom_Talked_Annah/Grace/Morte`.

## Vhailor

- **Joining**: location UNKNOWN from data; he appears in the Curst prison area (AR0702: "Vhailor,
  Trias, Cassius, the prisoners" — curst_and_carceri.md:143, VERIFIED placement).
- **Reactions**: `Belief_Kill_Vhailor` (set by DVHAIL, read by DTRANS — the player can come to
  believe Vhailor should die; this feeds the endgame), `Annah_Accuse`, `Grace_Pre…`.
- **Conflicts**: `Fortress_Vhailor_Battle` (AR1201) — a battle flag exists; who fights whom is
  UNKNOWN (Q59).
- **Enemies**: UNKNOWN.
- **Endgame**: `Fortress_Vhailor` (1204V1, AR1204) + `Fortress_Vhailor_Battle` (AR1201).
- **Banter risks**: BVHAILOR banner exists (listed in BGRACE next_dlgs) but sets no indexed
  globals — UNKNOWN.

## Ignus (the seventh Fortress flag — boss, not companion)

- **Role**: endgame boss. `Fortress_Ignus` (set by 1204I1) + `Fortress_Ignus_Battle` (set by
  AR1201). Not joinable; no banter set.
- **Encounter note**: AR1201 is a battle floor (Ignus + Vhailor battle flags) — new encounters
  must stay out of AR1201 entirely.

## Open questions (stage 4.3)

1. **Q60** Joining locations for Dak'kon, Grace, Morte, Nordom: trace the joining dlg triggers
   (area scoping in the dlg JSONs) or the CRE placement in the ARE files.
2. **Q61** `Aelwyn` (Morte) and the Adyzoel/BariA pair (AR0400): confirm their roles from dlg text
   before the companions doc cites them beyond name level.
3. **Q62** Banter trigger conditions: the `X_Talked_Y` globals mark banter COMPLETION; the
   trigger conditions (area + companion-present checks) live in the B* banner dlg bodies — pass
   pending with Q57.