# 41. Now you: a load for every day

Money, and work that runs every night · 5:21 · [watch the video](https://youtu.be/z-Ku7X_9maw)

A bus company sends a file of tickets every day, and the editor is empty. You write the load yourself, press it twice for each day, and let two counts tell whether you got it right.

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

Computer: Write the whole load from an empty query box, without looking back. The files are in `loads`: `tickets_2026-03-02.csv`, `tickets_2026-03-03.csv` and `tickets_2026-03-04.csv`. The columns are ticket_id, day, route and price.

1. Make the table so that a second run doesn't stop on it.
2. Load each day, twice.
3. For each day, compare all tickets with different ticket numbers.
4. On Wednesday a corrected file for Tuesday arrives, `tickets_2026-03-03_corrected.csv`. Which line of your load changes, and which must not?
5. A colleague's load skips a day that is already in the table. What will his Tuesday say?

Files: [`loads/tickets_2026-03-02.csv`](../practice/loads/tickets_2026-03-02.csv), [`loads/tickets_2026-03-03.csv`](../practice/loads/tickets_2026-03-03.csv), [`loads/tickets_2026-03-03_corrected.csv`](../practice/loads/tickets_2026-03-03_corrected.csv), [`loads/tickets_2026-03-04.csv`](../practice/loads/tickets_2026-03-04.csv)

<details>
<summary>Open the solution when you have an answer of your own</summary>


For Tuesday:

```sql
create table if not exists tickets (ticket_id integer, day date, route integer, price decimal(5, 2));
begin transaction;
delete from tickets where day = date '2026-03-03';
insert into tickets
select * from read_csv('loads/tickets_2026-03-03.csv');
commit;
```

The same with the 2nd and the 4th, in two places each: the day in `delete` and the name of the file.

```sql
begin transaction;
delete from tickets where day = date '2026-03-02';
insert into tickets select * from read_csv('loads/tickets_2026-03-02.csv');
delete from tickets where day = date '2026-03-04';
insert into tickets select * from read_csv('loads/tickets_2026-03-04.csv');
commit;
```

```sql
select day, count(*) as tickets, count(distinct ticket_id) as different
from tickets
group by day
order by day
```

```text
day | tickets | different
2026-03-02 | 312 | 312
2026-03-03 | 287 | 287
2026-03-04 | 301 | 301
(3 rows)
```

For the corrected file only the file name changes. The day in `delete` stays Tuesday, the day that the file carries, and not Wednesday, the day it arrived.

```sql
begin transaction;
delete from tickets where day = date '2026-03-03';
insert into tickets select * from read_csv('loads/tickets_2026-03-03_corrected.csv');
commit;
```

```sql
select count(*) as tickets, count(distinct ticket_id) as different
from tickets
where day = date '2026-03-03'
```

```text
tickets | different
286 | 286
(1 row)
```

One ticket was refunded. The colleague's table still says 287, and it will say so for ever, because his load sees Tuesday and never opens the new file.

If one day shows twice as many tickets as different numbers, compare the date in your `delete` with the date inside the file.

</details>

[← 40. The rate on the day](040-the-rate-on-the-day.md) · [All videos](../README.md#the-videos) · [42. Ask another computer for data →](042-ask-another-computer-for-data.md)
