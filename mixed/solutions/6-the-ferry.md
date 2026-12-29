# Solution: the ferry

This is one way, with every number you should reach. Your queries may look different.

## 1. Before you type

One row in a file of crossings is one ticket for one trip. One row in `boats.csv` is one boat. One row in `prices.csv` is one price for one kind of ticket during one stretch of time, and the kind adult has two of them.

Questions that change the work:

- The file for 8 July has a header and nothing else. Did no boat go out, or was nothing sent?
- Do the corrected files replace the old ones, or are they added to them?
- Does a new price count from its first day on? Do children and cars have new prices too?
- Can one ticket be used for several trips?

A question like "which format do you want?" can wait. None of the numbers depends on it.

## 2. The door

For the 7th, a check for tickets that appear twice:

```sql
select ticket, count(*) as times
from read_csv('final/crossings_2026-07-07.csv')
group by ticket
having count(*) > 1
```

```text
ticket | times
9053 | 2
(1 row)
```

For the 9th, a check for boats that nobody knows:

```sql
select c.ticket, c.boat
from read_csv('final/crossings_2026-07-09.csv') c
left join read_csv('final/boats.csv') b on b.boat = c.boat
where b.boat is null
```

```text
ticket | boat
9085 | Tren
(1 row)
```

"Tren" is Tern with two letters exchanged. You could have guessed that, and the office's corrected file confirms it.

Two more checks belong to the door: every row carries the day that stands in the file's name, and every kind has a price on that day. All five files pass these.

The file of the 8th passes all of them. An empty list has no doubled ticket and no unknown boat. That's the hole in this kind of check, and step 4 closes it.

## 3. The load

```sql
create table if not exists crossings (ticket integer, day date, trip varchar, boat varchar, kind varchar);
begin transaction;
delete from crossings where day = date '2026-07-06';
insert into crossings select * from read_csv('final/crossings_2026-07-06.csv');
commit;
begin transaction;
delete from crossings where day = date '2026-07-07';
insert into crossings select * from read_csv('final/crossings_2026-07-07_corrected.csv');
commit;
begin transaction;
delete from crossings where day = date '2026-07-09';
insert into crossings select * from read_csv('final/crossings_2026-07-09_corrected.csv');
commit;
begin transaction;
delete from crossings where day = date '2026-07-10';
insert into crossings select * from read_csv('final/crossings_2026-07-10.csv');
commit;
```

```sql
select count(*) as lines, count(distinct ticket) as tickets
from crossings
```

```text
lines | tickets
175 | 175
(1 row)
```

After a second run of the whole box the two numbers are the same. If yours are 219 and 175, you loaded a corrected file beside the old one without clearing the day. A day may be loaded from the old file first and from the corrected one later; the `delete` takes care of it.

## 4. The calendar

```sql
with week as (
  select cast(unnest(generate_series(date '2026-07-06', date '2026-07-10', interval 1 day)) as date) as day
)
select w.day, dayname(w.day) as weekday, count(c.ticket) as tickets
from week w
left join crossings c on c.day = w.day
group by w.day
order by w.day
```

```text
day | weekday | tickets
2026-07-06 | Monday | 41
2026-07-07 | Tuesday | 38
2026-07-08 | Wednesday | 0
2026-07-09 | Thursday | 44
2026-07-10 | Friday | 52
(5 rows)
```

Wednesday is empty, and the office's answer says why: the ferry went, and the till was broken. So the zero isn't a zero. It's a day we know nothing about yet.

## 5. The answer

```sql
with prices as (
  select * from read_csv('final/prices.csv')
)
select c.day, count(*) as tickets, sum(p.euros)::decimal(8, 2) as euros
from crossings c
join prices p on p.kind = c.kind and c.day >= p.valid_from and c.day < p.valid_to
group by c.day
order by c.day
```

```text
day | tickets | euros
2026-07-06 | 41 | 445.00
2026-07-07 | 38 | 463.00
2026-07-09 | 44 | 475.00
2026-07-10 | 52 | 562.00
(4 rows)
```

```sql
with prices as (
  select * from read_csv('final/prices.csv')
)
select count(*) as lines, count(distinct c.ticket) as tickets, sum(p.euros)::decimal(8, 2) as euros
from crossings c
join prices p on p.kind = c.kind and c.day >= p.valid_from and c.day < p.valid_to
```

```text
lines | tickets | euros
175 | 175 | 1945.00
(1 row)
```

As many lines as tickets, and as many as in `crossings` alone. So no ticket found two prices, and none found nothing. With `between`, each adult ticket of 9 July would have been counted with both prices.

If all your days are a little too high up to Wednesday, you used the newest price for the whole week.

## 6. The message

For example:

> The crossings from 6 to 10 July, without Wednesday: 175 tickets, and the takings are in the table below, day by day.
> Wednesday, 8 July, is not in it. The till was broken, and I need the paper slips; until then please don't use the sum as the week's total.
> I used your corrected files for Tuesday (one ticket was in the first file twice) and Thursday (a boat's name was misspelt).
> Adult tickets count 8.00 until Wednesday and 9.00 from Thursday, 9 July.
> To let this run by itself I need three things from you: a sign that a file is complete, for example a second small file with the number of tickets; the days on which the ferry doesn't sail; and a name and a number for the evenings on which a file is missing or doesn't pass.

Compare yours point by point: does it say what is missing before somebody adds it up? Does it say what you changed, and why? Can the office answer it?

## Where to look again

| If this was hard | Go back to |
|---|---|
| finishing "one row is one" | "From a story to tables" |
| the questions before typing | "Think aloud: a question in SQL" |
| checks before anybody reads | "Check before anybody reads" |
| a load that can run twice | "Now you: load one small file safely, twice" |
| the empty Wednesday | "The nightly job is green. Why is the data still missing?" |
| the price of the day | "Which rate did they have that day?" and "The rate on the day" |

What you can do next: let your load run for a week of nights, on another machine if you can, and show your work to somebody who will ask questions.
