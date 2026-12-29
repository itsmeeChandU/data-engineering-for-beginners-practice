# dbt

Do this page before "A query that stays: your first dbt model". You need [Get ready](1-get-ready.md) and [Git and an editor](2-git-and-editor.md) first.

dbt builds tables from saved queries, in the right order. The version you install here costs nothing and needs no account. dbt's makers also sell a service on the web; you don't need it for this course. If a page asks you to sign up, you're in the wrong place.

The versions were read on 29 December 2026.

## 1. Install it

One line in the terminal. It fetches dbt and about fifty smaller parts, so give it a few minutes.

| Windows | Mac |
|---|---|
| `python -m pip install dbt-core==1.12.8 dbt-duckdb==1.12.0 duckdb==1.5.6` | `python3 -m pip install dbt-core==1.12.8 dbt-duckdb==1.12.0 duckdb==1.5.6` |

**A right result:** near the end stands `Successfully installed` with a long list, and `dbt-core-1.12.8` is in it.

Close the terminal and open a new one. Then:

```text
dbt --version
```

**A right result:** among other lines you read `installed: 1.12.8`, and under Plugins `duckdb: 1.12.0`. dbt may add that version 2 is available and offer you a link. Stay with version 1 for this course; it's the one in the video, and version 2 is installed in another way.

## 2. Look at the project

```text
cd ~/de-course/dbt
ls
```

You see `dbt_project.yml`, `profiles.yml`, `look.py` and the folder `models`. In `models` are two queries, `hospitals.sql` and `by_rating.sql`. The two files with the ending yml tell dbt the name of the project and where the finished tables go: into a file `hospitals.duckdb` in this folder.

## 3. Run it

```text
dbt run
```

**A right result**, without the times on the left:

```text
Found 2 models, 530 macros
1 of 2 START sql table model main.hospitals .................................... [RUN]
1 of 2 OK created sql table model main.hospitals ............................... [OK 3174 in 0.09s]
2 of 2 START sql table model main.by_rating .................................... [RUN]
2 of 2 OK created sql table model main.by_rating ............................... [OK 5 in 0.04s]
Completed successfully
```

The seconds and the number of macros may differ. Then look at the tables:

```text
python look.py
```

`by_rating` has five rows, from 170 hospitals with one star to 290 with five.

## What goes wrong most often

**`dbt: command not found`.** Close the terminal and open a new one first. If it stays, use this line in place of `dbt run`, with `python3` on a Mac: `python -m dbt.cli.main run`.

**"No dbt_project.yml found".** You stand in the wrong folder. Type `cd ~/de-course/dbt`.

**"Could not set lock on file", or on Windows that the file is used by another process.** Another program has `hospitals.duckdb` open. End it, then run again.

## Remove everything again

`python -m pip uninstall dbt-core dbt-duckdb dbt-adapters dbt-common`, and answer y. In the folder `dbt` you can delete `hospitals.duckdb`, `target` and `logs` at any time; the next `dbt run` makes them again.

dbt can send its makers anonymous numbers about how it is used. If you'd rather not, add a line to `dbt_project.yml`: `flags:`, and below it, two spaces further in, `send_anonymous_usage_stats: false`.

Read on 29 December 2026: the pages of dbt-core and dbt-duckdb on pypi.org.
