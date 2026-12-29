# Where the practice files come from

## Real data

All three were fetched on 5 October 2026 and cut to the columns that the course uses. No value was changed.

| File | What it is | Source | Licence |
|---|---|---|---|
| `data/hospitals.csv`, `counting/data/hospitals.csv` | 5,419 hospitals in the United States that take part in Medicare. The first has five columns with short names, the second seven with the names of the source. | Hospital General Information, Centers for Medicare and Medicaid Services, [data.cms.gov](https://data.cms.gov/provider-data/dataset/xubh-q36u) | a work of the United States government, public domain |
| `data/readmissions.csv` | How many patients came back within thirty days, for six conditions; July 2021 to June 2024. Seven columns with short names. | Hospital Readmissions Reduction Program, fiscal year 2026, Centers for Medicare and Medicaid Services, [data.cms.gov](https://data.cms.gov/provider-data/dataset/9n3s-kdb3) | a work of the United States government, public domain |
| `data/quakes.csv` | 2,717 earthquakes of magnitude 2.5 and more in August 2026 (world time). Five columns. | U.S. Geological Survey, [earthquake.usgs.gov](https://earthquake.usgs.gov/fdsnws/event/1/) | public domain; the survey asks to be named as the source |

The agencies haven't seen this course and don't stand behind it. The numbers say nothing about today's quality of a hospital; please don't choose one by them.

In `tables.sql`, the tables `sample` and `readmission_totals` are made from these files.

## Invented

Everything else: the other tables in `tables.sql`, and the files in `arriving`, `cards`, `door`, `final`, `loads`, `log`, `mixed` and `server`. Shops, people, amounts, exchange rates and dates are made up. The keys called `practice-key-...` open nothing.

The files `loads/tickets_...` hold the same rows as in "Now you: a load for every day".

## Programs

`query.py`, `check_setup.py`, `tables.sql`, the project in `dbt` and the small programs were written for this course. The query tool uses [DuckDB](https://duckdb.org) (MIT licence), which you install yourself; nothing of it is copied here.
