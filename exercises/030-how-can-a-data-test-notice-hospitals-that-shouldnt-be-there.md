# 30. How can a data test notice hospitals that shouldn't be there?

Work that other people rely on · 6:00 · [watch the video](https://youtu.be/P4kiJR9yv9Q)

Twenty hospitals stand in the report and in no hospital list. You write the question that finds them, turn it into a test whose right answer is an empty screen, and let the load ask it every time.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

**Run it with a click.** In Visual Studio Code, open the folder `de-course`. On the left choose **Run and Debug**, the arrow with the small bug. In the list at the top, choose this line and click the green arrow. The answer appears below, in the window's own terminal.

- **030 query.py fresh**

First time? [Run it with a click](../setup/run-it-with-a-click.md) shows each step with a picture.

<details>
<summary>The same, typed in a terminal</summary>

In the folder `de-course`:

```text
python query.py fresh
```

</details>

Computer: The bicycle workshop again, tables `repairs` and `repair_customers`.

1. Write a test for this rule: every repair belongs to a customer we know. The right answer is no rows. Run it.
2. Write a second test: no repair number appears twice. Run it too.
3. Which of the two passed? Make the passed one fail on purpose, by putting repair 10 in a second time, and run it again.
4. The first test found something. Write what you would do this morning, in two sentences. "Delete the rows" is not on offer.

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
select r.repair_no, r.customer_no, r.euros
from repairs r
left join repair_customers c on c.customer_no = r.customer_no
where c.customer_no is null
order by r.repair_no
```

```text
repair_no | customer_no | euros
5 | NULL | 20
8 | 27 | 50
(2 rows)
```

```sql
select repair_no, count(*)
from repairs
group by repair_no
having count(*) > 1
```

```text
repair_no | count_star()
(0 rows)
```

The first failed and the second passed. Now break it:

```sql
insert into repairs values (10, 22, 65)
```

```sql
select repair_no, count(*)
from repairs
group by repair_no
having count(*) > 1
```

```text
repair_no | count_star()
10 | 2
(1 row)
```

A test that you've never seen fail is a test you know little about. Perhaps it has a typing mistake and would be empty for any table.

For the morning: "Repairs 5 and 8, together 70 euros, have no customer. I leave them out of the list for the letters, keep them in the total, and ask the workshop who brought these two bicycles." The money is real, so the rows stay.

To put the table right again, run `query.py fresh` after stopping the tool.

</details>

[← 29. A query that stays: your first dbt model](029-a-query-that-stays-your-first-dbt-model.md) · [All videos](../README.md#the-videos) · [31. A promise about a file →](031-a-promise-about-a-file.md)
