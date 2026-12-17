# Installing animations

| Status | in progress |
|---|---|
| Stage | 8.3 |
| Built from | WeiDU docs, PST-UB-Reloaded TP2, sandbox |
| Done when | each example was run in the sandbox |

**Sandbox-run blocker:** no `weidu.exe` available (searched 2026-12-17 — see weidu_overview.md).

## BAMs, id INI, ANIMATE.IDS

Three layers (VERIFIED 2026-12-17):

1. **BAM** = animation frame data. 2,704 in PSTEE; `bam.py` parses all 40,656 BAMs across the
   three games clean (PST first-cycle decode on every file; BG2/IWD sampled 393); `preview NAME`
   renders frame sheets.
2. **F####.ini** = the animation-**type** definition (103 files in PSTEE — e.g. F000 = Abishai:
   `animation_type=F000`, `attack1=cat1abs`…). Loaded by CGameAnimationType::Unmarshal /
   CGameAnimationTypePlanescapeCharacter::SetNewAnimation. These are **not** spawn files
   (spawning.md) — a common confusion. The F000-range types are PSTEE-era additions (stage-2
   notes, PLAN.md: "new animation types (F series, VVC01)").
3. **ANIMATE.IDS** = the animation-ID → name registry (142 entries: 0xf000 Abishai_Black,
   0xf001 Advocate, 0xF101 STAR_Iron_Golem, 0xD400 STAR_Mortuary_Ghost, 0x2000
   STAR_Foundry_Gears…). A CRE's animation id must appear here (or be added) to resolve.

## Taking files from the player's own BG2/IWD install so we ship no game art

- Policy (CLAUDE.md): no game art ships in the mod. Ported creatures **reuse PST animations**
  (allowed_creatures.md maps BG2/IWD creatures → PST sprites; stage-2 port kit proves the route:
  E400/MGO1 goblin rendered on PST's THUGV1).
- When a BG2/IWD animation genuinely must be added as a new PST type: extract the BAMs at install
  time from the player's own BG2:EE / IWD:EE install (COPY from absolute path — see
  sound_installation.md for the pattern), write the F####.ini, and register the id. WeiDU-docs-
  level; example not run (no binary).
- The stage-2 port test (owner gate) validates the reuse route first; new-type installation is
  only needed if the owner wants sprites PST does not have.

## Finding a free id

- `FIND_FREE_ANIM_SLOT` (A7_PSTEEFunctions.tph — VERIFIED via mod source): scans 0xF000-0xFFFF
  for the first slot whose `%hex%.ini` does not exist (`FILE_EXISTS_IN_GAME ~%hexValue%.ini~`),
  returns -1 when none is free. Use this exact pattern before allocating a new F####.ini.
- Additional checks before committing a new type: ANIMATE.IDS name/id collision (142 entries),
  the F-file key set (`animation_type`, `attack1…` — mirror F000.ini), and the CRE side
  (animation id field via cre.py).
- Not run in sandbox (no WeiDU binary); the function itself is proven by UB-Reloaded shipping it.
- **Real example (VERIFIED 2026-12-17 — inst_diff + file reads):** UB-Reloaded's Alu-fiend
  bestiary entry needed a brand-new animation type. It added the ANIMATE.IDS entry
  `0xF063 cl_4_Alufiend_Female` (142 → 143 entries), a new F063.INI (`// Alu-fiend Female`;
  `[general] animation_type=F000`, move_scale/ellipse/color_blood/color_chunks/sound_freq/
  personal_space/cast_frame; `[monster_planescape] attack1=dat1aaf … run=drunaaf` — the "aaf"
  sound set), and a CRE referencing 0xF063. F063 was the free slot in PSTEE (103 F-files exist;
  F000-F062 occupied). That is the FIND_FREE_ANIM_SLOT pattern executed on PST:EE — the template
  for any new animation type we might need.