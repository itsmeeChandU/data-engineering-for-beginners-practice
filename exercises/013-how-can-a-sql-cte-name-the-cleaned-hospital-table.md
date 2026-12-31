# 13. How can a SQL CTE name the cleaned hospital table?

Ask a table questions · 5:41 · [watch the video](https://youtu.be/KkBgaklJKMU)

One line of SQL with brackets three deep gives the right answer, and nobody wants to touch it. You cut it into steps, give each step a name, and get the same five states.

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

Computer: This query is right, and hard to read:

```sql
select line, round(avg(cast(nullif(minutes, 'No time') as integer)), 1) as average from bus_trips group by line order by average desc
```

1. Take the cleaning out and give it a name of its own, `clean`, with WITH. The rest should read from `clean`.
2. Run both. The answers have to be the same, line for line.
3. A colleague moves `order by` into the step `clean`, "so that it's sorted from the start". What does the final answer promise now?
4. Run `select * from clean` alone, as a new query. Why does it fail?

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
with clean as (
  select line, cast(nullif(minutes, 'No time') as integer) as minutes
  from bus_trips
)
select line, round(avg(minutes), 1) as average
from clean
group by line
order by average desc
```

```text
line | average
Green | 40.0
Blue | 22.0
Red | 20.0
(3 rows)
```

The long query gives the same three lines. Nothing new was calculated. Compare both answers every time you tidy a query; a rewrite that looks better and says something else is worse than the ugly one.

Sorting inside `clean` promises nothing for the end. Grouping makes new lines, and those come in no particular order. `order by` belongs to the last step.

The name lives as long as the one query that made it. On its own, the tool answers that a table with the name clean does not exist.

</details>

[← 12. Who may be in the ranking?](012-who-may-be-in-the-ranking.md) · [All videos](../README.md#the-videos) · [14. Does this number ever repeat? →](014-does-this-number-ever-repeat.md)
