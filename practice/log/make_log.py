"""Writes night.log, the log of an invented weather service, about 14 million characters long.

    python make_log.py

It's made on your computer, so that nobody has to download it. Delete night.log when you're done.
"""
import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
START = datetime.date(2026, 4, 1)
NIGHTS = 200


def lines():
    for n in range(NIGHTS):
        day = START + datetime.timedelta(days=n)
        last = n == NIGHTS - 1
        yield f"{day} 03:00:00 info  start, 4 stations expected\n"
        for k in range(1, 1250 if not last else 312):
            yield f"{day} 03:{k // 60:02d}:{k % 60:02d} info  station {'north east south west'.split()[k % 4]}, reading {k} stored\n"
            if n == 77 and k == 400:
                yield f"{day} 03:06:40 error station west: no answer, asking again\n"
        if last:
            yield f"{day} 03:05:12 warn  disk is 97 percent full\n"
            yield f"{day} 03:05:12 error can't write reading 312: no space left on device\n"
            yield f"{day} 03:05:13 error station north: file is cut, 77 readings missing\n"
            yield f"{day} 03:05:13 error summary not made: station north is incomplete\n"
            yield f"{day} 03:05:14 error stopped, 0 of 4 stations delivered\n"
        else:
            yield f"{day} 03:20:50 info  finished, 4 of 4 stations delivered\n"


if __name__ == "__main__":
    with open(HERE / "night.log", "w", encoding="utf-8", newline="\n") as file:
        file.writelines(lines())
    print("night.log is written.")
