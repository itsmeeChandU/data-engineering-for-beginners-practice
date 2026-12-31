# 7. Do two matching names mean duplicate records in SQL?

Ask a table questions · 5:25 · [watch the video](https://youtu.be/71Lb4yZ67T0)

Femi stands on the guest list twice, and so does Anna. Only one of the two is a mistake. You find the real double with a query, and learn what to check before anything is crossed out.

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

Computer: The table `library_cards` lists the cards of a small library. Every reader has one card with a number of its own.

1. Read the nine rows with your eyes. Which row shouldn't be there?
2. Write a query that finds repeated card numbers. It should show the number and how often it occurs.
3. Do the same with the names. What would have gone wrong if you had cleaned the list by name?
4. Before somebody deletes a row, what do you want to see?

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
select card, count(*)
from library_cards
group by card
having count(*) > 1
```

```text
card | count_star()
304 | 2
(1 row)
```

By name you get three piles of two: Bruno, Clara and Dimitri. Cleaning by name would have thrown out a Bruno and a Clara who have cards of their own, 302 and 308, 303 and 305. Two readers may share a name. Two cards may not share a number, because the number was made to tell them apart.

Before deleting: the two rows in full, side by side.

```sql
select *
from library_cards
where card = 304
```

```text
card | name
304 | Dimitri
304 | Dimitri
(2 rows)
```

They agree in every column, so taking one away loses nothing. Had the second row said another name, you would have asked the library first.

</details>

[← 6. SQL GROUP BY, from zero](006-sql-group-by-from-zero.md) · [All videos](../README.md#the-videos) · [8. How does SQL COUNT handle two clinics with NULL ratings? →](008-how-does-sql-count-handle-two-clinics-with-null-ratings.md)
