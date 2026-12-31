# 51. Later than you allowed for

Keep it running · 5:24 · [watch the video](https://youtu.be/EkqcWCao7vc)

Go back a week, and one day a row comes that is eight days late. A longer reach only moves the problem. You compare every day once with the source, and each gap gets a name and an amount.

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

Computer: `kiosk_till` holds all of November, and `kiosk_copy` is our copy, made every night by a load that goes back two days.

1. Compare the euros of each day, starting from the till, and show only the days that differ. How many are there?
2. Would a plain `join` show them all? Try it.
3. Find the rows behind each difference. How late did they arrive?
4. The till says 1,347.00 for the month. Give every euro of the difference a name.
5. A colleague says: "Then we'll go back ten days, and it's solved." What do you answer?

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
with till as (
  select paid_on, sum(euros) as euros from kiosk_till group by paid_on
), copy as (
  select paid_on, sum(euros) as euros from kiosk_copy group by paid_on
)
select t.paid_on, t.euros as till, c.euros as copy
from till t
left join copy c on c.paid_on = t.paid_on
where c.euros is distinct from t.euros
order by t.paid_on
```

```text
paid_on | till | copy
2026-11-10 | 48.00 | 56.00
2026-11-22 | 90.00 | NULL
(2 rows)
```

Two days. `is distinct from` is like "not equal", and it also notices a gap where one side is empty. With `<>` the 22nd would be missing from your answer, and with a plain join as well: the copy has no row for it at all.

```sql
select t.row_no, t.paid_on, t.arrived_on - t.paid_on as days_late, t.euros
from kiosk_till t
left join kiosk_copy c on c.row_no = t.row_no
where c.row_no is null
order by t.paid_on
```

```text
row_no | paid_on | days_late | euros
k-refund-2 | 2026-11-10 | 6 | -8.00
k-party | 2026-11-22 | 5 | 90.00
(2 rows)
```

The copy holds 1,265.00. The difference is 82.00: 90.00 for a party on a Sunday, when the kiosk is closed, less a refund of 8.00. Had you compared only the totals of the month, you'd have looked for one row of 82 euros, and there is none.

To the colleague: ten days would have caught both of these. A row that is eleven days late is still possible, and then nobody looks, because everyone believes it's solved. Keep the short reach for every night and do the full compare once a week.

</details>

[← 50. Reading only what is new](050-reading-only-what-is-new.md) · [All videos](../README.md#the-videos) · [52. The diary of a database →](052-the-diary-of-a-database.md)
