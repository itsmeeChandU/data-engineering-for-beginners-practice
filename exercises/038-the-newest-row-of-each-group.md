# 38. The newest row of each group

Money, and work that runs every night · 6:00 · [watch the video](https://youtu.be/ypzgHLcOakc)

Which exchange rate is the newest for each currency? You ask for it, and max gives you two true numbers that never belonged together. Numbering the rows inside each group keeps every row whole.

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

Computer: The table `addresses` holds every address that three customers ever had. Letters go to the newest one.

1. Try `max(street)` and `max(since)` for each customer. For whom would the letter go to the wrong house?
2. Number each customer's rows, newest first, and keep number one.
3. Look at all of Xenia's rows. What did row_number decide for you, and how sure is it?
4. Write a query that finds every customer for whom this can happen.

<details>
<summary>Open the solution when you have an answer of your own</summary>


With the two max, Vera gets Mill Lane 4 and the date of Harbour Street 11: the later letter of the alphabet beside the later date. Xenia gets Park View 8, where she lived until 2025.

```sql
with numbered as (
  select customer, street, since,
         row_number() over (partition by customer order by since desc, street) as n
  from addresses
)
select customer, street, since
from numbered
where n = 1
order by customer
```

```text
customer | street | since
Vera | Harbour Street 11 | 2026-02-15
Wim | Station Road 2 | 2025-09-01
Xenia | Hill Road 3 | 2025-06-01
(3 rows)
```

Xenia has two rows with the same date, Hill Road 3 and Hill Road 30. Without a second rule, either could come first. With `street` as the second rule the answer is at least the same every time. It isn't more true: one of the two is probably a typing mistake, and only Xenia knows which.

```sql
select customer, since, count(*) as addresses
from addresses
group by customer, since
having count(*) > 1
```

```text
customer | since | addresses
Xenia | 2025-06-01 | 2
(1 row)
```

A list like this belongs on somebody's desk before the letters go out.

</details>

[← 37. Why does running a data load twice double the total?](037-why-does-running-a-data-load-twice-double-the-total.md) · [All videos](../README.md#the-videos) · [39. One row back →](039-one-row-back.md)
