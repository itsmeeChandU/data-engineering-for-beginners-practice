# 42. Ask another computer for data

Data from outside · 5:39 · [watch the video](https://youtu.be/re5DHWXp--s)

Your program asks another computer for today's rates and gets a number back before it gets anything else. The number says whether to use the answer, to come back later, or to stop and look at your own question.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

**Run it with a click.** In Visual Studio Code, open the folder `de-course`. On the left choose **Run and Debug**, the arrow with the small bug. In the list at the top, choose one of these lines and click the green arrow. The answer appears below, in the window's own terminal.

- **042 practice_server.py**
- **042 ask.py /rates**
- **042 ask.py /busy**
- **042 ask.py /too-fast**
- **042 ask.py /ratse**
- **042 ask.py /rates-tonight**

First time? [Run it with a click](../setup/run-it-with-a-click.md) shows each step with a picture.

<details>
<summary>The same, typed in a terminal</summary>

In the folder `de-course/server`:

```text
python practice_server.py
python ask.py /rates
python ask.py /busy
python ask.py /too-fast
python ask.py /ratse
python ask.py /rates-tonight
```

</details>

Computer: The programs are in `de-course/server`. One plays the other computer, the second is yours.

1. Run **042 practice_server.py**. It runs on your own computer, so nobody else is bothered. Leave it running.
2. Now run **042 ask.py /rates**, and then the lines with `/busy`, `/too-fast` and `/ratse`. The last one is a typing mistake, on purpose.
3. One of these answers is treated wrongly. Which one, and what does the program waste?
4. Open `server/ask.py` and repair the function `decide`, so that it chooses between "use it", "ask again later" and "stop". Save it.
5. Try `/rates-tonight`. The server is busy twice there. After how many seconds do you have the rates?

The red square in the bar at the top ends the server.

If you'd rather type: on Windows, Git Bash takes `/rates` for a folder on your computer, and `ask.py` stops with an error that names `InvalidURL`. Type `export MSYS_NO_PATHCONV=1` once in that window before you begin.

Files: [`server/practice_server.py`](../practice/server/practice_server.py), [`server/ask.py`](../practice/server/ask.py)

<details>
<summary>Open the solution when you have an answer of your own</summary>


The 404 is treated as if patience could help. The program asks four times for a page that doesn't exist and waits 14 seconds for it.

```python
def decide(number):
    """Gives back "use it", "ask again later" or "stop"."""
    if number == 200:
        return "use it"
    if number in (429, 503):
        return "ask again later"
    return "stop"
```

Now `ask.py /ratse` says:

```text
try 1: 404 -> stop
```

`/rates` answers `try 1: 200 -> use it`. For `/rates-tonight`:

```text
try 1: 503 -> ask again later
  waiting 2 seconds
try 2: 503 -> ask again later
  waiting 4 seconds
try 3: 200 -> use it
```

After about six seconds. And `/busy`, which never gets better:

```text
try 1: 503 -> ask again later
  waiting 2 seconds
try 2: 503 -> ask again later
  waiting 4 seconds
try 3: 503 -> ask again later
  waiting 8 seconds
try 4: 503 -> ask again later
That was the last try.
```

Naming the numbers that deserve patience, and stopping on everything else, is the careful way round. If you wrote it the other way, "404 stops, the rest is asked again", think of a 401: the server doesn't know you, and asking again won't introduce you.

</details>

**Good to know:** The rates on the practice server are invented. They carry the date 30 September 2026. The real rates of the US Treasury in "One row back" give 0.881 euros for a dollar at the end of the same month.

[← 41. Now you: a load for every day](041-now-you-a-load-for-every-day.md) · [All videos](../README.md#the-videos) · [43. The key in the commit →](043-the-key-in-the-commit.md)
