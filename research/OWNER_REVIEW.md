# Owner review package — Phase A open judgments (stage 6.4 + gates)

Built: 2026-12-16 (round 19). Updated 2026-12-17 (no-source pass: A.9/A.10/A.11/B.7/E.2 moved).
One list of everything waiting on an owner call before Phase A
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
   8 HD CE / Speaking Snake 4 HD + quest spirits); the mm p320 image comparison is **DONE
   2026-12-16** — the Giant Snake / Speaking Snake column assignment is resolved in
   [bg2_64_mappings_draft.md](creatures/bg2_64_mappings_draft.md). The SNAKEG01 ambiguity and
   Boalisk stat-bulking remain owner-flagged.
10. **4 no-source families — RESOLVED 2026-12-17, except two owner calls.** Golem Mini `0X7F40`
    resolves onto the mm Golem entry's Clay column (the CRE is race GOLEM_CLAY, "Lesser Clay
    Golem"; record mm-clay-golem). Greatcat Panther `0X7F0A` resolves onto mm "Cat, Great" p36
    (Leopard column) + game-file CREs (Panther/Jaguar/Guenhwyvar/Faldorn/Fell Cat) — the unique
    bodies (Guenhwyvar / Faldorn / Fell Cat) still need a leave-behind vs rule-4-re color ruling.
    **Burning Man `0X7314` and Dancing Sword `0X7F19` remain no-source** (word-boundary grep of all
    17 held books: zero hits) and carry game-file evidence: Burning Man = BG2 GOLBUR01, race
    GOLEM/ELEMENTAL_FI (hp 120 / ac 0 / th 3; nearest printed proxy = mm Elemental Fire column
    pp98-106; GOLBUR01 ability-item contents UNKNOWN); Dancing Sword = an AD&D magic item (DMG,
    not held; only held mention psmc1 p106 molydeus-axe flavor; the sprite's CREs are
    magic-item riders). Owner call for both: drop, port-from-game-file (PARTIALLY VERIFIED), or
    supply a source.
11. **Flagged grab-bag members — Yochlol RESOLVED 2026-12-17:** psmc2 PDF p112-114 / printed
    111-113 (entry "TANAR'RI, YOCHLOL (LESSER)", image-verified; record psmc2-yochlol): four body
    forms, AC 10 (4 spider), HD 6+6, 8 tentacles 1d4+4, spider poison (save or die), spell-like at
    will as 6th-level (charm person / spider climb / stone shape / web) + psionics, cold iron/+2
    only, MR 50%, XP 11,000. Mapped: poison → Adder's Kiss `SPWI201`, charm → Friends `SPWI114`
    (weak); dropped: climb/stone shape/web/gaseous/psionics; immunities passive. Game file: BG2
    YOCHLO01 (0x1100) + GORTAN3 (0x7F29). The earlier "no cached source" claim was a bad grep
    (`book_text.py grep` unreliable; Select-String over cached pages is ground truth).
    **Hakeashar and Nishruu remain no-source** but with game-file evidence: BG2 CREs HAKSU
    (hp 92 / ac 8 / th 9) and NISHRUSU (hp 72 / ac 10 / th 11), both OGRE_MAGE-class with wizard
    lists (SPWI112/211/213/217/308/317) + the NISHRUU ability item + the NISHRU01 script; psmc3
    p128 index cross-references "hakeashar (MA2)" — a book the project does not hold. Owner call:
    supply the MA2 source, port game-file-only, or drop.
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
7. **14 no-source IWD families — RESOLVED 2026-12-17.** Five got printed sources: Remorhaz
   (mm p301, record mm-remorhaz; cross-checked against mc1 p117), Beetle Black (mm p18
   Bombardier/Boring columns — the IWD CREs are literally named Bombardier/Boring Beetle; acid
   cloud → **Acid Storm `SPWI701`**, PST does have an acid spell), Boar Arctic (mm p241 Boar, Wild
   — the earlier "NO MM entry: Boar" claim was wrong), Rabbit (mm p241 Rabbit row), Fiend Red
   (**psmc1 p029 Pit Fiend** — the earlier "no stat block" note had checked p017-023 hierarchy
   prose only; mapped: fireball→Fiery Rain, wall of fire→Conflagration, produce flame→Seeking
   Flames, pyrotechnics→Blindness (weak), hold person→Horror (partial), symbol of pain→Litany of
   Curses, fear aura→Horror; wish/gate/detects/invis/polymorph dropped). Three resolved by
   proxy/partial: Greatcat Panther (mm Cat, Great Leopard column), Deva Monadic Fallen (psmc1-deva
   + the IWD design flip is game-file: DEVAEVIL script/dialog + priest spell lists), Beetle Copper
   (mm p18 table as the generic beetle source; the CREs are game-customized "Beetle" stats).
   **Six remain game-file-only owner flags:** Groundhog (not in the mm Mammal table; trivial
   critters hp 4 / ac 7 / xp 15), Dancing Sword, Animated Plate Bronze/Green/Dark (no stat block in
   any held book; game file rich: IMMUNE2/SEEALL/BDCONSTR items, op233 proficiencies, EFSPAWN1
   spawn scripts, dialog bosses Vexing Thoughts / Lethias), Golem Ice (mm Golem entry has no ice
   column; game file: 5 "Ice Golem Sentry" CREs + ICEGOLEM item + SPAWN scripts). Owner call for
   the six: drop, port-from-game-file (PARTIALLY VERIFIED), or supply a source.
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
2. ~~mm p320 image comparison to pin the Snake Giant/Speaking columns (A.9).~~ **DONE 2026-12-16**
   (resolved in [bg2_64_mappings_draft.md](creatures/bg2_64_mappings_draft.md)).
3. psmc remainder + abyss stats passes (optional enrichment; stage 7 optional tail).

## Coverage snapshot (updated 2026-12-17)

- creature_lore_database.json: **88 image-verified records** (mm + psmc1/2/3 + mc1 cross-check);
  7 added 2026-12-17 (psmc1-pit-fiend, mm-remorhaz, psmc2-yochlol, mm-beetle-bombardier,
  mm-beetle-boring, mm-boar-wild, mm-rabbit).
- BG2: **61/61 families dispositioned** (2026-12-17 no-source pass); [family_report.md](creatures/family_report.md) done.
- IWD: **73/73 families dispositioned** (5 printed sources + 3 proxies + 6 game-file-only flags,
  2026-12-17).
- Stage 5 close-out: BG2 keep-pool 718 CREs fully triaged; stages 5+6 closed
  ([porting_triage.md](creatures/porting_triage.md) Close-out).
- 6.3: all 24 humanoid_second_pass flags judged (11 leave / 4 drop / 9 keep) in
  [porting_triage.md](creatures/porting_triage.md); 6.2 usage index done (round 21).