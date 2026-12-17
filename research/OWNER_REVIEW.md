# Owner review package — Phase A open judgments (stage 6.4 + gates)

Built: 2026-12-16 (round 19). One list of everything waiting on an owner call before Phase A
research can close into the stage-9 comparison / G1 summary. Every item carries a pointer;
nothing here invents facts — choices are labeled INFERRED in the source docs until the owner
rules on them. Phase lock: no mod code before gate G2; this package is research-side only.

## A. BG2 mapping choices to confirm or overturn — [bg2_64_mappings_draft.md](creatures/bg2_64_mappings_draft.md)

1. **Salamander Frost `0XE910` cold aura = passive.** PST has cold spells (Ice Knife `SPWI207`,
   Cone of Cold `SPWI502`, Fire and Ice `SPWI506`, Stygian Ice Storm `SPWI705`) but no aura
   analogue. Confirm passive, or pick a spell as owner-chosen flavor.
2. **Deva Monadic `0X7F3C` + Solar `0X7F3B` spell-likes → PST pool.** The psmc spell-like lists
   overlap PST partially; each needs a per-spell verify (heal, dispel magic, true seeing, wind
   walk, etc.). Confirm the per-spell calls or supply owner assignments.
3. **Wizard Eye `0X7F38` = psmc2 Observer.** Eye-rays map where PST has analogues
   (fear → Horror `SPWI213`, death → Deathbolt `SPWI803`, freezing sphere → Cone of Cold
   `SPWI502`); telekinetic forceful-hand, missile deflection and psionics dropped. Confirm.
4. **Orog ×3 tier assignment** (base / leader / chief from the mm "Orc" entry's Orog column +
   p282 prose) — INFERRED tier mapping onto `0XE700/E710/E720`. Confirm.
5. **Tanarri `0X1100` member calls:** Nabassu (psmc1 p107) vampiric touch → `SPWI309`,
   energy drain + gate dropped; Planetar-on-demon-sprite oddity (sprite body-only per rule 3);
   story demons (Fear/Greed/Pride/Selfishness/Maadrazel/Tahazzar) left behind. Confirm.
6. **Mist Creature `0X7F35` member calls:** Spellhaunt magic drain dropped (no PST analogue);
   Vampiric Mist blood drain passive/dropped. Confirm.
7. **Otyugh `0X7F08` + Kuo-Toa Large `0X7F28`:** all passive/special-attack, no PST spell. Confirm.
8. **Water Weird / Shambling Mound / Snake (BG2 side):** drowning pull and entangle/suffocation
   dropped (VERIFIED PST gaps); Snake variant abilities dropped/passive. Confirm.
9. **Snake `0X7F13` column assignment:** CRE check done (Snake 1 HD / Giant Snake 5 HD / Boalisk
   8 HD CE / Speaking Snake 4 HD + quest spirits); the Giant Snake and Speaking Snake mm-column
   assignment awaits an mm p320 image comparison (open research task, not owner-blocked).
10. **4 no-source families (owner judgment):** Burning Man `0X7314`, Golem Mini `0X7F40`,
    Greatcat Panther `0X7F0A`, Dancing Sword `0X7F19` — no cached book source at all. Drop,
    recolor from a nearest proxy, or supply a source?
11. **Flagged grab-bag members with no cached source:** Yochlol, Hakeashar (psmc3 index tags it
    "(MA2)", a book we do not hold), Nishruu. Same question as 10.
12. **6 animal families = passive;** Rabbit `0X7F2A`-family quest objects left behind. Confirm.
13. **4 rule-4 specials** (Demogorgon / Raver / Slayer / Melissan — Melissan + Bhaal are named
    story NPCs, left behind). Confirm.
14. **Hidden BG2 casters in carry-over families** ([caster_variants_bg2.csv](creatures/caster_variants_bg2.csv),
    round 23): 22 of the 40 shared families hide BG2 CREs with spell columns (134 CREs). Named
    unique casters riding shared sprites (Sunnis, Zaaman Rul, Chan, Unseeing Eye, Dormamus,
    The Winged, Thassk Kun, Velithuu, Nilthiri, Borok-Tosst, Joolon) need a leave-behind/port
    ruling; any carry-over family ported WITH caster members needs the spell-mapping pass.
    IWD mirror (round 26): [caster_variants_iwd.csv](creatures/caster_variants_iwd.csv) — 12 of
    the 40 shared families hide IWD casters (35 CREs), incl. Icasaracht's Soul Gem on Skeleton
    Monster (50,000 xp), Yuan-Ti ×7 and Yuan-Ti Elite ×8 (incl. a "High Archer" sprite-reuse
    trap), Dust Mephit/Quasit on Imp (xp-0 innates), Deva, Efreeti Noble ×3, Lizard Man
    Shaman ×4. Same rulings apply.

## B. IWD mapping choices to confirm or overturn — [iwd_64_mappings_draft.md](creatures/iwd_64_mappings_draft.md)

1. **Wight energy drain = PARTIAL:** Vampiric Touch `SPWI309` is HP/THAC0 drain, not exact
   level-drain (PST gap). Accept PARTIAL or drop.
2. **Imp stinger:** Adder's Kiss `SPWI201` (recommended, thematic) vs Power Word Kill `SPWI909`
   (instant-death). Both name-based — spell descriptions unverified.
3. **Yeti paralysis stare → Horror `SPWI213`** (closest freeze-in-place fear; PST has no
   sleep/stare-paralysis). **Harpy song → Friends `SPWI114`** vs Submerge the Will `SPWI119` /
   Tasha's Derisive Laughter `SPWI308`. Confirm picks.
4. **Air Elemental signature loss:** whirlwind cone dropped (PST wind gap). Accept the loss.
5. **Caster design lists** (owner picks exact PST assignments): Troll chieftain, Yuan-ti temple
   casters, Efreeti innate list, Marilith fixed powers, Deva Monadic spell-likes, Planetar
   spell-likes, Fire Giant band shaman/witch doctor, Frost Giant shaman/witch doctor, Verbeeg
   tribe shaman.
6. **Round-15/16/18 additions:** salamander auras passive; Water Weird drowning + Shambling
   Mound entangle dropped; Snake variants dropped/passive; Observer eye-rays as in A.3;
   Fiend Green = DEMNABSU = Nabassu (name-verified) mapped with the psmc1 p107 dispositions;
   Greatcat Leopard + Wizard Eye mapped manually over matcher false-negatives. Confirm.
7. **14 no-source IWD families:** Remorhaz, Golem Ice, Animated Plate ×3, Beetle Black + Copper
   (mm Beetle, Giant table has no such columns), Boar Arctic, Groundhog, Rabbit, Deva Monadic
   Fallen, Fiend Red (DEMPITSU = Pit Fiend — prose mentions only, psmc1 p017-023), Greatcat
   Panther, Dancing Sword. Drop / proxy / supply source?
8. **Representative-rule outlier:** highest-xp default picks oddities (e.g. "Balor" on the
   Golem-Clay sprite `0x7F07`). Owner rule for family representatives?

## C. PST-native spell effect verification (blocks finalizing some maps)

Adder's Kiss `SPWI201`, Submerge the Will `SPWI119`, Tasha's Derisive Laughter `SPWI308` —
**round-27 partial closure**: new `tools/spell_text.py` reads the PST:EE SPL resources and
resolves header strrefs through dialog.tlk — the in-game NAMES are now VERIFIED from game files
(`SPWI201` = "Adder's Kiss", `SPWI119` = "Submerge the Will", `SPWI308` = "Tasha's Unbearable
Derisive Laughter"; also confirmed `SPWI114` = "Friends", `SPWI213` = "Horror"). But PST:EE SPLs
carry **no description text** (only `<NO TEXT>` tlk refs), so effects remain INFERRED from names;
opcode-level verification is future tooling — the IESDP opcode docs for these games DO exist
(`research/iesdp-master/opcodes/pstee.htm`, `pst.htm`), but `spl_v1.htm` has no hex offset table,
so the SPL V1 opcode layout must be derived from the files when that pass runs.

## D. Owner-dependent gates and questions (from RESEARCH_STATUS / porting_triage)

1. Stage 2 port test (Q1/Q2) and the `sandbox/` throwaway-test window.
2. Q13 / Q4 and the stage-0.2 question (see [RESEARCH_STATUS.md](RESEARCH_STATUS.md)).
3. Near Infinity access for effects/items traces beyond the parsed CSVs.
4. cage Sigil critters, hellbound yugoloths (no yugoloth sprite in either game), eternal
   no-hook list, PST FELL story role — source-book open items.
5. Q55 is playtest-gated; Q56 first-meeting DLG sweep and Q57(c) negated-`Global` flagging are
   research-side but queued behind owner priorities.
6. IWD mapping review (this package, section B) and the BG2 second pass (duplicates/townsfolk/
   cutscene) once section A is ruled on.

## E. Future tooling (not owner-blocked, queued)

1. ~~V8/V9 ARE parser~~ **withdrawn 2026-12-16 (round 21)**: BG2EE and IWD:EE AREs carry the
   same `AREAV1.0` signature as PST:EE and parse cleanly with are.py unchanged (423 + 173 areas,
   0 failures). The full 6.2 usage index now exists: `.cache/are_bg2ee/` + `.cache/are_iwdee/`
   caches, `tools/usage_index.py` → [usage_index_draft.csv](creatures/usage_index_draft.csv)
   (2,515 CRE rows: n_areas / n_actors / has_dialog_actor / areas_sample). Role inference stays
   in [usage_role_draft.csv](creatures/usage_role_draft.csv); group make-up = per-area actor
   lists in the caches. No open tooling item here.
2. mm p320 image comparison to pin the Snake Giant/Speaking columns (A.9).
3. psmc remainder + abyss stats passes (optional enrichment; stage 7 optional tail).

## Coverage snapshot (2026-12-16)

- creature_lore_database.json: **81 image-verified records** (mm + psmc1/2/3).
- BG2: 20 families mapped + Tanarri/Mist dispositioned; 4 no-source (owner).
- IWD: **59/73** families in the mapping draft; 14 no-source (owner).
- 6.3: all 24 humanoid_second_pass flags judged (11 leave / 4 drop / 9 keep) in
  [porting_triage.md](creatures/porting_triage.md); 6.2 interim roles done.