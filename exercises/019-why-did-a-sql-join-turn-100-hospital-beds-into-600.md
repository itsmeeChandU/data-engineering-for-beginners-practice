# 19. Why did a SQL JOIN turn 100 hospital beds into 600?

Two tables · 6:13 · [watch the video](https://youtu.be/2NWqTpJlUpE)

One hundred beds stand on a hospital's card. After two tables are put together there are six hundred, and no message warned you. You count the matches first and know the size of the answer before you run it.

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

Computer: Three customers collect points: Ida has 10, Jonas 40, Kaya 70 (table `buyers`). The table `purchases` has seven rows: five by Ida, two by Jonas.

1. On paper: how many rows does the join on the name give? Who isn't in it?
2. What is the average of the points in `buyers`? Will the average after the join be higher or lower?
3. Run the join, then the average over it.
4. Write it so that every customer meets at most one line: count the purchases per name in a named step, then join. What is the average now, and is it the one you wanted?

<details>
<summary>Open the solution when you have an answer of your own</summary>


Seven rows: Ida matches five times and Jonas twice. Kaya has no purchase and drops out.

In `buyers` the average is (10 + 40 + 70) / 3 = 40. After the join it has to be lower, because Ida's 10 is written down five times and Kaya's 70 not at all.

```sql
select count(*) as lines, round(avg(b.points), 2) as average
from buyers b
join purchases p on p.name = b.name
```

```text
lines | average
7 | 18.57
(1 row)
```

With the counting done first:

```sql
with counted as (
  select name, count(*) as purchases
  from purchases
  group by name
)
select b.name, b.points, c.purchases
from buyers b
join counted c on c.name = b.name
order by b.name
```

```text
name | points | purchases
Ida | 10 | 5
Jonas | 40 | 2
(2 rows)
```

Now nobody is written twice, and the average of these two is 25. That still isn't 40, because Kaya is missing. The multiplying is repaired; the losing isn't. How to keep Kaya is the subject of "Which hospitals have no match in a SQL LEFT JOIN?".

</details>

[← 18. The same count on the real file](018-the-same-count-on-the-real-file.md) · [All videos](../README.md#the-videos) · [20. Which hospitals have no match in a SQL LEFT JOIN? →](020-which-hospitals-have-no-match-in-a-sql-left-join.md)
