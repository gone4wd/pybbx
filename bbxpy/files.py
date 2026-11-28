"""File storage: SQLite-backed keyed files and channel objects."""

import json
import sqlite3
from decimal import Decimal
from typing import Optional


def enc(v):
    """Encode a field value for storage."""
    return ["n", str(v)] if isinstance(v, Decimal) else ["s", v]


def dec(pair):
    """Decode a stored field value."""
    return Decimal(pair[1]) if pair[0] == "n" else pair[1]


class KeyedStore:
    """Keyed-file records kept in a SQLite database (table records(k PRIMARY KEY, v)).

    Behaves like a dict from key string to a list of field values. Every change is
    committed at once. Keys sort in binary (code point) order.
    """
    MAGIC = b"SQLite format 3\x00"

    def __init__(self, path: str, keysize: Optional[int] = None, create: bool = False):
        self.db = sqlite3.connect(path, isolation_level=None)
        if create:
            self.db.execute("CREATE TABLE meta(name TEXT PRIMARY KEY, value TEXT)")
            self.db.execute("CREATE TABLE records(k TEXT PRIMARY KEY, v TEXT NOT NULL) WITHOUT ROWID")
            self.db.execute("INSERT INTO meta VALUES('keysize', ?)", (str(keysize),))
            self.db.execute("INSERT INTO meta VALUES('format', 'bbx-interpreter keyed v2')")
            self.keysize = keysize
        else:
            row = self.db.execute("SELECT value FROM meta WHERE name='keysize'").fetchone()
            self.keysize = int(row[0]) if row and row[0] not in (None, "None") else None

    @staticmethod
    def is_store(path: str) -> bool:
        with open(path, "rb") as fh:
            return fh.read(16) == KeyedStore.MAGIC

    def __contains__(self, key):
        return self.db.execute("SELECT 1 FROM records WHERE k=?", (key,)).fetchone() is not None

    def __getitem__(self, key):
        row = self.db.execute("SELECT v FROM records WHERE k=?", (key,)).fetchone()
        if row is None:
            raise KeyError(key)
        return [dec(p) for p in json.loads(row[0])]

    def __setitem__(self, key, values):
        self.db.execute("INSERT OR REPLACE INTO records VALUES(?, ?)",
                        (key, json.dumps([enc(v) for v in values])))

    def __delitem__(self, key):
        self.db.execute("DELETE FROM records WHERE k=?", (key,))

    def next_key(self, after: Optional[str]):
        if after is None:
            row = self.db.execute("SELECT k FROM records ORDER BY k LIMIT 1").fetchone()
        else:
            row = self.db.execute("SELECT k FROM records WHERE k>? ORDER BY k LIMIT 1", (after,)).fetchone()
        return row[0] if row else None

    def first_key(self):
        row = self.db.execute("SELECT k FROM records ORDER BY k LIMIT 1").fetchone()
        return row[0] if row else None

    def final_key(self):
        row = self.db.execute("SELECT k FROM records ORDER BY k DESC LIMIT 1").fetchone()
        return row[0] if row else None

    def prev_key(self, before: str):
        row = self.db.execute("SELECT k FROM records WHERE k<? ORDER BY k DESC LIMIT 1", (before,)).fetchone()
        return row[0] if row else None

    def close(self):
        self.db.close()


class Channel:
    """An open file. kind is 'text' (sequential) or 'keyed' (JSON-backed)."""

    def __init__(self, kind: str, path: str, mode: str):
        self.kind = kind
        self.path = path
        self.mode = mode
        self.fh = None
        self.col = 0
        self.records: Optional[KeyedStore] = None
        self.last_key: Optional[str] = None
        self.dirty = False
