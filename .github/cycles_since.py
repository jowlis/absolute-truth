"""Print how many cycles finished since a time, for the workflows' "Already ran today?" step.

Usage: python3 .github/cycles_since.py DATABASE SINCE
  DATABASE  data/knowledge.db (truth team) or private/resources.db (resource team)
  SINCE     a UTC time like 2026-12-24T08:00:00

Opens the database read-only. A cycle that failed or was interrupted doesn't count, so a
run that broke early doesn't stop the backup start from trying again (Dec 20 and 24, 2026).
"""

import sqlite3
import sys
from pathlib import Path

database, since = sys.argv[1], sys.argv[2]
if not Path(database).exists():
    print(0)
    sys.exit(0)
db = sqlite3.connect(f"file:{database}?mode=ro", uri=True)
count = db.execute(
    "SELECT COUNT(*) FROM cycles WHERE started_at >= ? AND outcome NOT IN ('failed', 'interrupted')",
    (since,)).fetchone()[0]
print(count)
