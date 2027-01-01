# Large Shadow

| Status | in progress |
|---|---|
| Source | iwdee:SUMSHAD (Shadow, family 0XEA20) |
| Evidence | `icewind_dale/cre_full.csv`, `allowed_creatures.md` Shadow Large row, `research/tools/mapgen/ports.py`, `modgen.py` |

## Source data (never edited)

From `icewind_dale/cre_full.csv`, row SUMSHAD: xp 420, hp 24, ac 7, thac0 17, 1 attack, level 4, STR 9, INT 9,
WIS 9, DEX 9, CON 9, CHA 9, animation 0xEA20 SHADOW_LARGE, race SPECTRAL_UNDEAD, class SHADOW, chaotic evil. It keeps
the IWD items RING95, TRANS60 and SHADOW1 and the GNSUMMM script, none of which are ported: the game keeps no PST
equivalent of the summon script or the shadow's special items.

## Look and sound

Animation 0xEA20 is allowed_creatures.md's Shadow Large (IWD MSH2, 0xEA20). `ports.py` adds the IWD BAMs and sounds
to `mod/pst_encounters/ports/` and the sprite to the shadow-table sync with PST:EE Forever. `PORT_ARMOR` gives it
armour sound 9 (shadow), the code PST's own shadows use: their RESDATA.INI entries [57], [78] and [79] have
`armor=9`, selecting HIT_01J..HIT_04J. Code 6 (spirit) was audible silence: HIT_01G..HIT_04G are 367-byte WAVCs
(16 KB uncompressed). The base shadows' RESDATA `hitsound` is sham106,sham107 (Mark II/III: sham206,sham207 / sham306,sham307);
the port's own IWD hit cries are damage=shadbg07,shadbg08 in EA20.INI, and those WAVs are in `ports/`.
[VERIFIED: pstee_clean RESDATA.INI, HIT_0* WAV sizes, mod/pst_encounters/ports/EA20.INI]

PST:EE Forever's gore module looks a port up by its own id (59936), not by the negative `[-1504]` RESDATA section, which
is for the engine's hit sound only. Without a row in Forever's `data/hitmat.2da` it counted as FLESH and bled. Since
2026-12-31 the row `ANIM59936 SHADOW` gives it dark wisps. [VERIFIED: D:/pst-ee-forever data/hitmat.2da,
src/core/engine_names.h, src/modules/gore/gore_logic.cpp; in game with research/tools/ingame/blood.lua]

## Icewind Dale's own strength drain

IWD:EE's SHADOW and SUMSHAD carry SHADOW1.ITM: 1d4+1 piercing, thac0 +1, range 2, and an on-hit op 146 instant
cast of SHADOW1.SPL. The spell has five feature blocks: op 78 Disease, amount 1, type 4 (Strength penalty),
120 s, save type 4 (Paralyze/Poison/Death) and bonus 0; op 142 icon 7 (STATDESC 7, string 35593 "Diseased"),
120 s; op 139 display string 35593; op 215 Play 3D Effect, VVC NECROH (BAM NECROH, no WAVC); and op 61 Creature
RGB colour fade (red 180, green 210, blue 80). So the IWD shadow drains 1 Strength on a failed save, not 1d4,
allows a save vs. Paralyze/Poison/Death at +0, shows the Diseased icon and message and the NECROH visual, and has
no drain-specific sound. [VERIFIED: iwdee SHADOW1.ITM, SHADOW1.SPL, NECROH.VVC, dialog.tlk 35593; IESDP op 78,
61, 142, 215]

The mod does not port that item or spell: XQCSHD keeps PST's SHADOW base and its SHADOW1.ITM, which does 2d4
and a 33% chance of -1 Strength for 15 s, no save. The Catacombs' Large Shadow uses `XQSHADW`, a copy of SHADOW1
whose attack is crushing instead of slashing (owner, 2027-01-01). The Hive Shadow and the game's own SHADOW1,
SHADOW2 and SHADOW3 stay slashing. The dice, strength drain and thac0 are unchanged. [VERIFIED: pstee_clean
SHADOW1.ITM; modgen.py]

### The Lesser Shadow is a different creature

IWD's Lesser Shadow (VSSHAD1, VSSHADOH, VSSHADOW; animation 0xEA10 SHADOW_SMALL) uses SHADLESS.ITM: 1d4 crushing,
thac0 +2, speed 3, and an on-hit instant cast of SHADLESS.SPL. That spell is not a Strength drain: op 9 Glow Pulse
RGB (0, 0, 123) on the whole body at speed 30 for 18 s; op 142 icon 33 "Bad Luck"; op 174 sounds #ACT_08 and
#EFF_E01; op 215 Play 3D Effect CURSEH (VVC, WAVC EFF_P32); op 54 THAC0 -1 and op 23 Morale -1, both 18 s; save
type 0. The blue glow and the purple/blue CURSEH visual with their sounds are this Lesser Shadow effect, not the
regular shadow's Strength Drain. [VERIFIED: iwdee SHADLESS.ITM, SHADLESS.SPL, CURSEH.VVC, EFF_P32.WAV; IESDP op
9, 23, 54, 142, 174, 215]

All six of those opcodes exist in PST:EE: op 9 (Glow Pulse, the BG/IWD parameter form), 23 (Morale Modifier),
54 (THAC0 Modifier), 142 (Display Special Effect Icon), 174 (Play Sound Effect) and 215 (Play 3D Effect). Original
PST's op 9 is a different "Colour Glow Pulsate" form, so the IWD parameters fit PST:EE, not there. The `CURSEH`
VVC/BAM, its sound `EFF_P32`, `#ACT_08`/`#EFF_E01`, and IWD icon 33 "Bad Luck" are IWD assets, and icon numbers
follow each game's STATDESC.2DA (PST has fewer rows). [VERIFIED: IESDP op 9, 23, 54, 142, 174, 215; pstee_clean
STATDESC.2DA]

## PST creature

`XQCSHD` Large Shadow in `modgen.py` uses PST's own SHADOW CRE as the base (its weapon is replaced by the mod's
crushing `XQSHADW`, a copy of SHADOW1; PLUS1IM and REGEN01 stay), with the source's hp 24, ac 7, thac0 17, one attack,
level 4 and 420 xp written over it. Its script is the Catacombs
melee script `XQCMELEE`, hostile from the start. This is [INFERRED]: the owner asked for the Icewind Dale shadow's
stats on the listed large-shadow sprite, and no IWD item or script is ported.

## Place in the game

Catacombs component: two in AR1402 with the Ancient Skeleton Priest, and a possible replacement for a Varg in the
AR1400 Varg spawn lists.
