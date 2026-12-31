# 14. Does this number ever repeat?

Ask a table questions · 4:47 · [watch the video](https://youtu.be/aCJRkenzCf0)

Two counts in one line tell you whether something repeats. They don't tell you why, and a small cinema shows how two rows with one ticket number can both be right.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## The question at the end of the video

<details>
<summary>Open the answer</summary>


The two rows that share the ticket number, in full. Look at their seats. If the seats differ, it can be one ticket for two people, and nothing is wrong. If the seat is the same too, the same sale was probably written down twice.

The cinema's list is in your practice files, and the solution below shows what the rows say.

</details>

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

Computer: The cinema's list is the table `cinema`: six rows, with ticket number and seat.

1. Compare the count of rows with the count of different ticket numbers.
2. Find the number that repeats and look at its rows in full. Is it a printing mistake?
3. Somebody loads the list a second time by accident. What will the two counts say? Decide first, then answer: which of the two numbers tells you about the accident?
4. Which column, or which pair of columns, should never repeat in this list?

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
select count(*), count(distinct ticket_no)
from cinema
```

```text
count_star() | count(DISTINCT ticket_no)
6 | 5
(1 row)
```

```sql
select *
from cinema
where ticket_no = 4107
order by seat
```

```text
ticket_no | seat | kind
4107 | C5 | pair
4107 | C6 | pair
(2 rows)
```

Ticket 4107 is a pair ticket: one number, two seats next to each other. Nothing has to be repaired. The two counts said that something repeats, and only the rows could say what it was.

Loaded twice, the list has 12 rows and still 5 different ticket numbers. The first count grows, the second doesn't move. A person who watches only the second one never notices.

The seat shouldn't repeat, since a chair is sold once an evening. So here you'd count different seats, 6 of 6. One row in this list is one sold seat, and that sentence would have told you which column to check.

</details>

[← 13. How can a SQL CTE name the cleaned hospital table?](013-how-can-a-sql-cte-name-the-cleaned-hospital-table.md) · [All videos](../README.md#the-videos) · [15. Now you: what can SQL tell you about unfamiliar library loans? →](015-now-you-what-can-sql-tell-you-about-unfamiliar-library-loans.md)
