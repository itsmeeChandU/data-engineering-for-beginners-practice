# 11. Who does this hospital SQL AVG actually describe?

Ask a table questions · 4:35 · [watch the video](https://youtu.be/AJoW8jeoXxY)

Utah comes out on top, and the number is correct. Then you look at who was counted, and the sentence "Utah has the best hospitals" needs a second half.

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

Computer: The table `bus_minutes` holds the twelve bus trips again. The cleaning is done: `minutes` is a number, or empty where the time is unknown.

1. For each line, show the average minutes, the number of trips with a known time, and the number of all trips.
2. The bus company wants to print: "The Green line takes 40 minutes on average." Rewrite the sentence so that it says whom it speaks for.
3. For which of the three lines would you print the average without a warning? Give your reason.

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
select line, avg(minutes) as average, count(minutes) as known, count(*) as trips
from bus_minutes
group by line
order by line
```

```text
line | average | known | trips
Blue | 22.0 | 3 | 4
Green | 40.0 | 1 | 4
Red | 20.0 | 4 | 4
(3 rows)
```

A fair sentence: "On the one Green trip of four that we have a time for, the bus took 40 minutes." That isn't an average of anything. It is one trip.

Red is the line you can print: all four trips are in it. Blue speaks for three of four, and it's worth asking whether the missing trip was a slow one. A tablet may lose its signal exactly where the bus stands still.

If your columns `known` and `trips` were equal everywhere, you wrote `count(*)` twice. The average speaks for `count(minutes)`.

</details>

[← 10. Will the same SQL query give the same first line without ORDER BY?](010-will-the-same-sql-query-give-the-same-first-line-without.md) · [All videos](../README.md#the-videos) · [12. Who may be in the ranking? →](012-who-may-be-in-the-ranking.md)
