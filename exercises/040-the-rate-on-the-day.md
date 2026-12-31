# 40. The rate on the day

Money, and work that runs every night · 6:11 · [watch the video](https://youtu.be/nmaPpKtqTnw)

Boots are sold in May and sent back in July, and today's rate is wrong for both days. You keep every rate with the days on which it was valid, and each order finds its own.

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

Computer: Grace raised the price of her boots twice. `boot_prices` has the day from which each price was valid, and `boot_orders` has four orders.

1. Give each price an end: the first day on which it was no longer valid. The newest one gets 9999-12-31.
2. Join every order to the price of its day.
3. Order 2103 was placed on 1 September, the day on which the price changed. Which price must it get? Which prices does it get if you write `between valid_from and valid_to`?
4. Write a test, right answer no rows, that finds any order with more than one price.

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
with prices as (
  select price, valid_from,
         coalesce(lead(valid_from) over (order by valid_from), date '9999-12-31') as valid_to
  from boot_prices
)
select o.order_no, o.day, p.price
from boot_orders o
join prices p on o.day >= p.valid_from and o.day < p.valid_to
order by o.order_no
```

```text
order_no | day | price
2101 | 2026-03-14 | 95.00
2102 | 2026-08-31 | 100.00
2103 | 2026-09-01 | 110.00
2104 | 2026-10-20 | 110.00
(4 rows)
```

`lead` fetches the next row's start, the way `lag` fetches the row before. `coalesce` puts the far-away date where there is no next row.

Order 2103 gets 110.00, the price that began that morning. With `between`, the last day counts as well, and the order fits the old price and the new one:

```sql
with prices as (
  select price, valid_from,
         coalesce(lead(valid_from) over (order by valid_from), date '9999-12-31') as valid_to
  from boot_prices
)
select o.order_no, count(*) as prices
from boot_orders o
join prices p on o.day between p.valid_from and p.valid_to
group by o.order_no
having count(*) > 1
```

```text
order_no | prices
2103 | 2
(1 row)
```

That query is the test from step 4 as well. Run on the good join it returns nothing. A sum over the bad join would have been 100.00 too high, and the other three orders look fine, which is why nobody would search.

</details>

[← 39. One row back](039-one-row-back.md) · [All videos](../README.md#the-videos) · [41. Now you: a load for every day →](041-now-you-a-load-for-every-day.md)
