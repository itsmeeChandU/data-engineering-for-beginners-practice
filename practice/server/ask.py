"""Asks the practice server and acts on the number in the reply.

    python ask.py /rates

Your work is in decide(). Everything below it is ready.
"""
import json
import sys
import time
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8472"
WAITS = [2, 4, 8]            # seconds before the second, third and fourth try


def decide(number):
    """Gives back "use it", "ask again later" or "stop"."""
    if number == 200:
        return "use it"
    return "ask again later"          # YOUR WORK: this is too patient


def ask(address):
    """One question. Gives back the number and what came with it."""
    try:
        with urllib.request.urlopen(BASE + address, timeout=10) as reply:
            return reply.status, json.loads(reply.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def fetch(address, ask=ask, wait=time.sleep):
    for attempt in range(1, len(WAITS) + 2):
        number, body = ask(address)
        what = decide(number)
        print(f"try {attempt}: {number} -> {what}")
        if what == "use it":
            return body
        if what == "stop":
            return None
        if attempt <= len(WAITS):
            print(f"  waiting {WAITS[attempt - 1]} seconds")
            wait(WAITS[attempt - 1])
    print("That was the last try.")
    return None


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)      # show each line at once
    try:
        print("got:", fetch(sys.argv[1] if len(sys.argv) > 1 else "/rates"))
    except urllib.error.URLError:
        print("Nobody answers. Start practice_server.py in another terminal window first.")
