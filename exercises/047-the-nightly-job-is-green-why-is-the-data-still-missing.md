# 47. The nightly job is green. Why is the data still missing?

Keep it running · 6:55 · [watch the video](https://youtu.be/-eM5V6YtB3Q)

Every night the log says OK, and one day of the week has no payments at all. The job ran to its end; that's all it ever promised. You write a check that starts from the calendar and not from the data.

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

Computer: A swimming pool counts its visitors in `pool_visits`. It is closed on Mondays. The week runs from Monday 4 May to Sunday 10 May 2026, and the loading job reported OK for every day.

1. Count the visits for each day. What do you see, and what don't you see?
2. Write the check that lists all seven days with their visits, and a zero where there are none. This gives you the seven days:

```sql
select cast(unnest(generate_series(date '2026-05-04', date '2026-05-10', interval 1 day)) as date) as day
```

3. Two days show a zero. Which one do you ask about?
4. Write `count(*)` in place of counting the visit number. What does the missing day say now, and why is that dangerous?

<details>
<summary>Open the solution when you have an answer of your own</summary>


A count by day gives five lines. The missing days aren't zero there, they are absent, and an absent line is easy to overlook.

```sql
with week as (
  select cast(unnest(generate_series(date '2026-05-04', date '2026-05-10', interval 1 day)) as date) as day
)
select w.day, dayname(w.day) as weekday, count(p.visit_no) as visits
from week w
left join pool_visits p on p.day = w.day
group by w.day
order by w.day
```

```text
day | weekday | visits
2026-05-04 | Monday | 0
2026-05-05 | Tuesday | 31
2026-05-06 | Wednesday | 44
2026-05-07 | Thursday | 28
2026-05-08 | Friday | 52
2026-05-09 | Saturday | 0
2026-05-10 | Sunday | 97
(7 rows)
```

Monday's zero is expected. Saturday's isn't: the pool was open, and Saturday is hardly the day on which nobody swims. Look at the job's log line for Saturday first, then at the file it read.

With `count(*)` Saturday says 1. The left join keeps the day as one row with an empty right side, and `count(*)` counts that row. A 1 looks like a quiet day, so a check meant to raise the alarm would have calmed everybody down.

</details>

**Good to know:** Two cafés appear in the later videos. Lina's, in this one, is closed on Sundays; the other one is closed on Tuesdays.

[← 46. Is the file finished?](046-is-the-file-finished.md) · [All videos](../README.md#the-videos) · [48. It fails at six in the morning →](048-it-fails-at-six-in-the-morning.md)
