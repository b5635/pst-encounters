"""The pages of the website that need no game files: the main page, Development and the editor.

  python -I webhome.py      (pages.py runs it too)

Writes docs/index.html, docs/pst_encounters/development.html, docs/editor/index.html, and a forward at the old address of every
page that moved to Development. The pictures are already in docs/; pages.py and editor/screenshots.py make them.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mapset, modgen, weblook as L  # noqa: E402

E = L.E
# Who stands in the line on the main page: creature, name, where to read about it.
CROWD = [('xqhwiz', 'Hive Wizard', 'hive.html'), ('xqtfnd', 'Bone Fiend', 'mausoleum.html'), ('xqoroc', 'Orog Chieftain', 'ambushes.html#bounty-hunters'),
         ('xqplag', 'Tarnished Sentry', 'ambushes.html#hedge-wizard'), ('xqbmar', 'Marilith', 'baator.html'), ('xqbpit', 'Pit Fiend', 'baator.html'),
         ('xqrmfe', 'Fire Elemental', 'ravel.html'), ('xqyuan', 'Yuan-ti', 'ambushes.html#yuan-ti-flesh-traders'),
         ('xqmino', 'Minotaur', 'undersigil.html'), ('xqtifb', 'Tiefling Blademaster', 'ambushes.html#tieflings')]
FIGHTS = [('fight_4_bounty_hunters', 'Bounty hunters: orogs and a bariaur'), ('fight_7_necromancer_night', 'The necromancer, at night'),
          ('fight_2_yuan_ti', 'Yuan-ti flesh traders'), ('fight_5_hedge_wizard', 'The hedge wizard opens with Magic Missile'),
          ('fight_6_animated_armour', 'His animated armour')]
# Bosses with something worth taking: creature, where, page.
LOOT = [('XQTNEC', "Mausoleum, at Strahan's door", 'mausoleum.html'), ('XQCSAP', 'Mosaic Crypt', 'catacombs.html'),
        ('XQCSAM', 'Dismembered Crypt', 'catacombs.html'), ('XQMARI', 'Undersigil', 'undersigil.html'),
        ('XQEYUA', 'Caves under Curst', 'escaped.html'), ('XQESOR', 'Caves under Curst', 'escaped.html'),
        ('XQCCAP', "Curst Prison, Vhailor's cell", 'curst.html'), ('XQBMAR', 'Pillar of Skulls', 'baator.html'),
        ('XQBPIT', "Outlands, or Fhjull's home", 'baator.html')]


def enemies():
    """Everybody the mod puts in the game: the ambush groups and the parts."""
    out = {e[0] for g in modgen.G for f in g['flavours'] for k in ('boss', 'second', 'always', 'pool') for e in f[k]}
    parts = (modgen.HIVE_CRE, modgen.DUST_CRE, modgen.COLL_CRE, modgen.TRASH_ALL, modgen.CAT_CRE, modgen.RAVEL_CRE, modgen.ALLEY_CRE, modgen.CURST_CRE,
             modgen.WRAT_CRE, modgen.WRMG_CRE, modgen.BAAT_CRE, modgen.ESC_CRE, modgen.DEAD_CRE, ('XQSDMAG', 'XQSDREC', 'XQSYBIL'),
             [r for r in modgen.UNDER_CRE if r not in modgen.UNDER_UNUSED], [r for r, c in modgen.C.items() if c['tomb']])
    return out.union(*parts)


def home():
    from pages import SPELLS
    P = 'pst_encounters/'
    kinds = len({modgen.C[r]['name'] for r in enemies()})
    crowd = ''.join(f'<a href="{P}{to}"><div class=ring><img src="{P}img/cre_{c}.png" alt=""></div>{E(n)}</a>' for c, n, to in CROWD)
    fights = ''.join(f'<figure><img src="nexus/{f}.jpg" alt="{E(t)}" loading=lazy><figcaption>{E(t)}</figcaption></figure>' for f, t in FIGHTS)
    areas = ''.join(f'<a href="{P}{f}"><span class=pic><img src="{P}img/{pic}" alt="" loading=lazy><i>Level {lv}</i>'
                    f'<span class=ring><img src="{P}img/cre_{spr}.png" alt="" loading=lazy></span></span><b>{E(t)}</b><span>{E(about)}</span></a>'
                    for f, t, lv, about, pic, spr in L.AREAS)
    loot = ''.join(f'<a href="{P}{page}"><div class=ring><img src="{P}img/cre_{c.lower()}.png" alt="" loading=lazy></div>'
                   f'<div><b>{E(modgen.C[c]["name"])}</b><i>{E(where)}</i><span>{E(L.drops(modgen.C[c], SPELLS))}</span></div></a>' for c, where, page in LOOT)
    maps = ''.join(f'<a href="{P}img/{m[0].lower()}.jpg"><img src="{P}img/{m[0].lower()}.jpg" alt="Ambush map {m[0]}" loading=lazy></a>' for m in mapset.maps())
    body = f'''<main>
<div class=hero><img src="nexus/fight_3_orogs.jpg" alt="The party fighting a band of orogs in a Hive back street"><div class=in>
<h1>Planescape Torment Encounters</h1>
<p class=lede>An enemy overhaul for the Enhanced Edition. {kinds} new and reworked enemies, from the Mortuary to Baator, and ambushes in the streets of Sigil.</p>
<a class=btn href="{L.REPO}/releases/latest">Download</a></div></div>
<div class=crowd><img class=back src="{P}img/ar9505.jpg" alt=""><div class=in><h2>Torment's enemies, redone</h2>
<p class=lede>The original sends the same thugs and skeletons at you over and over. Now they come with mages, priests and bosses, next to
monsters from Baldur's Gate II and Icewind Dale.</p><div class=row>{crowd}</div></div></div>
<section><div class=split><div><h2>Before and after</h2>
<p>Strahan's sanctum used to have six skeleton workers in it. Drag the handle to see who's there now.</p>
<p><a href="{P}mausoleum.html">See the rest of the Mausoleum</a></p></div>
{L.compare('tomb_10_before.jpg', 'tomb_10_after.jpg', (760, 570), 'Strahan, 6 skeleton workers', 'Strahan, 2 Bone Fiends, a priest, a guardian, 2 workers', up=P)}</div></section>
<section id=parts><h2>{len(L.AREAS)} areas changed</h2>
<p class=intro>Install all of them or only the ones you want. In order of the Nameless One's level when you get there.</p>
<div class=areas>{areas}</div></section>
<section id=loot><h2>Bosses with loot</h2>
<p class=intro>Each one comes once per save. This is what they drop.</p>
<div class=loot>{loot}</div></section>
<section><div class=split><div><h2>Ambushes</h2>
<p>Travel between two streets and you can get waylaid, like in Baldur's Gate II. {len(modgen.G)} groups, tougher as you level, some only at night.</p>
<p>You pick the odds: 1 trip in 20, 10, 5 or 2.</p>
<p><a href="{P}ambushes.html">All the groups, with stats</a></p></div>
<img src="nexus/fight_1_waylaid.jpg" alt="The party in an alley, with the line: You have been waylaid by enemies and must defend yourself!" loading=lazy style="border-radius:4px"></div></section>
<section class=flush><div class=fights>{fights}</div></section>
<section><h2>New ambush maps</h2><div class=maps>{maps}</div></section>
<section id=install><h2>Install</h2>
<ol class=steps><li>Download the zip for your system from the <a href="{L.REPO}/releases/latest">latest release</a>.</li>
<li>Unzip it into your game folder, next to <code>Torment.exe</code>.</li>
<li>Run <code>setup-pst_encounters</code> and pick what you want.</li></ol>
<p class=intro>Needs the Enhanced Edition. Works with PST:EE Forever. Run the setup again to uninstall.</p></section>
</main>'''
    L.frame('index.html', 'Planescape Torment Encounters', body, f'An enemy overhaul for Planescape: Torment: Enhanced Edition. {kinds} new and reworked '
            'enemies, bosses with loot, and random ambushes in the streets of Sigil.')


# ---------------------------------------------------------------- development
KIND = {'south_open': 'open to the south', 'east_west': 'east to west', 'west_south': 'from the west, bending south', 'diagonal': 'diagonal'}


def pic(name, cap, alt=None):
    path = os.path.join(L.DOCS, 'pst_encounters', 'img', name)
    return L.shot('img/' + name, cap, alt) if os.path.exists(path) else ''


def step(title, text, pics=''):
    return f'<div class=step><div><h3>{title}</h3>{text}</div><div class=grid>{pics}</div></div>'


def development():
    maps = mapset.maps()
    cards = ''
    for ar, _st, kind, _seed, _art, _prior in maps:
        a = ar.lower()
        painted = os.path.exists(os.path.join(HERE, 'walk_painted', ar + '.png'))
        cards += (f'<div id="{a}">{pic(f"{a}.jpg", f"<b>{ar}</b>, {KIND[kind]}")}<details class=files><summary>Its other files</summary><div class=grid>'
                  + pic(f'{a}_walk.jpg', 'Walkable, in red' + (' (painted by hand)' if painted else '')) + pic(f'{a}_hd.jpg', 'Normal and HD, same spot')
                  + pic(f'{a}_lm.png', 'Light map') + pic(f'{a}_ht.png', 'Height map (flat)')
                  + (pic(f'{a}_day.jpg', 'In the game, noon') + pic(f'{a}_night.jpg', 'In the game, midnight')) + '</div></details></div>')
    used, left = {m[1:4] for m in maps}, ''
    for st, seeds in ((mapset.G, (1, 2, 3)), (mapset.K, (1, 2, 3, 4))):
        for kind in mapset.KINDS:
            for s in seeds:
                if (st, kind, s) not in used:
                    how = 'kitbashed' if st[0] == 'K' else 'from a sketch'
                    left += pic(f'unused_{st}_{kind}_{s}.jpg'.lower(), f'{L.cap(KIND[kind])}, {how}')
    steps = (
        step('Teach the model Sigil', '''<p>The maps are drawn by an image model, FLUX.2 klein 9B. On its own it draws generic fantasy towns, so we
trained a LoRA on 244 crops of the game's own streets: the Hive, the Lower Ward, the Clerk's Ward and Curst. That's 2,000 steps, about seven hours on an
RTX 4060 Ti.</p>''', pic('p_dataset.jpg', 'A training crop, from the Hive') + pic('p_training.jpg', 'Steps 500, 1,000 and 1,500'))
        + step('Sketch the street', '''<p>Grey boxes are buildings, brown is street. There are four layouts with a few variations each. The sketch decides where
the exits end up.</p>''', pic('p_layout.jpg', 'The sketch') + pic('p_mask.jpg', 'The street in it'))
        + step('Draw it', '''<p>The model gets the sketch, one real picture of the Hive for style, and a prompt: riveted iron domes, blade spikes, plank heaps,
packed dirt. We keep the good ones. Sometimes it copies the style picture instead of following the sketch, and then it gets another one.</p>''',
               pic('p_ref.jpg', 'Style picture, a real Hive area') + pic('p_result.jpg', 'What came out, AR9501')
               + pic('p_refcopy.jpg', 'Bottom left: it copied the style picture, cottage and all', 'A map that copied its style picture'))
        + step('Mark where you can walk', '''<p>The game wants a grid of 16 by 12 pixel cells. A script makes a first guess from the colour of the dirt, then we
paint it by hand.</p>''', pic('p_walk.jpg', 'Red is walkable'))
        + step('Build the area', '''<p>A script writes the files the game reads: tiles, wall shapes, exits, light and height maps, and the picture for the map
screen. SeedVR2 makes the 4x version for PST:EE Forever. Then test scripts start ambushes in a copy of the game and check who spawns and whether the exits
work.</p>''', pic('ar9501_hd.jpg', 'Normal and HD, same spot') + pic('ar9501_lm.png', 'Light map')))
    body = f'''{L.head('Development', 'How the mod is made, and the tools we use. Everything here is open, so take what you need.', 'img/ar9507.jpg',
                       '<nav class=jump aria-label="On this page"><a href="#editor">Encounter editor</a><a href="#maps">Maps in the mod</a><a href="#process">How a map is made</a>'
                       '<a href="#unused">Maps we left out</a><a href="#sprites">Sprite gallery</a></nav>')}
<main>
<section id=editor><div class=split><div><h2>Encounter editor</h2>
<p>A desktop tool that shows where every enemy in the game spawns. Use it to place new ones, or to change the stats and spells of ours.</p>
<p><a href="../editor/index.html">What it does and how to run it</a></p><p><a href="../editor/index.html#contribute">Send us an encounter you made</a></p></div>
<a href="../editor/index.html"><img src="../editor/img/area.jpg" alt="The Buried Village in the editor" loading=lazy style="border-radius:4px"></a></div></section>
<section id=maps><h2>Maps in the mod</h2>
<p class=intro>The {len(maps)} ambush maps. Each is 1280 by 960 pixels, the size of a small area in the game. At night the game darkens them itself.</p>
<div class="grid big">{cards}</div></section>
<section id=process><h2>How a map is made</h2>{steps}</section>
<section id=unused><h2>Maps we left out</h2>
<p class=intro>Kitbashed maps start from real buildings and props cut out of the game, which the model then paints over. They came out flat and empty, so none
made it in.</p>
<div class=grid>{left}{pic('p_kitbash.jpg', 'A kitbash before the repaint')}{pic('p_kitbash_done.jpg', 'And after')}</div>
<h3 style="margin-top:38px">The first version</h3><p>The first maps came from a smaller model (rows marked 4B). The 9B ones replaced them.</p>
{pic('old_4b_vs_9b.jpg', 'The 4B and 9B maps next to each other')}</section>
<section id=sprites><h2>Sprite gallery</h2>
<p>Every creature sprite in Baldur's Gate II: EE and Icewind Dale: EE that could fit, with the ones we passed on. For modders. These pages are big.</p>
<div class=sprites><a class=get href="../sprite_gallery/sprite_gallery.html">Open the gallery (33 MB)</a></div></section>
</main>'''
    L.frame('pst_encounters/development.html', 'Development', body, 'How the mod is made: the encounter editor, the ambush maps and how we make them, '
            'and a sprite gallery for modders.', 'development', 'pst_encounters/img/ar9507.jpg')


# ---------------------------------------------------------------- the editor
def editor():
    def pic(name, cap, alt):
        return f'<figure class=shot><a href="img/{name}.jpg"><img src="img/{name}.jpg" alt="{E(alt)}" loading=lazy></a><figcaption>{cap}</figcaption></figure>'

    src = f'{L.REPO}/blob/main/research/tools/editor'
    body = f'''{L.head('The encounter editor', 'Open any of the game&#x27;s 208 areas, see who fights there, and change it. It only reads your game files.', 'img/area.jpg',
                       '<nav class=jump aria-label="On this page"><a href="#run">Run it yourself</a><a href="#contribute">Contribute</a><a href="../pst_encounters/development.html">All development pages</a></nav>')}
<main>
<section><div class=split><div><h2>See where enemies spawn</h2>
<p>Each colour is a kind of spawn: once, every time you come back, while you're still there, or by a script. Point at a fight in the list and its
spawn points light up on the map.</p>
<p>The area list marks everything the mod has touched. In the Mausoleum, the Tenement, the Catacombs and Curst you can switch between the game's own
enemies and ours.</p></div>
{pic('spotlight', 'Pointing at the Dustman Guards in the Mortuary', 'The Mortuary darkened except for two guard spawn points')}</div></section>
<section><div class=split><div><h2>Look up any creature</h2>
<p>Click someone on the map for their stats, saves, resistances, items, spells and first line of dialogue. The Creatures tab has all 1,093 from the
game next to ours.</p></div>
{pic('stats', 'A Giant Skeleton and its four spawn points', 'Stats of a Giant Skeleton with its four spawn points ringed on the map')}</div></section>
<section><div class=split><div><h2>Place enemies</h2>
<p>Pick a creature and click the map. Red ground is blocked. It shows up once, the first time the party is there, and stands guard until it sees someone.</p>
<p>You get our creatures and about 200 enemies from the game. Placed copies are always hostile and fight with our scripts, and killing one doesn't count
for the original's quests.</p></div>
{pic('place', 'The star marks spellcasters', 'Placing a Hive Cutthroat near the Smoldering Corpse Bar')}</div></section>
<section><div class=split><div><h2>Change stats and spells</h2>
<p>You can edit our own creatures. The panel lists what you changed, and Revert shows what will go back before it does anything. The game's own enemies
can be placed, not edited.</p></div>
{pic('edit', 'Three changes to the Hedge Wizard', 'Editing the Hedge Wizard, with a list of what changed')}</div></section>
<section id=run><h2>Run it yourself</h2>
<p>You need Windows, <a href="https://www.python.org/downloads/">Python</a> 3.10 or newer and the Enhanced Edition, best without other mods.
<a href="https://github.com/b5635/pst-ee-forever">PST:EE Forever</a> has the sprite decoder, so clone both into the same folder. In PowerShell:</p>
<pre><code>git clone {L.REPO}
git clone https://github.com/b5635/pst-ee-forever
python -m pip install PySide6 numpy scipy zstandard pillow
$env:PSTEE_DIR = "C:\\GOG Games\\Planescape Torment - Enhanced Edition"
cd pst-encounters
.\\editor.bat</code></pre>
<p>Change <code>PSTEE_DIR</code> to where your game is.</p></section>
<section id=contribute><h2>Contribute</h2>
<ul><li>Make your change in the editor and send a pull request with <code>mod/editor_changes.json</code>. Say what you were going for.</li>
<li>No git? Open an <a href="{L.REPO}/issues">issue</a> with a screenshot.</li>
<li>Code fixes are welcome: <a href="{src}/editor.py">the window</a>, <a href="{src}/editor_data.py">the game data</a>, <a href="{src}/fights.py">the spawn scanner</a>.</li></ul>
<p>The Build mod button won't work on your PC yet, because it needs map files that aren't in the repo. We build the mod after merging.</p></section>
</main>'''
    L.frame('editor/index.html', 'The encounter editor', body, 'A desktop editor for Planescape: Torment EE areas: see where enemies spawn, place new ones '
            'and change their stats.', 'development', 'editor/img/area.jpg')


# ---------------------------------------------------------------- old addresses
MOVED = {'maps.html': 'maps', 'process.html': 'process', 'unused.html': 'unused'}


def forwards():
    """maps.html#ar9501 and the like still lead to the right place on the Development page."""
    for name, to in MOVED.items():
        new = f'development.html#{to}'
        doc = (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>Moved to Development</title>\n'
               f'<link rel="canonical" href="{L.URL}pst_encounters/development.html">\n'
               f'<script>location.replace("development.html"+(location.hash||"#{to}"))</script>\n'
               f'<meta http-equiv="refresh" content="0;url={new}"></head>\n<body><a href="{new}">This page moved to Development</a></body></html>\n')
        with open(os.path.join(L.DOCS, 'pst_encounters', name), 'w', encoding='utf-8', newline='\n') as f:
            f.write(doc)


    # the folder's own address (.../pst-encounters/pst_encounters/) leads to the main page
    with open(os.path.join(L.DOCS, 'pst_encounters', 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>Planescape Torment Encounters</title>\n'
                f'<link rel="canonical" href="{L.URL}">\n<meta http-equiv="refresh" content="0;url=../index.html"></head>\n'
                '<body><a href="../index.html">Planescape Torment Encounters</a></body></html>\n')


def build():
    home()
    development()
    editor()
    forwards()
    print('index, development, editor: ok')


if __name__ == '__main__':
    build()
