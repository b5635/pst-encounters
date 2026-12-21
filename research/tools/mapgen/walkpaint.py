"""Paint the walkable area of an ambush map by hand (owner, 2026-12-20: the generated walk maps are often wrong).

  walkpaint.bat                     (repo root) or: python -I research/tools/mapgen/walkpaint.py [AREA]
  python -I walkpaint.py --selftest open the window, paint and undo one stroke in memory, close; saves nothing

Brush: left mouse paints walkable, right mouse erases. Eraser: left mouse erases (right mouse paints).
Fill tool: left click fills walkable, right click fills blocked.
Keys: B brush, E eraser, F fill, [ ] brush size, H red overlay on/off, G grid, A AI original as a yellow outline,
Ctrl+Z undo, Ctrl+Y redo, Ctrl+S save.

Saving writes walk_painted/<AREA>.png only (walkpaint_core.py says what each file is); the AI-generated walk map and
the mod's files are never touched. Then press "Apply this map" (or run walkpaint_apply.bat <AREA>) to rebuild the
area, the mod copy and the maps page with the painting; "Apply all maps" rebuilds every map in the mod. To go back to the AI version, press "Delete my painting" (it moves the file to
walk_painted/_trash/) and run walkpaint_apply.bat again.
"""
import os, queue, subprocess, sys, tempfile, threading
import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
from PIL import Image, ImageTk
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import walkpaint_core as core  # noqa: E402

CW, CH = core.CW, core.CH
ZOOMS = [0.5, 0.75, 1.0, 1.5, 2.0]
TINT = np.array([140, 0, 0], np.float32)  # walkcells.overlay: pixel * 0.55 + (140, 0, 0) * 0.45
YELLOW = np.array([255, 220, 0], np.uint8)


class App:
    def __init__(self, root, folder=core.PAINTED, start=None):
        self.root, self.folder = root, folder
        # maps opted out of the mod (mapset.OPT_OUT) are hidden until they are put back (owner, 2026-12-20)
        self.areas = [a for a in core.areas() if not core.opted_out(a)]
        if not self.areas:
            messagebox.showerror('Walk paint', f'No maps found in {core.MOD_AREAS}')
            root.destroy()
            return
        self.doc = None
        self.zoom = 1.0
        self.tool = tk.StringVar(value='brush')
        self.size = tk.IntVar(value=3)
        self.show_overlay = tk.BooleanVar(value=True)
        self.show_grid = tk.BooleanVar(value=False)
        self.show_ai = tk.BooleanVar(value=False)
        self.status = tk.StringVar()
        self.mouse = ''
        self._last = None
        self._value = True
        self._pending = False
        self._photo = None
        self._build_ui()
        self.open_area(start if start in self.areas else self.areas[0])

    # ------------------------------------------------------------ window
    def _build_ui(self):
        r = self.root
        r.title('Walk paint')
        r.geometry('1500x1000')
        top = ttk.Frame(r, padding=4)
        top.pack(side='top', fill='x')
        ttk.Label(top, text='Map:').pack(side='left')
        self.pick = ttk.Combobox(top, values=self.areas, state='readonly', width=10)
        self.pick.pack(side='left', padx=4)
        self.pick.bind('<<ComboboxSelected>>', self._on_pick)
        self.kind_label = ttk.Label(top, text='')
        self.kind_label.pack(side='left', padx=8)
        ttk.Label(top, text='Zoom:').pack(side='left', padx=(20, 2))
        for z in ZOOMS:
            ttk.Button(top, text=f'{int(z * 100)}%', width=5, command=lambda z=z: self.set_zoom(z)).pack(side='left')

        side = ttk.Frame(r, padding=8)
        side.pack(side='right', fill='y')
        ttk.Label(side, text='Tool').pack(anchor='w')
        ttk.Radiobutton(side, text='Brush (B)', variable=self.tool, value='brush').pack(anchor='w')
        ttk.Radiobutton(side, text='Eraser (E)', variable=self.tool, value='eraser').pack(anchor='w')
        ttk.Radiobutton(side, text='Fill (F)', variable=self.tool, value='fill').pack(anchor='w')
        ttk.Label(side, text='Brush and fill: left = walkable,\nright = blocked. Eraser: left erases.',
                  foreground='#666').pack(anchor='w', pady=(0, 8))
        ttk.Label(side, text='Brush size (cells, [ ])').pack(anchor='w')
        tk.Scale(side, from_=1, to=15, orient='horizontal', variable=self.size, length=180).pack(anchor='w')
        ttk.Separator(side).pack(fill='x', pady=8)
        ttk.Checkbutton(side, text='Red overlay (H)', variable=self.show_overlay, command=self.redraw).pack(anchor='w')
        ttk.Checkbutton(side, text='Cell grid (G)', variable=self.show_grid, command=self.redraw).pack(anchor='w')
        ttk.Checkbutton(side, text='AI original outline (A)', variable=self.show_ai,
                        command=self.redraw).pack(anchor='w')
        ttk.Separator(side).pack(fill='x', pady=8)
        ttk.Button(side, text='Undo (Ctrl+Z)', command=self.undo).pack(fill='x', pady=1)
        ttk.Button(side, text='Redo (Ctrl+Y)', command=self.redo).pack(fill='x', pady=1)
        ttk.Button(side, text='Save (Ctrl+S)', command=self.save).pack(fill='x', pady=(10, 1))
        self.btn_ai = ttk.Button(side, text='Start from AI original', command=self.start_from_ai)
        self.btn_ai.pack(fill='x', pady=1)
        ttk.Button(side, text='Delete my painting\n(go back to AI)', command=self.delete_painting).pack(fill='x', pady=1)
        ttk.Separator(side).pack(fill='x', pady=8)
        self.btn_apply = ttk.Button(side, text='Apply this map to the mod', command=lambda: self.apply(False))
        self.btn_apply.pack(fill='x', pady=1)
        self.btn_apply_all = ttk.Button(side, text='Apply all maps to the mod', command=lambda: self.apply(True))
        self.btn_apply_all.pack(fill='x', pady=1)
        ttk.Label(side, text='Exit edges are drawn in blue.', foreground='#666', wraplength=180).pack(anchor='w',
                                                                                                    pady=(14, 0))

        ttk.Label(r, textvariable=self.status, relief='sunken', anchor='w', padding=3).pack(side='bottom', fill='x')
        mid = ttk.Frame(r)
        mid.pack(side='left', fill='both', expand=True)
        self.canvas = tk.Canvas(mid, background='#202020', highlightthickness=0, cursor='crosshair')
        xs = ttk.Scrollbar(mid, orient='horizontal', command=self.canvas.xview)
        ys = ttk.Scrollbar(mid, orient='vertical', command=self.canvas.yview)
        self.canvas.configure(xscrollcommand=xs.set, yscrollcommand=ys.set)
        xs.pack(side='bottom', fill='x')
        ys.pack(side='right', fill='y')
        self.canvas.pack(side='left', fill='both', expand=True)
        self.img_item = self.canvas.create_image(0, 0, anchor='nw')

        c = self.canvas
        for b, val in ((1, True), (3, False)):
            c.bind(f'<ButtonPress-{b}>', lambda e, v=val: self._press(e, v))
            c.bind(f'<B{b}-Motion>', lambda e, v=val: self._drag(e, v))
            c.bind(f'<ButtonRelease-{b}>', self._release)
        c.bind('<Motion>', self._motion)
        c.bind('<Leave>', lambda e: c.delete('brush'))
        c.bind('<MouseWheel>', lambda e: c.yview_scroll(-1 if e.delta > 0 else 1, 'units'))
        c.bind('<Shift-MouseWheel>', lambda e: c.xview_scroll(-1 if e.delta > 0 else 1, 'units'))
        keys = {'<Control-z>': self.undo, '<Control-Z>': self.undo, '<Control-y>': self.redo,
                '<Control-Y>': self.redo, '<Control-s>': self.save, '<Control-S>': self.save,
                'b': lambda: self.tool.set('brush'), 'e': lambda: self.tool.set('eraser'),
                'f': lambda: self.tool.set('fill'),
                'h': lambda: self._toggle(self.show_overlay), 'g': lambda: self._toggle(self.show_grid),
                'a': lambda: self._toggle(self.show_ai),
                '<bracketleft>': lambda: self.size.set(max(1, self.size.get() - 1)),
                '<bracketright>': lambda: self.size.set(min(15, self.size.get() + 1))}
        for k, f in keys.items():
            r.bind(k, lambda e, f=f: f())
        r.protocol('WM_DELETE_WINDOW', self.quit)

    def _toggle(self, var):
        var.set(not var.get())
        self.redraw()

    # ------------------------------------------------------------ maps
    def _on_pick(self, _e=None):
        a = self.pick.get()
        if self.doc and a == self.doc.area:
            return
        if not self.confirm_leave():
            self.pick.set(self.doc.area)
            return
        self.open_area(a)

    def open_area(self, area):
        painted = core.load_painted(area, self.folder)
        ai = core.load_ai(area, self.folder)
        if painted is not None:
            grid, source = painted, 'painted'
        elif ai is not None:
            grid, source = ai, 'ai'
        else:
            grid, source = core.read_sr(area), 'ai'
        if ai is not None and ai.shape != grid.shape:
            messagebox.showwarning('Walk paint', f'{area}: the painting is {grid.shape[1]}x{grid.shape[0]} cells but '
                                                 f'the AI map is {ai.shape[1]}x{ai.shape[0]}. The AI outline is off.')
            ai = None
        self.doc = core.WalkDoc(area, grid, ai, source)
        self.pick.set(area)
        self.btn_ai.state(['!disabled'] if ai is not None else ['disabled'])
        art, self.kind = core.map_info(area)
        rows, cols = grid.shape
        W, H = cols * CW, rows * CH
        try:
            im = Image.open(art).convert('RGB')
            if im.size != (W, H):  # art is drawn on the cell grid; pad or crop to it
                bg = Image.new('RGB', (W, H), (40, 40, 40))
                bg.paste(im, (0, 0))
                im = bg
        except Exception:
            im = Image.new('RGB', (W, H), (60, 60, 60))
            art = None
        self.art = np.asarray(im, np.uint8)
        self.tinted = (self.art.astype(np.float32) * 0.55 + TINT * 0.45).astype(np.uint8)
        self.ai_edge = None
        if ai is not None:
            m = self._px(ai)
            self.ai_edge = m & ~ndi.binary_erosion(m, iterations=2)
        kind = self.kind or 'kind unknown, no exit check'
        self.kind_label.config(text=f'{kind}' + ('' if art else '   (no map art found)')
                               + ('   (opted out of the mod for now)' if core.opted_out(area) else ''))
        self.redraw()

    def _px(self, grid):
        """Cell grid -> pixel mask the size of the art."""
        H, W = self.art.shape[:2]
        return grid.repeat(CH, 0).repeat(CW, 1)[:H, :W]

    # ------------------------------------------------------------ drawing
    def schedule(self):
        if not self._pending:
            self._pending = True
            self.root.after_idle(self.redraw)

    def redraw(self):
        self._pending = False
        if self.doc is None:
            return
        a = self.art
        if self.show_overlay.get():
            m = self._px(self.doc.grid)
            a = np.where(m[..., None], self.tinted, self.art)
        if self.show_ai.get() and self.ai_edge is not None:
            a = a.copy()
            a[self.ai_edge] = YELLOW
        im = Image.fromarray(a)
        H, W = self.art.shape[:2]
        if self.zoom != 1.0:
            im = im.resize((int(W * self.zoom), int(H * self.zoom)),
                           Image.NEAREST if self.zoom > 1 else Image.BILINEAR)
        self._photo = ImageTk.PhotoImage(im)
        c = self.canvas
        c.itemconfig(self.img_item, image=self._photo)
        c.configure(scrollregion=(0, 0, im.width, im.height))
        c.delete('grid', 'exit')
        z = self.zoom
        rows, cols = self.doc.shape
        if self.show_grid.get():
            for i in range(cols + 1):
                c.create_line(i * CW * z, 0, i * CW * z, rows * CH * z, fill='#555', tags='grid')
            for j in range(rows + 1):
                c.create_line(0, j * CH * z, cols * CW * z, j * CH * z, fill='#555', tags='grid')
        w, h = cols * CW * z, rows * CH * z
        for s in core.exits_for_kind(self.kind) if self.kind else []:
            xy = {'N': (0, 1, w, 1), 'S': (0, h - 2, w, h - 2), 'W': (1, 0, 1, h), 'E': (w - 2, 0, w - 2, h)}[s]
            c.create_line(*xy, fill='#3aa0ff', width=4, tags='exit')
        self.update_status()

    def update_status(self):
        d = self.doc
        src = ('Painted (unsaved changes)' if d.dirty else 'Painted (saved)' if d.source == 'painted'
               else 'AI original')
        self.status.set(f'{d.area}   {src}   walkable cells: {int(d.grid.sum())}   {self.mouse}')

    # ------------------------------------------------------------ mouse
    def _cell(self, e):
        x, y = self.canvas.canvasx(e.x) / self.zoom, self.canvas.canvasy(e.y) / self.zoom
        return int(y // CH), int(x // CW), int(x), int(y)

    def _motion(self, e):
        r, c, x, y = self._cell(e)
        self.mouse = f'cell row {r}, col {c}   art pixel ({x}, {y})'
        self._draw_brush(r, c)
        self.update_status()

    def _draw_brush(self, r, c):
        cv = self.canvas
        cv.delete('brush')
        if self.tool.get() == 'fill':
            return
        s, h, z = self.size.get(), self.size.get() // 2, self.zoom
        x0, y0 = (c - h) * CW * z, (r - h) * CH * z
        colour = '#4df0ff' if self.tool.get() == 'eraser' else 'white'
        cv.create_rectangle(x0, y0, x0 + s * CW * z, y0 + s * CH * z, outline=colour, width=2, tags='brush')

    def _press(self, e, value):
        r, c, _, _ = self._cell(e)
        if self.tool.get() == 'eraser':  # left button erases, right paints
            value = not value
        if self.tool.get() == 'fill':
            if self.doc.fill(r, c, value):
                self.redraw()
            return
        self._value, self._last = value, (r, c)
        self.doc.begin_stroke()
        if self.doc.stamp(r, c, self.size.get(), value):
            self.schedule()

    def _drag(self, e, value):
        if self._last is None:
            return
        value = self._value  # the value chosen at the press (the eraser flips it there)
        r, c, _, _ = self._cell(e)
        if self.doc.line(self._last[0], self._last[1], r, c, self.size.get(), value):
            self.schedule()
        self._last = (r, c)
        self._motion(e)

    def _release(self, _e):
        if self._last is not None:
            self._last = None
            self.doc.end_stroke()
            self.redraw()

    # ------------------------------------------------------------ commands
    def set_zoom(self, z):
        self.zoom = z
        self.redraw()

    def undo(self):
        if self.doc.undo():
            self.redraw()

    def redo(self):
        if self.doc.redo():
            self.redraw()

    def save(self, quiet=False):
        d = self.doc
        core.save_painted(d.area, d.grid, self.folder)
        d.dirty, d.source = False, 'painted'
        self.redraw()
        warn = d.exit_warnings(self.kind)
        if quiet and not warn:
            return True
        msg = (f'Saved {core.painted_path(d.area, self.folder)}.\n\n'
               + (''.join(w + '\n' for w in warn) + '\n' if warn else '')
               + ('' if quiet else 'To use it in the mod and on the maps page, press "Apply this map to the mod".'))
        (messagebox.showwarning if warn else messagebox.showinfo)('Walk paint', msg)
        return True

    # ------------------------------------------------------------ apply
    def apply(self, all_maps):
        """Rebuild with the saved paintings: areagen.py (this map, or every map in the mod), modgen.py, pages.py,
        check.py, the same steps as walkpaint_apply.bat. Output goes to a log window."""
        if getattr(self, '_running', False):
            return
        d = self.doc
        if not all_maps and core.opted_out(d.area):
            messagebox.showinfo('Walk paint', f'{d.area} is opted out of the mod for now (OPT_OUT in mapset.py), so '
                                              f'it is not rebuilt. Your painting is kept and is used if the map is '
                                              f'put back.')
            return
        if d.dirty:
            ans = messagebox.askyesnocancel('Walk paint', f'Save your changes to {d.area} first? Apply uses the '
                                                          f'saved painting.')
            if ans is None:
                return
            if ans:
                self.save(quiet=True)
        what = 'every map in the mod' if all_maps else d.area
        if not messagebox.askokcancel('Walk paint', f'Rebuild {what} in E:/pst-mapgen/mod_build, rewrite the mod '
                                                    f'files in mod/pst_encounters and the maps pages in docs/, then '
                                                    f'run check.py?\n\nNothing is committed or pushed.'):
            return
        self.run_steps(core.apply_steps(None if all_maps else d.area), title=f'Apply {what}')

    def run_steps(self, steps, title='Apply'):
        """Run commands one after another from the repo root, showing their output; stop at the first failure."""
        self._running = True
        for b in (self.btn_apply, self.btn_apply_all):
            b.state(['disabled'])
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry('900x500')
        txt = tk.Text(win, wrap='none', font=('Consolas', 10), background='#111', foreground='#ddd')
        sb = ttk.Scrollbar(win, command=txt.yview)
        txt.configure(yscrollcommand=sb.set)
        sb.pack(side='right', fill='y')
        txt.pack(fill='both', expand=True)
        q = queue.Queue()
        self.log_text, self.apply_result = txt, None

        def work():
            flags = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
            for cmd in steps:
                q.put('> ' + ' '.join(os.path.relpath(c, core.ROOT) if os.path.isabs(c) and c.endswith('.py') else c
                                      for c in cmd[1:]) + '\n')
                try:
                    p = subprocess.Popen(cmd, cwd=core.ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                         text=True, errors='replace', creationflags=flags)
                    for line in p.stdout:
                        q.put(line)
                    code = p.wait()
                except OSError as e:
                    q.put(f'{e}\n')
                    code = -1
                if code != 0:
                    q.put(('done', False))
                    return
            q.put(('done', True))

        def poll():
            try:
                while True:
                    item = q.get_nowait()
                    if isinstance(item, tuple):
                        ok = item[1]
                        self._running, self.apply_result = False, ok
                        for b in (self.btn_apply, self.btn_apply_all):
                            b.state(['!disabled'])
                        txt.insert('end', '\nDone. Nothing was committed or pushed.\n' if ok
                                   else '\nStopped: the step above failed.\n')
                        txt.see('end')
                        return
                    txt.insert('end', item)
                    txt.see('end')
            except queue.Empty:
                pass
            self.root.after(100, poll)

        threading.Thread(target=work, daemon=True).start()
        poll()

    def start_from_ai(self):
        if self.doc.ai is not None and self.doc.revert_to_ai():
            self.redraw()

    def delete_painting(self):
        d = self.doc
        if not os.path.exists(core.painted_path(d.area, self.folder)):
            messagebox.showinfo('Walk paint', f'{d.area} has no saved painting. It already uses the AI walk map.')
            return
        if not messagebox.askyesno('Walk paint', f'Move your painting of {d.area} to walk_painted/_trash and go back '
                                                 f'to the AI walk map?'):
            return
        dst = core.trash_painted(d.area, self.folder)
        d.dirty = False
        self.open_area(d.area)
        messagebox.showinfo('Walk paint', f'Moved to {dst}.\n\nRun walkpaint_apply.bat {d.area} to put the AI walk '
                                          f'map back into the mod and the maps page.')

    def confirm_leave(self):
        """True if it's fine to leave the current map (saved, discarded or nothing to save)."""
        if not self.doc or not self.doc.dirty:
            return True
        ans = messagebox.askyesnocancel('Walk paint', f'Save your changes to {self.doc.area}?')
        if ans is None:
            return False
        if ans:
            self.save()
        return True

    def quit(self):
        if getattr(self, '_running', False):
            messagebox.showinfo('Walk paint', 'The apply steps are still running. Close the window once they finish.')
            return
        if self.confirm_leave():
            self.root.destroy()


def selftest():
    """Open the window on AR9501, paint and undo one stroke in memory, close after 2 s. Writes only to a temp folder."""
    tmp = tempfile.mkdtemp(prefix='walkpaint_selftest_')
    root = tk.Tk()
    app = App(root, folder=tmp, start='AR9501')
    d = app.doc
    before = d.grid.copy()
    d.begin_stroke()
    d.line(10, 10, 40, 60, 5, not before[10, 10])
    assert d.end_stroke(), 'stroke changed nothing'
    app.redraw()
    assert d.undo() and np.array_equal(d.grid, before), 'undo did not restore the grid'
    app.redraw()
    d.dirty = False
    assert not os.path.exists(core.painted_path(d.area, tmp)), 'selftest saved a painting'
    root.after(2000, root.destroy)
    root.mainloop()
    print(f'selftest ok: {d.area} {d.shape[1]}x{d.shape[0]} cells, art {app.art.shape[1]}x{app.art.shape[0]}, '
          f'kind {app.kind}')


def main():
    args = sys.argv[1:]
    if '--selftest' in args:
        selftest()
        return
    root = tk.Tk()
    App(root, start=(args[0].upper() if args else None))
    root.mainloop()


if __name__ == '__main__':
    main()
