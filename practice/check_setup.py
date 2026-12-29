"""Looks whether this computer is ready for the course. It changes nothing.

    python check_setup.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
problems = []


def say(name, right, help_text):
    print(("ok       " if right else "NOT YET  ") + name)
    if not right:
        problems.append(help_text)


say(f"Python {sys.version.split()[0]}", sys.version_info >= (3, 11), "Install Python 3.14, step 2 of the page.")

try:
    import duckdb
    say(f"duckdb {duckdb.__version__}", duckdb.__version__.startswith("1.5"),
        "Another duckdb is installed. Type the install line of step 5 again.")
except ImportError:
    duckdb = None
    say("duckdb", False, "Type the install line of step 5.")

file = HERE / "data" / "hospitals.csv"
say("data/hospitals.csv", file.exists(), "The folder data is missing. Unpack the download again, step 1.")

at_home = HERE == Path.home() / "de-course"
say(f"the folder is {HERE}", at_home, "The folder should be called de-course and lie in your home folder, step 3.")

if duckdb and file.exists():
    rows = duckdb.sql(f"select count(*) from read_csv('{file.as_posix()}', all_varchar = true)").fetchone()[0]
    say(f"{rows} hospitals counted", rows == 5419, "hospitals.csv was changed. Unpack the download again, step 1.")

print()
if problems:
    print("Something is still missing:")
    for problem in problems:
        print(" -", problem)
else:
    print("Everything works. You are ready for the course.")
