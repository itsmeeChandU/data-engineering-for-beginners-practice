# 31. A promise about a file

Work that other people rely on · 7:08 · [watch the video](https://youtu.be/ojqC4BJPAPE)

Three promises about a hospital file are written so that a computer can check them. Two hold. The third breaks on eight rows of a carefully kept list, and you decide who has to change: the file or the promise.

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

Computer: Dele and Ruth drive samples between hospitals. The table `trip_log` has four rows: day, driver, hospital, miles.

1. Write three promises about this table, each as a query whose right answer is no rows. One of them should be: no hospital appears twice.
2. Predict which will hold, then run them.
3. One breaks. Look at the rows behind it and decide: change the log, or change the promise?
4. Write the better promise and run it.
5. Which mistake would none of your promises notice?

<details>
<summary>Open the solution when you have an answer of your own</summary>


Two that hold, as examples:

```sql
select * from trip_log
where day is null or driver is null
```

```text
day | driver | hospital | miles
(0 rows)
```

```sql
select * from trip_log
where miles <= 0 or miles >= 200
```

```text
day | driver | hospital | miles
(0 rows)
```

And the one that breaks:

```sql
select hospital, count(*)
from trip_log
group by hospital
having count(*) > 1
```

```text
hospital | count_star()
Bullock County Hospital | 2
(1 row)
```

Ruth went there on the 2nd and on the 4th. Two trips on two days, and the log is right. One row is one trip, so the promise was about the wrong thing. With the day in it:

```sql
select hospital, day, count(*)
from trip_log
group by hospital, day
having count(*) > 1
```

```text
hospital | day | count_star()
(0 rows)
```

None of them notices a trip that nobody wrote down, or 41 miles where it was 14. A promise checks the shape of what is there. And next month somebody may honestly drive to one hospital twice in a day; then you'll talk about the promise again.

</details>

**Good to know:** One building in the hospital list has two entries with two ID numbers. The number never repeats, so it still marks one entry each. "One row is one hospital" is therefore true for Medicare's entries, and not always for buildings.

[← 30. How can a data test notice hospitals that shouldn't be there?](030-how-can-a-data-test-notice-hospitals-that-shouldnt-be-there.md) · [All videos](../README.md#the-videos) · [32. A side line for a change →](032-a-side-line-for-a-change.md)
