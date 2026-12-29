"""Shows the first rows of the tables that dbt has built.

    python look.py
"""
from pathlib import Path

import duckdb

file = Path(__file__).resolve().parent / "hospitals.duckdb"
if not file.exists():
    raise SystemExit("There are no tables yet. Type: dbt run")

con = duckdb.connect(str(file), read_only=True)
names = con.execute("select table_name from information_schema.tables order by table_name").fetchall()
for (name,) in names:
    table = con.execute(f'select * from "{name}"')
    columns = [column[0] for column in table.description]
    rows = table.fetchall()
    print(f"{name}: {len(rows)} rows")
    print("  " + " | ".join(columns))
    for row in rows[:5]:
        print("  " + " | ".join(str(value) for value in row))
    print()
