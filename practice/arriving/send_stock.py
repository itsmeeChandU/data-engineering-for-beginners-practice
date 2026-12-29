"""Plays a warehouse that copies its stock list into your folder, slowly.

    python send_stock.py

stock.csv grows for about 15 seconds. When it is complete, stock.done appears
beside it, with the number of rows that were sent. The list is invented.
"""
import random
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def lines():
    pick = random.Random(300)
    things = ["Tarp", "Rope", "Bucket", "Ladder", "Brush", "Hinge", "Bolt", "Glove"]
    yield "item,name,on_shelf\n"
    for item in range(301, 601):
        yield f"{item},{pick.choice(things)},{pick.randint(0, 300)}\n"


def main(folder=HERE, wait=time.sleep):
    stock, done = folder / "stock.csv", folder / "stock.done"
    stock.unlink(missing_ok=True)
    done.unlink(missing_ok=True)
    print("The copy starts. Look at it from another terminal window.", flush=True)
    with open(stock, "w", encoding="utf-8", newline="\n") as file:
        for count, line in enumerate(lines()):
            file.write(line)
            if count % 19 == 18:          # a piece of about one second
                file.flush()
                wait(1)
    done.write_text("300\n", encoding="utf-8")
    print("The copy has ended, and stock.done is there.")


if __name__ == "__main__":
    main()
