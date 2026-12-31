# 18. The same count on the real file

Keep your work, and let a program repeat it · 7:07 · [watch the video](https://youtu.be/c1wDaO9Mm8E)

The same loop runs over more than five thousand real rows, on Emma's laptop instead of Maya's. It stops at once, and the reason is where Emma stands. Then two ways of counting have to give the same answer.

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

<details>
<summary>How to run this: open the query tool</summary>

First time? Do [Get ready](../setup/1-get-ready.md) once. It shows what to install. After that, each time:

1. Open the terminal. Mac: Command and space, type `terminal`, press Enter. Windows: Start menu, type `git bash`, press Enter.
2. Type `cd ~/de-course` and press Enter. Nothing is printed, and that's right.
3. Mac: type `python3 query.py`. Windows: type `python query.py`. Press Enter. Your browser opens the page below.
4. Type your query into the **Query box** and click **Run**. The answer appears under the button.

![The query tool: the tables on the left, the query box, the button Run, and the answer below it](../setup/query-tool.jpg)

Leave the terminal window open while you work. To stop, click into it and press Ctrl and C together. If something else appears, look at "What goes wrong most often" on the page [Get ready](../setup/1-get-ready.md#what-goes-wrong-most-often).

</details>

Computer: Your copy of the program is in `de-course/counting`, with the file it reads one folder deeper, in `data`.

1. In the terminal: `cd ~/de-course/counting`, then `python count.py` (on a Mac `python3 count.py`). What is the last line of the message?
2. Go to the folder where the file is and run the program from there: `cd data`, then `python ../count.py`.
3. Change the program so that it counts cities. The column has a slash in its name; copy it from the first line of the file.
4. Look for HOUSTON in what it prints. Then ask the query tool for the same number.
5. Both say the same. Does that prove that Houston in Texas has that many hospitals?

Files: [`counting/count.py`](../practice/counting/count.py), [`counting/data/hospitals.csv`](../practice/counting/data/hospitals.csv)

<details>
<summary>Open the solution when you have an answer of your own</summary>


The first run ends with `FileNotFoundError: [Errno 2] No such file or directory: 'hospitals.csv'`. The program looks in the folder where you stand, not in the folder where it lives. From `data` it works.

The changed line:

```python
        name = row["City/Town"]
```

HOUSTON has 31. In the query tool:

```sql
select count(*)
from hospitals
where city = 'HOUSTON'
```

```text
count_star()
31
(1 row)
```

Two different ways agree, so the counting is right. The question wasn't: 28 of the 31 are in Texas, two in Mississippi and one in Missouri. Equal answers prove that both counted the same thing. Whether it was the thing you meant, no second count can tell you.

A `KeyError: 'City'` means that the column is called something else in the file. The names in the program have to match the first line exactly, slash and capital letters included.

</details>

**Good to know:** The file for this program has the agency's own column names, State and City/Town, as on the screen. The file in de-course/data is the shorter one with five simple names. They hold the same hospitals.

[← 17. Counting with a list and a finger](017-counting-with-a-list-and-a-finger.md) · [All videos](../README.md#the-videos) · [19. Why did a SQL JOIN turn 100 hospital beds into 600? →](019-why-did-a-sql-join-turn-100-hospital-beds-into-600.md)
