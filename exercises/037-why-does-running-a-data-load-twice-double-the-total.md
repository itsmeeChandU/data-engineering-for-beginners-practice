# 37. Why does running a data load twice double the total?

Money, and work that runs every night · 5:32 · [watch the video](https://youtu.be/41ZzrpbL_sQ)

Eric has a quick idea: delete everything first, then load. It saves Monday and costs Tuesday. You build a load that takes out one day and writes it again in one go, and then you press it as often as you like.

**Who you hear:** Maya, your teacher; Eric, colleague at the next desk. All voices are made by a computer.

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

Computer: A car park sends one file a day: `loads/parking_2026-05-04.csv` with 26 slips, and `loads/parking_2026-05-05.csv` with 31. Make the table and load both days once.

```sql
create table parking (day date, slip integer, euros decimal(6, 2));
insert into parking select * from read_csv('loads/parking_2026-05-04.csv');
insert into parking select * from read_csv('loads/parking_2026-05-05.csv');
```

1. Count the slips and add up the euros for each day.
2. Run the line for 4 May once more. Say before you look what the two days show.
3. Write a load for 4 May that you can press as often as you like. Press it three times.
4. In your load, spell the file name wrong and press it. What does the table show for 4 May afterwards?

Files: [`loads/parking_2026-05-04.csv`](../practice/loads/parking_2026-05-04.csv), [`loads/parking_2026-05-05.csv`](../practice/loads/parking_2026-05-05.csv)

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
select day, count(*) as slips, sum(euros) as euros
from parking
group by day
order by day
```

```text
day | slips | euros
2026-05-04 | 26 | 93.00
2026-05-05 | 31 | 105.00
(2 rows)
```

After the second press of the bare insert, 4 May has 52 slips and 186.00 euros, and the 5th is unchanged.

The load:

```sql
begin transaction;
delete from parking where day = date '2026-05-04';
insert into parking
select * from read_csv('loads/parking_2026-05-04.csv');
commit;
```

```sql
select day, count(*) as slips, sum(euros) as euros
from parking
group by day
order by day
```

```text
day | slips | euros
2026-05-04 | 26 | 93.00
2026-05-05 | 31 | 105.00
(2 rows)
```

One press or three, the answer stays. It even repaired the doubled day.

With a wrong file name the tool reports that no files were found, and that everything since BEGIN was undone. The 26 slips are still there. Without `begin transaction` and `commit` the delete would have stayed, and 4 May would be empty.

If the 5th disappeared, your `delete` had no `where`. That was Eric's idea.

</details>

[← 36. Which step waits for which?](036-which-step-waits-for-which.md) · [All videos](../README.md#the-videos) · [38. The newest row of each group →](038-the-newest-row-of-each-group.md)
