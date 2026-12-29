# Solutions to mixed tasks 3

## 1. The rain gauge

The second file holds two days: 10 June once more, with a changed value, and 11 June. The name of a file tells you when it was sent. What it carries is inside.

So the load may not take out "the day in the name". It has to take out every day that the file carries.

```sql
create table if not exists rain (day date, hour integer, mm decimal(4, 1));
begin transaction;
delete from rain where day in (select day from read_csv('mixed/rain_sent_2026-06-10.csv'));
insert into rain select * from read_csv('mixed/rain_sent_2026-06-10.csv');
commit;
```

```sql
begin transaction;
delete from rain where day in (select day from read_csv('mixed/rain_sent_2026-06-11.csv'));
insert into rain select * from read_csv('mixed/rain_sent_2026-06-11.csv');
commit;
```

```sql
select day, sum(mm) as mm, count(*) as hours
from rain
group by day
order by day
```

```text
day | mm | hours
2026-06-10 | 16.3 | 24
2026-06-11 | 10.2 | 24
(2 rows)
```

A second press of the second load changes nothing. If you wrote `delete from rain where day = date '2026-06-11'`, the 10th has 48 hours and 25.1 millimetres, the old day and the corrected one added up.

A promise that would have seen it:

```sql
select day, count(*)
from rain
group by day
having count(*) <> 24
```

```text
day | count_star()
(0 rows)
```

After the first file, 10 June had 8.8 millimetres, and now it has 16.3. That's a correction by the sender: hour 14 says 7.5. A load that skips days it already has would never have shown it. Tell the person who read 8.8 this morning.

Go back to: "Now you: a load for every day", "Why does running a data load twice double the total?" and "A promise about a file".

## 2. The electricity bill

One row is one look at the meter. The number is everything since the meter was put in, so the amount for a month is the difference between two rows.

```sql
with used as (
  select read_on as month, lead(kwh) over (order by read_on) - kwh as kwh
  from meter_readings
)
select u.month, u.kwh, p.cents_per_kwh, (u.kwh * p.cents_per_kwh / 100)::decimal(8, 2) as euros
from used u
join power_prices p on u.month >= p.valid_from and u.month < p.valid_to
order by u.month
```

```text
month | kwh | cents_per_kwh | euros
2026-01-01 | 440 | 30 | 132.00
2026-02-01 | 390 | 30 | 117.00
2026-03-01 | 310 | 34 | 105.40
2026-04-01 | 230 | 34 | 78.20
2026-05-01 | NULL | 34 | NULL
(5 rows)
```

`::decimal(8, 2)` is a short way to write a cast. `lead` looks one row ahead. With `lag` you get the same differences, one month further down: the row of 1 February would carry what was used in January. If your January is empty and your May costs 78.20 euros, that's what happened.

March pays 34 cents. The old price ended on 1 March, and the end isn't counted in. With `between`, March would have two prices and two lines.

May is empty. The next reading will come on 1 June. "May isn't known yet" is the answer, and not zero.

The four known months make 432.60 euros.

Go back to: "One row back" and "The rate on the day".

## 3. "Tests are green again"

The first change makes the promise deaf. Before, any day without exactly 24 hours was reported; now a day must have more than 48. The second takes the `delete` out of the load, so every repeated day is added a second time.

A day that is loaded twice has 48 hours, and 48 isn't more than 48. That's why it is green.

Probably a file came with hours missing, or with a changed day, and the test was right to be red. It was the messenger. Nobody has looked at the rain yet.

Your comment might go: "Thanks for looking into this so early. Before we change the test, can we see which day it complained about? I'd like to keep `<> 24`, because each day has 24 hours. And why did the delete go? Without it a corrected file adds a second copy of the day." It asks what he saw, and it says what you want to keep. "You broke the test" would be true and would teach him to ask nobody next time.

Go back to: "Your first pull request" and "A promise about a file".

## 4. Eight tickets

2.9 percent of 12.50 is 0.3625, and with 30 cents 0.6625, rounded 0.66. Eight times 0.66 is 5.28.

| Book | Saturday evening |
|---|---|
| Cash book | 100.00 |
| Card company owes the choir | 94.72 |
| Bank account | 0.00 |

From 100.00 to 94.72: card fee, 5.28. From 94.72 to 0.00: on its way until Monday, 94.72. Nothing is left over.

Nobody is wrong. She rounded once at the end, and the card company rounds each payment. Its way is the one the money takes, so the choir's rule should say: "The fee is rounded for each payment."

For the last question, something like: "What will you decide with it?" If she wants to know whether the hall was worth its rent, the rent belongs in the sum. If she wants to know how much she can spend on Sunday, the answer is nothing yet.

Go back to: "A payment's journey", "Where do the cents go?" and "What do they really need?".
