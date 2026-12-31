# 23. The number beside the rate

Two tables · 6:18 · [watch the video](https://youtu.be/kCP36GDANo0)

A report line for South Dakota says seventeen hospitals. The rate beside it was worked out from twelve. You take the line apart by hand, repair the count, and watch a state fall out of a ranking although its rate never changed.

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

Computer: The table `readmission_totals` has one row for each hospital: `patients`, and `back`, how many of them returned within thirty days. Some hospitals have no number in `back`. A colleague built this:

```sql
select state, count(*) as hospitals,
       round(100.0 * sum(back) / sum(patients), 2) as rate
from readmission_totals
where state in ('CT', 'MD', 'NM', 'UT', 'WV')
group by state
having count(*) >= 20
order by rate desc
```

1. Run it. Somebody will read "Utah, 32 hospitals, 11.2 percent". Check how many Utah hospitals have a number in `back`.
2. Repair the count. It stands in two places.
3. Before you run it: will a rate change? Will a state disappear?

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
select count(*) as listed, count(back) as with_number
from readmission_totals
where state = 'UT'
```

```text
listed | with_number
32 | 15
(1 row)
```

Only 15 of the 32 speak in Utah's rate. Repaired:

```sql
select state, count(back) as hospitals,
       round(100.0 * sum(back) / sum(patients), 2) as rate
from readmission_totals
where state in ('CT', 'MD', 'NM', 'UT', 'WV')
group by state
having count(back) >= 20
order by rate desc
```

```text
state | hospitals | rate
WV | 21 | 18.86
CT | 25 | 17.22
MD | 40 | 16.8
(3 rows)
```

No rate moved, because `sum` had left out the empty rows all along. Utah and New Mexico are gone: they have 15 and 13 hospitals with a number, and the rule asks for twenty.

People often repair the first `count` and forget the one behind `having`. Then the list shows Utah with 15 hospitals under a rule of twenty, and the first careful reader writes to you.

</details>

**Good to know:** The query adds up the six conditions of the readmissions file for each hospital. The sixth, the lung disease COPD, isn't named aloud.

[← 22. Two averages, two questions](022-two-averages-two-questions.md) · [All videos](../README.md#the-videos) · [24. What is typical? →](024-what-is-typical.md)
