# 55. Two apart, forty-eight open

Keep it running · 5:12 · [watch the video](https://youtu.be/EknuJjY5ekA)

Ten thousand payments, and the two totals differ by two lines. It would be easy to look for two. Line by line there are forty-eight, because what one side lacks hides what the other side lacks.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## The question at the end of the video

<details>
<summary>Open the answer</summary>


I'd put the **twenty-five** on top. Nobody can explain them yet, and Omar has to know that before he decides about the month. The twenty-three come next: they have a date and Ken's name, so somebody is already on them.

You can defend the other order, if the twenty-three need something from Omar this morning. What matters is that both piles are there, each with its dollars, and that the open one is called open.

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

Computer: `our_list` is what we recorded, `bank_list` is what the bank paid out.

1. Compare the number of lines and the dollars. How big does the problem look?
2. Lay the two lists side by side on the id, keeping both sides, with a `full outer join`. Give each row a name: matched, only ours, only theirs.
3. How many lines are open, and how many dollars are in them?
4. Two of the open lines have the same amount. Your colleague says: "That's one payment with a wrong number, forget it." What do you do?

<details>
<summary>Open the solution when you have an answer of your own</summary>


Eight lines against seven, 267.00 against 257.50. One line and 9.50 apart.

```sql
select coalesce(o.id, b.id) as id, o.dollars as ours, b.dollars as theirs,
       case when b.id is null then 'only ours'
            when o.id is null then 'only theirs'
            else 'matched' end as name
from our_list o
full outer join bank_list b on b.id = o.id
where o.id is null or b.id is null
order by id
```

```text
id | ours | theirs | name
p-104 | 30.00 | NULL | only ours
p-108 | 9.50 | NULL | only ours
p-109 | NULL | 30.00 | only theirs
(3 rows)
```

Three open lines with 69.50 dollars in them. The two of 30.00 cancel out in the totals, so only the 9.50 was visible. `coalesce` takes the id from whichever side has one.

Your colleague may be right: p-104 and p-109, the same amount, one on each side. It's a guess that can be checked. Ask the bank what stands behind p-109, and write "probably p-104, asked on" with the date beside it. If you cross both out today and he's wrong, a customer has paid for nothing and nobody is looking.

A `left join` from our list shows two open lines and never shows p-109. The question goes in both directions, so the join has to as well.

</details>

[← 54. Check before anybody reads](054-check-before-anybody-reads.md) · [All videos](../README.md#the-videos) · [56. A column gets a new name →](056-a-column-gets-a-new-name.md)
