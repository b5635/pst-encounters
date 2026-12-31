"""The mod editor: a window to look at every area of the game, place enemies in them (this mod's or the game's own) and
change the combat stats and spells of the mod's creatures.

  editor.bat        (repo root) or: python -I research/tools/editor/editor.py

Needs PySide6. Reading the game and saving to mod/editor_changes.json is in editor_data.py.
"""
import html, os, sys, traceback
from PySide6.QtCore import QPointF, QRectF, QSize, Qt, QThread, QTimer, Signal
from PySide6.QtGui import (
    QBrush, QColor, QFont, QFontMetricsF, QImageReader, QPainter, QPainterPath, QPalette, QPen, QPixmap,
    QRadialGradient)
from PySide6.QtWidgets import (
    QApplication, QComboBox, QDoubleSpinBox, QFrame, QGraphicsItem, QGraphicsScene, QGraphicsView, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QListWidget, QListWidgetItem, QMainWindow, QMessageBox, QPushButton, QScrollArea,
    QSizePolicy, QSpinBox, QSplitter, QStackedWidget, QStyle, QStyledItemDelegate, QTabBar, QVBoxLayout, QWidget)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
D = None  # editor_data, loaded once the window is up: reading the game's scripts takes a few seconds

BG, PANEL, CARD, LINE = '#12100c', '#1b1813', '#26221a', '#3d3628'
TEXT, DIM, ACCENT, BAD = '#ece4d0', '#a0967c', '#dba643', '#ee7358'
RING = {'enemy': '#f0553f', 'turns': '#f09a3e', 'ally': '#62c374', 'neutral': '#9fb0c0', 'mine': '#ffd84f'}
SIDE = {'enemy': 'Hostile', 'turns': 'Can turn hostile', 'ally': 'Ally', 'neutral': 'Neutral', 'mine': 'Placed by you'}
# how a fight comes about: colour on the map and in the panel, short name for the legend
ZONE = {'maze': ('#f07ab0', 'Random spawn'), 'waves': ('#ff8638', 'Respawns while you are here'), 'visit': ('#ffc94d', 'Respawns on re-entry'),
        'stays': ('#f0553f', 'No respawn'), 'once': ('#b79aff', 'Spawns once'), 'script': ('#62b8ec', 'Scripted spawn')}
SERIF = "'Palatino Linotype', 'Book Antiqua', Georgia, serif"
STYLE = f'''
QWidget {{ color: {TEXT}; font-family: 'Segoe UI'; font-size: 10pt }}
QMainWindow, #side, #panel {{ background: {PANEL} }}
QScrollArea, QListWidget {{ background: transparent; border: 0; outline: 0 }}
#top {{ background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #2e281c, stop:1 {PANEL}); border-bottom: 1px solid #57482a }}
#brand {{ font-family: {SERIF}; font-size: 15pt; color: {ACCENT} }}
#title {{ font-family: {SERIF}; font-size: 16pt }}
#head {{ color: {ACCENT}; font-size: 9pt; font-weight: 600 }}
#card, #legend {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 9px }}
#legend {{ background: rgba(22, 19, 14, 225) }}
#fight {{ background: transparent; border: 1px solid transparent; border-radius: 7px }}
#fight:hover {{ background: #352e20; border-color: #6b572d }}
#tile {{ background: #1c1912; border-radius: 7px }}
#dim {{ color: {DIM} }}
QPushButton, QLineEdit, QComboBox {{ background: #2c271d; border: 1px solid {LINE}; border-radius: 7px; padding: 5px 11px }}
QPushButton:hover, QLineEdit:focus, QComboBox:hover, QComboBox:focus {{ border-color: {ACCENT} }}
QPushButton:pressed {{ background: #1f1b14 }}
QPushButton:disabled {{ color: #6d6655 }}
QPushButton:checked {{ background: #4a3a1a; border-color: {ACCENT}; color: #ffdf9a }}
QPushButton#main {{ background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #eebf62, stop:1 #c48c2b); color: #1b1508; border: 0; font-weight: 600; padding: 6px 16px }}
QPushButton#main:hover {{ background: #f5cb74 }}
QPushButton#main:disabled {{ background: #4b4029; color: #8b8068 }}
QPushButton#chip {{ border-radius: 12px; padding: 3px 6px; font-size: 9pt }}
QComboBox::drop-down {{ border: 0; width: 20px }}
QTabBar {{ background: transparent }}
QTabBar::tab {{ background: transparent; color: {DIM}; padding: 8px 12px; border-bottom: 2px solid {LINE} }}
QTabBar::tab:hover {{ color: {TEXT} }}
QTabBar::tab:selected {{ color: {ACCENT}; border-bottom: 2px solid {ACCENT} }}
QSplitter::handle {{ background: #0c0b08 }}
QScrollBar:vertical {{ background: transparent; width: 10px; margin: 0 }}
QScrollBar::handle:vertical {{ background: #4a412f; border-radius: 4px; min-height: 30px; margin: 1px }}
QScrollBar::handle:vertical:hover {{ background: #7a6738 }}
QScrollBar::add-line, QScrollBar::sub-line, QScrollBar::add-page, QScrollBar::sub-page {{ background: none; height: 0 }}
QToolTip {{ background: {CARD}; color: {TEXT}; border: 1px solid {ACCENT}; padding: 4px }}
'''
LABEL = dict(hp='HP', ac='AC', th='THAC0', att='Attacks/round', lvl='Level', st='Strength', dx='Dexterity', co='Constitution', xp='XP',
             save_death='Death', save_wands='Wands', save_poly='Polymorph', save_breath='Breath', save_spells='Spells',
             res_fire='Fire', res_cold='Cold', res_elec='Electricity', res_acid='Acid', res_magic='Magic', res_slash='Slashing',
             res_crush='Crushing', res_pierce='Piercing', res_missile='Missile')
SUB, BADGE, SUBCOLOR, CASTER = Qt.UserRole + 1, Qt.UserRole + 2, Qt.UserRole + 3, Qt.UserRole + 4
esc = html.escape


def pixmap(png):
    p = QPixmap()
    p.loadFromData(png)
    return p


def weapon_name(w):
    kind = {'IDAG': 'Piercing ', 'IMAC': 'Crushing ', 'ISWD': 'Slashing '}.get(w[:4])
    return kind + w[4:].lower() if kind else w


# ------------------------------------------------------------------ the map
class Actor(QGraphicsItem):
    """One creature: a ring on the ground and its sprite. The ring keeps a readable size when zoomed out."""
    k = 1.0

    def __init__(self, c, mine):
        super().__init__()
        self.c, self.mine, self.selected = c, mine, False
        s = c['sprite']
        self.pix = pixmap(s['png']) if s else None
        self.at = QPointF(-s['fx'], -s['fy']) if s else QPointF()
        self.setPos(c['x'], c['y'])
        self.setZValue(c['y'] + (0.5 if mine else 0))
        self.setToolTip(c['name'])

    def ring(self):
        return QRectF(-13 * self.k, -8 * self.k, 26 * self.k, 16 * self.k)

    def boundingRect(self):
        r = self.ring().adjusted(-6, -6, 24 * self.k, 6)
        return r.united(QRectF(self.at, self.pix.size())) if self.pix else r

    def shape(self):
        p = QPainterPath()
        p.addEllipse(self.ring())
        if self.pix:
            p.addRect(QRectF(self.at, self.pix.size()))
        p.setFillRule(Qt.WindingFill)
        return p

    def paint(self, g, *_):
        g.setRenderHint(QPainter.Antialiasing)
        colour = QColor(RING['mine' if self.mine else self.c['side']])
        if self.selected:
            g.setPen(QPen(Qt.white, 7 * self.k))
            g.drawEllipse(self.ring())
        g.setPen(QPen(colour, (3 if self.mine else 2) * self.k))
        g.setBrush(Qt.NoBrush if self.pix else QBrush(QColor(154, 167, 181, 136)))
        g.drawEllipse(self.ring())
        if self.c.get('back'):
            f = QFont('Segoe UI Symbol')
            f.setPixelSize(round(17 * self.k))
            f.setBold(True)
            g.setFont(f)
            g.setPen(QColor('#ffb347'))
            g.drawText(QPointF(11 * self.k, 9 * self.k), '↻')
        if self.pix:
            g.setOpacity(0.55 if self.c.get('maybe') else 1)
            g.drawPixmap(self.at, self.pix)


def spot(x, y):
    """The patch of ground drawn for one spawn point. Its size is for the eye only: the game files give a point."""
    p = QPainterPath()
    p.addEllipse(QPointF(x, y), 84, 56)
    return p


def zone_path(entries):
    """All spots of these entries. Those that touch become one zone."""
    out = QPainterPath()
    for e in entries:
        for q in e['at']:
            out = out.united(spot(*q))
    return out


class Zone(QGraphicsItem):
    """Ground where enemies turn up, in the colour of how they come."""
    def __init__(self, path, colour, tip):
        super().__init__()
        self.path, self.colour = path, QColor(colour)
        self.setZValue(-0.5)
        self.setToolTip(tip)

    def boundingRect(self):
        return self.path.boundingRect().adjusted(-8, -8, 8, 8)

    def shape(self):
        return self.path

    def paint(self, g, *_):
        g.setRenderHint(QPainter.Antialiasing)
        fill, glow = QColor(self.colour), QColor(self.colour)
        fill.setAlpha(46)
        glow.setAlpha(70)
        for width, colour, brush in ((6, glow, fill), (1.8, self.colour, Qt.NoBrush)):
            pen = QPen(colour, width)
            pen.setCosmetic(True)
            g.setPen(pen)
            g.setBrush(brush)
            g.drawPath(self.path)


class Pill(QGraphicsItem):
    """A label that keeps its size whatever the zoom."""
    def __init__(self, x, y, words, colour, tip='', shift=0):
        super().__init__()
        self.words, self.colour = words, QColor(colour)
        self.font = QFont('Segoe UI', 9, QFont.DemiBold)
        self.box = QFontMetricsF(self.font).boundingRect(words).adjusted(-8, -3, 8, 3)
        self.box.setWidth(max(self.box.width(), self.box.height()))
        self.box.moveCenter(QPointF(shift, 0))
        self.setFlag(QGraphicsItem.ItemIgnoresTransformations)
        self.setPos(x, y)
        self.setZValue(2e5)
        self.setToolTip(tip)

    def boundingRect(self):
        return self.box.adjusted(-2, -2, 2, 2)

    def paint(self, g, *_):
        g.setRenderHint(QPainter.Antialiasing)
        g.setPen(QPen(self.colour, 1.4))
        g.setBrush(QColor(20, 17, 12, 230))
        g.drawRoundedRect(self.box, self.box.height() / 2, self.box.height() / 2)
        g.setFont(self.font)
        g.setPen(self.colour.lighter(125))
        g.drawText(self.box, Qt.AlignCenter, self.words)


class Spotlight(QGraphicsItem):
    """Darkens the map around some spawn points; dashes join the spots the game picks from."""
    def __init__(self, area, entries, colour, shade=True):
        super().__init__()
        self.rect, self.entries, self.colour = QRectF(0, 0, area['w'], area['h']), entries, QColor(colour)
        self.holes, self.dark = QPainterPath(), None
        for e in entries:
            for q in e['at']:
                self.holes = self.holes.united(spot(*q))
        if shade:
            self.dark = QPainterPath()
            self.dark.addRect(self.rect)
            self.dark = self.dark.subtracted(self.holes)
        self.setZValue(3e5 if shade else 1e5)  # the dark goes over the labels too, plain rings go under them
        self.setAcceptedMouseButtons(Qt.NoButton)

    def boundingRect(self):
        return self.rect.adjusted(-100, -100, 100, 100)

    def shape(self):
        return QPainterPath()  # nothing to point at: tooltips and clicks go to what is under it

    def paint(self, g, *_):
        g.setRenderHint(QPainter.Antialiasing)
        if self.dark:
            g.fillPath(self.dark, QColor(0, 0, 0, 165))
        pen = QPen(self.colour, 3)
        pen.setCosmetic(True)
        g.setPen(pen)
        g.drawPath(self.holes)
        pen = QPen(QColor('#ffffff'), 1.6, Qt.DashLine)
        pen.setCosmetic(True)
        g.setPen(pen)
        for e in self.entries:
            for a, b in zip(e['at'], e['at'][1:]):
                g.drawLine(QPointF(*a), QPointF(*b))


class Picture(QGraphicsItem):
    """The area's picture, with smaller copies for zooming out: shrinking the big one straight to the screen looks grainy."""
    def __init__(self, pix):
        super().__init__()
        self.sizes = [pix]
        while self.sizes[-1].width() > 600:
            p = self.sizes[-1]
            self.sizes.append(p.scaled(p.width() // 2, p.height() // 2, Qt.IgnoreAspectRatio, Qt.SmoothTransformation))
        self.setZValue(-2)

    def boundingRect(self):
        return QRectF(self.sizes[0].rect())

    def paint(self, g, *_):
        zoom, n = g.worldTransform().m11() * g.device().devicePixelRatioF(), 0
        while n + 1 < len(self.sizes) and zoom <= 0.5 ** (n + 1):
            n += 1
        g.drawPixmap(self.boundingRect(), self.sizes[n], QRectF(self.sizes[n].rect()))


class MapView(QGraphicsView):
    """Drag to move, wheel to zoom. clicked: map position and the Actor there, or None."""
    clicked = Signal(QPointF, object)

    def __init__(self):
        super().__init__()
        self.setScene(QGraphicsScene(self))
        self.setBackgroundBrush(Qt.black)
        self.setFrameShape(QFrame.NoFrame)
        self.setRenderHint(QPainter.SmoothPixmapTransform)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setMinimumWidth(300)
        self.press = self.last = None
        self.dragged = False
        self.cursor_shape = Qt.OpenHandCursor
        self.viewport().setCursor(self.cursor_shape)

    def set_placing(self, on):
        self.cursor_shape = Qt.CrossCursor if on else Qt.OpenHandCursor
        self.viewport().setCursor(self.cursor_shape)

    def fit(self, w, h, drawn=None):
        """Show the drawn part of the map as large as it goes. A little may stick out at the edges: better than black bars."""
        self.setSceneRect(-w, -h, w * 3, h * 3)  # room to drag the edges to the middle
        r = QRectF(*(drawn or (0, 0, w, h)))
        across, down = self.viewport().width() / r.width(), self.viewport().height() / r.height()
        z = min(2, max(across, down), 1.15 * min(across, down))
        self.resetTransform()
        self.scale(z, z)
        self.centerOn(r.center())
        self.zoomed()

    def show_points(self, points):
        """Move to these points, near enough to see who stands there."""
        r = QRectF(*points[0], 1, 1)
        for q in points[1:]:
            r = r.united(QRectF(*q, 1, 1))
        r = r.adjusted(-350, -260, 350, 260)
        z = min(1.2, self.viewport().width() / r.width(), self.viewport().height() / r.height())
        self.resetTransform()
        self.scale(z, z)
        self.centerOn(r.center())
        self.zoomed()

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self.place_legend()

    def place_legend(self):
        if getattr(self, 'legend', None):
            self.legend.adjustSize()
            self.legend.move(12, self.height() - self.legend.height() - 12)

    def zoomed(self):
        for i in self.scene().items():
            if isinstance(i, Actor):
                i.prepareGeometryChange()
        Actor.k = max(1, 0.75 / self.transform().m11())
        self.viewport().update()

    def wheelEvent(self, e):
        old = self.transform().m11()
        z = max(0.1, min(4, old * 1.2 ** (e.angleDelta().y() / 120)))
        self.scale(z / old, z / old)
        self.zoomed()

    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton:
            self.press = self.last = e.position()
            self.dragged = False

    def mouseMoveEvent(self, e):
        if self.press is None:
            return super().mouseMoveEvent(e)
        if (e.position() - self.press).manhattanLength() > 5:
            self.dragged = True
            self.viewport().setCursor(Qt.ClosedHandCursor)
        if self.dragged:
            d = e.position() - self.last
            self.last = e.position()
            for bar, v in ((self.horizontalScrollBar(), d.x()), (self.verticalScrollBar(), d.y())):
                bar.setValue(bar.value() - round(v))

    def mouseReleaseEvent(self, e):
        if e.button() != Qt.LeftButton or self.press is None:
            return
        self.press = None
        self.viewport().setCursor(self.cursor_shape)
        if not self.dragged:
            at = e.position().toPoint()
            self.clicked.emit(self.mapToScene(at), next((i for i in self.items(at) if isinstance(i, Actor)), None))


# ------------------------------------------------------------------ small widgets
def draw_sprite(g, pix, box):
    """A sprite in a box on a soft pool of light, standing on its lower edge. Never blown up."""
    wide = box.width() * 0.48
    light = QRadialGradient(QPointF(0, 0), wide)
    light.setColorAt(0, QColor(219, 166, 67, 95))
    light.setColorAt(1, QColor(219, 166, 67, 0))
    g.save()
    g.translate(box.center().x(), box.bottom() - 8)
    g.scale(1, 0.3)
    g.setPen(Qt.NoPen)
    g.setBrush(QBrush(light))
    g.drawEllipse(QPointF(0, 0), wide, wide)
    g.restore()
    if pix and not pix.isNull():
        if pix.height() > box.height() or pix.width() > box.width():
            pix = pix.scaled(box.size().toSize(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        g.drawPixmap(QPointF(box.center().x() - pix.width() / 2, box.bottom() - pix.height()), pix)


PIX = {}


def list_pix(i):
    """The picture of a list row or tile. Rows of the game's own creatures only name theirs: there are over a thousand."""
    pix, res = i.data(Qt.UserRole + 10), i.data(Qt.UserRole + 11)
    if pix or not res:
        return pix
    if res not in PIX:
        s = D.sprite_info(res, 2)
        PIX[res] = pixmap(s['png']) if s else QPixmap()
    return PIX[res]


class Row(QStyledItemDelegate):
    """A list row: picture, name, a dim second line, a gold note on the right."""
    def sizeHint(self, o, i):
        return QSize(100, 54)

    def paint(self, g, o, i):
        g.save()
        g.setRenderHint(QPainter.Antialiasing)
        r, on = o.rect.adjusted(2, 2, -4, -2), bool(o.state & QStyle.State_Selected)
        if on or o.state & QStyle.State_MouseOver:
            g.setPen(QColor(ACCENT) if on else Qt.NoPen)
            g.setBrush(QColor('#3b301a' if on else '#282318'))
            g.drawRoundedRect(r, 7, 7)
        tint, pix = i.data(SUBCOLOR), list_pix(i)
        if tint:  # a stripe says there are fights
            g.setPen(Qt.NoPen)
            g.setBrush(QColor(tint))
            g.drawRoundedRect(QRectF(r.x() + 4, r.y() + 9, 3, r.height() - 18), 1.5, 1.5)
        r = r.adjusted(14, 5, -8, -5)
        if pix:
            draw_sprite(g, pix, QRectF(r.x() - 6, r.y(), 42, r.height()))
            r.setLeft(r.left() + 44)
        badge = i.data(BADGE)
        if badge:
            g.setPen(QColor(ACCENT))
            g.drawText(r, Qt.AlignRight | Qt.AlignVCenter, badge)
            r.setRight(r.right() - g.fontMetrics().horizontalAdvance(badge) - 6)
        fm, half = g.fontMetrics(), r.height() // 2
        g.setPen(QColor(TEXT))
        g.drawText(r.adjusted(0, 0, 0, -half), Qt.AlignLeft | Qt.AlignVCenter, fm.elidedText(i.data(Qt.DisplayRole), Qt.ElideRight, r.width()))
        g.setPen(QColor(tint or DIM))
        g.drawText(r.adjusted(0, half, 0, 0), Qt.AlignLeft | Qt.AlignVCenter, fm.elidedText(i.data(SUB) or '', Qt.ElideRight, r.width()))
        g.restore()


class Tile(QStyledItemDelegate):
    """A creature in the picker: its picture over its name and strength."""
    def sizeHint(self, o, i):
        w = self.parent().viewport().width() - 2
        return QSize(w // max(2, w // 150), 142)

    def paint(self, g, o, i):
        g.save()
        g.setRenderHint(QPainter.Antialiasing)
        r, on = QRectF(o.rect).adjusted(4, 4, -4, -4), bool(o.state & QStyle.State_Selected)
        g.setPen(QPen(QColor(ACCENT if on else '#7a6334' if o.state & QStyle.State_MouseOver else LINE), 2 if on else 1))
        g.setBrush(QColor('#3b301a' if on else CARD))
        g.drawRoundedRect(r, 9, 9)
        draw_sprite(g, list_pix(i), r.adjusted(8, 8, -8, -46))
        if i.data(CASTER):
            g.setPen(QColor('#b79aff'))
            g.drawText(r.adjusted(0, 5, -9, 0), Qt.AlignRight | Qt.AlignTop, '✦')
        fm, line = g.fontMetrics(), r.adjusted(8, 0, -8, 0)
        g.setPen(QColor(TEXT))
        g.drawText(QRectF(line.x(), r.bottom() - 43, line.width(), 19), Qt.AlignCenter, fm.elidedText(i.data(Qt.DisplayRole), Qt.ElideRight, int(line.width())))
        g.setPen(QColor(DIM))
        g.drawText(QRectF(line.x(), r.bottom() - 24, line.width(), 19), Qt.AlignCenter, i.data(SUB))
        g.restore()


def row_list():
    w = QListWidget()
    w.setItemDelegate(Row(w))
    w.setMouseTracking(True)
    w.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    w.setVerticalScrollMode(QListWidget.ScrollPerPixel)
    return w


def row(key, name, sub, badge='', sprite=None, subcolor=None, lazy=None):
    i = QListWidgetItem(name)
    i.setData(Qt.UserRole, key)
    i.setData(SUB, sub)
    i.setData(BADGE, badge)
    i.setData(SUBCOLOR, subcolor)
    i.setData(Qt.UserRole + 11, lazy)
    i.setToolTip(f'{name}\n{sub}')
    if sprite:
        i.setData(Qt.UserRole + 10, pixmap(sprite['png']))
    return i


class Spin(QSpinBox):
    """A number box the wheel does not change: it sits in a scrolling panel."""
    def __init__(self, lo, hi, v):
        super().__init__()
        self.setRange(min(lo, v), max(hi, v))
        self.setValue(v)

    def wheelEvent(self, e):
        e.ignore()


class SpinF(QDoubleSpinBox):
    """A half-step number box for attacks per round; the wheel does not change it."""
    def __init__(self, lo, hi, v):
        super().__init__()
        self.setDecimals(1)
        self.setSingleStep(0.5)
        self.setRange(min(lo, v), max(hi, v))
        self.setValue(v)

    def wheelEvent(self, e):
        e.ignore()


class Drop(QComboBox):
    """The style sheet takes the arrow away: draw it."""
    def paintEvent(self, e):
        super().paintEvent(e)
        g = QPainter(self)
        g.setRenderHint(QPainter.Antialiasing)
        g.setPen(QPen(QColor(ACCENT if self.isEnabled() else DIM), 1.8, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        x, y = self.width() - 14, self.height() / 2
        g.drawPolyline([QPointF(x - 4, y - 2), QPointF(x, y + 2), QPointF(x + 4, y - 2)])


class Combo(Drop):
    def __init__(self, items, current):
        super().__init__()
        for text, data in items:
            self.addItem(text, data)
        self.setCurrentIndex(max(0, self.findData(current)))
        self.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
        self.setMinimumContentsLength(6)

    def wheelEvent(self, e):
        e.ignore()


def text(markup, dim=False):
    w = QLabel(markup)
    w.setTextFormat(Qt.RichText)
    w.setWordWrap(True)
    if dim:
        w.setObjectName('dim')
    return w


def label(t, name):
    w = QLabel(t, objectName=name)
    w.setWordWrap(True)
    return w


def dim(t):
    return f'<span style="color:{DIM}">{esc(t)}</span>'


def card(title, *widgets, colour=None):
    """A box with a small heading."""
    w = QFrame(objectName='card')
    box = QVBoxLayout(w)
    box.setContentsMargins(12, 9, 12, 11)
    box.setSpacing(6)
    if title:
        head = label(title, 'head')
        if colour:
            head.setStyleSheet(f'color: {colour}')
        box.addWidget(head)
    for x in widgets:
        box.addWidget(x)
    return w


def dialogue_card(opening):
    """The first dialogue of a creature: (resref, text) or None."""
    if not opening:
        return None
    name, words = opening
    words = words.replace('\r\n', '\n').replace('\r', '\n')
    return card(f'First dialogue ({esc(name)})', text(esc(words).replace('\n', '<br>')))


def lines(items):
    """(name, icon) rows: the resource name is dimmed behind, an item the game has no picture for gets none."""
    w = QWidget()
    grid = QGridLayout(w)
    grid.setContentsMargins(0, 0, 0, 0)
    grid.setHorizontalSpacing(10)
    grid.setVerticalSpacing(4)
    grid.setColumnStretch(1, 1)
    pictures = any(png for _, png in items)
    for n, (t, png) in enumerate(items):
        name, _, code = t.partition(' (')
        code, _, times = code.partition(')')
        if name.startswith('RNDTRE'):
            name, code = 'Random treasure', name
        elif weapon_name(name) != name:
            name, code = weapon_name(name), name
        slot = QLabel(objectName='tile' if png else '')
        slot.setFixedSize(40 if pictures else 0, 40 if png else 0)
        slot.setAlignment(Qt.AlignCenter)
        if png:
            p = pixmap(png)
            slot.setPixmap(p if max(p.width(), p.height()) <= 36 else p.scaled(36, 36, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        grid.addWidget(slot, n, 0)
        grid.addWidget(text(f'{esc(name)}{esc(times.replace(" x", " ×"))}' + (f'<br><span style="color:{DIM};font-size:9pt">{esc(code)}</span>' if code else '')), n, 1)
    return w


def tiles(pairs, columns, big=False):
    """Numbers in boxes with their name underneath."""
    w = QWidget()
    grid = QGridLayout(w)
    grid.setContentsMargins(0, 0, 0, 0)
    grid.setSpacing(5)
    for n, (k, v) in enumerate(pairs):
        t = QFrame(objectName='tile')
        box = QVBoxLayout(t)
        box.setContentsMargins(2, 5, 2, 5)
        box.setSpacing(0)
        for words, css in ((str(v), f'font-size: {14 if big else 11}pt; font-weight: 600'), (k, f'color: {DIM}; font-size: 8pt')):
            x = QLabel(words)
            x.setAlignment(Qt.AlignCenter)
            x.setStyleSheet(css)
            box.addWidget(x)
        grid.addWidget(t, n // columns, n % columns)
        grid.setColumnStretch(n % columns, 1)
    return w


class Bars(QWidget):
    """Resistances: a bar to the right protects, a red one means extra damage."""
    def __init__(self, pairs):
        super().__init__()
        self.pairs = pairs
        self.setFixedHeight(22 * len(pairs))

    def paintEvent(self, _):
        g = QPainter(self)
        g.setRenderHint(QPainter.Antialiasing)
        for n, (k, v) in enumerate(self.pairs):
            y, left, right = n * 22, 66, self.width() - 50
            g.setPen(QColor(TEXT if v else DIM))
            g.drawText(QRectF(0, y, left, 22), Qt.AlignLeft | Qt.AlignVCenter, k)
            g.drawText(QRectF(right, y, 50, 22), Qt.AlignRight | Qt.AlignVCenter, f'{v}%')
            g.setPen(Qt.NoPen)
            g.setBrush(QColor('#17140e'))
            g.drawRoundedRect(QRectF(left, y + 8, right - left, 6), 3, 3)
            if v:
                g.setBrush(QColor('#7fc47f' if v >= 100 else ACCENT if v > 0 else BAD))
                g.drawRoundedRect(QRectF(left, y + 8, max(6, (right - left) * min(100, abs(v)) / 100), 6), 3, 3)


class Portrait(QWidget):
    def __init__(self, sprite, w=84, h=100):
        super().__init__()
        self.pix = pixmap(sprite['png']) if sprite else None
        self.setFixedSize(w, h)

    def paintEvent(self, _):
        g = QPainter(self)
        g.setRenderHint(QPainter.Antialiasing)
        draw_sprite(g, self.pix, QRectF(self.rect()).adjusted(2, 2, -2, -2))


def header(name, sprite, side, *more):
    """Who this is: picture, name, coloured tag, small print."""
    w = QFrame(objectName='card')
    w.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
    box = QHBoxLayout(w)
    box.setContentsMargins(8, 8, 12, 8)
    box.addWidget(Portrait(sprite))
    col = QVBoxLayout()
    col.setSpacing(3)
    col.addStretch()
    col.addWidget(label(name, 'title'))
    if side:
        c = RING[side]
        tag = QLabel(SIDE[side])
        tag.setStyleSheet(f'color: {c}; border: 1px solid {c}; border-radius: 9px; padding: 1px 9px; font-size: 9pt')
        tag.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Maximum)
        col.addWidget(tag)
    for t in more:
        col.addWidget(label(t, 'dim'))
    col.addStretch()
    box.addLayout(col, 1)
    return w


class FightRow(QFrame):
    """One line of "Fights here". Pointing at it lights up its spots on the map, a click opens its stats and goes there."""
    entered, left, chosen = Signal(), Signal(), Signal()

    def __init__(self, r, colour):
        super().__init__(objectName='fight')
        box = QHBoxLayout(self)
        box.setContentsMargins(4, 4, 8, 4)
        box.setSpacing(8)
        box.addWidget(Portrait(r['sprite'], 40, 48))
        note = [('Can turn hostile' if r['side'] == 'turns' else 'Hostile')] + [t[0].upper() + t[1:] for t in r['note']]
        tint = RING[r['side']]
        words = text(f'<b>{esc(r["name"])}</b><br><span style="color:{tint};font-size:9pt">{note[0]}</span>'
                     + ''.join(f'<br><span style="color:{DIM};font-size:9pt">{esc(t)}</span>' for t in note[1:]))
        words.setAttribute(Qt.WA_TransparentForMouseEvents)
        box.addWidget(words, 1)
        n = QLabel(f'×{r["n"]}' if r['n'] else '')
        n.setStyleSheet(f'color: {colour}; font-size: 13pt; font-weight: 600')
        box.addWidget(n)
        self.setCursor(Qt.PointingHandCursor)
        self.setToolTip('Click for its stats')

    def enterEvent(self, e):
        self.entered.emit()

    def leaveEvent(self, e):
        self.left.emit()

    def mouseReleaseEvent(self, e):
        self.chosen.emit()


class Picker(QWidget):
    """Choose an enemy to place: search, type tabs, fighters or casters, order."""
    chosen = Signal(str)

    def __init__(self):
        super().__init__(objectName='panel')
        self.all, self.kind = [], None
        self.search = QLineEdit(placeholderText='Search by name, group, area or code', clearButtonEnabled=True)
        self.origin = QTabBar()
        for t in ('All', 'From the game', 'Added by the mod'):
            self.origin.addTab(t)
        self.origin.setExpanding(True)
        self.kinds, self.chips = QGridLayout(), {}
        self.kinds.setSpacing(5)
        self.role, self.order = Drop(), Drop()
        for t in ('Fighters and casters', 'Fighters', 'Casters', 'Edited'):
            self.role.addItem(t)
        for t, k in (('Weakest first', lambda c: (c['now']['lvl'], c['name'])), ('Strongest first', lambda c: (-c['now']['lvl'], c['name'])),
                     ('By name', lambda c: c['name'])):
            self.order.addItem(t, k)
        self.tiles = QListWidget()
        self.tiles.setItemDelegate(Tile(self.tiles))
        self.tiles.setViewMode(QListWidget.IconMode)
        self.tiles.setMovement(QListWidget.Static)
        self.tiles.setResizeMode(QListWidget.Adjust)
        self.tiles.setMouseTracking(True)
        self.tiles.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.tiles.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.empty = label('No creature fits. Try another tab or search.', 'dim')
        filters = QHBoxLayout()
        filters.addWidget(self.role, 1)
        filters.addWidget(self.order, 1)
        box = QVBoxLayout(self)
        box.setContentsMargins(12, 10, 6, 6)
        box.setSpacing(8)
        box.addWidget(label('Pick one, then click the map.  ✦ casts spells', 'dim'))
        box.addWidget(self.origin)
        box.addWidget(self.search)
        box.addLayout(self.kinds)
        box.addLayout(filters)
        box.addWidget(self.empty)
        box.addWidget(self.tiles, 1)
        self.origin.currentChanged.connect(lambda _: self.set_kind(None))  # the other side may have none of this type
        self.search.textChanged.connect(lambda _: self.fill())
        self.role.currentIndexChanged.connect(lambda _: self.fill())
        self.order.currentIndexChanged.connect(lambda _: self.fill())
        self.tiles.itemClicked.connect(lambda i: self.chosen.emit(i.data(Qt.UserRole)))
        self.tiles.itemActivated.connect(lambda i: self.chosen.emit(i.data(Qt.UserRole)))

    def set_creatures(self, creatures):
        self.all = [dict(c, now={**c['base'], **c['changed']}) for c in creatures]
        if not self.chips:
            for n, k in enumerate([None, *(k for k in D.KINDS if any(c['kind'] == k for c in self.all))]):
                b = button(k or 'All', lambda k=k: self.set_kind(k))
                b.setObjectName('chip')
                b.setCheckable(True)
                b.setToolTip(f'{sum(k in (None, c["kind"]) for c in self.all)} creatures')
                self.chips[k] = b
                self.kinds.addWidget(b, n // 4, n % 4)
        self.set_kind(self.kind)

    def set_kind(self, k):
        self.kind = k
        for x, b in self.chips.items():
            b.setChecked(x == k)
        self.fill()

    def fill(self):
        words, role, at = self.search.text().lower().split(), self.role.currentIndex(), self.tiles.verticalScrollBar().value()
        now = self.tiles.currentItem() and self.tiles.currentItem().data(Qt.UserRole)
        self.tiles.clear()
        for c in sorted(self.all, key=self.order.currentData()):
            about = ' '.join([c['name'], c['res'], c['kind'], *c['groups']]).lower()
            if (self.origin.currentIndex() in (0, 1 if c.get('game') else 2) and self.kind in (None, c['kind']) and all(w in about for w in words) and (not role or (bool(c['changed']) if role == 3 else c['caster'] == (role == 2)))):
                i = row(c['res'], c['name'], f'Level {c["now"]["lvl"]} · {c["now"]["hp"]} HP', sprite=c['sprite'], lazy=c['res'])
                i.setData(CASTER, c['caster'])
                where = ', '.join(c['groups'][:6]) + (f' and {len(c["groups"]) - 6} more' if len(c['groups']) > 6 else '')
                i.setToolTip(f'{c["name"]} ({c["res"]})\n{c["kind"]}. ' + (f'In: {where}' if where else 'Not used by the game' if c.get('game') else 'In no group'))
                self.tiles.addItem(i)
                if c['res'] == now:
                    self.tiles.setCurrentItem(i)
        self.empty.setVisible(not self.tiles.count())
        self.tiles.doItemsLayout()
        self.tiles.verticalScrollBar().setValue(at)

    def mark(self, res):
        self.tiles.setCurrentItem(next((self.tiles.item(k) for k in range(self.tiles.count())
                                        if self.tiles.item(k).data(Qt.UserRole) == res), None))


def button(t, fn, main=False):
    b = QPushButton(t)
    if main:
        b.setObjectName('main')
    b.clicked.connect(lambda: fn())
    return b


def across(*widgets):
    w = QWidget()
    box = QHBoxLayout(w)
    box.setContentsMargins(0, 4, 0, 4)
    for x in widgets:
        box.addWidget(x)
    box.addStretch()
    return w


class Build(QThread):
    done = Signal(object)

    def run(self):
        try:
            self.done.emit(D.build())
        except Exception as e:
            self.done.emit(dict(built=False, steps=[dict(script='build', ok=False, text=f'{type(e).__name__}: {e}')]))


# ------------------------------------------------------------------ the window
class Editor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('PST encounters editor')
        self.resize(1600, 950)
        self.area = self.sel = self.placing = self.draft = self.builder = self.picture = self.light = None
        self.creatures, self.placed = [], []

        self.tabs = QTabBar()
        self.tabs.addTab('Areas')
        self.tabs.addTab('Creatures')
        self.tabs.setExpanding(True)
        self.search = QLineEdit(placeholderText='Search', clearButtonEnabled=True)
        self.which, self.where_kind, self.modded, self.source, self.kind = Drop(), Drop(), Drop(), Drop(), Drop()
        for t, k in (('Added by the mod', 'mod'), ('Edited', 'edited'), ('From the game', 'game'), ('Mod and game', 'all')):
            self.source.addItem(t, k)
        for t, k in (('All areas', None), ('Areas with fights', 'any'), ('Areas without fights', 'none'), ('Areas with respawns', 'back'), ('Edited areas', 'edited')):
            self.which.addItem(t, k)
        self.where_kind.addItem('All places', None)
        for t, k in (('Modded or not', None), ('Modded: all', 'mod'), ('Modded: enemies changed', 'enemies'), ('Modded: ambushes only', 'ambush'), ('Untouched by the mod', 'clean')):
            self.modded.addItem(t, k)
        self.modded.setToolTip('Enemies changed: a component replaces or adds somebody there, or you placed an enemy.\nAmbushes only: ambushes can start there, but everybody in the area is the game\'s own.\nEvery component counts, installed or not.')
        self.kind.addItem('All types', None)
        self.items = row_list()
        left = QWidget(objectName='side')
        box = QVBoxLayout(left)
        box.setContentsMargins(8, 8, 8, 8)
        for w in (self.tabs, self.search, self.where_kind, self.which, self.modded, self.source, self.kind, self.items):
            box.addWidget(w)

        self.view = MapView()
        self.only_enemies, self.zones, self.single, self.blocked, self.tomb, self.tenement, self.cat, self.warren, self.alley, self.curst = (
            QPushButton(t, checkable=True) for t in ('Enemies only', 'Spawn zones', 'One-time spawns', 'Blocked ground',
                                                    'Mausoleum component', 'Tenement component', 'Catacombs component',
                                                    'Trash Warrens component', 'Alley component', 'Curst component'))
        self.tomb.setChecked(True)
        self.tomb.setToolTip('On: the enemies you get with the optional Mausoleum component. Off: the ones the game has.')
        self.tomb.hide()
        self.tenement.setChecked(True)
        self.tenement.setToolTip('On: the Starved Dogs as the optional Tenement of Thugs component leaves them. Off: the ones the game has.')
        self.tenement.hide()
        self.cat.setChecked(True)
        self.cat.setToolTip('On: the catacombs as the optional Catacombs component leaves them. Off: the ones the game has.')
        self.cat.hide()
        self.warren.setChecked(True)
        self.warren.setToolTip('On: the Trash Warrens thugs as the optional Trash Warrens thugs component leaves them. Off: the ones the game has.')
        self.warren.hide()
        self.alley.setChecked(True)
        self.alley.setToolTip('On: the Alley of Dangerous Angles as the optional Alley component leaves it. Off: the ones the game has.')
        self.alley.hide()
        self.curst.setChecked(True)
        self.curst.setToolTip('On: Curst with its officers, captain and mages from the optional Curst component. Off: the guard posts the game has.')
        self.curst.hide()
        self.zones.setChecked(True)
        self.zones.setToolTip('Enemy spawn points. The game files give exact points, so the size of a zone means nothing.')
        self.single.setToolTip('Also circle enemies that never come back: "No respawn" and "Spawns once".')
        self.legend = QFrame(self.view, objectName='legend')
        self.legend_box = QVBoxLayout(self.legend)
        self.legend_box.setContentsMargins(12, 8, 14, 8)
        self.legend_text = text('')
        self.legend_text.setWordWrap(False)
        self.legend_box.addWidget(self.legend_text)
        self.legend.hide()
        self.view.legend = self.legend
        self.where = QLabel('Pick an area on the left')
        self.build_button = button('Build mod', self.build, main=True)
        self.message = QLabel()
        self.message.setWordWrap(True)
        self.message.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.message.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        bar = QWidget(objectName='top')
        bar.setAttribute(Qt.WA_StyledBackground)
        top = QHBoxLayout(bar)
        top.setContentsMargins(14, 8, 14, 8)
        top.setSpacing(8)
        top.addWidget(QLabel('Planescape Encounters', objectName='brand'))
        top.addSpacing(16)
        for w in (self.only_enemies, self.zones, self.single, self.blocked, self.tomb, self.tenement, self.cat, self.warren, self.alley, self.curst):
            top.addWidget(w)
        top.addSpacing(8)
        top.addWidget(self.where)
        top.addWidget(self.message, 1)
        top.addWidget(self.build_button)

        self.scroll = QScrollArea(widgetResizable=True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.picker = Picker()
        self.pages = QStackedWidget()
        self.pages.addWidget(self.scroll)
        self.pages.addWidget(self.picker)
        self.page_tabs = QTabBar()
        self.page_tabs.addTab('Fights here')
        self.page_tabs.addTab('Place an enemy')
        self.page_tabs.setExpanding(True)
        self.page_tabs.hide()
        self.right = QWidget(objectName='side')
        box = QVBoxLayout(self.right)
        box.setContentsMargins(0, 6, 0, 0)
        box.setSpacing(0)
        box.addWidget(self.page_tabs)
        box.addWidget(self.pages, 1)
        split = QSplitter()
        for w in (left, self.view, self.right):
            split.addWidget(w)
        split.setSizes([290, 890, 420])
        self.right.setMinimumWidth(360)
        split.setStretchFactor(1, 1)
        for k in range(3):
            split.setCollapsible(k, False)
        whole = QWidget()
        box = QVBoxLayout(whole)
        box.setContentsMargins(0, 0, 0, 0)
        box.setSpacing(0)
        box.addWidget(bar)
        box.addWidget(split, 1)
        self.setCentralWidget(whole)
        whole.setEnabled(False)

        self.tabs.currentChanged.connect(lambda _: self.fill_list())
        self.search.textChanged.connect(lambda _: self.fill_list())
        self.which.currentIndexChanged.connect(lambda _: self.fill_list())
        self.where_kind.currentIndexChanged.connect(lambda _: self.fill_list())
        self.modded.currentIndexChanged.connect(lambda _: self.fill_list())
        self.source.currentIndexChanged.connect(lambda _: self.fill_list())
        self.kind.currentIndexChanged.connect(lambda _: self.fill_list())
        self.page_tabs.tabBarClicked.connect(self.page_clicked)
        self.page_tabs.currentChanged.connect(self.page_changed)
        self.picker.chosen.connect(self.start_placing)
        self.items.itemClicked.connect(self.list_clicked)
        self.items.itemActivated.connect(self.list_clicked)  # Enter
        self.only_enemies.toggled.connect(lambda _: self.draw_map())
        self.zones.toggled.connect(lambda on: (self.single.setEnabled(on), self.draw_map()))
        self.single.toggled.connect(lambda _: self.draw_map())
        self.blocked.toggled.connect(lambda _: self.draw_map())
        self.tomb.toggled.connect(self.tomb_toggled)
        self.tenement.toggled.connect(self.tenement_toggled)
        self.cat.toggled.connect(self.cat_toggled)
        self.warren.toggled.connect(self.warren_toggled)
        self.alley.toggled.connect(self.alley_toggled)
        self.curst.toggled.connect(self.curst_toggled)
        self.view.clicked.connect(self.map_clicked)

    def start(self):
        """Load the game data. The window is already on screen."""
        global D
        self.say('Reading the game files...')
        QApplication.processEvents()
        try:
            import editor_data
            D = editor_data
            self.areas = D.area_list()
            self.spells = {n: s for n, s in D.modgen.spell_table().items() if n in D.modgen.SPELL_LIST}  # the ones to pick from
            for k, t in D.PLACES.items():
                self.where_kind.addItem(t, k)
            for k in D.KINDS:
                self.kind.addItem(k, k)
            self.refresh()
        except (Exception, SystemExit) as e:  # modgen stops with SystemExit on a bad changes file
            QMessageBox.critical(self, 'The editor cannot start', str(e) if isinstance(e, SystemExit) else traceback.format_exc())
            return QApplication.exit(1)
        self.centralWidget().setEnabled(True)
        self.say('')
        self.fill_list()
        self.show_panel()

    # -------------------------------------------------------------- helpers
    def say(self, t, bad=False):
        self.message.setText(t)
        self.message.setStyleSheet(f'color: {BAD if bad else DIM}')

    def attempt(self, fn, *a):
        """Run something that can refuse with a ValueError. True when it worked."""
        try:
            fn(*a)
            return True
        except ValueError as e:
            self.say(str(e), True)
            return False

    def refresh(self):
        self.creatures, self.placed = D.mod_creatures(), D.placed()
        self.picker.set_creatures([c for c in self.creatures if not (D.modgen.BASE_C[c['res']]['tomb'] or D.modgen.BASE_C[c['res']]['hive']
                                                                     or D.modgen.BASE_C[c['res']]['ten'] or D.modgen.BASE_C[c['res']]['dust']
                                                                     or D.modgen.BASE_C[c['res']]['coll'] or D.modgen.BASE_C[c['res']]['cat']
                                                                     or D.modgen.BASE_C[c['res']]['tw'] or D.modgen.BASE_C[c['res']]['under']
                                                                     or D.modgen.BASE_C[c['res']]['curst'] or D.modgen.BASE_C[c['res']]['wshm'] or D.modgen.BASE_C[c['res']]['wrmg']
                                                                     or D.modgen.BASE_C[c['res']]['baat'] or D.modgen.BASE_C[c['res']]['part'])] + D.game_enemies())

    def creature(self, res):
        return next(c for c in self.creatures if c['res'] == res)

    def dirty(self):
        return bool(self.draft) and self.draft['v'] != self.draft['was']

    def leave(self):
        """Stop editing a creature. False when the user wants to stay."""
        if self.dirty():
            name = self.creature(self.draft['res'])['name']
            b = QMessageBox.question(self, 'Unsaved changes', f'Save the changes to {name}?',
                                     QMessageBox.Save | QMessageBox.Discard | QMessageBox.Cancel)
            if b == QMessageBox.Cancel or b == QMessageBox.Save and not self.save_draft():
                return False
        self.draft = None
        return True

    def closeEvent(self, e):
        if self.builder:
            self.say('Wait for the build to finish.', True)
            e.ignore()
        elif self.leave():
            e.accept()
        else:
            e.ignore()

    def keyPressEvent(self, e):
        if e.key() == Qt.Key_Escape and self.placing:
            self.stop_placing()
        elif e.key() == Qt.Key_Delete and self.sel and not self.builder and not (self.placing and not self.placing['move']):
            if self.sel[1]:
                self.remove_placed(self.sel[0])
            else:
                self.say('Only enemies you placed can be removed.', True)
        else:
            super().keyPressEvent(e)

    # -------------------------------------------------------------- left: areas and creatures
    def fill_list(self):
        areas, words = self.tabs.currentIndex() == 0, self.search.text().lower()
        self.which.setVisible(areas)
        self.where_kind.setVisible(areas)
        self.modded.setVisible(areas)
        self.source.setVisible(not areas)
        self.kind.setVisible(not areas)
        at = self.items.verticalScrollBar().value() if getattr(self, 'listed', None) == areas else 0
        self.listed = areas
        self.items.clear()
        if areas:
            key, kind, mod = self.area and self.area['area'], self.which.currentData(), self.modded.currentData()
            for a in self.areas:
                f = a['fights']
                if words not in f'{a["area"]} {a["name"]}'.lower():
                    continue
                n = sum(p['area'] == a['area'] for p in self.placed)
                labels, state = D.mod_state(a['area'])
                has = f['any'] or n or state == 'enemies'  # two crypts are empty until the mod fills them
                if ((kind == 'any' and not has) or (kind == 'none' and has) or (kind == 'back' and not f['back'])
                        or (kind == 'edited' and not n)):
                    continue
                if (mod == 'mod' and not state) or (mod == 'clean' and state) or (mod in ('enemies', 'ambush') and state != mod):
                    continue
                if self.where_kind.currentData() not in (None, a['place']):
                    continue
                sub = [a['area']]
                if f['back']:
                    sub.append('↻ respawns')
                elif has:
                    sub.append('fights')
                sub += labels
                self.items.addItem(row(
                    a['area'], a['name'] or a['area'], '  ·  '.join(sub), f'{n} placed' if n else 'modded' if state == 'enemies' else 'ambushes' if state else '',
                    subcolor=ZONE['visit'][0] if f['back'] else RING['enemy'] if has else None))
        else:
            key = self.draft['res'] if self.draft else self.sel and self.sel[0]['cre']
            source, kind = self.source.currentData(), self.kind.currentData()
            for c in self.creatures if source != 'game' else []:
                if (words in ' '.join([c['name'], c['res'], *c['groups']]).lower() and kind in (None, c['kind'])
                        and (source != 'edited' or c['changed'])):
                    self.items.addItem(row(c['res'], c['name'], ', '.join(c['groups']) or c['res'],
                                           'edited' if c['changed'] else 'mod' if source == 'all' else '', c['sprite']))
            for c in D.game_creatures() if source in ('game', 'all') else []:
                if words in f'{c["name"]} {c["res"]}'.lower() and kind in (None, c['kind']):
                    self.items.addItem(row(c['res'], c['name'], f'{c["res"]} · {c["kind"]}', lazy=c['res']))
        self.items.doItemsLayout()  # or the scroll bar still has the old length
        self.items.verticalScrollBar().setValue(at)
        self.mark(key)

    def mark(self, key):
        self.items.setCurrentItem(next((self.items.item(k) for k in range(self.items.count())
                                        if self.items.item(k).data(Qt.UserRole) == key), None))

    def list_clicked(self, item):
        key = item.data(Qt.UserRole)
        if self.tabs.currentIndex() == 0:
            if not self.area or self.area['area'] != key or self.sel or self.draft:
                self.open_area(key)
        elif any(c['res'] == key for c in self.creatures):
            self.edit(key)
        else:
            self.show_stats(key)

    def show_stats(self, res, fight=None):
        """The stats of one of the game's creatures, picked from a list and not from the map."""
        if res in D.modgen.BASE_C:
            return self.edit(res)
        if not self.leave():
            return
        self.light_up()
        self.placing = None
        self.view.set_placing(False)
        points = [q for e in fight['points'] for q in e['at']] if fight else []
        self.sel = (dict(cre=res, side=fight['side'] if fight else None, points=points, notes=fight['note'] if fight else [],
                         maybe=False, variants=len(fight['cres']) if fight else 1), False)
        if points:
            self.view.show_points(points)
        self.draw_map()
        if self.tabs.currentIndex() == 1:
            self.fill_list()
        self.show_panel()

    # -------------------------------------------------------------- middle: the map
    def tomb_toggled(self, _):
        if self.area and self.area['area'] in D.modgen.TOMB:
            self.area = D.area(self.area['area'], self.tomb.isChecked(),
                               self.area['area'] in D.modgen.TENEMENT and self.tenement.isChecked(),
                               self.area['area'] in D.modgen.CAT_AREAS and self.cat.isChecked(),
                               self.area['area'] in D.modgen.TRASH_ARE and self.warren.isChecked(),
                               self.area['area'] in D.modgen.ALLEY_AREAS and self.alley.isChecked(),
                               self.area['area'] in D.modgen.CURST_AREAS and self.curst.isChecked())
            self.light_up()
            if self.sel and not self.sel[1]:
                self.sel = None  # it may not be there any more
            self.draw_map()
            self.show_panel()

    def tenement_toggled(self, _):
        if self.area and self.area['area'] in D.modgen.TENEMENT:
            self.area = D.area(self.area['area'], self.area['area'] in D.modgen.TOMB and self.tomb.isChecked(),
                               self.tenement.isChecked(),
                               self.area['area'] in D.modgen.CAT_AREAS and self.cat.isChecked(),
                               self.area['area'] in D.modgen.TRASH_ARE and self.warren.isChecked(),
                               self.area['area'] in D.modgen.ALLEY_AREAS and self.alley.isChecked(),
                               self.area['area'] in D.modgen.CURST_AREAS and self.curst.isChecked())
            self.light_up()
            if self.sel and not self.sel[1]:
                self.sel = None  # it may not be there any more
            self.draw_map()
            self.show_panel()

    def cat_toggled(self, _):
        if self.area and self.area['area'] in D.modgen.CAT_AREAS:
            self.area = D.area(self.area['area'], self.area['area'] in D.modgen.TOMB and self.tomb.isChecked(),
                               self.area['area'] in D.modgen.TENEMENT and self.tenement.isChecked(),
                               self.cat.isChecked(),
                               self.area['area'] in D.modgen.TRASH_ARE and self.warren.isChecked(),
                               self.area['area'] in D.modgen.ALLEY_AREAS and self.alley.isChecked(),
                               self.area['area'] in D.modgen.CURST_AREAS and self.curst.isChecked())
            self.light_up()
            if self.sel and not self.sel[1]:
                self.sel = None  # it may not be there any more
            self.draw_map()
            self.show_panel()

    def warren_toggled(self, _):
        if self.area and self.area['area'] in D.modgen.TRASH_ARE:
            self.area = D.area(self.area['area'], self.area['area'] in D.modgen.TOMB and self.tomb.isChecked(),
                               self.area['area'] in D.modgen.TENEMENT and self.tenement.isChecked(),
                               self.area['area'] in D.modgen.CAT_AREAS and self.cat.isChecked(),
                               self.warren.isChecked(),
                               self.area['area'] in D.modgen.ALLEY_AREAS and self.alley.isChecked(),
                               self.area['area'] in D.modgen.CURST_AREAS and self.curst.isChecked())
            self.light_up()
            if self.sel and not self.sel[1]:
                self.sel = None  # it may not be there any more
            self.draw_map()
            self.show_panel()

    def alley_toggled(self, _):
        if self.area and self.area['area'] in D.modgen.ALLEY_AREAS:
            self.area = D.area(self.area['area'], self.area['area'] in D.modgen.TOMB and self.tomb.isChecked(),
                               self.area['area'] in D.modgen.TENEMENT and self.tenement.isChecked(),
                               self.area['area'] in D.modgen.CAT_AREAS and self.cat.isChecked(),
                               self.area['area'] in D.modgen.TRASH_ARE and self.warren.isChecked(),
                               self.alley.isChecked(),
                               self.area['area'] in D.modgen.CURST_AREAS and self.curst.isChecked())
            self.light_up()
            if self.sel and not self.sel[1]:
                self.sel = None  # it may not be there any more
            self.draw_map()
            self.show_panel()

    def curst_toggled(self, _):
        if self.area and self.area['area'] in D.modgen.CURST_AREAS:
            self.area = D.area(self.area['area'], self.area['area'] in D.modgen.TOMB and self.tomb.isChecked(),
                               self.area['area'] in D.modgen.TENEMENT and self.tenement.isChecked(),
                               self.area['area'] in D.modgen.CAT_AREAS and self.cat.isChecked(),
                               self.area['area'] in D.modgen.TRASH_ARE and self.warren.isChecked(),
                               self.area['area'] in D.modgen.ALLEY_AREAS and self.alley.isChecked(),
                               self.curst.isChecked())
            self.light_up()
            if self.sel and not self.sel[1]:
                self.sel = None  # it may not be there any more
            self.draw_map()
            self.show_panel()

    def open_area(self, name):
        if not self.leave():
            return self.mark(self.area and self.area['area'])
        new = not self.area or self.area['area'] != name
        self.sel = self.placing = None
        self.view.set_placing(False)
        if new:
            self.say(f'Loading {name}...')
            QApplication.setOverrideCursor(Qt.WaitCursor)
            QApplication.processEvents()
            try:
                tomb = name in D.modgen.TOMB
                tenement = name in D.modgen.TENEMENT
                cat = name in D.modgen.CAT_AREAS
                warren = name in D.modgen.TRASH_ARE
                alley = name in D.modgen.ALLEY_AREAS
                curst = name in D.modgen.CURST_AREAS
                self.area = D.area(name, tomb and self.tomb.isChecked(), tenement and self.tenement.isChecked(),
                                   cat and self.cat.isChecked(), warren and self.warren.isChecked(),
                                   alley and self.alley.isChecked(), curst and self.curst.isChecked())
                self.tomb.setVisible(tomb)
                self.tenement.setVisible(tenement)
                self.cat.setVisible(cat)
                self.warren.setVisible(warren)
                self.alley.setVisible(alley)
                self.curst.setVisible(curst)
                picture = Picture(QPixmap(D.map_file(name)))
                if self.picture:
                    self.view.scene().removeItem(self.picture)
                self.picture = picture
            finally:
                QApplication.restoreOverrideCursor()
        self.say('')
        self.draw_map()
        if new:
            self.view.fit(self.area['w'], self.area['h'], self.area['drawn'])
        self.fill_list()
        self.show_panel()

    def draw_map(self):
        if not self.area:
            return
        a, scene, self.light = self.area, self.view.scene(), None
        if self.picture.scene():
            scene.removeItem(self.picture)  # kept: clear() would delete it
        scene.clear()
        scene.addItem(self.picture)
        if self.blocked.isChecked() or self.placing:
            scene.addPixmap(pixmap(D.walk_png(a['area']))).setZValue(-1)
        self.draw_zones()
        shown = [c for c in a['creatures'] if not self.only_enemies.isChecked() or c['side'] in ('enemy', 'turns')]
        mine = [p for p in self.placed if p['area'] == a['area']]
        for c, own in [(c, False) for c in shown] + [(p, True) for p in mine]:
            i = Actor(c, own)
            if self.sel and self.sel[1] == own and (c['id'] == self.sel[0]['id'] if own else c is self.sel[0]):
                i.selected = True
                i.setZValue(1e6)
            scene.addItem(i)
        if self.sel and not self.sel[1] and len(self.sel[0]['points']) > 1:
            c = self.sel[0]  # one creature with several points gets them joined; a whole group does not
            scene.addItem(Spotlight(a, [dict(at=c['points'])] if 'x' in c else [dict(at=[q]) for q in c['points']], '#ffffff', shade=False))
        withcomp = ((a['area'] in D.modgen.TOMB and self.tomb.isChecked())
                    or (a['area'] in D.modgen.TENEMENT and self.tenement.isChecked())
                    or (a['area'] in D.modgen.CAT_AREAS and self.cat.isChecked())
                    or (a['area'] in D.modgen.TRASH_ARE and self.warren.isChecked())
                    or (a['area'] in D.modgen.ALLEY_AREAS and self.alley.isChecked())
                    or (a['area'] in D.modgen.CURST_AREAS and self.curst.isChecked()))
        self.where.setText(f'Click the map to place: {D.creature_name(self.placing["cre"])}. Esc stops.' if self.placing else
                           f'{a["area"]}  ·  {len(shown)} {"with the component" if withcomp else "from the game"}  ·  {len(mine)} placed by you')

    def draw_zones(self):
        """Every spot where somebody who can fight turns up, one colour for each way they come."""
        scene, used, labels = self.view.scene(), [], []
        if self.zones.isChecked():
            for f in self.area['fights']:
                entries = [(e, r['name']) for r in f['rows'] for e in r['points']]
                if not entries or f['comes'] in ('stays', 'once') and not self.single.isChecked():
                    continue
                colour, name = ZONE[f['comes']]
                used.append((colour, name))
                for path in self.split_zone(zone_path([e for e, _ in entries])):
                    sure, maybe = {}, {}  # who stands here, and who may turn up here or at another spot
                    for e, who in entries:
                        if any(path.contains(QPointF(*q)) for q in e['at']):
                            d = sure if len(e['at']) == 1 else maybe
                            d[who] = d.get(who, 0) + e['n'] if d is sure else len(e['at'])
                    tip = '\n'.join([f['title'], *(f'{n} x {who}' for who, n in sure.items()),
                                     *(f'{who}: one of {n} spawn points' for who, n in maybe.items())])
                    scene.addItem(Zone(path, colour, tip))
                    b = path.boundingRect()
                    x, y = b.center().x(), b.bottom()
                    words = ('↻ ' if f['back'] else '') + '+'.join([str(sum(sure.values()))] * bool(sure) + ['?'] * bool(maybe))
                    pill = Pill(x, y, words, colour, tip, sum(w for a, c, w in labels if abs(a - x) < 90 and abs(c - y) < 70))
                    labels.append((x, y, pill.box.width() + 3))
                    scene.addItem(pill)
        self.legend.setVisible(bool(used))
        self.legend_text.setText('<b>Enemy spawns</b>' + ''.join(f'<br><span style="color:{c}">⬤</span>&nbsp; {n}' for c, n in used)
                                 + f'<br><span style="color:{DIM};font-size:9pt">↻ respawns &nbsp; ? one of several points</span>')
        self.view.place_legend()

    @staticmethod
    def split_zone(path):
        """The separate patches of a zone. A hole in a patch is filled."""
        out = []
        for poly in sorted(path.toSubpathPolygons(), key=lambda q: -q.boundingRect().width() * q.boundingRect().height()):
            if not any(p.contains(poly.first()) for p in out):
                p = QPainterPath()
                p.addPolygon(poly)
                p.closeSubpath()
                out.append(p)
        return out

    def light_up(self, entries=None, colour=None):
        """Show only these spawn points; nothing given = back to normal."""
        if not self.area:
            return
        if self.light:
            self.view.scene().removeItem(self.light)
        self.light = Spotlight(self.area, entries, colour) if entries else None
        if self.light:
            self.view.scene().addItem(self.light)

    def map_clicked(self, pos, actor):
        if not self.area:
            return
        if self.placing:
            return self.put(int(pos.x()), int(pos.y()))
        if not actor and self.draft:
            return  # a stray click does not close the creature being edited
        if not self.leave():
            return
        if actor and not actor.mine and actor.c['cre'] in D.modgen.BASE_C:
            return self.edit(actor.c['cre'])  # the Mausoleum's new undead
        self.sel = (actor.c, actor.mine) if actor else None
        self.draw_map()
        self.fill_list()
        self.show_panel()

    def start_placing(self, res, move=None):
        self.placing = dict(cre=res, move=move)
        self.picker.mark(res)
        self.view.set_placing(True)
        self.draw_map()

    def stop_placing(self):
        self.placing = None
        self.view.set_placing(False)
        self.picker.mark(None)
        self.draw_map()
        self.show_panel()

    def put(self, x, y):
        a, m = self.area, self.placing['move']
        if not (0 <= x < a['w'] and 0 <= y < a['h']):
            return
        if m:
            if self.change_placed(m, 'Moved.', x=x, y=y):
                self.stop_placing()
        elif self.attempt(D.place, dict(area=a['area'], cre=self.placing['cre'], x=x, y=y, dir=0)):
            self.refresh()
            self.say('Placed. Click again for another, Esc stops.')
            self.draw_map()
            self.fill_list()

    def change_placed(self, p, done, **new):
        if not self.attempt(D.place, {**{k: p[k] for k in ('id', 'area', 'cre', 'x', 'y', 'dir')}, **new}):
            return False
        self.refresh()
        self.sel = (next(q for q in self.placed if q['id'] == p['id']), True)
        self.say(done)
        self.draw_map()
        self.show_panel()
        return True

    def remove_placed(self, p):
        if self.attempt(D.unplace, p['id']):
            self.sel = self.placing = None
            self.view.set_placing(False)
            self.refresh()
            self.say('Removed.')
            self.draw_map()
            self.fill_list()
            self.show_panel()

    # -------------------------------------------------------------- right: the panel
    def set_panel(self, *widgets, keep=False):
        at = self.scroll.verticalScrollBar().value()
        w = QWidget(objectName='panel')
        box = QVBoxLayout(w)
        box.setContentsMargins(10, 10, 10, 10)
        box.setSpacing(9)
        for x in widgets:
            box.addWidget(x)
        box.addStretch()
        self.scroll.setWidget(w)
        self.pages.setCurrentIndex(0)
        if keep:
            QTimer.singleShot(0, lambda: self.scroll.verticalScrollBar().setValue(at))

    def page_clicked(self, n):
        """The tabs also lead back from a creature's stats."""
        if n >= 0 and (self.sel or self.draft) and self.leave():
            self.sel = None
            self.page_tabs.setCurrentIndex(n)
            self.draw_map()
            self.fill_list()
            self.show_panel()

    def page_changed(self, n):
        if n == 0 and self.placing:
            self.stop_placing()  # draws the panel too
        else:
            self.show_panel()

    def show_panel(self):
        self.page_tabs.setVisible(bool(self.area))
        # while a creature is shown neither tab is the open one
        away = bool(self.sel or self.draft)
        self.page_tabs.setStyleSheet(f'QTabBar::tab:selected {{ color: {DIM}; border-bottom: 2px solid {LINE} }}' if away else '')
        if self.draft:
            self.show_editor()
        elif self.sel and self.sel[1]:
            self.show_placed(self.sel[0])
        elif self.sel:
            self.show_game_creature(self.sel[0])
        elif self.area and self.page_tabs.currentIndex() == 1:
            self.pages.setCurrentIndex(1)
        elif self.area:
            self.show_area()
        else:
            self.set_panel(text('Pick an area to see who is in it, or a creature to change it.', dim=True))

    def show_placed(self, p):
        facing = Combo([(f, i) for i, f in enumerate(D.FACING)], p['dir'])
        facing.activated.connect(lambda _: self.change_placed(p, 'Saved.', dir=facing.currentData()))
        self.set_panel(
            header(p['name'], p['sprite'], 'mine', f'{p["cre"]} at {p["x"]}, {p["y"]}'),
            card('Position', across(QLabel('Facing'), facing, button('Move', lambda: self.start_placing(p['cre'], p)))),
            across(button('Show stats', lambda: self.show_stats(p['cre'])) if p['game'] else button('Edit stats', lambda: self.edit(p['cre'])),
                   button('Remove (Del)', lambda: self.remove_placed(p))),
            text('Appears once, the first time the party is in this area after the mod is installed. Stands guard until it sees someone.'
                 + (' Always hostile, and fights with the mod\'s AI. Killing it does not count for the original\'s quests.' if p['game'] else ''), dim=True))

    def show_game_creature(self, c):
        i = D.game_creature(c['cre'])
        resist = [(k, v) for k, v in i['resist'] if v]
        place = self.area and c['cre'] in D.fighters()
        points, side = c['points'], c['side'] or i['side']
        where = f' at {c["x"]}, {c["y"]}' if 'x' in c else f' at {points[0][0]}, {points[0][1]}' if len(points) == 1 else f' · {len(points)} spawn points' if points else ''
        cards = [header(i['name'], i['sprite'], side, ' · '.join(x for x in (i['race'], i['cls']) if x != 'No class'),
                        c['cre'] + where, *([f'One of {c["variants"]} variants here'] if c.get('variants', 1) > 1 else [])),
                 *([across(button(f'Place in {self.area["area"]}', lambda: self.place_from(c['cre'])))] if place else [])]
        opening = dialogue_card((D.game_dialogue(c.get('dialog')) if c.get('dialog') else None) or i.get('dialogue'))
        if opening is not None:
            cards.append(opening)
        cards += [card('Combat', tiles(i['stats'], 3, big=True)), card('Abilities', tiles(i['abilities'], 6)),
                  card('Saving throws (lower is better)', tiles(i['saves'], 5))]
        if resist:
            cards.append(card('Resistances', Bars(resist)))
        for title, key in (('Items', 'items'), ('Memorised spells', 'spells'), ('Scripts', 'scripts')):
            if i[key]:
                cards.append(card(title, lines(i[key]) if key != 'scripts' else text(esc(', '.join(i[key])))))
        notes = c['notes'] + (['Shown faded: it does not always appear.'] if c['maybe'] else [])
        if notes:
            cards.append(card('Spawn', text('<br>'.join(esc(n[0].upper() + n[1:]) for n in notes))))
        self.set_panel(*cards)

    def show_area(self):
        cards = []
        for f in self.area['fights']:
            colour, rows = ZONE[f['comes']][0], []
            for r in f['rows']:
                w = FightRow(r, colour)
                if r['points']:
                    w.entered.connect(lambda r=r, c=colour: self.light_up(r['points'], c))
                    w.left.connect(self.light_up)
                w.chosen.connect(lambda r=r: QTimer.singleShot(0, lambda: self.show_stats(r['cres'][0], r)))  # not while its own row is being clicked
                rows.append(w)
            cards.append(card(('↻  ' if f['back'] else '') + f['title'], *rows, colour=colour))
        if not cards:
            cards.append(card('Quiet here', text('No enemies in this area.', dim=True)))
        mine = [p for p in self.placed if p['area'] == self.area['area']]
        if mine:
            rows = []
            for p in mine:
                w = FightRow(dict(name=p['name'], side='enemy', note=[], n=1, points=[p], sprite=p['sprite']), RING['mine'])
                w.chosen.connect(lambda p=p: self.pick_placed(p))
                rows.append(w)
            cards.append(card('Placed by you', *rows, colour=RING['mine']))
        name = next(a['name'] for a in self.areas if a['area'] == self.area['area']) or self.area['area']
        self.set_panel(label(name, 'title'), *cards)

    def pick_placed(self, p):
        self.sel = (p, True)
        self.view.show_points([(p['x'], p['y'])])
        self.view.setFocus()  # for Del
        self.draw_map()
        QTimer.singleShot(0, self.show_panel)  # not while its own row is being clicked

    # -------------------------------------------------------------- right: a creature of this mod
    def edit(self, res):
        if self.draft and self.draft['res'] == res:
            return
        if not self.leave():
            return self.mark(self.draft['res'])
        self.placing = self.sel = None
        self.view.set_placing(False)
        self.load_draft(res)
        self.fill_list()
        self.draw_map()
        self.show_panel()

    def load_draft(self, res):
        c = self.creature(res)

        def values():
            sp = c['changed'].get('spells') or c['spells']
            return {**{k: v for k, v in c['changed'].items() if k != 'spells'},
                    'spells': [dict(n=int(n), use=u, t=t) for u in D.modgen.SPELL_USE for n, t in sp.get(u, {}).items()]}
        self.draft = dict(res=res, v=values(), was=values())

    def show_editor(self, keep=False):
        c, v, S = self.creature(self.draft['res']), self.draft['v'], D.modgen
        save = button('Save', self.save_draft, main=True)
        reset = button('Revert to original', self.reset_draft)
        edited = text('')
        edits = card('Edited (original → now)', edited)

        def acts():
            save.setEnabled(self.dirty())
            rows = self.delta()
            reset.setEnabled(bool(rows or c['changed']))
            edits.setVisible(bool(rows))
            edited.setText('<br>'.join(f'{esc(k)}: {dim(a)} → <b>{esc(b)}</b>' for k, a, b in rows))

        def number(k, lo, hi):
            base, name = c['base'][k], QLabel(LABEL[k])
            if k == 'att':
                spin = SpinF(0.5, 5, D.attacks_per_round(v.get(k, base)))
                spin.setToolTip(f'Normally {D.attacks_text(base)}')
            else:
                spin = Spin(lo, hi, v.get(k, base))
                spin.setToolTip(f'Normally {base}')

            def colour():
                name.setStyleSheet(f'color: {ACCENT}; font-weight: bold' if k in v else '')

            def changed(n):
                if k == 'att':
                    n = round(n * 2) / 2
                    if abs(n - spin.value()) > 1e-9:
                        spin.blockSignals(True)
                        spin.setValue(n)
                        spin.blockSignals(False)
                    n = D.attacks_raw(n)
                    if n is None:
                        return
                if n == base:
                    v.pop(k, None)
                else:
                    v[k] = n
                colour()
                acts()
            colour()
            spin.valueChanged.connect(changed)
            return name, spin

        def block(title, ranges):
            w = QWidget()
            grid = QGridLayout(w)
            grid.setContentsMargins(0, 0, 0, 0)
            for n, (k, (lo, hi)) in enumerate(ranges.items()):
                name, spin = number(k, lo, hi)
                grid.addWidget(name, n // 2, n % 2 * 2)
                grid.addWidget(spin, n // 2, n % 2 * 2 + 1)
            for col in (1, 3):
                grid.setColumnStretch(col, 1)
            return card(title, w)

        def spell(r):
            names = Combo([(f'{s["level"]}. {s["name"]} ({s["kind"]})', n) for n, s in sorted(self.spells.items())], r['n'])
            use, times = Combo([(u, u) for u in S.SPELL_USE], r['use']), Spin(1, 20, r['t'])
            use.setToolTip('Used for')
            times.setToolTip('How many times')

            def drop():
                v['spells'].remove(r)
                QTimer.singleShot(0, lambda: self.show_editor(keep=True))  # not while its own button is being clicked
            def picked(_):
                use.setCurrentIndex(use.findData(D.modgen.SPELL_LIST[names.currentData()][0]))  # what the list has it for
                r.update(n=names.currentData(), use=use.currentData())
                acts()
            names.activated.connect(picked)
            use.activated.connect(lambda _: (r.update(use=use.currentData()), acts()))
            times.valueChanged.connect(lambda n: (r.update(t=n), acts()))
            w = QWidget()
            line = QHBoxLayout(w)
            line.setContentsMargins(0, 0, 0, 0)
            x = button('×', drop)
            x.setToolTip('Remove spell')
            x.setFixedWidth(30)
            line.addWidget(names, 1)
            for y in (use, times, x):
                line.addWidget(y)
            use.setFixedWidth(80)
            times.setFixedWidth(62)
            return w

        def add():
            used = {r['n'] for r in v['spells']}
            n = next((n for n in sorted(self.spells) if n not in used), None)
            if n is None:
                return self.say('It has every spell on the list already.', True)
            v['spells'].append(dict(n=n, use=D.modgen.SPELL_LIST[n][0], t=1))
            QTimer.singleShot(0, lambda: self.show_editor(keep=True))

        if c['weapons']:
            pick = Combo([(weapon_name(w), w) for w in c['weapons']], v.get('wpn', c['base']['wpn']))
            pick.setMinimumContentsLength(16)

            def armed(_):
                if pick.currentData() == c['base']['wpn']:
                    v.pop('wpn', None)
                else:
                    v['wpn'] = pick.currentData()
                acts()
            pick.activated.connect(armed)
            weapon = across(pick)
        else:
            weapon = text('Fights with its own natural weapon.', dim=True)
        top = [save, reset]
        if self.area and not (S.BASE_C[self.draft['res']]['tomb'] or S.BASE_C[self.draft['res']]['hive']
                              or S.BASE_C[self.draft['res']]['ten'] or S.BASE_C[self.draft['res']]['dust']
                              or S.BASE_C[self.draft['res']]['coll'] or S.BASE_C[self.draft['res']]['cat']
                              or S.BASE_C[self.draft['res']]['tw']):
            top.append(button(f'Place in {self.area["area"]}', self.place_draft))
        extra = {k: r[1:] for k, r in S.EXTRA.items()}
        opening = dialogue_card(D.mod_dialogue(c['res']))
        self.set_panel(
            header(c['name'], c['sprite'], None, f'{c["res"]} · {c["kind"]}', 'In: ' + ', '.join(c['groups']) if c['groups'] else 'In no group'),
            across(*top), edits, text('Changed values are gold. Changes count everywhere this creature appears.', dim=True),
            *([opening] if opening is not None else []),
            block('Combat', S.STATS), card('Weapon', weapon),
            card('Spells', text('Attack: at the nearest enemy. Buff: on itself when the fight starts. Heal: on itself under half HP. '
                                'Ally: before the fight, on the fighter beside it. '
                                'The number is how many times.', dim=True), *[spell(r) for r in v['spells']], across(button('Add spell', add))),
            block('Saving throws (lower is better)', {k: r for k, r in extra.items() if k.startswith('save')}),
            block('Resistances (%)', {k: r for k, r in extra.items() if k.startswith('res')}), keep=keep)
        acts()

    def store(self, values, done):
        res = self.draft['res']
        if not self.attempt(D.set_creature, res, values):
            return False
        self.refresh()
        self.load_draft(res)
        self.fill_list()
        QTimer.singleShot(0, lambda: self.draft and self.show_editor(keep=True))
        self.say(done)
        return True

    def save_draft(self):
        v, spells = self.draft['v'], {u: {} for u in D.modgen.SPELL_USE}
        numbers = [r['n'] for r in v['spells']]
        twice = next((n for n in numbers if numbers.count(n) > 1), None)
        if twice:
            self.say(f'{self.spells[twice]["name"]} is listed twice.', True)
            return False
        for r in v['spells']:
            spells[r['use']][str(r['n'])] = r['t']
        return self.store({**v, 'spells': spells}, 'Saved. Press "Build mod" to put it in the mod.')

    def delta(self):
        """What the creature being edited has that the original does not: [(what, original, now)]."""
        c, v = self.creature(self.draft['res']), self.draft['v']

        def shown(k, x):
            return D.attacks_text(x) if k == 'att' else weapon_name(str(x)) if k == 'wpn' else str(x)

        out = [(LABEL.get(k, 'Weapon'), *(shown(k, x) for x in (c['base'][k], v[k])))
               for k in ('wpn', *LABEL) if k in v]
        was = {(int(n), u): t for u, sp in c['spells'].items() for n, t in sp.items()}
        now = {(r['n'], r['use']): r['t'] for r in v['spells']}
        for key in sorted({*was, *now}):
            a, b = was.get(key), now.get(key)
            if a != b:
                out.append((f'{self.spells[key[0]]["name"]} ({key[1]})', f'×{a}' if a else 'none', f'×{b}' if b else 'removed'))
        return out

    def confirm(self, title, words, action):
        box = QMessageBox(QMessageBox.Question, title, words, QMessageBox.Cancel, self)
        box.setTextFormat(Qt.RichText)
        yes = box.addButton(action, QMessageBox.AcceptRole)
        box.setDefaultButton(QMessageBox.Cancel)
        box.exec()
        return box.clickedButton() is yes

    def revert_text(self):
        return (f'<b>Revert {esc(self.creature(self.draft["res"])["name"])} to the original?</b><br><br><table cellpadding="3">'
                + f'<tr><td></td><td>{dim("Now")}</td><td></td><td>{dim("After")}</td></tr>'
                + ''.join(f'<tr><td>{esc(k)}</td><td>{esc(b)}</td><td>→</td><td><b>{esc(a)}</b></td></tr>' for k, a, b in self.delta()) + '</table>')

    def reset_draft(self):
        if self.confirm('Revert to original', self.revert_text(), 'Revert'):
            self.store({}, 'Reverted to the original.')

    def place_draft(self):
        self.place_from(self.draft['res'])

    def place_from(self, res):
        """From a creature's panel to the picker, ready to place it."""
        if self.leave():
            self.sel = None
            self.tabs.setCurrentIndex(0)
            self.page_tabs.setCurrentIndex(1)
            self.show_panel()
            self.start_placing(res)

    # -------------------------------------------------------------- build
    def build(self):
        if self.builder or not self.leave():
            return
        self.fill_list()
        self.build_button.setEnabled(False)
        self.right.setEnabled(False)  # nothing may change while modgen.py reads the changes
        self.items.setEnabled(False)
        self.view.setEnabled(False)
        self.say('Building...')
        self.builder = Build(self)
        self.builder.done.connect(self.built)
        self.builder.start()

    def built(self, j):
        self.builder.wait()
        self.builder = None
        for w in (self.build_button, self.right, self.items, self.view):
            w.setEnabled(True)
        ok = all(s['ok'] for s in j['steps'])
        self.say('Mod built, checks passed.' if ok else 'Mod built. check.py found problems, see the right side.' if j['built'] else
                 'The build failed, see the right side.', not ok)
        self.page_tabs.hide()
        self.set_panel(*[card(f'{s["script"]}: {"ok" if s["ok"] else "problems"}', text(esc(s['text']).replace('\n', '<br>')),
                              colour=RING['ally'] if s['ok'] else BAD) for s in j['steps']])


def crashed(kind, e, tb):
    """Under pythonw there is no console: show what broke and carry on."""
    t = ''.join(traceback.format_exception(kind, e, tb))
    if sys.stderr:
        sys.stderr.write(t)
    QMessageBox.critical(None, 'Something went wrong', t)


def application():
    app = QApplication.instance() or QApplication(sys.argv)
    app.setStyle('Fusion')
    p = QPalette()
    for role, c in ((QPalette.Window, PANEL), (QPalette.Base, '#2d291f'), (QPalette.Text, TEXT), (QPalette.WindowText, TEXT),
                    (QPalette.Button, '#2d291f'), (QPalette.ButtonText, TEXT), (QPalette.Highlight, ACCENT),
                    (QPalette.HighlightedText, '#1b1508'), (QPalette.PlaceholderText, DIM), (QPalette.ToolTipBase, PANEL),
                    (QPalette.ToolTipText, TEXT)):
        p.setColor(role, QColor(c))
    app.setPalette(p)
    app.setStyleSheet(STYLE)
    QImageReader.setAllocationLimit(0)  # the largest areas are over Qt's default limit
    return app


def main():
    app = application()
    sys.excepthook = crashed
    w = Editor()
    w.show()
    QTimer.singleShot(50, w.start)
    return app.exec()


if __name__ == '__main__':
    sys.exit(main())
