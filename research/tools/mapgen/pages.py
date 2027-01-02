"""HTML pages about the Planescape Torment Encounters mod for the GitHub Pages site (docs/).

  python -I pages.py

Pages: the main page, Development and the editor (webhome.py), ambushes (groups, creatures, stats, loot, how an ambush starts),
mausoleum (tombpage.py) and one page per other optional component (partpages.py). The look they share is weblook.py.
Reads E:/pst-mapgen (art, mod_build, hd, pages/shots from pageshots.py) and modgen.py's roster; writes JPG/PNG
copies small enough to commit into docs/pst_encounters/img/.
"""
import os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mapset, modgen, weblook as L  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(ROOT, 'docs', 'pst_encounters')
IMG = os.path.join(OUT, 'img')
W = 'E:/pst-mapgen'
SHOTS = f'{W}/pages/shots'
E = L.E

def jpg(src, name, width, q=80, crop=None, nearest=False):
    """Copy src as a JPG (or PNG for .png names) of the given width into img/; returns the page path."""
    dst = os.path.join(IMG, name)
    if not os.path.exists(src):
        return None
    im = Image.open(src).convert('RGB')
    if crop:
        im = im.crop(crop)
    h = round(im.height * width / im.width)
    im = im.resize((width, h), Image.NEAREST if nearest else Image.LANCZOS)
    if name.endswith('.png'):
        im.save(dst, optimize=True)
    else:
        im.save(dst, quality=q, optimize=True)
    return 'img/' + name


def short(vid, title):
    """An embedded YouTube Short (vertical video) with a plain link beside it."""
    return (f'<div class=film><iframe src="https://www.youtube.com/embed/{vid}" title="{E(title)}" loading=lazy '
            f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
            f'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'
            f'<p><a href="https://www.youtube.com/shorts/{vid}">{E(title)}</a></p></div>')


def art_of(st, kind, s):
    return (f'{W}/final/{st}/{st}_{kind}_{s}_d.png' if st[0] == 'G' else f'{W}/final/{st}_{kind}_{s}_day.png')


# ---------------------------------------------------------------- pictures for the Development page (webhome.py has its words)
def map_pictures(maps):
    for ar, _st, _kind, _seed, art, _prior in maps:
        a = ar.lower()
        jpg(art, f'{a}.jpg', 1280, 82)
        jpg(f'{W}/mod_build/check_{ar}.png', f'{a}_walk.jpg', 640, 78)
        jpg(f'{W}/mod_build/{ar}/{ar}HT.BMP', f'{a}_ht.png', 320, nearest=True)
        jpg(f'{W}/mod_build/{ar}/{ar}LM.BMP', f'{a}_lm.png', 320, nearest=True)
        jpg(f'{SHOTS}/day_{ar}.bmp', f'{a}_day.jpg', 960, 80)
        jpg(f'{SHOTS}/night_{ar}.bmp', f'{a}_night.jpg', 960, 80)
        hd = f'{W}/hd/{ar}-x4.png'
        if os.path.exists(hd):
            cx, cy = 480, 300
            x1 = Image.open(art).convert('RGB').crop((cx, cy, cx + 240, cy + 180)).resize((960, 720), Image.NEAREST)
            x4 = Image.open(hd).convert('RGB').crop((cx * 4, cy * 4, (cx + 240) * 4, (cy + 180) * 4))
            both = Image.new('RGB', (1920, 720))
            both.paste(x1, (0, 0)); both.paste(x4, (960, 0))
            both.resize((1280, 480), Image.LANCZOS).save(os.path.join(IMG, f'{a}_hd.jpg'), quality=82, optimize=True)


def unused_pictures(maps):
    used = {m[1:4] for m in maps}
    for st, seeds in ((mapset.G, (1, 2, 3)), (mapset.K, (1, 2, 3, 4))):
        for kind in mapset.KINDS:
            for s in seeds:
                if (st, kind, s) not in used:
                    jpg(art_of(st, kind, s), f'unused_{st}_{kind}_{s}.jpg'.lower(), 640, 78)
    jpg(f'{W}/cmp_4b_9b_lora.jpg', 'old_4b_vs_9b.jpg', 1100, 78)  # the first version (4B model) next to the 9B maps


def process_pictures():
    for src, name, width, q in (
            ('in/lay_south_open_1.png', 'p_layout.jpg', 640, 80), ('in/r_0401.png', 'p_ref.jpg', 640, 80),
            (f'final/{mapset.G}/{mapset.G}_south_open_1_d.png', 'p_result.jpg', 640, 80),
            ('dataset/AR0400_0_0.png', 'p_dataset.jpg', 480, 80), ('samples9b_progress.jpg', 'p_training.jpg', 1100, 78),
            ('ew_refcopy.jpg', 'p_refcopy.jpg', 900, 78), ('final/K9_diagonal_1_kb.png', 'p_kitbash.jpg', 640, 80),
            ('final/K9_diagonal_1_day.png', 'p_kitbash_done.jpg', 640, 80), ('in/lay_south_open_1_mask.png', 'p_mask.jpg', 640, 80),
            ('mod_build/check_AR9501.png', 'p_walk.jpg', 640, 80)):
        jpg(f'{W}/{src}', name, width, q)


# ---------------------------------------------------------------- encounters
SPELLS = {1101: 'Blessing', 1102: 'Cure Light Wounds', 1103: 'Curse', 1106: 'Protection from Evil', 1201: 'Aid',
          1202: 'Cure Moderate Wounds', 1204: 'Spiritual Hammer', 1301: 'Call Lightning', 2101: 'Chromatic Orb', 2102: 'Armor',
          2103: 'Minor Embalming', 2107: 'Magic Missile', 2115: 'Blindness', 2121: 'Reign of Anger',
          2201: "Adder's Kiss", 2202: 'Black-Barbed Curse', 2203: 'Black-Barbed Shield', 2207: 'Ice Knife',
          2212: 'Swarm Curse', 2213: 'Horror', 2216: 'Blur', 2218: 'Infernal Orb', 2301: 'Ball Lightning', 2309: 'Vampiric Touch',
          2401: 'Blacksphere', 2402: 'Confusion', 2405: 'Force Missiles', 2408: 'Shroud of Shadows', 2502: 'Cone of Cold',
          1105: 'Halo of Lesser Revelation', 1303: 'Prayer', 1401: 'Cure Serious Wounds', 1501: 'Cure Critical Wounds',
          1601: 'Heal', 2111: 'Shield', 2209: 'Pain Mirror', 2211: 'Strength', 2304: 'Cloak of Warding',
          2305: "Elysium's Tears", 2307: 'Hold Undead', 2308: "Tasha's Unbearable Derisive Laughter",
          2406: 'Improved Strength', 2504: "Enoll Eva's Duplication", 2505: 'Desert Hell', 2506: 'Fire and Ice',
          2602: 'Globe of Invulnerability', 2604: 'Chain Lightning Storm', 2701: 'Acid Storm', 2702: 'Blade Storm',
          2704: 'Guardian Mantle', 2705: 'Stygian Ice Storm', 2802: 'Meteor Storm Bombardment', 2803: 'Deathbolt',
          2805: 'Power Word, Blind', 2902: 'Conflagration', 2905: "Elysium's Fires", 2909: 'Power Word, Kill',
          2912: 'Abyssal Fury'}
# names from PST:EE's SPL files (spell_text.py, 2026-12-18; research/creatures/planescape/pst_spells.csv)
WPN = {'IDAG': 'dagger', 'IMAC': 'club', 'ISWD': 'blade', 'POLE': 'polearm'}

# What the page says about each group, keyed by modgen.G group id: (text, source line for why it fits Sigil's streets). The labels follow the
# lore comments in modgen.G; "our idea" marks what the sources don't say outright.
WHY = {
    1: ("A Hive knife gang. The most ordinary way to get robbed in Sigil.",
        "PST AR0100/AR0300 thugs and INI respawns (research/planescape/areas/hive.md), VERIFIED; In the Cage printed "
        "p. 114, Scratch Wall marks, VERIFIED"),
    2: ("Collectors get paid by the corpse, and a scarred man who looks half dead is easy money.",
        "In the Cage printed p. 13, Dustmen pay Collectors, VERIFIED; collector spawns in the Hive INIs, VERIFIED; "
        "the motive is our idea, INFERRED"),
    3: ("He brings animated armour or a few elementals, all of one kind. From level 8 a tougher adept can take his "
         "place. Bring magic weapons: nothing he summons can be hurt without at least +1.",
        "PST townie wizard body 0xF05C (research/creatures/planescape/humanoid_kit.md), VERIFIED; armour and "
        "elemental sprites from the allowed list (research/creatures/allowed_creatures.md), VERIFIED; the group "
        "itself is our idea, INFERRED"),
    5: ("The faction of chaos doesn't need a reason. A chaos caster or a tiefling leads a mob of brawlers and "
         "thugs.",
        "In the Cage printed p. 100 and p. 113, Xaositects in the Hive, VERIFIED"),
    6: ("One rat casts spells while the rest keep back. When it dies or runs out, they all rush you.",
        "In the Cage printed p. 6 (cranium rats) and p. 50 (wererats of the Ditch), VERIFIED; PST CREs RAT, "
        "SPELRAT, WERERAT, THESIK and scripts 0108SRAT, 1500RATL, VERIFIED; the wererat priest is our idea, INFERRED"),
    8: ("The game already sends shadows after you in the Lower Ward. After dark they turn up in the other streets "
         "too.",
        "PST AR0500 and AR0600 Spawn_Shadows (research/planescape/areas/lower_ward.md, clerks_ward_and_mazes.md), "
        "VERIFIED"),
    9: ("The catacombs under Sigil are full of them. At night some come up to feed.",
        "In the Cage printed p. 7, catacombs under Sigil, VERIFIED; PST ghouls in AR1400-AR1700 "
        "(research/planescape/areas/catacombs_and_nations.md), VERIFIED; coming to the surface is our idea, INFERRED"),
    13: ("They grab people off the street to sell, with hired cutthroats to help.",
         "In the Cage printed p. 111, Night Market, VERIFIED; yuan-ti in Sigil, UNKNOWN; the group is our idea, "
         "INFERRED"),
    14: ("A street gang led by a sword-dancer, or by a hexer who throws Infernal Orbs.",
         "PST CREs LWTIEFM, LWTIEFF, BVTIEFM, BVTIEFF, VERIFIED; the gang is our idea, INFERRED"),
    15: ("He raises his own skeletons: bone workers at first, armoured warriors and a bone fiend later. Sometimes a "
         "skeleton priest walks with him.",
         "PST bone workers DN_SKEL, VERIFIED; skeleton sprites from the allowed list, "
         "VERIFIED; the necromancer is our idea, INFERRED"),
    16: ("Someone put a price on your head. Either a band of orogs comes to collect, or a mixed crew that works for "
         "a mage or a priest.",
         "PST thokola THKGRD, bariaur BARIA and githzerai CRSDSTL, VERIFIED; orog sprites from the allowed list, "
         "VERIFIED; the bounty is our idea, INFERRED"),
    17: ("Murder more than 12 people and they start looking for you. Some patrols bring a mage or a cleric, and "
         "they grow as you level.",
         "PST Mercykiller Patron SCMKRS and the Murder checks in DMERKIL1, DMERKIL2 and DMERKIL3, VERIFIED; the "
         "patrol, the mage and the cleric are our idea, INFERRED"),
}


# Armour sound: PST's RESDATA.INI gives every body an "armor" code 0-10, and PST has hit sounds HIT_01A..HIT_04K, one
# letter per code (11 letters, A = 0). The names are ours, from which bodies share a code (VERIFIED groupings, read
# 2026-12-18): 0 townies, Dustmen, ghouls; 1 Hive thugs, tieflings, githzerai, bariaur; 2 guards, Harmonium; 3 stone
# golem ghoul, statues; 4 skeleton workers, Morte; 5 abishai, cornugon, cranium rats; 6 Deionarra, the Transcendent
# One; 7 modrons, Nordom; 8 the Nameless One; 9 shadows; 10 Ignus.
ARMOUR = {0: 'cloth', 1: 'leather', 2: 'plate', 3: 'stone', 4: 'bone', 5: 'hide', 6: 'spirit', 7: 'metal',
          8: "the Nameless One's own", 9: 'shadow', 10: 'fire'}
_pst = {}


def pst():
    """PST:EE data the cards need: STRMOD rows, weapon dice, template CREs (read once)."""
    if not _pst:
        import cre, ie, itm_spl
        g = ie.Game('pstee_clean')
        rows = [l.split() for l in g.text('STRMOD', '2DA').splitlines()[3:]]
        _pst['strmod'] = {int(r[0]): (int(r[1]), int(r[2])) for r in rows if len(r) >= 3 and r[0].isdigit()}
        _pst['g'], _pst['cre'], _pst['itm'] = g, cre, itm_spl
    return _pst


# Weapons the mod makes itself, so the game has no file to read: {item: (the game's item it copies, damage type)}.
MOD_WEAPONS = {'XQSHADW': ('SHADOW1', 'crushing')}


def melee(res):
    """Weapon dice plus Strength damage (PST's STRMOD.2DA), when the weapon's 'add Strength bonus' flag is set."""
    c, d = modgen.C[res], pst()
    tpl = d['cre'].parse(d['g'], c['tpl'])
    strength = tpl['str'] if c['keep'] and 'st' not in c['own'] else c['st']
    wpn = c['wpn']
    if not c['keep'] and wpn is None:
        return None
    if c['keep']:
        eq = [x for x in modgen_row(c['tpl'], 'equipped').split(';') if x.startswith('Weapon1=')]
        if not eq:
            return None
        wpn = c['rearm'] or eq[0].split('=', 1)[1]
    wpn, kind = MOD_WEAPONS.get(wpn, (wpn, None))
    e = d['itm'].parse_itm(d['g'], wpn)['ext_headers'][0]
    hit, dmg = d['strmod'].get(strength, (0, 0)) if e['flags'] & 1 else (0, 0)
    bonus = e['damage_bonus'] + dmg
    dice = f'{e["dice_thrown"]}d{e["dice_sides"]}' + (f'+{bonus}' if bonus > 0 else f'{bonus}' if bonus else '')
    return dice, kind or e['damage_name'], strength, hit


_rows = {}


def modgen_row(tpl, col):
    if not _rows:
        import csv
        for r in csv.DictReader(open(os.path.join(ROOT, 'research', 'creatures', 'planescape', 'cre_full.csv'),
                                     encoding='utf-8')):
            _rows[r['cre']] = r
    return _rows[tpl][col]


def weapon_text(res):
    """What it hits with, with dice, for example 'blade 1d8+1 slashing (+1 to hit)'."""
    c = modgen.C[res]
    wpn = c['wpn']
    weapon = 'hits for' if c['keep'] or c['port'] else ('unarmed' if wpn is None else WPN.get(wpn[:4], wpn[:4]))
    if c['keep'] and (c['dust'] or c['coll'] or c['alley']):
        # The Dustman and Collector cards keep the game's own weapon; the rats and ghouls above keep the same slot but
        # only say what they hit for. Read the real item's name so the card says "Jagged Knife".
        eq = [x for x in modgen_row(c['tpl'], 'equipped').split(';') if x.startswith('Weapon1=')]
        if eq:
            item = eq[0].split('=', 1)[1]
            weapon = pst()['itm'].parse_itm(pst()['g'], item).get('name_id') or WPN.get(item[:4], item)
    if c['baat'] and res != 'XQBFIR':
        weapon = 'blades' if res == 'XQBMAR' else 'claws'
    if res == 'XQEBAR':
        weapon = 'polearm'
    if (c['tomb'] or c['cat']) and not c['keep']:
        weapon = {'MC': 'mace', 'AX': 'axe', 'S0': 'sword'}.get(c['wanim'], 'dagger' if (c['wpn'] or '').startswith('IDAG') else 'claws' if c['hold'] or res in ('XQTFND', 'XQCSKF') else 'fists')
    m = melee(res)
    if m:
        dice, kind, _strength, hit = m
        weapon += f' {dice} {kind}'
        if hit:
            weapon += f' ({hit:+d} to hit)'
    return weapon


# PST's own SHADOW template already needs +1 (modgen.GEAR's note), so it has no row of its own there.
NEED = {'XQSHAD': 'PLUS1IM', 'XQCSHD': 'PLUS1IM'}


def need_text(res):
    """The weapon bonus it takes to hurt it, from modgen.GEAR."""
    m = re.fullmatch(r'PLUS(\d)IM', (modgen.GEAR.get(res) or {}).get('imm') or NEED.get(res, ''))
    return f'Needs +{m[1]} weapons or better' if m else ''


def listed(spells):
    return ', '.join(SPELLS.get(x, str(x)) + (f' x{n}' if n > 1 else '') for x, n in sorted(spells.items(), key=lambda t: t[0] // 100 % 10))


def spell_rows(res):
    cast = modgen.CASTERS.get(res)
    if not cast:
        return []
    return [(k, listed(v)) for k, v in (('Casts', cast['attack']), ('Opens with', cast['buff']), ('Heals with', cast['heal']),
                                        ('Boosts an ally with', cast.get('ally'))) if v]


def creature_card(res, label='', ally=''):
    """One creature: its sprite as the game draws it (own colours), then its stats."""
    c = modgen.C[res]
    src = os.path.join(W, 'pages', 'cre', res + '.png')
    name = f'cre_{res.lower()}.png'
    if os.path.exists(src):
        im = Image.open(src)
        im.thumbnail((200, 230), Image.NEAREST)
        im.save(os.path.join(IMG, name), optimize=True)
    n = modgen.attacks_per_round(c['att'])
    nums = [('Level', c['lvl']), ('HP', c['hp']), ('AC', c['ac']), ('THAC0', c['th']), ('XP', f'{c["xp"]:,}')]
    hit = f'{weapon_text(res)}, {modgen.attacks_text(c["att"])} attack{"s" if n != 1 else ""} a round'
    img = 'img/' + name if os.path.exists(os.path.join(IMG, name)) else ''
    if ally:  # what it carries is for the fight, not loot, and nobody gets xp for it
        return L.creature(img, c['name'], nums[:-1], label, hit, '', [('Uses', f'{ally}, once each')], ally=True)
    return L.creature(img, c['name'], nums,
                      label, hit, need_text(res), spell_rows(res), L.drops(c, SPELLS))


def cards(pairs):
    """Cards for [(creature, tag)]. Look-alikes that share a name and every number (three Curst Mages) get one card."""
    out = {}
    for r, tag in pairs:
        html = creature_card(r, tag)
        out.setdefault(re.sub(r'img/cre_\w+', '', html), html)
    return ''.join(out.values())


def force_cmd(code):
    return f"<div class=cmd><pre>C:Eval('SetGlobal(\"XQ_FORCE\",\"GLOBAL\",{code})')</pre></div>"


def band(entry):
    """From which party level on an entry of a group can turn up."""
    lo, hi = entry[2], (entry[3] if len(entry) > 3 else 9)
    if lo <= 6 and hi >= 9:
        return ''
    if hi >= 9:
        return f'from level {lo}'
    return f'level {lo} to {hi}' if lo > 6 else f'up to level {hi}'


def group_html(g):
    """One ambush group: how often, who leads it, who comes along, and the console line to try it."""
    gate, fl = g['gate'], g['flavours']
    when = ('at night' if gate == 'night' else f'after {modgen.MURDER} murders' if gate == 'murder'
            else f'from level {gate}' if isinstance(gate, int) else 'any time')

    def foes(pairs):
        return f'<div class=foes>{cards(pairs)}</div>'

    def leaders(f):
        out = [(e[0], band(e)) for e in f['boss']]
        return out + [(e[0], ('sometimes along, ' + band(e)).rstrip(', ')) for e in f['second'] if e[0] not in {b[0] for b in f['boss']}]

    def crew(f):
        lo, hi = f['size']
        return f'{lo}{f" to {hi}" if hi > lo else ""} of these, more at higher levels'

    parts = ''
    same = len(fl) > 1 and all(leaders(f) == leaders(fl[0]) and f['size'] == fl[0]['size'] for f in fl)
    for f in fl[:1] if same else fl:
        title = f'{L.cap(f["name"])}: ' if len(fl) > 1 and not same else ''
        if leaders(f):
            parts += f'<h4>{E(title)}led by one of these</h4>{foes(leaders(f))}' if title else f'<h4>Led by one of these</h4>{foes(leaders(f))}'
            title = ''
        if f['always']:
            parts += f'<h4>Always with one of these</h4>{foes([(e[0], band(e)) for e in f["always"]])}'
        if same:  # one leader, several kinds of company: everybody once
            pairs = [(r, band(e)) for r, e in {e[0]: e for v in fl for e in v['pool']}.items()]
        else:
            pairs = [(e[0], band(e)) for e in f['pool']]
        parts += f'<h4>{E(title)}{"With" if leaders(f) or f["always"] else L.cap(crew(f))}{" " + crew(f) if leaders(f) or f["always"] else ""}</h4>{foes(pairs)}'
    code = g['id'] * 10
    test = force_cmd(code)
    if len(fl) > 1:
        test += ''.join(f'<p>{E(L.cap(f["name"]))} only</p>{force_cmd(code + n)}' for n, f in enumerate(fl, 1))
    total = sum(x['w'] for x in modgen.G)
    text = WHY.get(g['id'], ('', ''))[0]  # where that comes from stays in WHY
    return (f'<div class=group id="{slug(g["name"])}"><h3>{E(g["name"])}</h3><p class=when>{round(100 * g["w"] / total)}% of ambushes, {when}</p>'
            f'<p>{E(text)}</p>{parts}<details class=line><summary>Try this one</summary>{test}</details></div>')


def slug(name):
    return re.sub(r'[^a-z]+', '-', name.lower()).strip('-')


def ambushes_page():
    import cresprites
    cresprites.main(os.path.join(W, 'pages', 'cre'))
    total = sum(g['w'] for g in modgen.G)
    index = ''.join(f'<a href="#{slug(g["name"])}">{E(g["name"])} <span>{round(100 * g["w"] / total)}%</span></a>' for g in modgen.G)
    c = L.components()
    lede = f'{len(modgen.G)} groups can jump you between two streets of Sigil. You land in a back alley with a gang around you, and you can fight or run.'
    top = (f'<p class=weidu><b>Components 0 to 4</b> <span>Pick how often: rare, normal, frequent, very frequent, or guaranteed for testing</span></p>')
    assert [c[i].split()[0] for i in range(5)] == ['Rare', 'Normal', 'Frequent', 'Very', 'Guaranteed'], c
    body = f'''{L.head('Ambushes', lede, '../nexus/fight_4_bounty_hunters.jpg', top)}
<main>
<section><div class=two><div><h2>When it happens</h2>
<ul><li>On the way from one street area to another: five in the Hive, Ragpicker's Square, the Lower Ward and the Clerk's Ward.</li>
<li>In about 1 trip in 20, 10, 5 or 2, depending on what you picked.</li>
<li>Never on your first visit to an area, never when you step out of a building, and never between the Lower Ward and the Clerk's Ward.</li></ul></div>
<div><h2>What to expect</h2>
<ul><li>Level 3 is enough to start. Bigger groups and new enemies come in at levels 7, 8 and 9.</li>
<li>To run, click an open edge of the map, where the cursor changes. Everyone leaves as soon as one of you gets there, and you're back where you were.</li>
<li>Casters only use spells the game already has, and they run out.</li>
<li>Nobody here carries special items, just the game's usual random treasure. The good loot is on the <a href="../index.html#loot">bosses in the areas</a>.</li></ul></div></div></section>
<section><h2>The groups</h2><p class=intro>The leader and the company change from fight to fight. Lower AC and THAC0 are better.</p>
<nav class=index aria-label="Groups">{index}</nav></section>
<section>{''.join(group_html(g) for g in modgen.G)}</section>
<section id=try><h2>Start one yourself</h2>
<p>Stand on any map outside a fight, open the console with Ctrl+Space and paste the line under a group. If the console doesn't open, add
<code>SetPrivateProfileString('Program Options','Debug Mode','1')</code> to <code>Baldur.lua</code> in the game's documents folder and restart.</p>
<p>To pick the map too, enter this first, with {', '.join(m[0][2:] for m in mapset.maps()[:-1])} or {mapset.maps()[-1][0][2:]}:</p>
<div class=cmd><pre>C:Eval('SetGlobal("XQ_FORCEMAP","GLOBAL",9501)')</pre></div></section>
</main>'''
    L.frame('pst_encounters/ambushes.html', 'Ambushes', body, f'The {len(modgen.G)} ambush groups, with stats and spells for every enemy.',
            'ambushes', 'nexus/fight_4_bounty_hunters.jpg')


def main():
    os.makedirs(IMG, exist_ok=True)
    maps = mapset.maps()
    map_pictures(maps)
    unused_pictures(maps)
    process_pictures()
    import webhome
    webhome.build()
    ambushes_page()
    import tombpage
    tombpage.build()
    import partpages
    partpages.build()
    size = sum(os.path.getsize(os.path.join(IMG, f)) for f in os.listdir(IMG))
    print(OUT, len(os.listdir(IMG)), 'images', round(size / 2 ** 20, 1), 'MB')


if __name__ == '__main__':
    main()
