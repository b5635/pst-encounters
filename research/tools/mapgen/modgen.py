"""Generate the Planescape Torment Encounters mod (mod/pst_encounters/) from the built areas and the encounter roster below.

  python -I modgen.py

The owner's changes from the editor (editor.bat -> mod/editor_changes.json) go on top of the tables below: apply_changes().

Reads E:/pst-mapgen/mod_build/<AREA>/ (areagen.py) and writes:
  mod/pst_encounters/pst_encounters.tp2        WeiDU installer (one component at 3 frequencies)
  mod/pst_encounters/tra/english/setup.tra   every player-visible string
  mod/pst_encounters/baf/*.baf               world hook, area scripts, exit script, creature AI
  mod/pst_encounters/areas/                  ARE/WED/TIS/PVRZ/SR/HT/LM/MOS per area (copied from mod_build)
  (HD areas and creatures for PST:EE Forever are separate optional zips: hd_pack.py)
Facts used (all from this repo's research or the game files, see the notes beside each table):
  CRE offsets: research/tools/cre.py. Script actions/triggers: PST:EE ACTION.IDS / TRIGGER.IDS (checked 2026-12-17).
  Caster pattern: PST's own Hargrimm (1500HARG.BCS: HaveSpell(1204), Spell(..)), without his timers, with the
  spells memorised in the CRE, as 59 of PST's CREs have them. Spell takes the casting time, plays the casting animation and
  uses the memorised spell up. ForceSpell never runs out and ReallyForceSpell fires at once: use neither for a caster.
  Spell numbers: 1xxx priest SPPRxxx, 2xxx wizard SPWIxxx (0900MAGE: 2107 = SPWI107 Magic Missile, 2207 = Ice Knife).
"""
import copy, csv, json, math, os, random, re, shutil, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import areagen, mapset  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
MOD = os.path.join(ROOT, 'mod', 'pst_encounters')
BUILD = 'E:/pst-mapgen/mod_build'

# Sigil outdoor areas (ARE area-type bits outdoors + hive/clerk's/lower ward, read from pstee_clean 2026-12-17)
SIGIL = ['AR0100', 'AR0101', 'AR0200', 'AR0300', 'AR0301', 'AR0400', 'AR0500', 'AR0600']

# ------------------------------------------------------------------ creatures
# name tra id, template CRE (PST), animation id override, hp, ac, thac0, attacks, level, str, dex, con, xp,
# weapon (PST generic damage items: IDAG pierce, IMAC crush, ISWD slash), AI script, keep_items (natives keep theirs),
# loot = row of PST's RNDTREAS.2DA (1 coppers/trinkets ... 5 relics), given as RNDTRE0n like PST's own CREs.
# Weapon type follows the sprite's attack BAM (checked 2026-12-18): knives on the Hive thug DAT1CTHB, collector
# CAT1COLB, LC female DAT1HLFB, Dustman DAT1DTMB; pronged staff on the townie wizard DAT1TWZB (pierce); swords on the
# UC male DAT1HUMB and tiefling DAT1TFMB; axe on the large thug DAT1TLRB; club on the LC male DAT1HLMB and skeleton
# worker DAT1SKWB. Loot tier follows what PST gives the same body: RNDTRE01 on 107/118 Hive thugs, 19/20 collectors,
# 126/139 LC males, 76/88 LC females; RNDTRE02 on 12/23 large thugs and 45/60 UC males (research/creatures/planescape/
# cre_full.csv). Leaders and casters get one row more; zombies and the golem carry nothing.
# BG2 references for the ported ones (research/creatures/baldurs_gate_2/cre_full.csv): GOLCLA01 clay golem hp 50 ac 7
# thac0 6-9; IOTYUGH hp 42 ac 3 thac0 15 3 attacks; ICYUAN01 yuan-ti hp 48 ac 0 thac0 11 2 attacks; ICYUAN04 yuan-ti
# elite hp 132 ac -2 thac0 5. PST numbers are lower: a Hive thug has 12-16 hp (THUGV1, THUGB1A).
C = {}


def cre(res, name, tpl, anim=None, hp=20, ac=7, th=18, att=1, lvl=3, st=15, dx=14, co=14, xp=100, wpn='IDAG1D6',
        ai='XQMELEE', keep=False, race=None, gen=None, port=False, loot=None, colors=None, wanim=None):
    C[res] = dict(name=name, tpl=tpl, anim=anim, hp=hp, ac=ac, th=th, att=att, lvl=lvl, st=st, dx=dx, co=co, xp=xp,
                  wpn=wpn, ai=ai, keep=keep, race=race, gen=gen, port=port, loot=loot, colors=colors, wanim=wanim)


# Female PST bodies (ANIMATE.IDS / RESDATA.INI names). Putting one on a male template leaves the template's gender in the
# CRE, and the casting voice goes by it: tp2_creature writes the gender of every body it swaps in (GENDER.IDS 1 / 2 at
# 0x275, and the sex byte 0x237).
FEMALE_BODIES = {0xF00A, 0xF013, 0xF019, 0xF03D, 0xF03F, 0xF04B, 0xF053, 0xF059}

# Armour hit sound of the ported sprites. PST:EE's CPlanescape::EffectDamageDecodeHitSound (Torment.exe RVA 0x2503F0,
# disassembled 2026-12-18) formats the target's animation id - 0xF000 with "%d", reads key "armor" from that RESDATA.INI
# section and plays HIT_0<damage type><A + armor>; with no section it plays nothing. BG2/IWD ids sit below 0xF000, so
# their sections are negative ([-2304] for 0xE700) and never meet PST's own. Codes follow PST bodies (pages.ARMOUR):
# 1 leather, 2 plate (guards, Harmonium), 3 stone, 4 bone (skeleton workers), 5 hide (abishai), 6 spirit.
PORT_ARMOR = {0xEB00: 4, 0xEB10: 2, 0xEB20: 4, 0xE240: 2, 0xE241: 2, 0xE242: 2, 0x7300: 3, 0x7301: 3, 0x7320: 6,
              0x7321: 6, 0xE700: 1, 0xE710: 2, 0xE720: 2, 0xED00: 5, 0xED10: 5}


def weapon(c):
    """The item a creature is given: PST's generic weapon, or for a BG2/IWD sprite that draws its weapon as a separate
    layer (MSKA + A/M/S + sequence, MYU1 + A/C/S + ...), a mod copy carrying a BG2 item animation code (ITM 0x22, BG2
    SW1H01 'S0', AX1H01 'AX', BLUN01 'CL'); PST's generic weapons have none, so nothing is drawn."""
    return f'XQ{c["wanim"]}{c["wpn"][4:]}' if c['wanim'] else c['wpn']


cre('XQCUT', 'Hive Cutthroat', 'THUGV1', anim=0xF006, hp=30, ac=6, th=17, lvl=4, st=16, dx=16, xp=120, wpn='IDAG1D8',
    loot=1)
cre('XQKNIF', 'Hive Boss', 'CRSTTHG', anim=0xF054, hp=48, ac=5, th=15, lvl=6, st=17, dx=15, co=16, xp=270, wpn='ISWD1D10',
    loot=2, colors=[202, 65, 40, 16])
cre('XQCOLL', 'Corpse Collector', 'COLLECT', hp=24, ac=7, th=18, lvl=3, st=15, xp=90, wpn='IDAG1D6', loot=1)
cre('XQBRAV', 'Hired Thug', 'THUGV1', anim=0xF006, hp=22, ac=7, th=18, lvl=3, st=15, xp=65, wpn='IDAG1D6',
    loot=1)
cre('XQHEDG', 'Hedge Wizard', 'CHOSMAGE', hp=24, ac=8, th=19, lvl=6, st=9, dx=14, co=12, xp=400, wpn='IDAG1D4',
    ai='XQHEDG', loot=2)
cre('XQHEDG2', 'Hedge Wizard Adept', 'CHOSMAGE', hp=36, ac=7, th=18, lvl=9, st=9, dx=15, co=13, xp=900,
    wpn='IDAG1D4', ai='XQHEDG2', loot=3, colors=[7, 78, 40, 68])
cre('XQXMAG', 'Xaositect Chaos Caster', 'CHOSMAGE', hp=30, ac=7, th=18, lvl=7, st=10, dx=15, co=12, xp=600,
    wpn='IDAG1D4', ai='XQXMAG', loot=2, colors=[7, 78, 40, 73])
cre('XQXBRW', 'Xaositect Brawler', 'THUGV1', anim=0xF03D, hp=30, ac=7, th=17, lvl=4, st=16, xp=120, wpn='IDAG1D6',
    loot=1, colors=[41, 77, 40, 74])
cre('XQXBRM', 'Xaositect Brawler', 'THUGV1', anim=0xF03E, hp=30, ac=7, th=17, lvl=4, st=16, xp=120, wpn='IMAC1D8',
    loot=1, colors=[41, 77, 40, 14])
cre('XQXTHG', 'Xaositect Thug', 'THUGV1', anim=0xF006, hp=26, ac=7, th=17, lvl=4, st=15, dx=15, xp=110,
    wpn='IDAG1D6', loot=1, colors=[41, 77, 40, 15])
cre('XQXBRU', 'Xaositect Bruiser', 'CRSTTHG', anim=0xF054, hp=40, ac=6, th=16, lvl=5, st=18, dx=12, co=16, xp=200,
    wpn='ISWD1D10', loot=1, colors=[202, 128, 40, 13])
cre('XQXTFM', 'Xaositect Tiefling', 'BVTIEFM', hp=40, ac=5, th=15, lvl=6, st=17, dx=17, co=15, xp=400,
    wpn='ISWD1D10', loot=2, colors=[6, 74, 40, 78])
cre('XQXTFF', 'Xaositect Tiefling', 'BVTIEFF', hp=36, ac=5, th=15, lvl=6, st=16, dx=18, co=14, xp=400,
    wpn='ISWD1D10', loot=2, colors=[7, 15, 41, 78])
# tieflings: PST's own BVTIEFM (0xF055, sword ISWD1D10) and BVTIEFF (0xF053, sword ISWD1D10, own casting art)
cre('XQTIFM', 'Tiefling Cutthroat', 'BVTIEFM', hp=28, ac=6, th=16, lvl=4, st=15, dx=17, xp=150, wpn='ISWD1D6',
    loot=1)
cre('XQTIFF', 'Tiefling Cutthroat', 'BVTIEFF', hp=24, ac=6, th=16, lvl=4, st=13, dx=18, xp=150, wpn='ISWD1D6',
    loot=1)
cre('XQTIFB', 'Tiefling Blademaster', 'BVTIEFM', hp=48, ac=4, th=14, att=2, lvl=7, st=17, dx=18, co=15, xp=700,
    wpn='ISWD1D10', loot=2, colors=[6, 65, 40, 5])
cre('XQTIFH', 'Tiefling Hexer', 'BVTIEFF', hp=30, ac=6, th=17, lvl=7, st=10, dx=16, co=13, xp=600, wpn='IDAG1D4',
    ai='XQTIFH', loot=2, colors=[7, 70, 41, 78])
cre('XQSKEL', 'Bone Worker', 'DN_SKEL', hp=20, ac=7, th=18, lvl=3, st=14, dx=12, xp=65, wpn='IMAC1D6',
    loot=1)
cre('XQRAT', 'Cranium Rat', 'RAT', hp=6, ac=7, th=19, lvl=1, xp=15, keep=True, ai='XQRAT')
# the pack's caster, PST's SPELRAT (hp 3, level 5, thac0 14, 65 xp; same sprite and name as the others): a small one
# with its level 1 and 2 spells up to party leader level 7, then one with its whole list
cre('XQRATL', 'Cranium Rat', 'SPELRAT', hp=6, ac=6, th=16, lvl=3, xp=65, keep=True, ai='XQRATL')
cre('XQRATH', 'Cranium Rat', 'SPELRAT', hp=12, ac=6, th=14, lvl=5, xp=120, keep=True, ai='XQRATH')
cre('XQWRAT', 'Wererat', 'WERERAT', hp=30, ac=6, th=16, lvl=4, xp=175, keep=True)
# the wererat priest is the plain wererat body (0xF048, no casting art) in its own colours; not Mantuok (owner, 2026-12-18)
cre('XQWRCL', 'Wererat Priest', 'WERERAT', hp=34, ac=5, th=16, lvl=6, xp=450, keep=True, ai='XQWRCL', loot=1,
    colors=[77, 31, 31, 70])
cre('XQSHAD', 'Hive Shadow', 'SHADOW', hp=30, ac=6, th=16, lvl=4, xp=420, keep=True)
cre('XQGHOU', 'Ghoul', 'GHOUL2', hp=20, ac=6, th=17, lvl=2, xp=175, keep=True)
cre('XQGHOF', 'Ghoul', 'GHOULF', hp=20, ac=6, th=17, lvl=2, xp=175, keep=True)
# necromancer: CHOSMAGE on the Dustman female body (0xF013, own casting art, knife DAT1DTMB family); the skeleton
# priest is a cleric on PST's regular skeleton body (DN_SKEL, 0xF03C, no casting art), not Hargrimm's (owner, 2026-12-18)
cre('XQNECR', 'Necromancer', 'CHOSMAGE', anim=0xF013, hp=30, ac=7, th=18, lvl=8, st=10, dx=13, co=13, xp=750,
    wpn='IDAG1D6', ai='XQNECR', loot=2, colors=[7, 78, 40, 200])
cre('XQSKPR', 'Skeleton Priest', 'DN_SKEL', hp=40, ac=4, th=15, lvl=7, st=14, dx=12, co=14, xp=800,
    wpn='IMAC1D8', ai='XQSKPR', loot=1, colors=[77, 37, 46, 8])
# BG2/IWD skeletons on DN_SKEL (UNDEAD, race SKELETON). References: IWD KTSKT1 Tattered Skeleton hp 8 ac 7 thac0 19;
# IWD KTSKH2 Temple Guardian hp 24 ac 7 thac0 17, THERIK hp 42 ac 4 thac0 13; IWD BON8005 Boneguard hp 50 ac -4 thac0 9,
# BG2 DBONEF01 Bone Fiend hp 96 ac -4 thac0 4
cre('XQSKM', 'Skeleton', 'DN_SKEL', anim=0xEB00, hp=18, ac=7, th=18, lvl=2, st=13, dx=13, xp=65, wpn='ISWD1D6',
    port=True, wanim='S0')
cre('XQSKW', 'Skeleton Warrior', 'DN_SKEL', anim=0xEB10, hp=36, ac=4, th=15, lvl=5, st=17, dx=13, co=16, xp=300,
    wpn='ISWD1D10', port=True, wanim='AX')
cre('XQSKF', 'Bone Fiend', 'DN_SKEL', anim=0xEB20, hp=60, ac=2, th=12, att=2, lvl=8, st=18, dx=14, co=18, xp=1500,
    wpn='IMAC1D8', port=True)
# hedge wizard servants. References: IWD SPKNIGHT (0xE240) hp 40 ac 7 thac0 15, CYANIMP1 Animated Plate hp 60 ac -3
# thac0 10, TARNSEN (0xE242) hp 60 ac -3 thac0 10; BG2 ELEFEL01 / ELEARL01 / ELAIRL01 lesser elementals hp 64 ac 2
# thac0 13; BG2 ELFIRPR fire elemental hp 96 ac 2 thac0 9
cre('XQPLAB', 'Animated Armour', 'THUGV1', anim=0xE240, hp=40, ac=3, th=15, lvl=6, st=18, dx=9, co=18, xp=450,
    wpn='ISWD1D10', race=47, gen=255, port=True)
cre('XQPLAD', 'Animated Armour', 'THUGV1', anim=0xE241, hp=40, ac=3, th=15, lvl=6, st=18, dx=9, co=18, xp=450,
    wpn='IMAC1D8', race=47, gen=255, port=True)
cre('XQPLAG', 'Tarnished Sentry', 'THUGV1', anim=0xE242, hp=60, ac=1, th=12, att=2, lvl=8, st=19, dx=9, co=18,
    xp=1200, wpn='ISWD1D10', race=47, gen=255, port=True)
cre('XQELES', 'Lesser Earth Elemental', 'THUGV1', anim=0x7301, hp=42, ac=3, th=15, lvl=5, st=18, dx=8, xp=400,
    wpn='IMAC1D8', race=47, gen=255, port=True)
cre('XQELAS', 'Lesser Air Elemental', 'THUGV1', anim=0x7321, hp=32, ac=4, th=14, lvl=5, st=14, dx=18, xp=400,
    wpn='IMAC1D6', race=47, gen=255, port=True)
cre('XQELEL', 'Earth Elemental', 'THUGV1', anim=0x7300, hp=80, ac=1, th=11, lvl=9, st=20, dx=8, xp=2000,
    wpn='IMAC2D10', race=47, gen=255, port=True)
cre('XQELAL', 'Air Elemental', 'THUGV1', anim=0x7320, hp=60, ac=2, th=10, lvl=9, st=16, dx=18, xp=2000,
    wpn='IMAC1D8', att=2, race=47, gen=255, port=True)
# bounty hunters. Orog references: BG2 ORC05 hp 40 ac 3 thac0 14, ORC06 (0xE710) hp 40 ac 3 thac0 14, RORCL01 Orog
# Leader hp 60 ac 2 thac0 15; IWD KAOROG hp 31 ac 2 thac0 12, KAOROGE hp 42 ac 1 thac0 12, NEOOROGC (0xE720) hp 85 ac 2
# thac0 13. PST people: THKGRD Thokola Guard hp 36 ac 3 thac0 15 IDAG1D8; BARIA Bariaur hp 56 ac 6 thac0 13 POLEARM;
# CRSDSTL githzerai fighter hp 36 ac 3 thac0 15 ISWD1D12; CWFEM upper-class woman IDAG1D4; UC male sword (DAT1HUMB)
cre('XQOROG', 'Orog', 'THUGV1', anim=0xE700, hp=30, ac=4, th=15, lvl=4, st=17, dx=12, co=16, xp=175,
    wpn='ISWD1D10', race=47, gen=255, port=True, loot=1)
cre('XQOROE', 'Orog Elite', 'THUGV1', anim=0xE710, hp=40, ac=3, th=14, lvl=5, st=18, dx=12, co=17, xp=300,
    wpn='ISWD1D10', race=47, gen=255, port=True, loot=1)
cre('XQOROC', 'Orog Chieftain', 'THUGV1', anim=0xE720, hp=60, ac=2, th=12, att=2, lvl=8, st=19, dx=12, co=18,
    xp=1200, wpn='ISWD2D8', race=47, gen=255, port=True, loot=3)
cre('XQBHMG', 'Bounty Hunter Mage', 'CHOSMAGE', anim=0xF03F, hp=30, ac=6, th=18, lvl=8, st=9, dx=15, co=12, xp=700,
    wpn='IDAG1D4', ai='XQBHMG', loot=3, colors=[37, 68, 40, 33])
cre('XQBHCL', 'Bounty Hunter Priest', 'AOLA', anim=0xF040, hp=36, ac=5, th=16, lvl=7, st=13, dx=12, co=14, xp=600,
    wpn='ISWD1D6', ai='XQBHCL', loot=3, colors=[9, 33, 41, 85])
cre('XQBHTK', 'Thokola Bounty Hunter', 'THKGRD', hp=34, ac=4, th=15, lvl=5, st=17, dx=14, co=15, xp=300,
    wpn='IDAG1D8', loot=1)
cre('XQBHBA', 'Bariaur Bounty Hunter', 'BARIA', hp=44, ac=5, th=14, lvl=6, st=16, dx=11, co=16, xp=450,
    wpn='POLEARM', loot=1)
cre('XQBHGZ', 'Githzerai Sellsword', 'CRSDSTL', hp=36, ac=3, th=15, lvl=5, st=15, dx=17, co=14, xp=350,
    wpn='ISWD1D10', loot=1)
cre('XQYUAN', 'Yuan-ti Flesh Trader', 'THUGV1', anim=0xED00, hp=48, ac=2, th=13, att=2, lvl=7, st=17, dx=16,
    co=15, xp=1200, wpn='ISWD1D10', race=47, gen=255, port=True, loot=2, wanim='S0')
cre('XQYUAE', 'Yuan-ti Abomination', 'THUGV1', anim=0xED10, hp=90, ac=0, th=9, att=2, lvl=10, st=19, dx=16,
    co=17, xp=3500, wpn='ISWD2D8', race=47, gen=255, port=True, loot=4, wanim='AX')

# caster AI: what each caster has memorised, {spell: times} (1xxx priest, 2xxx wizard; the hundreds digit is the spell level).
# attack = cast at the nearest enemy in random order until used up, then it fights by hand; buff = once at the start of
# the fight; heal = on itself under half hp. Counts follow the 2nd edition slots for the CRE's level (mage 6: 4/2/2, 7:
# 4/3/2/1, 8: 4/3/3/2, 9: 4/3/3/2/1; priest 6: 3/3/2, 7: 3/3/2/1 plus up to 2/2 for Wisdom), mostly not all of them. The
# Hexer only knows level 2 spells and gets 6 of those in place of her 10 slots of levels 1 to 4.
CASTERS = {
    'XQHEDG': dict(attack={2107: 2, 2115: 1, 2207: 1, 2213: 1}, buff={2102: 1}, heal={}),   # MM, Blindness, Ice Knife, Horror
    'XQHEDG2': dict(attack={2107: 3, 2207: 2, 2213: 1, 2301: 2, 2405: 2}, buff={2102: 1}, heal={}),  # + Ball L., Force M.
    'XQXMAG': dict(attack={2121: 2, 2402: 1, 2213: 2, 2107: 2}, buff={2216: 1}, heal={}),   # Reign of Anger, Confusion, Horror
    'XQTIFH': dict(attack={2218: 2, 2202: 1, 2201: 1, 2213: 1}, buff={2203: 1}, heal={}),   # Infernal Orb, Black-Barbed Curse
    'XQWRCL': dict(attack={1103: 2, 1204: 3}, buff={1101: 1}, heal={1102: 2}),              # Curse, Sp. Hammer, Cure Light
    'XQRATL': dict(attack={2101: 1, 2107: 2, 2115: 1, 2207: 1}, buff={}, heal={}, pack=True),  # Chromatic Orb, MM, Blindness
    'XQRATH': dict(attack={2101: 1, 2107: 2, 2115: 1, 2207: 2, 2212: 1, 2301: 2}, buff={}, heal={}, pack=True),  # SPELRAT's own
    'XQNECR': dict(attack={2309: 2, 2213: 2, 2202: 1, 2115: 2}, buff={2408: 1}, heal={}),   # Vampiric Touch, Horror, Shroud
    'XQSKPR': dict(attack={1103: 2, 1204: 3, 1301: 2}, buff={1106: 1}, heal={1202: 1}),     # Call Lightning, Prot. from Evil
    'XQBHMG': dict(attack={2107: 2, 2207: 2, 2115: 1, 2301: 2}, buff={2102: 1}, heal={}),   # MM, Ice Knife, Ball Lightning
    'XQBHCL': dict(attack={1301: 2, 1204: 2, 1103: 2}, buff={1201: 1}, heal={1202: 1}),     # Call Lightning, Aid
}

# Spells whose blast hits everyone near the target, the caster too: the smallest Range() at which it is cast. Blast radius
# in 16x12 px search cells (PST:EE Forever docs/SPELL_AREAS.md: 120, 60 and 72 px), plus room for a target that walks up
# during the cast. Every other spell in CASTERS takes one target or only foes. A new area spell needs a row here.
SELF_HIT = {1301: 12, 2207: 8, 2405: 8, 2410: 8, 2902: 12}  # Call Lightning 7.5 cells, Ice Knife 3.75, Force Missiles 4.5,
#                                                             Elemental Strike 4.5, Conflagration 7.5

# Touch spells (range 1 in pst_spells.csv): Spell walks up to the target first, so they wait until a foe is this close.
REACH = 3  # Range() of a foe in melee reach
TOUCH = {2309}  # Vampiric Touch

# colors: PAL32 rows for the body's key ramps 4-7 (CRE 0x2C-0x2F). Bosses get their own look so they stand out from
# their followers and from other creatures on the same body; each Xaositect kind wears one odd colour (a mismatched
# mob, not a rainbow). Picked by eye from renders (cresprites.render) on 2026-12-18; a body only changes where it has a
# ramp (Dustman: hair only).

# ------------------------------------------------------------------ encounters
# A group is a theme, not a fixed list. Each flavour has a boss pool (one boss, sometimes a second one at higher
# levels) and a rank-and-file pool; pool entries are (CRE, weight, lowest level band[, highest band]). At build time
# every area script gets VARIANTS fixed rolls of each group per level band (seeded, so a rebuild gives the same mod),
# so two ambushes by the same group differ, but a group always looks like itself. Level bands: party leader level <=6, 7, 8, 9+.
# gate: None | 'night' | lowest level band. The lore line is the reason the group is on a Hive street.
VARIANTS = 3
SECOND = {6: 0.0, 7: 0.25, 8: 0.5, 9: 0.75}  # chance of a second boss, if the flavour has a second-boss pool
GROW = {6: 0, 7: 0, 8: 1, 9: 2}               # rank and file added on top of the flavour's size roll
ONLY9 = {6: 0, 7: 0, 8: 0, 9: 1}            # big single monsters: one more only at 9+
MAXN = 10                                     # 12 spawn points per map (areagen); keep a margin


def fl(boss=(), pool=(), size=(3, 3), second=None, name='', grow=None, always=()):
    """One flavour of a group. second: None = same pool as boss, () = never a second boss. grow: GROW override.
    always: pool that gives exactly one creature on top of the rest."""
    return dict(boss=list(boss), pool=list(pool), size=size, second=list(boss if second is None else second),
                name=name, grow=grow or GROW, always=list(always))


def grp(gid, name, w, gate, *flavours):
    return dict(id=gid, name=name, w=w, gate=gate, flavours=list(flavours))


G = [
    grp(1, 'Cutthroats', 12, None,
        fl([('XQKNIF', 1, 6)], [('XQCUT', 3, 6), ('XQBRAV', 1, 6)], (3, 4), second=())),
    # Hive knife gangs: PST's own Hive Thugs (THUGB1A...) [VERIFIED: AR0400.INI angry_thug sections]
    grp(2, 'Collectors', 8, None,
        fl([('XQBRAV', 1, 6)], [('XQCOLL', 3, 6), ('XQBRAV', 1, 6)], (3, 4), second=())),
    # Collectors sell bodies to the Dustmen; a living one is a corpse not yet collected [INFERRED from PST's Collectors]
    grp(3, 'Hedge wizard', 10, None,
        fl([('XQHEDG', 3, 6, 8), ('XQHEDG2', 2, 8)], [('XQBRAV', 2, 6), ('XQPLAB', 2, 6), ('XQPLAD', 2, 6),
                                                   ('XQPLAG', 2, 8)], (2, 3), second=[('XQHEDG', 1, 6)],
           name='animated armour'),
        # fire elementals left out for now (owner, 2026-12-18)
        fl([('XQHEDG', 3, 6, 8), ('XQHEDG2', 2, 8)], [('XQBRAV', 1, 6), ('XQELES', 3, 6), ('XQELEL', 1, 9)], (2, 3),
           second=(), name='earth'),
        fl([('XQHEDG', 3, 6, 8), ('XQHEDG2', 2, 8)], [('XQBRAV', 1, 6), ('XQELAS', 3, 6), ('XQELAL', 1, 9)], (2, 3),
           second=(), name='air')),
    # a hireling wizard guarded by animated armour or by bound elementals of one kind; Sigil has doors to every plane
    # [INFERRED; port test types 7000/e000 VERIFIED, research/technical/animation_system/port_test.md]
    grp(5, 'Xaositects', 8, None,
        fl([('XQXMAG', 2, 6), ('XQXTFM', 1, 6), ('XQXTFF', 1, 6)], [('XQXBRW', 2, 6), ('XQXBRM', 2, 6), ('XQXTHG', 2, 6), ('XQXBRU', 1, 7)], (3, 4))),
    # Xaositects squat in the Hive [VERIFIED: In the Cage p. 100, p. 113]; led by a chaos caster or a tiefling blade
    grp(6, 'Rat swarm', 8, None,
        fl([('XQWRAT', 3, 6), ('XQWRCL', 1, 7)], [('XQRAT', 6, 6), ('XQWRAT', 1, 7)], (5, 7),
           second=[('XQWRCL', 1, 6), ('XQWRAT', 1, 6)], always=[('XQRATL', 1, 6, 7), ('XQRATH', 1, 8)])),
    # cranium rats and wererats of the Hive [VERIFIED: PST CREs RAT, WERERAT]; the wererat priest is our idea [INFERRED]
    # 7 (Dustman renegade), 10 (Fiend broker), 12 (Foundry golem) dropped by the owner 2026-12-18
    grp(8, 'Shadows', 8, 'night', fl([], [('XQSHAD', 1, 6)], (3, 3))),
    grp(9, 'Ghouls', 6, 'night', fl([], [('XQGHOU', 1, 6), ('XQGHOF', 1, 6)], (3, 4))),
    # PST ghouls of both sexes (GHOUL2, GHOULF) in the Catacombs [VERIFIED: pst_bodies.csv 0xF019, 0xF01A]
    # 11 (Otyugh) dropped by the owner 2026-12-18: the otyugh sprite is off the allowed list
    grp(13, 'Yuan-ti flesh traders', 5, 7,
        fl([('XQYUAN', 1, 7), ('XQYUAE', 1, 9)], [('XQYUAN', 1, 7), ('XQCUT', 2, 7)], (3, 3),
           second=[('XQYUAE', 1, 8)])),
    # 4 (Aoskar faithful) dropped by the owner 2026-12-18
    grp(14, 'Tieflings', 8, None,
        fl([('XQTIFH', 1, 6), ('XQTIFB', 1, 6)], [('XQTIFM', 1, 6), ('XQTIFF', 1, 6)], (3, 4))),
    # tieflings are everywhere in Sigil and PST has them in the Lower Ward and the Buried Village
    # [VERIFIED: PST CREs LWTIEFM, LWTIEFF, BVTIEFM, BVTIEFF]; a street gang of them is our idea [INFERRED]
    grp(15, 'Necromancer', 7, None,
        fl([('XQNECR', 1, 6)], [('XQSKM', 3, 6), ('XQSKEL', 2, 6), ('XQSKW', 2, 7), ('XQSKF', 1, 8)], (3, 4),
           second=[('XQSKPR', 1, 7)])),
    # a necromancer with risen skeletons and a skeleton priest [INFERRED; PST skeletons DN_SKEL VERIFIED]
    grp(16, 'Bounty hunters', 8, None,
        fl([('XQOROE', 1, 6), ('XQOROC', 2, 7)], [('XQOROG', 3, 6), ('XQOROE', 1, 7)], (3, 4), second=(),
           name='orog band'),
        fl([('XQBHMG', 1, 6), ('XQBHCL', 1, 6), ('XQOROC', 1, 8)],
           [('XQOROG', 3, 6), ('XQOROE', 1, 7), ('XQBHTK', 2, 6), ('XQBHBA', 1, 6), ('XQBHGZ', 1, 7)], (3, 4),
           name='mixed company')),
    # someone in Sigil put a price on the Nameless One's head; hired orogs and planar sellswords collect
    # [INFERRED; PST Thokola, Bariaur, Githzerai bodies VERIFIED: pst_bodies.csv]
]
FALLBACK = 1  # gated group not available -> cutthroats


def members(g):
    """Every CRE a group can field."""
    return list(dict.fromkeys(r for f in g['flavours'] for r, *_ in f['boss'] + f['second'] + f['always'] + f['pool']))


def force_codes():
    """XQ_FORCE values: group id * 10 = any flavour of the group, + n = its nth flavour. -> {code: (group, flavours)}"""
    out = {}
    for g in G:
        out[g['id'] * 10] = (g, g['flavours'])
        if len(g['flavours']) > 1:
            out.update({g['id'] * 10 + n: (g, [f]) for n, f in enumerate(g['flavours'], 1)})
    return out


def roll(g, band, rng, flavours=None):
    """One composition of group g for a level band: a flavour, its boss (maybe two), then the rank and file."""
    def pick(pool):
        ok = [(r, w) for r, w, b, *top in pool if b <= band <= (top[0] if top else 9)]
        return rng.choices([r for r, _ in ok], [w for _, w in ok])[0] if ok else None
    f = rng.choice(flavours or g['flavours'])
    out = [b for b in [pick(f['boss'])] if b]
    if out and f['second'] and rng.random() < SECOND[band]:
        s = pick(f['second'])
        if s:
            out.append(s)
    out.append(pick(f['always']))
    n = rng.randint(*f['size']) + f['grow'][band]
    out += [pick(f['pool']) for _ in range(n)]
    return [r for r in out if r][:MAXN]


# ------------------------------------------------------------------ changes made in the editor
# mod/editor_changes.json (the editor writes it) holds only what differs from the tables above:
#   creatures  {CRE: {field: value, "spells": {"attack": {"2107": 2}, "buff": {}, "heal": {}}}}   fields: STATS + EXTRA
#   last_id    the highest placement id ever used: saved games remember ids, so none is used twice
#   placements [{"id": 1, "area": "AR0400", "cre": "XQCUT", "x": .., "y": .., "dir": 0-15}]      new enemies in the game's areas
# With no changes the mod comes out exactly as the tables say, so deleting an entry (or the file) is a full reset.
CHANGES = os.path.join(ROOT, 'mod', 'editor_changes.json')
SPELL_CSV = os.path.join(ROOT, 'research', 'creatures', 'planescape', 'pst_spells.csv')
STATS = {'hp': (1, 999), 'ac': (-20, 20), 'th': (-20, 25), 'att': (1, 5), 'lvl': (1, 30), 'st': (1, 25), 'dx': (1, 25),
         'co': (1, 25), 'xp': (0, 1000000)}
# one byte each, not in the tables: written only when changed. {field: (CRE offset, lowest, highest)} (research/tools/cre.py)
EXTRA = {'save_death': (0x54, 0, 20), 'save_wands': (0x55, 0, 20), 'save_poly': (0x56, 0, 20), 'save_breath': (0x57, 0, 20),
         'save_spells': (0x58, 0, 20), 'res_fire': (0x59, -100, 100), 'res_cold': (0x5A, -100, 100),
         'res_elec': (0x5B, -100, 100), 'res_acid': (0x5C, -100, 100), 'res_magic': (0x5D, -100, 100),
         'res_slash': (0x60, -100, 100), 'res_crush': (0x61, -100, 100), 'res_pierce': (0x62, -100, 100),
         'res_missile': (0x63, -100, 100)}
SPELL_USE = ('attack', 'buff', 'heal')
BASE_C, BASE_CASTERS = copy.deepcopy(C), copy.deepcopy(CASTERS)
PLACED = []


def spell_table():
    """PST's own priest and wizard spells: {number: {name, level, kind, range}} (numbers as in CASTERS)."""
    out = {}
    for r in csv.DictReader(open(SPELL_CSV, encoding='utf-8')):
        kind, n = r['spl'][:4], r['spl'][4:]
        if kind in ('SPPR', 'SPWI') and n.isdigit() and n[0] != '0' and r['name']:
            out[(1000 if kind == 'SPPR' else 2000) + int(n)] = dict(
                name=r['name'], level=int(n[0]), kind=r['type'], range=int(r['range_raw'] or 0))
    return out


def weapons(res):
    """Weapons a creature can be given: PST's generic damage items. A sprite with its own weapon layer keeps its damage type
    (the mod's copy of the item is named by layer and dice only)."""
    c = BASE_C[res]
    if c['keep']:
        return []
    dice = ['1D4', '1D6', '1D7', '1D8', '1D10', '1D12', '2D8', '2D10', '3D6', '3D8', '3D10', '4D10']
    out = [f + d for f in ([c['wpn'][:4]] if c['wanim'] else ['IDAG', 'IMAC', 'ISWD']) for d in dice]
    return out if c['wpn'] in out else [c['wpn']] + out


def check_changes(ch):
    """Everything wrong with a changes file, as text. The editor refuses to save these; the build stops on them."""
    bad, table = [], spell_table()

    def number(who, v, lo, hi):
        if type(v) is not int or not lo <= v <= hi:
            bad.append(f'{who} must be a whole number from {lo} to {hi}')
    for res, e in ch.get('creatures', {}).items():
        if res not in BASE_C:
            bad.append(f'{res} is not a creature of this mod')
            continue
        for k, v in e.items():
            if k in STATS:
                number(f'{res} {k}', v, *STATS[k])
            elif k in EXTRA:
                number(f'{res} {k}', v, *EXTRA[k][1:])
            elif k == 'wpn':
                if v not in weapons(res):
                    bad.append(f'{res} cannot use weapon {v}')
            elif k == 'spells':
                seen = set()
                for use, sp in v.items():
                    if use not in SPELL_USE:
                        bad.append(f'{res}: unknown spell use {use}')
                    for n, times in sp.items():
                        if not n.isdigit() or int(n) not in table:
                            bad.append(f'{res}: PST has no spell {n}')
                        elif n in seen:
                            bad.append(f'{res}: {table[int(n)]["name"]} is listed twice')
                        seen.add(n)
                        number(f'{res} spell {n}: times', times, 1, 20)
            else:
                bad.append(f'{res}: unknown field {k}')
    ids = set()
    for p in ch.get('placements', []):
        who = f'placed enemy {p.get("id")}'
        if set(p) != {'id', 'area', 'cre', 'x', 'y', 'dir'}:
            bad.append(f'{who}: needs id, area, cre, x, y and dir')
            continue
        number(f'{who} id', p['id'], 1, 999999)
        if p['id'] in ids:
            bad.append(f'{who}: id used twice')
        ids.add(p['id'])
        if p['cre'] not in BASE_C:
            bad.append(f'{who}: {p["cre"]} is not a creature of this mod')
        if not re.fullmatch(r'AR\w{4,6}', str(p['area'])):
            bad.append(f'{who}: bad area {p["area"]}')
        for k, hi in (('x', 32767), ('y', 32767), ('dir', 15)):
            number(f'{who} {k}', p[k], 0, hi)
    return bad


def read_changes():
    if not os.path.exists(CHANGES):
        return {}
    return json.load(open(CHANGES, encoding='utf-8'))


def apply_changes(ch):
    """C, CASTERS and PLACED = the tables above with these changes on top."""
    bad = check_changes(ch)
    if bad:
        raise SystemExit(f'{CHANGES}:\n  ' + '\n  '.join(bad))
    C.clear(); C.update(copy.deepcopy(BASE_C))
    CASTERS.clear(); CASTERS.update(copy.deepcopy(BASE_CASTERS))
    PLACED[:] = ch.get('placements', [])
    if any('spells' in e for e in ch.get('creatures', {}).values()):
        TOUCH.update(n for n, s in spell_table().items() if s['range'] == 1)
    for res, e in ch.get('creatures', {}).items():
        c = C[res]
        c.update({k: v for k, v in e.items() if k in STATS or k == 'wpn'})
        c['extra'] = {k: v for k, v in e.items() if k in EXTRA}
        if c['keep']:  # these keep the template's abilities unless changed here
            c['own'] = [k for k in ('st', 'dx', 'co') if k in e]
        if 'spells' in e:
            sp = {u: {int(n): t for n, t in e['spells'].get(u, {}).items()} for u in SPELL_USE}
            if any(sp.values()) or res in BASE_CASTERS:
                # every caster has its own script, named after the creature; one that had no spells before gets one here
                CASTERS[res] = {**BASE_CASTERS.get(res, {}), **sp}
                c['ai'] = res


apply_changes(read_changes())


# ------------------------------------------------------------------ strings
def tra():
    t = {0: 'This mod needs Planescape: Torment: Enhanced Edition.',
         1: '^0xffffffffYou have been waylaid by enemies and must defend yourself!^-',
         2: "You can't slip away while they're still after you.",
         10: 'Planescape Torment Encounters: random ambushes on the streets of Sigil',
         11: 'Rare ambushes (about 1 in 20 trips)', 12: 'Normal ambushes (about 1 in 10 trips)',
         13: 'Frequent ambushes (about 1 in 5 trips)', 14: 'Very frequent ambushes (about 1 in 2 trips)',
         15: 'Guaranteed ambushes (every trip, for testing)'}
    for i, (res, c) in enumerate(sorted(C.items()), 100):
        c['tra'] = i
        t[i] = c['name']
    return t


# ------------------------------------------------------------------ scripts
# Enemies placed in the game's own areas with the editor. Each comes once, the first time the party is in the area (its
# global is set with it), so they also turn up in games already under way. They are copies of the mod's creatures (XP..
# for XQ..) that differ in two bytes: hostile from the start, and SPECIFIC 250, by which the shared AI scripts know
# them (PST's SPECIFIC.IDS ends at 197).
PLACED_ID = 250


def placed_cre(res):
    return 'XP' + res[2:]


def baf_placed():
    return ''.join(f'''IF
  AreaCheck("{p["area"]}")
  Global("XQ_PLACED_{p["id"]}","GLOBAL",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_PLACED_{p["id"]}","GLOBAL",1)
    CreateCreature("{placed_cre(p["cre"])}",[{p["x"]}.{p["y"]}],{p["dir"]})
    Continue()
END

''' for p in PLACED)


def with_placed(baf):
    """An AI script with the placed enemies' own blocks in front. XQ_IN -1 keeps them out of the ambush clean-up (BAF_COMMON
    removes creatures of older ambushes); and they stand guard until they see somebody, where an ambusher runs for Player1."""
    if not PLACED:
        return baf
    return f'''IF
  Specifics(Myself,{PLACED_ID})
  Global("XQ_IN","LOCALS",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_IN","LOCALS",-1)
END

IF
  Specifics(Myself,{PLACED_ID})
  OR(2)
    !LOS(NearestEnemyOf(Myself),40)
    StateCheck(NearestEnemyOf(Myself),STATE_INVISIBLE)
THEN
  RESPONSE #100
    NoAction()
END

''' + baf


def baf_world(maps):
    """EXTEND_TOP of BALDUR.BCS: roll once per arrival in a Sigil street area (not on the first visit), then jump the
    party into one of the ambush maps, remembering where it stood (StorePartyLocations)."""
    out = [baf_placed()]
    for n, a in enumerate(SIGIL, 1):
        out.append(f'''IF
  AreaCheck("{a}")
  Global("XQ_SEEN_{a}","GLOBAL",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_SEEN_{a}","GLOBAL",1)
    SetGlobal("XQ_LAST","GLOBAL",{n})
END

IF
  AreaCheck("{a}")
  !Global("XQ_LAST","GLOBAL",{n})
  Global("XQ_ACTIVE","GLOBAL",0)
THEN
  RESPONSE #%xq_stay%
    SetGlobal("XQ_LAST","GLOBAL",{n})
  RESPONSE #%xq_chance%
    SetGlobal("XQ_LAST","GLOBAL",{n})
    SetGlobal("XQ_GO","GLOBAL",1)
END
''')
    # XQ_FORCE (force_codes) set in the console: one ambush by that group, right away
    out.append('''IF
  GlobalGT("XQ_FORCE","GLOBAL",0)
  Global("XQ_ACTIVE","GLOBAL",0)
  Global("XQ_GO","GLOBAL",0)
  CombatCounter(0)
THEN
  RESPONSE #100
    SetGlobal("XQ_GO","GLOBAL",1)
END

''')
    out.append(f'''IF
  GlobalGT("XQ_GEN","GLOBAL",{GENS})
THEN
  RESPONSE #100
    SetGlobal("XQ_GEN","GLOBAL",1)
    Continue()
END

''')
    out.append('''IF
  Global("XQ_GO","GLOBAL",1)
  CombatCounter(0)
THEN
  RESPONSE #100
    SetGlobal("XQ_GO","GLOBAL",0)
    SetGlobal("XQ_ACTIVE","GLOBAL",1)
    SetGlobal("XQ_SPAWN","GLOBAL",1)
    IncrementGlobal("XQ_GEN","GLOBAL",1)
    StorePartyLocations()
    SetGlobal("XQ_MAP","GLOBAL",0)
    Continue()
END

IF
  Global("XQ_GO","GLOBAL",1)
  !CombatCounter(0)
THEN
  RESPONSE #100
    SetGlobal("XQ_GO","GLOBAL",0)
END

''')
    for i, m in enumerate(maps, 1):  # XQ_FORCEMAP = the number of the map (9501 = AR9501), used once
        x, y = m['start']
        out.append(f'''IF
  Global("XQ_ACTIVE","GLOBAL",1)
  Global("XQ_MAP","GLOBAL",0)
  Global("XQ_FORCEMAP","GLOBAL",{m["area"][2:]})
THEN
  RESPONSE #100
    SetGlobal("XQ_FORCEMAP","GLOBAL",0)
    SetGlobal("XQ_MAP","GLOBAL",{i})
    TeleportParty("{m["area"]}",[{x}.{y}],0)
END

''')
    out.append('''IF
  Global("XQ_ACTIVE","GLOBAL",1)
  Global("XQ_MAP","GLOBAL",0)
THEN
''')
    for i, m in enumerate(maps, 1):
        x, y = m['start']
        out.append(f'''  RESPONSE #10
    SetGlobal("XQ_MAP","GLOBAL",{i})
    TeleportParty("{m["area"]}",[{x}.{y}],0)
''')
    out.append('END\n')
    return ''.join(out)


GENS = 10  # spawn generations: each creature keeps the one it was born in; others clean up (BAF_COMMON)
BANDS = [('  !LevelGT(Player1,6)\n', 6), ('  LevelGT(Player1,6)\n  !LevelGT(Player1,7)\n', 7),
         ('  LevelGT(Player1,7)\n  !LevelGT(Player1,8)\n', 8), ('  LevelGT(Player1,8)\n', 9)]


def face(p, to):
    """DIR.IDS direction (0 S, 4 W, 8 N, 12 E, 16 steps) for a creature at p looking at the point to."""
    return round(math.atan2(-(to[0] - p[0]), to[1] - p[1]) / (math.pi / 8)) % 16


def baf_area(m):
    """Area script. The first script pass after the party lands (XQ_SPAWN 1) stops the party and moves each member to
    their own spot, because TeleportParty drops everyone in a tight clump (areagen.party_spots). The next pass (6) moves
    them again, before any enemy exists: a jump queued in the same pass as the clear or the spawn sometimes got lost
    (in-game test, 2026-12-22). TeleportParty brings its own fade, so the scripts add none (a second one showed the map, went black and faded in again). The pass after that (7) picks a group, spawns it on the map's
    enemy points (in sight of the party, areagen.spawn_points), centres the view on Player1's spot, then the waylaid sound (not ranged: an area script has no place on the map) and line (over the
    party's landing point). FloatMessageFixed shows it once; DisplayStringPointLog showed it twice. PST floats text in pink, so
    the string carries a white colour code. Player1 shows the line: the game reads a creature field from whoever owns the
    text, and with the area as owner it crashed at Torment.exe+161F0A. One block per
    day/night and level band holds every group, each as VARIANTS fixed rolls (roll()); a group the band can't have
    spawns the fallback group instead."""
    sp = m['spawns'] * 3
    byid = {g['id']: g for g in G}
    stop = ''.join(f'    ActionOverride(Player{i},ClearActions(Myself))\n' for i in range(1, 7))
    place = ''.join(f'    ActionOverride(Player{i},JumpToPoint([{x}.{y}]))\n' for i, (x, y) in enumerate(m['party'], 1))
    # a game saved during the hold loads without the waiting area actions: let the attackers go
    out = ['''IF
  OnCreation()
  Global("XQ_HOLD","GLOBAL",1)
THEN
  RESPONSE #100
    SetGlobal("XQ_HOLD","GLOBAL",0)
    Continue()
END

''']
    for now, then, acts in ((1, 6, stop + place), (6, 7, place)):
        out.append(f'''IF
  Global("XQ_SPAWN","GLOBAL",{now})
THEN
  RESPONSE #100
    SetGlobal("XQ_SPAWN","GLOBAL",{then})
{acts}END

''')
    def response(weight, gid, crs):
        cmds = f'    SetGlobal("XQ_RATS","GLOBAL",{int(any(CASTERS.get(c, {}).get("pack") for c in crs))})\n'
        cmds += ''.join(f'    CreateCreature("{c}",[{p[0]}.{p[1]}],{face(p, m["start"])})\n' for c, p in zip(crs, sp))
        return f'''  RESPONSE #{weight}
    SetGlobal("XQ_SPAWN","GLOBAL",5)
    SetGlobal("XQ_CLEAN","GLOBAL",0)
    SetGlobal("XQ_GROUP","GLOBAL",{gid})
    SetGlobal("XQ_HOLD","GLOBAL",1)
{cmds}    MoveViewPoint([{m["start"][0]}.{m["start"][1]}],INSTANT)
    PlaySoundNotRanged("XQWAYLAY")
    ActionOverride(Player1,FloatMessageFixed([{m['start'][0]}.{m['start'][1] - 110}],@1))
    Wait(3)
    SetGlobal("XQ_HOLD","GLOBAL",0)
'''
    # a forced group (XQ_FORCE) comes at any hour and level; it is cleared before the random blocks can see it
    for code, (g, flavours) in force_codes().items():
        for lcond, lvl in BANDS:
            rng = random.Random(f'{m["area"]}/force{code}/{lvl}')
            band = max(lvl, g['gate']) if isinstance(g['gate'], int) else lvl
            out.append(f'''IF
  Global("XQ_SPAWN","GLOBAL",7)
  Global("XQ_FORCE","GLOBAL",{code})
{lcond}THEN
''' + ''.join(response(10, g['id'], roll(g, band, rng, flavours)).replace(
                '    SetGlobal("XQ_CLEAN"', '    SetGlobal("XQ_FORCE","GLOBAL",0)\n    SetGlobal("XQ_CLEAN"')
                for _ in range(VARIANTS)) + 'END\n\n')
    for night, ncond in ((True, '  TimeOfDay(NIGHT)\n'), (False, '  !TimeOfDay(NIGHT)\n')):
        for lcond, lvl in BANDS:
            out.append(f'''IF
  Global("XQ_SPAWN","GLOBAL",7)
{ncond}{lcond}THEN
''')
            for g in G:
                gate = g['gate']
                ok = gate is None or (gate == 'night' and night) or (isinstance(gate, int) and lvl >= gate)
                use = g if ok else byid[FALLBACK]
                rng = random.Random(f'{m["area"]}/{g["id"]}/{lvl}/{int(night)}')
                for _ in range(VARIANTS):
                    out.append(response(g['w'], use['id'], roll(use, lvl, rng)))
            out.append('END\n\n')
    return ''.join(out)


BAF_EXIT = '''IF
  HarmlessEntered([PC])
  Global("XQ_ACTIVE","GLOBAL",1)
  NumCreatureGT([ENEMY],0)
THEN
  RESPONSE #100
    DisplayStringHead(Player1,@2)
END

IF
  HarmlessEntered([PC])
  Global("XQ_ACTIVE","GLOBAL",1)
  Global("XQ_HOLD","GLOBAL",0)
  !NumCreatureGT([ENEMY],0)
THEN
  RESPONSE #100
    SetGlobal("XQ_ACTIVE","GLOBAL",0)
    SetGlobal("XQ_MAP","GLOBAL",0)
    RestorePartyLocations()
END
'''

BAF_COMMON = '''IF
  Global("XQ_CLEAN","GLOBAL",1)
THEN
  RESPONSE #100
    DestroySelf()
END

IF
  Global("XQ_IN","LOCALS",0)
  Global("XQ_HOLD","GLOBAL",1)
THEN
  RESPONSE #100
    NoAction()
END

IF
  Global("XQ_IN","LOCALS",0)
  Global("XQ_GEN","GLOBAL",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_IN","LOCALS",99)
    Enemy()
END

''' + ''.join(f'''IF
  Global("XQ_IN","LOCALS",0)
  Global("XQ_GEN","GLOBAL",{g})
THEN
  RESPONSE #100
    SetGlobal("XQ_IN","LOCALS",{g})
    Enemy()
END

IF
  Global("XQ_GEN","GLOBAL",{g})
  GlobalGT("XQ_IN","LOCALS",0)
  !Global("XQ_IN","LOCALS",{g})
THEN
  RESPONSE #100
    DestroySelf()
END

''' for g in range(1, GENS + 2))
# XQ_HOLD: the attackers stand for the 3 s of the waylaid line before they turn hostile, so the player can read it (PST:EE
# Forever's turn-based camera leaves for the first enemy the moment a fight starts).
# No Continue() after Enemy(): it only takes hold once the pass is over, so in the same pass the creature is still neutral,
# has no enemy to See and fell through to MoveToObject. The engine leaves a running action alone for up to 256 ticks
# (CGameAIBase::ProcessAI), so casters walked all the way into melee before their first spell (2026-12-22).
# XQ_CLEAN=1 still destroys every XQ creature (tests use it). Otherwise a creature left from an older ambush (another
# XQ_GEN) removes itself when its map loads again, so a new group never has to wait for the old one to go.

# Not See: a PST creature only sees what is in front of it (CGameSprite::EvaluateStatusTrigger asks CVision::InView), so
# with the party behind or beside it See fails, and casters with spells left ran up to Player1. LOS does not care which way
# it faces, nor whether the target is invisible, so that is asked for too.
SEES = ['LOS(NearestEnemyOf(Myself),40)', '!StateCheck(NearestEnemyOf(Myself),STATE_INVISIBLE)']
SEES_BAF = '\n'.join('  ' + t for t in SEES)

BAF_MELEE = BAF_COMMON + f'''
IF
{SEES_BAF}
THEN
  RESPONSE #100
    Attack(NearestEnemyOf(Myself))
END

IF
  True()
THEN
  RESPONSE #100
    MoveToObject(Player1)
END
'''

# Cranium rats, as in PST's packs (0108SRAT / 0108GRAT, 1500RATL / 1500RAT, 1600T2LD): one rat casts, the others keep back and
# only bite who comes close, then all rush in once the caster is dead or has to fight by hand. XQ_RATS is 1 while they
# wait; the area script sets it. The timer is for a caster that can do neither (stunned, charmed): nobody waits longer.
RAT_WAIT = 90  # seconds
BAF_RAT = BAF_COMMON + f'''
IF
  Global("XQ_RATS","GLOBAL",0)
{SEES_BAF}
THEN
  RESPONSE #100
    Attack(NearestEnemyOf(Myself))
END

IF
  Global("XQ_RATS","GLOBAL",1)
{SEES_BAF}
  Range(NearestEnemyOf(Myself),{REACH})
THEN
  RESPONSE #100
    AttackReevaluate(NearestEnemyOf(Myself),30)
END

IF
  Global("XQ_RATS","GLOBAL",1)
  Global("XQ_WAIT","LOCALS",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_WAIT","LOCALS",1)
    StartTimer(3,{RAT_WAIT})
END

IF
  Global("XQ_RATS","GLOBAL",1)
  !TimerActive(3)
THEN
  RESPONSE #100
    SetGlobal("XQ_RATS","GLOBAL",0)
END

IF
  Global("XQ_RATS","GLOBAL",1)
THEN
  RESPONSE #100
    FaceObject(NearestEnemyOf(Myself))
END

IF
  True()
THEN
  RESPONSE #100
    MoveToObject(Player1)
END
'''
RATS_DIE = '''IF
  Die()
THEN
  RESPONSE #100
    SetGlobal("XQ_RATS","GLOBAL",0)
END

'''


def baf_caster(c):
    # SetInterrupt(FALSE) .. (TRUE) round every cast: the engine may re-read the script while an action runs.
    # XQ_BUFF (or a timer) is already set by then, so during the casting time the cast block no longer matched, the attack
    # block won and the queued spell was dropped: most casts were lost and the casters just fought hand to hand.
    s = (RATS_DIE if c.get('pack') else '') + BAF_COMMON

    def block(triggers, before, target, sp):
        first = f'    {before}\n' if before else ''
        face = '    FaceObject(NearestEnemyOf(Myself))\n' if target != 'Myself' else ''
        return ('\nIF\n' + ''.join(f'  {t}\n' for t in triggers) + f'''  HaveSpell({sp})
THEN
  RESPONSE #100
    SetInterrupt(FALSE)
{first}{face}    Spell({target},{sp})
    SetInterrupt(TRUE)
END
''')
    foe = 'NearestEnemyOf(Myself)'
    for sp in c['buff']:
        s += block(SEES + ['Global("XQ_BUFF","LOCALS",0)'], 'SetGlobal("XQ_BUFF","LOCALS",1)', 'Myself', sp)
    for sp in c['heal']:
        s += block(['HPPercentLT(Myself,50)', '!TimerActive(2)'], 'StartTimer(2,30)', 'Myself', sp)
    # First a random pick (one block a spell), then whatever is left in order: the picked spell may be used up or, for one
    # that would hit the caster too (SELF_HIT), the target too close.
    # No timer between two spells: Spell itself waits until the caster's round is up (its casting aura), standing still. With
    # a timer the blocks below won in the meantime and it ran up to fight by hand (hedge wizard, 2026-12-22).
    n = len(c['attack'])

    def gap(sp):
        """How far the target must be for this spell."""
        return ([f'!Range({foe},{SELF_HIT[sp]})'] if sp in SELF_HIT else []) + ([f'Range({foe},{REACH})'] if sp in TOUCH else [])
    for pick in (True, False):
        for i, sp in enumerate(c['attack'], 1):
            t = SEES + gap(sp)
            if pick:
                t.append(f'RandomNum({n},{i})')
            s += block(t, None, foe, sp)
    rush = '    SetGlobal("XQ_RATS","GLOBAL",0)\n' if c.get('pack') else ''
    # AttackReevaluate (PST:EE ACTION.IDS 134), not Attack: Attack runs until the target dies and the script never
    # gets back to the spell blocks. This one hands control back after 30 ticks so a spell that needs room or reach gets its chance. The same for
    # walking up to a party out of sight: MoveToObject would not stop when a foe comes into view.
    s += f'''
IF
{SEES_BAF}
THEN
  RESPONSE #100
{rush}    AttackReevaluate(NearestEnemyOf(Myself),30)
END

IF
  True()
THEN
  RESPONSE #100
    AttackReevaluate(Player1,30)
END
'''
    return s


def tp2_spells(c):
    '''The caster's memorised spells, in place of the template's.'''
    out = ['  REMOVE_KNOWN_SPELLS', '  REMOVE_MEMORIZED_SPELLS']
    for sp, n in sorted({**c['attack'], **c['buff'], **c['heal']}.items()):
        kind, res = ('priest', 'SPPR') if sp < 2000 else ('wizard', 'SPWI')
        lvl = sp // 100 % 10 - 1
        out += [f'  ADD_KNOWN_SPELL ~{res}{sp % 1000}~ #{lvl} ~{kind}~',
                f'  ADD_MEMORIZED_SPELL ~{res}{sp % 1000}~ #{lvl} ~{kind}~ ({n})']
    return out


# ------------------------------------------------------------------ tp2
SAVES = {1: 16, 2: 15, 3: 15, 4: 14, 5: 13, 6: 13, 7: 12, 8: 11, 9: 11, 10: 10}


def tp2_creature(res, c):
    sv = SAVES.get(c['lvl'], 10)
    p = [f'COPY_EXISTING ~{c["tpl"]}.CRE~ ~override/{res}.CRE~',
         f'  SAY NAME1 @{c["tra"]}', f'  SAY NAME2 @{c["tra"]}',
         f'  WRITE_LONG 0x14 {c["xp"]}', f'  WRITE_SHORT 0x24 {c["hp"]}', f'  WRITE_SHORT 0x26 {c["hp"]}',
         f'  WRITE_SHORT 0x46 {c["ac"] & 65535}', f'  WRITE_SHORT 0x48 {c["ac"] & 65535}',
         f'  WRITE_BYTE 0x52 {c["th"] & 255}', f'  WRITE_BYTE 0x53 {c["att"]}',
         f'  FOR (i = 0x54; i < 0x59; ++i) BEGIN WRITE_BYTE i {sv} END',
         f'  WRITE_BYTE 0x234 {c["lvl"]}',
         f'  WRITE_BYTE 0x270 128',  # neutral until the script's Enemy() (XQ_HOLD)
         f'  WRITE_ASCII 0x248 ~{c["ai"]}~ #8',
         '  FOR (i = 0x250; i < 0x270; i += 8) BEGIN WRITE_ASCII i ~~ #8 END',
         '  WRITE_ASCII 0x2CC ~~ #8',
         f'  WRITE_ASCII 0x280 ~{res}~ #32']
    if not c['keep']:
        p += [f'  WRITE_BYTE 0x238 {c["st"]}', f'  WRITE_BYTE 0x23C {c["dx"]}', f'  WRITE_BYTE 0x23D {c["co"]}',
              '  REMOVE_CRE_ITEMS',
              f'  ADD_CRE_ITEM ~{weapon(c)}~ #0 #0 #0 ~NONE~ ~WEAPON1~ EQUIP']
        if c['loot']:
            # PST's own random treasure: the engine swaps RNDTRE0n for a d20 pick from row n of RNDTREAS.2DA
            p.append(f'  ADD_CRE_ITEM ~RNDTRE0{c["loot"]}~ #0 #0 #0 ~NONE~ ~INV5~')
    for k in c.get('own', []):
        p.append(f'  WRITE_BYTE 0x{dict(st=0x238, dx=0x23C, co=0x23D)[k]:X} {c[k]}')
    for k, v in c.get('extra', {}).items():
        p.append(f'  WRITE_BYTE 0x{EXTRA[k][0]:X} {v & 255}')
    if c['anim']:
        p.append(f'  WRITE_LONG 0x28 0x{c["anim"]:04X}')
        if not c['port']:  # ported monsters keep the template's
            sex = 2 if c['anim'] in FEMALE_BODIES else 1
            p += [f'  WRITE_BYTE 0x237 {sex}', f'  WRITE_BYTE 0x275 {sex}']
    if c['colors']:
        # PST recolours a body's key ramps 4-7 from PAL32 rows named by CRE bytes 0x2C-0x2F (cresprites.render)
        p += [f'  WRITE_BYTE 0x{0x2C + i:X} {v}' for i, v in enumerate(c['colors'])]
    if c['race'] is not None:
        p.append(f'  WRITE_BYTE 0x272 {c["race"]}')
    if c['gen'] is not None:
        p.append(f'  WRITE_BYTE 0x271 {c["gen"]}')
    if c['port']:
        # PST voice lines of the thug template do not belong to a golem or a yuan-ti
        p.append('  FOR (i = 0xA4; i < 0x234; i += 4) BEGIN WRITE_LONG i (0 - 1) END')
    if c['ai'] in CASTERS:
        p += tp2_spells(CASTERS[c['ai']])
    return '\n'.join(p) + '\n'


def tp2(maps):
    items = ''.join(f'COPY_EXISTING ~{c["wpn"]}.ITM~ ~override/{weapon(c)}.ITM~\n  WRITE_ASCII 0x22 ~{c["wanim"]}~ #2\n'
                    for c in {weapon(c): c for c in C.values() if c['wanim']}.values())
    used = sorted({c['anim'] for c in C.values() if c['port']})
    missing = [f'0x{a:04X}' for a in used if a not in PORT_ARMOR]
    assert not missing, f'ported sprites without an armour code: {missing}'
    armor = ''.join(f'APPEND ~RESDATA.INI~ ~[{a - 0xF000}]%LNL%armor={PORT_ARMOR[a]}~ UNLESS ~^\\[{a - 0xF000}\\]~\n'
                    for a in used)
    creatures = items + armor + ''.join(tp2_creature(r, c) for r, c in sorted(C.items()))
    creatures += ''.join(f'COPY_EXISTING ~{r}.CRE~ ~override/{placed_cre(r)}.CRE~\n  WRITE_BYTE 0x270 255\n'
                         f'  WRITE_BYTE 0x274 {PLACED_ID}\n' for r in sorted({p['cre'] for p in PLACED}))
    anim = open(os.path.join(MOD, 'lib', 'animate_ids.txt')).read().split('\n')
    appends = ''.join(f'APPEND ~ANIMATE.IDS~ ~{l}~ UNLESS ~{l.split()[0]}~\n' for l in anim if l.strip())
    # PST:EE Forever's lighting hides the baked floor shadows and draws its own; ports.py moved the ported creatures'
    # shadow to another palette entry, so Forever must be told which (its bamshadow.tsv), or they get two shadows.
    # Forever ships these lines itself (data/bamshadow_mods.tsv, 2026-12-18); the append is for older Forever builds
    # and skips itself when the file already names this mod.
    tsv = os.path.join(MOD, 'lib', 'bamshadow.tsv')
    rows = [l for l in open(tsv).read().splitlines() if l and l[0] != '#'] if os.path.exists(tsv) else []
    if rows:
        f = '~pst_forever/assets/sprites/bamshadow.tsv~'
        appends += (f'ACTION_IF FILE_EXISTS {f} THEN BEGIN\n  APPEND_OUTER {f}\n'
                    '~# Planescape Torment Encounters: ported creatures, shadow moved off entry 1\n'
                    + '\n'.join(rows) + '~\n  UNLESS ~Planescape Torment Encounters~\nEND\n')
    return f'''// Planescape Torment Encounters: random BG2-style ambushes when the party moves between Sigil's street areas.
// Generated by research/tools/mapgen/modgen.py; edit that, not this file.
BACKUP ~pst_encounters/backup~
AUTHOR ~pst-encounters~
VERSION ~v0.2.3~
README ~pst_encounters/readme.md~

ALWAYS
  ACTION_IF NOT GAME_IS ~pstee~ THEN BEGIN FAIL @0 END
END

LANGUAGE ~English~ ~english~ ~pst_encounters/tra/english/setup.tra~

BEGIN @11 DESIGNATED 0
SUBCOMPONENT @10
LABEL ~pst_encounters_rare~
OUTER_SET xq_chance = 5
OUTER_SET xq_stay = 95
INCLUDE ~pst_encounters/lib/main.tpa~

BEGIN @12 DESIGNATED 1
SUBCOMPONENT @10
LABEL ~pst_encounters_normal~
OUTER_SET xq_chance = 10
OUTER_SET xq_stay = 90
INCLUDE ~pst_encounters/lib/main.tpa~

BEGIN @13 DESIGNATED 2
SUBCOMPONENT @10
LABEL ~pst_encounters_frequent~
OUTER_SET xq_chance = 20
OUTER_SET xq_stay = 80
INCLUDE ~pst_encounters/lib/main.tpa~

BEGIN @14 DESIGNATED 3
SUBCOMPONENT @10
LABEL ~pst_encounters_very_frequent~
OUTER_SET xq_chance = 50
OUTER_SET xq_stay = 50
INCLUDE ~pst_encounters/lib/main.tpa~

BEGIN @15 DESIGNATED 4
SUBCOMPONENT @10
LABEL ~pst_encounters_guaranteed~
OUTER_SET xq_chance = 100
OUTER_SET xq_stay = 0
INCLUDE ~pst_encounters/lib/main.tpa~

''', f'''// Main component, shared by the five frequencies (xq_chance / xq_stay set by the caller).
COPY ~pst_encounters/areas~ ~override~
COPY ~pst_encounters/sounds~ ~override~
ACTION_IF DIRECTORY_EXISTS ~pst_encounters/ports~ THEN BEGIN
  COPY ~pst_encounters/ports~ ~override~
{appends}END
COMPILE ~pst_encounters/baf/areas~
COMPILE ~pst_encounters/baf/ai~
EXTEND_TOP ~BALDUR.BCS~ ~pst_encounters/baf/xqworld.baf~ EVALUATE_BUFFER
{creatures}'''


def main():
    maps = []
    for m in mapset.maps():
        meta = json.load(open(f'{BUILD}/{m[0]}/{m[0]}.json'))
        walk = np.asarray(Image.open(f'{BUILD}/{m[0]}/{m[0]}SR.BMP')) == 1  # the walk grid the game uses
        meta['party'] = areagen.party_spots(walk, meta['start'])
        maps.append(meta)
    t = tra()
    for d in ('tra/english', 'baf/areas', 'baf/ai', 'areas', 'lib'):
        os.makedirs(os.path.join(MOD, d), exist_ok=True)
    for d in ('areas', 'baf/areas', 'baf/ai'):  # the map set changes: no files of dropped maps may stay behind
        for f in os.listdir(os.path.join(MOD, d)):
            os.remove(os.path.join(MOD, d, f))
    with open(os.path.join(MOD, 'tra', 'english', 'setup.tra'), 'w', encoding='utf-8') as f:
        for k, v in sorted(t.items()):
            f.write(f'@{k} = ~{v}~\n')
    open(os.path.join(MOD, 'baf', 'xqworld.baf'), 'w').write(baf_world(maps))
    for m in maps:
        open(os.path.join(MOD, 'baf', 'areas', m['area'] + '.baf'), 'w').write(baf_area(m))
    open(os.path.join(MOD, 'baf', 'ai', 'XQEXIT.baf'), 'w').write(BAF_EXIT)
    open(os.path.join(MOD, 'baf', 'ai', 'XQMELEE.baf'), 'w').write(with_placed(BAF_MELEE))
    open(os.path.join(MOD, 'baf', 'ai', 'XQRAT.baf'), 'w').write(with_placed(BAF_RAT))
    for k, c in CASTERS.items():
        open(os.path.join(MOD, 'baf', 'ai', k + '.baf'), 'w').write(with_placed(baf_caster(c)))
    src = os.path.join(MOD, 'ports', 'animate_ids.txt')
    if os.path.exists(src):
        shutil.move(src, os.path.join(MOD, 'lib', 'animate_ids.txt'))
    main_tp2, main_tpa = tp2(maps)
    open(os.path.join(MOD, 'pst_encounters.tp2'), 'w').write(main_tp2)
    open(os.path.join(MOD, 'lib', 'main.tpa'), 'w').write(main_tpa)
    # area files
    for m in maps:
        a = m['area']
        for f in os.listdir(f'{BUILD}/{a}'):
            p = f'{BUILD}/{a}/{f}'
            if os.path.isfile(p) and not f.endswith('.json'):
                shutil.copy(p, os.path.join(MOD, 'areas', f))
    for code, (g, fs) in force_codes().items():
        print(f'  XQ_FORCE {code}: {g["name"]}' + (f' ({fs[0]["name"]})' if len(fs) == 1 and fs[0]['name'] else ''))
    print(f'{len(maps)} areas, {len(C)} creatures, {len(G)} encounter groups, {len(PLACED)} placed enemies -> {MOD}')


if __name__ == '__main__':
    main()
