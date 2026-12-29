# Solutions to mixed tasks 1

## 1. The campsite's list

`wc -l mixed/campsite.csv` says 48. One of these lines is the header, so there are 47 rows. One row should be one booking.

```sql
select count(*) as lines, count(distinct booking) as bookings
from read_csv('mixed/campsite.csv')
```

```text
lines | bookings
47 | 46
(1 row)
```

46 bookings. Which one is there twice?

```sql
select *
from read_csv('mixed/campsite.csv')
where booking in (select booking from read_csv('mixed/campsite.csv') group by booking having count(*) > 1)
```

```text
booking | arrives_on | field | people
R129 | 2026-06-04 | Elm | 2
R129 | 2026-06-04 | Elm | 2
(2 rows)
```

The two rows agree in every column, so one of them can go. If the fields had been different, it might have been one family on two pitches, and then the owner would have to tell you. You can also find the number first and look at its rows with a second query; two small steps are as good as one.

People for each field, with the repeated row counted once:

```sql
select field, sum(people) as people
from (select distinct * from read_csv('mixed/campsite.csv'))
group by field
order by people desc, field
```

```text
field | people
Elm | 30
Oak | 29
Ash | 26
Fir | 23
(4 rows)
```

`sum` adds up a column, the way `avg` finds its average. The second rule after the comma settles a tie, should there be one tomorrow.

If you counted the repeated row twice, your total is one booking too high, and the file never gave you a warning.

Go back to: "Why does the terminal count one extra line in this CSV file?" and "Does this number ever repeat?".

## 2. The bread van

```sql
with clean as (
  select village, cast(nullif(loaves, 'shut') as integer) as loaves
  from bread_van
)
select village, avg(loaves) as average, count(loaves) as known, count(*) as stops
from clean
group by village
order by average desc, village
```

```text
village | average | known | stops
Crane | 41.0 | 1 | 2
Brook | 27.0 | 4 | 5
Alder | 15.0 | 4 | 5
Dene | 7.0 | 4 | 4
(4 rows)
```

"Dene sells least: about 7 loaves a stop, over four stops." That isn't nothing. "At the one stop in Crane that we know of, 41 loaves were sold." That isn't the best village, it is one good day.

The 0 in Dene stays. The shop front was open, and nobody bought. "shut" means that nothing could be sold, so we know nothing about the demand. If your Dene shows 9.33, you threw the zero out together with the words.

Any number of stops can be defended as long as you chose it first. With three, Crane leaves the ranking, and Brook leads with 27. The baker may still want to go to Crane twice next week. That is a good way of finding out, and no conclusion.

Go back to: "Why will SQL AVG not accept this rating column?", "Who does this hospital SQL AVG actually describe?" and "Who may be in the ranking?".

## 3. Five small troubles

- A: the comma between the two columns is missing, so `loaves` became a new name for `village`.
- B: the table writes Crane with a capital C, and letters are compared exactly.
- C: nothing in the query promises an order. `order by count(*) desc, village` does.
- D: nothing is equal to unknown, so it must be `is null`. And here even that finds nothing, because the column holds the word "shut", which is text and not an empty cell.
- E: a pile holds many different numbers of loaves, and one line has room for one. Take the column out, or ask for its sum.

E is harmless, since it stops you. A, B, C and D come back with an answer and no complaint, and C is right on some days. An answer that looks fine and isn't deserves more fear than a red message.

Go back to: "How can SQL SELECT show just hospital names and cities?", "Which hospitals will SQL WHERE keep?" and "Will the same SQL query give the same first line without ORDER BY?".
