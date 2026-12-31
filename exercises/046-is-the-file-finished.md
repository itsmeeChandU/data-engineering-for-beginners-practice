# 46. Is the file finished?

Data from outside · 5:24 · [watch the video](https://youtu.be/e4IEFYQWOvM)

At three minutes past two the file ends in a clean, whole line, and more than a hundred rows are still on their way. You learn to wait for the sender's own sign, and to check the number that stands in it.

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

Computer: You need two terminal windows, both in `de-course/arriving`. The first plays a warehouse that copies its list slowly, the second is your program.

1. In the first type `python send_stock.py`. While it runs, count twice in the second: `wc -l stock.csv`.
2. Open `wait.py` and look at `may_start`. When does it start now, and with how many lines?
3. Repair it. It may start only when the done file is there and its number fits your own count. Think of the header.
4. Start the warehouse again and, right after it, `python wait.py`.
5. One night the done file says 300 and you count 280 lines. What should the program do?

Files: [`arriving/send_stock.py`](../practice/arriving/send_stock.py), [`arriving/wait.py`](../practice/arriving/wait.py)

<details>
<summary>Open the solution when you have an answer of your own</summary>


The count grows while you watch. As the program stands, it begins as soon as there is a single line.

```python
def may_start(lines, done):
    """lines: how many lines stock.csv has now. done: the number in stock.done, or None if there is no such file."""
    return done is not None and lines - 1 == done
```

It waits, and then says something like this. The seconds depend on how quickly you were:

```text
20 s  301 lines, done file: 300  ->  start
```

301 lines, one of them the header, and 300 rows as announced.

With 280 lines and a 300 in the done file, the program waits and in the end tells a person. Something was lost on the way, or the number is wrong, and it can't know which. Loading 279 rows because "the sign is there" would make the sign worthless.

If yours never starts, you probably compared 301 with 300.

</details>

**Good to know:** The first count of 512 lines is made of the header, 510 whole rows and one row that was cut off in the middle.

[← 45. When they call you](045-when-they-call-you.md) · [All videos](../README.md#the-videos) · [47. The nightly job is green. Why is the data still missing? →](047-the-nightly-job-is-green-why-is-the-data-still-missing.md)
