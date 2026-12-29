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
armour sound 6 (spirit).

## PST creature

`XQCSHD` Large Shadow in `modgen.py` uses PST's own SHADOW CRE as the base (its weapon SHADOW1, PLUS1IM and REGEN01),
with the source's hp 24, ac 7, thac0 17, one attack, level 4 and 420 xp written over it. Its script is the Catacombs
melee script `XQCMELEE`, hostile from the start. This is [INFERRED]: the owner asked for the Icewind Dale shadow's
stats on the listed large-shadow sprite, and no IWD item or script is ported.

## Place in the game

Catacombs component: two in AR1402 with the Ancient Skeleton Priest, and a possible replacement for a Varg in the
AR1400 Varg spawn lists.
