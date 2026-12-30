"""HTML pages about the Planescape Torment Encounters mod for the GitHub Pages site (docs/pst_encounters/).

  python -I pages.py

Pages: index (what the mod is), maps (the ambush maps in the mod, with every file made for them), unused (9B maps
we made and left out), process (how a map is made), ambushes (groups, creatures, stats, how an ambush starts), mausoleum
(tombpage.py), hive casters (hivepage.py), tenement of thugs (tenementpage.py), dustman casters (dustpage.py), collector
mages (collectorpage.py),
Trash Warrens and village thugs (warrenpage.py), catacombs (catacombpage.py), Alley of Dangerous Angles (alleypage.py).
Reads E:/pst-mapgen (art, mod_build, hd, pages/shots from pageshots.py) and modgen.py's roster; writes JPG/PNG
copies small enough to commit into docs/pst_encounters/img/.
"""
import html, json, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mapset, modgen  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(ROOT, 'docs', 'pst_encounters')
IMG = os.path.join(OUT, 'img')
W = 'E:/pst-mapgen'
SHOTS = f'{W}/pages/shots'
E = html.escape

CSS = '''body{background:#17171a;color:#e8e6e1;font:16px/1.55 "Segoe UI",system-ui,sans-serif;margin:0}
main{max-width:1180px;margin:0 auto;padding:24px 20px 60px}a{color:#d9a24a}
nav{background:#101012;border-bottom:1px solid #333;padding:10px 20px}nav a{margin-right:18px;text-decoration:none}
nav a.on{color:#fff;font-weight:600}h1{margin:.2em 0 .3em}h2{margin-top:2em;border-bottom:1px solid #333;padding-bottom:4px}
p,li{max-width:820px}img{max-width:100%;display:block;border-radius:3px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:14px}
.grid figure{margin:0}figcaption{font-size:14px;color:#aaa;margin-top:4px}
.map{border:1px solid #333;border-radius:6px;padding:16px;margin:26px 0;background:#1d1d21}
.map h3{margin:0 0 8px}.row{display:grid;grid-template-columns:2fr 1fr;gap:14px}
.small{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:10px}
table{border-collapse:collapse;margin:10px 0;font-size:15px}td,th{border:1px solid #3a3a40;padding:4px 9px;text-align:left}
th{background:#26262b}.tag{display:inline-block;background:#2c2c33;border-radius:3px;padding:0 6px;font-size:13px;margin-right:4px}
code{background:#26262b;padding:0 4px;border-radius:3px}.note{color:#aaa;font-size:14px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(440px,1fr));gap:10px}.cre{display:flex;gap:16px;align-items:flex-end;margin:0;padding:8px;background:#232328;border-radius:4px}
.cre img.spr{image-rendering:pixelated;width:auto;max-height:230px;flex:none}.cre h4{margin:0 0 4px}.stats{margin:2px 0}
.short{margin:18px 0}.short iframe{display:block;width:min(320px,100%);aspect-ratio:9/16;height:auto;border:0;border-radius:6px;background:#000}
@media(max-width:760px){.row,.small{grid-template-columns:1fr}}'''

PAGES = [('index.html', 'Planescape Torment Encounters'), ('maps.html', 'Maps in the mod'), ('unused.html', 'Maps we left out'),
         ('process.html', 'How a map is made'), ('ambushes.html', 'Ambushes'), ('mausoleum.html', 'The Mausoleum'),
         ('hive.html', 'Hive casters'), ('tenement.html', 'Tenement of Thugs'), ('dustmen.html', 'Dustman casters'),
         ('collectors.html', 'Collector mages'), ('trashwarrens.html', 'Trash Warrens and village thugs'),
         ('catacombs.html', 'Catacombs'), ('alley.html', 'Alley of Dangerous Angles'),
         ('undersigil.html', 'Undersigil')]


def page(name, title, body):
    nav = ''.join(f'<a href="{f}"{" class=on" if f == name else ""}>{E(t)}</a>' for f, t in PAGES)
    doc = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" '
           f'content="width=device-width,initial-scale=1"><title>{E(title)}</title><style>{CSS}</style></head>'
           f'<body><nav><a href="../index.html">PST encounters</a>{nav}</nav><main>{body}</main></body></html>\n')
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(doc)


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


def fig(path, cap, alt=None):
    if not path:
        return f'<figure><div class=note>(no picture yet: {E(cap)})</div></figure>'
    return f'<figure><a href="{path}"><img src="{path}" alt="{E(alt or cap)}" loading=lazy></a><figcaption>{cap}</figcaption></figure>'


def short(vid, title, note=None):
    """An embedded YouTube Short (vertical video) with a plain link under it."""
    return (f'<div class=short><iframe src="https://www.youtube.com/embed/{vid}" title="{E(title)}" loading=lazy '
            f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
            f'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'
            f'<p class=note><a href="https://www.youtube.com/shorts/{vid}">{E(note or "Watch on YouTube")}</a></p></div>')


KIND = {'south_open': 'open to the south', 'east_west': 'street running east to west',
        'west_south': 'street from the west, bending south', 'diagonal': 'diagonal street'}


def art_of(st, kind, s):
    return (f'{W}/final/{st}/{st}_{kind}_{s}_d.png' if st[0] == 'G' else f'{W}/final/{st}_{kind}_{s}_day.png')


# ---------------------------------------------------------------- index
def index_page(maps):
    body = f'''<h1>Planescape Torment Encounters</h1>
<p>A small mod for Planescape: Torment: Enhanced Edition. Walk between the street areas of Sigil and now and then
you get jumped, the way Baldur's Gate II does it: you hear "You have been waylaid by enemies and must defend yourself!",
the screen cuts to a short side street, and a gang, a cult or something worse comes at you. Win the fight and walk
off the map's edge to go back where you were.</p>
<p>There are {len(maps)} ambush maps and {len(modgen.G)} kinds of encounter. The maps were made with an image model
trained on Planescape's own Hive and Ward art. Every enemy uses spells and bodies the game already has; a few
monsters (yuan-ti, orogs, skeletons, elementals, animated armour) borrow their sprites from Baldur's Gate II and
Icewind Dale.</p>
<h2>Pages</h2>
<ul>
<li><a href="maps.html">Maps in the mod</a>: every ambush map, with its walkable area, height map, light map, a
night shot and the HD version.</li>
<li><a href="unused.html">Maps we left out</a>: the other maps the model made, and why they didn't make it.</li>
<li><a href="process.html">How a map is made</a>: from a block sketch to a playable area, step by step.</li>
<li><a href="ambushes.html">Ambushes</a>: who attacks you, their stats and spells, and how an ambush is
triggered.</li>
<li><a href="mausoleum.html">The Mausoleum</a>: the optional part with new undead in the Mausoleum, room by room,
before and after.</li>
<li><a href="hive.html">Hive casters</a>: the optional part where about one in three of the returning Hive Thugs
is a priest or a wizard.</li>
<li><a href="tenement.html">Tenement of Thugs</a>: the optional part where two Starved Dog Veterans become a level 5
mage and two empty rooms get groups of six weaker recruits.</li>
<li><a href="dustmen.html">Dustman casters</a>: the optional part where about one in three of the generic Dustmen in
the Mortuary and Hive is a priest or a wizard, and two Dustmen in the Mortuary yard are fixed casters.</li>
<li><a href="collectors.html">Collector mages</a>: the optional part where the generic Collectors in the Hive are
level 2 mages in the Collector's robe.</li>
<li><a href="trashwarrens.html">Trash Warrens and village thugs</a>: the optional part where six of the Trash Warrens'
thugs are a mage, a priest or a bariaur brute, and one in three Buried Village thug spawns is a Village Mage.</li>
<li><a href="catacombs.html">Catacombs</a>: the optional part with new skeletons and shadows in the Weeping Stone
Catacombs, and the Varg packs there sometimes fielding one instead.</li>
<li><a href="alley.html">Alley of Dangerous Angles</a>: the optional part where Krystall and Rotten William carry
one-use items, and one in four Razor Angels and Darkalley Shivs is a mage.</li>
<li><a href="undersigil.html">Undersigil</a>: the optional part that replaces the Undersigil's spawn tables with
level-gated encounters: the game's own worms and fiends, beetles, lizardmen with a shaman, orogs, salamanders,
minotaurs, mariliths, Demogorgon and a black-clad human band.</li>
</ul>
<h2>Installing</h2>
<p>It's a WeiDU mod (<code>setup-pst_encounters.exe</code>). You pick how often ambushes happen: rare (about 1 trip in
20), normal (1 in 10) or frequent (1 in 5). If you play with PST:EE Forever there are two optional HD downloads, one
for the maps and one for the ported monsters.</p>
<p class=note>Status: being tested in a sandbox copy of the game. Not released yet.</p>'''
    page('index.html', 'Planescape Torment Encounters', body)


# ---------------------------------------------------------------- maps
def maps_page(maps):
    parts = [f'''<h1>Maps in the mod</h1>
<p>These are the {len(maps)} ambush maps. Each one is a single screen-and-a-half of street (1280 by 960 pixels,
the size of a small Planescape area). Click any picture to see it full size.</p>
<p>What's shown for each map:</p>
<ul>
<li><b>The map</b> as the game draws it.</li>
<li><b>Walkable</b>: red is where the party and enemies can walk. Everything else (buildings, junk piles, walls) is
blocked. The game stores this as the search map. Most are worked out automatically from the art; the ones marked
hand-painted were painted by hand.</li>
<li><b>Height map</b> and <b>light map</b>: two small files every area needs. The height map is flat here (the
street is level). The light map tells the game how bright a creature standing on each spot should look, so they
get darker in the shade of a building.</li>
<li><b>Night</b>: we only make the day version. These areas use the same area flags as the Hive (outdoors), and
the game darkens outdoor areas at night by itself. In-game screenshots will be added once the capture script works
reliably.</li>
<li><b>HD</b>: a close-up of the normal map next to the 4x version for PST:EE Forever.</li>
</ul>''']
    for ar, st, kind, seed, art, prior in maps:
        meta = json.load(open(f'{W}/mod_build/{ar}/{ar}.json'))
        a = ar.lower()
        p_art = jpg(art, f'{a}.jpg', 1280, 82)
        p_walk = jpg(f'{W}/mod_build/check_{ar}.png', f'{a}_walk.jpg', 640, 78)
        p_ht = jpg(f'{W}/mod_build/{ar}/{ar}HT.BMP', f'{a}_ht.png', 320, nearest=True)
        p_lm = jpg(f'{W}/mod_build/{ar}/{ar}LM.BMP', f'{a}_lm.png', 320, nearest=True)
        p_day = jpg(f'{SHOTS}/day_{ar}.bmp', f'{a}_day.jpg', 960, 80)
        p_night = jpg(f'{SHOTS}/night_{ar}.bmp', f'{a}_night.jpg', 960, 80)
        p_hd = None
        hd = f'{W}/hd/{ar}-x4.png'
        if os.path.exists(hd):
            cx, cy = 480, 300
            x1 = Image.open(art).convert('RGB').crop((cx, cy, cx + 240, cy + 180)).resize((960, 720), Image.NEAREST)
            x4 = Image.open(hd).convert('RGB').crop((cx * 4, cy * 4, (cx + 240) * 4, (cy + 180) * 4))
            both = Image.new('RGB', (1920, 720))
            both.paste(x1, (0, 0)); both.paste(x4, (960, 0))
            both = both.resize((1280, 480), Image.LANCZOS)
            both.save(os.path.join(IMG, f'{a}_hd.jpg'), quality=82, optimize=True)
            p_hd = f'img/{a}_hd.jpg'
        exits = ', '.join({'N': 'north', 'S': 'south', 'W': 'west', 'E': 'east'}[e['side']] for e in meta['exits'])
        made = ('generated from a block layout' if st[0] == 'G' else 'kitbashed from Planescape pieces, then repainted')
        parts.append(f'''<div class=map id="{a}"><h3>{ar} <span class=tag>{E(KIND[kind])}</span>
<span class=tag>{st} {kind} {seed}</span></h3>
<p class=note>{made}. Exits: {exits}. The party arrives at {tuple(meta["start"])}; enemies appear on
{len(meta["spawns"])} spawn points spread over the street. Walkable cells: {meta["walk_cells"]}.</p>
<div class=row>{fig(p_art, 'The map')}{fig(p_walk, 'Walkable (red, hand-painted)' if meta.get('walk_source') == 'painted' else 'Walkable (red)')}</div>
<div class=small>{fig(p_ht, 'Height map')}{fig(p_lm, 'Light map')}{fig(p_hd, 'Normal (left) and HD x4 (right), same spot')}</div>
{f'<div class=small>{fig(p_day, "In the game, noon")}{fig(p_night, "In the game, midnight")}</div>' if p_day and p_night else ''}</div>''')
    page('maps.html', 'Maps in the mod', '\n'.join(parts))


# ---------------------------------------------------------------- unused
def unused_page(maps):
    used = {(m[1], m[2], m[3]) for m in maps}
    why = {('G9', 'east_west', 2): 'Owner left it out. The model copied the style reference picture here instead of '
                                   'drawing the street layout.',
           ('G9', 'diagonal', 2): 'Owner left it out.'}
    for m in mapset.maps(include_opted_out=True):
        if m[0] in mapset.OPT_OUT:
            why[m[1:4]] = f'Was {m[0]}. Owner took it out of the mod for now (2026-12-20).'
    items = []
    for st, seeds in ((mapset.G, (1, 2, 3)), (mapset.K, (1, 2, 3, 4))):
        for kind in mapset.KINDS:
            for s in seeds:
                if (st, kind, s) in used:
                    continue
                p = jpg(art_of(st, kind, s), f'unused_{st}_{kind}_{s}.jpg'.lower(), 640, 78)
                note = why.get((st, kind, s), 'Owner left the kitbashed maps out.' if st[0] == 'K' else '')
                items.append(fig(p, f'<b>{st} {kind} {s}</b> ({E(KIND[kind])}). {E(note)}'))
    old = []
    for name, cap in (('cmp_4b_9b_lora.jpg', 'First version (4B model, rows marked 4B) next to the 9B maps'),):
        p = jpg(f'{W}/{name}', 'old_4b_vs_9b.jpg', 1100, 78)
        old.append(fig(p, cap))
    body = f'''<h1>Maps we left out</h1>
<p>The model made more maps than the mod uses. These are the ones the owner didn't pick. There are two kinds:</p>
<ul><li><b>G</b> maps were drawn from a block layout (a sketch of where the street and the buildings go).</li>
<li><b>K</b> maps were kitbashed: we cut real Planescape buildings and props into a layout and had the model paint
over the result so it reads as one picture. They have a lot of open ground and look flatter.</li></ul>
<div class=grid>{''.join(items)}</div>
<h2>The first version</h2>
<p>The mod's first maps were made with a smaller model (FLUX.2 klein 4B). They were replaced by the 9B model's maps,
which are sharper and closer to the real Hive art.</p>
<div>{''.join(old)}</div>'''
    page('unused.html', 'Maps we left out', body)


# ---------------------------------------------------------------- process
def process_page():
    p_lay = jpg(f'{W}/in/lay_south_open_1.png', 'p_layout.jpg', 640, 80)
    p_ref = jpg(f'{W}/in/r_0401.png', 'p_ref.jpg', 640, 80)
    p_out = jpg(f'{W}/final/{mapset.G}/{mapset.G}_south_open_1_d.png', 'p_result.jpg', 640, 80)
    p_ds = jpg(f'{W}/dataset/AR0400_0_0.png', 'p_dataset.jpg', 480, 80)
    p_prog = jpg(f'{W}/samples9b_progress.jpg', 'p_training.jpg', 1100, 78)
    p_ew = jpg(f'{W}/ew_refcopy.jpg', 'p_refcopy.jpg', 900, 78)
    p_kb = jpg(f'{W}/final/K9_diagonal_1_kb.png', 'p_kitbash.jpg', 640, 80)
    p_kbd = jpg(f'{W}/final/K9_diagonal_1_day.png', 'p_kitbash_done.jpg', 640, 80)
    p_mask = jpg(f'{W}/in/lay_south_open_1_mask.png', 'p_mask.jpg', 640, 80)
    p_walk = jpg(f'{W}/mod_build/check_AR9501.png', 'p_walk.jpg', 640, 80)
    n_ds = len([f for f in os.listdir(f'{W}/dataset') if f.endswith('.png')])
    body = f'''<h1>How a map is made</h1>
<p>Short version: an image model draws the street, a script works out where you can walk, another script turns the
picture into the files the game reads, and an upscaler makes the HD copy. Nothing in a map is hand-painted. The only
hand work is picking the good ones and fixing the walkable area where the model put a building on the street.</p>

<h2>1. Teach the model what Sigil looks like</h2>
<p>The base model is FLUX.2 klein 9B (Black Forest Labs, non-commercial licence). Out of the box it draws generic
fantasy towns: tan dirt and half-timbered houses. So we trained a LoRA, a small add-on that pulls it towards one
style, on Planescape's own outdoor art: {n_ds} crops of 1024 pixels cut from the Hive, the Lower Ward, the
Clerk's Ward and Curst. Each crop has a one-line caption starting with the trigger word <code>pstsigil</code>.</p>
<p>Training ran for 2000 steps on one RTX 4060 Ti (16 GB). The full 9B model doesn't fit in 32 GB of RAM, so it was
first converted to 8-bit, and the text encoder was kept in system memory while the image model sat on the GPU. It
took about seven hours.</p>
<div class=grid>{fig(p_ds, 'One training crop (the Hive, AR0400)')}</div>
{fig(p_prog, 'Training samples at steps 500, 1000 and 1500: the spikes, ribs and domes come in as it trains')}

<h2>2. Sketch the layout</h2>
<p>Each map starts as a block sketch: flat grey boxes for buildings and a brown floor for the street. There are four
layouts (open to the south, east to west, west to south, diagonal), each with a few random variations. The sketch
decides where the street goes, so the exits end up where the game needs them.</p>
<div class=grid>{fig(p_lay, 'Block layout')}{fig(p_mask, 'The street part of it')}</div>

<h2>3. Paint it</h2>
<p>The model gets the sketch, one real Planescape picture for style, and a prompt that asks for the Hive: riveted
iron domes, blade spikes, plank heaps, no ordinary houses, smooth packed dirt. Each map takes about 36 seconds on
the 16 GB card.</p>
<div class=grid>{fig(p_lay, 'In: layout')}{fig(p_ref, 'In: style reference (a real Hive area)')}{fig(p_out, 'Out: the map (AR9501)')}</div>
<p>The 9B model sometimes copies the style picture instead of following the sketch. It happened on the east-west
layout every time with one reference, so that layout uses a different reference picture.</p>
{fig(p_ew, 'Top: the layout and the reference picture. Bottom left: the 9B copying the reference (note the cottage). Bottom right: the old 4B map. The fixed 9B version is AR9505 on the maps page.')}

<h2>3b. Or kitbash it</h2>
<p>The K maps start from real Planescape pieces: buildings and props cut from the game's areas and dropped onto a
layout. The model then repaints the whole thing at partial strength so the seams disappear. None of them made it into the mod.</p>
<div class=grid>{fig(p_kb, 'Kitbash')}{fig(p_kbd, 'After the repaint')}</div>

<h2>4. Work out where you can walk</h2>
<p>The game needs a search map: a grid of 16 by 12 pixel cells that says which spots are walkable. A script looks
at the colour and texture of the street in the sketch, then marks every cell nearby that looks like the same dirt.
Buildings, metal and junk look different and stay blocked. Where it gets it wrong, usually a flat roof that looks
like mud, we draw a blocker by hand.</p>
<div class=grid>{fig(p_walk, 'Red = walkable')}</div>

<h2>5. Build the area files</h2>
<p>A script turns each picture into a real Planescape area: the tiles (TIS and PVRZ texture pages), the tile layout
and wall shapes (WED), the area file with its exits and the party's arrival point (ARE), the search, height and
light maps, and a small overview picture for the map screen (MOS). Exits are trigger regions along the open edges.</p>

<h2>6. HD for PST:EE Forever</h2>
<p>The HD copy is made with the same recipe PST:EE Forever uses for the game's own areas: SeedVR2 7B at 4x, the map
cut into overlapping pieces and put back together. The work was shared over three PCs on the home network.</p>

<h2>7. Test it in the game</h2>
<p>Everything is installed into a sandbox copy of the game (never the real install) and driven by test scripts:
trigger an ambush, check the right group spawns, walk out of the exit.</p>'''
    page('process.html', 'How a map is made', body)


# ---------------------------------------------------------------- encounters
SPELLS = {1101: 'Blessing', 1102: 'Cure Light Wounds', 1103: 'Curse', 1106: 'Protection from Evil', 1201: 'Aid',
          1202: 'Cure Moderate Wounds', 1204: 'Spiritual Hammer', 1301: 'Call Lightning', 2101: 'Chromatic Orb', 2102: 'Armor',
          2103: 'Minor Embalming', 2107: 'Magic Missile', 2115: 'Blindness', 2121: 'Reign of Anger',
          2201: "Adder's Kiss", 2202: 'Black-Barbed Curse', 2203: 'Black-Barbed Shield', 2207: 'Ice Knife',
          2212: 'Swarm Curse', 2213: 'Horror', 2216: 'Blur', 2218: 'Infernal Orb', 2301: 'Ball Lightning', 2309: 'Vampiric Touch',
          2401: 'Blacksphere', 2402: 'Confusion', 2405: 'Force Missiles', 2408: 'Shroud of Shadows', 2502: 'Cone of Cold'}
# names from PST:EE's SPL files (spell_text.py, 2026-12-18; research/creatures/planescape/pst_spells.csv)
WPN = {'IDAG': 'dagger', 'IMAC': 'club', 'ISWD': 'blade', 'POLE': 'polearm'}

# Why each group fits Sigil's streets, keyed by modgen.G group id: (reason, source line). The labels follow the
# lore comments in modgen.G; "our idea" marks what the sources don't say outright.
WHY = {
    1: ("The Hive runs on knives. The game already fills its streets with Hive Thugs, and angry thugs keep showing "
        "back up in the Marketplace spawns. The Sigil sourcebook says Hive buildings carry chalk marks for "
        "hired muscle. A gang that jumps strangers is about the most ordinary thing that can happen there.",
        "PST AR0100/AR0300 thugs and INI respawns (research/planescape/areas/hive.md), VERIFIED; In the Cage printed "
        "p. 114, Scratch Wall marks, VERIFIED"),
    2: ("Collectors drag bodies to the Mortuary and the Dustmen pay them per corpse. You meet them in the Hive in "
        "the game. Someone who walks around with scars and looks half dead is easy money to them if they help him "
        "along. Hired thugs do the heavy lifting.",
        "In the Cage printed p. 13, Dustmen pay Collectors, VERIFIED; collector spawns in the Hive INIs, VERIFIED; "
        "the motive is our idea, INFERRED"),
    3: ("Sigil is full of low-rent spellcasters, and the game has its own townie wizards. This one doesn't bother "
        "much with hired help. He brings animated suits of armour, or a few elementals of one kind pulled through "
        "one of Sigil's doors to the planes. At higher levels a more seasoned adept shows up instead, sometimes "
        "with an apprentice. No book names him.",
        "PST townie wizard body 0xF05C (research/creatures/planescape/humanoid_kit.md), VERIFIED; armour and "
        "elemental sprites from the allowed list (research/creatures/allowed_creatures.md), VERIFIED; the group "
        "itself is our idea, INFERRED"),
    5: ("The Xaositects have their headquarters in the Hive, spread over squats and empty tenements. They're the "
        "faction of chaos. A street fight with them for no reason at all is just them being themselves. A chaos "
        "caster or a tiefling blade leads a mob of brawlers, Hive thugs who joined up and, later on, a big bruiser.",
        "In the Cage printed p. 100 and p. 113, Xaositects in the Hive, VERIFIED"),
    6: ("Sigil has cranium rats. The city pays a bounty for them. The wererats live along the Ditch. Both are "
        "already in Planescape: Torment, and Thesik the wererat lives in a Hive cellar. A pack of cranium rats led by a "
        "wererat brings nothing new into the game. Later on a wererat priest in its own colours may lead them. As in the "
        "game's own packs, one rat casts spells while the others keep back. They rush you when it dies or runs out.",
        "In the Cage printed p. 6 (cranium rats) and p. 50 (wererats of the Ditch), VERIFIED; PST CREs RAT, "
        "SPELRAT, WERERAT, THESIK and scripts 0108SRAT, 1500RATL, VERIFIED; the wererat priest is our idea, INFERRED"),
    8: ("The game already sends shadows after the party on the Lower Ward and Clerk's Ward streets. Running into "
        "them after dark in other streets is a small step. They only come at night.",
        "PST AR0500 and AR0600 Spawn_Shadows (research/planescape/areas/lower_ward.md, clerks_ward_and_mazes.md), "
        "VERIFIED"),
    9: ("Sigil has no sewers. Under the streets are catacombs and crypts, and the game's Catacombs and Dead "
        "Nations are full of ghouls, men and women both. Some climbing up at night to feed in the slums fits.",
        "In the Cage printed p. 7, catacombs under Sigil, VERIFIED; PST ghouls in AR1400-AR1700 "
        "(research/planescape/areas/catacombs_and_nations.md), VERIFIED; coming to the surface is our idea, INFERRED"),
    13: ("Sigil is a crossroads where anything is for sale, people included, and the Hive's Night Market sells "
         "what nobody else will. Yuan-ti are planar-travelling snake people, and their sprites run in the game. "
         "We put them with hired cutthroats as flesh traders grabbing people off the street. The books we have "
         "don't place yuan-ti in Sigil, so this group has the weakest lore of the lot.",
         "In the Cage printed p. 111, Night Market, VERIFIED; yuan-ti in Sigil, UNKNOWN; the group is our idea, "
         "INFERRED"),
    14: ("Tieflings are all over Planescape: Torment, from the Lower Ward to the Buried Village. A gang of them works "
         "the street like any other gang, with a sword-dancer or a hexer who throws Infernal Orbs in charge.",
         "PST CREs LWTIEFM, LWTIEFF, BVTIEFM, BVTIEFF, VERIFIED; the gang is our idea, INFERRED"),
    15: ("Not every death-obsessed caster in Sigil is a Dustman. This one raises skeletons of his own, from cheap "
         "bone workers up to armoured skeleton warriors and, later, a bone fiend. Sometimes a skeleton priest walks "
         "with him, an ordinary bone worker that learned a few prayers.",
         "PST bone workers DN_SKEL, VERIFIED; skeleton sprites from the allowed list, "
         "VERIFIED; the necromancer is our idea, INFERRED"),
    16: ("Someone has put a price on a scarred man's head, and Sigil has no shortage of people who'll collect. "
         "Sometimes it's just an orog band under its chieftain. Sometimes it's a mixed crew: a well-dressed mage or "
         "priest from the upper wards paying orogs, a thokola, a bariaur or a githzerai sellsword to do the "
         "dirty work.",
         "PST thokola THKGRD, bariaur BARIA and githzerai CRSDSTL, VERIFIED; orog sprites from the allowed list, "
         "VERIFIED; the bounty is our idea, INFERRED"),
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


def melee(res):
    """Weapon dice plus Strength damage (PST's STRMOD.2DA), when the weapon's 'add Strength bonus' flag is set."""
    c, d = modgen.C[res], pst()
    tpl = d['cre'].parse(d['g'], c['tpl'])
    strength = tpl['str'] if c['keep'] else c['st']
    wpn = c['wpn']
    if not c['keep'] and wpn is None:
        return None
    if c['keep']:
        eq = [x for x in modgen_row(c['tpl'], 'equipped').split(';') if x.startswith('Weapon1=')]
        if not eq:
            return None
        wpn = eq[0].split('=', 1)[1]
    e = d['itm'].parse_itm(d['g'], wpn)['ext_headers'][0]
    hit, dmg = d['strmod'].get(strength, (0, 0)) if e['flags'] & 1 else (0, 0)
    bonus = e['damage_bonus'] + dmg
    dice = f'{e["dice_thrown"]}d{e["dice_sides"]}' + (f'+{bonus}' if bonus > 0 else f'{bonus}' if bonus else '')
    return dice, e['damage_name'], strength, hit


_rows = {}


def modgen_row(tpl, col):
    if not _rows:
        import csv
        for r in csv.DictReader(open(os.path.join(ROOT, 'research', 'creatures', 'planescape', 'cre_full.csv'),
                                     encoding='utf-8')):
            _rows[r['cre']] = r
    return _rows[tpl][col]


def armour(res):
    c = modgen.C[res]
    anim = c['anim'] or pst()['cre'].parse(pst()['g'], c['tpl'])['animation_id']
    if anim < 0xF000:
        a = modgen.PORT_ARMOR.get(anim)  # BG2/IWD sprite: the mod adds its RESDATA section
        return ARMOUR.get(a) if a is not None else None
    import cresprites
    a = cresprites.resdata().get(anim & 0xFFF, {}).get('armor')
    return ARMOUR.get(int(a), a) if a is not None else None


def creature_card(res, label, info):
    """One creature: its sprite as the game draws it (own colours), then its stats."""
    c = modgen.C[res]
    src = os.path.join(W, 'pages', 'cre', res + '.png')
    img = ''
    if os.path.exists(src):
        im = Image.open(src)
        im.thumbnail((200, 230), Image.NEAREST)
        im.save(os.path.join(IMG, f'cre_{res.lower()}.png'), optimize=True)
        img = f'<img class=spr src="img/cre_{res.lower()}.png" alt="{E(c["name"])}">'
    wpn = c['wpn']
    weapon = 'natural weapons' if c['keep'] else ('unarmed' if wpn is None else WPN.get(wpn[:4], wpn[:4]))
    if c['keep'] and (c['dust'] or c['coll'] or c['alley']):
        # The Dustman and Collector cards keep the game's own weapon; the rats and ghouls above keep the same slot but
        # count as natural weapons. Read the real item's name so the card says "Jagged Knife", not "natural weapons".
        eq = [x for x in modgen_row(c['tpl'], 'equipped').split(';') if x.startswith('Weapon1=')]
        if eq:
            item = eq[0].split('=', 1)[1]
            weapon = pst()['itm'].parse_itm(pst()['g'], item).get('name_id') or WPN.get(item[:4], item)
    if (c['tomb'] or c['cat']) and not c['keep']:
        weapon = {'MC': 'mace', 'AX': 'axe', 'S0': 'sword'}.get(c['wanim'], 'dagger' if (c['wpn'] or '').startswith('IDAG') else 'claws' if c['hold'] or res in ('XQTFND', 'XQCSKF') else 'fists')
    m = melee(res)
    if m:
        dice, kind, strength, hit = m
        weapon += f' {dice} {kind}'
        if hit:
            weapon += f' ({hit:+d} to hit)'
    arm = armour(res)
    cast = modgen.CASTERS.get(res)
    spells = ''
    if cast:
        def listed(kind):
            levels = {}
            for x, n in cast[kind].items():
                levels.setdefault(x // 100 % 10, []).append(SPELLS.get(x, str(x)) + (f' x{n}' if n > 1 else ''))
            return '; '.join(f'Level {l}: ' + ', '.join(names) for l, names in sorted(levels.items()))
        spells = listed('attack')
        if cast['buff']:
            spells += f'. Opens with {listed("buff")}'
        if cast['heal']:
            spells += f', heals itself with {listed("heal")}'
    return f'''<div class=cre>{img}<div><h4>{E(c["name"])}{f' <span class=tag>{E(label)}</span>' if label else ''}</h4>
<p class=stats>Level {c["lvl"]} · HP {c["hp"]} · AC {c["ac"]} · THAC0 {c["th"]} · {c["att"]} attack{"s" if c["att"] > 1 else ""}
per round · {E(weapon)} · {c["xp"]} XP{f' · armour sound: {E(arm)}' if arm else ''}</p>
{f'<p class=stats>Spells: {E(spells)}</p>' if spells else ''}</div></div>'''


def force_cmd(code):
    return f"<pre>C:Eval('SetGlobal(\"XQ_FORCE\",\"GLOBAL\",{code})')</pre>"


def ambushes_page():
    sys.path.insert(0, HERE)
    import cresprites
    info = cresprites.main(os.path.join(W, 'pages', 'cre'))
    total = sum(g['w'] for g in modgen.G)
    rows = []

    def band(entry):
        lo, hi = entry[2], (entry[3] if len(entry) > 3 else 9)
        if lo <= 6 and hi >= 9:
            return ''
        if hi >= 9:
            return f'level {lo}+'
        return f'level {lo}-{hi}' if lo > 6 else f'up to level {hi}'

    for g in modgen.G:
        gate = g['gate']
        when = ('only at night' if gate == 'night' else f'party leader level {gate}+' if isinstance(gate, int)
                else 'any time')
        parts = []
        for f in g['flavours']:
            boss = ''.join(creature_card(e[0], band(e), info) for e in f['boss'])
            extra = [e for e in f['second'] if e[0] not in {b[0] for b in f['boss']}]
            boss += ''.join(creature_card(e[0], ('second boss, ' + band(e)).rstrip(', '), info) for e in extra)
            pool = ''.join(creature_card(e[0], band(e), info) for e in f['pool'])
            head = f'<h4>{E(f["name"].capitalize())}</h4>' if len(g['flavours']) > 1 else ''
            lead = f'<p><b>Led by one of:</b></p><div class=cards>{boss}</div>' if boss else ''
            if f['always']:
                lead += ('<p><b>Always with one of:</b></p><div class=cards>'
                         + ''.join(creature_card(e[0], ('casts spells, ' + band(e)).rstrip(', '), info) for e in f['always']) + '</div>')
            lo, hi = f['size']
            parts.append(f'''{head}{lead}<p><b>With {lo}{f"-{hi}" if hi > lo else ""} of these (more at higher
levels):</b></p><div class=cards>{pool}</div>''')
        reason, src = WHY.get(g['id'], ('', ''))
        why = (f'<p><b>Why they&rsquo;re here:</b> {E(reason)}</p><p class=note>Sources: {E(src)}</p>' if reason else '')
        code = g['id'] * 10
        test = f'<p>Test it (console):</p>{force_cmd(code)}'
        if len(g['flavours']) > 1:
            test += ''.join(f'<p>{E(f["name"].capitalize())} only:</p>{force_cmd(code + n)}'
                            for n, f in enumerate(g['flavours'], 1))
        rows.append(f'''<div class=map><h3>{E(g["name"])}</h3>
<p><span class=tag>chance {g["w"]}/{total}</span><span class=tag>{when}</span></p>
{why}{test}{''.join(parts)}</div>''')
    maps = len(mapset.maps())
    body = f'''<h1>Ambushes</h1>
<h2>How an ambush starts</h2>
<ol>
<li>Every time the party arrives in one of Sigil's street areas (the Hive, the Clerk's and Lower Wards, eight areas in
all), the game rolls the dice. Not on the first visit to an area, not when you come back to the area you just left,
and not while an ambush is already going.</li>
<li>The chance is set when you install: about 1 in 20 trips, 1 in 10 or 1 in 5.</li>
<li>If the roll hits and nobody is in combat, you hear the "waylaid" sound from Baldur's Gate II, the line "You have
been waylaid by enemies and must defend yourself!" pops up over your main character, and the game remembers where
everyone was standing.</li>
<li>The party is moved to one of the {maps} ambush maps, picked at random.</li>
<li>The map picks one encounter group by its weight (the "chance" below), then one of that group's prepared rolls
for the party leader's level. Some groups only show up at night or once the party leader is high enough level; if
you roll one of those too early, you get the Cutthroats instead. Enemies appear on the map's spawn points around the
street.</li>
<li>Walking into an exit while enemies are alive just shows "You can't slip away while they're still after you."
Once they're dead, the exit puts the party back exactly where it was.</li>
</ol>
<h2>Testing an encounter</h2>
<p>This needs v0.2 or later. Load a game, stand on any map outside a fight, open the console with Ctrl+Space and paste the line shown under the
group you want. You get one ambush by that group, at any hour and any level. If the console doesn't open, add
<code>SetPrivateProfileString('Program Options','Debug Mode','1')</code> to <code>Baldur.lua</code> in your game's
documents folder and restart.</p>
<p>To pick the map too, enter this first. The maps are 9501, 9502, 9503, 9505, 9506, 9507, 9509 and 9510.</p>
<pre>C:Eval('SetGlobal("XQ_FORCEMAP","GLOBAL",9501)')</pre>
<h2>The groups</h2>
<p>A group isn't a fixed list. Each one has a boss (sometimes two once the party is stronger) and a pool of
followers, and every ambush map has a few different rolls of each group baked in, so the same group won't look the
same every time. It still always looks like itself: a hedge wizard comes with armour or elementals, not both.
Each group lists who can show up, with the sprite the game draws for them. People use Planescape's own bodies, and
Planescape gives many of those bodies their colours per creature (hair, clothes, skin), so the pictures use each
creature's own colours. Bosses and casters get their own colours so you can pick them out. The yuan-ti, orogs,
skeletons and elementals use Baldur's Gate II sprites, the animated armour Icewind Dale's. AC and THAC0 are the usual
AD&amp;D numbers: lower is better. Melee damage includes the Strength bonus Planescape adds.
Casters only use spells Planescape already has.</p>
<p>{len(modgen.G)} groups. Most are Planescape's own kind of trouble: Hive knife gangs, Collectors, tieflings,
Xaositects, wererats, a necromancer and his skeletons. A few are bigger threats that only turn up later.</p>
<p>We picked groups that could plausibly be on a Hive street on any given night. Each one leans on
something that's already in the game (Hive Thugs, Collectors, tieflings, skeletons, shadows) or on the
<i>In the Cage</i> sourcebook's picture of Sigil. Every group below has a short note on why it belongs, plus where
that comes from. "Our idea" means the sources set it up but don't spell it out.</p>
{''.join(rows)}
<p class=note>Source: <code>research/tools/mapgen/modgen.py</code>, which writes the installer. Stats of the ported
monsters were scaled down from their BG2 versions to fit Planescape, where a Hive thug has 12 to 16 HP.</p>'''
    page('ambushes.html', 'Ambushes', body)


def main():
    os.makedirs(IMG, exist_ok=True)
    maps = mapset.maps()
    index_page(maps)
    maps_page(maps)
    unused_page(maps)
    process_page()
    ambushes_page()
    import tombpage
    tombpage.build()
    import hivepage
    hivepage.build()
    import tenementpage
    tenementpage.build()
    import dustpage
    dustpage.build()
    import collectorpage
    collectorpage.build()
    import warrenpage
    warrenpage.build()
    import catacombpage
    catacombpage.build()
    import alleypage
    alleypage.build()
    import underpage
    underpage.build()
    size = sum(os.path.getsize(os.path.join(IMG, f)) for f in os.listdir(IMG))
    print(OUT, len(os.listdir(IMG)), 'images', round(size / 2 ** 20, 1), 'MB')


if __name__ == '__main__':
    main()
