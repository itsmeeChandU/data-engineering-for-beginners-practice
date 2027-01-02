# 46. Is the file finished?

Data from outside · 5:24 · [watch the video](https://youtu.be/e4IEFYQWOvM)

At three minutes past two the file ends in a clean, whole line, and more than a hundred rows are still on their way. You learn to wait for the sender's own sign, and to check the number that stands in it.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

**Run it with a click.** In Visual Studio Code, open the folder `de-course`. On the left choose **Run and Debug**, the arrow with the small bug. In the list at the top, choose one of these lines and click the green arrow. The answer appears below, in the window's own terminal.

- **046 send_stock.py**
- **046 wait.py**

First time? [Run it with a click](../setup/run-it-with-a-click.md) shows each step with a picture.

<details>
<summary>The same, typed in a terminal</summary>

In the folder `de-course/arriving`:

```text
python send_stock.py
python wait.py
```

</details>

Computer: The programs are in `de-course/arriving`. The first plays a warehouse that copies its list slowly, the second is yours.

1. Run **046 send_stock.py**. While it runs, open `arriving/stock.csv` in the editor. It grows while you look. Press Ctrl and End, on a Mac Command and the arrow down: how many lines are there, and how many a few seconds later?
2. Open `arriving/wait.py` and look at `may_start`. When does it start now, and with how many lines?
3. Repair it. It may start only when the done file is there and its number fits your own count. Think of the header.
4. Start the warehouse again and, right after it, **046 wait.py**.
5. One night the done file says 300 and you count 280 lines. What should the program do?

Files: [`arriving/send_stock.py`](../practice/arriving/send_stock.py), [`arriving/wait.py`](../practice/arriving/wait.py)

<details>
<summary>Open the solution when you have an answer of your own</summary>


The count grows while you watch. The editor always shows one line more than the file has, the empty place after the last line end. As the program stands, it begins as soon as there is a single line.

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
