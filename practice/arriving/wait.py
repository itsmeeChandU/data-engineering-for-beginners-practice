"""Looks into the folder every five seconds and says when the stock list may be loaded.

    python wait.py

Your work is in may_start(). Everything below it is ready.
"""
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def may_start(lines, done):
    """lines: how many lines stock.csv has now. done: the number in stock.done, or None if there is no such file."""
    return lines > 0                  # YOUR WORK: this starts far too early


def look(folder=HERE):
    stock, done = folder / "stock.csv", folder / "stock.done"
    lines = len(stock.read_text(encoding="utf-8").splitlines()) if stock.exists() else 0
    return lines, int(done.read_text()) if done.exists() else None


def main(look=look, wait=time.sleep):
    for seconds in range(0, 61, 5):
        lines, done = look()
        start = may_start(lines, done)
        print(f"{seconds:2d} s  {lines:3d} lines, done file: {done}  ->  {'start' if start else 'wait'}")
        if start:
            return lines
        wait(5)
    print("A minute has passed, and the file isn't finished.")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)      # show each line at once
    main()
