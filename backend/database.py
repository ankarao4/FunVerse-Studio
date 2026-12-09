import os, sqlite3
from pathlib import Path
from contextlib import contextmanager
ROOT=Path(__file__).resolve().parent.parent
SETTING=os.getenv("FUNVERSE_DATABASE","backend/data/funverse_studio.db")
DB_PATH=(ROOT/SETTING).resolve() if not Path(SETTING).is_absolute() else Path(SETTING)
@contextmanager
def connection():
    DB_PATH.parent.mkdir(parents=True,exist_ok=True)
    db=sqlite3.connect(DB_PATH); db.row_factory=sqlite3.Row
    try: yield db
    finally: db.close()
def initialize_database():
    with connection() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS projects (
        id TEXT PRIMARY KEY,name TEXT NOT NULL,project_type TEXT NOT NULL,
        description TEXT NOT NULL DEFAULT '',created_at TEXT NOT NULL,updated_at TEXT NOT NULL)""")
        db.commit()
