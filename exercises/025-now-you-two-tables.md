# 25. Now you: two tables

Two tables · 6:36 · [watch the video](https://youtu.be/ClDLwFlXCII)

Eight orders, a stack of customer cards, and an owner who wants a name beside every order. You write the join yourself, and you prove with two counts that no order was lost and none doubled.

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

Computer: A bicycle workshop has ten repairs in `repairs` and its customers in `repair_customers`. The owner wants a list of all repairs with name and village, and the total in euros.

1. Look at both tables. Write a number at the top of your page: how many lines must the list have?
2. From an empty query box, write the join, then count the lines, the different repair numbers and the euros.
3. Repair the query until all three are right: your number twice, and 500 euros.
4. Two repairs have no name in your final list. Are they the same kind of problem?

<details>
<summary>Open the solution when you have an answer of your own</summary>


Ten repairs, so ten lines. A first join loses and doubles at the same time:

```sql
select count(*) as lines, count(distinct r.repair_no) as repairs, sum(r.euros) as euros
from repairs r
join repair_customers c on c.customer_no = r.customer_no
```

```text
lines | repairs | euros
11 | 8 | 630
(1 row)
```

Eleven lines for eight repairs. Mina has two cards, so her three repairs come twice, and repairs 5 and 8 found nobody. One card each and a left join put it right:

```sql
with cards as (
  select distinct customer_no, name, village
  from repair_customers
)
select count(*) as lines, count(distinct r.repair_no) as repairs, sum(r.euros) as euros
from repairs r
left join cards c on c.customer_no = r.customer_no
```

```text
lines | repairs | euros
10 | 10 | 500
(1 row)
```

Replace the first line by `select r.repair_no, c.name, c.village, r.euros` and you have the owner's list.

Repair 5 has no customer number at all; perhaps somebody paid in cash and walked on. Repair 8 has the number 27, and there is no card 27. That is a missing card or a typing mistake, and the owner can find out. Both look alike in the list, so tell her.

Had you checked only the number of lines, a table with one lost and one doubled repair would have passed. That's why there are two counts.

</details>

[← 24. What is typical?](024-what-is-typical.md) · [All videos](../README.md#the-videos) · [26. How do you put new rows into a table with SQL INSERT? →](026-how-do-you-put-new-rows-into-a-table-with-sql-insert.md)
