# 54. Check before anybody reads

Keep it running · 6:16 · [watch the video](https://youtu.be/pfYlvgwvcLM)

Yesterday's numbers are on the readers' screens, and today's file has one hospital twice. Nobody should see it before you do. You put new data into a back room, check it there, and open the door in one step.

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

Computer: A town publishes the hygiene scores of its kitchens, 1 to 5. Readers look at a view, and the view points at the last table that was found good:

```sql
create view report as select * from kitchen_scores_today
```

Three files wait in the folder `door`: `friday.csv`, `saturday.csv`, `sunday.csv`. The register of kitchens is the table `kitchens`.

1. Load Friday's file into a table `back_room`. Keep all columns as text with `read_csv('door/friday.csv', all_varchar = true)`.
2. Write two checks: no kitchen twice, and every kitchen in the register.
3. If both hold, point the view at a table with Friday's rows.
4. Do the same with Saturday and Sunday. Which file may pass? What do the readers see in the end?
5. What is wrong with Sunday's file, and what would have happened without `all_varchar = true`?

Files: [`door/friday.csv`](../practice/door/friday.csv), [`door/saturday.csv`](../practice/door/saturday.csv), [`door/sunday.csv`](../practice/door/sunday.csv)

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
create or replace table back_room as
select * from read_csv('door/friday.csv', all_varchar = true)
```

```sql
select count(*) as lines, count(distinct b.kitchen_id) as kitchens, count(*) - count(k.kitchen_id) as unknown
from back_room b
left join kitchens k on k.kitchen_id = b.kitchen_id
```

```text
lines | kitchens | unknown
4 | 4 | 0
(1 row)
```

Four lines, four kitchens, none unknown. Open the door:

```sql
create or replace table scores_friday as select * from back_room;
create or replace view report as select * from scores_friday
```

Saturday:

```sql
create or replace table back_room as
select * from read_csv('door/saturday.csv', all_varchar = true)
```

```sql
select count(*) as lines, count(distinct b.kitchen_id) as kitchens, count(*) - count(k.kitchen_id) as unknown
from back_room b
left join kitchens k on k.kitchen_id = b.kitchen_id
```

```text
lines | kitchens | unknown
5 | 4 | 0
(1 row)
```

Noodle Corner stands there twice, with a 4 and a 1. The file waits. Sunday:

```sql
create or replace table back_room as
select * from read_csv('door/sunday.csv', all_varchar = true)
```

```sql
select count(*) as lines, count(distinct b.kitchen_id) as kitchens, count(*) - count(k.kitchen_id) as unknown
from back_room b
left join kitchens k on k.kitchen_id = b.kitchen_id
```

```text
lines | kitchens | unknown
4 | 4 | 1
(1 row)
```

One kitchen is unknown: 418, which has lost its zero. It waits too, and the readers still see Friday:

```sql
select * from report order by kitchen_id
```

```text
kitchen_id | score
0412 | 4
0418 | 4
0425 | 5
0431 | 2
(4 rows)
```

That's an old report and a right one. Write the date on it, so that nobody takes it for Sunday's.

Without `all_varchar` the tool may take the ids for numbers and drop every zero in front. Then no kitchen would be found, and you'd have searched for the fault in the file.

Pointing the view straight at `back_room` is the trap here. The next file would be in front of the readers before its check.

</details>

[← 53. The row somebody deleted](053-the-row-somebody-deleted.md) · [All videos](../README.md#the-videos) · [55. Two apart, forty-eight open →](055-two-apart-forty-eight-open.md)
