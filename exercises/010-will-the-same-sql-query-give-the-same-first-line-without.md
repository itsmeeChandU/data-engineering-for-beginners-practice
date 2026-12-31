# 10. Will the same SQL query give the same first line without ORDER BY?

Ask a table questions · 5:25 · [watch the video](https://youtu.be/Ua8lmLcWYok)

The query gave California first yesterday, and the day before. George sees no reason to doubt it, and he names the test that would change his mind. You learn when an answer needs an order and what settles a tie.

**Who you hear:** Maya, your teacher; George, checks the figures before they go into a health charity's report. All voices are made by a computer.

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

Computer: Look at the first lines of `hospitals.csv` in the terminal, then ask in the query tool: which five cities have the most hospitals?

1. Write the query, biggest first, five lines.
2. The line for Houston says 31. Find out whether that is one city.
3. Repair the query so that a city is one place.
4. Do the unrated hospitals count here? Should they?

Files: [`data/hospitals.csv`](../practice/data/hospitals.csv)

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
select city, count(*) as hospitals
from hospitals
group by city
order by hospitals desc, city
limit 5
```

```text
city | hospitals
CHICAGO | 33
HOUSTON | 31
PHILADELPHIA | 24
COLUMBUS | 23
PHOENIX | 22
(5 rows)
```

Without `order by` you'd get five cities, and nothing in the query says which five. That is the reason it has to be there, even on days when the answer happens to look sorted.

```sql
select city, state, count(*) as hospitals
from hospitals
where city = 'HOUSTON'
group by city, state
order by hospitals desc
```

```text
city | state | hospitals
HOUSTON | TX | 28
HOUSTON | MS | 2
HOUSTON | MO | 1
(3 rows)
```

Three towns share one pile. A city needs its state beside it:

```sql
select city, state, count(*) as hospitals
from hospitals
group by city, state
order by hospitals desc, city, state
limit 5
```

```text
city | state | hospitals
CHICAGO | IL | 33
HOUSTON | TX | 28
PHOENIX | AZ | 22
PHILADELPHIA | PA | 21
DALLAS | TX | 19
(5 rows)
```

Columbus is gone from the list, because hospitals from ten states stood in that pile. In fifth place there is a tie: four cities have 19 each, and only the second rule, the name of the city, decided that Dallas is printed. Say so when you hand the list on.

`count(*)` counts rows, so hospitals without a rating are in. The question was about hospitals, not about ratings, so that's right.

</details>

[← 9. Why will SQL AVG not accept this rating column?](009-why-will-sql-avg-not-accept-this-rating-column.md) · [All videos](../README.md#the-videos) · [11. Who does this hospital SQL AVG actually describe? →](011-who-does-this-hospital-sql-avg-actually-describe.md)
