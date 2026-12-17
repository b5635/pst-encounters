# Factions as the game shows them

| Status | in progress |
|---|---|
| Stage | 4.3 |
| Built from | DLG, CRE, AR INI (game side — pending) + `dnd/sourcebooks/cage.md` faction table (book side — VERIFIED 2026-12-16) |
| Done when | every faction the player can meet is covered |

## The canonical fifteen (book-derived — cage, PDF p. 15 / printed 14)

From *In the Cage: A Guide to Sigil*'s "quick and dirty" factol/HQ table. OCR column-scrambled;
pairs reconstructed from adjacency and marked where uncertain. Stat values never transcribed.
This is the frame the game-side sections below must fill in.

| Faction (nickname) | Factol (cage / factol book) | Building | Ward |
|---|---|---|---|
| Athar (the Lost) | (not recovered) | Shattered Temple | Lower |
| Believers of the Source (Godsmen) | Ambar Vergrove (factol PDF 17-20; half-elf ranger) | Great Foundry | Lower |
| Bleak Cabal | Lhar (factol PDF 27+; half-orc fighter) | the Gatehouse | Hive |
| Doomguard (Dissensionists, the Sinkers) | (not recovered) | Armory | The Lady's |
| Dustmen (the Dead) | Skall (factol PDF ~44-50; a LICH, 19th-level wizard, founder) | Mortuary | Hive |
| Fated | Rowan Darkwood | Hall of Records | Clerk's |
| Fraternity of Order (Guvners) | Hashkar | City Courts | The Lady's |
| Free League (Indeps) | none | Great Bazaar | Market |
| Harmonium | Sarin | City Barracks | The Lady's |
| Mercykillers (the Reds) | Alisohn Nilesia (factol PDF 101-103; 19-yr-old tiefling wizard; **Mallin = FORMER factol**, his body disposed of by the Dustmen on Athas) | Prison | The Lady's |
| Revolutionary League | none | none | none |
| Sign of One (Signers) | Darius | Hall of Speakers | Clerk's |
| Society of Sensation (Sensates) | Erin Darkflame Montgomery (factol PDF 131-132) | Civic Festhall | Clerk's |
| Transcendent Order (Ciphers) | Rhys | Great Gymnasium | Guild |
| Xaositects (Chaosmen) | Karan (factol PDF 151-157; a githzerai who "quits" the factolship 2-3×/day) | "in the Hive" (cage PDF p. 114) | the Hive |

Recovered 2026-12-16 from the factol book: Godsmen, Bleak Cabal, Dustmen, Mercykillers, Sensates,
Xaositects factol names. This resolves the cage table's "Karan nearby — uncertain" note: **Karan is
the Xaositect factol, not a Godsmen** (cage PDF p. 15 vs factol PDF 151-157).

PST confirmations from the factol book (VERIFIED, pages cited in [sourcebooks/factol.md](../../dnd/sourcebooks/factol.md)):
Dustmen HQ = Mortuary (Hive); Bleak Cabal HQ = **the Gatehouse with a "Mad Bleaker wing"** (the
strongest confirmation — Bleakers "tend to the hungry and the homeless, the orphans and the mad");
Godsmen HQ = Great Foundry (Lower); Sensates HQ = Civic Festhall; Mercykillers' arrest→convict→
punish triumvirate + "never release a lawbreaker until his sentence has been carried out" tenet
(matches the `Call_MK` punishment system). Notable flavor: the **Dead Truce** (vampires/liches/
ghosts recognize Dustmen and do not harm them — factol PDF p.50/printed 49, relevant to PST's
undead); the Harmonium's unofficial Indeps purge ("arrested just for being Indeps, then prepared
for the Dustmen"); Nilesia's Lady-of-Pain heresy dream; Karan's rotating factolship (color for
Fall-from-Grace).

Defunct: the **Expansionists** (Vartus Timlin mazed by the Lady; references moved to the Hall of
Records vault) and the **Communal** (the Lady "removed" them) (cage PDF p. 15 / printed 14).
Cross-book note: the pscs Campaign book names **Erin Darkflame Montgomery** (Sensates) and
**Duke Rowan Darkwood** in its Sigil history — matching this table's "Erin"/"Rowan Darkwood"
(pscs, Campaign book; see [sourcebooks/pscs.md](../../dnd/sourcebooks/pscs.md)).

## PST-side hooks already known (game-derived, pending full pass)

- **Mercykillers** — the `Call_MK` faction-punishment system (141 setter scripts; AR0600 INI
  spawns Sarge + 4 patrols) — [story_state/area_states.md](../story_state/area_states.md).
- **Dustmen** — Keldor Fell is a Dustmen factotum; the Dustman_Initiation line
  ([story/story_timeline.md](../story/story_timeline.md) step 3); Dustmen HQ = the Mortuary (Hive),
  matching PST's Mortuary placement.
- **Xaositects** — Fall-from-Grace is one; `Join_Chaosmen`/`Chaotic_Grace_1/2`
  ([story/companions.md](../story/companions.md), [story/story_timeline.md](../story/story_timeline.md) step 11).
- **Sensates** — the Civic Festhall (Sensates HQ) is a PST location; `Mebbeth`/festhall-adjacent
  dialogues. Which factions the player can actually JOIN in PST (vs merely meet) is the open
  game-side question.

## One section each

_to fill, game-side: where, who, which bodies and CREs, friends and enemies, what the player can
change — one section per faction, cross-checked against the table above._

## Faction values in the files

_IDS names and how scripts use them — e.g. `Join_Anarchists`, `Join_Chaosmen`, `Dead_Truce`,
`G_Test1/2/3`, `F_Ass` (set by DKELDOR); `karma` Law/Good/Murder/Lady ranges
([scripts/global_values.csv](../scripts/global_values.csv))._
