# 9. Why will SQL AVG not accept this rating column?

Ask a table questions · 6:55 · [watch the video](https://youtu.be/wSijWCU4aOQ)

The tool refuses to work out an average, and its message sounds like a locked door. Read word by word, it tells you which column is in the way and what to do about it.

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

Computer: `bus_trips` holds twelve bus trips. The column `minutes` is text, because the driver's tablet writes "No time" when it lost the signal.

1. Ask for `avg(minutes)` and find the one word in the message that names the trouble.
2. Repair the query: first the words "No time" become NULL, then the rest becomes a number.
3. How many trips is the average made of?
4. A colleague's average is 15.5. What did he do with "No time"?

<details>
<summary>Open the solution when you have an answer of your own</summary>


The word is VARCHAR, the tool's name for text. It says that it has no way to average text.

```sql
select avg(cast(nullif(minutes, 'No time') as integer)) as average,
       count(nullif(minutes, 'No time')) as known,
       count(*) as trips
from bus_trips
```

```text
average | known | trips
23.25 | 8 | 12
(1 row)
```

The eight known trips add up to 186 minutes, and 186 divided by 8 is 23.25. Your colleague divided the same 186 by all twelve trips and got 15.5. He wrote a zero for "No time". A bus that took no minutes at all would have arrived before it left. The tablet didn't say zero, it said that it doesn't know.

`cast` alone, without `nullif`, stops with "Could not convert string 'No time'". That is the second message on the way, and it means you're halfway there.

</details>

[← 8. How does SQL COUNT handle two clinics with NULL ratings?](008-how-does-sql-count-handle-two-clinics-with-null-ratings.md) · [All videos](../README.md#the-videos) · [10. Will the same SQL query give the same first line without ORDER BY? →](010-will-the-same-sql-query-give-the-same-first-line-without.md)
