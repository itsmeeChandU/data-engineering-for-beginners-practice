# 6. SQL GROUP BY, from zero

Ask a table questions · 8:06 · [watch the video](https://youtu.be/frcdGAWF6ME)

Emma's kitchen needs to know how many of each dish to cook. You sort the orders into piles, count each pile, and find out why no name fits on a pile of soup.

**Who you hear:** Maya, your teacher; Emma, runs the kitchen; Eric, your colleague. All voices are made by a computer.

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

Computer: Emma's question again, with hospitals.

1. Write a query that shows each city in Vermont once, with the number of its hospitals. Vermont has 17 hospitals; will the answer have 17 lines, more, or fewer?
2. Put `name` behind `city` in the first line and run it. Read the message aloud. What is the tool asking you?
3. Two questions: "Which hospitals are in Burlington?" and "How many hospitals does each city have?" Which one needs GROUP BY, and why doesn't the other?

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
SELECT city, count(*)
FROM hospitals
WHERE state = 'VT'
GROUP BY city
```

Sixteen lines, one for each city. One city has a pile of two, Brattleboro, and every other pile holds one hospital. That is why 17 became 16. Your lines may stand in another order than your neighbour's.

With `name` added, the tool answers that the column "name" must appear in the GROUP BY clause or must be part of an aggregate function. In plain words: Brattleboro is one line and has two names, so which one should be written there?

The first question wants the hospitals themselves, each on its own row. A WHERE keeps them, and nothing is put together. The second wants one number for many rows, and that number needs a pile to be counted.

</details>

[← 5. Which hospitals will SQL WHERE keep?](005-which-hospitals-will-sql-where-keep.md) · [All videos](../README.md#the-videos) · [7. Do two matching names mean duplicate records in SQL? →](007-do-two-matching-names-mean-duplicate-records-in-sql.md)
