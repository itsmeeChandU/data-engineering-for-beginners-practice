# 4. How can SQL SELECT show just hospital names and cities?

Ask a table questions · 5:41 · [watch the video](https://youtu.be/N34Pjg9O8lU)

Five columns stand in a hospital table and you want two of them. You write your first query, change one word at a time, and learn to recognise a forgotten comma.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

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

Computer: Start the query tool as on the page [Get ready](../setup/1-get-ready.md). This time take the table `quakes`. Its columns are id, time, place, mag and depth, and you counted its rows in the terminal.

1. Write a query that shows the place and the magnitude of every earthquake, place first.
2. Before you press Run: how many rows will come back?
3. Turn the two columns round.
4. Now take the comma out on purpose and run it. What is the column called, and what does it hold?

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
SELECT place, mag
FROM quakes
```

The tool says 2717 rows, and shows the first 200 of them. You asked for fewer columns and said nothing about rows, so every earthquake comes back.

With `SELECT mag, place` the magnitude stands on the left. The order of your words is the order of the columns.

`SELECT place mag` gives a single column. It's called mag, and it is full of places. The tool took the second word as a new name for the first column. There was no error, and that's what makes this one worth remembering: look at the heading and at what stands below it.

</details>

[← 3. Why does the terminal count one extra line in this CSV file?](003-why-does-the-terminal-count-one-extra-line-in-this-csv-file.md) · [All videos](../README.md#the-videos) · [5. Which hospitals will SQL WHERE keep? →](005-which-hospitals-will-sql-where-keep.md)
