import argparse
import sqlite3
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("arquivo", type=Path)
args = parser.parse_args()
with sqlite3.connect(args.arquivo.resolve().as_uri() + "?mode=ro", uri=True) as db:
    print(db.execute("SELECT id, nome, email FROM usuarios ORDER BY id").fetchall())
