# 8. How does SQL COUNT handle two clinics with NULL ratings?

Ask a table questions · 5:28 · [watch the video](https://youtu.be/LsZebaH9uhQ)

Two clinics have an empty box where a rating should be. Somebody proposes to write a zero there, so that it looks tidy, and you see what that would do to the count and to the average.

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

Computer: Seven people were asked how often they cycled last week. The table `survey` holds their answers: Ari 4, Bea nothing, Cem 0, Dora 5, Eli nothing, Fay 3, Gil nothing.

1. On paper: what do `count(*)`, `count(answer)` and `avg(answer)` give?
2. Run them in one query.
3. List the people who gave no answer.
4. Cem said 0. Explain to a colleague why he stays in the average and Bea doesn't.

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
select count(*), count(answer), avg(answer)
from survey
```

```text
count_star() | count(answer) | avg(answer)
7 | 4 | 3.0
(1 row)
```

Seven rows, four answers, and 4 + 0 + 5 + 3 = 12 shared by four people makes 3.

```sql
select person
from survey
where answer is null
```

```text
person
Bea
Eli
Gil
(3 rows)
```

Cem was asked and said: not once. That is knowledge. Of Bea we know nothing, and she may have cycled every day. If the three empty boxes became zeros, the average would fall from 3 to about 1.7, and the table would claim something that three people never said.

An empty answer to the second query usually means `where answer = null`. Nothing is ever equal to unknown, so no row says yes. It has to be `is null`.

</details>

[← 7. Do two matching names mean duplicate records in SQL?](007-do-two-matching-names-mean-duplicate-records-in-sql.md) · [All videos](../README.md#the-videos) · [9. Why will SQL AVG not accept this rating column? →](009-why-will-sql-avg-not-accept-this-rating-column.md)
