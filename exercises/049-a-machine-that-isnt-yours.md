# 49. A machine that isn't yours

Keep it running · 5:57 · [watch the video](https://youtu.be/y-BR3Z7-4KI)

The log has a million lines and the last one says "stopped". The machine belongs to Ken, not to you. You find tonight's first wrong line, tell cause from consequence, and write a message that he can act on.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

<details>
<summary>How to run this: open the terminal</summary>

First time? Do [Get ready](../setup/1-get-ready.md) once. It shows what to install. After that, each time:

1. Open the terminal. Mac: Command and space, type `terminal`, press Enter. Windows: Start menu, type `git bash`, press Enter.
2. Type `cd ~/de-course` and press Enter. Nothing is printed, and that's right.
3. Now type the lines of the task, one at a time, and press Enter after each. Where a line begins with `python`, a Mac needs `python3`.

If something else appears, look at "What goes wrong most often" on the page [Get ready](../setup/1-get-ready.md#what-goes-wrong-most-often).

</details>

Computer: In `de-course/log`, type `python make_log.py`. It writes `night.log`, the log of an invented weather service, too long for reading. Tonight is 17 October 2026.

1. How many lines are there, and what do the last three say? (`wc -l`, `tail -n 3`)
2. `grep` shows the lines that contain a word, and with `-n` their line numbers. Find all errors: `grep -n " error " night.log`
3. Which is the first wrong line of tonight? Which error has nothing to do with it?
4. One of tonight's errors is the cause and the others follow from it. Which?
5. The line before it isn't an error. What does it tell you?
6. The machine belongs to Ken. Write him five lines. You repair nothing yourself.

Files: [`log/make_log.py`](../practice/log/make_log.py)

<details>
<summary>Open the solution when you have an answer of your own</summary>


There are 249267 lines. The search gives five:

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
