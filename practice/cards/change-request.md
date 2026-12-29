# Eric's change request (invented)

**Open clinics: Saturday too.** Side line `saturday`, to be joined into `main`.
Eric writes: "Patients ask for Saturday all the time. The test passes on my laptop."

What `git diff main` shows. A line with a minus is taken away, a line with a plus is new:

```diff
open_clinics.sql
 select name, city
 from clinics
-where open_sunday = 'yes'
+where open_sunday = 'yes' or open_saturday = 'yes'

test_open_clinics.py   (new file)
+ 1  import duckdb
+ 2  con = duckdb.connect()
+ 3  con.sql("create table clinics as select * from read_csv('data/clinics.csv')")
+ 4  query = open("open_clinics.sql").read()
+ 5  closed = "select name from clinics where open_saturday = 'no' and open_sunday = 'no'"
+ 6  found = con.sql(f"select count(*) from ({query}) where name in ({closed})").fetchone()[0]
+ 7  assert found == 0
+ 8  print("passed")
```

The file `.gitignore` in the project, unchanged:

```text
data/
```
