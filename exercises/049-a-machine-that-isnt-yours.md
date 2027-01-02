# 49. A machine that isn't yours

Keep it running · 5:57 · [watch the video](https://youtu.be/y-BR3Z7-4KI)

The log has a million lines and the last one says "stopped". The machine belongs to Ken, not to you. You find tonight's first wrong line, tell cause from consequence, and write a message that he can act on.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

**Run it with a click.** In Visual Studio Code, open the folder `de-course`. On the left choose **Run and Debug**, the arrow with the small bug. In the list at the top, choose this line and click the green arrow. The answer appears below, in the window's own terminal.

- **049 make_log.py**

First time? [Run it with a click](../setup/run-it-with-a-click.md) shows each step with a picture.

<details>
<summary>The same, typed in a terminal</summary>

In the folder `de-course/log`:

```text
python make_log.py
```

</details>

Computer: Run **049 make_log.py**. It writes `log/night.log`, the log of an invented weather service, too long for reading. Tonight is 17 October 2026. Open the file in the editor.

1. How many lines are there, and what do the last three say? Ctrl and End takes you there, on a Mac Command and the arrow down.
2. Find all errors: press Ctrl and F, on a Mac Command and F, and search for ` error ` with a space before and behind it. The box says how many there are, and the small arrows lead from one to the next. If the editor says that the file is very large, click **Open Anyway**.
3. Which is the first wrong line of tonight? Which error has nothing to do with it?
4. One of tonight's errors is the cause and the others follow from it. Which?
5. The line before it isn't an error. What does it tell you?
6. The machine belongs to Ken. Write him five lines. You repair nothing yourself.

Such a log often lies on a machine without a window. There you type the same search, as in the video: `wc -l night.log`, `tail -n 3 night.log` and `grep -n " error " night.log`, in the folder `log`. Try it once and compare.

Files: [`log/make_log.py`](../practice/log/make_log.py)

<details>
<summary>Open the solution when you have an answer of your own</summary>


There are 249267 lines. The editor counts one more, because it shows the empty place after the last line end. The search gives five:

```text
96729:2026-06-17 03:06:40 error station west: no answer, asking again
249264:2026-10-17 03:05:12 error can't write reading 312: no space left on device
249265:2026-10-17 03:05:13 error station north: file is cut, 77 readings missing
249266:2026-10-17 03:05:13 error summary not made: station north is incomplete
249267:2026-10-17 03:05:14 error stopped, 0 of 4 stations delivered
```

Line 249264 is tonight's first. The one from June solved itself that same night. After "no space left on device" the file is cut, so the summary can't be made, so nothing is delivered.

`tail -n 5 night.log` shows a warning right before it: the disk is 97 percent full. "warn" isn't "error", which is why the search passed over it.

For Ken, for example: "Weather machine, log night.log, 17 October, 03:05:12. First error: can't write reading 312, no space left on device; the disk was reported 97 percent full in the same second. Nothing was delivered. It needs free space, and I haven't deleted anything. When there is room, may I start tonight's run again, or will you?"

If your message begins with "stopped, 0 of 4 stations", Ken has to search for what you've already found.

</details>

[← 48. It fails at six in the morning](048-it-fails-at-six-in-the-morning.md) · [All videos](../README.md#the-videos) · [50. Reading only what is new →](050-reading-only-what-is-new.md)
