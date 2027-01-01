"""Generate the Planescape Torment Encounters mod (mod/pst_encounters/) from the built areas and the encounter roster below.

  python -I modgen.py

The owner's changes from the editor (editor.bat -> mod/editor_changes.json) go on top of the tables below: apply_changes().

Reads E:/pst-mapgen/mod_build/<AREA>/ (areagen.py) and writes:
  mod/pst_encounters/pst_encounters.tp2        WeiDU installer (one component at 3 frequencies)
  mod/pst_encounters/tra/english/setup.tra   every player-visible string
  mod/pst_encounters/baf/*.baf               world hook, area scripts, exit script, creature AI
  mod/pst_encounters/lib/*.tpa               main (ambushes), mausoleum and hive (optional components), ports (sprites both need)
  mod/pst_encounters/areas/                  ARE/WED/TIS/PVRZ/SR/HT/LM/MOS per area (copied from mod_build)
  (HD areas and creatures for PST:EE Forever are separate optional zips: hd_pack.py)
Facts used (all from this repo's research or the game files, see the notes beside each table):
  CRE offsets: research/tools/cre.py. Script actions/triggers: PST:EE ACTION.IDS / TRIGGER.IDS (checked 2026-12-17).
  Caster pattern: PST's own Hargrimm (1500HARG.BCS: HaveSpell(1204), Spell(..)), without his timers, with the
  spells memorised in the CRE, as 59 of PST's CREs have them. Spell takes the casting time, plays the casting animation and
  uses the memorised spell up. ForceSpell never runs out and ReallyForceSpell fires at once: use neither for a caster.
  Spell numbers: 1xxx priest SPPRxxx, 2xxx wizard SPWIxxx (0900MAGE: 2107 = SPWI107 Magic Missile, 2207 = Ice Knife).
"""
import copy, csv, json, math, os, random, re, shutil, struct, sys
from functools import lru_cache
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
# Never an ambush on the way between these two, either way (owner, 2026-12-30): the Lower Ward and the Clerk's Ward
SAFE_TRIPS = [('AR0500', 'AR0600')]


def attacks_per_round(raw):
    """PST's CRE attack byte as attacks per round: 0-5 are that many, 6-10 are 0.5-4.5 (raw - 5.5), more is none."""
    if raw > 10:
        return 0.0
    return raw - 5.5 if raw >= 6 else float(raw)


def attacks_text(raw):
    return f'{attacks_per_round(raw):g}'


def attacks_raw(apr):
    """The CRE attack byte for whole or half attacks per round, or None when it cannot be stored."""
    for raw in range(1, 11):
        if abs(attacks_per_round(raw) - apr) < 1e-9:
            return raw
    return None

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
# Toned down 2026-12-26 (owner: too strong), measured against PST's own people in creatures/planescape/cre_full.csv
# (hp/ac/thac0): Hive Thug THUGB1A 16/8/19, Trash Warrens Thug TWTHUG1A 22/5/17, Rotten William RWILL 22/7/17, Clerk's Ward
# Thug GANGER 30/5/16, Thug Boss GANGLDR 60/5/13. Hired hands are plain Hive Thugs, a Cutthroat is one step up, and the
# Hive Boss sits between Rotten William and the Thug Boss. Everything that can come at leader level 6 or 7 went down with them,
# except the casters (only the wererat priest did) and the githzerai, who has the stats of PST's own CRSDSTL. What is held
# back for level 8 and up stayed.
# Boss loot (owner, 2026-12-31): `items` of those who come once per save, never of anybody who respawns or ambushes, so nothing can be
# farmed. All are the game's own items, unidentified as usual, and fit the owner:
#   Marilith, Pillar      Umei Kaihen (UMEI), the big serrated +3 punch daggers. One of the relics in row 5 of RNDTREAS.2DA.
#   Marilith, Undersigil  Mirror of Imaging (MIRIMAG) and a Chaos Feather (FEATHER), a vrock's: both in the files, placed nowhere in the game.
#   Pit Fiend             Brimstone Hammer (BRIMHAM: +1, 4 fire damage) and Shards of Fate (SHARD), made of crystals from Baator.
#   Curst Guard Captain   Enchanted Battle Axe (AXMAG) and a scroll of Heal, which he casts.
#   Escaped Yuan-ti       Serpent Ring (THIEF2). Escaped Sorceress: Magus Shield (MAGE4) and a scroll of her Fire and Ice.
#   Ancient Skeleton Mage a scroll of his Cone of Cold; the Priest a Bone Charm; the Mausoleum's Necromancer a scroll of Vampiric Touch.
# VERIFIED with itm_spl.py. The game's other cut copy of the Fiend Femur (WHETSTON) has no attack and cannot be used.
C = {}


def cre(res, name, tpl, anim=None, hp=20, ac=7, th=18, att=1, lvl=3, st=15, dx=14, co=14, xp=100, wpn='IDAG1D6',
        ai='XQMELEE', keep=False, race=None, gen=None, port=False, loot=None, colors=None, wanim=None, tomb=False, hold=0,
        hive=None, ten=False, dust=None, coll=None, cat=False, cls=None, tw=None, rav=False, keepdlg=False,
        alley=False, items=(), keepname=False, keepdv=False, under=False, curst=None, wshm=None, wrmg=None, dflt=None, mind=None,
        baat=False, part=None, rearm=None, own=(), extra=None, neutral=False):
    C[res] = dict(name=name, tpl=tpl, anim=anim, hp=hp, ac=ac, th=th, att=att, lvl=lvl, st=st, dx=dx, co=co, xp=xp,
                  wpn=wpn, ai=ai, keep=keep, race=race, gen=gen, port=port, loot=loot, colors=colors, wanim=wanim, tomb=tomb, hold=hold,
                  hive=hive, ten=ten, dust=dust, coll=coll, cat=cat, cls=cls, tw=tw, rav=rav, keepdlg=keepdlg,
                  alley=alley, items=list(items), keepname=keepname, keepdv=keepdv, under=under, curst=curst, wshm=wshm,
                  wrmg=wrmg, dflt=dflt, mind=mind, baat=baat, part=part, rearm=rearm, own=list(own), extra=dict(extra or {}),
                  neutral=neutral)


# Female PST bodies (ANIMATE.IDS / RESDATA.INI names). Putting one on a male template leaves the template's gender in the
# CRE, and the casting voice goes by it: tp2_creature writes the gender of every body it swaps in (GENDER.IDS 1 / 2 at
# 0x275, and the sex byte 0x237).
FEMALE_BODIES = {0xF00A, 0xF013, 0xF019, 0xF037, 0xF03D, 0xF03F, 0xF04B, 0xF053, 0xF059}

# Armour hit sound of the ported sprites. PST:EE's CPlanescape::EffectDamageDecodeHitSound (Torment.exe RVA 0x2503F0,
# disassembled 2026-12-18) formats the target's animation id - 0xF000 with "%d", reads key "armor" from that RESDATA.INI
# section and plays HIT_0<damage type><A + armor>; with no section it plays nothing. BG2/IWD ids sit below 0xF000, so
# their sections are negative ([-2304] for 0xE700) and never meet PST's own. Codes follow PST bodies (pages.ARMOUR):
# 1 leather, 2 plate (guards, Harmonium), 3 stone, 4 bone (skeleton workers), 5 hide (abishai), 6 spirit,
# 9 shadow. Never 6: its HIT_01G..04G are 367-byte WAVCs, 16 KB uncompressed, and silent, so tp2() stops the build. The air and
# water elementals (0x7320/0x7321, 0xE24D) take 9, PST's only audible set for a body without substance (owner, 2026-12-31).
PORT_ARMOR = {0xEB00: 4, 0xEB10: 2, 0xEB20: 4, 0xE240: 2, 0xE241: 2, 0xE242: 2, 0x7300: 3, 0x7301: 3, 0x7320: 9,
              0x7321: 9, 0xE700: 1, 0xE710: 2, 0xE720: 2, 0xED00: 5, 0xED10: 5, 0xEA20: 9,
              0x7302: 5, 0x7310: 10, 0xE24B: 3, 0xE24C: 3, 0xE24D: 9,
              0x1300: 5, 0xE020: 5, 0xE220: 5, 0xE200: 5, 0xE230: 5, 0xE900: 5, 0xE910: 5,
              0xE070: 5, 0xE510: 5, 0xE500: 5, 0xE520: 5, 0xE256: 5, 0x7F2E: 5}


def weapon(c):
    """The item a creature is given: PST's generic weapon, or for a BG2/IWD sprite that draws its weapon as a separate
    layer (MSKA + A/M/S + sequence, MYU1 + A/C/S + ...), a mod copy carrying a BG2 item animation code (ITM 0x22, BG2
    SW1H01 'S0', AX1H01 'AX', BLUN01 'CL'); PST's generic weapons have none, so nothing is drawn."""
    if c.get('gear', {}).get('wpn'):
        return c['gear']['wpn']
    if c['hold']:
        return f'XQH{c["wpn"][4:]}'
    return f'XQ{c["wanim"]}{c["wpn"][4:]}' if c['wanim'] else c['wpn']


cre('XQCUT', 'Hive Cutthroat', 'THUGV1', anim=0xF006, hp=20, ac=7, th=18, lvl=3, st=15, dx=16, xp=85, wpn='IDAG1D6',
    loot=1)
cre('XQKNIF', 'Hive Boss', 'CRSTTHG', anim=0xF054, hp=36, ac=6, th=16, lvl=5, st=17, dx=15, co=16, xp=200, wpn='ISWD1D8',
    loot=2, colors=[202, 65, 40, 16])
cre('XQCOLL', 'Corpse Collector', 'COLLECT', hp=16, ac=8, th=19, lvl=2, st=15, xp=65, wpn='IDAG1D6', loot=1)
cre('XQBRAV', 'Hired Thug', 'THUGV1', anim=0xF006, hp=16, ac=8, th=19, lvl=2, st=15, xp=65, wpn='IDAG1D6',
    loot=1)
cre('XQHEDG', 'Hedge Wizard', 'CHOSMAGE', hp=24, ac=8, th=19, lvl=6, st=9, dx=14, co=12, xp=400, wpn='IDAG1D4',
    ai='XQHEDG', loot=2)
cre('XQHEDG2', 'Hedge Wizard Adept', 'CHOSMAGE', hp=36, ac=7, th=18, lvl=9, st=9, dx=15, co=13, xp=900,
    wpn='IDAG1D4', ai='XQHEDG2', loot=3, colors=[7, 78, 40, 68])
cre('XQXMAG', 'Xaositect Chaos Caster', 'CHOSMAGE', hp=30, ac=7, th=18, lvl=7, st=10, dx=15, co=12, xp=600,
    wpn='IDAG1D4', ai='XQXMAG', loot=2, colors=[7, 78, 40, 73])
cre('XQXBRW', 'Xaositect Brawler', 'THUGV1', anim=0xF03D, hp=22, ac=8, th=18, lvl=3, st=16, xp=90, wpn='IDAG1D6',
    loot=1, colors=[41, 77, 40, 74])
cre('XQXBRM', 'Xaositect Brawler', 'THUGV1', anim=0xF03E, hp=22, ac=8, th=18, lvl=3, st=16, xp=90, wpn='IMAC1D6',
    loot=1, colors=[41, 77, 40, 14])
cre('XQXTHG', 'Xaositect Thug', 'THUGV1', anim=0xF006, hp=20, ac=8, th=18, lvl=3, st=15, dx=15, xp=85,
    wpn='IDAG1D6', loot=1, colors=[41, 77, 40, 15])
cre('XQXBRU', 'Xaositect Bruiser', 'CRSTTHG', anim=0xF054, hp=32, ac=6, th=17, lvl=4, st=18, dx=12, co=16, xp=150,
    wpn='ISWD1D8', loot=1, colors=[202, 128, 40, 13])
cre('XQXTFM', 'Xaositect Tiefling', 'BVTIEFM', hp=32, ac=6, th=16, lvl=5, st=17, dx=17, co=15, xp=300,
    wpn='ISWD1D8', loot=2, colors=[6, 74, 40, 78])
cre('XQXTFF', 'Xaositect Tiefling', 'BVTIEFF', hp=28, ac=6, th=16, lvl=5, st=16, dx=18, co=14, xp=300,
    wpn='ISWD1D8', loot=2, colors=[7, 15, 41, 78])
# tieflings: PST's own BVTIEFM (0xF055, sword ISWD1D10) and BVTIEFF (0xF053, sword ISWD1D10, own casting art)
cre('XQTIFM', 'Tiefling Cutthroat', 'BVTIEFM', hp=22, ac=7, th=17, lvl=3, st=15, dx=17, xp=120, wpn='ISWD1D6',
    loot=1)
cre('XQTIFF', 'Tiefling Cutthroat', 'BVTIEFF', hp=20, ac=7, th=17, lvl=3, st=13, dx=18, xp=120, wpn='ISWD1D6',
    loot=1)
cre('XQTIFB', 'Tiefling Blademaster', 'BVTIEFM', hp=38, ac=5, th=15, att=2, lvl=6, st=17, dx=18, co=15, xp=500,
    wpn='ISWD1D8', loot=2, colors=[6, 65, 40, 5])
cre('XQTIFH', 'Tiefling Hexer', 'BVTIEFF', hp=30, ac=6, th=17, lvl=7, st=10, dx=16, co=13, xp=600, wpn='IDAG1D4',
    ai='XQTIFH', loot=2, colors=[7, 70, 41, 78])
cre('XQSKEL', 'Bone Worker', 'DN_SKEL', hp=16, ac=7, th=18, lvl=3, st=14, dx=12, xp=65, wpn='IMAC1D6',
    loot=1)
cre('XQRAT', 'Cranium Rat', 'RAT', hp=6, ac=7, th=19, lvl=1, xp=15, keep=True, ai='XQRAT')
# the pack's caster, PST's SPELRAT (hp 3, level 5, thac0 14, 65 xp; same sprite and name as the others): a small one
# with its level 1 and 2 spells up to party leader level 7, then one with its whole list
cre('XQRATL', 'Cranium Rat', 'SPELRAT', hp=6, ac=6, th=16, lvl=3, xp=65, keep=True, ai='XQRATL')
cre('XQRATH', 'Cranium Rat', 'SPELRAT', hp=12, ac=6, th=14, lvl=5, xp=120, keep=True, ai='XQRATH')
cre('XQWRAT', 'Wererat', 'WERERAT', hp=25, ac=6, th=17, lvl=4, xp=175, keep=True)
# the wererat priest is the plain wererat body (0xF048, no casting art) in its own colours; not Mantuok (owner, 2026-12-18)
cre('XQWRCL', 'Wererat Priest', 'WERERAT', hp=30, ac=6, th=17, lvl=6, xp=450, keep=True, ai='XQWRCL', loot=1,
    colors=[77, 31, 31, 70])
# att is written for creatures with keep=True too: 7 is the 1.5 of the game's SHADOW; its ghouls have 3, 1.5 here
cre('XQSHAD', 'Hive Shadow', 'SHADOW', hp=27, ac=6, th=16, att=7, lvl=4, xp=420, keep=True)
cre('XQGHOU', 'Ghoul', 'GHOUL2', hp=20, ac=6, th=18, att=7, lvl=2, xp=175, keep=True)
cre('XQGHOF', 'Ghoul', 'GHOULF', hp=20, ac=6, th=18, att=7, lvl=2, xp=175, keep=True)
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
cre('XQSKW', 'Skeleton Warrior', 'DN_SKEL', anim=0xEB10, hp=30, ac=5, th=16, lvl=4, st=17, dx=13, co=16, xp=225,
    wpn='ISWD1D8', port=True, wanim='AX')
cre('XQSKF', 'Bone Fiend', 'DN_SKEL', anim=0xEB20, hp=60, ac=2, th=12, att=2, lvl=8, st=18, dx=14, co=18, xp=1500,
    wpn='IMAC1D8', port=True)
# hedge wizard servants. References: IWD SPKNIGHT (0xE240) hp 40 ac 7 thac0 15, CYANIMP1 Animated Plate hp 60 ac -3
# thac0 10, TARNSEN (0xE242) hp 60 ac -3 thac0 10; BG2 ELEFEL01 / ELEARL01 / ELAIRL01 lesser elementals hp 64 ac 2
# thac0 13; BG2 ELFIRPR fire elemental hp 96 ac 2 thac0 9
cre('XQPLAB', 'Animated Armour', 'THUGV1', anim=0xE240, hp=30, ac=4, th=16, lvl=5, st=18, dx=9, co=18, xp=300,
    wpn='ISWD1D8', race=47, gen=255, port=True)
cre('XQPLAD', 'Animated Armour', 'THUGV1', anim=0xE241, hp=30, ac=4, th=16, lvl=5, st=18, dx=9, co=18, xp=300,
    wpn='IMAC1D8', race=47, gen=255, port=True)
cre('XQPLAG', 'Tarnished Sentry', 'THUGV1', anim=0xE242, hp=60, ac=1, th=12, att=2, lvl=8, st=19, dx=9, co=18,
    xp=1200, wpn='ISWD1D10', race=47, gen=255, port=True)
cre('XQELES', 'Lesser Earth Elemental', 'THUGV1', anim=0x7301, hp=32, ac=4, th=16, lvl=4, st=18, dx=8, xp=300,
    wpn='IMAC1D8', race=47, gen=255, port=True)
cre('XQELAS', 'Lesser Air Elemental', 'THUGV1', anim=0x7321, hp=26, ac=5, th=16, lvl=4, st=14, dx=18, xp=300,
    wpn='IMAC1D6', race=47, gen=255, port=True)
cre('XQELEL', 'Earth Elemental', 'THUGV1', anim=0x7300, hp=80, ac=1, th=11, lvl=9, st=20, dx=8, xp=2000,
    wpn='IMAC2D10', race=47, gen=255, port=True)
cre('XQELAL', 'Air Elemental', 'THUGV1', anim=0x7320, hp=60, ac=2, th=10, lvl=9, st=16, dx=18, xp=2000,
    wpn='IMAC1D8', att=2, race=47, gen=255, port=True)
# bounty hunters. Orog references: BG2 ORC05 hp 40 ac 3 thac0 14, ORC06 (0xE710) hp 40 ac 3 thac0 14, RORCL01 Orog
# Leader hp 60 ac 2 thac0 15; IWD KAOROG hp 31 ac 2 thac0 12, KAOROGE hp 42 ac 1 thac0 12, NEOOROGC (0xE720) hp 85 ac 2
# thac0 13. PST people: THKGRD Thokola Guard hp 36 ac 3 thac0 15 IDAG1D8; BARIA Bariaur hp 56 ac 6 thac0 13 POLEARM;
# CRSDSTL githzerai fighter hp 36 ac 3 thac0 15 ISWD1D12; CWFEM upper-class woman IDAG1D4; UC male sword (DAT1HUMB)
cre('XQOROG', 'Orog', 'THUGV1', anim=0xE700, hp=26, ac=5, th=16, lvl=3, st=17, dx=12, co=16, xp=150,
    wpn='ISWD1D8', race=47, gen=255, port=True, loot=1)
cre('XQOROE', 'Orog Elite', 'THUGV1', anim=0xE710, hp=34, ac=4, th=15, lvl=4, st=18, dx=12, co=17, xp=250,
    wpn='ISWD1D10', race=47, gen=255, port=True, loot=1)
cre('XQOROC', 'Orog Chieftain', 'THUGV1', anim=0xE720, hp=50, ac=3, th=13, att=2, lvl=7, st=18, dx=12, co=14,
    xp=1200, wpn='ISWD2D8', race=47, gen=255, port=True, loot=3)
cre('XQBHMG', 'Bounty Hunter Mage', 'CHOSMAGE', anim=0xF03F, hp=30, ac=6, th=18, lvl=8, st=9, dx=15, co=12, xp=700,
    wpn='IDAG1D4', ai='XQBHMG', loot=3, colors=[37, 68, 40, 33])
cre('XQBHCL', 'Bounty Hunter Priest', 'AOLA', anim=0xF040, hp=36, ac=5, th=16, lvl=7, st=13, dx=12, co=14, xp=600,
    wpn='ISWD1D6', ai='XQBHCL', loot=3, colors=[9, 33, 41, 85])
cre('XQBHTK', 'Thokola Bounty Hunter', 'THKGRD', hp=30, ac=5, th=16, lvl=4, st=17, dx=14, co=15, xp=250,
    wpn='IDAG1D8', loot=1)
cre('XQBHBA', 'Bariaur Bounty Hunter', 'BARIA', hp=36, ac=6, th=15, lvl=5, st=16, dx=11, co=16, xp=350,
    wpn='POLEARM', loot=1)
cre('XQBHGZ', 'Githzerai Sellsword', 'CRSDSTL', hp=36, ac=3, th=15, lvl=5, st=15, dx=17, co=14, xp=350,
    wpn='ISWD1D10', loot=1)
# Mercykillers (owner, 2026-12-30). The fighter is PST's own Mercykiller Patron SCMKRS as he is: hp 35, ac 5, thac0 15, level 5,
# 120 xp, ISWD1D12 [VERIFIED: cre_full.csv]. The mage and the cleric are the same CRE, so faction, team and lawful neutral
# alignment stay, made into a level 7 caster on another body: the Hive dweller woman (0xF03D) and the merchant (0xF02A, which
# hits with bare hands, so IMAC1D4). The patron's sprite has no colour ramps; olive (76) and dark red-brown (46) are picked by eye to match it.
# hp, ac, thac0 and xp are those of the mod's other level 7 casters, XQXMAG and XQBHCL. mind = class and its ability score.
cre('XQMKF', 'Mercykiller', 'SCMKRS', hp=35, ac=5, th=15, lvl=5, xp=120, keep=True)
cre('XQMKM', 'Mercykiller Mage', 'SCMKRS', anim=0xF03D, hp=30, ac=7, th=18, lvl=7, st=10, dx=15, co=12, xp=600,
    wpn='IDAG1D4', ai='XQMKM', loot=2, colors=[5, 76, 41, 46], mind=dict(cls=1, int=16))
cre('XQMKC', 'Mercykiller Cleric', 'SCMKRS', anim=0xF02A, hp=36, ac=5, th=16, lvl=7, st=13, dx=12, co=14, xp=600,
    wpn='IMAC1D4', ai='XQMKC', loot=2, colors=[8, 76, 41, 46], mind=dict(cls=3, wis=16))
cre('XQYUAN', 'Yuan-ti Flesh Trader', 'THUGV1', anim=0xED00, hp=40, ac=3, th=14, att=2, lvl=6, st=17, dx=16,
    co=15, xp=1200, wpn='ISWD1D10', race=47, gen=255, port=True, loot=2, wanim='S0')
cre('XQYUAE', 'Yuan-ti Abomination', 'THUGV1', anim=0xED10, hp=90, ac=0, th=9, att=2, lvl=10, st=19, dx=16,
    co=17, xp=3500, wpn='ISWD2D8', race=47, gen=255, port=True, loot=4, wanim='AX')

# The Mausoleum (AR0208, AR0209), an optional component of its own: see TOMB below. tomb=True keeps a creature out of the
# ambush component. The area is met early (its own dead have 10 to 15 hp, 65 xp and thac0 19; Strahan 25 hp), and its dead come back
# while he lives, so hp and xp stay well under the sources. References: IWD KTSKT2 Tattered Skeleton hp 16 ac 7 thac0 18; KTTGA2
# Temple Guardian hp 25 ac 6 thac0 17; the mod's own XQSKF. Priest and mage: IWD's SP and CA frames on the BG2 bodies (ports.py).
# Ghast: IWD GHAST hp 28 ac 4 thac0 17 2 attacks 650 xp, claw GHAST1 1d8 and paralysis for 36 s (BG2 42 s) unless the
# target saves against death; Monstrous Manual p. 131 agrees (4 HD, ac 4, thac0 17). Here every other hit and 6 s, one
# round, so that it cannot hold a lone Nameless One until he is dead (PST's own M3CTEETH: 33 %, 6 s, no save).
cre('XQTSKS', 'Skeleton', 'DN_SKEL', anim=0xEB00, hp=16, ac=7, th=18, lvl=2, st=13, dx=13, xp=75, wpn='ISWD1D6',
    ai='XQTMELEE', port=True, wanim='S0', tomb=True)
cre('XQTSKA', 'Skeleton', 'DN_SKEL', anim=0xEB00, hp=16, ac=7, th=18, lvl=2, st=13, dx=13, xp=75, wpn='ISWD1D6',
    ai='XQTMELEE', port=True, wanim='AX', tomb=True)
cre('XQTGUS', 'Skeleton Guardian', 'DN_SKEL', anim=0xEB10, hp=26, ac=5, th=17, lvl=4, st=15, dx=13, co=14, xp=150,
    wpn='ISWD1D8', ai='XQTMELEE', port=True, wanim='S0', tomb=True)
cre('XQTGUA', 'Skeleton Guardian', 'DN_SKEL', anim=0xEB10, hp=26, ac=5, th=17, lvl=4, st=15, dx=13, co=14, xp=150,
    wpn='ISWD1D8', ai='XQTMELEE', port=True, wanim='AX', tomb=True)
cre('XQTPRI', 'Skeleton Priest', 'DN_SKEL', anim=0xEB10, hp=26, ac=5, th=17, lvl=4, st=13, dx=12, co=14, xp=250,
    wpn='IMAC1D6', ai='XQTPRI', port=True, wanim='MC', loot=1, tomb=True)
cre('XQTMAG', 'Skeleton Mage', 'DN_SKEL', anim=0xEB00, hp=18, ac=7, th=19, lvl=4, st=10, dx=14, co=12, xp=250,
    wpn='IMAC1D4', ai='XQTMAG', port=True, loot=1, tomb=True)
cre('XQTGHA', 'Ghast', 'GHOUL2', hp=28, ac=4, th=17, att=2, lvl=4, st=15, dx=14, xp=300, wpn='ISWD1D6', ai='XQTMELEE',
    colors=[197, 203, 86, 197], hold=6, tomb=True)
cre('XQTFND', 'Bone Fiend', 'DN_SKEL', anim=0xEB20, hp=45, ac=3, th=15, att=2, lvl=6, st=17, dx=14, co=16, xp=650,
    wpn='IMAC1D8', ai='XQTMELEE', port=True, tomb=True)
# the ambushes' necromancer, a level lower: Strahan is level 7 himself
cre('XQTNEC', 'Necromancer', 'CHOSMAGE', anim=0xF013, hp=30, ac=7, th=18, lvl=7, st=10, dx=13, co=13, xp=500,
    wpn='IDAG1D6', ai='XQTNEC', loot=2, items=('SPWI309',), colors=[7, 78, 40, 200], tomb=True)

# Hive casters, an optional component of its own (see HIVE below): one in three of the respawning Hive Thugs is one of these. They
# are the thug's own CRE (THUGB1A: hp 16, ac 8, thac0 19, 65 xp, dialogue DTHUGB1, team THUGS) made into a level 3 priest or mage,
# thac0 20 as in 2nd edition. hive = bytes the thug has otherwise (class: CLASS.IDS 1 mage, 3 cleric). The priest is a male Hive
# dweller in brown and black, with his own skin and hair: the Collector's robe has no colour ramps, and a recoloured copy would
# lose Forever's HD sprite, which goes by
# BAM name (owner, 2026-12-26). Both bodies have their own casting art.
cre('XQHPRI', 'Hive Priest', 'THUGB1A', anim=0xF03E, hp=18, ac=8, th=20, lvl=3, st=12, dx=10, co=12, xp=120, wpn='IMAC1D6',
    ai='XQHPRI', loot=1, colors=[6, 5, 41, 8], hive=dict(cls=3, wis=16))
cre('XQHWIZ', 'Hive Wizard', 'THUGB1A', anim=0xF05C, hp=12, ac=8, th=20, lvl=3, st=9, dx=14, co=10, xp=120, wpn='IDAG1D4',
    ai='XQHWIZ', loot=1, colors=[7, 5, 40, 8], hive=dict(cls=1, int=16))

# Tenement of Thugs, an optional component of its own (TENEMENT below). In AR0403 some of the game's Starved Dog Veterans
# and one Barking Thug become Starved Dog Mages, some Barking Thugs become Recruits, and sparse rooms get mixed groups of
# Mages, a Barking Thug and Recruits. Templates are the game's own SDMAGE, SDTHUG1 and SDVET: mage and fighter class,
# Xaositect faction and human race stay. The bodies are the Hive dwellers, female 0xF03D and male 0xF03E (the latter is the
# Hive Priest's body). Colours: black hair (row 5), tan skin (row 78), an orange top (PAL32 row 74) over a black skirt, or a
# black top over a brown skirt (row 8). Level 5 mage slots are 4/2/1: four level 1 spells, Ice Knife and Blur at level 2,
# Ball Lightning at level 3. The game's Starved Dog Mage is level 6 with 42 hp, ac 3, 650 xp.
cre('XQSDMAG', 'Starved Dog Mage', 'SDMAGE', anim=0xF03D, hp=24, ac=8, th=19, lvl=5, st=9, dx=14, co=10, xp=400,
    wpn='IDAG1D4', ai='XQSDMAG', loot=2, colors=[5, 74, 78, 5], ten=True)
# The recruit is weaker than the game's Starved Dog Barking Thug (SDTHUG1: 28 hp, ac 3, thac0 15, 175 xp): 18/7/18, 65 xp.
# It keeps the game's own 0403GANG script, so it joins the tenement's alarm and call for help like the other Starved Dogs.
# Its weapon is a club (IMAC1D6, 1d6 crushing) on the male Hive dweller body, not the thug's dagger.
cre('XQSDREC', 'Starved Dog Recruit', 'SDTHUG1', anim=0xF03E, hp=18, ac=7, th=18, lvl=2, st=13, dx=13, co=12, xp=65,
    wpn='IMAC1D6', ai='0403GANG', loot=1, colors=[5, 5, 78, 8], ten=True)
# One group of recruits holds a Barking Thug: the game's own SDTHUG1 with the tenement's 0403GANG script, because a
# CreateCreature copy has no ARE actor above it to give it that script. Name, body, stats and weapon stay the game's.
cre('XQSDTHG', 'Starved Dog Barking Thug', 'SDTHUG1', hp=28, ac=3, th=15, att=7, lvl=2, xp=175, ai='0403GANG',
    keep=True, keepname=True, keepdv=True, ten=True)
# Sybil of the Tenement is a copy of the game's SYBIL so the Sybil copies made in AR0401 stay as they are. Level 7 with
# the same body, dialogue, death variable and starting weapon/items (keep=True/keepname=True/keepdv=True/keepdlg=True).
# The numbers are our choice [INFERRED]: one step above the level 6 Alley leaders, hp 36, ac 6, thac0 14 (2e level 7
# fighter), 400 xp. She gets a Bone Charm and a Blood Charm beside her own Adder's Tear; the override XQSYBIL uses each
# once and the game's 0403HIVR stays in the default slot. neutral=True keeps her on the game's EA 128, not the dogs' 255.
cre('XQSYBIL', 'Sybil', 'SYBIL', hp=36, ac=6, th=14, lvl=7, xp=400, ai='XQSYBIL', dflt='0403HIVR',
    keep=True, keepname=True, keepdv=True, keepdlg=True,
    items=('BONECHRM', 'BLOOCHRM'), ten=True, neutral=True)

# Weeping Stone Catacombs, an optional component of its own (CATACOMBS below): cat=True keeps these out of the ambushes.
# The skeleton bodies and stats follow the mod's Mausoleum set (XQTPRI, XQTGUS, XQTSKS, XQTFND), built from IWD KTSKT2
# (hp 16, ac 7, thac0 18), KTTGA2 (hp 25, ac 6, thac0 17), KTTAS2 (hp 24, ac 7, thac0 17) and BON8005 (hp 50, ac -4,
# thac0 9). The large shadow is IWD SUMSHAD (Shadow): hp 24, ac 7, thac0 17, 1 attack, level 4, 420 xp, STR/DEX/CON 9;
# the body is allowed_creatures.md's Shadow Large (IWD MSH2, 0xEA20). Its IWD items and scripts are not ported, so it
# keeps PST's own SHADOW (PLUS1IM, REGEN01) as the base; its weapon is the mod's crushing XQSHADW (a copy of SHADOW1) [INFERRED].
cre('XQCSHD', 'Large Shadow', 'SHADOW', anim=0xEA20, hp=24, ac=7, th=17, lvl=4, st=9, dx=9, co=9, xp=420,
    keep=True, rearm='XQSHADW', ai='XQCMELEE', port=True, cat=True)
cre('XQCSKM', 'Skeleton', 'DN_SKEL', anim=0xEB00, hp=18, ac=7, th=18, lvl=2, st=13, dx=13, xp=65, wpn='ISWD1D6',
    port=True, wanim='S0', ai='XQCMELEE', cat=True)
cre('XQCSKW', 'Skeleton Warrior', 'DN_SKEL', anim=0xEB10, hp=30, ac=5, th=16, lvl=4, st=17, dx=13, co=16, xp=225,
    wpn='ISWD1D8', port=True, wanim='AX', ai='XQCMELEE', cat=True)
cre('XQCSKG', 'Skeleton Guardian', 'DN_SKEL', anim=0xEB10, hp=26, ac=5, th=17, lvl=4, st=15, dx=13, co=14, xp=150,
    wpn='ISWD1D8', port=True, wanim='S0', ai='XQCMELEE', cat=True)
cre('XQCSKP', 'Skeleton Priest', 'DN_SKEL', anim=0xEB10, hp=26, ac=5, th=17, lvl=4, st=13, dx=12, co=14, xp=250,
    wpn='IMAC1D6', ai='XQCSKP', port=True, wanim='MC', loot=1, cat=True)
cre('XQCSMG', 'Skeleton Mage', 'DN_SKEL', anim=0xEB00, hp=18, ac=7, th=19, lvl=4, st=10, dx=14, co=12, xp=250,
    wpn='IMAC1D4', ai='XQCSMG', port=True, loot=1, cat=True)
cre('XQCSKF', 'Skeleton Fiend', 'DN_SKEL', anim=0xEB20, hp=45, ac=3, th=14, att=2, lvl=7, st=17, dx=14, co=16,
    xp=1000, wpn='IMAC1D8', port=True, ai='XQCMELEE', cat=True)
# The two level 9 bosses the owner asked for. Ancient Skeleton Mage: IWD SKELBLAH Burning Skeleton for hp 40, ac 5,
# thac0 15, STR 15, DEX 9, CON 9 and 1500 xp, with level 9 (owner) and one attack because it is unarmed; class mage.
# Its spells use 2nd edition's level 9 wizard slots 4/3/3/2/1: Shield, Magic Missile x2 and Blindness; Adder's Kiss, Ice
# Knife and Horror; Ball Lightning x3; Blacksphere; Enoll Eva's Duplication (owner, 2026-12-29: before, a third Magic
# Missile, a second Blacksphere and Cone of Cold).
# Ancient Skeleton Priest: the mod's Skeleton Priest XQSKPR stats (hp 40, ac 4, thac0 15, level 7, 800 xp) raised to
# level 9 and 1000 xp (owner: level 9); class cleric. It has the allowed undead priest spells at levels 1-3 (Curse,
# Spiritual Hammer, Call Lightning, Prayer); PST's only level 4 and 5 priest spells are cures, which the undead do not get, and
# Raise Dead, which is not a combat spell. Both are [INFERRED] where the source is silent.
cre('XQCSAM', 'Ancient Skeleton Mage', 'DN_SKEL', anim=0xEB00, hp=40, ac=5, th=15, att=1, lvl=9, st=15, dx=9, co=9,
    xp=1500, wpn=None, ai='XQCSAM', port=True, loot=2, items=('SPWI502',), cat=True, cls=1)
cre('XQCSAP', 'Ancient Skeleton Priest', 'DN_SKEL', anim=0xEB10, hp=40, ac=4, th=15, lvl=9, st=14, dx=12, co=14,
    xp=1000, wpn='IMAC1D8', ai='XQCSAP', port=True, wanim='MC', loot=2, items=('BONECHRM',), cat=True, cls=3)

# caster AI: what each caster has memorised, {spell: times} (1xxx priest, 2xxx wizard; the hundreds digit is the spell level).
# attack = cast at the nearest enemy in random order until used up, then it fights by hand; buff = once at the start of
# the fight; heal = on itself under half hp; ally = before the fight, on the fighter who stands beside it (ALLIES). Counts follow the 2nd edition slots for the CRE's level (mage 6: 4/2/2, 7:
# 4/3/2/1, 8: 4/3/3/2, 9: 4/3/3/2/1; priest 6: 3/3/2, 7: 3/3/2/1 plus up to 2/2 for Wisdom), mostly not all of them. The
# Hexer only knows level 2 spells and gets 6 of those in place of her 10 slots of levels 1 to 4.
CASTERS = {
    'XQHEDG': dict(attack={2107: 2, 2115: 1, 2207: 1}, buff={2111: 1}, heal={}, ally={2211: 1}),  # MM, Blindness, Ice Knife, Shield; Strength
    'XQHEDG2': dict(attack={2107: 3, 2207: 1, 2213: 1, 2301: 2, 2405: 1, 2506: 1}, buff={2111: 1}, heal={},
                    ally={2406: 1}),  # + Horror, Ball L., Force M., Fire and Ice; Improved Strength
    'XQXMAG': dict(attack={2107: 2, 2115: 1, 2213: 1, 2308: 1, 2402: 1}, buff={2209: 1}, heal={},
                   ally={2211: 1}),  # MM, Blindness, Horror, Tasha's Laughter, Confusion, Pain Mirror; Strength
    'XQTIFH': dict(attack={2218: 2, 2201: 1, 2202: 1, 2213: 1}, buff={2203: 1}, heal={}),   # Infernal Orb, Adder's Kiss, both Black-Barbed
    'XQWRCL': dict(attack={1103: 1, 1204: 3}, buff={1303: 1}, heal={1102: 2}),              # Curse, Sp. Hammer, Prayer, Cure Light
    'XQRATL': dict(attack={2101: 1, 2107: 2, 2115: 1, 2207: 1}, buff={}, heal={}, pack=True),  # Chromatic Orb, MM, Blindness
    'XQRATH': dict(attack={2101: 1, 2107: 2, 2115: 1, 2207: 2, 2212: 1, 2301: 2}, buff={}, heal={}, pack=True),  # SPELRAT's own
    'XQNECR': dict(attack={2309: 2, 2213: 1, 2201: 2, 2115: 1, 2107: 2}, buff={2304: 1}, heal={}),  # Vampiric Touch, Cloak of Warding
    'XQSKPR': dict(attack={1103: 1, 1204: 3, 1301: 1}, buff={1303: 1}, heal={}, undead=True),  # Curse, Sp. Hammer, Call L., Prayer
    'XQBHMG': dict(attack={2307: 1, 2107: 2, 2207: 1, 2115: 1, 2301: 1, 2305: 1}, buff={2216: 1}, heal={},
                   ally={2211: 1}),  # Hold Undead for Morte, MM, Ice Knife, Blindness, Ball L., Elysium's Tears, Blur; Strength
    'XQBHCL': dict(attack={1301: 1, 1204: 3, 1105: 1}, buff={1303: 1}, heal={1401: 1},
                   ally={1201: 1}),  # Call Lightning, Sp. Hammer, Halo, Prayer, Cure Serious; Aid
    'XQMKM': dict(attack={2107: 2, 2115: 1, 2202: 1, 2301: 1, 2402: 1}, buff={2203: 1}, heal={},
                  ally={2211: 1}),  # MM, Blindness, Black-Barbed Curse, Ball L., Confusion, Black-Barbed Shield; Strength
    'XQMKC': dict(attack={1103: 1, 1204: 2, 1301: 1}, buff={1303: 1}, heal={1401: 1},
                  ally={1201: 1}),  # Curse, Sp. Hammer, Call Lightning, Prayer, Cure Serious; Aid
    'XQTNEC': dict(attack={2309: 2, 2213: 1, 2201: 2, 2115: 1, 2107: 2}, buff={2408: 1}, heal={}),  # the same with Shroud
    'XQHPRI': dict(attack={1103: 1, 1204: 1}, buff={1101: 1}, heal={1202: 2}),              # Curse, Hammer, Blessing, Cure Moderate
    'XQHWIZ': dict(attack={2201: 1, 2107: 2, 2115: 1}, buff={2102: 1}, heal={}),            # Adder's Kiss, MM, Blindness, Armor
    'XQSDMAG': dict(attack={2107: 2, 2115: 1, 2101: 1, 2202: 1, 2301: 1}, buff={2216: 1}, heal={}),  # with Black-Barbed Curse
    'XQTPRI': dict(attack={1103: 1, 1204: 3}, buff={}, heal={}, undead=True),               # Curse, Sp. Hammer
    'XQTMAG': dict(attack={2107: 2, 2101: 1, 2115: 1}, buff={}, heal={}, undead=True),      # MM, Chromatic Orb, Blindness
    'XQCSKP': dict(attack={1103: 1, 1204: 3}, buff={}, heal={}, undead=True),               # Catacombs Skeleton Priest
    'XQCSMG': dict(attack={2107: 2, 2202: 1}, buff={2111: 1}, heal={}, undead=True),        # Catacombs Skeleton Mage: Shield, Black-Barbed Curse
    'XQCSAM': dict(attack={2107: 2, 2115: 1, 2201: 1, 2207: 1, 2213: 1, 2301: 3, 2401: 1},
                   buff={2111: 1, 2504: 1}, heal={}, undead=True),  # Shield, then Enoll Eva's Duplication in the level 5 slot
    'XQCSAP': dict(attack={1103: 1, 1204: 3, 1301: 2}, buff={1303: 1}, heal={}, undead=True),  # Ancient Skeleton Priest: Prayer
}

# Buffs for somebody else ('ally' above, owner, 2026-12-29). They are touch spells, and a caster who starts one in a fight would run
# after a fighter who is running at the party. So they are cast before it: in an ambush during the 3 s in which everybody
# stands still (XQ_HOLD), in the Undersigil while nobody is in sight. The fighter must already stand beside the caster:
# baf_area() puts one there, UNDER_FORM's squads stand that close anyway. The script names the fighter by its death variable
# (CRE 0x280, the creature's code). The fighters are of the FIGHTER class, for which Strength gives the most (1d8).
ALLY_SPELLS = {1201, 2211, 2406}  # Aid, Strength, Improved Strength
ALLIES = {
    'XQHEDG': ('XQBRAV', 'XQPLAB', 'XQPLAD'), 'XQHEDG2': ('XQPLAG', 'XQPLAB', 'XQPLAD', 'XQBRAV'),
    'XQXMAG': ('XQXBRW', 'XQXBRM', 'XQXTHG'), 'XQBHMG': ('XQOROG', 'XQBHTK', 'XQBHGZ'),
    'XQBHCL': ('XQBHTK', 'XQBHGZ', 'XQOROG', 'XQOROE', 'XQBHBA'), 'XQUBM1': ('XQUMRD', 'XQURDR'),
    'XQMKM': ('XQMKF',), 'XQMKC': ('XQMKF',)}
ALLY_REACH = 4   # Range() at which the fighter stands beside the caster
ALLY_STEP = 32   # px between the two in an ambush: inside the 2 cells areagen.spawn_points keeps free round every point

# The spells this mod's casters may have (owner, 2026-12-26: a list to pick from; reasons in research/encounters/caster_spells.md).
# {spell: (use, lowest caster level, highest or None, who)}. who: '' = anybody, 'living' = not the undead, or the creatures it
# belongs to. The 2026-12-26 rows have been cast in game (casters.lua; catacombs.lua for Blacksphere and Cone of Cold); the
# 2026-12-29 additions have not been cast by a creature in game yet. check_spells() stops the build at anything else.
SPELL_LIST = {
    1103: ('attack', 1, None, ''), 1204: ('attack', 3, None, ''), 1301: ('attack', 5, None, ''),      # Curse, Hammer, Lightning
    2107: ('attack', 1, None, ''), 2115: ('attack', 1, None, ''),                                     # Magic Missile, Blindness
    2101: ('attack', 1, 5, ''),  # Chromatic Orb: from level 6 it knocks out, from 7 it paralyses for up to 100 s
    2201: ('attack', 3, None, ''), 2207: ('attack', 3, None, ''), 2213: ('attack', 3, None, ''),      # Adder's K., Ice Knife, Horror
    2218: ('attack', 3, None, ('XQTIFH',)), 2212: ('attack', 3, None, ('XQRATL', 'XQRATH')),          # Infernal Orb, Swarm Curse
    2301: ('attack', 5, None, ''), 2309: ('attack', 5, None, ('XQNECR', 'XQTNEC')),                            # Ball Lightning, Vampiric T.
    2402: ('attack', 7, None, ''), 2405: ('attack', 7, None, ''),                                     # Confusion, Force Missiles
    2401: ('attack', 7, None, ('XQCSAM',)), 2502: ('attack', 9, None, ('XQCSAM',)),                  # Blacksphere, Cone of Cold
    1101: ('buff', 1, None, 'living'), 1201: ('buff', 3, None, 'living'),                             # Blessing, Aid
    2102: ('buff', 1, None, 'living'), 2216: ('buff', 3, None, ''), 2408: ('buff', 7, None, ''),      # Armor, Blur, Shroud
    1102: ('heal', 1, None, 'living'), 1202: ('heal', 3, None, 'living'),                             # Cure Light, Moderate
    # Owner-approved 2026-12-29 (without Desert Hell, 2505: banned the same day). The level 6-9
    # minimums are the engine's level gates (12/14/16/18).
    1105: ('attack', 1, None, ''), 1303: ('buff', 5, None, ''),
    1401: ('heal', 7, None, 'living'), 1501: ('heal', 9, None, 'living'), 1601: ('heal', 11, None, 'living'),
    2111: ('buff', 1, None, ''), 2202: ('attack', 3, None, ''), 2203: ('buff', 3, None, ''),
    2209: ('buff', 3, None, ''), 2211: ('buff', 3, None, ''), 2304: ('buff', 5, None, ''),
    2305: ('attack', 5, None, ''), 2307: ('attack', 5, None, 'living'), 2308: ('attack', 5, None, ''),
    2406: ('buff', 7, None, ''), 2504: ('buff', 9, None, ('XQCSAM',)),
    2506: ('attack', 9, None, ''), 2602: ('buff', 12, None, ''), 2604: ('attack', 12, None, ''),
    2701: ('attack', 14, None, ''), 2702: ('attack', 14, None, ''), 2704: ('buff', 14, None, ''),
    2705: ('attack', 14, None, ''), 2802: ('attack', 16, None, ''), 2803: ('attack', 16, None, ''),
    2805: ('attack', 16, None, ''), 2902: ('attack', 18, None, ''), 2905: ('attack', 18, None, ''),
    2909: ('attack', 18, None, ''), 2912: ('attack', 18, None, '')}
ONCE = {1103, 1105, 2115, 2307, 2308}  # one is enough: Curse, Halo, Hold Undead and Tasha's last, and so does Blindness (60 s)

# No second Blindness, Horror or Confusion at somebody who already has it (STATE.IDS).
STATE_OF = {2115: 'STATE_BLIND', 2213: 'STATE_PANIC', 2402: 'STATE_CONFUSED', 2805: 'STATE_BLIND'}


SPELL_USE = ('attack', 'buff', 'heal', 'ally')


def check_spells(res, c, lvl):
    """What is wrong with this caster's spells, by SPELL_LIST."""
    bad = []
    if c.get('ally') and not c.get('to'):
        bad.append(f'{res}: a buff for an ally, but no fighter for it in ALLIES')
    for use in SPELL_USE:
        for sp, n in c.get(use, {}).items():
            if sp not in SPELL_LIST:
                bad.append(f'{res}: spell {sp} is not on SPELL_LIST')
                continue
            u, lo, hi, who = SPELL_LIST[sp]
            if use == 'ally' and sp not in ALLY_SPELLS:
                bad.append(f'{res}: {sp} cannot be cast on somebody else (ALLY_SPELLS)')
            if u != ('buff' if use == 'ally' else use):
                bad.append(f'{res}: {sp} is a spell for {u}, not {use}')
            if lvl < lo or hi and lvl > hi:
                bad.append(f'{res}: {sp} does not fit level {lvl}')
            if who == 'living' and c.get('undead') or isinstance(who, tuple) and res not in who:
                bad.append(f'{res}: {sp} is not for this creature')
            if sp in ONCE and n > 1:
                bad.append(f'{res}: {sp} more than once')
            if sp == 2102 and C[res]['ac'] <= 6:
                bad.append(f'{res}: Armor gives AC 6, it has {C[res]["ac"]} already')
    return bad


# Spells whose blast hits everyone near the target, the caster too: the smallest Range() at which it is cast. Blast radius
# in 16x12 px search cells (PST:EE Forever docs/SPELL_AREAS.md: 120, 60 and 72 px), plus room for a target that walks up
# during the cast. Every other spell in CASTERS takes one target or only foes. A new area spell needs a row here.
SELF_HIT = {1301: 12, 2207: 8, 2405: 8, 2410: 8, 2902: 12}  # Call Lightning 7.5 cells, Ice Knife 3.75, Force Missiles 4.5,
#                                                             Elemental Strike 4.5, Conflagration 7.5

# Touch spells (range 1 in pst_spells.csv): Spell walks up to the target first, so they wait until a foe is this close.
REACH = 3  # Range() of a foe in melee reach
# Fire and Ice hits everybody near its target but the caster (SPELL_AREAS.md), so it waits until the caster has nobody left
# in sight to hurt. NumCreatureGT counts the creatures in the line of sight.
ALONE = {2506}
# Hold Undead (owner, 2026-12-29) is aimed only at the party's undead, by name: Morte and Vhailor are GENERAL.IDS UNDEAD in
# their CREs, the Nameless One is HUMANOID [VERIFIED: cre_full.csv]. It holds 1 to 3 undead round its target, whichever side
# they are on (SPELL_AREAS.md), so no undead caster may have it, nor one who comes with undead (the necromancers).
PARTY_UNDEAD = {2307: ('Morte', 'Vhail')}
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
# gate: None | 'night' | lowest level band | 'murder' (only while Murder is above MURDER; before that the group is not in the
# draw at all, so nothing takes its place). The lore line is the reason the group is on a Hive street.
VARIANTS = 3
SECOND = {6: 0.0, 7: 0.25, 8: 0.5, 9: 0.75}  # chance of a second boss, if the flavour has a second-boss pool
GROW = {6: 0, 7: 0, 8: 1, 9: 2}               # rank and file added on top of the flavour's size roll (sizes one lower since 2026-12-26: owner)
MURDER = 12  # the game's own Mercykillers attack from here on: GlobalGT("Murder","GLOBAL",12) in DMERKIL1-3 [VERIFIED: global_values.csv]
ONLY9 = {6: 0, 7: 0, 8: 0, 9: 1}            # the stronger groups: fewer of them, one more only at 9+ (owner, 2026-12-26)
MAXN = 10                                     # 12 spawn points per map (areagen); keep a margin


def fl(boss=(), pool=(), size=(3, 3), second=None, name='', grow=None, always=(), casters=None):
    """One flavour of a group. second: None = same pool as boss, () = never a second boss. grow: GROW override.
    always: pool that gives exactly one creature on top of the rest. casters: at most this many; a caster too many becomes the
    first creature of the pool, which must not be one."""
    return dict(boss=list(boss), pool=list(pool), size=size, second=list(boss if second is None else second),
                name=name, grow=grow or GROW, always=list(always), casters=casters)


def grp(gid, name, w, gate, *flavours):
    return dict(id=gid, name=name, w=w, gate=gate, flavours=list(flavours))


G = [
    grp(1, 'Cutthroats', 12, None,
        fl([('XQKNIF', 1, 6)], [('XQCUT', 3, 6), ('XQBRAV', 1, 6)], (2, 3), second=())),
    # Hive knife gangs: PST's own Hive Thugs (THUGB1A...) [VERIFIED: AR0400.INI angry_thug sections]
    grp(2, 'Collectors', 8, None,
        fl([('XQBRAV', 1, 6)], [('XQCOLL', 3, 6), ('XQBRAV', 1, 6)], (2, 3), second=())),
    # Collectors sell bodies to the Dustmen; a living one is a corpse not yet collected [INFERRED from PST's Collectors]
    grp(3, 'Hedge wizard', 10, None,
        fl([('XQHEDG', 3, 6, 8), ('XQHEDG2', 2, 8)], [('XQBRAV', 2, 6), ('XQPLAB', 2, 6), ('XQPLAD', 2, 6),
                                                   ('XQPLAG', 2, 8)], (1, 2), second=[('XQHEDG', 1, 6)], grow=ONLY9,
           name='animated armour'),
        # fire elementals left out for now (owner, 2026-12-18)
        fl([('XQHEDG', 3, 6, 8), ('XQHEDG2', 2, 8)], [('XQBRAV', 1, 6), ('XQELES', 3, 6), ('XQELEL', 1, 9)], (1, 2),
           second=(), grow=ONLY9, name='earth'),
        fl([('XQHEDG', 3, 6, 8), ('XQHEDG2', 2, 8)], [('XQBRAV', 1, 6), ('XQELAS', 3, 6), ('XQELAL', 1, 9)], (1, 2),
           second=(), grow=ONLY9, name='air')),
    # a hireling wizard guarded by animated armour or by bound elementals of one kind; Sigil has doors to every plane
    # [INFERRED; port test types 7000/e000 VERIFIED, research/technical/animation_system/port_test.md]
    grp(5, 'Xaositects', 8, None,
        fl([('XQXMAG', 2, 6), ('XQXTFM', 1, 6), ('XQXTFF', 1, 6)], [('XQXBRW', 2, 6), ('XQXBRM', 2, 6), ('XQXTHG', 2, 6), ('XQXBRU', 1, 7)], (2, 2), grow=ONLY9)),
    # Xaositects squat in the Hive [VERIFIED: In the Cage p. 100, p. 113]; led by a chaos caster or a tiefling blade
    grp(6, 'Rat swarm', 8, None,
        fl([('XQWRAT', 3, 6), ('XQWRCL', 1, 7)], [('XQRAT', 6, 6), ('XQWRAT', 1, 7)], (4, 6),
           second=[('XQWRCL', 1, 6), ('XQWRAT', 1, 6)], always=[('XQRATL', 1, 6, 7), ('XQRATH', 1, 8)], grow=ONLY9)),
    # cranium rats and wererats of the Hive [VERIFIED: PST CREs RAT, WERERAT]; the wererat priest is our idea [INFERRED]
    # 7 (Dustman renegade), 10 (Fiend broker), 12 (Foundry golem) dropped by the owner 2026-12-18
    grp(8, 'Shadows', 8, 'night', fl([], [('XQSHAD', 1, 6)], (2, 2))),
    grp(9, 'Ghouls', 6, 'night', fl([], [('XQGHOU', 1, 6), ('XQGHOF', 1, 6)], (2, 3))),
    # PST ghouls of both sexes (GHOUL2, GHOULF) in the Catacombs [VERIFIED: pst_bodies.csv 0xF019, 0xF01A]
    # 11 (Otyugh) dropped by the owner 2026-12-18: the otyugh sprite is off the allowed list
    grp(13, 'Yuan-ti flesh traders', 5, 7,
        fl([('XQYUAN', 1, 7), ('XQYUAE', 1, 8)], [('XQYUAN', 1, 7), ('XQCUT', 2, 7)], (1, 1),
           second=(), grow=ONLY9)),
    # 4 (Aoskar faithful) dropped by the owner 2026-12-18
    grp(14, 'Tieflings', 8, None,
        fl([('XQTIFH', 1, 6), ('XQTIFB', 1, 6)], [('XQTIFM', 1, 6), ('XQTIFF', 1, 6)], (2, 2), grow=ONLY9)),
    # tieflings are everywhere in Sigil and PST has them in the Lower Ward and the Buried Village
    # [VERIFIED: PST CREs LWTIEFM, LWTIEFF, BVTIEFM, BVTIEFF]; a street gang of them is our idea [INFERRED]
    grp(15, 'Necromancer', 7, None,
        fl([('XQNECR', 1, 6)], [('XQSKM', 3, 6), ('XQSKEL', 2, 6), ('XQSKW', 2, 7), ('XQSKF', 1, 8)], (2, 2), grow=ONLY9,
           second=[('XQSKPR', 1, 7)])),
    # a necromancer with risen skeletons and a skeleton priest [INFERRED; PST skeletons DN_SKEL VERIFIED]
    grp(16, 'Bounty hunters', 8, None,
        fl([('XQOROE', 1, 6), ('XQOROC', 2, 7)], [('XQOROG', 3, 6), ('XQOROE', 1, 7)], (1, 2), second=(), grow=ONLY9,
           name='orog band'),
        fl([('XQBHMG', 1, 6), ('XQBHCL', 1, 6), ('XQOROC', 1, 8)],
           [('XQOROG', 3, 6), ('XQOROE', 1, 7), ('XQBHTK', 2, 6), ('XQBHBA', 1, 6), ('XQBHGZ', 1, 7)], (1, 2), grow=ONLY9,
           name='mixed company')),
    # someone in Sigil put a price on the Nameless One's head; hired orogs and planar sellswords collect
    # [INFERRED; PST Thokola, Bariaur, Githzerai bodies VERIFIED: pst_bodies.csv]
    grp(17, 'Mercykillers', 12, 'murder',
        fl([], [('XQMKF', 3, 6), ('XQMKM', 1, 6), ('XQMKC', 1, 6)], (1, 2), always=[('XQMKF', 1, 6)],
           grow={6: 0, 7: 1, 8: 2, 9: 3}, casters=2)),  # two casters at most (owner, 2026-12-30)
    # the faction that hunts criminals comes for a murderer (owner, 2026-12-30); the three in the Smoldering Corpse Bar turn on
    # him at the same count [VERIFIED: DMERKIL1-3]; hunting him in the street is our idea [INFERRED]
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
    out = [r for r in out if r]
    if f['casters'] is not None:
        spare = [i for i, r in enumerate(out) if C[r]['ai'] in CASTERS][f['casters']:]
        for i in spare:
            out[i] = f['pool'][0][0]
    return out[:MAXN]


# ------------------------------------------------------------------ the Mausoleum
# Strahan Runeshadow raises the interred (STRDIARY, DGSPIRIT); the game gives him skeleton workers in every crypt. AR0208.INI and
# AR0209.INI spawn them, one section each: `spec` = "is one with this SPECIFIC alive?", asked while GLOBAL 0208_Respawn is 1.
# The area script sets that back to 0 only when a creature with every one of the game's numbers (21, 90-99, 103-115) is there,
# so each of those must stay in use; ours beyond them start at 200 (SPECIFIC.IDS ends at 197, PLACED_ID is 250). The
# game uses 108 and 115 twice, so its second 108 and its first trap skeleton never came; here every one has its own number.
# (section of the game, kept as it is) or (CRE, SPECIFIC, x, y, facing). The crypts are in walking order from the door.
TOMB = {'AR0208': dict(var='0208_Respawn', groups=[
    ('Crypt 8: the workers', ['0208sk8', '0208sk9', '0208sk10', '0208sk11', ('SKELW1', 200, 1745, 1480, 12),
                              ('SKELW5', 201, 1860, 1450, 4)]),
    ('Junction: giant skeleton', ['0208gisk']),
    ('Crypts 1 to 3: armed skeletons', [('XQTSKS', 21, 3668, 549, 0), ('XQTSKA', 90, 3569, 688, 12),
                                        ('XQTSKS', 91, 3762, 698, 4), '0208sk4', ('SKELW1', 202, 3640, 620, 14)]),
    ('Crypt 7: skeleton mage', [('XQTMAG', 103, 213, 2205, 8), ('XQTSKS', 110, 345, 1955, 0),
                                ('XQTSKA', 111, 330, 2137, 6), ('XQTSKS', 104, 495, 2042, 4)]),
    ('Crypt 12: guardians', [('XQTGUS', 98, 2668, 2164, 4), ('XQTSKA', 203, 2454, 2106, 2),
                             ('XQTSKS', 109, 2336, 2076, 0), ('XQTGUA', 99, 2730, 2121, 4)]),
    ('Crypt 9: ghast', [('XQTGHA', 93, 3091, 1112, 14), ('XQTSKA', 94, 3271, 1169, 14), '0208sk7']),
    ('Crypts 5 and 6: skeleton priest', [('XQTPRI', 112, 1927, 3008, 6), ('XQTGUA', 105, 2102, 3126, 4),
                                         ('XQTGUS', 113, 2242, 2993, 14), ('XQTSKS', 106, 1958, 3114, 8),
                                         ('XQTSKA', 204, 2030, 3050, 6)]),
    ("Strahan's door: necromancer, giant skeleton and guardians", ['0208gisk2', ('XQTNEC', 208, 540, 3080, 14),
                                                                  ('XQTGUS', 205, 700, 3010, 14),
                                                      ('XQTGUA', 206, 690, 3100, 14)])],
    trap=[('XQTSKS', 207, 3992, 2220, 14), ('XQTSKA', 116, 4222, 2216, 2), ('XQTSKS', 117, 3880, 2801, 10),
          ('XQTSKA', 118, 4095, 2801, 6)]),
        'AR0209': dict(var='0209_Respawn', groups=[
    ('Inner sanctum: with Strahan', ['skel1', 'skel2', ('XQTFND', 91, 968, 763, 6), ('XQTGUA', 92, 823, 906, 8),
                                     ('XQTPRI', 93, 670, 779, 10), ('XQTFND', 94, 535, 665, 12)])], trap=[])}
TOMB_NEEDS = {'AR0208': {21, *range(90, 100), *range(103, 119)}, 'AR0209': {21, *range(90, 95)}}
TOMB_KEPT = {'0208sk8': 107, '0208sk9': 108, '0208sk10': 96, '0208sk11': 97, '0208gisk': 114, '0208sk4': 92, '0208sk7': 95,
             '0208gisk2': 115, 'skel1': 21, 'skel2': 90}

# ------------------------------------------------------------------ Hive casters
# The respawning Hive Thugs are INI sections with cre_file = thugb1a ... thugb1g. The engine takes a random entry when cre_file is
# a list (CSpawn::ExecuteSpawn), so four times the thug and once each caster makes one in three a caster. Everything else
# in the section (place, facing, SPECIFIC, respawn variable, script) stays, and so counts for them too.
HIVE = ['AR0100', 'AR0200', 'AR0300', 'AR0400']
HIVE_CRE = ['XQHPRI', 'XQHWIZ']
HIVE_THUGS = 4  # to one of each caster

# ------------------------------------------------------------------ Tenement of Thugs
# Component 12, AR0403. Its 28 ARE actors include seven SDVET (one is SDSENTRY) and fifteen SDTHUG. Besides the game's own
# Starved Dog Mage, the two veterans at 1041,2000 (0403GANG gives the spot SPECIFIC 64) and 4289,1980 become XQSDMAG,
# as before. In the main fight (the cluster of Barking Thugs around 694-1116, 1907-2097) one Barking Thug at 1086,2062
# (SPECIFIC 62) becomes a mage and three at 694,2046, 737,2078 and 1076,2028 become recruits; the thug at 1116,2079
# (SPECIFIC 61) stays, because 0403GANG's group barks hang on it. The two rooms' groups of six are now mixed: the
# warehouse's upper-left room has one mage, one Barking Thug and four recruits; the bottom-right building's left room has
# two mages and four recruits. Sybil at 1494,2062 becomes XQSYBIL. The ARE positions are the clean game's ([VERIFIED:
# are.py AR0403, editor map 2026-12-28]); the group spots are the same empty rooms as before.
TENEMENT = {'AR0403': dict(
    replace=[('SDVET', 'XQSDMAG', 1041, 2000, 64), ('SDVET', 'XQSDMAG', 4289, 1980, 0),
             ('SDTHUG2', 'XQSDMAG', 1086, 2062, 62),
             ('SDTHUG1', 'XQSDREC', 694, 2046, 0), ('SDTHUG2', 'XQSDREC', 737, 2078, 0),
             ('SDTHUG3', 'XQSDREC', 1076, 2028, 0),
             ('SYBIL', 'XQSYBIL', 1494, 2062, 0)],
    groups=[('XQSDMAG', [(2232, 2250, 14)]),
            ('XQSDTHG', [(2180, 2080, 6)]),
            ('XQSDREC', [(2120, 2060, 14), (2215, 2150, 14), (2290, 2245, 6), (2165, 2140, 14)]),
            ('XQSDMAG', [(3576, 2238, 0), (3640, 2154, 0)]),
            ('XQSDREC', [(3688, 2010, 0), (3672, 2070, 0), (3496, 2226, 0), (3624, 2202, 0)])])}

# ------------------------------------------------------------------ Dustman casters
# Component 13: one in three of the generic Dustmen that respawn in the Mortuary and the Hive is a level 1 wizard or
# priest instead; the guards (Dustman Guard 7 hp, Gate Guard 8 hp, a plain Dustman 4) are level 2 casters. Each group
# lists the game's templates that are the same creature in everything we carry over (name, body, dialogue, stats, items,
# faction and team; checked against cre_full.csv at build time). The caster is copied from the first template, so it
# keeps that name, dialogue, items, body and gender. Only its class, level and memorised spells change. The game's own
# Dustman script stays in the default slot and still talks, patrols, runs under half hp and fights by hand once the spells
# are gone; our script (baf_dust_caster) sits above it, takes the AttackedBy/Help turn before it and casts while spells
# are left. Same arrangement as the Hive casters. DUST_INI is every generic Dustman section in those areas (AR0300's
# nine are the game's orphan sections; they cost nothing and would work if another mod ever spawned them).
DUST_GROUPS = [
    # (the game's generic templates, mage, priest, caster level)
    (('DUSTMB', 'DUSTMB2', 'DUSTMB3', 'DUSTMB4', 'DUSTMB5', 'DUSTMB6'), 'XQDM1', 'XQDP1', 1),  # open-air male
    (('DUSTFB', 'DUSTFB2', 'DUSTFB3'), 'XQDM2', 'XQDP2', 1),                                   # open-air female
    (('0201MD1', '0203MD1', '0203MD2', '0203MD3'), 'XQDM3', 'XQDP3', 1),                       # Mortuary robed male
    (('0203FD1', '0203FD2'), 'XQDM4', 'XQDP4', 1),                                             # Mortuary robed female
    (('DUSTMBAR', 'DUSTMBR2', 'DUSTMBR3', 'DUSTMBR4', 'DUSTMBR5'), 'XQDM5', 'XQDP5', 1),      # Gathering Dust bar male
    (('DUSTFBAR', 'DUSTFBR2', 'DUSTFBR3'), 'XQDM6', 'XQDP6', 1),                               # Gathering Dust bar female
    (('0201GD1', '0201GD2'), 'XQDM7', 'XQDP7', 2),                                             # Dustman Guard
    (('DUSTHGG',), 'XQDM8', 'XQDP8', 2),                                                       # Dustman Gate Guard
]
DUST_INI = {
    'AR0100': ['DUSTMB'],
    'AR0200': ['DUSTHGG', 'DUSTMB', 'DUSTMB2', 'DUSTMB4', 'DUSTMB5', 'DUSTMB6', 'DUSTFB2', 'DUSTFB3'],
    'AR0201': ['0201GD1', '0201GD2', '0201MD1'],
    'AR0203': ['0203FD1', '0203FD2', '0203MD1', '0203MD2', '0203MD3'],
    'AR0205': ['DUSTFBAR', 'DUSTFBR2', 'DUSTFBR3', 'DUSTMBAR', 'DUSTMBR2', 'DUSTMBR3', 'DUSTMBR4', 'DUSTMBR5'],
    'AR0300': ['DUSTMB', 'DUSTMB2', 'DUSTMB3', 'DUSTMB4', 'DUSTMB5', 'DUSTMB6', 'DUSTFB', 'DUSTFB2', 'DUSTFB3'],
}
# Two of the six generic Dustmen placed in AR0200 (a third) are fixed casters; the other ARE actors keep their face.
DUST_ARE = {
    'AR0200': [
        ('DUSTMB', 'XQDM1', 1149, 2990),  # male, mage
        ('DUSTFB', 'XQDP2', 1166, 3208),  # female, priest
    ],
}
DUST = {t: (m, p) for ts, m, p, _ in DUST_GROUPS for t in ts}
DUST_CRE = [r for _, m, p, _ in DUST_GROUPS for r in (m, p)]
DUST_LEVEL = {r: lvl for _, m, p, lvl in DUST_GROUPS for r in (m, p)}
DUST_AREAS = sorted(DUST_INI)
DUST_CSV = os.path.join(ROOT, 'research', 'creatures', 'planescape', 'cre_full.csv')


def dust_creatures():
    """Add the Dustman caster variants to C and CASTERS, with the templates' own stats (cre_full.csv)."""
    rows = {r['cre'].upper(): r for r in csv.DictReader(open(DUST_CSV, encoding='utf-8'))}
    same = ('long_name', 'animation_id', 'dialog', 'hp_max', 'ac_natural', 'thac0', 'attacks', 'xp',
            'equipped', 'items', 'saves', 'faction', 'team', 'alignment', 'class')
    for templates, mage, priest, lvl in DUST_GROUPS:
        t0 = templates[0].upper()
        r = rows[t0]
        for t in templates[1:]:
            x = rows[t.upper()]
            for k in same:
                if x[k] != r[k]:
                    raise SystemExit(f'DUST_GROUPS: {t} and {t0} differ in {k}; they cannot share a caster')
        for res, cls, attack, heal in ((mage, 1, {2107: lvl}, {}),
                                       (priest, 3, {1103: 1}, {1102: 1} if lvl >= 2 else {})):
            cre(res, r['long_name'], t0, hp=int(r['hp_max']), ac=int(r['ac_natural']), th=int(r['thac0']),
                att=int(r['attacks']), lvl=lvl, xp=int(r['xp']), keep=True, ai=res, dust=dict(cls=cls))
            CASTERS[res] = dict(attack=attack, buff={}, heal=heal)


dust_creatures()

# ------------------------------------------------------------------ Collector mages
# Component 14. The generic Collectors that respawn in the Hive streets are the game's COLLECTH in 22 INI sections
# (AR0100, AR0101, AR0300 and AR0400) [VERIFIED: research/planescape/areas/spawn_index.csv]. This component makes each
# of them one of three random level 2 mages. They keep the template's name, body (the Collector's robe, 0xF005), colour,
# items, saves, dialogue (DCOLLECH) and empty script slots; only the class, level and the combat script with its memorised
# spells change. Level 2 wizard slots are two first-level spells (the same 2nd edition table as the other casters).
# AR0103C's quest guards (COLLECT, script 0109RAIL) and the named Collectors in the ARE files are not touched.
COLL_AREAS = ['AR0100', 'AR0101', 'AR0300', 'AR0400']
COLL_TPL = 'COLLECTH'
COLL_MAGES = [
    ('XQCMAG', dict(attack={2107: 2}, buff={}, heal={})),                 # two Magic Missiles
    ('XQCMG2', dict(attack={2101: 1, 2115: 1}, buff={}, heal={})),       # Chromatic Orb, Blindness
    ('XQCMG3', dict(attack={2107: 1}, buff={2102: 1}, heal={})),         # Armor, then Magic Missile
]
COLL_CRE = [r for r, _ in COLL_MAGES]


def collector_creatures():
    """Add the three Collector mage variants, with the template's own stats."""
    rows = {r['cre'].upper(): r for r in csv.DictReader(open(DUST_CSV, encoding='utf-8'))}
    r = rows[COLL_TPL]
    for res, spells in COLL_MAGES:
        cre(res, r['long_name'], COLL_TPL, hp=int(r['hp_max']), ac=int(r['ac_natural']), th=int(r['thac0']),
            att=int(r['attacks']), lvl=2, xp=int(r['xp']), keep=True, ai=res, coll=dict(cls=1, int=16))
        CASTERS[res] = spells


collector_creatures()

# ------------------------------------------------------------------ Catacombs
# Component 15. AR1402 and AR1403 are empty crypts. A block on top of BALDUR.BCS (as the editor's placed enemies have) puts
# their dead in once (global XQ_CAT_<area>). The ARE files stay as they are: Gibberlings3's EE Fixpack gives both an area
# script, and a visited area is read from the save, where a changed ARE never arrives. The spots are clear of the trap regions and verified walkable with
# editor_data.walkable [VERIFIED: are.py AR1402/AR1403, editor map 2026-12-28].
# AR1404's three cranium rat actors become Skeleton Fiends at the same spots and facings. AR1400's Varg INI sections
# keep everything (place, specific, team, varg script) and their cre_file becomes a list: 5 times Varg, once each of
# the Catacombs Skeleton, Warrior, Priest, Mage and the Large Shadow, so half the Varg spawns field one of them instead
# [owner: the old 12 Varg list was too rare and weird, 2026-12-30; the owner first asked for the Vargouilles to be
# replaced sometimes]. The two orphan Varg sections take the list too, but they are not in critters and never spawn.
# Moved on 2026-12-30: walkable ground reaches under the black round these maps, and the first spots of AR1402 were in it.
CAT_SPAWN = {
    'AR1402': [('XQCSHD', 560, 790, 8), ('XQCSHD', 820, 920, 8), ('XQCSAP', 870, 760, 6)],
    'AR1403': [('XQCSAM', 520, 920, 0), ('XQCSKP', 745, 920, 0), ('XQCSKG', 660, 1060, 0),
               ('XQCSKW', 560, 1000, 0), ('XQCSKW', 720, 1120, 0), ('XQCSKW', 800, 1060, 0)],
}
CAT_ARE_REPLACE = [('AR1404', 'RAT', 'XQCSKF', 765, 1100, 12), ('AR1404', 'RAT', 'XQCSKF', 955, 880, 4),
                   ('AR1404', 'RAT', 'XQCSKF', 600, 890, 10)]
CAT_VARG_POOL = ['XQCSKM', 'XQCSKW', 'XQCSKP', 'XQCSMG', 'XQCSHD']
CAT_VARG_KEEP = 5
CAT_AREAS = ['AR1400', 'AR1402', 'AR1403', 'AR1404']
CAT_CRE = [r for r, c in C.items() if c['cat']]

# ------------------------------------------------------------------ Trash Warrens thugs
# Component 16, AR0108. The 23 Trash Warrens Thugs (TWTHUG1A..X) are ARE actors with the game's cluster scripts and
# dialogue. Six of them, at fixed spots with no specific script, become one of three new types, two of each; the other
# 17, Bish and the Collectors stay as they are. The new ones keep the thug template's team, faction, alignment and ARE
# dialogue. Their stats: the mage (18 hp, ac 8, thac0 20, 250 xp) follows the mod's level 4 Skeleton Mage XQTMAG; the
# priest (20 hp, ac 8, thac0 18, 250 xp) is the Hive Priest XQHPRI at level 4, with 2nd edition's level 4 priest thac0;
# the brute (36 hp, ac 6, thac0 15, 350 xp) is the mod's Bariaur Bounty Hunter XQBHBA at level 5 (stats from PST's
# BARIA, hp/ac/thac0/xp as XQBHBA). Level 4 mage and priest slots are 3/2: the mage has Blur, 2 Magic Missiles,
# Blindness and Ice Knife; the priest has Blessing, Curse, 2 Spiritual Hammers and Cure Light Wounds.
TRASH_ARE = {'AR0108': [
    ('TWTHUG1C', 'XQTWMG', 826, 576),    # cluster CMP1, by the two talkers
    ('TWTHUG1L', 'XQTMPR', 2199, 1480),  # cluster CMP4
    ('TWTHUG1A', 'XQTMBR', 3663, 2764),  # cluster CMP5
    ('TWTHUG1I', 'XQTWMG', 4112, 2475),  # cluster CMP6
    ('TWTHUG1K', 'XQTMPR', 4119, 2527),  # cluster CMP6
    ('TWTHUG1B', 'XQTMBR', 630, 1736),   # the three-thug cluster at the bottom
]}
TRASH_CRE = ['XQTWMG', 'XQTMPR', 'XQTMBR']
# Buried Village: each of the three Village Thug INI spawn sections (bvthug1..3) can be a Village Mage instead, one
# time in three (cre_file = bvthugN,bvthugN,xqvmag). It is the Trash Warrens Mage's twin on the game's BVTHUG1 template,
# so it keeps the village thugs' dialogue (DTHUGS1, via keepdlg) and the INI's own scripts. The three placed village
# thugs (BVTHUG5..7) are ARE actors and stay thugs.
VILLAGE_CRE = ['XQVMAG']
VILLAGE_THUGS = {'AR0109': ['bvthug1', 'bvthug2', 'bvthug3']}
TRASH_ALL = TRASH_CRE + VILLAGE_CRE
cre('XQTWMG', 'Trash Warrens Mage', 'TWTHUG1A', anim=0xF005, hp=18, ac=8, th=20, lvl=4, st=9, dx=14, co=10, xp=250,
    wpn='IDAG1D4', ai='XQTWMG', loot=2, colors=[20, 31, 31, 7], tw=dict(cls=1, int=16))
# The Hive male/female colour rows are hair, main clothing, skin, accent. Red hair (64), the Trash thugs' brown
# clothing (77 and 199), Hive skin (41).
cre('XQTMPR', 'Trash Warrens Priest', 'TWTHUG1A', anim=0xF03E, hp=20, ac=8, th=18, lvl=4, st=12, dx=10, co=12, xp=250,
    wpn='IMAC1D6', ai='XQTMPR', loot=1, colors=[64, 77, 41, 199], tw=dict(cls=3, wis=16))
# The brute uses the Bariaur race and monster general type (BARIA) on the thug template, so it stays in the thugs' team.
cre('XQTMBR', 'Trash Warrens Brute', 'TWTHUG1A', anim=0xF056, hp=36, ac=6, th=15, lvl=5, st=16, dx=11, co=16, xp=350,
    wpn='POLEARM', ai='XQTMBR', loot=1, colors=[91, 41, 130, 6], race=73, gen=255, tw=True)
cre('XQVMAG', 'Village Mage', 'BVTHUG1', anim=0xF005, hp=18, ac=8, th=20, lvl=4, st=9, dx=14, co=10, xp=250,
    wpn='IDAG1D4', ai='XQVMAG', loot=2, colors=[20, 31, 31, 7], tw=dict(cls=1, int=16), keepdlg=True)
CASTERS['XQTWMG'] = dict(attack={2107: 2, 2115: 1, 2207: 1}, buff={2216: 1}, heal={})   # Blur, MM x2, Blindness, Ice Knife
CASTERS['XQTMPR'] = dict(attack={1103: 1, 1204: 2}, buff={1101: 1}, heal={1102: 1})     # Blessing, Curse, Hammer x2, Cure Light
CASTERS['XQVMAG'] = dict(attack={2107: 2, 2201: 1, 2207: 1}, buff={2111: 1}, heal={})   # Shield, MM x2, Adder's Kiss, Ice Knife

# ------------------------------------------------------------------ Ravel's Maze
# Component 17, AR0610. The maze's wandering trigits (the 5min_tree_spawn sections trig7..trig19) are the game's
# TRIGIT. Each section's cre_file becomes 22 trigits and two of the six new creatures, so a spawn is new one time in twelve;
# the pairs take turns over the 13 sections. One of each of the six also stands at a place of its own, once per save
# (RAVEL_ONCE; owner, 2026-12-31. Before that it was one spawn in four and nobody placed). The intro
# cutscene trigits (trig1..trig6) and the Ravel/Nameless story trigits (htrig1, htrig2, ftrig) stay as they are.
# rav=True keeps these out of the ambushes.
# The four full elementals use the complete BG2/IWD elementals' own stats; the mod's ambush elementals
# (XQELEL, XQELAL) were lowered for the ambush level bands. Sources (the game stats are VERIFIED against the files;
# the magma one is from the book):
#   Fire   BG2 ELFIR01  hp 96 ac 2 thac0 9, 1 attack, level 12, 6000 xp, STR 9, FIREELEM 3d8.
#   Air    BG2 ELAIR01  hp 96 ac 2 thac0 9, 1 attack, level 12, 7000 xp, STR 19, ELAIR 1d20 (2D10 here: PST's dice list).
#   Earth  IWD ELEMEART hp 84 ac 2 thac0 9, 1 attack, level 12, 6000 xp, STR 9, EELEM 4d8 (2D10 here).
#   Water  IWD ELEMWAT  hp 84 ac 2 thac0 9, 1 attack, level 12, 6000 xp, STR 9, WELEM 4d8 (2D10 here).
#   Magma  Planescape Monstrous Compendium Appendix III p.69 (PDF) / printed 68, Magma Paraelemental: 8 HD, AC 3,
#          THAC0 13, 1 attack 3d6, 8 HD 3000 xp, level 8, L, neutral. 8 HD at IWD's 7 hp/HD = 56 hp [INFERRED].
#          Its heat aura is left out, like the mound's entangle: PST has no such spell.
#   Mound  IWD SSHAMB    hp 70 ac 0 thac0 9, 2 attacks, level 11, 9000 xp, STR 17 DEX 9 CON 20, SHMBLR 2d8, fire 100 cold 50
#          electricity 100. CON 14 here: it is a FIGHTER by its template, and at 20 the engine would add about 55 hp. Its
#          entangle/suffocation is left out (research/creatures/iwd_64_mappings_draft.md: no PST equivalent).
# Magma uses the IWD fire sprite (MELF 0xE24C) and Earth the IWD earth sprite (MELE 0xE24B), as the owner asked.
cre('XQRMFE', 'Fire Elemental', 'THUGV1', anim=0x7310, hp=96, ac=2, th=9, lvl=12, st=9, dx=9, co=9, xp=6000,
    wpn='IMAC3D8', race=47, gen=255, port=True, ai='XQRMLEE', rav=True)
cre('XQRMAE', 'Air Elemental', 'THUGV1', anim=0x7320, hp=96, ac=2, th=9, lvl=12, st=19, dx=9, co=9, xp=7000,
    wpn='IMAC2D10', race=47, gen=255, port=True, ai='XQRMLEE', rav=True)
cre('XQRMEE', 'Earth Elemental', 'THUGV1', anim=0xE24B, hp=84, ac=2, th=9, lvl=12, st=9, dx=9, co=9, xp=6000,
    wpn='IMAC2D10', race=47, gen=255, port=True, ai='XQRMLEE', rav=True)
cre('XQRMWE', 'Water Elemental', 'THUGV1', anim=0xE24D, hp=84, ac=2, th=9, lvl=12, st=9, dx=9, co=9, xp=6000,
    wpn='IMAC2D10', race=47, gen=255, port=True, ai='XQRMLEE', rav=True)
cre('XQRMMA', 'Magma Elemental', 'THUGV1', anim=0xE24C, hp=56, ac=3, th=13, lvl=8, st=9, dx=9, co=9, xp=3000,
    wpn='IMAC3D6', race=47, gen=255, port=True, ai='XQRMLEE', rav=True)
cre('XQRSHM', 'Shambling Mound', 'THUGV1', anim=0x7302, hp=70, ac=0, th=9, att=2, lvl=11, st=17, dx=9, co=14,
    xp=9000, wpn='IMAC2D8', race=47, gen=255, port=True, ai='XQRMLEE', rav=True)
RAVEL = {'AR0610': ['trig7', 'trig8', 'trig9', 'trig10', 'trig11', 'trig12', 'trig13', 'trig14', 'trig15',
                    'trig16', 'trig17', 'trig18', 'trig19']}
RAVEL_KEEP = 22  # trigit entries in each cre_file list
RAVEL_POOL = ['XQRSHM', 'XQRMFE', 'XQRMMA', 'XQRMWE', 'XQRMAE', 'XQRMEE']
RAVEL_PICK = 2   # how many of the pool are in one section's list
# In dead ends and bends of the maze, 600 px or more apart, and away from Ravel, the portals, the intro cutscenes and the shadows.
RAVEL_ONCE = {'AR0610': dict(global_name='XQ_RAVEL_PLACED',
                             spots=[('XQRMFE', 1500, 1400, 8), ('XQRMAE', 1900, 900, 8), ('XQRMWE', 3150, 900, 0),
                                    ('XQRSHM', 3350, 1500, 4), ('XQRMMA', 3900, 2050, 4), ('XQRMEE', 3250, 2500, 4)])}


def ravel_list(i):
    """What the i-th wandering section picks from, besides the trigits."""
    n = len(RAVEL_POOL)
    return [RAVEL_POOL[(RAVEL_PICK * i + k) % n] for k in range(RAVEL_PICK)]


RAVEL_AREAS = sorted(RAVEL)
RAVEL_CRE = [r for r, c in C.items() if c['rav']]

# ------------------------------------------------------------------ Alley of Dangerous Angles
# Component 18, AR0301. Krystall (good gang) and Rotten William (bad gang) are level 6 instead of level 4, with the
# same body, dialogue and death variable, and one-use PST charms in the inventory that their override script uses in a
# fight. Base game stats: KRYSTALL and RWILL are level 4, hp 22, ac 7, thac0 17, 200 xp, str 16 dex 9 con 16
# [VERIFIED: cre_full.csv / cre.py]. The new numbers are our buff [INFERRED]: level 6 (owner asked for two more levels),
# 30 hp, ac 6, thac0 15, 300 xp. Their own weapons and loot stay (keep=True). The charms are PST items:
#   Bone Charm: +2 AC and +2 AC vs crushing, +15% crushing resistance, 120 s.
#   Corpse Fly Charm: casts Swarm Curse (SPWI212) at a point (range 100), the game's own swarm spell.
#   Blood Charm: heals 18 hp.  Clot Charm: heals 9 hp, +5% slashing and +10% piercing resistance.
#   Heart Charm: heals 27 hp, removes fatigue, +10% slashing and +20% piercing resistance.
#   Murk: the small bottle, casts Blacksphere (SPWI401) at a point (range 30).
#   Adder's Tear: casts Adder's Kiss (SPWI201) at a target (range 150).
# Their scripts use each item once: Krystall at once (Bone), under half hp (Blood) and at the nearest foe (Corpse Fly);
# William under a third, half and two-thirds hp (Heart, Blood, Clot) and at the nearest foe (Murk and Adder's Tear).
# Krystall is a fighter like William: without a class the engine adds no constitution bonus to her hp, and the two
# leaders would otherwise be 30 and 42 hp in the game for the same table value.
# One in four of each gang's INI spawn sections can be a mage instead: Razor Angel Mage (Hive dweller male body,
# Razor Angel colours) and Darkalley Shiv Mage (Townie Wizard body, Darkalley Shiv colours). They are level 2 wizards,
# neutral until attacked like the rest of the gang, and keep the sections' general and default scripts. Their own
# override script only casts, then the gang scripts fight by hand. The Razor Angel Mage has Magic Missile and
# Blindness; the Darkalley Shiv Mage has Shield and Magic Missile. base game gang members:
# GAThug/BATHUG level 1, 10 hp, ac 8, thac0 19, 35 xp [VERIFIED: cre_full.csv].
ALLEY = 'AR0301'
ALLEY_LEADERS = [('KRYSTALL', 'XQKRYST', 675, 650), ('RWILL', 'XQRWILL', 2465, 1876)]
ALLEY_GANGS = [('GAThug', 'XQRAMAG'), ('BAThug', 'XQDAMAG')]  # INI cre_file prefix, mage
ALLEY_SECTIONS = {'GAThug': 17, 'BAThug': 16}  # cre_file sections in the clean AR0301.INI [VERIFIED: spawn_index]
ALLEY_GOOD = {'XQKRYST', 'XQRAMAG'}  # general 8, good, answers Good_Angry; the bad side is the rest
cre('XQKRYST', 'Krystall', 'KRYSTALL', hp=30, ac=6, th=15, lvl=6, xp=300, ai='XQKRYST', keep=True,
    keepdlg=True, keepname=True, keepdv=True, items=('BONECHRM', 'BLOOCHRM', 'CFLYCHRM'), alley=dict(cls=2))
cre('XQRWILL', 'Rotten William', 'RWILL', hp=30, ac=6, th=15, lvl=6, xp=300, ai='XQRWILL', keep=True,
    keepdlg=True, keepname=True, keepdv=True, items=('HEARCHRM', 'BLOOCHRM', 'CLOTCHRM', 'MURK', 'ADDRTEAR'), alley=True)
# Razor Angels wear [16, 19, 39, 200] on the Hive Thug body (0xF006); Darkalley Shivs wear [10, 15, 40, 197].
cre('XQRAMAG', 'Razor Angel Mage', 'GATHUG', anim=0xF03E, hp=10, ac=8, th=20, lvl=2, xp=65, ai='XQRAMAG',
    keep=True, keepdlg=True, keepdv=True, colors=[16, 19, 39, 200], alley=dict(cls=1, int=16))
cre('XQDAMAG', 'Darkalley Shiv Mage', 'BATHUG', anim=0xF05C, hp=10, ac=8, th=20, lvl=2, xp=65, ai='XQDAMAG',
    keep=True, keepdlg=True, keepdv=True, colors=[10, 15, 40, 197], alley=dict(cls=1, int=16))
CASTERS['XQRAMAG'] = dict(attack={2107: 1, 2115: 1}, buff={}, heal={})  # Magic Missile and Blindness
CASTERS['XQDAMAG'] = dict(attack={2107: 1}, buff={2111: 1}, heal={})    # Shield, then Magic Missile
ALLEY_AREAS = [ALLEY]
ALLEY_CRE = [r for r, c in C.items() if c['alley']]
# (item, local flag, target, extra triggers); one use per fight, the rest of the gang scripts still run below.
ALLEY_KRYST_ITEMS = [
    ('BONECHRM', 'XQ_KRY_BONE', 'Myself', ()),
    ('BLOOCHRM', 'XQ_KRY_BLOOD', 'Myself', ('HPPercentLT(Myself,50)',)),
    ('CFLYCHRM', 'XQ_KRY_FLY', 'NearestEnemyOf(Myself)',
     ('LOS(NearestEnemyOf(Myself),40)', '!StateCheck(NearestEnemyOf(Myself),STATE_INVISIBLE)')),
]
ALLEY_WILL_ITEMS = [
    ('HEARCHRM', 'XQ_WILL_HEART', 'Myself', ('HPPercentLT(Myself,35)',)),
    ('BLOOCHRM', 'XQ_WILL_BLOOD', 'Myself', ('HPPercentLT(Myself,50)',)),
    ('CLOTCHRM', 'XQ_WILL_CLOT', 'Myself', ('HPPercentLT(Myself,65)',)),
    ('MURK', 'XQ_WILL_MURK', 'NearestEnemyOf(Myself)',
     ('LOS(NearestEnemyOf(Myself),40)', '!StateCheck(NearestEnemyOf(Myself),STATE_INVISIBLE)')),
    ('ADDRTEAR', 'XQ_WILL_ADDER', 'NearestEnemyOf(Myself)',
     ('LOS(NearestEnemyOf(Myself),40)', '!StateCheck(NearestEnemyOf(Myself),STATE_INVISIBLE)')),
]

# ------------------------------------------------------------------ Undersigil
# Component 19, AR2000. The game's area script swaps in one of six spawn scripts (AR2000A/B/C or AR2000EA/EB/EC) on
# each visit. AR2000CH picks the A/B/C set once AR0901_Visited is 1 (after Carceri), otherwise the EA/EB/EC set; each
# script creates its waves at fixed points and then advances Spawn_Set, a variable of the area AR2000 and not a GLOBAL one (0 -> 1 -> 2 -> 0), and swaps AR2000 back.
# Sources: AR2000.BCS, AR2000CH.BCS, AR2000A/B/C.BCS and AR2000EA/EB/EC.BCS in pstee_clean, read with scripts.py dump
# (VERIFIED, 2026-12-29). The fixed points are the game's own and are checked against editor_data.walkable for every
# creature offset. The component replaces those six scripts only; the six placed ARE actors and the horse are untouched.
UNDER = 'AR2000'
UNDER_AREAS = [UNDER]
UNDER_SPOTS = {
    # (x, y) of the seven blocks in AR2000A / AR2000EA, the seven in AR2000B / AR2000EB and the six in AR2000C / AR2000EC.
    'A': [(2143, 392), (2266, 1396), (3567, 923), (4040, 1724), (3360, 2780), (1799, 2012), (1342, 2492)],
    'B': [(2436, 856), (3160, 668), (3244, 1746), (4280, 2378), (2644, 3144), (504, 2314), (1307, 1664)],
    'C': [(2032, 1141), (3003, 950), (2733, 1895), (2366, 2668), (1682, 2962), (522, 1730)],
}
UNDER_SCRIPTS = {
    'AR2000A': dict(spots='A', next=1, deep=True),
    'AR2000B': dict(spots='B', next=2, deep=True),
    'AR2000C': dict(spots='C', next=0, deep=True),
    'AR2000EA': dict(spots='A', next=1, deep=False),
    'AR2000EB': dict(spots='B', next=2, deep=False),
    'AR2000EC': dict(spots='C', next=0, deep=False),
}
# Creature offsets from the chosen spawn point, by squad size. Every offset is inside a 32-pixel radius of a walkable
# point; check.py tests every generated position.
UNDER_FORM = {
    1: [(0, 0)],
    2: [(-24, -10), (24, 10)],
    3: [(-30, -12), (0, 14), (30, -12)],
    4: [(-30, -14), (-10, 14), (10, -14), (30, 14)],
    5: [(0, 0), (-32, -16), (32, -16), (-32, 16), (32, 16)],
    6: [(-32, -16), (0, -16), (32, -16), (-32, 16), (0, 16), (32, 16)],
}
# (name, weight, first band, last band, only in the post-Carceri scripts, creature codes in spawn order)
# Bands are party level (LevelPartyGT: average, highest class) <=6, 7, 8, 9+. The old Undersigil creatures (WORM, GEHERLX, GLABREZX) stay in the pools:
# they are the game's own spawns and use its 2000CATI script. The glabrezu only appears after Carceri, as in the clean game.
# Rebalanced 2026-12-30: the game's own squads average 360 hp and 25,000 xp per point, and the way in is from the Clerk's
# Ward, where the owner's saves have the Nameless One at level 9-11 and the party at 8 on average. The first tables averaged
# 128 hp, so the squads grew with the level and the worms and Trelons came back in number.
UNDER_ENCOUNTERS = [
    ('Worms', 9, 6, 9, False, ['WORM'] * 4),
    ('Worm nest', 7, 8, 9, False, ['WORM'] * 6),
    ('Trelons', 9, 6, 7, False, ['GEHERLX'] * 3),
    ('Trelon pack', 9, 8, 9, False, ['GEHERLX'] * 6),
    ('Glabrezu', 6, 9, 9, True, ['GLABREZX']),
    ('Black beetle swarm', 7, 6, 7, False, ['XQBBET'] * 6),
    ('Copper beetle swarm', 6, 6, 7, False, ['XQCBEET'] * 5),
    ('Mixed beetle swarm', 5, 6, 9, False, ['XQBBET'] * 3 + ['XQCBEET'] * 3),
    ('Rhinoceros beetles', 7, 8, 9, False, ['XQRHINO'] * 2),
    ('Lizardman patrol', 7, 6, 7, False, ['XQLIZM'] * 3 + ['XQLIZE'] * 2),
    ('Lizardman shaman band', 5, 7, 7, False, ['XQLIZM'] * 2 + ['XQLIZE'] * 2 + ['XQLIZS']),
    ('Lizardman warband', 7, 8, 9, False, ['XQLIZE'] * 3 + ['XQLIZB'] * 2 + ['XQLIZS']),
    ('Orog patrol', 5, 7, 7, False, ['XQUORO'] * 2 + ['XQUOROE'] * 2),
    ('Orog warband', 6, 7, 9, False, ['XQUOROC'] + ['XQUOROE'] * 3 + ['XQUORO'] * 2),
    ('Fire salamanders', 5, 7, 7, False, ['XQSALF'] * 3),
    ('Frost salamanders', 5, 7, 7, False, ['XQSALC'] * 3),
    ('Fire salamander pack', 6, 8, 9, False, ['XQSALF'] * 5),
    ('Frost salamander pack', 6, 8, 9, False, ['XQSALC'] * 5),
    ('Minotaurs', 4, 7, 7, False, ['XQMINO'] * 2),
    ('Minotaur herd', 7, 8, 9, False, ['XQMINO'] * 4),
    ('Human raiders', 6, 6, 7, False, ['XQURDR'] * 4),
    ('Human band, male leaders', 5, 7, 9, False, ['XQUBM1', 'XQUCL1', 'XQUMRD', 'XQUMRD', 'XQURDR', 'XQURDR']),
    ('Human band, female leaders', 5, 7, 9, False, ['XQUBM2', 'XQUCL2', 'XQUMRB', 'XQUMRB', 'XQURDR', 'XQURDR']),
]
# The marilith is a boss: one per save, at a place of her own in the wide tunnel to the south-east, once the party's average level is 9
# (owner, 2026-12-31; before that a random squad on any point, visit after visit). XQUBOSS is XQUMELEE without the clean-up of old waves.
UNDER_ONCE = [('XQ_UNDER_MARI', 'LevelPartyGT(8)', [('XQMARI', 3700, 3150, 6)])]
# Kept built and installed (CRE, sprite, scripts), but left out of the spawn tables for now.
UNDER_UNUSED = ('XQDEMO', 'XQMINL')
# Ported monsters from BG2:EE / IWD:EE. Stats are the source creatures' (VERIFIED against cre_full.csv and cre.py:
# DEMOGOR2 Demogorgon, DEMOSUM1 Marilith, ORC05/ORC06/RORCL01 orogs, BEETBOMB/BEETLEG/BEETRHIN beetles,
# SALAMAND/FROSTSAL salamanders, MIN8013/MINLRD minotaurs, LM1HWAX/LM2HWNA/LIZKING/LMSHAM1 lizard men); the weapons
# are the mod's PST generic items with the source dice where a die from the PST list matches. Lizardmen draw the axe,
# halberd or club layers of their IWD bodies with wanim (AX/HB/CL). Resource names and stats checked by check.py.
# All of them need an ai of this component: the default XQMELEE is compiled by the ambushes only, and walks up to Player1.
cre('XQDEMO', 'Demogorgon', 'THUGV1', anim=0x1300, hp=290, ac=-12, th=-8, att=5, lvl=25, st=25, dx=20, co=22, xp=36000,
    wpn='IMAC1D6', race=62, gen=255, port=True, loot=5, ai='XQUMELEE', under=True)
cre('XQUORO', 'Orog', 'THUGV1', anim=0xE700, hp=26, ac=5, th=16, lvl=3, st=17, dx=12, co=16, xp=150, wpn='ISWD1D8',
    race=47, gen=255, port=True, loot=1, ai='XQUMELEE', under=True)
cre('XQUOROE', 'Orog Elite', 'THUGV1', anim=0xE710, hp=34, ac=4, th=15, lvl=4, st=18, dx=12, co=17, xp=250,
    wpn='ISWD1D10', race=47, gen=255, port=True, loot=1, ai='XQUMELEE', under=True)
cre('XQUOROC', 'Orog Chieftain', 'THUGV1', anim=0xE720, hp=50, ac=3, th=13, att=2, lvl=7, st=18, dx=12, co=14,
    xp=1200, wpn='ISWD2D8', race=47, gen=255, port=True, loot=3, ai='XQUMELEE', under=True)
cre('XQBBET', 'Black Beetle', 'THUGV1', anim=0xE220, hp=16, ac=4, th=19, lvl=2, st=9, dx=9, co=9, xp=120,
    wpn='ISWD1D12', race=47, gen=255, port=True, loot=1, ai='XQUMELEE', under=True)
cre('XQCBEET', 'Copper Beetle', 'THUGV1', anim=0xE200, hp=24, ac=3, th=17, lvl=1, st=9, dx=9, co=9, xp=120,
    wpn='IMAC3D6', race=47, gen=255, port=True, loot=1, ai='XQUMELEE', under=True)
cre('XQRHINO', 'Rhinoceros Beetle', 'THUGV1', anim=0xE230, hp=84, ac=2, th=12, att=2, lvl=12, st=20, dx=9, co=9,
    xp=4000, wpn='ISWD2D8', race=47, gen=255, port=True, loot=2, ai='XQUMELEE', under=True)
cre('XQSALF', 'Fire Salamander', 'THUGV1', anim=0xE900, hp=56, ac=5, th=13, att=2, lvl=8, st=9, dx=9, co=9, xp=2000,
    wpn='IDAG1D8', race=47, gen=255, port=True, loot=2, ai='XQUMELEE', under=True)
cre('XQSALC', 'Frost Salamander', 'THUGV1', anim=0xE910, hp=56, ac=2, th=13, att=2, lvl=8, st=9, dx=9, co=9, xp=2000,
    wpn='IDAG1D8', race=47, gen=255, port=True, loot=2, ai='XQUMELEE', under=True)
cre('XQMINO', 'Minotaur', 'THUGV1', anim=0xE070, hp=45, ac=6, th=9, att=2, lvl=6, st=18, dx=9, co=9, xp=3000,
    wpn='ISWD2D8', race=47, gen=255, port=True, loot=2, ai='XQUMELEE', under=True)
cre('XQMINL', 'Minotaur Lord', 'THUGV1', anim=0xE070, hp=142, ac=-5, th=5, att=3, lvl=20, st=19, dx=16, co=18,
    xp=6000, wpn='ISWD1D12', race=47, gen=255, port=True, loot=3, ai='XQUMELEE', under=True)
cre('XQLIZM', 'Lizardman', 'THUGV1', anim=0xE510, hp=15, ac=5, th=19, att=2, lvl=2, st=18, dx=9, co=9, xp=250,
    wpn='ISWD1D10', wanim='AX', race=47, gen=255, port=True, loot=1, ai='XQUMELEE', under=True)
cre('XQLIZE', 'Lizardman Elite', 'THUGV1', anim=0xE500, hp=33, ac=4, th=16, att=2, lvl=5, st=18, dx=13, co=13,
    xp=900, wpn='ISWD2D8', wanim='HB', race=47, gen=255, port=True, loot=1, ai='XQUMELEE', under=True)
cre('XQLIZB', 'Lizardman Brute', 'THUGV1', anim=0xE520, hp=63, ac=3, th=13, att=2, lvl=8, st=19, dx=13, co=13,
    xp=2500, wpn='IDAG2D10', race=47, gen=255, port=True, loot=2, ai='XQUMELEE', under=True)
cre('XQLIZS', 'Lizardman Shaman', 'THUGV1', anim=0xE500, hp=30, ac=4, th=17, att=2, lvl=5, st=17, dx=13, co=13,
    xp=1200, wpn='IMAC2D8', wanim='CL', ai='XQLIZS', race=47, gen=255, port=True, loot=2, cls=3, under=True)
# Resistances and immunities as the marilith at the Pillar (XQBMAR): see GEAR. CON 14, so the engine adds no hp.
cre('XQMARI', 'Marilith', 'THUGV1', anim=0xE020, hp=120, ac=-9, th=7, att=5, lvl=14, st=19, dx=18, co=14, xp=23000,
    wpn='ISWD1D8', race=62, gen=255, port=True, loot=4, ai='XQUBOSS',
    items=('MIRIMAG', 'FEATHER'), under=True)
# The Undersigil's own people. Bodies: the battlemages are the Merchant (0xF02A) and the Harlot (0xF037, UCHO1; no casting art, so
# she casts stiffly), both bare-handed, so a crushing weapon (owner, 2026-12-30; before that the upper-class townies), the raider the thug
# (0xF006), the thug boss (0xF054) or bariaur (0xF056), and male/female tieflings (0xF055/0xF053). Clothes are black
# (PAL32 row 5) or dark grey (row 197). Stats are ours [INFERRED], kept near PST's Hive thug and Thug Boss range:
# the mod's level 2 Hive thug is hp 16 ac 8 thac0 19, a level 4 raider hp 26 ac 5 thac0 16, a level 6 marauder
# hp 44 ac 4 thac0 14 with two attacks, a level 9 battlemage hp 36 ac 7 thac0 18 and a level 6 cleric hp 30 ac 6
# thac0 17. XP of these and the lizardmen (2026-12-31) follows the Trelon next to them (hp 55, 21 damage a round, 1400 xp). Templates CHOSMAGE and AOLA give the mage and priest classes and casting art; BVTIEF/AOLA are not used as
# bodies because the look follows the chosen merchant / harlot / tiefling animation (the female ones are in FEMALE_BODIES).
cre('XQUBM1', 'Undersigil Battlemage', 'CHOSMAGE', anim=0xF02A, hp=36, ac=7, th=18, lvl=9, st=9, dx=15, co=13,
    xp=2500, wpn='IMAC1D4', ai='XQUBM1', loot=2, colors=[9, 197, 40, 5], under=True)
cre('XQUBM2', 'Undersigil Battlemage', 'CHOSMAGE', anim=0xF037, hp=36, ac=7, th=18, lvl=9, st=9, dx=15, co=13,
    xp=2500, wpn='IMAC1D4', ai='XQUBM2', loot=2, colors=[7, 197, 40, 5], under=True)
cre('XQUCL1', 'Undersigil Cleric', 'AOLA', anim=0xF055, hp=30, ac=6, th=17, lvl=6, st=13, dx=12, co=14, xp=1000,
    wpn='IMAC1D8', ai='XQUCL1', loot=2, colors=[6, 5, 40, 197], race=64, under=True)
cre('XQUCL2', 'Undersigil Cleric', 'AOLA', anim=0xF053, hp=30, ac=6, th=17, lvl=6, st=13, dx=12, co=14, xp=1000,
    wpn='IMAC1D8', ai='XQUCL2', loot=2, colors=[7, 5, 41, 197], race=64, under=True)
cre('XQURDR', 'Undersigil Raider', 'THUGV1', hp=26, ac=5, th=16, lvl=4, st=16, dx=14, co=14, xp=175,
    wpn='ISWD1D8', loot=1, colors=[41, 5, 40, 197], ai='XQUMELEE', under=True)
cre('XQUMRD', 'Undersigil Marauder', 'GANGLDR', hp=44, ac=4, th=14, att=2, lvl=6, st=17, dx=14, co=15, xp=1200,
    wpn='ISWD2D8', loot=2, colors=[93, 5, 40, 197], ai='XQUMELEE', under=True)
cre('XQUMRB', 'Undersigil Marauder', 'BARIA', hp=46, ac=5, th=15, att=2, lvl=6, st=17, dx=12, co=16, xp=1200,
    wpn='POLEARM', loot=2, colors=[91, 5, 130, 197], ai='XQUMELEE', under=True)
# Level 9 wizard slots are 4/3/3/2/1, all in use. The two battlemages differ: he throws force, frost and meteors behind Blur and
# makes the marauder beside him stronger, she curses, scares and confuses behind Shroud of Shadows. The clerics differ too.
CASTERS['XQUBM1'] = dict(attack={2107: 3, 2115: 1, 2207: 1, 2301: 2, 2305: 1, 2405: 2, 2506: 1}, buff={2216: 1}, heal={},
                         ally={2211: 1})  # MM, Blindness; Ice Knife, Blur, Strength; Ball L., Elysium's Tears; Force M.; Fire and Ice
CASTERS['XQUBM2'] = dict(attack={2107: 3, 2115: 1, 2201: 1, 2202: 1, 2213: 1, 2301: 2, 2308: 1, 2402: 1, 2506: 1},
                         buff={2408: 1}, heal={})  # MM, Blindness; Adder's K., B.-B. Curse, Horror; Ball L., Tasha's; Confusion, Shroud; Fire and Ice
CASTERS['XQUCL1'] = dict(attack={1103: 1, 1204: 2, 1301: 1}, buff={1303: 1}, heal={1102: 1})  # Curse, Hammer x2, Lightning, Prayer, Cure Light
CASTERS['XQUCL2'] = dict(attack={1105: 1, 1204: 2, 1301: 1}, buff={1101: 1}, heal={1102: 1})  # Halo in place of Curse, and Blessing
CASTERS['XQLIZS'] = dict(attack={1103: 1, 1204: 3}, buff={1303: 1}, heal={1102: 1})  # Prayer for the band around him, no Call Lightning on them
UNDER_CRE = [r for r, c in C.items() if c['under']]
UNDER_AI = sorted({c['ai'] for c in C.values() if c['under'] and c['ai'] in CASTERS})

# ------------------------------------------------------------------ Curst
# Component 20, Curst town and prison (AR0700, AR0701, AR0702). A fixed quarter of the generic Curst Guard actors
# (0700GUAR / 0701GUAR / 0702GARD) become level 9 mage officers; a fixed quarter of the town Curst Thugs (CRSTTHG
# family in AR0700/AR0701) become level 6 mages. The ARE actor cannot roll at runtime, so the quarter is fixed, as the
# Trash Warrens component does (decisions.md). The gate guards (0700GRD1/2), the tavern's pimp and Poth, the Vhailor
# section and the two existing Trias guards keep their roles and are not in the random sets. Curst Gone and Carceri
# (AR0900, AR0901, AR3015, AR3016) are left alone: their guards and thugs belong to the executions and the
# administration scenes.
# Stats are the mod's level 9 wizard (XQHEDG2 / XQUBM1: hp 36, ac 7, thac0 18) and level 6 wizard (XQHEDG:
# hp 24, ac 8, thac0 19, 400 xp) benchmarks. The captain is the game's CRSTCAPT (hp 65, ac 1, thac0 11, sword and
# RNDTRE03 kept) turned into a level 12 cleric with 1 attack; 5000 xp, since the game's 1675 is half of what one of its own
# guards pays (3250). The Officer pays what the guard in its place did, 3250 (2026-12-31). The Officer is the
# upper-class townie male (0xF040) and the Mage the Merchant (0xF02A, the Curst merchant's body). Both use the
# Curst brown and dark grey palette: hair 7, cloth 77, second cloth 197; the Officer's skin is PAL32 row 41 (row 39
# looked too brown, owner 2026-12-30), the Mage's is still row 39. The captain is the Curst Guard
# body (0xF009) in grey armour: colours 85 in all four key ramps; that body has no casting animation.
# Every new Curst creature keeps the template's dialogue (keepdlg) and, for the guards, its death variable
# (keepdv), so Help("CrstGrd") still finds the officers and the captain. Their own override script is the combat
# script; the actor's general and default scripts stay in their slots for patrol, Die() globals and melee. The
# officer/captain/mage CRE default is 0702GARD for the ones made by CreateCreature near Trias (those have no ARE
# actor above them); on an ARE actor the actor's default script wins.
CURST_ARE = {
    'AR0700': [
        ('CRSTGRD', 'XQCOFF', 2534, 1494), ('CRSTGRD', 'XQCOFF', 622, 1655), ('CRSTGRD', 'XQCOFF', 402, 443),
        ('CRSTTHG', 'XQCRMA', 1941, 649), ('CRSTTHG2', 'XQCRMB', 1838, 1000), ('CRSTTHG5', 'XQCRMC', 1722, 827),
    ],
    'AR0701': [
        ('CRSTGRD', 'XQCOFF', 3934, 1629), ('CRSTGRD', 'XQCOFF', 902, 2682),
        ('CRSTTHG5', 'XQCRMC', 3369, 1835),
    ],
    'AR0702': [
        ('CRSTGRD', 'XQCCAP', 4227, 846),  # the captain takes the post of the two guards in front of Vhailor
        ('CRSTGRD', 'XQCOFF', 2208, 760), ('CRSTGRD', 'XQCOFF', 1828, 1863),
        ('CRSTGRD', 'XQCOFF', 1158, 2281), ('CRSTGRD', 'XQCOFF', 629, 1645),
        ('CRSTGRD', 'XQCOFF', 1579, 1960), ('CRSTGRD', 'XQCOFF', 1634, 2307),
        ('CRSTGRD', 'XQCOFF', 1147, 2888), ('CRSTGRD', 'XQCOFF', 2259, 1163),
        ('CRSTGRD', 'XQCOFF', 2116, 958), ('CRSTGRD', 'XQCOFF', 1156, 2982),
        ('CRSTGRD', 'XQCOFF', 191, 2090),
    ],
}
# The other guard in front of Vhailor, and the two more removed from that section (all three get XQCRSGON).
CURST_GONE = {'AR0702': [('CRSTGRD', 4177, 806), ('CRSTGRD', 3894, 741), ('CRSTGRD', 3894, 851)]}
# Near the two existing guards above Trias's cage: one more guard and two officers, once per save.
CURST_ADD = {'AR0702': dict(global_name='XQ_CURST_AR0702',
                            spots=[('XQCOFF', 2860, 2340, 8), ('XQCOFF', 2860, 2480, 8), ('CRSTGRD', 2730, 2417, 8)])}
CURST_AREAS = sorted(set(CURST_ARE) | set(CURST_GONE) | set(CURST_ADD))
cre('XQCOFF', 'Curst Officer', 'CRSTGRD', anim=0xF040, hp=36, ac=7, th=18, lvl=9, st=9, dx=15, co=13, xp=3250,
    wpn='IDAG1D4', ai='XQCOFF', loot=2, colors=[7, 77, 41, 197], keepdlg=True, keepdv=True, dflt='0702GARD',
    curst=dict(cls=1, int=16))
cre('XQCCAP', 'Curst Guard Captain', 'CRSTCAPT', hp=65, ac=1, th=11, lvl=12, xp=5000, ai='XQCCAP', keep=True,
    keepdlg=True, keepdv=True, items=('AXMAG', 'SPPR601'), colors=[85, 85, 85, 85], dflt='0702GARD', curst=dict(cls=3, wis=16))
for _res, _tpl in (('XQCRMA', 'CRSTTHG'), ('XQCRMB', 'CRSTTHG2'), ('XQCRMC', 'CRSTTHG3')):
    cre(_res, 'Curst Mage', _tpl, anim=0xF02A, hp=24, ac=8, th=19, lvl=6, st=9, dx=14, co=10, xp=400,
        wpn='IDAG1D4', ai=_res, loot=2, colors=[7, 77, 39, 197], keepdlg=True, dflt='0702GARD',
        curst=dict(cls=1, int=16))
CURST_CRE = [r for r, c in C.items() if c['curst']]
CASTERS['XQCOFF'] = dict(attack={2107: 2, 2115: 1, 2201: 1, 2207: 1, 2213: 1, 2301: 2, 2308: 1, 2402: 1,
                                 2405: 1, 2506: 1}, buff={2111: 1}, heal={})
CASTERS['XQCCAP'] = dict(attack={1103: 1, 1204: 2, 1301: 1, 1105: 1}, buff={1101: 1, 1201: 1, 1303: 1},
                         heal={1401: 2, 1501: 1, 1601: 1})
for _res in ('XQCRMA', 'XQCRMB', 'XQCRMC'):
    CASTERS[_res] = dict(attack={2107: 2, 2115: 1, 2207: 1}, buff={2111: 1}, heal={})

# ------------------------------------------------------------------ Wererat shamans
# Component 21, the Warrens of Thought (AR1600). The 22 generic wererats that the [wererats] group spawns are the game's
# WRAT01..WRAT10 (hp 25, AC 6, THAC0 17, level 4, 270 xp, dialogue DWERERAT). Each of their sections keeps its SPECIFIC,
# team, general and default scripts and its spawn point; only cre_file gets one more choice, so one in four is a Wererat
# Shaman. The two named guards in [guards] (wererat8/9: Shad and Raimon, DShad/DRaimon) are left alone. Sources:
# AR1600.INI sections wererat1..7 and 12..26 (VERIFIED, pstee_clean); WERERAT/WRAT01 CRE fields (VERIFIED).
# The shaman is the game's wererat made a level 4 priest (2e slots 3/2: Blessing, Curse, Cure Light Wounds and two
# Spiritual Hammers), with blue clothing: the wererat body has one recolourable ramp, its hood, set to PAL32 row 69
# (blue). Its own override script only casts while the game's wererat AI has made it hostile; the actor's own scripts
# stay for patrol, call for help and the fight by hand once the spells are spent. Stats stay the game's.
WRAT = 'AR1600'
WRAT_AREAS = [WRAT]
# section number -> SPECIFIC number in AR1600.INI (wererat8/9 are the named guards and not in this table)
WRAT_SHM = {1: 21, 2: 90, 3: 91, 4: 92, 5: 93, 6: 94, 7: 95, 12: 103, 13: 104, 14: 105, 15: 106, 16: 107,
            17: 108, 18: 109, 19: 110, 20: 111, 21: 112, 22: 113, 23: 114, 24: 115, 25: 116, 26: 117}
cre('XQWSHM', 'Wererat Shaman', 'WERERAT', hp=25, ac=6, th=17, lvl=4, xp=270, keep=True, ai='XQWSHM', keepdlg=True,
    colors=[77, 31, 31, 69], wshm=dict(cls=3, wis=16))
CASTERS['XQWSHM'] = dict(attack={1103: 1, 1204: 2}, buff={1101: 1}, heal={1102: 1})  # Blessing, Curse, 2 Hammers, Cure Light
WRAT_CRE = [r for r, c in C.items() if c['wshm']]
WRAT_AI = sorted({c['ai'] for c in C.values() if c['wshm'] and c['ai'] in CASTERS})

# ------------------------------------------------------------------ Wererat mages
# Component 22, Lothar's dungeon (AR0508). Ten WERERAT actors guard the den (script 0508WRAT); three of them are
# replaced by XQWRMG at their existing places and keep the actor's 0508WRAT script, DWERERAT dialogue and items. Same
# wererat body and stats (hp 25, AC 6, THAC0 17, 270 xp), class 1 mage, INT 16, level 5, red clothing (PAL32 row 64
# on the body's single ramp). Level 5 wizard slots are 4/2/1: Shield, Magic Missile x2 and Blindness; Adder's Kiss and
# Black-Barbed Curse; Ball Lightning. The override only casts while the game's 0508WRAT script has made the mage
# hostile; that script stays in the actor slot for the alert, patrol, help and melee. The three chosen spots are
# actors 0, 4 and 8 in the clean ARE order (three of ten, a quarter rounded up). Sources: AR0508.ARE actors and
# 0508WRAT.BCS (VERIFIED, pstee_clean); WERERAT/WRAT01 CRE fields (VERIFIED).
WRMG = 'AR0508'
WRMG_AREAS = [WRMG]
WRMG_ARE = [('WERERAT', 'XQWRMG', 1584, 3055), ('WERERAT', 'XQWRMG', 1006, 3084), ('WERERAT', 'XQWRMG', 991, 3494)]
cre('XQWRMG', 'Wererat Mage', 'WERERAT', hp=25, ac=6, th=17, lvl=5, xp=270, keep=True, ai='XQWRMG', keepdlg=True,
    colors=[77, 31, 31, 64], wrmg=dict(cls=1, int=16))
CASTERS['XQWRMG'] = dict(attack={2107: 2, 2115: 1, 2201: 1, 2202: 1, 2301: 1}, buff={2111: 1}, heal={})
WRMG_CRE = [r for r, c in C.items() if c['wrmg']]
WRMG_AI = sorted({c['ai'] for c in C.values() if c['wrmg'] and c['ai'] in CASTERS})

# ------------------------------------------------------------------ Baator and the Outlands
# Component 23, AR1000, AR1001, AR1100 and AR1101. AR1000CH hands Baator to one of four spawn scripts on each visit: AR1000DA/DB while
# Annah or Fall-from-Grace is in the party, the lighter AR1000EA/EB otherwise. Each rolls one squad at each of its six
# fixed points and advances Spawn_Set, a variable of the area AR1000 (not a GLOBAL one). The component replaces the four
# scripts with the same points, the game's own squads at lower weights and the new squads. Sources: AR1000.BCS,
# AR1000CH.BCS, AR1000DA/DB/EA/EB.BCS, 1000FNDS.BCS in pstee_clean (VERIFIED, 2026-12-30). Left alone: the Damsel ambush and
# the cornugon captain in AR1000.INI.
# The rare ones have a place of their own (owner, 2026-12-30), and are not in Baator's random squads:
#   Marilith   once, on the way in to the Pillar of Skulls (AR1001). The Pillar and its Blood War patrol are the game's; she
#              goes away when that cutscene starts (BAF_BAAT_CUT).
#   Pit Fiend  leads the attack on Fhjull (AR1101.INI [corn], was a Cornugon) if the party told the Pillar where he lives
#              (Evil_Fhjull_1). The cutscenes and 1101ATTA know him by the script name Corn, which stays. If the party kept the
#              secret there is no attack, and one pit fiend waits outside Fhjull's home (AR1100) after the Pillar. So one either way.
# In the Outlands (AR1100) the squads are created once each, away from the Gronk and Grillig packs. The baatezu patrol only
# comes once the party has been to Baator (GLOBAL AR1000_Visited).
# Stats:
#   Horned Devil   PST's own Cornugon (CORNUG1: hp 73 ac -2 thac0 11, 3 attacks 3d10, level 10, 10000 xp) with every item and
#                  resistance kept; horned devil is the cornugon's common name. IWD's Belhifet sprite (owner, 2026-12-30).
#   Pit Fiend      BG2 DEMPIT01: hp 80 ac -5 thac0 7, 5 attacks, level 13, 9000 xp, STR 18, fire 100, magic 50 (VERIFIED). 15000 xp here,
#                  since the cornugons he leads pay 10000 (2026-12-31). Its 3d4+4
#                  becomes 2d8 (PST has no 3d4). BG2's Raver sprite, which BG2 itself uses for DEMPIT01 (VERIFIED). The book's
#                  powers (Planescape MC Appendix I printed p. 28) on the allowed list: fear -> Horror, fireball -> Ball
#                  Lightning, pyrotechnics -> Blindness, wall of fire -> Fire and Ice [INFERRED].
#   Marilith       BG2 DEMOSUM1, as in the Undersigil. Tanar'ri, so a Blood War raider here and always on her own [INFERRED].
#   Fire Elemental BG2 ELFIR01, as in Ravel's Maze, with its fire resistance.
# The pit fiend and the marilith are built on CORNUG1 for its fiend resistances (fire 100, cold 50, electricity 100, magic 50),
# regeneration ring and immunity to plain weapons, which BG2's own have too in about the same amounts.
BAAT = 'AR1000'
OUTL = 'AR1100'
PILL = 'AR1001'
FHJU = 'AR1101'
BAAT_AREAS = [BAAT, PILL, OUTL, FHJU]
BAAT_SPOTS = {
    'A': [(2026, 778), (3608, 2183), (1574, 2653), (2326, 1745), (3021, 316), (4445, 992)],
    'B': [(1201, 535), (2908, 1066), (3882, 484), (952, 2384), (2731, 2463), (2014, 1336)],
}
BAAT_SCRIPTS = {
    'AR1000DA': dict(spots='A', next=1, hard=True),
    'AR1000DB': dict(spots='B', next=0, hard=True),
    'AR1000EA': dict(spots='A', next=1, hard=False),
    'AR1000EB': dict(spots='B', next=0, hard=False),
}
# (name, weight, creature codes) for the hard scripts (True) and the light ones (False). Only the game's own squads, in their own size, on the
# point itself. Three points in ten stay empty: our strong fiends are placed by hand instead (BAAT_PLACED; owner, 2026-12-31).
BAAT_SQUADS = {
    True: [('Nobody', 30, []),
           ('Cornugon', 10, ['Cornug1']), ('Red abishai', 18, ['AbishaR1'] * 3), ('Green abishai', 18, ['AbishaG1'] * 5),
           ('Black abishai', 14, ['AbishaB1'] * 6), ('Nupperibos', 6, ['Nupper1'] * 8), ('Lemures', 4, ['Lemure1'] * 8)],
    False: [('Nobody', 30, []),
            ('Red abishai', 4, ['AbishaR1']), ('Green abishai', 10, ['AbishaG1'] * 3), ('Black abishai', 14, ['AbishaB1'] * 4),
            ('Nupperibos', 21, ['Nupper1'] * 6), ('Lemures', 21, ['Lemure1'] * 6)],
}
# (global, extra trigger, [(creature, x, y, facing)]): created once in the Outlands
OUTL_ONCE = [
    ('XQ_OUTL_FIRE', None, [('XQBFIR', 1440, 2350, 8), ('XQBFIR', 1560, 2380, 8)]),
    ('XQ_OUTL_PATROL', 'Global("AR1000_Visited","GLOBAL",1)',
     [('XQBHRN', 1700, 1150, 12), ('AbishaR1', 1620, 1210, 12), ('AbishaR1', 1780, 1210, 12)]),
    ('XQ_OUTL_PIT', 'GlobalGT("Pillar","GLOBAL",0)\n  Global("Evil_Fhjull_1","GLOBAL",0)', [('XQBPIT', 1330, 1500, 12)]),
]
PILL_ONCE = [('XQ_PILL_MARI', None, [('XQBMAR', 860, 1330, 2)])]  # 380 px from the Pillar, 610 from where the party comes in
# In Baator itself, between the game's points: a patrol where the ways meet, a second devil before the way out to the Pillar, and two fire
# elementals in the basin in the north-east, which nobody has to enter. They wait until AR1000 has cleared the last wave, because
# the abishai run the game's 1000FNDS and would be cleared with it.
BAAT_CLEAN = 'Global("Current_Area","GLOBAL",1000)\n  Global("Destroy_Fiends","AR1000",0)'
BAAT_PLACED = [
    ('XQ_BAAT_PATROL', BAAT_CLEAN, [('XQBHRN', 2480, 1180, 6), ('AbishaR1', 2400, 1240, 6), ('AbishaR1', 2560, 1240, 6)]),
    ('XQ_BAAT_GUARD', BAAT_CLEAN, [('XQBHRN', 3100, 2130, 4)]),
    ('XQ_BAAT_FIRE', BAAT_CLEAN, [('XQBFIR', 4150, 600, 4), ('XQBFIR', 4270, 640, 4)]),
]
BAAT_ONCE = {BAAT: BAAT_PLACED, OUTL: OUTL_ONCE, PILL: PILL_ONCE}
BAAT_SIGHT = 30  # LOS(), in place of the 40 of the ambushes: open plains, and the next squad must not come along
cre('XQBHRN', 'Horned Devil', 'CORNUG1', anim=0xE256, hp=73, ac=-2, th=11, att=3, lvl=10, xp=10000, keep=True, port=True,
    ai='XQBMELEE', baat=True)
cre('XQBPIT', 'Pit Fiend', 'CORNUG1', anim=0x7F2E, hp=80, ac=-5, th=7, att=5, lvl=13, st=18, xp=15000, keep=True, port=True,
    rearm='ISWD2D8', cls=1, mind=dict(int=17), items=('BRIMHAM', 'SHARD'), ai='XQBPIT', baat=True)
cre('XQBMAR', 'Marilith', 'CORNUG1', anim=0xE020, hp=120, ac=-9, th=7, att=5, lvl=14, st=19, dx=18, co=16, xp=23000,
    keep=True, port=True, own=('st', 'dx', 'co'), rearm='ISWD1D8', race=62, gen=255,
    items=('UMEI',), ai='XQBMELEE', baat=True)
cre('XQBFIR', 'Fire Elemental', 'THUGV1', anim=0x7310, hp=96, ac=2, th=9, lvl=12, st=9, dx=9, co=9, xp=6000,
    wpn='IMAC3D8', race=47, gen=255, port=True, ai='XQBMELEE', baat=True)
cre('XQBPTF', 'Pit Fiend', 'CORNUG', anim=0x7F2E, hp=80, ac=-5, th=7, att=5, lvl=13, st=18, xp=15000, keep=True, port=True,
    rearm='ISWD2D8', cls=1, mind=dict(int=17), items=('BRIMHAM', 'SHARD'), ai='XQBPTF', baat=True)  # the same one, leading the attack on Fhjull
CASTERS['XQBPIT'] = dict(attack={2213: 1, 2115: 1, 2301: 2, 2506: 1}, buff={}, heal={})
CASTERS['XQBPTF'] = CASTERS['XQBPIT']
BAAT_CRE = [r for r, c in C.items() if c['baat']]
BAAT_AI = sorted({c['ai'] for c in C.values() if c['baat'] and c['ai'] in CASTERS})

# ------------------------------------------------------------------ Escaped prisoners in Curst Underground
# Component 24, AR0708. The prison (AR0702) opens into these caves, so some of its prisoners got out. Creatures of this part have
# part='esc': hostile from the start, no dialogue. Two groups:
#   south   takes the place of the four Trelons at the crossroads, in the ARE, with their facings. The other eleven Trelons stay.
#   north   five more on the way from the prison tunnel to the Hermit, once per save (GLOBAL XQ_ESC_AR0708), 440 px from the
#           tunnel's exit and 550 from the Hermit.
# Stats:
#   Minotaur   IWD MIN8013, the Undersigil's XQMINO (VERIFIED).
#   Yuan-ti    BG2 ICYUAN01: hp 48, ac 0, 2 attacks (VERIFIED). A level 10 priest (owner, 2026-12-30), so thac0 14 and 3000 xp
#              for the spells [INFERRED]. CON 14: at 15 the engine gives a level 10 priest 10 hp more (seen in game).
#   Prisoners  level 3 (owner, 2026-12-31; before that Blackrose's level 6 stats): hp 28, ac 7, thac0 18, 1 attack, 175 xp, near the mod's
#              other level 3 and 4 fighters [INFERRED]. The second kind is the Godsman's body with his hammer.
#   Sorceress  the mod's level 9 wizard (XQHEDG2, XQCOFF), with the 2500 xp of the Trelon in whose place she stands.
#   Tiefling   the mod's XQTIFB. Bariaur: PST's own BARIA, everything kept (VERIFIED).
ESC = 'AR0708'
ESC_AREAS = [ESC]
ESC_ARE = [('TRELON', 'XQEMIN', 2314, 2595), ('TRELON', 'XQEPRM', 2196, 2484), ('TRELON', 'XQESOR', 2339, 2357),
           ('TRELON', 'XQEPRM', 2534, 2391)]
ESC_ADD = {ESC: dict(global_name='XQ_ESC_AR0708',
                     spots=[('XQEYUA', 920, 1620, 0), ('XQEPRG', 860, 1700, 0), ('XQETIF', 980, 1700, 0),
                            ('XQEBAR', 900, 1780, 0), ('XQEPRM', 1000, 1620, 0)])}
ESC_SIGHT = 30  # LOS(), as in Baator: the two groups and the Trelons do not all come at once
cre('XQEMIN', 'Escaped Minotaur', 'THUGV1', anim=0xE070, hp=45, ac=6, th=9, att=2, lvl=6, st=18, dx=9, co=9, xp=3000,
    wpn='ISWD2D8', race=47, gen=255, port=True, loot=2, ai='XQEMELEE', part='esc')
cre('XQEYUA', 'Escaped Yuan-ti', 'THUGV1', anim=0xED00, hp=48, ac=0, th=14, att=2, lvl=10, st=17, dx=16, co=14, xp=3000,
    wpn='ISWD1D10', race=47, gen=255, port=True, loot=3, wanim='S0', items=('THIEF2',), ai='XQEYUA', mind=dict(cls=3, wis=16), part='esc')
cre('XQEPRM', 'Escaped Prisoner', 'CARCMAL', anim=0xF00B, hp=28, ac=7, th=18, lvl=3, st=16, dx=14, co=14, xp=175,
    wpn='IDAG1D8', loot=1, ai='XQEMELEE', part='esc')
cre('XQEPRG', 'Escaped Prisoner', 'CARCMAL', anim=0xF01F, hp=28, ac=7, th=18, lvl=3, st=16, dx=14, co=14, xp=175,
    wpn='IMAC1D8', loot=1, colors=[7, 77, 41, 85], ai='XQEMELEE', part='esc')
cre('XQESOR', 'Escaped Sorceress', 'CARCFEM', anim=0xF00A, hp=36, ac=7, th=18, lvl=9, st=9, dx=15, co=13, xp=2500,
    wpn='IDAG1D4', loot=3, items=('MAGE4', 'SPWI506'), colors=[7, 70, 40, 73], ai='XQESOR', mind=dict(cls=1, int=16), part='esc')
cre('XQETIF', 'Escaped Tiefling', 'BVTIEFM', hp=38, ac=5, th=15, att=2, lvl=6, st=17, dx=18, co=15, xp=500, wpn='ISWD1D8',
    loot=2, colors=[7, 77, 41, 85], ai='XQEMELEE', part='esc')
cre('XQEBAR', 'Escaped Bariaur', 'BARIA', hp=56, ac=6, th=13, att=1, lvl=7, xp=2000, keep=True, ai='XQEMELEE', part='esc')
CASTERS['XQEYUA'] = dict(attack={1103: 1, 1105: 1, 1204: 4}, buff={1101: 1, 1303: 1}, heal={1401: 2, 1501: 1})
CASTERS['XQESOR'] = dict(attack={2107: 2, 2115: 1, 2207: 1, 2213: 1, 2202: 1, 2301: 2, 2308: 1, 2402: 1, 2405: 1, 2506: 1},
                         buff={2111: 1}, heal={})
ESC_CRE = [r for r, c in C.items() if c['part'] == 'esc']

# ------------------------------------------------------------------ Dead Nations
# Component 25, AR1500. Four of its 17 nameless skeletons (DN_SKEL1 to 8, one creature in different rags; dialogue in the ARE actor) become priests and mages: two
# at the gate to the Silent King, two wanderers. They keep the actor's name, dialogue, death variable, facing and default script
# (1500SG / 1500SK*), so they patrol, talk and turn on the party as before. part='dead'. The four named skeletons and those of the
# arrival and Soego scenes stay. Same body, other colours for the rags: blue for priests, red for mages, as the wererats. Stats
# and spells are the Catacombs' level 4 Skeleton Priest and Mage (XQCSKP, XQCSMG).
# Acaste only gets another weapon: her own ISWD3D8 with the ghoul touch of BG2's GHOUL1, on every hit, save against death
# (VERIFIED). BG2 holds for 30 s; here it is one round, 5 s (owner, 2026-12-30).
DEAD = 'AR1500'
DEAD_AREAS = [DEAD]
DEAD_ARE = [('DN_SKEL1', 'XQDNPR', 3286, 2185), ('DN_SKEL2', 'XQDNMG', 3546, 2285), ('DN_SKEL5', 'XQDNPR', 1439, 1597),
            ('DN_SKEL3', 'XQDNMG', 2253, 1935)]
ACASTE_HOLD = 5  # seconds: one round in PST:EE Forever's turn-based combat (75 ticks); 6 costs two turns (acaste_tb.lua)
cre('XQDNPR', 'Skeleton Priest', 'DN_SKEL1', hp=26, ac=5, th=17, lvl=4, st=13, dx=12, co=14, xp=250, wpn='IMAC1D6',
    ai='XQDNPR', loot=1, colors=[76, 69, 69, 69], keepdlg=True, keepdv=True, dflt='1500INIT', mind=dict(cls=3, wis=16), part='dead')
cre('XQDNMG', 'Skeleton Mage', 'DN_SKEL1', hp=18, ac=7, th=19, lvl=4, st=10, dx=14, co=12, xp=250, wpn='IMAC1D4',
    ai='XQDNMG', loot=1, colors=[76, 64, 64, 64], keepdlg=True, keepdv=True, dflt='1500INIT', mind=dict(cls=1, int=16), part='dead')
CASTERS['XQDNPR'] = CASTERS['XQCSKP']
CASTERS['XQDNMG'] = CASTERS['XQCSMG']
DEAD_CRE = [r for r, c in C.items() if c['part'] == 'dead']

# ------------------------------------------------------------------ which part changes which area
# (component, title, the areas whose enemies it changes). The editor's modded filter, the website and check.py read this, so a
# new component only needs a row here. check.py compares it with the areas the written .tpa and .baf files name.
PARTS = [
    (10, 'Mausoleum', sorted(TOMB)),
    (11, 'Hive casters', HIVE),
    (12, 'Tenement of Thugs', sorted(TENEMENT)),
    (13, 'Dustman casters', DUST_AREAS),
    (14, 'Collector mages', COLL_AREAS),
    (15, 'Catacombs', CAT_AREAS),
    (16, 'Trash Warrens and village thugs', sorted([*TRASH_ARE, *VILLAGE_THUGS])),
    (17, "Ravel's Maze", RAVEL_AREAS),
    (18, 'Alley of Dangerous Angles', ALLEY_AREAS),
    (19, 'Undersigil', UNDER_AREAS),
    (20, 'Curst', CURST_AREAS),
    (21, 'Wererat shamans', WRAT_AREAS),
    (22, 'Wererat mages', WRMG_AREAS),
    (23, 'Baator and the Outlands', BAAT_AREAS),
    (24, 'Escaped prisoners', ESC_AREAS),
    (25, 'Dead Nations', DEAD_AREAS),
]


def parts_of(area):
    """Titles of the components that change who stands in this area."""
    return [title for _, title, areas in PARTS if area in areas]


# ------------------------------------------------------------------ changes made in the editor
# mod/editor_changes.json (the editor writes it) holds only what differs from the tables above:
#   creatures  {CRE: {field: value, "spells": {"attack": {"2107": 2}, "buff": {}, "heal": {}}}}   fields: STATS + EXTRA
#   last_id    the highest placement id ever used: saved games remember ids, so none is used twice
#   placements [{"id": 1, "area": "AR0400", "cre": "XQCUT", "x": .., "y": .., "dir": 0-15}]      new enemies in the game's areas;
#              cre is one of the mod's creatures or a CRE of the game
# With no changes the mod comes out exactly as the tables say, so deleting an entry (or the file) is a full reset.
CHANGES = os.path.join(ROOT, 'mod', 'editor_changes.json')
SPELL_CSV = os.path.join(ROOT, 'research', 'creatures', 'planescape', 'pst_spells.csv')
STATS = {'hp': (1, 999), 'ac': (-20, 20), 'th': (-20, 25), 'att': (1, 10), 'lvl': (1, 30), 'st': (1, 25), 'dx': (1, 25),
         'co': (1, 25), 'xp': (0, 1000000)}
# one byte each, not in the tables: written only when changed. {field: (CRE offset, lowest, highest)} (research/tools/cre.py)
EXTRA = {'save_death': (0x54, 0, 20), 'save_wands': (0x55, 0, 20), 'save_poly': (0x56, 0, 20), 'save_breath': (0x57, 0, 20),
         'save_spells': (0x58, 0, 20), 'res_fire': (0x59, -100, 100), 'res_cold': (0x5A, -100, 100),
         'res_elec': (0x5B, -100, 100), 'res_acid': (0x5C, -100, 100), 'res_magic': (0x5D, -100, 100),
         'res_slash': (0x60, -100, 100), 'res_crush': (0x61, -100, 100), 'res_pierce': (0x62, -100, 100),
         'res_missile': (0x63, -100, 100)}
for _k, _c in CASTERS.items():
    _c.setdefault('ally', {})
    _c['to'] = ALLIES.get(_k, ())

# ------------------------------------------------------------------ what a monster is immune to
# Creature-only items, as PST's own monsters carry them: undroppable, never shown. A ported monster is built on the thug (THUGV1), so without a
# row here it has its original's numbers and none of its nature. Sources, 2026-12-31: the CRE and ITM files of BG2:EE, IWD:EE and PST:EE
# (cre_full.csv, itm_spl.py dump) and the 2nd edition books (PDF pages; MM = Monstrous Manual). VERIFIED unless marked.
#   PLUS1IM, PLUS2IM, PLUS3IM  PST's own: hurt only by weapons of +1, +2, +3 or better (BG2's IMMUNE2 is +2, IMMUNE3 is +3)
#   IMHOLDCR                   PST's own: cannot be held
#   the XQI... items below     the mod's own, copies of PLUS1IM with the opcodes PST's spells and the originals' rings use
# GEAR_ITEMS: item -> opcodes it blocks (101) and whether poison does nothing (173). 3 berserk, 5 charm, 24 horror, 25 poison, 39 sleep, 45 stun,
# 55 slay, 76 feeblemind, 78 disease, 93 fatigue, 109 and 175 hold, 128 confusion, 134 petrify, 135 polymorph, 210 and 217 power words.
# Hold Undead (SPWI307) is opcode 185 and works on the undead as before.
GEAR_ITEMS = {
    'XQIUND': ([3, 5, 24, 25, 39, 45, 55, 93, 109, 128, 134, 175, 210, 217], True),   # undead: BG2 and IWD RING95; MM p.315, p.312
    'XQIGHO': ([5, 39], False),                                                       # ghouls and ghasts: sleep and charm only, MM p.131
    'XQICON': ([3, 5, 24, 25, 39, 45, 78, 93, 109, 128, 175, 210, 217], True),        # animated armour: IWD BDCONSTR
    'XQIFND': ([5, 24, 25, 76, 128, 135], True),                                      # fiends: BG2 RINGDEMN; no poison, Planescape MC I p.17, p.94
}
GEAR_REGEN = 'XQIREG'  # 1 hp every 3 seconds, 2 a round: BG2 REGHP2R, Planescape MC I p.29. PST's REGEN02 is 1 in 7 seconds
# Weapons that burn or freeze for 1d6 more: BG2 FIREELEM, IWD SALFIRE and SALFROS. name: (PST weapon, damage type of opcode 12)
GEAR_WEAPONS = {'XQF3D8': ('IMAC3D8', 0x80000), 'XQF1D8': ('IDAG1D8', 0x80000), 'XQC1D8': ('IDAG1D8', 0x20000)}
# code: imm (weapons), mind (the items above), regen, wpn (GEAR_WEAPONS), and resistances in per cent (res_fire and res_cold count for the magic kinds too).
# The copies for the low ambush bands have about half their original's hit points, so they need +1 where the original needs +2 [our choice].
_ELEM, _LESSER = dict(imm='PLUS2IM'), dict(imm='PLUS1IM')                              # BG2 EL*01, IWD ELEM*; MM p.99, p.100: +2 or better
_FIRE = dict(imm='PLUS2IM', wpn='XQF3D8', res_fire=100)                                # BG2 ELFIR01
_ARMOUR = dict(mind='XQICON', res_fire=100, res_elec=50, res_magic=25, res_slash=50, res_pierce=50, res_missile=80)  # IWD CYANIMP1, TARNSEN
_YUAN = dict(res_magic=20)                                                             # MM p.369
_MARI = dict(imm='PLUS2IM', mind='XQIFND', res_fire=100, res_cold=50, res_elec=100, res_magic=70)  # BG2 DEMOSUM1; MM p.337: +2, 70 %
_PIT = dict(imm='PLUS3IM', mind='XQIFND', regen=True, res_fire=100, res_cold=50, res_elec=0, res_magic=50)  # BG2 DEMPIT01; Planescape MC I p.17, p.29
GEAR = {
    'XQELES': _LESSER, 'XQELAS': _LESSER, 'XQELEL': _ELEM, 'XQELAL': _ELEM,
    'XQRMAE': _ELEM, 'XQRMEE': _ELEM, 'XQRMWE': _ELEM, 'XQRMFE': _FIRE, 'XQBFIR': _FIRE,
    'XQRMMA': dict(imm='PLUS1IM', res_fire=100),  # Planescape MC III p.70: like the ice one, which needs +1 and is immune to its own element [INFERRED]
    'XQRSHM': dict(res_fire=100, res_cold=50, res_elec=100, res_slash=50, res_crush=90, res_pierce=50, res_missile=50),  # IWD SSHAMB; MM p.295
    'XQPLAB': dict(_ARMOUR, imm='PLUS1IM'), 'XQPLAD': dict(_ARMOUR, imm='PLUS1IM'), 'XQPLAG': dict(_ARMOUR, imm='PLUS2IM'),
    'XQSALF': dict(imm='PLUS1IM', wpn='XQF1D8', res_fire=100, res_cold=-12),  # IWD SALAMAND; MM p.103: +1 or better
    'XQSALC': dict(wpn='XQC1D8', res_cold=100, res_fire=-50),                 # IWD FROSTSAL
    'XQYUAN': _YUAN, 'XQYUAE': _YUAN,
    'XQEYUA': dict(res_magic=20, res_fire=30, res_cold=30, res_elec=30, res_acid=30),  # BG2 ICYUAN01
    'XQMARI': _MARI, 'XQBMAR': _MARI, 'XQBPIT': _PIT, 'XQBPTF': _PIT,
    'XQBHRN': dict(mind='XQIFND'),  # the rest is PST's own Cornugon
    'XQDEMO': dict(imm='PLUS3IM', mind='XQIFND', res_fire=100, res_cold=50, res_elec=100, res_magic=90, res_slash=10, res_crush=10, res_pierce=10,
                   res_missile=10),  # BG2 DEMOGOR2
    'XQMINL': dict(mind='IMHOLDCR'),  # IWD MINLRD's RING09
    'XQSHAD': dict(mind='XQIUND'), 'XQCSHD': dict(mind='XQIUND'),  # PST's SHADOW already needs +1, regenerates and ignores cold; MM p.312
    'XQGHOU': dict(mind='XQIGHO'), 'XQGHOF': dict(mind='XQIGHO'), 'XQTGHA': dict(mind='XQIGHO'),
    # DN_SKEL already halves slashing and piercing and ignores cold; the originals halve arrows too
    **{_r: dict(mind='XQIUND', res_missile=50) for _r, _c in C.items() if _c['tpl'] == 'DN_SKEL'},
}
# Nothing special in either source: orogs, beetles, minotaurs, lizard men (MM p.18, p.227, p.252, p.281)
GEAR_NONE = {'XQOROG', 'XQOROE', 'XQOROC', 'XQUORO', 'XQUOROE', 'XQUOROC', 'XQBBET', 'XQCBEET', 'XQRHINO', 'XQMINO', 'XQEMIN', 'XQLIZM', 'XQLIZE',
             'XQLIZB', 'XQLIZS'}
assert {_r for _r, _c in C.items() if _c['port']} <= set(GEAR) | GEAR_NONE, 'a ported monster has no row in GEAR'
for _r, _g in GEAR.items():
    C[_r]['extra'] = {**C[_r]['extra'], **{k: v for k, v in _g.items() if k in EXTRA}}
    C[_r]['gear'] = {k: v for k, v in _g.items() if k not in EXTRA}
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


@lru_cache(None)
def clean_game():
    sys.path.insert(0, os.path.dirname(HERE))
    import ie
    return ie.Game('pstee_clean')


@lru_cache(None)
def game_cre(res):
    """A creature of the clean game (cre.py's fields), or None. The game is only opened when one of its creatures is placed."""
    game = clean_game()
    import cre as crefile
    d = crefile.parse(game, res)
    return d if d and not d.get('error') else None


def weapons(res):
    """Weapons a creature can be given: PST's generic damage items. A sprite with its own weapon layer keeps its damage type
    (the mod's copy of the item is named by layer and dice only)."""
    c = BASE_C[res]
    if c['keep'] or c['wpn'] is None:
        return []
    dice = ['1D4', '1D6', '1D7', '1D8', '1D10', '1D12', '2D8', '2D10', '3D6', '3D8', '3D10', '4D10']
    out = [f + d for f in ([c['wpn'][:4]] if c['wanim'] or c['hold'] else ['IDAG', 'IMAC', 'ISWD']) for d in dice]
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
                        elif int(n) not in SPELL_LIST:
                            bad.append(f'{res}: {table[int(n)]["name"]} is not on the spell list (SPELL_LIST in modgen.py)')
                        elif n in seen:
                            bad.append(f'{res}: {table[int(n)]["name"]} is listed twice')
                        elif use == 'ally' and (int(n) not in ALLY_SPELLS or not BASE_CASTERS.get(res, {}).get('to')):
                            bad.append(f'{res}: {table[int(n)]["name"]} cannot be cast on an ally by this creature (ALLIES in modgen.py)')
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
        if BASE_C.get(p['cre'], {}).get('tomb'):
            bad.append(f'{who}: {p["cre"]} belongs to the optional Mausoleum component and cannot be placed')
        elif BASE_C.get(p['cre'], {}).get('hive'):
            bad.append(f'{who}: {p["cre"]} belongs to the optional Hive casters component and cannot be placed')
        elif BASE_C.get(p['cre'], {}).get('ten'):
            bad.append(f'{who}: {p["cre"]} belongs to the optional Tenement of Thugs component and cannot be placed')
        elif BASE_C.get(p['cre'], {}).get('dust'):
            bad.append(f'{who}: {p["cre"]} belongs to the optional Dustman casters component and cannot be placed')
        elif BASE_C.get(p['cre'], {}).get('coll'):
            bad.append(f'{who}: {p["cre"]} belongs to the optional Collector mages component and cannot be placed')
        elif BASE_C.get(p['cre'], {}).get('cat'):
            bad.append(f'{who}: {p["cre"]} belongs to the optional Catacombs component and cannot be placed')
        elif BASE_C.get(p['cre'], {}).get('alley'):
            bad.append(f'{who}: {p["cre"]} belongs to the optional Alley of Dangerous Angles component and cannot be placed')
        elif BASE_C.get(p['cre'], {}).get('under'):
            bad.append(f'{who}: {p["cre"]} belongs to the optional Undersigil component and cannot be placed')
        elif BASE_C.get(p['cre'], {}).get('curst'):
            bad.append(f'{who}: {p["cre"]} belongs to the optional Curst component and cannot be placed')
        elif p['cre'] not in BASE_C and not game_cre(p['cre']):
            bad.append(f'{who}: neither the mod nor the game has a creature {p["cre"]}')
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
        c['extra'] = {**c['extra'], **{k: v for k, v in e.items() if k in EXTRA}}
        if c['keep']:  # these keep the template's abilities unless changed here
            c['own'] = [k for k in ('st', 'dx', 'co') if k in e or k in c['own']]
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
         10: 'Planescape Torment Encounters: random ambushes on the streets of Sigil',
         11: 'Rare ambushes (about 1 in 20 trips)', 12: 'Normal ambushes (about 1 in 10 trips)',
         13: 'Frequent ambushes (about 1 in 5 trips)', 14: 'Very frequent ambushes (about 1 in 2 trips)',
         15: 'Guaranteed ambushes (every trip, for testing)',
         20: 'Mausoleum: new undead and bigger groups',
         21: 'Hive casters: some Hive Thugs are priests or wizards',
         22: 'Tenement of Thugs: a Starved Dog mage and recruits',
         23: 'Dustman casters: some Dustmen are priests or wizards',
         24: 'Collector mages: generic Collectors are level 2 wizards',
         25: 'Weeping Stone Catacombs: skeletons and shadows in the crypts',
         26: 'Trash Warrens and village thugs: some are mages, priests or brutes',
         27: "Ravel's Maze: wandering trigits can be elementals or a shambling mound",
         28: 'Alley of Dangerous Angles: stronger gang leaders and mage gang members',
         29: 'Undersigil: new spawn tables for the caves under Sigil',
         30: 'Curst: guard officers, a guard captain and Curst Mages',
         31: 'Wererat shamans: some of the Warrens of Thought wererats are priests',
         32: "Wererat mages: some of Lothar's wererats are level 5 mages",
         33: 'Baator and the Outlands: horned devils, pit fiends, mariliths and fire elementals',
         34: 'Curst Underground: a band of escaped prisoners',
         35: "Dead Nations: some skeletons are priests or mages, and Acaste's hits paralyse"}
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

# The game's own creatures can be placed too. PST mostly gives them their scripts per area (INI sections, ARE actors), and those
# belong to that area's story, so a placed one gets this mod's AI: XQMELEE, or a caster script made from what the CRE has
# memorised. Use of each spell the game's enemies carry (pst_spells.csv, SPELL_AREAS.md); one that is not here is never cast
# (Desert Hell, 2505: banned by the owner, 2026-12-29).
GAME_SPELLS = {
    'attack': {1103, 1204, 1301, 2101, 2107, 2113, 2115, 2116, 2121, 2201, 2207, 2212, 2213, 2218, 2301, 2305, 2308, 2309, 2402,
               2405, 2410, 2501, 2502, 2604, 2804, 2805},
    'buff': {1101, 1201, 1303, 2102, 2111, 2209, 2214, 2219, 2304, 2312, 2406, 2408},
    'heal': {1102, 1202, 1401}, 'ally': set()}


def placed_cre(p):
    """The CRE of a placed enemy. The game's creatures get one each, so none shares its death variable with the original."""
    return 'XP' + p['cre'][2:] if p['cre'] in BASE_C else f'XG{p["id"]}'


def game_caster(res):
    """A CASTERS row for a creature of the game, or None when it has no spell to fight with."""
    out = {u: {} for u in SPELL_USE}
    for m in game_cre(res)['memorized']:
        n = {'SPPR': 1000, 'SPWI': 2000}.get(m['spl'][:4], 0) + int(m['spl'][4:]) if m['spl'][4:].isdigit() else 0
        for u in SPELL_USE:
            if n in GAME_SPELLS[u]:
                out[u][n] = out[u].get(n, 0) + 1
    return {**out, 'to': ()} if any(out.values()) else None


def placed_scripts():
    """{script name: caster} for the placed creatures of the game that cast."""
    return {placed_cre(p): c for p in PLACED if p['cre'] not in BASE_C for c in [game_caster(p['cre'])] if c}


def tp2_placed():
    out = [f'COPY_EXISTING ~{r}.CRE~ ~override/{n}.CRE~\n  WRITE_BYTE 0x270 255\n  WRITE_BYTE 0x274 {PLACED_ID}\n'
           for r, n in sorted({(p['cre'], placed_cre(p)) for p in PLACED if p['cre'] in BASE_C})]
    own = placed_scripts()
    for p in PLACED:
        if p['cre'] not in BASE_C:
            n = placed_cre(p)
            # no dialogue and a death variable of its own: the original's quests must not notice this one
            out.append(f'COPY_EXISTING ~{p["cre"]}.CRE~ ~override/{n}.CRE~\n  WRITE_BYTE 0x270 255\n'
                       f'  WRITE_BYTE 0x274 {PLACED_ID}\n  WRITE_ASCII 0x248 ~{n if n in own else "XQMELEE"}~ #8\n'
                       '  FOR (i = 0x250; i < 0x270; i += 8) BEGIN WRITE_ASCII i ~~ #8 END\n'
                       f'  WRITE_ASCII 0x2CC ~~ #8\n  WRITE_ASCII 0x280 ~{n}~ #32\n')
    return ''.join(out)


def baf_placed():
    return ''.join(f'''IF
  AreaCheck("{p["area"]}")
  Global("XQ_PLACED_{p["id"]}","GLOBAL",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_PLACED_{p["id"]}","GLOBAL",1)
    CreateCreature("{placed_cre(p)}",[{p["x"]}.{p["y"]}],{p["dir"]})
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
    """EXTEND_TOP of BALDUR.BCS: roll once per trip straight from one Sigil street area to another (not on the first
    visit), then jump the party into one of the ambush maps, remembering where it stood (StorePartyLocations).
    XQ_LAST is the street area the party was in just before. Any other area sets it to 0, so nobody is ambushed for
    stepping out of a building, or for waking up in the Mortuary and leaving it (owner, 2026-12-27).
    A trip in SAFE_TRIPS only moves XQ_LAST on, in a block in front of the roll."""
    # home again after an ambush: cutscene mode off (GO_BACK)
    home = ('IF\n  Global("XQ_FLEE","GLOBAL",3)\n  Global("XQ_ACTIVE","GLOBAL",0)\n'
            + ''.join(f'  !AreaCheck("{m["area"]}")\n' for m in maps)
            + 'THEN\n  RESPONSE #100\n    SetGlobal("XQ_FLEE","GLOBAL",0)\n    EndCutSceneMode()\nEND\n\n')
    out = [baf_placed(), home, 'IF\n  !Global("XQ_LAST","GLOBAL",0)\n  Global("XQ_ACTIVE","GLOBAL",0)\n'
           + ''.join(f'  !AreaCheck("{a}")\n' for a in SIGIL)
           + 'THEN\n  RESPONSE #100\n    SetGlobal("XQ_LAST","GLOBAL",0)\n    Continue()\nEND\n\n']
    for n, a in enumerate(SIGIL, 1):
        safe = ''.join(f'''IF
  AreaCheck("{a}")
  Global("XQ_LAST","GLOBAL",{SIGIL.index(b) + 1})
  Global("XQ_ACTIVE","GLOBAL",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_LAST","GLOBAL",{n})
END

''' for pair in SAFE_TRIPS if a in pair for b in pair if b != a)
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
  Global("XQ_LAST","GLOBAL",0)
  Global("XQ_ACTIVE","GLOBAL",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_LAST","GLOBAL",{n})
END

{safe}IF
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
    SetGlobal("XQ_FLEE","GLOBAL",0)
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
# The Undersigil bands use the party's level, not Player1's (his first class level stays low when he switches class;
# the ambush bands above are unchanged). IESDP psteetriggers.htm: LevelPartyGT uses the average party level, with only
# the highest level of a dual/multi-class character counted.
UNDER_BANDS = [('  !LevelPartyGT(6)\n', 6), ('  LevelPartyGT(6)\n  !LevelPartyGT(7)\n', 7),
               ('  LevelPartyGT(7)\n  !LevelPartyGT(8)\n', 8), ('  LevelPartyGT(8)\n', 9)]


def face(p, to):
    """DIR.IDS direction (0 S, 4 W, 8 N, 12 E, 16 steps) for a creature at p looking at the point to."""
    return round(math.atan2(-(to[0] - p[0]), to[1] - p[1]) / (math.pi / 8)) % 16


def beside(crs, spots):
    """Where each of crs appears: its own spot, but the fighter a caster makes stronger (ALLIES) stands beside that caster. One
    whose code nobody else in the group has comes first: the script finds him by name."""
    at, taken = list(spots[:len(crs)]), set()
    for i, c in enumerate(crs):
        k = CASTERS.get(C[c]['ai'], {})
        if not k.get('ally'):
            continue
        j = min((j for j, r in enumerate(crs) if r in k['to'] and j not in taken),
                key=lambda j: (crs.count(crs[j]) > 1, k['to'].index(crs[j]), j), default=None)
        if j is not None:
            taken.add(j)
            others = [p for n, p in enumerate(at) if n not in (i, j)]
            at[j] = max(((at[i][0] + d, at[i][1]) for d in (ALLY_STEP, -ALLY_STEP)),
                        key=lambda p: min((math.dist(p, q) for q in others), default=0))
    return at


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
    spawns the fallback group instead. A group with the gate 'murder' is only in a second set of blocks, tried first. The last block takes the
    party home once an exit was clicked and reached (XQ_FLEE 2)."""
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
    # Explore(): the game shows no cursor and takes no click on an exit in unexplored ground
    for now, then, acts in ((1, 6, stop + place + '    Explore()\n'), (6, 7, place)):
        out.append(f'''IF
  Global("XQ_SPAWN","GLOBAL",{now})
THEN
  RESPONSE #100
    SetGlobal("XQ_SPAWN","GLOBAL",{then})
{acts}END

''')
    def response(weight, gid, crs):
        cmds = f'    SetGlobal("XQ_RATS","GLOBAL",{int(any(CASTERS.get(c, {}).get("pack") for c in crs))})\n'
        cmds += ''.join(f'    CreateCreature("{c}",[{p[0]}.{p[1]}],{face(p, m["start"])})\n' for c, p in zip(crs, beside(crs, sp)))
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
    for murder, night, ncond in ((True, True, '  TimeOfDay(NIGHT)\n'), (True, False, '  !TimeOfDay(NIGHT)\n'),
                                 (False, True, '  TimeOfDay(NIGHT)\n'), (False, False, '  !TimeOfDay(NIGHT)\n')):
        mcond = f'  GlobalGT("Murder","GLOBAL",{MURDER})\n' if murder else ''
        for lcond, lvl in BANDS:
            out.append(f'''IF
  Global("XQ_SPAWN","GLOBAL",7)
{mcond}{ncond}{lcond}THEN
''')
            for g in G:
                gate = g['gate']
                if gate == 'murder' and not murder:
                    continue
                ok = gate in (None, 'murder') or (gate == 'night' and night) or (isinstance(gate, int) and lvl >= gate)
                use = g if ok else byid[FALLBACK]
                rng = random.Random(f'{m["area"]}/{g["id"]}/{lvl}/{int(night)}')
                for _ in range(VARIANTS):
                    out.append(response(g['w'], use['id'], roll(use, lvl, rng)))
            out.append('END\n\n')
    # the party gets away (GO_BACK): whoever else is on the map goes, then the party goes home
    out.append('''IF
  Global("XQ_FLEE","GLOBAL",2)
THEN
  RESPONSE #100
    SetGlobal("XQ_FLEE","GLOBAL",3)
    SmallWait(8)
    ApplySpellRES("XQGONE",Player1)
    SmallWait(8)
    SetGlobal("XQ_ACTIVE","GLOBAL",0)
    SetGlobal("XQ_MAP","GLOBAL",0)
    RestorePartyLocations()
END

''')
    return ''.join(out)


# The exits (areagen.are): Exit* is a proximity region with BAF_FLEE, Leave* the clickable region over it with BAF_LEAVE.
# The party leaves only after a click on an exit (XQ_FLEE), so a fighter who chases somebody to the edge does not take everyone
# out of the fight. Everybody leaves as soon as one is there. IsOverMe and not HarmlessEntered: the second comes once per
# entry, so somebody already at the edge when the player clicks would be missed. It gets the players by name, because
# IsOverMe([PC]) only asks about the one nearest to the middle of the region. No test for living enemies: a region counts only
# those near it, so the lock there was before 2027-01-01 let the party out when the enemies stood far away.
BAF_LEAVE = '''IF
  Clicked([ANYONE])
  Global("XQ_ACTIVE","GLOBAL",1)
  Global("XQ_FLEE","GLOBAL",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_FLEE","GLOBAL",1)
END
'''

# RestorePartyLocations gives every member a LeaveAreaLUA of their own. In PST:EE Forever's turn-based mode the ones whose turn
# it is not never ran theirs, and three of five stayed behind (owner, in the game, 2027-01-01). Forever ends a fight when cutscene
# mode starts, so that comes first; an order from the fight (an Attack) goes too, as the trip would wait behind it. baf_world()
# ends cutscene mode back in the street: once the party is gone, this region runs no more.
# Creature scripts stand still in cutscene mode, so those left alive can't remove themselves as they do at the next ambush; the
# area script does it with XQGONE (spl_gone), then sends the party home (baf_area). Left there, they started the next turn-based fight on that map before
# the new group had come (flee.lua, 2027-01-01).
GO_BACK = '''  RESPONSE #100
    SetGlobal("XQ_FLEE","GLOBAL",2)
    StartCutSceneMode()
''' + ''.join(f'    ActionOverride(Player{i},ClearActions(Myself))\n' for i in range(1, 7)) + 'END\n'

def spl_gone():
    """XQGONE.SPL removes everyone who is not in the party: opcode 168 (CGameEffectDestroySelf in PST:EE 3.2.2) on target 5,
    everyone but the party (the game's SPWI308, SPWI604 and SPWI701 use it). WeiDU 2.49 has no function that adds a spell header."""
    h = bytearray(0x72)
    h[:8] = b'SPL V1  '
    for o in (0x08, 0x0C, 0x50, 0x54):                    # no name, no description
        struct.pack_into('<i', h, o, -1)
    struct.pack_into('<H', h, 0x1C, 1)                    # wizard
    struct.pack_into('<I', h, 0x34, 1)                    # level
    struct.pack_into('<IHI', h, 0x64, 0x72, 1, 0x72 + 0x28)
    a = bytearray(0x28)
    struct.pack_into('<BxH', a, 0, 1, 4)
    struct.pack_into('<BxHH', a, 0x0C, 5, 1, 1)           # target the caster, range, level
    struct.pack_into('<HH', a, 0x1E, 1, 0)                # one effect, the first
    struct.pack_into('<H', a, 0x26, 1)                    # no projectile
    e = bytearray(0x30)
    struct.pack_into('<HB', e, 0, 168, 5)
    struct.pack_into('<B', e, 0x0C, 1)                    # permanent
    struct.pack_into('<BB', e, 0x12, 100, 0)              # always
    return bytes(h + a + e)


BAF_FLEE = f'''IF
  Global("XQ_ACTIVE","GLOBAL",1)
  Global("XQ_FLEE","GLOBAL",1)
  Global("XQ_HOLD","GLOBAL",0)
  OR(6)
    IsOverMe(Player1)
    IsOverMe(Player2)
    IsOverMe(Player3)
    IsOverMe(Player4)
    IsOverMe(Player5)
    IsOverMe(Player6)
THEN
{GO_BACK}'''

# A saved game keeps the ambush maps the party has been on, with the regions they had then: no Leave*, and XQEXIT on Exit*.
# Walking in is the only way out there.
BAF_EXIT = f'''IF
  HarmlessEntered([PC])
  Global("XQ_ACTIVE","GLOBAL",1)
  GlobalLT("XQ_FLEE","GLOBAL",2)
  Global("XQ_HOLD","GLOBAL",0)
THEN
{GO_BACK}'''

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


# Mausoleum creatures are hostile from the start and stand guard until somebody comes near. They fall with Strahan, as the
# game's own do (0208ATAK, 0209SKLD), and those in his sanctum wait until he has had his say (0209CUT1).
TOMB_COMMON = '''IF
  Dead("Strahan")
THEN
  RESPONSE #100
    Kill(Myself)
END

IF
  AreaCheck("AR0209")
  Global("0209_Attack","AR0209",0)
THEN
  RESPONSE #100
    NoAction()
END

'''
TOMB_SIGHT = 25  # LOS(), in place of the 40 of the ambushes: the next crypt must not come along
TOMB_SEES_BAF = SEES_BAF.replace(',40)', f',{TOMB_SIGHT})')

BAF_TOMB_MELEE = TOMB_COMMON + f'''IF
{TOMB_SEES_BAF}
THEN
  RESPONSE #100
    Attack(NearestEnemyOf(Myself))
END

IF
  AreaCheck("AR0209")
{SEES_BAF}
THEN
  RESPONSE #100
    Attack(NearestEnemyOf(Myself))
END
'''  # the sanctum is one room: all of them come


# The spawn group comes back on later visits while Strahan lives. The risen dead may, a living necromancer stays dead:
# her death is noted, and a new one that finds the note goes before anybody can fight her (no XP, no loot).
TOMB_ONCE = """IF
  Die()
THEN
  RESPONSE #100
    SetGlobal("XQ_TOMB_NECR_DEAD","GLOBAL",1)
END

IF
  Global("XQ_ONCE","LOCALS",0)
  Global("XQ_TOMB_NECR_DEAD","GLOBAL",1)
THEN
  RESPONSE #100
    DestroySelf()
END

IF
  Global("XQ_ONCE","LOCALS",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_ONCE","LOCALS",1)
END

"""


def baf_tomb_caster(c):
    """baf_caster() without the ambush part in front and the walk to Player1 at the end."""
    s = baf_caster(c)
    head, tail = BAF_COMMON, s.rindex('\nIF\n  True()\n')
    assert s.startswith(head)
    common = TOMB_COMMON if c.get('undead') else TOMB_COMMON[TOMB_COMMON.index('IF', 3):]  # the living do not fall with Strahan
    if not c.get('undead'):
        common = TOMB_ONCE + common
    return common + s[len(head):tail].replace(SEES[0], SEES[0].replace(',40)', f',{TOMB_SIGHT})'))


# Catacombs creatures are hostile from the start (CRE EA 255), so they need none of the ambush or Mausoleum
# bookkeeping. They stand at their posts and act on what they can see.
BAF_CAT_MELEE = f'''IF
{SEES_BAF}
THEN
  RESPONSE #100
    Attack(NearestEnemyOf(Myself))
END
'''

# Ravel's Maze: the new creatures are part of the maze's own spawn sections, so the game's patrol scripts
# (0610tr07..19) must still run when nobody is in sight. This is the Catacombs' stationary melee block.
BAF_RAVEL_MELEE = BAF_CAT_MELEE


def baf_cat_caster(c):
    """baf_caster()'s spell blocks and stand-and-fight fallback, without the ambush part in front or the walk to Player1."""
    s = baf_caster(c)
    head, tail = BAF_COMMON, s.rindex('\nIF\n  True()\n')
    assert s.startswith(head)
    return s[len(head):tail]


# Alley of Dangerous Angles: the game's own gang scripts (0301raat/0301daat general, 0301ra1..14 etc. default) stay
# in their slots below these overrides. The override only takes the moment the gang turns on the party (or is called
# to help) before the general script can start Attack, which would run until the target died and keep the override from
# casting or using an item. Once the items/spells are gone it matches nothing and the gang scripts fight by hand.
ALLEY_COMMON = '''IF
  Allegiance(Myself,NEUTRAL)
  AttackedBy([PC],DEFAULT)
THEN
  RESPONSE #100
    SetGlobal("0301_{angry}_Angry","AR0301",1)
    Enemy()
    Help()
END

IF
  Allegiance(Myself,NEUTRAL)
  Global("0301_{angry}_Angry","AR0301",1)
THEN
  RESPONSE #100
    ClearActions(Myself)
    Enemy()
END

'''


def alley_common(good):
    return ALLEY_COMMON.format(angry='Good' if good else 'Bad')


def alley_item_script(good, items):
    out = alley_common(good)
    for item, flag, target, cond in items:
        extra = ''.join(f'  {t}\n' for t in cond)
        out += f'''IF
  Allegiance(Myself,ENEMY)
{extra}  Global("{flag}","LOCALS",0)
THEN
  RESPONSE #100
    SetGlobal("{flag}","LOCALS",1)
    UseItem("{item}",{target})
END

'''
    return out


def baf_alley_mage(c, good):
    """The gang member mage: common transition, then the usual spell blocks; no melee fallback, the gang script has it."""
    body = caster_blocks(c)
    fallback = '\nIF\n' + SEES_BAF + '\nTHEN'
    cut = body.rfind(fallback)
    if cut >= 0:
        body = body[:cut]
    out = alley_common(good)
    for block in body.split('\nIF\n')[1:]:
        out += f'\nIF\n  Allegiance(Myself,ENEMY)\n{block}'
    return out


def caster_blocks(c):
    # SetInterrupt(FALSE) .. (TRUE) round every cast: the engine may re-read the script while an action runs.
    # XQ_BUFF (or a timer) is already set by then, so during the casting time the cast block no longer matched, the attack
    # block won and the queued spell was dropped: most casts were lost and the casters just fought hand to hand.
    s = ''

    def block(triggers, before, target, sp):
        first = f'    {before}\n' if before else ''
        face = f'    FaceObject({target})\n' if target != 'Myself' else ''
        return ('\nIF\n' + ''.join(f'  {t}\n' for t in triggers) + f'''  HaveSpell({sp})
THEN
  RESPONSE #100
    SetInterrupt(FALSE)
{first}{face}    Spell({target},{sp})
    SetInterrupt(TRUE)
END
''')
    foe = 'NearestEnemyOf(Myself)'
    for i, sp in enumerate(c['buff'], 1):  # a variable each: with one for all, only the first buff was ever cast
        var = 'XQ_BUFF' + (str(i) if i > 1 else '')
        s += block(SEES + [f'Global("{var}","LOCALS",0)'], f'SetGlobal("{var}","LOCALS",1)', 'Myself', sp)
    for sp in c['heal']:
        s += block(['HPPercentLT(Myself,50)', '!TimerActive(2)'], 'StartTimer(2,30)', 'Myself', sp)
    # First a random pick (one block a spell), then whatever is left in order: the picked spell may be used up or, for one
    # that would hit the caster too (SELF_HIT), the target too close.
    # No timer between two spells: Spell itself waits until the caster's round is up (its casting aura), standing still. With
    # a timer the blocks below won in the meantime and it ran up to fight by hand (hedge wizard, 2026-12-22).
    for sp in c['attack']:  # these come first, while whom they work on is in sight
        for who in PARTY_UNDEAD.get(sp, ()):
            s += block([f'InParty("{who}")', f'LOS("{who}",40)', f'!StateCheck("{who}",STATE_INVISIBLE)', f'!HPPercentLT("{who}",1)'],
                       None, f'"{who}"', sp)
    attack = [sp for sp in c['attack'] if sp not in PARTY_UNDEAD]
    n = len(attack)

    def gap(sp):
        """How far the target must be for this spell."""
        return ([f'!Range({foe},{SELF_HIT[sp]})'] if sp in SELF_HIT else []) + ([f'Range({foe},{REACH})'] if sp in TOUCH else []) + (['!NumCreatureGT([ENEMY],1)'] if sp in ALONE else [])
    for pick in (True, False):
        for i, sp in enumerate(attack, 1):
            t = SEES + gap(sp) + ([f'!StateCheck({foe},{STATE_OF[sp]})'] if sp in STATE_OF else [])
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
'''
    return s


def ally_blocks(c, when):
    """The buffs for the fighter beside the caster (ALLIES), one block a spell and fighter. when: triggers that say nobody fights yet."""
    return ''.join(f'''IF
{''.join(f'  {t}' + chr(10) for t in when)}  Range("{who}",{ALLY_REACH})
  HaveSpell({sp})
THEN
  RESPONSE #100
    SetInterrupt(FALSE)
    FaceObject("{who}")
    Spell("{who}",{sp})
    SetInterrupt(TRUE)
END

''' for sp in c.get('ally', {}) for who in c['to'])


def baf_caster(c):
    # the fighter gets his strength during the hold, in front of the block that makes everybody stand still
    hold = BAF_COMMON.index('IF\n  Global("XQ_IN","LOCALS",0)\n  Global("XQ_HOLD","GLOBAL",1)\n')
    common = BAF_COMMON[:hold] + ally_blocks(c, ['Global("XQ_IN","LOCALS",0)', 'Global("XQ_HOLD","GLOBAL",1)']) + BAF_COMMON[hold:]
    return (RATS_DIE if c.get('pack') else '') + common + caster_blocks(c) + '''
IF
  True()
THEN
  RESPONSE #100
    AttackReevaluate(Player1,30)
END
'''


def baf_under_spawn(name):
    """One of the six AR2000 spawn scripts. Every fixed point creates one squad from the encounters open at the
    party's level band (LevelPartyGT); the last block advances the area's Spawn_Set and hands the area back to AR2000, as
    the game's own scripts do."""
    spec = UNDER_SCRIPTS[name]
    deep = spec['deep']
    out = []
    for px, py in UNDER_SPOTS[spec['spots']]:
        for cond, band in UNDER_BANDS:
            enc = [e for e in UNDER_ENCOUNTERS if e[2] <= band <= e[3] and (deep or not e[4])]
            assert enc, f'{name}: no encounters at level {band}'
            out.append('IF\n  True()\n' + cond + 'THEN\n')
            for _ename, w, _lo, _hi, _deep, codes in enc:
                offs = UNDER_FORM[len(codes)]
                out.append(f'  RESPONSE #{w}\n')
                for code, (dx, dy) in zip(codes, offs):
                    out.append(f'    CreateCreature("{code}",[{px + dx}.{py + dy}],0)\n')
                out.append('    Continue()\n')
            out.append('END\n\n')
    out.append(f'''IF
  True()
THEN
  RESPONSE #100
    SetGlobal("Spawn_Set","AR2000",{spec["next"]})
    SetGlobal("Destroy_Cattys","AR2000",0)
    ChangeAIScript("ar2000",7)
END
''')
    return ''.join(out)


# The hostiles of the Undersigil are made by the area script, so they need no ambush bookkeeping. Like the game's 2000CATI
# creatures they keep to their spawn point, and go when the area script clears the last wave (the area's Destroy_Cattys).
UNDER_START = '''IF
  OnCreation()
THEN
  RESPONSE #100
    SavePlace()
END

IF
  Global("Destroy_Cattys","AR2000",1)
  !Range([PC],30)
THEN
  RESPONSE #100
    DestroySelf()
END

'''
UNDER_POST = '''
IF
  !NearSavedLocationPST(5)
THEN
  RESPONSE #100
    ReturnToSavedPlace()
END

IF
  True()
THEN
  RESPONSE #100
    RandomWalk()
END
'''
BAF_UNDER_MELEE = UNDER_START + BAF_CAT_MELEE + UNDER_POST
STAY_START = UNDER_START[:UNDER_START.index('IF\n  Global("Destroy_Cattys"')]  # only SavePlace(): for one who is made once and must not be cleared away
BAF_UNDER_BOSS = STAY_START + BAF_CAT_MELEE + UNDER_POST


def baf_under_caster(c):
    """An Undersigil caster: the usual HaveSpell + Spell blocks between the two parts above. A buff for the fighter beside it
    goes off before anybody is in sight, in the same pass as SavePlace()."""
    ally = ally_blocks(c, ['!LOS(NearestEnemyOf(Myself),40)'])
    start = UNDER_START.replace('    SavePlace()\n', '    SavePlace()\n    Continue()\n') if ally else UNDER_START
    return start + ally + caster_blocks(c) + UNDER_POST


def baf_baat_spawn(name):
    """One of Baator's four spawn scripts: a squad at each fixed point, then the hand-over, as the game's own do it.
    Spawn_Set belongs to the area AR1000, not to GLOBAL: AR1000CH reads it there."""
    spec, out = BAAT_SCRIPTS[name], []
    for px, py in BAAT_SPOTS[spec['spots']]:
        out.append('IF\n  True()\nTHEN\n')
        for _n, w, codes in BAAT_SQUADS[spec['hard']]:
            out.append(f'  RESPONSE #{w}\n')
            for code in codes:
                out.append(f'    CreateCreature("{code}",[{px}.{py}],0)\n')
            out.append('    Continue()\n')
        out.append('END\n\n')
    out.append(f'''IF
  True()
THEN
  RESPONSE #100
    SetGlobal("Spawn_Set","AR1000",{spec["next"]})
    ChangeAIScript("ar1000",7)
END
''')
    return ''.join(out)


# What the game's 1000FNDS gives Baator's fiends, except that ours look all round (LOS, not See) and stay when AR1000 clears the last wave
# (Destroy_Fiends): each of them is made once and waits for the party.
BAAT_START = STAY_START
BAAT_POST = UNDER_POST.replace('NearSavedLocationPST(5)', 'NearSavedLocationPST(10)')
assert BAAT_POST != UNDER_POST
BAF_BAAT_MELEE = (BAAT_START + BAF_CAT_MELEE + BAAT_POST).replace(',40)', f',{BAAT_SIGHT})')


# The Blood War cutscene at the Pillar (1001CUT4) takes the marilith away while the screen is black, if she still lives. Her own script
# cannot: nobody outside a cutscene runs one while it plays.
BAF_BAAT_CUT = '''IF
  True()
THEN
  RESPONSE #100
    CutSceneId("XQBMAR")
    Wait(4)
    DestroySelf()
END
'''


def baf_baat_assault(c):
    """The pit fiend who comes for Fhjull. Like the fiends with him he leaves the party alone (1101ATTA, his default script, sends him
    at Fhjull) until it attacks one of them: Demons_Hostile. Then he casts. He goes for Fhjull in short turns of his own, because 1101ATTA's Attack
    would hold him until Fhjull is dead, whatever the party does. While that block is on, 1101ATTA is never reached, so its two other jobs are here
    as well: counting the dead (Fhjull calms down when Cutscene is back to 1) and noticing that the party has hit him."""
    fhjull = '''IF
  Die()
THEN
  RESPONSE #100
    IncrementGlobal("Cutscene","AR1101",-1)
END

IF
  AttackedBy([PC],DEFAULT)
  Global("Demons_Hostile","AR1101",0)
THEN
  RESPONSE #100
    SetGlobal("Demons_Hostile","AR1101",1)
    Continue()
END

IF
  Global("Demons_Hostile","AR1101",0)
  !Dead("Fhjull")
  LOS("Fhjull",30)
THEN
  RESPONSE #100
    AttackReevaluate("Fhjull",30)
END

'''
    return fhjull + caster_blocks(c).replace('\nIF\n', '\nIF\n  Global("Demons_Hostile","AR1101",1)\n').replace(',40)', f',{BAAT_SIGHT})').lstrip()


def baf_baat_caster(c):
    return (BAAT_START + caster_blocks(c) + BAAT_POST).replace(',40)', f',{BAAT_SIGHT})')


def baf_once(table):
    """{area: [(global, extra trigger, spots)]}: each group is made once per save, on top of BALDUR.BCS."""
    out = ''
    for area, var, extra, spots in [(a, *row) for a, rows in table.items() for row in rows]:
        made = ''.join(f'    CreateCreature("{r}",[{x}.{y}],{face})\n' for r, x, y, face in spots)
        out += (f'IF\n  AreaCheck("{area}")\n  Global("{var}","GLOBAL",0)\n' + (f'  {extra}\n' if extra else '')
                + f'THEN\n  RESPONSE #100\n    SetGlobal("{var}","GLOBAL",1)\n{made}    Continue()\nEND\n\n')
    return out


# What the 18 scripts of the Hive Thugs (0100THG1 ... 0400THG5) share, without their Attack: that runs until the target is dead, so
# a caster turned hostile by it would never cast. Ours only turns hostile here and the spell blocks take over. Everything not
# caught here (running away under half hp, standing about, walking back after a talk) is left to the thug's own script, which the
# INI puts in a lower slot. RandomNum(3,0) and timer 1 are the thugs' own.
# The call for help ends in Continue(), so the first spell starts in the same pass. Without it the call was a pass of its own (16 ticks), and
# PST Forever's turn-based mode took that for "chose nothing" and ordered an attack: every one of them hit somebody first.
HIVE_COMMON = '''IF
  OnCreation()
THEN
  RESPONSE #100
    ChangeTeam(Myself,THUGS)
END

IF
  Allegiance(Myself,NEUTRAL)
  AttackedBy([PC],DEFAULT)
THEN
  RESPONSE #100
    Enemy()
    Help()
END

''' + ''.join(f'''IF
  Allegiance(Myself,NEUTRAL)
  Help([ANYONE])
  Team(LastTrigger,{team})
  {no}LOS(LastAttackerOf(LastHelp),40)
THEN
  RESPONSE #100
    Enemy()
{walk}END

''' for team in ('HARLOTS', 'THUGS')
    for no, walk in (('', ''), ('!', '    AttackReevaluate(LastAttackerOf(LastHelp),30)\n'))) + '''IF
  Global("AR0109_Visited","GLOBAL",0)
  Allegiance(Myself,NEUTRAL)
  !TimerActive(1)
  RandomNum(3,0)
  Range([PC],20)
THEN
  RESPONSE #100
    Enemy()
END

IF
  Global("AR0109_Visited","GLOBAL",0)
  Allegiance(Myself,NEUTRAL)
  !TimerActive(1)
THEN
  RESPONSE #100
    StartTimer(1,15)
END

IF
  Allegiance(Myself,ENEMY)
  Global("XQ_CALL","LOCALS",0)
''' + SEES_BAF + '''
THEN
  RESPONSE #100
    SetGlobal("XQ_CALL","LOCALS",1)
    Help()
    Continue()
END
'''


def baf_hive_caster(c):
    """baf_caster()'s spell blocks, for a hostile one only, behind HIVE_COMMON. Under half hp it heals, then runs like the thugs."""
    s = baf_caster(c)
    assert s.startswith(BAF_COMMON)
    out = HIVE_COMMON
    for block in s[len(BAF_COMMON):s.rindex('\nIF\n  True()\n')].split('\nIF\n')[1:]:
        well = '' if 'HPPercentLT(Myself,50)' in block else '  !HPPercentLT(Myself,50)\n'
        out += f'\nIF\n  Allegiance(Myself,ENEMY)\n{well}{block}'
    return out


# The generic Dustmen are neutral until the party (or a Mortuary alert, or the bar's Angry global) turns them hostile.
# Their own script, still in the default slot, does the talking, patrol, running away under half hp and the fight by hand.
# It must not start Attack while our caster still has spells: Attack would run until the target dies and we would never
# cast. So our override takes that turn itself, as the Hive casters do, and reproduces the side effects the game's own
# scripts have on the hit that turns a Dustman hostile (the Mortuary alert and the Gathering Dust Bar's Angry global).
DUST_COMMON = '''IF
  Allegiance(Myself,NEUTRAL)
  AttackedBy([PC],DEFAULT)
  OR(2)
    AreaCheck("AR0201")
    AreaCheck("AR0203")
THEN
  RESPONSE #100
    SetGlobal("Mortuary_Alert","GLOBAL",1)
    Enemy()
END

IF
  Allegiance(Myself,NEUTRAL)
  AttackedBy([PC],DEFAULT)
  AreaCheck("AR0205")
THEN
  RESPONSE #100
    Enemy()
    SetGlobal("0205_Angry","AR0205",1)
    Help()
END

IF
  Allegiance(Myself,NEUTRAL)
  AttackedBy([PC],DEFAULT)
  !AreaCheck("AR0201")
  !AreaCheck("AR0203")
  !AreaCheck("AR0205")
THEN
  RESPONSE #100
    Enemy()
    Help()
END

IF
  Allegiance(Myself,NEUTRAL)
  Help([ANYONE])
  Team(LastTrigger,DUSTMAN)
THEN
  RESPONSE #100
    Enemy()
END

IF
  Allegiance(Myself,NEUTRAL)
  AreaCheck("AR0205")
  Help([ANYONE])
  !Help([PC])
THEN
  RESPONSE #100
    Enemy()
END
'''


def baf_dust_caster(c):
    """Only the spells: DUST_COMMON takes the turn when the Dustman turns hostile; the game's script stays below and
    handles talk, patrol, running away and melee once the spells are used up. Attack spells are not gated by hp: a 4 hp
    Dustman loses half from one hit and would otherwise never cast. The game's own script still runs it away after the
    spell is spent."""
    body = caster_blocks(c)
    fallback = '\nIF\n' + SEES_BAF + '\nTHEN'
    cut = body.rfind(fallback)
    if cut >= 0:  # caster_blocks' own stand-and-fight fallback; the game's script is below us for that
        body = body[:cut]
    out = DUST_COMMON
    for block in body.split('\nIF\n')[1:]:
        out += f'\nIF\n  Allegiance(Myself,ENEMY)\n{block}'
    return out


# Collector mages (component 14). The game's generic Collectors stay neutral and talk until someone hits them; ours keep
# that, and the game's per-section default script (0101CL1 etc.) still sits below for patrol. A Collector's team is
# unaligned, so this override does not call Help(): only the one that was attacked turns hostile and casts. Once its two
# spells are spent, the ordinary caster fallback fights with its knife.
COLL_COMMON = '''IF
  Allegiance(Myself,NEUTRAL)
  AttackedBy([PC],DEFAULT)
THEN
  RESPONSE #100
    Enemy()
END

'''


def baf_collector_caster(c):
    """COLL_COMMON and the spell blocks, every one of them only while hostile, then the stand-and-fight fallback."""
    out = COLL_COMMON
    for block in caster_blocks(c).split('\nIF\n')[1:]:
        out += f'\nIF\n  Allegiance(Myself,ENEMY)\n{block}'
    return out


# The Starved Dog Mage of the Tenement of Thugs (component 12). Its CRE is hostile from the start (EA 255, as the game's
# SDVET), so it needs none of the ambush XQ_IN / XQ_GEN bookkeeping. It keeps the old veteran's kill global and its
# SPECIFIC at 1041,2000 (0403GANG gave SPECIFIC 64 to the speaker's list), calls for help like the gang scripts, and
# casts before fighting by hand. The call for help ends in Continue() so it does not cost the first spell a pass.
def tenement_common():
    out = '''IF
  Die()
THEN
  RESPONSE #100
    IncrementGlobal("Kill_SDThug","GLOBAL",1)
END

'''
    for t in TENEMENT.values():
        for old, new, x, y, spec in t['replace']:
            if spec:
                out += f'''IF
  OnCreation()
  NearLocation(Myself,{x},{y},0)
THEN
  RESPONSE #100
    ChangeSpecifics(Myself,{spec})
END

'''
    return out + f'''IF
{SEES_BAF}
THEN
  RESPONSE #100
    Help()
    Continue()
END

'''


TENEMENT_COMMON = tenement_common()


def baf_tenement_sybil():
    """Sybil's item use in the override slot above the game's 0403HIVR. Her own script still does the quest, the
    betrayal, the run for help and the fighting; each charm is used once, and only when she has an enemy in sight. The
    local flags keep her from using a charm twice, and the default script runs whenever no charm block matches."""
    return '''IF
  HPPercentLT(Myself,50)
  Global("XQ_SYB_BLOOD","LOCALS",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_SYB_BLOOD","LOCALS",1)
    UseItem("BLOOCHRM",Myself)
END

IF
  Global("XQ_SYB_BONE","LOCALS",0)
  LOS(NearestEnemyOf(Myself),40)
  !StateCheck(NearestEnemyOf(Myself),STATE_INVISIBLE)
THEN
  RESPONSE #100
    SetGlobal("XQ_SYB_BONE","LOCALS",1)
    UseItem("BONECHRM",Myself)
END

IF
  Global("XQ_SYB_ADDER","LOCALS",0)
  LOS(NearestEnemyOf(Myself),40)
  !StateCheck(NearestEnemyOf(Myself),STATE_INVISIBLE)
THEN
  RESPONSE #100
    SetGlobal("XQ_SYB_ADDER","LOCALS",1)
    UseItem("ADDRTEAR",NearestEnemyOf(Myself))
END
'''


def baf_tenement_caster(c):
    """The tenement mage: TENEMENT_COMMON, the caster blocks, then the gang's help and alarm reactions (no running at Player1
    from across the map: it stays at its post until it sees the party or is called)."""
    return TENEMENT_COMMON + caster_blocks(c) + '''
IF
  AttackedBy([PC],DEFAULT)
THEN
  RESPONSE #100
    Enemy()
    Help()
    AttackReevaluate(LastAttackerOf(Myself),30)
END

IF
  Help([ANYONE])
  Faction(LastTrigger,8)
THEN
  RESPONSE #100
    Enemy()
    Help()
    MoveToObject(Protagonist)
    AttackReevaluate(NearestEnemyOf(LastHelp),30)
END

IF
  GlobalGT("Tenement_Alarm","AR0403",0)
  !Global("Sybil_Betrayed","GLOBAL",1)
THEN
  RESPONSE #100
    Enemy()
    Help()
    MoveToObject(Protagonist)
    AttackReevaluate(NearestEnemyOf(LastHelp),30)
END

IF
  !NearSavedLocationPST(0)
  !LOS(NearestEnemyOf(Myself),40)
THEN
  RESPONSE #100
    ReturnToSavedPlace()
END
'''


def tp2_spells(c):
    '''The caster's memorised spells, in place of the template's.'''
    out = ['  REMOVE_KNOWN_SPELLS', '  REMOVE_MEMORIZED_SPELLS']
    for sp, n in sorted({**c['attack'], **c['buff'], **c['heal'], **c['ally']}.items()):
        kind, res = ('priest', 'SPPR') if sp < 2000 else ('wizard', 'SPWI')
        lvl = sp // 100 % 10 - 1
        out += [f'  ADD_KNOWN_SPELL ~{res}{sp % 1000}~ #{lvl} ~{kind}~',
                f'  ADD_MEMORIZED_SPELL ~{res}{sp % 1000}~ #{lvl} ~{kind}~ ({n})']
    return out


# Trash Warrens thugs (component 16). The new casters sit in the override slot above the area's own thug scripts,
# which stay in their slots for dialogue, help, running and the walk back. They stay neutral until attacked or called
# by another thug (no spontaneous aggro: the thugs in AR0108 can be talked to). While hostile they call Help once; the
# rest is the Hive casters' spell logic, including no attack spells under half hp so the priest can heal first.
TRASH_COMMON = '''IF
  Allegiance(Myself,NEUTRAL)
  AttackedBy([PC],DEFAULT)
THEN
  RESPONSE #100
    Enemy()
    Help()
END

''' + ''.join(f'''IF
  Allegiance(Myself,NEUTRAL)
  Help([ANYONE])
  Team(LastTrigger,THUGS)
  {no}LOS(LastAttackerOf(LastHelp),40)
THEN
  RESPONSE #100
    Enemy()
{walk}END

''' for no, walk in (('', ''), ('!', '    AttackReevaluate(LastAttackerOf(LastHelp),30)\n'))) + '''IF
  Allegiance(Myself,ENEMY)
  Global("XQ_CALL","LOCALS",0)
''' + SEES_BAF + '''
THEN
  RESPONSE #100
    SetGlobal("XQ_CALL","LOCALS",1)
    Help()
    Continue()
END
'''

# The brute has no casting to do: this override matches nothing, so the thug's own area scripts run as they did.
TRASH_MELEE = '''IF
  Global("XQ_TRASH_NEVER","GLOBAL",1)
THEN
  RESPONSE #100
    Continue()
END
'''


def baf_trash_caster(c):
    """TRASH_COMMON and the Hive casters' spell blocks: hostile only, attack spells above half hp, heals below."""
    s = baf_caster(c)
    assert s.startswith(BAF_COMMON)
    out = TRASH_COMMON
    for block in s[len(BAF_COMMON):s.rindex('\nIF\n  True()\n')].split('\nIF\n')[1:]:
        well = '' if 'HPPercentLT(Myself,50)' in block else '  !HPPercentLT(Myself,50)\n'
        out += f'\nIF\n  Allegiance(Myself,ENEMY)\n{well}{block}'
    return out


# Curst casters (component 20). The game's Curst guards and thugs are neutral until attacked, called or (guards) they
# see the party, and their own scripts then start Attack, which runs until the target is dead and never lets a caster
# get to a spell. Our override takes that transition itself and casts while hostile; the actor's own general/default
# scripts stay below for patrol, Die() globals and fighting by hand once the spells are gone. The AR0702 guards are
# moved to team 49 by their script; copy that here because an override block can take the OnCreation pass first.
# In the prison the guards attack on sight (0702GARD's See([PC])). Ours look for [PC] themselves, a bit further, to turn hostile before that. A
# neutral creature has no NearestEnemyOf(), so SEES never matched here: 0702GARD's Attack won and the captain cast nothing at all (curst_captain.lua, 2026-12-31).
CURST_COMMON = '''IF
  OnCreation()
  AreaCheck("AR0702")
THEN
  RESPONSE #100
    ChangeTeam(Myself,49)
END

IF
  Allegiance(Myself,NEUTRAL)
  AttackedBy([PC],DEFAULT)
THEN
  RESPONSE #100
    Enemy()
    Help()
END

IF
  Allegiance(Myself,NEUTRAL)
  Help([ANYONE])
  !Help([PC])
THEN
  RESPONSE #100
    Enemy()
END

IF
  Allegiance(Myself,NEUTRAL)
  AreaCheck("AR0702")
  LOS([PC],40)
  !StateCheck([PC],STATE_INVISIBLE)
THEN
  RESPONSE #100
    Enemy()
    Help()
END

'''

# The Curst Guard Captain heals a guard who has called for help (the actor's own AI already makes a hurt guard call
# Help() when it is struck). LastHelp is the guard, and Team 49 is the prison's guard team and 31 the town guard team.
# The same heal spells are also in the generic self-heal blocks below.
def curst_heal_blocks(c):
    out = ''
    for sp in c['heal']:
        out += f'''IF
  Allegiance(Myself,ENEMY)
  Help([ANYONE])
  LOS(LastHelp,40)
  OR(2)
    Team(LastHelp,49)
    Team(LastHelp,31)
  HPPercentLT(LastHelp,50)
  HaveSpell({sp})
THEN
  RESPONSE #100
    SetInterrupt(FALSE)
    FaceObject(LastHelp)
    Spell(LastHelp,{sp})
    SetInterrupt(TRUE)
END
'''
    return out


def baf_curst_caster(c):
    """CURST_COMMON, the captain's heal-another-guard blocks, then the usual spell blocks while hostile."""
    s = baf_caster(c)
    assert s.startswith(BAF_COMMON)
    out = CURST_COMMON + curst_heal_blocks(c)
    # No "attack spells only above half hp" as for the Hive's: who had nothing to heal with matched no block below half and was left to
    # 0702GARD's Attack for the rest of the fight. The heal blocks come first anyway.
    for block in s[len(BAF_COMMON):s.rindex('\nIF\n  True()\n')].split('\nIF\n')[1:]:
        out += f'\nIF\n  Allegiance(Myself,ENEMY)\n{block}'
    return out


def baf_wrat_caster(c):
    """The Wererat Shaman: the usual spell blocks, only while the game's own wererat AI has made it hostile. That AI stays
    in the section's script slots for patrol, calls for help, and the fight by hand once the spells are spent, so there is
    no fallback here and no ambush bookkeeping. Under half hp it heals before attacking."""
    s = baf_caster(c)
    assert s.startswith(BAF_COMMON)
    out = ''
    for block in s[len(BAF_COMMON):s.rindex('\nIF\n  True()\n')].split('\nIF\n')[1:]:
        well = '' if 'HPPercentLT(Myself,50)' in block else '  !HPPercentLT(Myself,50)\n'
        out += f'\nIF\n  Allegiance(Myself,ENEMY)\n{well}{block}'
    return out


CURST_GONE_SCRIPT = '''IF
  True()
THEN
  RESPONSE #100
    DestroySelf()
END
'''


def baf_curst_add(add=None):
    """The one-time guard and two officers near Trias's cage (AR0702), or another table like CURST_ADD, on top of BALDUR.BCS."""
    out = ''
    for ar, t in (add or CURST_ADD).items():
        made = ''.join(f'    CreateCreature("{cre}",[{x}.{y}],{face})\n' for cre, x, y, face in t['spots'])
        out += f'''IF
  AreaCheck("{ar}")
  Global("{t['global_name']}","GLOBAL",0)
THEN
  RESPONSE #100
    SetGlobal("{t['global_name']}","GLOBAL",1)
{made}    Continue()
END

'''
    return out


# Escaped prisoners (component 24): hostile from the start, they stay at their spot until they see the party.
ESC_START = '''IF
  OnCreation()
THEN
  RESPONSE #100
    SavePlace()
END

'''


def baf_escaped(c=None):
    """An escaped prisoner's script, with the spell blocks for a caster."""
    return (ESC_START + (caster_blocks(c) if c else BAF_CAT_MELEE) + UNDER_POST).replace(',40)', f',{ESC_SIGHT})')


# Dead Nations (component 25): this override takes the moment the party hits a peaceful skeleton, before the game's script starts
# an Attack that would run until the target is dead, and raises the same alarm (Undead_Alert, a variable of the area AR1500). Then
# it casts. In the war between skeletons and ghouls (Ghoul_Attack) the game's 1500BDZ does everything.
DEAD_COMMON = '''IF
  !Allegiance(Myself,ENEMY)
  !Global("Ghoul_Attack","GLOBAL",1)
  AttackedBy([PC],DEFAULT)
THEN
  RESPONSE #100
    SetGlobal("Undead_Alert","AR1500",1)
    Enemy()
END

'''


def baf_dead_caster(c):
    out = DEAD_COMMON
    for block in caster_blocks(c).split('\nIF\n')[1:]:
        out += f'\nIF\n  Allegiance(Myself,ENEMY)\n  !Global("Ghoul_Attack","GLOBAL",1)\n{block}'
    return out


# ------------------------------------------------------------------ tp2
# From 11 up the average of the 2nd edition warrior's five saves: BG2's level 12 elementals 7/9/8/8/10, its pit fiend 5/7/6/5/8 (cre_full.csv)
SAVES = {1: 16, 2: 15, 3: 15, 4: 14, 5: 13, 6: 13, 7: 12, 8: 11, 9: 11, 10: 10, 11: 8, 12: 8, 13: 6, 14: 6, 15: 5, 16: 5,
         **{n: 4 for n in range(17, 31)}}


def tp2_creature(res, c):
    sv = SAVES.get(c['lvl'], 10)
    own = c['hive'] or c['dust'] or c['coll']  # the Hive Thugs, Dustmen and Collectors keep the template's second name, dialogue and death variable
    hostile = c['tomb'] or c['ten'] or c['cat'] or c['rav'] or c['under'] or c['baat'] or c['part'] == 'esc'
    ea = 128 if c.get('neutral') else (255 if hostile else 128)  # neutral=True: a Tenement creature that must not start hostile (Sybil)
    p = [f'COPY_EXISTING ~{c["tpl"]}.CRE~ ~override/{res}.CRE~']
    if not c.get('keepname'):
        p.append(f'  SAY NAME1 @{c["tra"]}')
        if not own:
            p.append(f'  SAY NAME2 @{c["tra"]}')
    p += [f'  WRITE_LONG 0x14 {c["xp"]}', f'  WRITE_SHORT 0x24 {c["hp"]}', f'  WRITE_SHORT 0x26 {c["hp"]}',
          f'  WRITE_SHORT 0x46 {c["ac"] & 65535}', f'  WRITE_SHORT 0x48 {c["ac"] & 65535}',
          f'  WRITE_BYTE 0x52 {c["th"] & 255}', f'  WRITE_BYTE 0x53 {c["att"]}',
          *([] if c['dust'] or c['coll'] else [f'  FOR (i = 0x54; i < 0x59; ++i) BEGIN WRITE_BYTE i {sv} END']),  # Dustmen and Collectors keep the template's saves
          f'  WRITE_BYTE 0x234 {c["lvl"]}',
          f'  WRITE_BYTE 0x270 {ea}',  # hostile: the Mausoleum's dead, the Tenement's dogs, the Catacombs' dead, Ravel's Maze, the Undersigil, Baator and the escaped prisoners; an ambusher is neutral until the script's Enemy() (XQ_HOLD)
          f'  WRITE_ASCII 0x248 ~{c["ai"]}~ #8',
          '  FOR (i = 0x250; i < 0x270; i += 8) BEGIN WRITE_ASCII i ~~ #8 END',
          ]
    if c.get('dflt'):  # the script an actor made by CreateCreature runs (no ARE actor above it)
        p.append(f'  WRITE_ASCII 0x268 ~{c["dflt"]}~ #8')
    if own:  # still the thug/Dustman/Collector: its dialogue, its second name and no death variable of its own
        p += [f'  WRITE_BYTE 0x{dict(cls=0x273, int=0x23A, wis=0x23B)[k]:X} {v}' for k, v in own.items()]
    else:
        if not c.get('keepdlg'):
            p.append('  WRITE_ASCII 0x2CC ~~ #8')
        if not c.get('keepdv'):
            p.append(f'  WRITE_ASCII 0x280 ~{res}~ #32')
    if c.get('cls') is not None:
        p.append(f'  WRITE_BYTE 0x273 {c["cls"]}')  # class: 1 mage, 3 cleric
    if isinstance(c.get('tw'), dict):
        p += [f'  WRITE_BYTE 0x{dict(cls=0x273, int=0x23A, wis=0x23B)[k]:X} {v}' for k, v in c['tw'].items()]
    if isinstance(c.get('alley'), dict):
        p += [f'  WRITE_BYTE 0x{dict(cls=0x273, int=0x23A, wis=0x23B)[k]:X} {v}' for k, v in c['alley'].items()]
    if isinstance(c.get('curst'), dict):
        p += [f'  WRITE_BYTE 0x{dict(cls=0x273, int=0x23A, wis=0x23B)[k]:X} {v}' for k, v in c['curst'].items()]
    if isinstance(c.get('wshm'), dict):
        p += [f'  WRITE_BYTE 0x{dict(cls=0x273, int=0x23A, wis=0x23B)[k]:X} {v}' for k, v in c['wshm'].items()]
    if isinstance(c.get('wrmg'), dict):
        p += [f'  WRITE_BYTE 0x{dict(cls=0x273, int=0x23A, wis=0x23B)[k]:X} {v}' for k, v in c['wrmg'].items()]
    if c.get('mind'):
        p += [f'  WRITE_BYTE 0x{dict(cls=0x273, int=0x23A, wis=0x23B)[k]:X} {v}' for k, v in c['mind'].items()]
    if not c['keep']:
        p += [f'  WRITE_BYTE 0x238 {c["st"]}', f'  WRITE_BYTE 0x23C {c["dx"]}', f'  WRITE_BYTE 0x23D {c["co"]}',
              '  REMOVE_CRE_ITEMS']
        if c['wpn'] is not None:  # wpn=None is the unarmed boss: no weapon item at all
            p.append(f'  ADD_CRE_ITEM ~{weapon(c)}~ #0 #0 #0 ~NONE~ ~WEAPON1~ EQUIP')
        if c['loot']:
            # PST's own random treasure: the engine swaps RNDTRE0n for a d20 pick from row n of RNDTREAS.2DA
            p.append(f'  ADD_CRE_ITEM ~RNDTRE0{c["loot"]}~ #0 #0 #0 ~NONE~ ~INV5~')
    if c['rearm']:  # the template's items, but this weapon
        p.append(f'  REPLACE_CRE_ITEM ~{c["rearm"]}~ #0 #0 #0 ~NONE~ ~WEAPON1~ EQUIP')
    gear = c.get('gear', {})
    for item, slot in ((gear.get('imm'), 'RRING'), (GEAR_REGEN if gear.get('regen') else None, 'HELMET'), (gear.get('mind'), 'LRING')):
        if item:  # the slots PST's own monsters have them in; REPLACE also drops what a keep=True template has there
            p.append(f'  REPLACE_CRE_ITEM ~{item}~ #0 #0 #0 ~NONE~ ~{slot}~')
    if c['tpl'].startswith('CORNUG') and gear.get('imm') and not gear.get('regen'):
        p.append('  REMOVE_CRE_ITEM ~REGEN02~')  # the Cornugon's; a marilith does not regenerate (BG2 DEMOSUM1, MM p.337)
    for i, item in enumerate(c.get('items', ()), 1):
        # the Alley's charms and Murk bottle are one-use items: one charge, as CHOSMAGE and APPRENT2 carry theirs
        p.append(f'  ADD_CRE_ITEM ~{item}~ #1 #0 #0 ~NONE~ ~INV{i}~')
    for k in c.get('own', []):
        p.append(f'  WRITE_BYTE 0x{dict(st=0x238, dx=0x23C, co=0x23D)[k]:X} {c[k]}')
    for k, v in c.get('extra', {}).items():
        p.append(f'  WRITE_BYTE 0x{EXTRA[k][0]:X} {v & 255}')
        if k in ('res_fire', 'res_cold'):  # magic fire and magic cold have bytes of their own; the game's monsters have the same number in both
            p.append(f'  WRITE_BYTE 0x{dict(res_fire=0x5E, res_cold=0x5F)[k]:X} {v & 255}')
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


def shadow_weapon():
    """The Catacombs' Large Shadow XQCSHD uses XQSHADW, a copy of PST's SHADOW1 whose 2d4 attack is crushing instead of
    slashing (owner, 2027-01-01). The Hive Shadow and the game's own SHADOW1/2/3 stay slashing. Every melee ability
    header carries the damage type at 0x1C (2 = crushing, 3 = slashing): [VERIFIED: pstee_clean SHADOW1.ITM;
    research/tools/itm_spl.py DAMAGE_TYPES]."""
    return ('COPY_EXISTING ~SHADOW1.ITM~ ~override/XQSHADW.ITM~\n'
            '  READ_LONG 0x64 ext\n'
            '  READ_SHORT 0x68 n\n'
            '  FOR (i = 0; i < n; ++i) BEGIN\n'
            '    WRITE_SHORT (ext + i * 0x38 + 0x1C) 2\n'
            '  END\n')


def tp2_items(which):
    """The mod's own weapons: with a sprite layer (wanim), or with a hit that paralyses half the time (hold seconds, save against death).
    which: True the Mausoleum, False the ambush component, 'cat' the Catacombs component, 'under' the Undersigil, 'esc' the escaped prisoners."""
    if which == 'cat':
        sel = lambda c: c['cat']
    elif which == 'under':
        sel = lambda c: c['under']
    elif which == 'esc':
        sel = lambda c: c['part'] == which
    elif which is True:
        sel = lambda c: c['tomb']
    else:
        sel = lambda c: not c['tomb'] and not c['cat'] and not c['alley'] and not c['under'] and not c['curst'] and not c['wshm'] and not c['wrmg'] and not c['baat'] and not c['part']
    out = ''
    for w, c in {weapon(c): c for c in C.values() if sel(c) and (c['wanim'] or c['hold'])}.items():
        out += f'COPY_EXISTING ~{c["wpn"]}.ITM~ ~override/{w}.ITM~\n'
        if c['wanim']:
            out += f'  WRITE_ASCII 0x22 ~{c["wanim"]}~ #2\n'
        if c['hold']:
            # opcode 109 as in BG2 and IWD's GHAST1 and PST's M3CTEETH; EA 0 = anyone; saving throw 4 = death
            out += ('  LPF ADD_ITEM_EFFECT INT_VAR type = 1 opcode = 109 target = 2 timing = 0 parameter1 = 0 parameter2 = 2 '
                    f'duration = {c["hold"]} probability1 = 50 savingthrow = 4 END\n')
    if which == 'cat':  # only the Catacombs' Large Shadow; the Hive Shadow keeps PST's SHADOW1
        out += shadow_weapon()
    return out


def tpa_gear():
    """The creature-only items of GEAR. Every component with a creature that needs one includes this file (with_gear)."""
    out = '// The monsters\' own immunities: undroppable, unseen. Generated by research/tools/mapgen/modgen.py.\n'
    eq = '  LPF ADD_ITEM_EQEFFECT INT_VAR opcode = {} target = 1 timing = 2 parameter1 = {} parameter2 = {} END\n'
    for item, (blocks, poison) in GEAR_ITEMS.items():
        out += f'COPY_EXISTING ~PLUS1IM.ITM~ ~override/{item}.ITM~\n  LPF DELETE_ITEM_EQEFFECT INT_VAR opcode_to_delete = 120 END\n'
        out += ''.join(eq.format(101, 0, op) for op in blocks) + (eq.format(173, 100, 0) if poison else '')
    out += (f'COPY_EXISTING ~REGEN02.ITM~ ~override/{GEAR_REGEN}.ITM~\n  LPF DELETE_ITEM_EQEFFECT INT_VAR opcode_to_delete = 98 END\n'
            + eq.format(98, 3, 3))
    for item, (base, kind) in GEAR_WEAPONS.items():
        out += (f'COPY_EXISTING ~{base}.ITM~ ~override/{item}.ITM~\n  LPF ADD_ITEM_EFFECT INT_VAR type = 1 opcode = 12 target = 2 timing = 1 '
                f'parameter2 = {kind} dicenumber = 1 dicesize = 6 END\n')
    return out


def with_gear(tpa):
    """A component's file, with gear.tpa included in front when one of its creatures carries something from there."""
    if not any(f'~{i}~' in tpa for i in (*GEAR_ITEMS, GEAR_REGEN, *GEAR_WEAPONS)):
        return tpa
    head, rest = tpa.split('\n', 1)
    assert head.startswith('//'), head
    return f'{head}\nINCLUDE ~pst_encounters/lib/gear.tpa~\n{rest}'


def tomb_ini(ar):
    """(critters of the enter group, the new sections) for AR0208.INI / AR0209.INI."""
    t, used, text = TOMB[ar], [], ''

    def add(e):
        nonlocal text
        if isinstance(e, str):
            used.append(TOMB_KEPT[e])
            return e
        res, spec, x, y, face_ = e
        used.append(spec)
        name = f'xq{ar[2:]}_{spec}'
        scripts = ''
        if res not in C:  # one more of the game's skeletons, with the script its neighbours have
            scripts = 'script_general    = 0208atak\n'
        text += (f'[{name}]\nspec_var          = GLOBAL::{t["var"]}\nspec              = [0.0.0.0.0.0.{spec}]\n'
                 f'cre_file          = {res.lower()}\nai_specifics      = {spec}\n{scripts}'
                 f'spawn_point       = [{x}.{y}:{face_}]\nfind_safest_point = TRUE\n\n')
        return name
    enter = [add(e) for _, g in t['groups'] for e in g]
    used += [e[1] for e in t['trap']]  # placed by TOMB_TRAP
    assert len(used) == len(set(used)), f'{ar}: a SPECIFIC is used twice'
    assert TOMB_NEEDS[ar] <= set(used), f'{ar}: SPECIFICs the area script waits for: {TOMB_NEEDS[ar] - set(used)}'
    # Ours go first: the area script ends the round once all of the game's numbers are there.
    enter.sort(key=lambda n: not n.startswith('xq'))
    return enter, text


# The ambush in the east corridor. The game's own way (AR0208.BCS sets a variable, the INI group [trap] looks at it now and
# then) brought the skeletons late or only two of four (mausoleum.lua, 2026-12-26), so the area script places ours itself, on
# the game's own trigger and only once, before its block for the old ones. The default script walks them to the middle.
TRAP_CRE = {'XQTSKS': 'XQTTPS', 'XQTSKA': 'XQTTPA'}


def baf_tomb_trap():
    made = ''.join(f'    CreateCreature("{TRAP_CRE[r]}",[{x}.{y}],{face_})\n' for r, _, x, y, face_ in TOMB['AR0208']['trap'])
    return f"""IF
  !BitCheck("0208_Status","AR0208",BIT1)
  !Dead("Strahan")
  NearLocation([PC],4040,2502,17)
THEN
  RESPONSE #100
    BitSet("0208_Status","AR0208",BIT1)
{made}END
"""


def tpa_mausoleum():
    out = '''// Optional component: the Mausoleum's undead (AR0208, AR0209). Generated by research/tools/mapgen/modgen.py.
INCLUDE ~pst_encounters/lib/ports.tpa~
COMPILE ~pst_encounters/baf/tomb~
''' + tp2_items(True) + ''.join(tp2_creature(r, c) for r, c in sorted(C.items()) if c['tomb'])
    first = {'AR0208': '0208sk1', 'AR0209': 'skel1'}
    for ar in TOMB:
        enter, text = tomb_ini(ar)
        out += f'COPY_EXISTING ~{ar}.INI~ ~override~\n'
        find = f'~^critters[ %TAB%]*=[ %TAB%]*{first[ar]},[^%WNL%]*~'
        out += (f'  SET n = INDEX_BUFFER(CASE_INSENSITIVE {find})\n'
                f'  PATCH_IF (n < 0) BEGIN PATCH_FAIL ~{ar}.INI: another mod changed this spawn list~ END\n'
                f'  REPLACE_TEXTUALLY CASE_INSENSITIVE {find} ~critters={",".join(enter)}~\n')
        out += f'APPEND ~{ar}.INI~ ~\n{text}~\n'
    for res, new in TRAP_CRE.items():
        out += f'COPY_EXISTING ~{res}.CRE~ ~override/{new}.CRE~\n  WRITE_ASCII 0x268 ~0208TSKL~ #8\n'
    return out + 'EXTEND_TOP ~AR0208.BCS~ ~pst_encounters/baf/tomb/XQTTRAP.baf~\n'


def tpa_hive():
    out = '''// Optional component: one in three respawning Hive Thugs is a priest or a wizard. Generated by research/tools/mapgen/modgen.py.
COMPILE ~pst_encounters/baf/hive~
''' + ''.join(tp2_creature(r, C[r]) for r in HIVE_CRE)
    find = '~^cre_file[ %TAB%]*=[ %TAB%]*\\(thugb1[a-g]\\)[ %TAB%]*\\([%WNL%]\\)~'
    new = 'cre_file = ' + ','.join(['\\1'] * HIVE_THUGS + [r.lower() for r in HIVE_CRE]) + '\\2'
    for ar in HIVE:
        out += (f'COPY_EXISTING ~{ar}.INI~ ~override~\n'
                f'  SET n = INDEX_BUFFER(CASE_INSENSITIVE {find})\n'
                f'  PATCH_IF (n < 0) BEGIN PATCH_FAIL ~{ar}.INI: no Hive Thugs in it, another mod changed them~ END\n'
                f'  REPLACE_TEXTUALLY CASE_INSENSITIVE {find} ~{new}~\n')
    return out


def tpa_dust():
    out = '''// Optional component: one in three respawning generic Dustmen is a priest or a wizard. Generated by research/tools/mapgen/modgen.py.
COMPILE ~pst_encounters/baf/dust~
''' + ''.join(tp2_creature(r, C[r]) for r in DUST_CRE)
    for area, templates in DUST_INI.items():
        out += f'COPY_EXISTING ~{area}.INI~ ~override~\n'
        for tmpl in templates:
            mage, priest = DUST[tmpl]
            find = f'~^cre_file[ %TAB%]*=[ %TAB%]*\\({tmpl}\\)[ %TAB%]*\\([%WNL%]\\)~'
            new = 'cre_file = ' + ','.join(['\\1'] * 4 + [mage.lower(), priest.lower()]) + '\\2'
            out += (f'  SET n = INDEX_BUFFER(CASE_INSENSITIVE {find})\n'
                    f'  PATCH_IF (n < 0) BEGIN PATCH_FAIL ~{area}.INI: no cre_file for {tmpl}, another mod changed it~ END\n'
                    f'  REPLACE_TEXTUALLY CASE_INSENSITIVE {find} ~{new}~\n')
    # Two of the generic Dustmen placed in AR0200 (a third) are fixed casters. Their place, facing, name and scripts
    # stay; only the CRE changes, and its own override script takes over the casting.
    out += 'COPY_EXISTING ~AR0200.ARE~ ~override~\n  READ_LONG 0x54 actors\n  READ_SHORT 0x58 actor_count\n'
    for old, new, x, y in DUST_ARE['AR0200']:
        out += (f'  SET found = 0\n'
                f'  FOR (i = 0; i < actor_count; ++i) BEGIN\n'
                f'    SET off = actors + i * 0x110\n'
                f'    SET o = off + 0x80\n'
                f'    READ_ASCII o cre\n'
                f'    SET o = off + 0x20\n'
                f'    READ_SHORT o ax\n'
                f'    SET o = off + 0x22\n'
                f'    READ_SHORT o ay\n'
                f'    PATCH_IF (~%cre%~ STRING_EQUAL_CASE ~{old}~) AND (ax = {x}) AND (ay = {y}) BEGIN\n'
                f'      SET o = off + 0x80\n'
                f'      WRITE_ASCII o ~{new}~ #8\n'
                f'      SET found = found + 1\n'
                f'    END\n'
                f'  END\n'
                f'  PATCH_IF (found != 1) BEGIN PATCH_FAIL ~AR0200.ARE: the {old} at {x},{y} is missing or was changed by another mod~ END\n')
    return out


def tpa_collector():
    out = '''// Optional component: the Hive's generic Collectors are random level 2 mages. Generated by research/tools/mapgen/modgen.py.
COMPILE ~pst_encounters/baf/collector~
''' + ''.join(tp2_creature(r, C[r]) for r in COLL_CRE)
    find = '~^cre_file[ %TAB%]*=[ %TAB%]*\\(collecth\\)[ %TAB%]*\\([%WNL%]\\)~'
    new = 'cre_file = ' + ','.join(r.lower() for r in COLL_CRE) + '\\2'
    for ar in COLL_AREAS:
        out += (f'COPY_EXISTING ~{ar}.INI~ ~override~\n'
                f'  SET n = INDEX_BUFFER(CASE_INSENSITIVE {find})\n'
                f'  PATCH_IF (n < 0) BEGIN PATCH_FAIL ~{ar}.INI: no generic Collector (collecth) in it, another mod changed them~ END\n'
                f'  REPLACE_TEXTUALLY CASE_INSENSITIVE {find} ~{new}~\n')
    return out


def baf_tenement():
    """AR0403's once-only recruits. Each area's block sets its own global, so it also works in a save where the party
    already stood in the tenement: the game runs the block the next time the area is loaded."""
    out = ''
    for ar, t in TENEMENT.items():
        made = ''.join(f'    CreateCreature("{cre}",[{x}.{y}],{face})\n' for cre, spots in t['groups'] for x, y, face in spots)
        out += f'''IF
  Global("XQ_TENEMENT_{ar}","GLOBAL",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_TENEMENT_{ar}","GLOBAL",1)
{made}    Continue()
END

'''
    return out


def tpa_tenement():
    t = TENEMENT['AR0403']
    used = sorted({e[1] for e in t['replace']} | {g[0] for g in t['groups']})
    out = '''// Optional component: the Starved Dogs of the Tenement of Thugs (AR0403). Generated by research/tools/mapgen/modgen.py.
COMPILE ~pst_encounters/baf/tenement~
''' + ''.join(tp2_creature(r, C[r]) for r in used)
    # Replace game actors in the ARE file. Their place, facing and SPECIFIC stay; the CRE, default script and name change.
    # A replacement with its own dflt (Sybil: 0403HIVR) keeps that script in the actor's default slot; the rest use the
    # new creature's override script there, as before.
    out += 'COPY_EXISTING ~AR0403.ARE~ ~override~\n  READ_LONG 0x54 actors\n  READ_SHORT 0x58 actor_count\n'
    for old, new, x, y, spec in t['replace']:
        out += (f'  SET found = 0\n'
                f'  FOR (i = 0; i < actor_count; ++i) BEGIN\n'
                f'    SET off = actors + i * 0x110\n'
                f'    SET o = off + 0x80\n'
                f'    READ_ASCII o cre\n'
                f'    SET o = off + 0x20\n'
                f'    READ_SHORT o ax\n'
                f'    SET o = off + 0x22\n'
                f'    READ_SHORT o ay\n'
                f'    PATCH_IF (~%cre%~ STRING_EQUAL_CASE ~{old}~) AND (ax = {x}) AND (ay = {y}) BEGIN\n'
                f'      SET o = off + 0x80\n'
                f'      WRITE_ASCII o ~{new}~ #8\n'
                f'      SET o = off + 0x70\n'
                f'      WRITE_ASCII o ~{C[new].get("dflt") or C[new]["ai"]}~ #8\n'
                f'      WRITE_ASCII off ~{C[new]["name"]}~ #32\n'
                f'      SET found = found + 1\n'
                f'    END\n'
                f'  END\n'
                f'  PATCH_IF (found != 1) BEGIN PATCH_FAIL ~AR0403.ARE: the {old} at {x},{y} is missing or was changed by another mod~ END\n')
    return out + 'EXTEND_TOP ~AR0403.BCS~ ~pst_encounters/baf/tenement/XQTEN.baf~\n'


def tpa_warrens():
    out = '''// Optional component: six of the Trash Warrens' placed thugs (AR0108) are a mage, a priest and a bariaur brute; one in three Buried Village thug spawns is a Village Mage. Generated by research/tools/mapgen/modgen.py.
COMPILE ~pst_encounters/baf/warrens~
''' + ''.join(tp2_creature(r, C[r]) for r in TRASH_ALL)
    for area, reps in TRASH_ARE.items():
        out += f'COPY_EXISTING ~{area}.ARE~ ~override~\n  READ_LONG 0x54 actors\n  READ_SHORT 0x58 actor_count\n'
        for old, new, x, y in reps:
            out += (f'  SET found = 0\n'
                    f'  FOR (i = 0; i < actor_count; ++i) BEGIN\n'
                    f'    SET off = actors + i * 0x110\n'
                    f'    SET o = off + 0x80\n'
                    f'    READ_ASCII o cre\n'
                    f'    SET o = off + 0x20\n'
                    f'    READ_SHORT o ax\n'
                    f'    SET o = off + 0x22\n'
                    f'    READ_SHORT o ay\n'
                    f'    PATCH_IF (~%cre%~ STRING_EQUAL_CASE ~{old}~) AND (ax = {x}) AND (ay = {y}) BEGIN\n'
                    f'      SET o = off + 0x80\n'
                    f'      WRITE_ASCII o ~{new}~ #8\n'
                    f'      WRITE_ASCII off ~{C[new]["name"]}~ #32\n'
                    f'      SET found = found + 1\n'
                    f'    END\n'
                    f'  END\n'
                    f'  PATCH_IF (found != 1) BEGIN PATCH_FAIL ~{area}.ARE: the {old} at {x},{y} is missing or was changed by another mod~ END\n')
    # Buried Village: each Village Thug spawn section becomes two of the original thug and one Village Mage; the engine
    # picks at random. The section's place, script_name, script_default and script (thug1..3) stay.
    for area, thugs in VILLAGE_THUGS.items():
        out += f'COPY_EXISTING ~{area}.INI~ ~override~\n'
        for tmpl in thugs:
            find = f'~^cre_file[ %TAB%]*=[ %TAB%]*\\({tmpl}\\)[ %TAB%]*\\([%WNL%]\\)~'
            new = f'cre_file = \\1,\\1,{VILLAGE_CRE[0].lower()}\\2'
            out += (f'  SET n = INDEX_BUFFER(CASE_INSENSITIVE {find})\n'
                    f'  PATCH_IF (n < 0) BEGIN PATCH_FAIL ~{area}.INI: no cre_file for {tmpl}, another mod changed it~ END\n'
                    f'  REPLACE_TEXTUALLY CASE_INSENSITIVE {find} ~{new}~\n')
    return out


def baf_catacomb():
    """AR1402 and AR1403: the crypts' dead, once each, the first time the party is there with the component installed. For the
    top of BALDUR.BCS, so it also works in a save that has seen the crypts and beside a mod that gives them area scripts."""
    out = ''
    for ar, spots in CAT_SPAWN.items():
        made = ''.join(f'    CreateCreature("{cre}",[{x}.{y}],{face})\n' for cre, x, y, face in spots)
        out += f'''IF
  AreaCheck("{ar}")
  Global("XQ_CAT_{ar}","GLOBAL",0)
THEN
  RESPONSE #100
    SetGlobal("XQ_CAT_{ar}","GLOBAL",1)
{made}    Continue()
END

'''
    return out


def tpa_catacomb():
    out = '''// Optional component: the Weeping Stone Catacombs' new dead and shadows (AR1400, AR1402, AR1403, AR1404). Generated by research/tools/mapgen/modgen.py.
INCLUDE ~pst_encounters/lib/ports.tpa~
COMPILE ~pst_encounters/baf/cat~
''' + tp2_items('cat') + ''.join(tp2_creature(r, C[r]) for r in CAT_CRE)
    # AR1400: every Varg spawn section can instead spawn one of the catacomb dead. The section's place, specific, team,
    # respawn variable and varg default script stay; our creatures' own override scripts run.
    find = '~^cre_file[ %TAB%]*=[ %TAB%]*\\(varg\\)[ %TAB%]*\\([%WNL%]\\)~'
    pool = ','.join(['varg'] * CAT_VARG_KEEP + [r.lower() for r in CAT_VARG_POOL])
    out += (f'COPY_EXISTING ~AR1400.INI~ ~override~\n'
            f'  SET n = INDEX_BUFFER(CASE_INSENSITIVE {find})\n'
            f'  PATCH_IF (n < 0) BEGIN PATCH_FAIL ~AR1400.INI: no Varg spawn sections, another mod changed them~ END\n'
            f'  REPLACE_TEXTUALLY CASE_INSENSITIVE {find} ~cre_file = {pool}\\2~\n')
    # AR1404: the three cranium rat actors become Skeleton Fiends at the same spots and facings.
    out += 'COPY_EXISTING ~AR1404.ARE~ ~override~\n  READ_LONG 0x54 actors\n  READ_SHORT 0x58 actor_count\n'
    for _area, old, new, x, y, _face in CAT_ARE_REPLACE:
        out += (f'  SET found = 0\n'
                f'  FOR (i = 0; i < actor_count; ++i) BEGIN\n'
                f'    SET off = actors + i * 0x110\n'
                f'    SET o = off + 0x80\n'
                f'    READ_ASCII o cre\n'
                f'    SET o = off + 0x20\n'
                f'    READ_SHORT o ax\n'
                f'    SET o = off + 0x22\n'
                f'    READ_SHORT o ay\n'
                f'    PATCH_IF (~%cre%~ STRING_EQUAL_CASE ~{old}~) AND (ax = {x}) AND (ay = {y}) BEGIN\n'
                f'      SET o = off + 0x80\n'
                f'      WRITE_ASCII o ~{new}~ #8\n'
                f'      SET o = off + 0x70\n'
                f'      WRITE_ASCII o ~{C[new]["ai"]}~ #8\n'
                f'      WRITE_ASCII off ~{C[new]["name"]}~ #32\n'
                f'      SET found = found + 1\n'
                f'    END\n'
                f'  END\n'
                f'  PATCH_IF (found != 1) BEGIN PATCH_FAIL ~AR1404.ARE: the {old} at {x},{y} is missing or was changed by another mod~ END\n')
    return out + 'EXTEND_TOP ~BALDUR.BCS~ ~pst_encounters/baf/cat/XQCAT.baf~\n'


def tpa_ravel():
    out = '''// Optional component: Ravel's Maze's wandering trigits (AR0610) are now and then one of six new creatures, and one of each stands in the maze once. Generated by research/tools/mapgen/modgen.py.
INCLUDE ~pst_encounters/lib/ports.tpa~
COMPILE ~pst_encounters/baf/ravel~
''' + ''.join(tp2_creature(r, C[r]) for r in RAVEL_CRE)
    for ar, sections in RAVEL.items():
        out += f'COPY_EXISTING ~{ar}.INI~ ~override~\n'
        for i, section in enumerate(sections):
            tail = ','.join(['trigit'] * (RAVEL_KEEP - 1) + [r.lower() for r in ravel_list(i)])
            find = (f'~\\(\\[{section}\\][^[]*cre_file[ %TAB%]*=[ %TAB%]*trigit\\)[ %TAB%]*\\([%WNL%]\\)~')
            out += (f'  SET n = INDEX_BUFFER(CASE_INSENSITIVE {find})\n'
                    f'  PATCH_IF (n < 0) BEGIN PATCH_FAIL ~{ar}.INI: no trigit spawn [{section}], another mod changed it~ END\n'
                    f'  REPLACE_TEXTUALLY CASE_INSENSITIVE {find} ~\\1,{tail}\\2~\n')
    return out + 'EXTEND_TOP ~BALDUR.BCS~ ~pst_encounters/baf/ravel/XQRAVEL.baf~\n'


def tpa_alley():
    out = '''// Optional component: the Alley of Dangerous Angles' gang leaders and mage gang members (AR0301). Generated by research/tools/mapgen/modgen.py.
COMPILE ~pst_encounters/baf/alley~
''' + ''.join(tp2_creature(r, C[r]) for r in ALLEY_CRE)
    # Krystall and Rotten William: only the CRE changes. Their place, facing, name, dialogue, death variable,
    # general and default scripts stay as the game has them, so the respawn globals still see them.
    out += 'COPY_EXISTING ~AR0301.ARE~ ~override~\n  READ_LONG 0x54 actors\n  READ_SHORT 0x58 actor_count\n'
    for old, new, x, y in ALLEY_LEADERS:
        out += (f'  SET found = 0\n'
                f'  FOR (i = 0; i < actor_count; ++i) BEGIN\n'
                f'    SET off = actors + i * 0x110\n'
                f'    SET o = off + 0x80\n'
                f'    READ_ASCII o cre\n'
                f'    SET o = off + 0x20\n'
                f'    READ_SHORT o ax\n'
                f'    SET o = off + 0x22\n'
                f'    READ_SHORT o ay\n'
                f'    PATCH_IF (~%cre%~ STRING_EQUAL_CASE ~{old}~) AND (ax = {x}) AND (ay = {y}) BEGIN\n'
                f'      SET o = off + 0x80\n'
                f'      WRITE_ASCII o ~{new}~ #8\n'
                f'      SET found = found + 1\n'
                f'    END\n'
                f'  END\n'
                f'  PATCH_IF (found != 1) BEGIN PATCH_FAIL ~AR0301.ARE: the {old} at {x},{y} is missing or was changed by another mod~ END\n')
    # Each gang's INI sections keep their place, specific, dialog, general and default scripts. cre_file becomes three
    # copies of the original plus one mage, so the engine picks a mage one time in four.
    out += 'COPY_EXISTING ~AR0301.INI~ ~override~\n'
    for prefix, mage in ALLEY_GANGS:
        find = f'~^cre_file[ %TAB%]*=[ %TAB%]*\\({prefix}[0-9]*\\)[ %TAB%]*\\([%WNL%]\\)~'
        new = f'cre_file = \\1,\\1,\\1,{mage.lower()}\\2'
        out += (f'  SET n = INDEX_BUFFER(CASE_INSENSITIVE {find})\n'
                f'  PATCH_IF (n < 0) BEGIN PATCH_FAIL ~AR0301.INI: no {prefix} spawn sections, another mod changed them~ END\n'
                f'  REPLACE_TEXTUALLY CASE_INSENSITIVE {find} ~{new}~\n')
    return out


def tpa_curst():
    out = '''// Optional component: Curst's officers, a guard captain and Curst Mages (AR0700, AR0701, AR0702). Generated by research/tools/mapgen/modgen.py.
COMPILE ~pst_encounters/baf/curst~
''' + ''.join(tp2_creature(r, C[r]) for r in CURST_CRE)
    for ar in CURST_AREAS:
        out += f'COPY_EXISTING ~{ar}.ARE~ ~override~\n  READ_LONG 0x54 actors\n  READ_SHORT 0x58 actor_count\n'
        for old, new, x, y in CURST_ARE.get(ar, []):
            out += (f'  SET found = 0\n'
                    f'  FOR (i = 0; i < actor_count; ++i) BEGIN\n'
                    f'    SET off = actors + i * 0x110\n'
                    f'    SET o = off + 0x80\n'
                    f'    READ_ASCII o cre\n'
                    f'    SET o = off + 0x20\n'
                    f'    READ_SHORT o ax\n'
                    f'    SET o = off + 0x22\n'
                    f'    READ_SHORT o ay\n'
                    f'    PATCH_IF (~%cre%~ STRING_EQUAL_CASE ~{old}~) AND (ax = {x}) AND (ay = {y}) BEGIN\n'
                    f'      SET o = off + 0x80\n'
                    f'      WRITE_ASCII o ~{new}~ #8\n'
                    f'      WRITE_ASCII off ~{C[new]["name"]}~ #32\n'
                    f'      SET found = found + 1\n'
                    f'    END\n'
                    f'  END\n'
                    f'  PATCH_IF (found != 1) BEGIN PATCH_FAIL ~{ar}.ARE: the {old} at {x},{y} is missing or was changed by another mod~ END\n')
        for old, x, y in CURST_GONE.get(ar, []):
            out += (f'  SET found = 0\n'
                    f'  FOR (i = 0; i < actor_count; ++i) BEGIN\n'
                    f'    SET off = actors + i * 0x110\n'
                    f'    SET o = off + 0x80\n'
                    f'    READ_ASCII o cre\n'
                    f'    SET o = off + 0x20\n'
                    f'    READ_SHORT o ax\n'
                    f'    SET o = off + 0x22\n'
                    f'    READ_SHORT o ay\n'
                    f'    PATCH_IF (~%cre%~ STRING_EQUAL_CASE ~{old}~) AND (ax = {x}) AND (ay = {y}) BEGIN\n'
                    f'      SET o = off + 0x50\n'
                    f'      WRITE_ASCII o ~XQCRSGON~ #8\n'
                    f'      SET found = found + 1\n'
                    f'    END\n'
                    f'  END\n'
                    f'  PATCH_IF (found != 1) BEGIN PATCH_FAIL ~{ar}.ARE: the {old} at {x},{y} is missing or was changed by another mod~ END\n')
    return out + 'EXTEND_TOP ~BALDUR.BCS~ ~pst_encounters/baf/curst/XQCRST.baf~\n'


def tpa_wererats():
    out = '''// Optional component: some of the Warrens of Thought's wererats (AR1600) are wererat shamans. Generated by research/tools/mapgen/modgen.py.
COMPILE ~pst_encounters/baf/wererats~
''' + ''.join(tp2_creature(r, C[r]) for r in WRAT_CRE)
    out += 'COPY_EXISTING ~AR1600.INI~ ~override~\n'
    for section, spec in WRAT_SHM.items():
        find = (rf'~\(spec[ %TAB%]*=[ %TAB%]*\[0\.0\.0\.0\.0\.0\.{spec}\]'
                rf'[%WNL%]*cre_file[ %TAB%]*=[ %TAB%]*\)\(wrat[0-9][0-9]\)~')
        new = r'~\1\2,\2,\2,xqwshm~'
        out += (f'  SET n = INDEX_BUFFER(CASE_INSENSITIVE {find})\n'
                f'  PATCH_IF (n < 0) BEGIN PATCH_FAIL ~AR1600.INI: wererat section {section} (SPECIFIC {spec}) is missing or another mod changed its cre_file~ END\n'
                f'  REPLACE_TEXTUALLY CASE_INSENSITIVE {find} {new}\n')
    return out


def tpa_wererat_mages():
    out = '''// Optional component: three of Lothar's dungeon wererats (AR0508) are wererat mages. Generated by research/tools/mapgen/modgen.py.
COMPILE ~pst_encounters/baf/wereratmages~
''' + ''.join(tp2_creature(r, C[r]) for r in WRMG_CRE)
    out += 'COPY_EXISTING ~AR0508.ARE~ ~override~\n  READ_LONG 0x54 actors\n  READ_SHORT 0x58 actor_count\n'
    for old, new, x, y in WRMG_ARE:
        out += (f'  SET found = 0\n'
                f'  FOR (i = 0; i < actor_count; ++i) BEGIN\n'
                f'    SET off = actors + i * 0x110\n'
                f'    SET o = off + 0x80\n'
                f'    READ_ASCII o cre\n'
                f'    SET o = off + 0x20\n'
                f'    READ_SHORT o ax\n'
                f'    SET o = off + 0x22\n'
                f'    READ_SHORT o ay\n'
                f'    PATCH_IF (~%cre%~ STRING_EQUAL_CASE ~{old}~) AND (ax = {x}) AND (ay = {y}) BEGIN\n'
                f'      SET o = off + 0x80\n'
                f'      WRITE_ASCII o ~{new}~ #8\n'
                f'      WRITE_ASCII off ~{C[new]["name"]}~ #32\n'
                f'      SET found = found + 1\n'
                f'    END\n'
                f'  END\n'
                f'  PATCH_IF (found != 1) BEGIN PATCH_FAIL ~AR0508.ARE: the {old} at {x},{y} is missing or was changed by another mod~ END\n')
    return out


def are_swap(area, rows, extra):
    """Another creature on an ARE actor's place. extra(new): more WeiDU lines, with off = the actor's record."""
    out = f'COPY_EXISTING ~{area}.ARE~ ~override~\n  READ_LONG 0x54 actors\n  READ_SHORT 0x58 actor_count\n'
    for old, new, x, y in rows:
        out += (f'  SET found = 0\n'
                f'  FOR (i = 0; i < actor_count; ++i) BEGIN\n'
                f'    SET off = actors + i * 0x110\n'
                f'    READ_ASCII (off + 0x80) cre\n'
                f'    READ_SHORT (off + 0x20) ax\n'
                f'    READ_SHORT (off + 0x22) ay\n'
                f'    PATCH_IF (~%cre%~ STRING_EQUAL_CASE ~{old}~) AND (ax = {x}) AND (ay = {y}) BEGIN\n'
                f'      WRITE_ASCII (off + 0x80) ~{new}~ #8\n'
                f'{extra(new)}'
                f'      SET found = found + 1\n'
                f'    END\n'
                f'  END\n'
                f'  PATCH_IF (found != 1) BEGIN PATCH_FAIL ~{area}.ARE: the {old} at {x},{y} is missing or was changed by another mod~ END\n')
    return out


def tpa_escaped():
    return '''// Optional component: escaped prisoners in Curst Underground (AR0708). Generated by research/tools/mapgen/modgen.py.
INCLUDE ~pst_encounters/lib/ports.tpa~
COMPILE ~pst_encounters/baf/escaped~
''' + tp2_items('esc') + ''.join(tp2_creature(r, C[r]) for r in ESC_CRE) + are_swap(
        # the Trelon's pack script goes: it would run them all at the party
        ESC, ESC_ARE, lambda new: (f'      WRITE_ASCII (off + 0x70) ~{C[new]["ai"]}~ #8\n'
                                   f'      WRITE_ASCII off ~{C[new]["name"]}~ #32\n')
    ) + 'EXTEND_TOP ~BALDUR.BCS~ ~pst_encounters/baf/escaped/XQESC.baf~\n'


def tpa_dead():
    return '''// Optional component: skeleton priests and mages in the Dead Nations (AR1500), and Acaste's paralysing hit. Generated by research/tools/mapgen/modgen.py.
COMPILE ~pst_encounters/baf/dead~
''' + ''.join(tp2_creature(r, C[r]) for r in DEAD_CRE) + are_swap(DEAD, DEAD_ARE, lambda new: '') + (
        # opcode 109 as in tp2_items, but on every hit
        'COPY_EXISTING ~ISWD3D8.ITM~ ~override/XQACASTE.ITM~\n'
        '  LPF ADD_ITEM_EFFECT INT_VAR type = 1 opcode = 109 target = 2 timing = 0 parameter1 = 0 parameter2 = 2 '
        f'duration = {ACASTE_HOLD} probability1 = 100 savingthrow = 4 END\n'
        'COPY_EXISTING ~ACASTE.CRE~ ~override~\n'
        '  REPLACE_CRE_ITEM ~XQACASTE~ #0 #0 #0 ~NONE~ ~WEAPON1~ EQUIP\n')


def tpa_baator():
    find = '~\\(\\[corn\\][^[]*cre_file[ %TAB%]*=[ %TAB%]*\\)Cornug[ %TAB%]*\\([%WNL%]\\)~'
    return '''// Optional component: new fiends in Baator (AR1000), at the Pillar of Skulls (AR1001), in the Outlands (AR1100) and at Fhjull's home (AR1101). Generated by research/tools/mapgen/modgen.py.
INCLUDE ~pst_encounters/lib/ports.tpa~
COMPILE ~pst_encounters/baf/baator~
''' + ''.join(tp2_creature(r, C[r]) for r in BAAT_CRE) + (
        'EXTEND_TOP ~BALDUR.BCS~ ~pst_encounters/baf/baator/XQOUTL.baf~\n'
        'EXTEND_BOTTOM ~1001CUT4.BCS~ ~pst_encounters/baf/baator/XQPILCUT.baf~\n'
        f'COPY_EXISTING ~{FHJU}.INI~ ~override~\n'
        f'  SET n = INDEX_BUFFER(CASE_INSENSITIVE {find})\n'
        f'  PATCH_IF (n < 0) BEGIN PATCH_FAIL ~{FHJU}.INI: no Cornugon in the attack on Fhjull, another mod changed it~ END\n'
        f'  REPLACE_TEXTUALLY CASE_INSENSITIVE {find} ~\\1XQBPTF\\2~\n')


def tpa_undersigil():
    out = '''// Optional component: new spawn tables for the Undersigil (AR2000). Generated by research/tools/mapgen/modgen.py.
INCLUDE ~pst_encounters/lib/ports.tpa~
COMPILE ~pst_encounters/baf/undersigil~
''' + tp2_items('under') + ''.join(tp2_creature(r, C[r]) for r in UNDER_CRE)
    return out + 'EXTEND_TOP ~BALDUR.BCS~ ~pst_encounters/baf/undersigil/XQUONCE.baf~\n'


def tp2(maps):
    used = sorted({c['anim'] for c in C.values() if c['port']})
    missing = [f'0x{a:04X}' for a in used if a not in PORT_ARMOR]
    assert not missing, f'ported sprites without an armour code: {missing}'
    silent = [f'0x{a:04X}' for a in used if PORT_ARMOR[a] == 6]
    assert not silent, f'ported sprites with armour code 6, whose hit sounds are silent: {silent}'
    armor = ''.join(f'APPEND ~RESDATA.INI~ ~[{a - 0xF000}]%LNL%armor={PORT_ARMOR[a]}~ UNLESS ~^\\[{a - 0xF000}\\]~\n'
                    for a in used)
    creatures = tp2_items(False) + ''.join(tp2_creature(r, c) for r, c in sorted(C.items())
                                           if not c['tomb'] and not c['hive'] and not c['ten'] and not c['dust']
                                           and not c['coll'] and not c['cat'] and not c['tw'] and not c['rav']
                                           and not c['alley'] and not c['under'] and not c['curst'] and not c['wshm'] and not c['wrmg']
                                           and not c['baat'] and not c['part'])
    creatures += tp2_placed()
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
VERSION ~v0.5.0~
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

BEGIN @20 DESIGNATED 10
LABEL ~pst_encounters_mausoleum~
INCLUDE ~pst_encounters/lib/mausoleum.tpa~

BEGIN @21 DESIGNATED 11
LABEL ~pst_encounters_hive_casters~
INCLUDE ~pst_encounters/lib/hive.tpa~

BEGIN @22 DESIGNATED 12
LABEL ~pst_encounters_tenement~
INCLUDE ~pst_encounters/lib/tenement.tpa~

BEGIN @23 DESIGNATED 13
LABEL ~pst_encounters_dustman_casters~
INCLUDE ~pst_encounters/lib/dustman.tpa~

BEGIN @24 DESIGNATED 14
LABEL ~pst_encounters_collector_mages~
INCLUDE ~pst_encounters/lib/collector.tpa~

BEGIN @25 DESIGNATED 15
LABEL ~pst_encounters_catacombs~
INCLUDE ~pst_encounters/lib/catacomb.tpa~

BEGIN @26 DESIGNATED 16
LABEL ~pst_encounters_trash_warrens~
INCLUDE ~pst_encounters/lib/warrens.tpa~

BEGIN @27 DESIGNATED 17
LABEL ~pst_encounters_ravels_maze~
INCLUDE ~pst_encounters/lib/ravel.tpa~

BEGIN @28 DESIGNATED 18
LABEL ~pst_encounters_alley~
INCLUDE ~pst_encounters/lib/alley.tpa~

BEGIN @29 DESIGNATED 19
LABEL ~pst_encounters_undersigil~
INCLUDE ~pst_encounters/lib/undersigil.tpa~

BEGIN @30 DESIGNATED 20
LABEL ~pst_encounters_curst~
INCLUDE ~pst_encounters/lib/curst.tpa~

BEGIN @31 DESIGNATED 21
LABEL ~pst_encounters_wererat_shamans~
INCLUDE ~pst_encounters/lib/wererats.tpa~

BEGIN @32 DESIGNATED 22
LABEL ~pst_encounters_wererat_mages~
INCLUDE ~pst_encounters/lib/wereratmages.tpa~

BEGIN @33 DESIGNATED 23
LABEL ~pst_encounters_baator~
INCLUDE ~pst_encounters/lib/baator.tpa~

BEGIN @34 DESIGNATED 24
LABEL ~pst_encounters_escaped_prisoners~
INCLUDE ~pst_encounters/lib/escaped.tpa~

BEGIN @35 DESIGNATED 25
LABEL ~pst_encounters_dead_nations~
INCLUDE ~pst_encounters/lib/deadnations.tpa~

''', f'''// The BG2/IWD sprites and sounds, shared by the ambushes and the Mausoleum. Installing it twice changes nothing.
ACTION_IF DIRECTORY_EXISTS ~pst_encounters/ports~ THEN BEGIN
  COPY ~pst_encounters/ports~ ~override~
{appends}END
{armor}''', f'''// Main component, shared by the five frequencies (xq_chance / xq_stay set by the caller).
COPY ~pst_encounters/areas~ ~override~
COPY ~pst_encounters/sounds~ ~override~
INCLUDE ~pst_encounters/lib/ports.tpa~
COMPILE ~pst_encounters/baf/areas~
COMPILE ~pst_encounters/baf/ai~
EXTEND_TOP ~BALDUR.BCS~ ~pst_encounters/baf/xqworld.baf~ EVALUATE_BUFFER
{creatures}'''


def main():
    # what the editor changed is the owner's choice and only has to be on the list (check_changes)
    bad = [b for r, c in BASE_CASTERS.items() for b in check_spells(r, c, BASE_C[r]['lvl'])]
    if bad:
        raise SystemExit('caster spells:\n  ' + '\n  '.join(bad))
    maps = []
    for m in mapset.maps():
        meta = json.load(open(f'{BUILD}/{m[0]}/{m[0]}.json'))
        walk = np.asarray(Image.open(f'{BUILD}/{m[0]}/{m[0]}SR.BMP')) == 1  # the walk grid the game uses
        meta['party'] = areagen.party_spots(walk, meta['start'])
        maps.append(meta)
    t = tra()
    for d in ('tra/english', 'baf/areas', 'baf/ai', 'baf/tomb', 'baf/hive', 'baf/tenement', 'baf/dust', 'baf/collector', 'baf/cat', 'baf/warrens', 'baf/ravel', 'baf/alley', 'baf/undersigil', 'baf/curst', 'baf/wererats', 'baf/wereratmages', 'baf/baator', 'baf/escaped', 'baf/dead', 'areas', 'lib'):
        os.makedirs(os.path.join(MOD, d), exist_ok=True)
    for d in ('areas', 'baf/areas', 'baf/ai', 'baf/tomb', 'baf/hive', 'baf/tenement', 'baf/dust', 'baf/collector', 'baf/cat', 'baf/warrens', 'baf/ravel', 'baf/alley', 'baf/undersigil', 'baf/curst', 'baf/wererats', 'baf/wereratmages', 'baf/baator', 'baf/escaped', 'baf/dead'):  # the map set changes: no files of dropped maps may stay behind
        for f in os.listdir(os.path.join(MOD, d)):
            os.remove(os.path.join(MOD, d, f))
    with open(os.path.join(MOD, 'tra', 'english', 'setup.tra'), 'w', encoding='utf-8') as f:
        for k, v in sorted(t.items()):
            f.write(f'@{k} = ~{v}~\n')
    open(os.path.join(MOD, 'baf', 'xqworld.baf'), 'w').write(baf_world(maps))
    for m in maps:
        open(os.path.join(MOD, 'baf', 'areas', m['area'] + '.baf'), 'w').write(baf_area(m))
    open(os.path.join(MOD, 'baf', 'ai', 'XQEXIT.baf'), 'w').write(BAF_EXIT)
    open(os.path.join(MOD, 'baf', 'ai', 'XQLEAVE.baf'), 'w').write(BAF_LEAVE)
    open(os.path.join(MOD, 'baf', 'ai', 'XQFLEE.baf'), 'w').write(BAF_FLEE)
    open(os.path.join(MOD, 'baf', 'ai', 'XQMELEE.baf'), 'w').write(with_placed(BAF_MELEE))
    open(os.path.join(MOD, 'baf', 'ai', 'XQRAT.baf'), 'w').write(with_placed(BAF_RAT))
    for k in {c['ai'] for c in C.values() if c['rav']}:
        open(os.path.join(MOD, 'baf', 'ravel', k + '.baf'), 'w').write(BAF_RAVEL_MELEE)
    for r in ALLEY_CRE:
        k = C[r]['ai']
        body = (baf_alley_mage(CASTERS[k], r in ALLEY_GOOD) if k in CASTERS
                else alley_item_script(r in ALLEY_GOOD, ALLEY_KRYST_ITEMS if r in ALLEY_GOOD else ALLEY_WILL_ITEMS))
        open(os.path.join(MOD, 'baf', 'alley', k + '.baf'), 'w').write(body)
    tomb = {c['ai'] for c in C.values() if c['tomb']}
    for k in tomb:
        open(os.path.join(MOD, 'baf', 'tomb', k + '.baf'), 'w').write(baf_tomb_caster(CASTERS[k]) if k in CASTERS else BAF_TOMB_MELEE)
    open(os.path.join(MOD, 'baf', 'tomb', 'XQTTRAP.baf'), 'w').write(baf_tomb_trap())
    cat = {c['ai'] for c in C.values() if c['cat']}
    for k in cat:
        open(os.path.join(MOD, 'baf', 'cat', k + '.baf'), 'w').write(baf_cat_caster(CASTERS[k]) if k in CASTERS else BAF_CAT_MELEE)
    open(os.path.join(MOD, 'baf', 'cat', 'XQCAT.baf'), 'w').write(baf_catacomb())
    for k in HIVE_CRE:
        open(os.path.join(MOD, 'baf', 'hive', k + '.baf'), 'w').write(baf_hive_caster(CASTERS[k]))
    ten = {c['ai'] for c in C.values() if c['ten']}
    for k in ten:
        if k in CASTERS:
            open(os.path.join(MOD, 'baf', 'tenement', k + '.baf'), 'w').write(baf_tenement_caster(CASTERS[k]))
        elif k == 'XQSYBIL':
            open(os.path.join(MOD, 'baf', 'tenement', k + '.baf'), 'w').write(baf_tenement_sybil())
    open(os.path.join(MOD, 'baf', 'tenement', 'XQTEN.baf'), 'w').write(baf_tenement())
    for k in DUST_CRE:
        open(os.path.join(MOD, 'baf', 'dust', k + '.baf'), 'w').write(baf_dust_caster(CASTERS[k]))
    for k in COLL_CRE:
        open(os.path.join(MOD, 'baf', 'collector', k + '.baf'), 'w').write(baf_collector_caster(CASTERS[k]))
    for k in TRASH_ALL:
        open(os.path.join(MOD, 'baf', 'warrens', k + '.baf'), 'w').write(
            baf_trash_caster(CASTERS[k]) if k in CASTERS else TRASH_MELEE)
    for name in UNDER_SCRIPTS:
        open(os.path.join(MOD, 'baf', 'undersigil', name + '.baf'), 'w').write(baf_under_spawn(name))
    open(os.path.join(MOD, 'baf', 'undersigil', 'XQUMELEE.baf'), 'w').write(BAF_UNDER_MELEE)
    open(os.path.join(MOD, 'baf', 'undersigil', 'XQUBOSS.baf'), 'w').write(BAF_UNDER_BOSS)
    open(os.path.join(MOD, 'baf', 'undersigil', 'XQUONCE.baf'), 'w').write(baf_once({UNDER: UNDER_ONCE}))
    for k in UNDER_AI:
        open(os.path.join(MOD, 'baf', 'undersigil', k + '.baf'), 'w').write(baf_under_caster(CASTERS[k]))
    open(os.path.join(MOD, 'baf', 'ravel', 'XQRAVEL.baf'), 'w').write(baf_curst_add(RAVEL_ONCE))
    for k in CURST_CRE:
        open(os.path.join(MOD, 'baf', 'curst', k + '.baf'), 'w').write(baf_curst_caster(CASTERS[k]))
    open(os.path.join(MOD, 'baf', 'curst', 'XQCRSGON.baf'), 'w').write(CURST_GONE_SCRIPT)
    open(os.path.join(MOD, 'baf', 'curst', 'XQCRST.baf'), 'w').write(baf_curst_add())
    for k in WRAT_AI:
        open(os.path.join(MOD, 'baf', 'wererats', k + '.baf'), 'w').write(baf_wrat_caster(CASTERS[k]))
    for name in BAAT_SCRIPTS:
        open(os.path.join(MOD, 'baf', 'baator', name + '.baf'), 'w').write(baf_baat_spawn(name))
    open(os.path.join(MOD, 'baf', 'baator', 'XQBMELEE.baf'), 'w').write(BAF_BAAT_MELEE)
    open(os.path.join(MOD, 'baf', 'baator', 'XQPILCUT.baf'), 'w').write(BAF_BAAT_CUT)
    open(os.path.join(MOD, 'baf', 'baator', 'XQOUTL.baf'), 'w').write(baf_once(BAAT_ONCE))
    for k in BAAT_AI:
        open(os.path.join(MOD, 'baf', 'baator', k + '.baf'), 'w').write((baf_baat_assault if k == 'XQBPTF' else baf_baat_caster)(CASTERS[k]))
    open(os.path.join(MOD, 'baf', 'escaped', 'XQEMELEE.baf'), 'w').write(baf_escaped())
    open(os.path.join(MOD, 'baf', 'escaped', 'XQESC.baf'), 'w').write(baf_curst_add(ESC_ADD))
    part_ai = {c['ai']: c['part'] for c in C.values() if c['part'] and c['ai'] in CASTERS}
    for k, part in part_ai.items():
        d, fn = {'esc': ('escaped', baf_escaped), 'dead': ('dead', baf_dead_caster)}[part]
        open(os.path.join(MOD, 'baf', d, k + '.baf'), 'w').write(fn(CASTERS[k]))
    for k in WRMG_AI:
        open(os.path.join(MOD, 'baf', 'wereratmages', k + '.baf'), 'w').write(baf_wrat_caster(CASTERS[k]))
    for k, c in {**{k: c for k, c in CASTERS.items() if k not in tomb and k not in cat and k not in HIVE_CRE and k not in ten and k not in DUST_CRE and k not in COLL_CRE and k not in TRASH_ALL and k not in ALLEY_CRE and k not in UNDER_AI and k not in CURST_CRE and k not in WRAT_AI and k not in WRMG_AI and k not in BAAT_AI and k not in part_ai}, **placed_scripts()}.items():
        open(os.path.join(MOD, 'baf', 'ai', k + '.baf'), 'w').write(with_placed(baf_caster(c)))
    src = os.path.join(MOD, 'ports', 'animate_ids.txt')
    if os.path.exists(src):
        shutil.move(src, os.path.join(MOD, 'lib', 'animate_ids.txt'))
    main_tp2, ports_tpa, main_tpa = tp2(maps)
    open(os.path.join(MOD, 'pst_encounters.tp2'), 'w').write(main_tp2)
    open(os.path.join(MOD, 'lib', 'ports.tpa'), 'w').write(ports_tpa)
    open(os.path.join(MOD, 'lib', 'main.tpa'), 'w').write(with_gear(main_tpa))
    open(os.path.join(MOD, 'lib', 'gear.tpa'), 'w').write(tpa_gear())
    open(os.path.join(MOD, 'lib', 'mausoleum.tpa'), 'w').write(with_gear(tpa_mausoleum()))
    open(os.path.join(MOD, 'lib', 'hive.tpa'), 'w').write(with_gear(tpa_hive()))
    open(os.path.join(MOD, 'lib', 'tenement.tpa'), 'w').write(with_gear(tpa_tenement()))
    open(os.path.join(MOD, 'lib', 'dustman.tpa'), 'w').write(with_gear(tpa_dust()))
    open(os.path.join(MOD, 'lib', 'collector.tpa'), 'w').write(with_gear(tpa_collector()))
    open(os.path.join(MOD, 'lib', 'catacomb.tpa'), 'w').write(with_gear(tpa_catacomb()))
    open(os.path.join(MOD, 'lib', 'warrens.tpa'), 'w').write(with_gear(tpa_warrens()))
    open(os.path.join(MOD, 'lib', 'ravel.tpa'), 'w').write(with_gear(tpa_ravel()))
    open(os.path.join(MOD, 'lib', 'alley.tpa'), 'w').write(with_gear(tpa_alley()))
    open(os.path.join(MOD, 'lib', 'undersigil.tpa'), 'w').write(with_gear(tpa_undersigil()))
    open(os.path.join(MOD, 'lib', 'curst.tpa'), 'w').write(with_gear(tpa_curst()))
    open(os.path.join(MOD, 'lib', 'wererats.tpa'), 'w').write(with_gear(tpa_wererats()))
    open(os.path.join(MOD, 'lib', 'wereratmages.tpa'), 'w').write(with_gear(tpa_wererat_mages()))
    open(os.path.join(MOD, 'lib', 'baator.tpa'), 'w').write(with_gear(tpa_baator()))
    open(os.path.join(MOD, 'lib', 'escaped.tpa'), 'w').write(with_gear(tpa_escaped()))
    open(os.path.join(MOD, 'lib', 'deadnations.tpa'), 'w').write(with_gear(tpa_dead()))
    # area files
    for m in maps:
        a = m['area']
        for f in os.listdir(f'{BUILD}/{a}'):
            p = f'{BUILD}/{a}/{f}'
            if os.path.isfile(p) and not f.endswith('.json'):
                shutil.copy(p, os.path.join(MOD, 'areas', f))
    open(os.path.join(MOD, 'areas', 'XQGONE.SPL'), 'wb').write(spl_gone())
    for code, (g, fs) in force_codes().items():
        print(f'  XQ_FORCE {code}: {g["name"]}' + (f' ({fs[0]["name"]})' if len(fs) == 1 and fs[0]['name'] else ''))
    print(f'{len(maps)} areas, {len(C)} creatures, {len(G)} encounter groups, {len(PLACED)} placed enemies -> {MOD}')


if __name__ == '__main__':
    main()
