"""The editor's pictures for the website and the readme (docs/editor/img/), taken from the running window.

  python -I research/tools/editor/screenshots.py

Works on an empty changes file in a temporary folder, so the owner's own edits are neither shown nor touched.
"""
import os, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import editor as E
from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QMessageBox

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(E.sys.path[0]))), 'docs', 'editor', 'img')


def main():
    os.makedirs(OUT, exist_ok=True)
    app = E.application()
    w = E.Editor()
    w.show()
    w.start()
    D = E.D
    D.modgen.CHANGES = os.path.join(tempfile.mkdtemp(), 'editor_changes.json')
    w.refresh()

    def shot(name):
        QTest.qWait(150)
        w.grab().save(os.path.join(OUT, name + '.jpg'), 'JPG', 88)

    w.open_area('AR0109')
    shot('area')
    w.open_area('AR0201')
    rows = w.right.findChildren(E.FightRow)
    rows[0].entered.emit()
    shot('spotlight')
    rows[0].left.emit()
    w.show_stats('SKELG', next(r for f in w.area['fights'] for r in f['rows'] if 'SKELG' in r['cres']))
    shot('stats')
    w.open_area('AR0400')
    D.place(dict(area='AR0400', cre='XQCUT', x=2330, y=1850, dir=0))  # spots tested in research/tools/ingame/placed.lua
    D.place(dict(area='AR0400', cre='XQHEDG', x=1800, y=1850, dir=0))
    w.refresh()
    w.page_tabs.setCurrentIndex(1)
    w.start_placing('XQCUT')
    w.view.show_points([(1800, 1850), (2330, 1850)])
    shot('place')
    w.stop_placing()
    w.tabs.setCurrentIndex(1)
    w.edit('XQHEDG')
    w.draft['v'].update(hp=36, ac=6)
    w.draft['v']['spells'][0]['t'] = 3
    w.save_draft()
    shot('edit')
    box = QMessageBox(QMessageBox.Question, 'Revert to original', w.revert_text(), QMessageBox.Cancel, w)
    box.setTextFormat(Qt.RichText)
    box.addButton('Revert', QMessageBox.AcceptRole)
    box.show()
    QTest.qWait(150)
    box.grab().save(os.path.join(OUT, 'revert.jpg'), 'JPG', 92)
    box.close()
    w.source.setCurrentIndex(w.source.findData('game'))
    w.kind.setCurrentIndex(w.kind.findData('Fiends'))
    w.show_stats('FHJULL')
    shot('game')
    w.draft = None
    w.close()


if __name__ == '__main__':
    main()
