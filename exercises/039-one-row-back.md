# 39. One row back

Money, and work that runs every night · 6:20 · [watch the video](https://youtu.be/HvMzKGfZlWg)

Every quarter has a rate, and the question is how much it moved since the one before. You let each row look at its neighbour, and find out that "before" means nothing until you say it.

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

Computer: Grace's sales from July to November stand in the table `grace_sales`, one row a month, in no particular order.

1. Write the query that puts beside each month how much more she sold than the month before. Write the order inside `over (...)` yourself.
2. Before you run it, point at the one cell that will be empty.
3. Grace says: "Put a zero there, it looks nicer." What would the zero claim?
4. October shows exactly 0.00. Is that the same kind of zero?

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
select month, sold, sold - lag(sold) over (order by month) as more_than_before
from grace_sales
order by month
```

```text
month | sold | more_than_before
2026-07-01 | 4210.00 | NULL
2026-08-01 | 3985.50 | -224.50
2026-09-01 | 4402.75 | 417.25
2026-10-01 | 4402.75 | 0.00
2026-11-01 | 5120.00 | 717.25
(5 rows)
```

July is empty. It is the first month in the table, so there is no row before it. A zero would say that she sold the same as in June, and about June we know nothing.

October's zero is a result: September and October both had 4,402.75. One is knowledge, the other a gap, and on paper they must not look the same.

The `order by` at the end sorts the screen. The one inside the brackets decides what "before" means. If your numbers looked wild, the inner one was missing, and each month was compared with whatever row happened to lie in front of it.

</details>

**Good to know:** The rates here say how many euros one dollar buys. In the video about the newest row of each group it was the other way round, dollars for one euro. When the number rises here, the dollar has gained.

[← 38. The newest row of each group](038-the-newest-row-of-each-group.md) · [All videos](../README.md#the-videos) · [40. The rate on the day →](040-the-rate-on-the-day.md)
