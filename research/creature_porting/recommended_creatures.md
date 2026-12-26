# Creatures worth porting

| Status | done |
|---|---|
| Stage | 12 |
| Built from | stage 9 |
| Done when | each has both grades, a spec, and a place in an encounter |

The roster below is a **proposal** — the owner picks at G2a. Every roster family has both grades
(feasibility + lore fit, from [porting_feasibility.json](porting_feasibility.json) and
[cross_game_comparison/comparison.md](../creatures/cross_game_comparison/comparison.md)), a spec in
[individual_creatures/](individual_creatures/), and a place in an encounter from
[../encounters/encounter_candidates.json](../encounters/encounter_candidates.json). Stats quoted
here are real rows from `icewind_dale/cre_full.csv` / `baldurs_gate_2/cre_full.csv` and the family
CSVs — no invented numbers.

## Roster

| Family | Anim | Source rep (real stats) | Feasibility | Lore fit | Spec | Place in an encounter |
|---|---|---|---|---|---|---|
| Skeleton Warrior | `0XEB10` | iwdee:LSKARMMS — xp 56, hp 7, AC 7, thac0 19, 1 attack, SKELETON_WARRIOR | animation_remap + cre_conversion + sound_conversion (15 sound ids) | strong (mm p317; Mortuary/catacomb undead ground) | [skeleton_warrior.md](individual_creatures/skeleton_warrior.md) | ENC-AR1403-01 spike-trap gallery (4x, AR1403 verdict `add`) |
| Skeleton Monster | `0XEB00` | iwdee:KTSKT1 — xp 65, hp 8, AC 7, thac0 19, 1 attack, no scripts | animation_remap + cre_conversion + sound_conversion (15) | strong (mm p315) | [skeleton_monster.md](individual_creatures/skeleton_monster.md) | ENC-AR1405-01 sealed crypt (5x, AR1405 `add_neutral`, variable-gated) |
| Skeleton Fiend | `0XEB20` | iwdee:BON8005 — xp 4000, hp 50, AC -4, thac0 9, 2 attacks, SKELETON_BANEGUARD | animation_remap + cre_conversion + sound_conversion (18) | strong (mm p315) | [skeleton_fiend.md](individual_creatures/skeleton_fiend.md) | ENC-AR1402-01 crypt custodian (3x + PST HARGRI priest, AR1402 verdict `add`) |
| Greatcat Panther | `0X7F0A` | bg2ee:CATJAG01 — xp 420, hp 33, AC 6, thac0 17, 3 attacks, S18/D11, HUNTER_CREATURE | animation_remap + cre_conversion + sound_conversion (8) | specific_environments (mm "Cat, Great" p36 via Leopard column proxy + game file, resolved 2026-12-17) | [greatcat_panther.md](individual_creatures/greatcat_panther.md) | ENC-AR3013D-01 bookshelf stray (1x, AR3013D verdict `add`); optional Rubikon rotation addition |
| Troll | `0X7F00` | iwdee:CDTROLL1 — xp 1400, hp 50, AC 4, thac0 13, 3 attacks, S15/I16/D14, items TROLL01/TROLLREG/TROLLIMM/TROLLBOO/MONHP1 | animation_remap + cre_conversion + sound_conversion (11) + spell_mapping (chieftain -> priest pool; regeneration -> passive, family_report POC) | planar_visitor (mm p349; Wells port hook) | [troll.md](individual_creatures/troll.md) | optional guardian for ENC-AR1405-01 (owner adds at G2a; the candidate lists Skeleton Monster today) |
| Wizard Eye | `0X7F38` | iwdee:WIZEYE (the family's only CRE) — xp 0, hp 2, AC 6, 0 attacks, op268 fog-of-war + op144 button | animation_remap + cre_conversion + sound_conversion (3) | needs_justification (psmc2 "Observer"; spy, not soldier) | [wizard_eye.md](individual_creatures/wizard_eye.md) | optional for ENC-AR0603-01 sensorium vision (shows an observer's home plane) |

Six families, four of them skeleton-family — the catacombs are the game's emptiest verdict-`add`
ground and the skeleton lore is fully sourced (mm pp315-317). Troll and Wizard Eye are optional
add-ons the owner can drop without touching the rest.

## Waiting list

Families that are feasible and/or lore-fit but wait on an owner decision or a placement:

- **Fire mephit on the Imp sprite** (`0X7F03`) — Fiery Rain SPWI313 mapped (family_report POC);
  the owner left fire elementals out of the hedge-wizard group (modgen.py, 2026-12-18). A mephit
  is a different creature, but fire content is the owner's call.
- **Beholder** (`0X7F02`/`0X7F15`) — mm p21; signature rays mostly dropped (no PST analogue;
  bg2_64_mappings_draft.md). Owner call.
- **Golem Iron / Golem Clay** (`0X7F04`/`0XE250`, `0X7F07`) — iron gas -> Cloudkill SPWI501 mapped;
  clay verified in game by the port test (Q1); mm pp166-167. PST already has its own iron golem
  body (COAX/IRONGOLM, 0xF101). The owner dropped the Foundry golem group — a rare golem is the
  owner's call.
- **Demilich** (`0X7F0E`, BG2) — howl -> Power Word, Kill SPWI909 (family_report); mm p222; the
  Eternal module's port hook; gems/curse dropped. Rare/miniboss placement TBD.
- **Efreeti Noble** (`0X7F41`) — mm p126; the Eternal module's port hook; caster variant is a
  design choice (iwd_64_mappings_draft.md owner list). Rare placement TBD.
- **Fiend Red (Pit Fiend)** (`0X1104`) — resolved to psmc1 p029 on 2026-12-17 (family_report);
  the owner dropped the Fiend broker group — any fiend needs an owner-approved reason.
- **Fiend Green (Nabassu)** (`0X1103`) — psmc1 p107, CRE-name verified (DEMNABSU); same fiend hold.
- **Celestials** — Deva Monadic (`0X7F3C`), Planetar (`0X7F4C`/`0X7F4D`), Solar (`0X7F3B`):
  psmc1 p7/p10; needs_justification in Sigil; PST has TRIAS (0xF044) as a partial. Placement TBD.
- **Marilith** (`0XE25C`) — mm p337; tanky caster design choice; the fiend hold applies.
- **Aquatics** — Sahuagin (`0X7F09`/`0XE261`, mm p306), Water Weird (`0XEF10`, mm p104): Sigil has
  no fitting water; needs a portal/spill reason.
- **Underdark fungus** — Myconid (`0XE600`/`0XE610`, mm p264), Shrieker (`0XEA00`, mm p120),
  Shambling Mound (`0X7302`, mm p293): no Sigil analogue; dungeons/Rubikon only with a reason.
- **Cold and underdark monsters** — Remorhaz (`0XE253`, mm p301), Tundra Yeti (`0XE25D`, mm p368),
  Umber Hulk (`0X7F11`/`0XE0D0`/`0XE25B`, mm p352; gaze -> Confusion SPWI402 mapped):
  planar_visitor; placement TBD.
- **Other planar visitors** — Cyclops (mm p133), Ettin (p135), Minotaur (p252), Harpy (p184),
  Histachii (p370), Lizard Man x3 (p227), Orog x3 (p281), Kuo-Toa (p215), Giants x4, Salamanders x2
  (mm p103 / psmc3 p45), Beetles x4 (mm p18; Bombardier -> Acid Storm SPWI701 mapped), Snake
  (p320), Mist Creature (mm Vampiric Mist p254): all feasible, none placed yet. Note: **Orog and
  Yuan-ti are already ported in the mod** (bounty hunters group 16, flesh traders group 13) — those
  are extensions, not new ports.
- **Game-file-only families** (no held-book source; owner hold, 2026-12-17 no-source pass):
  Burning Man (`0X7314`), Dancing Sword (`0X7F19`), Hakeashar, Nishruu, Groundhog (`0X7F20`),
  Animated Plate Bronze/Dark/Green (`0XE240`/`0XE241`/`0XE242`), Golem Ice (`0XE0F0`).

## Rejected

- **Otyugh** (`0X7F08`) — sprite off the allowed list; the owner dropped the Otyugh group
  2026-12-18 (modgen.py comment). The mechanism itself works (the port test drew the otyugh
  sprite, Q1) — the rejection is a list decision, not a technical one.
- **Named uniques, left behind:** Guenhwyvar, Faldorn and the Fell Cats (unique bodies,
  family_report owner queue); Bhaal and Melissan (named story NPCs, s63_curation.csv);
  Demogorgon/Raver/Slayer specials (owner queue); Acaste the ghoul queen (do_not_touch.md);
  Iced Bones, Icasaracht's Soul Gem and Panther Spirit (excluded from representative picks).
- **No-sprite species:** yugoloths (no sprite — owner decision, hellbound/law notes); slaad,
  nic'epona, titan, spinagon, erinyes, barbed devil, chasme, molydeus, hamatula, bar-lgura,
  cambion, owlbear, griffon/wyvern, bloodworm (wells notes: not portable); the 13 uncaged species
  with no PST match (none on the allowed list either).
- **Humanoid sprites as creatures** — PLAN rule 2: humans and humanoids are new CREs on PST's own
  bodies, never ported sprites. The IWD keep pool has 0 humanoids; BG2's 24 humanoid second-pass
  flags were judged 11 leave / 4 drop / 9 keep (stage 5 log).
- **Ability gaps are not rejections but they prune:** polymorph, wind, summon/gate, sleep,
  hallucination and exact level drain have no PST analogue and are dropped, not faked
  (family_report.md).