# 50. Reading only what is new

Keep it running · 5:32 · [watch the video](https://youtu.be/sYIv9xZ-ir8)

A refund belongs to the eighth and arrives on the tenth. A load that reads only today's rows never sees it. You let the load go back two days, and find out why it may do that without counting anything twice.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## The question at the end of the video

<details>
<summary>Open the answer</summary>


By comparing the two totals for days that are already past. Every night, or once a week, add up each of the last thirty days or so in the till and in your copy. A day that differs has changed since you read it, and you load that day again.

Looking further back only moves the edge. The comparison tells you when something fell over it.

</details>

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

Computer: A kiosk's till is the table `kiosk_till`. Each row has the day it belongs to, `paid_on`, and the day it arrived, `arrived_on`. Here is our copy as it stood after the night of 18 November:

```sql
create table my_copy as
select row_no, paid_on, euros
from kiosk_till
where arrived_on <= date '2026-11-18'
```

And this is tonight's load, for the 19th:

```sql
begin transaction;
delete from my_copy where paid_on = date '2026-11-19';
insert into my_copy
select row_no, paid_on, euros from kiosk_till
where paid_on = date '2026-11-19' and arrived_on <= date '2026-11-19';
commit;
```

1. Run both. Then compare the euros of 17 November in the copy and in the till.
2. Change the load so that it goes back two days. Two lines change. Run it.
3. Run it once more. Has anything doubled?
4. The till also has a refund for 10 November. On which night did it arrive, and would your load have caught it?

<details>
<summary>Open the solution when you have an answer of your own</summary>


After the first load, the 17th has 49.00 in the copy and 43.00 in the till. A refund of 6 euros belongs to the 17th and arrived tonight.

```sql
begin transaction;
delete from my_copy where paid_on between date '2026-11-17' and date '2026-11-19';
insert into my_copy
select row_no, paid_on, euros from kiosk_till
where paid_on between date '2026-11-17' and date '2026-11-19' and arrived_on <= date '2026-11-19';
commit;
```

```sql
select paid_on, count(*) as lines, sum(euros) as euros
from my_copy
where paid_on between date '2026-11-17' and date '2026-11-19'
group by paid_on
order by paid_on
```

```text
paid_on | lines | euros
2026-11-17 | 4 | 43.00
2026-11-18 | 3 | 59.00
2026-11-19 | 3 | 47.00
(3 rows)
```

A second run gives the same three lines. The load takes the three days out before it writes them again.

The `delete` and the `insert` need the same days. If only the `insert` reached back, the 17th would have been written twice.

The other refund, 8 euros for the 10th, arrived on the 16th, six days late. Two days back from the 16th is the 14th, so no night with this load ever sees it. How to find such a row is the question of "Later than you allowed for".

</details>

[← 49. A machine that isn't yours](049-a-machine-that-isnt-yours.md) · [All videos](../README.md#the-videos) · [51. Later than you allowed for →](051-later-than-you-allowed-for.md)
