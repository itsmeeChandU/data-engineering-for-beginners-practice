# 26. How do you put new rows into a table with SQL INSERT?

Two tables · 3:36 · [watch the video](https://youtu.be/3APtxyt_FV4)

Until now you asked questions of tables that others had filled. Here you make a small one, put two rows in, and run the same line again. The table does what it's told, and that's the problem.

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

Computer: A market stall wants a table of its sales. Make it in the query tool, with your own numbers in place of the ones here if you like:

```sql
create table stall (day date, sale_no integer, euros decimal(6, 2))
```

1. Count the rows. Then write one INSERT that puts two sales into the table, and count again.
2. Before you run the same INSERT a second time: what will the count say, and what will `count(distinct sale_no)` say?
3. Swap two values inside the brackets, the sale number and the euros, with a sale of 7.50. What does the table hold now?

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
insert into stall values
  (date '2026-05-09', 1, 7.50),
  (date '2026-05-09', 2, 3.00)
```

```text
insert: 2 rows
```

The table had 0 rows and has 2. After the same INSERT once more:

```sql
insert into stall values
  (date '2026-05-09', 1, 7.50),
  (date '2026-05-09', 2, 3.00)
```

```sql
select count(*), count(distinct sale_no)
from stall
```

```text
count_star() | count(DISTINCT sale_no)
4 | 2
(1 row)
```

Four rows, two sales. The table can't know that you meant the same two.

Swapped, `(date '2026-05-09', 7.50, 3)` goes in without a complaint:

```sql
insert into stall values (date '2026-05-09', 7.50, 3)
```

```sql
select *
from stall
order by sale_no desc
limit 1
```

```text
day | sale_no | euros
2026-05-09 | 8 | 3.00
(1 row)
```

The values are taken in the order of the columns. 7.50 had to become a whole number and turned into 8, so there is now a sale number 8 for 3.00 euros that nobody made. To start again, type `drop table stall`.

</details>

[← 25. Now you: two tables](025-now-you-two-tables.md) · [All videos](../README.md#the-videos) · [27. What do they really need? →](027-what-do-they-really-need.md)
