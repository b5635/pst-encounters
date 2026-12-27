# Mausoleum redo: the optional component

| Status | in progress |
|---|---|
| Date | 2026-12-26 |
| Built from | INI/ARE/BCS/DLG of AR0208 and AR0209, `STRDIARY`, BG2/IWD creature and item files, `mm` stat records |
| Done when | the owner has played it and is happy with the balance |

Component 10 of the tp2 (`pst_encounters_mausoleum`), installable with or without the ambushes. Everything is in `modgen.py`:
the creatures (`tomb=True`), `CASTERS`, and `TOMB` (who stands where). It writes `lib/mausoleum.tpa` and `baf/tomb/`.
`lib/ports.tpa` holds the ported sprites both parts need.

## The game's own Mausoleum [VERIFIED]

- AR0208: 27 skeleton workers (SKELW1/3/4/5, 10-15 hp, 65 xp) and 2 giant skeletons (SKELG1, 40 hp, 175 xp). Four of the
  workers are the ambush at (4040,2502). AR0209: 6 more workers and Strahan (level 7 mage, 25 hp, 5 spells).
- Strahan wants lichdom, lacks a drop of immortal blood and raises the interred to search for it (`STRDIARY`). The Guardian
  Spirit guards those dead and asks for his death (`DGSPIRIT`). Norochj sends the player (`DNOROCHJ`).
- When Strahan dies the raised dead die (`0208ATAK`, `0209SKLD`) and respawning stops. He sets `Spirit_Quest` = 3 (`0209NECR`).
- AR0207 leads to AR0109, not to the Mausoleum. Left alone.

## Creatures

| CRE | Sprite | hp / ac / thac0 / att | Damage | XP | Spells |
|---|---|---|---|---|---|
| XQTSKS, XQTSKA Skeleton | MSKT, sword or axe | 16 / 7 / 18 / 1 | 1d6 | 75 | |
| XQTGUS, XQTGUA Skeleton Guardian | MSKA, sword or axe | 26 / 5 / 17 / 1 | 1d8 | 150 | |
| XQTPRI Skeleton Priest | MSKA, mace | 26 / 5 / 17 / 1 | 1d6 | 250 | Curse, Spiritual Hammer x3 |
| XQTMAG Skeleton Mage | MSKT, unarmed | 18 / 7 / 19 / 1 | 1d4 | 250 | Magic Missile x2, Chromatic Orb, Blindness |
| XQTGHA Ghast | PST ghoul 0xF01A, recoloured | 28 / 4 / 17 / 2 | 1d6 + hold | 300 | |
| XQTFND Bone Fiend | MSKB | 45 / 3 / 15 / 2 | 1d8 | 650 | |
| XQTNEC Necromancer (level 7) | PST 0xF013, the ambushes' XQNECR colours | 30 / 7 / 18 / 1 | 1d6 | 500 | Shroud of Shadows, Vampiric Touch x2, Adder's Kiss x2, Horror, Blindness, Magic Missile x2 |

- References: IWD `KTSKT2` (hp 16, ac 7, thac0 18), `KTTGA2` (hp 25, ac 6, thac0 17), `GHAST` (hp 28, ac 4, thac0 17, 2 attacks,
  650 xp); BG2 `GHAST01` (hp 29, ac 4, thac0 14, 3 attacks); mm p. 131. [VERIFIED]
- The ghast's claw is `ISWD1D6` with opcode 109 and a save against death, like `GHAST1` in both games. That one holds for 36 s
  (IWD) or 42 s (BG2); ours on every other hit and for 6 s, so that it cannot hold a lone
  Nameless One until he dies. PST's own `M3CTEETH` holds on 33 % of hits for 6 s, without a save.
- The Bone Fiend is weaker than the ambush one (XQSKF, 60 hp). XP is low because the dead respawn.
- The priest and mage cast with IWD's CA and SP frames. BG2's MSKA has none, IWD's fit its frames (`EXTRA_SEQ` in `ports.py`).

## Who stands where

| Place | Before | Now |
|---|---|---|
| Crypt 8 (1807,1462) | 4 workers | 6 workers |
| Junction (2780,1595) | giant skeleton | same |
| Crypts 1-3 (3700,665) | 4 workers | 3 skeletons, 2 workers |
| Crypt 7 (346,2085) | 4 workers | skeleton mage, 3 skeletons |
| Crypt 12 (2547,2117) | 4 workers | 2 guardians, 2 skeletons |
| Crypt 9 (3175,1107) | 3 workers | ghast, skeleton, 1 worker |
| Crypts 5-6 (2057,3060) | 4 workers | skeleton priest, 2 guardians, 2 skeletons |
| Strahan's door (617,3043) | giant skeleton | necromancer, giant skeleton, 2 guardians |
| Trap (4040,2502) | 4 workers | 4 skeletons |
| Sanctum, AR0209 | 6 workers | 2 Bone Fiends, skeleton priest, guardian, 2 workers |

## How it hooks in [VERIFIED in the scripts]

- Only the `critters` lines of AR0208.INI and AR0209.INI change, plus new sections. The install stops with an error if another
  mod changed those lines.
- The area script ends a round of spawns once every original SPECIFIC (21, 90-99, 103-115) is present. All of them stay in
  use; extra creatures have 200 to 208. The game uses 108 and 115 twice, so two of its own creatures should never come [INFERRED].
- The trap's four skeletons are placed by the area script itself (`XQTTRAP.baf`, on the game's own trigger). Through the INI group
  `[trap]` they came late or only two of four, although the trap had gone off (`0208_Trap_Spawn` 1, seen in game 2026-12-26) [VERIFIED].
- The new undead die with Strahan. The necromancer is alive and does not, so if she is still up she fights on. Once killed she stays dead: her script removes any later copy the spawn group brings. In the sanctum they wait for `0209_Attack`, which his cutscene sets after his speech.
- Strahan, his cutscene, the Guardian Spirit and both quest variables are untouched.
