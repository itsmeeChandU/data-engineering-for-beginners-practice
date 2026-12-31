# 12. Who may be in the ranking?

Ask a table questions · 6:03 · [watch the video](https://youtu.be/JnoQ8kLNyKI)

Two hospitals and one star each can put a place at the bottom of a list, or at the top. You draw a line for the smallest group before anybody sees the ranking, and then you live with it.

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

Computer: This time look at the lower end of the list. First write down the smallest number of rated hospitals you want to accept, with one reason. Then run the query.

```sql
with rated as (
  select state, cast(nullif(rating, 'Not Available') as integer) as stars
  from hospitals
)
select state, round(avg(stars), 2) as average, count(stars) as rated
from rated
group by state
order by average, state
limit 5
```

1. Which of the five may stay by your rule?
2. Add a line `having count(stars) >= 20` below `group by state`. Who is last now?
3. Move the line to 50. Who leaves?
4. Somebody from New Mexico asks why the line is suddenly at 50. What is an honest answer?

<details>
<summary>Open the solution when you have an answer of your own</summary>


The first list:

```text
state | average | rated
VI | 1.5 | 2
PR | 1.71 | 7
GU | 2.0 | 1
MS | 2.33 | 52
NM | 2.48 | 23
(5 rows)
```

The Virgin Islands have two rated hospitals and Guam has one. One patient survey more, one star less, and they would stand somewhere else. With 20 they are gone, and Puerto Rico with its seven too:

```sql
with rated as (
  select state, cast(nullif(rating, 'Not Available') as integer) as stars
  from hospitals
)
select state, round(avg(stars), 2) as average, count(stars) as rated
from rated
group by state
having count(stars) >= 20
order by average, state
limit 5
```

```text
state | average | rated
MS | 2.33 | 52
NM | 2.48 | 23
AL | 2.74 | 58
KY | 2.76 | 67
WV | 2.76 | 34
(5 rows)
```

Mississippi is last now, with 52 rated hospitals behind it. At 50, New Mexico leaves with its 23, and so does West Virginia with 34.

There is no honest reason for moving the line after you've seen the names. Twenty and fifty can both be defended. Choosing between them by looking at who disappears can't. If you do want to change it, change it for the next report and say so in this one.

The query begins with a step that has a name of its own. The next topic, "How can a SQL CTE name the cleaned hospital table?", explains how that works.

</details>

[← 11. Who does this hospital SQL AVG actually describe?](011-who-does-this-hospital-sql-avg-actually-describe.md) · [All videos](../README.md#the-videos) · [13. How can a SQL CTE name the cleaned hospital table? →](013-how-can-a-sql-cte-name-the-cleaned-hospital-table.md)
