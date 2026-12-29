import sqlite3
from pathlib import Path
BASE = Path(__file__).resolve().parent
DB = BASE / "shop.db"
DB.unlink(missing_ok=True) # always rebuild from a clean state
conn = sqlite3.connect(DB)
conn.executescript((BASE / "shop.sql").read_text(encoding="utf-8"))
conn.commit()
for table in ("customers", "products", "orders", "order_items"):
 print(table, conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0])
conn.close()