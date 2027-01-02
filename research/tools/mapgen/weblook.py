"""The look of the website: the frame every page shares (header, footer, fonts) and the pieces pages are made of.

Styles and scripts are docs/site/site.css and docs/site/site.js, edited by hand. Needs no game files.
Used by webhome.py (main page, development, editor), pages.py, tombpage.py and partpages.py.
"""
import html, os, re
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
DOCS = os.path.join(ROOT, 'docs')
URL = 'https://b5635.github.io/pst-encounters/'
REPO = 'https://github.com/b5635/pst-encounters'
E = html.escape

# The optional parts in the order you reach them: page, title, the Nameless One's level, one line, picture of the place, one of its new enemies.
AREAS = [
    ('mausoleum.html', 'Mausoleum', '3-4', 'Skeleton priests, a mage, a ghast, and two Bone Fiends beside Strahan.', 'tomb_10_after.jpg', 'xqtnec'),
    ('hive.html', 'Hive casters', '3+', 'One Hive Thug in three is a priest or a wizard.', 'part_11_AR0300_2_after.jpg', 'xqhwiz'),
    ('dustmen.html', 'Dustman casters', '3+', 'One nameless Dustman in three knows a spell or two.', 'part_13_AR0205_1_after.jpg', 'xqdm1'),
    ('collectors.html', 'Collector mages', '3+', 'Hit a Collector and he hits back with Magic Missile.', 'part_14_AR0101_5_after.jpg', 'xqcrma'),
    ('alley.html', 'Alley of Dangerous Angles', '3-5', 'Both gang leaders are level 6, and their gangs have mages.', 'part_18_AR0301_14_after.jpg', 'xqkryst'),
    ('tenement.html', 'Tenement of Thugs', '6-8', 'Seven mages instead of one, and eleven recruits. Your ally Sybil is tougher too.', 'part_12_AR0403_3_after.jpg', 'xqsdmag'),
    ('trashwarrens.html', 'Trash Warrens and village thugs', '6', 'Mages, priests and bariaur brutes among the thugs.', 'part_16_AR0108_2_after.jpg', 'xqtmbr'),
    ('catacombs.html', 'Catacombs', '6-7', 'Two empty crypts now hold undead and a level 9 boss each.', 'part_15_AR1403_1_after.jpg', 'xqcsam'),
    ('deadnations.html', 'Dead Nations', '7', 'Skeleton priests and mages, and Acaste can paralyse you.', 'part_25_AR1500_2_after.jpg', 'xqdnpr'),
    ('wererats.html', 'Wererat shamans', '7', 'One wererat in four in the Warrens of Thought is a priest.', 'part_21_AR1600_3_after.jpg', 'xqwshm'),
    ('wereratmages.html', 'Wererat mages', '8', "Three of the ten wererats in Lothar's dungeon are mages.", 'part_22_AR0508_1_after.jpg', 'xqwrmg'),
    ('undersigil.html', 'Undersigil', '8+', 'Orogs, minotaurs, salamanders, lizardmen, and a marilith.', 'part_AR2000_1_after.jpg', 'xqmino'),
    ('ravel.html', "Ravel's Maze", '11-12', 'Five elementals and a shambling mound in the hedges.', 'part_17_AR0610_14_after.jpg', 'xqrmfe'),
    ('curst.html', 'Curst', '12-13', 'Mage officers in the prison, and a captain at Vhailor\'s cell.', 'part_20_AR0702_1_after.jpg', 'xqccap'),
    ('escaped.html', 'Escaped prisoners', '12-13', 'Nine of them are loose in the caves under Curst.', 'part_24_AR0708_1_after.jpg', 'xqeyua'),
    ('baator.html', 'Baator and the Outlands', '14', 'Horned devils, a marilith and a pit fiend.', 'part_AR1001_4_after.jpg', 'xqbpit'),
]
# The header of every page: (id, text, path from docs/).
NAV = [('ambushes', 'Ambushes', 'pst_encounters/ambushes.html'), ('areas', 'Areas', None),
       ('development', 'Development', 'pst_encounters/development.html')]


def frame(path, title, body, desc='', here='', picture='nexus/fight_3_orogs.jpg'):
    """Write docs/<path>: the shared header and footer with body between them. here: the NAV id, or a page name from AREAS."""
    up = '../' * path.count('/')
    nav = ''
    for key, text, to in NAV:
        on = ' class=on' if here == key or (key == 'areas' and here in {a[0] for a in AREAS}) else ''
        if to:
            nav += f'<a href="{up}{to}"{on}>{text}</a>'
        else:
            rows = ''.join(f'<a href="{up}pst_encounters/{f}"{" class=on" if f == here else ""}><b>{E(t)}</b><span>Level {lv}</span></a>'
                           for f, t, lv, *_ in AREAS)
            nav += f'<details><summary{on}>{text}</summary><div class=menu>{rows}</div></details>'
    name = title if path == 'index.html' else f'{title} - Planescape Torment Encounters'
    about = E(desc or 'An enemy overhaul for Planescape: Torment: Enhanced Edition.')
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(name)}</title>
<meta name="description" content="{about}">
<meta property="og:title" content="{E(name)}">
<meta property="og:description" content="{about}">
<meta property="og:image" content="{URL}{picture}">
<link rel="icon" href="{up}site/ring.svg">
<link rel="preload" href="{up}site/fonts/metamorphous-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}site/site.css">
<script>document.documentElement.className='js'</script>
<script src="{up}site/site.js" defer></script>
</head>
<body>
<header class=bar><a class=home href="{up}index.html">Planescape Torment Encounters</a><nav>{nav}</nav><a class=get href="{REPO}/releases/latest">Download</a></header>
{body}
<footer class=foot><p>The "waylaid" sound and the Baldur's Gate II and Icewind Dale sprites belong to Beamdog and Wizards of the Coast.</p>
<p><a href="{REPO}">GitHub</a> <a href="{REPO}/issues">Report a bug</a></p></footer>
</body>
</html>
'''
    with open(os.path.join(DOCS, *path.split('/')), 'w', encoding='utf-8', newline='\n') as f:
        f.write(doc)


def head(title, lede, picture, extra=''):
    """The top of a page: its name and one or two sentences over a picture from the game."""
    return (f'<div class=head><img class=back src="{picture}" alt=""><div class=in><h1>{E(title)}</h1>'
            f'<p class=lede>{lede}</p>{extra}</div></div>')


def neighbours(file):
    """Links to the part before and after this one, in the order you reach them."""
    i = [a[0] for a in AREAS].index(file)
    out = ''
    for j, word in ((i - 1, 'Before this'), (i + 1, 'After this')):
        if 0 <= j < len(AREAS):
            f, t, lv, _, pic, _ = AREAS[j]
            out += f'<a href="{f}"><img src="img/{pic}" alt="" loading=lazy><span>{word}</span><b>{E(t)}</b><i>Level {lv}</i></a>'
    return f'<nav class=next aria-label="Other areas">{out}</nav>'


def shot(img, cap, alt=None, size=None):
    """A picture that opens full size."""
    wh = f' width={size[0]} height={size[1]}' if size else ''
    return (f'<figure class=shot><a href="{img}"><img src="{img}"{wh} alt="{E(alt or re.sub("<.*?>", "", cap))}" loading=lazy></a>'
            f'<figcaption>{cap}</figcaption></figure>')


def compare(before, after, size, who_before, who_after, label='Now', up=''):
    """The same spot before and after, one picture over the other with a handle to drag (side by side without scripts)."""
    w, h = size
    return (f'<figure class=vs><div class=pic style="aspect-ratio:{w}/{h}">'
            f'<img src="{up}img/{before}" width={w} height={h} loading=lazy alt="Before: {E(who_before)}">'
            f'<img class=new src="{up}img/{after}" width={w} height={h} loading=lazy alt="{E(label)}: {E(who_after)}">'
            f'<input type=range min=0 max=100 value=30 aria-label="Slide between before and after"></div>'
            f'<figcaption><span><b>Before</b> {E(cap(who_before))}</span>'
            f'<span class=now><b>{E(label)}</b> {E(cap(who_after))}</span></figcaption></figure>')


def cap(text):
    return text[:1].upper() + text[1:]


def board(img, size, alt, links):
    """An area map with numbered or lettered markers on it. links: the markers' HTML (marker())."""
    return (f'<div class=board><img src="img/{img}" width={size[0]} height={size[1]} alt="{E(alt)}">{links}</div>')


def marker(text, left, top, to=None, title=''):
    go = f' href="#{to}"' if to else ''
    tip = f' title="{E(title)}"' if title else ''
    return f'<a{go}{tip} style="left:{left:.1f}%;top:{top:.1f}%">{E(str(text))}</a>'


def creature(img, name, nums, tag='', hit='', need='', spells=(), drops='', note='', ally=False):
    """One enemy standing in its red ring, or an ally in a green one. nums: [(label, value)]; spells: [(when, text)]."""
    pic = f'<div class=ring><img src="{img}" alt="{E(name)}" loading=lazy></div>' if img else '<div class=ring></div>'
    dl = ''.join(f'<div><dt>{E(k)}</dt><dd>{E(str(v))}</dd></div>' for k, v in nums)
    rows = f'<p>{E(cap(hit))}</p>' if hit else ''
    rows += f'<p class=need>{E(need)}</p>' if need else ''
    rows += ''.join(f'<p><b>{E(k)}</b> {E(v)}</p>' for k, v in spells)
    rows += f'<p class=drops><b>Drops</b> {E(drops)}</p>' if drops else ''
    rows += f'<p>{E(note)}</p>' if note else ''
    return (f'<article class="foe{" boss" if drops else ""}{" ally" if ally else ""}">{pic}<div><h4>{E(name)}{f" <span>{E(tag)}</span>" if tag else ""}</h4>'
            f'<dl>{dl}</dl>{rows}</div></article>')


# ------------------------------------------------------------------ loot
# The identified names of the special items (`items` in modgen.py, from its notes on boss loot and the Alley's charms).
ITEMS = {'UMEI': 'Umei Kaihen (+3 punch daggers)', 'MIRIMAG': 'Mirror of Imaging', 'FEATHER': 'Chaos Feather',
         'BRIMHAM': 'Brimstone Hammer (+1, fire damage)', 'SHARD': 'Shards of Fate', 'AXMAG': 'Enchanted Battle Axe',
         'THIEF2': 'Serpent Ring', 'MAGE4': 'Magus Shield', 'BONECHRM': 'Bone Charm', 'BLOOCHRM': 'Blood Charm',
         'CFLYCHRM': 'Corpse Fly Charm', 'HEARCHRM': 'Heart Charm', 'CLOTCHRM': 'Clot Charm', 'MURK': 'Murk',
         'ADDRTEAR': "Adder's Tear"}


def drops(c, spells):
    """The special items a creature leaves behind, as text. c: its entry in modgen.C; spells: {number: name}."""
    out = []
    for code in c['items']:
        m = re.fullmatch(r'SP(PR|WI)(\d+)', code)
        out.append('Scroll of ' + spells[(1000 if m[1] == 'PR' else 2000) + int(m[2])] if m else ITEMS[code])
    # the Alley's two leaders use theirs up in the fight
    return ', '.join(out) + (' (whatever is left after the fight)' if c['alley'] and out else '')


# ------------------------------------------------------------------ the installer
@lru_cache(None)
def components():
    """{number: text} of everything the installer asks, as the player sees it (read from the mod's own files)."""
    mod = os.path.join(ROOT, 'mod', 'pst_encounters')
    tp2 = next(os.path.join(mod, f) for f in os.listdir(mod) if f.endswith('.tp2'))
    tra = next(os.path.join(d, 'setup.tra') for d, _, fs in os.walk(mod) if 'setup.tra' in fs)
    text = dict(re.findall(r'^@(\d+)\s*=\s*~(.*?)~', open(tra, encoding='utf-8').read(), re.M))
    return {int(n): text[t] for t, n in re.findall(r'^BEGIN @(\d+) DESIGNATED (\d+)', open(tp2, encoding='utf-8').read(), re.M)}


def component(no):
    """The line at the top of a part's page that says what to pick in the installer."""
    return f'<p class=weidu><b>Component {no}</b> <span>{E(components()[no])}</span></p>'
