"""Keeps what the editor worked out from the game files, so the next start does not have to read them again.

One SQLite file, research/.cache/editor/data.sqlite. It is emptied by itself when the game folder, the mod's ports or the code
that reads them changes. Deleting it is always safe. If it cannot be used, the editor works without it, only slower.
"""
import hashlib, os, pickle, sqlite3
from functools import lru_cache, wraps


def stamp(folders_and_files, code):
    """Changes when one of these files (or a file directly in one of these folders) does. code: hashed by content."""
    h = hashlib.sha256()
    for p in folders_and_files:
        if os.path.isdir(p):
            found = sorted((e.path, e.stat()) for e in os.scandir(p) if e.is_file())
        else:
            found = [(p, os.stat(p))] if os.path.exists(p) else []
        h.update(repr((p, [(n, s.st_size, s.st_mtime_ns) for n, s in found])).encode())
    for p in code:
        with open(p, 'rb') as f:
            h.update(f.read())
    return h.hexdigest()


class DiskCache:
    def __init__(self, path, mark):
        self.db = None
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            self.open(path, mark)
        except sqlite3.DatabaseError:  # damaged, or in use: start over, or go without
            self.close()
            try:
                os.remove(path)
                self.open(path, mark)
            except (OSError, sqlite3.Error):
                self.close()
        except OSError:
            pass

    def open(self, path, mark):
        self.db = sqlite3.connect(path, timeout=2, isolation_level=None)
        self.db.execute('PRAGMA journal_mode=WAL')
        self.db.execute('PRAGMA synchronous=OFF')
        self.db.execute('CREATE TABLE IF NOT EXISTS data (key TEXT PRIMARY KEY, value BLOB) WITHOUT ROWID')
        self.mark = mark
        if self.get('stamp') != (mark,):
            self.db.execute('DELETE FROM data')
            self.db.execute('VACUUM')
            self.put('stamp', mark)

    def close(self):
        if self.db:
            self.db.close()
        self.db = None

    def get(self, key):
        """(value,), or None when it is not there."""
        r = self.db.execute('SELECT value FROM data WHERE key = ?', (key,)).fetchone()
        return r and (pickle.loads(r[0]),)

    def put(self, key, value):
        self.db.execute('INSERT OR REPLACE INTO data VALUES (?, ?)', (key, pickle.dumps(value, pickle.HIGHEST_PROTOCOL)))

    def __call__(self, fn):
        """Decorator: lru_cache that is still there after a restart. Arguments must have a plain repr()."""
        @lru_cache(None)
        @wraps(fn)
        def cached(*args):
            key = f'{fn.__name__}{args!r}'
            try:
                hit = self.db and self.get(key)
            except Exception:  # an unreadable entry is worked out again
                hit = None
            if hit:
                return hit[0]
            value = fn(*args)
            try:
                if self.db:
                    self.put(key, value)
            except sqlite3.Error:  # disk full or locked: not worth stopping for
                pass
            return value
        return cached
