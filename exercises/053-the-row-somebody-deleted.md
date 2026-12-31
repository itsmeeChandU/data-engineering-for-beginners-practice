# 53. The row somebody deleted

Keep it running · 5:39 · [watch the video](https://youtu.be/ZCro_146apY)

A test charge is deleted, and days later it is back in the numbers. Nobody created it again. A late line about it arrived, and your copy no longer knew that it was gone. You learn to remember a deletion.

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

Computer: The table `order_log` holds ten lines about five orders, in the order in which they arrived. The column `line` is the number the database gave them.

1. On paper: which orders should exist at the end, and in which state?
2. Number the lines of each order, newest first by `line`. Keep number one, and only then hide the orders whose newest line is a delete.
3. Do it the other way round: throw the delete lines out first, then number. What comes back?
4. The last line to arrive is an old one about o-14, delivered twice. Why doesn't it do any harm in step 2?

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
with numbered as (
  select *, row_number() over (partition by order_no order by line desc) as n
  from order_log
)
select order_no, state
from numbered
where n = 1 and change <> 'delete'
order by order_no
```

```text
order_no | state
o-11 | paid
o-13 | paid
o-15 | new
(3 rows)
```

Throwing the deletes out first:

```sql
with numbered as (
  select *, row_number() over (partition by order_no order by line desc) as n
  from order_log
  where change <> 'delete'
)
select order_no, state
from numbered
where n = 1
order by order_no
```

```text
order_no | state
o-11 | paid
o-12 | new
o-13 | paid
o-14 | new
o-15 | new
(5 rows)
```

The orders o-12 and o-14 were deleted, and here they are, new as on the first day. Without its delete line, the newest thing we know about o-12 is that it was created.

The repeated line about o-14 has number 6, and the delete has number 8. As long as the delete is among the numbered lines it wins, whenever the old line arrives. That is what remembering a deletion means: keep the mark, and hide the row only when somebody reads.

</details>

[← 52. The diary of a database](052-the-diary-of-a-database.md) · [All videos](../README.md#the-videos) · [54. Check before anybody reads →](054-check-before-anybody-reads.md)
