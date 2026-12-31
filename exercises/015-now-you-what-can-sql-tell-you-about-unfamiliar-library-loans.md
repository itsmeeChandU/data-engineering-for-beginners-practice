# 15. Now you: what can SQL tell you about unfamiliar library loans?

Ask a table questions · 6:16 · [watch the video](https://youtu.be/0uE96MmQvq8)

A library's list of loans that you've never seen, a question in everyday words, and an empty page. You plan the steps, write the query yourself and read out what each line of the answer means.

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

Computer: Start with an empty query box and the table `loans`. The question comes from the library: "How long do people keep films, branch by branch, and how sure can we be?"

1. Say your steps in plain words and write them down before you type.
2. Write the query with a named cleaning step. Show the average, how many returned films it is made of, and how many films were lent at all. Longest first.
3. Say aloud what the line for Old Town means.
4. The library wants to shorten the time for films in Hillcrest. What do you tell them?

Look at the solution only when your query runs, or when you've been stuck on the same line for ten minutes.

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
with returned as (
  select branch, item, cast(nullif(days, 'still out') as integer) as kept
  from loans
)
select branch, avg(kept) as average, count(kept) as came_back, count(*) as lent
from returned
where item = 'film'
group by branch
order by average desc
```

```text
branch | average | came_back | lent
Hillcrest | 5.0 | 2 | 2
Riverside | 4.0 | 2 | 2
Old Town | 2.0 | 1 | 2
(3 rows)
```

Old Town: two films were lent, one came back, and it was away for two days. The other one is still out. So the shortest average in the list belongs to the branch where half of the films are missing.

For Hillcrest the honest answer is that there are two loans. Five days is the middle of 4 and 6. Nobody should change a rule because of two films; ask for the lists of a few more months.

If the message says that the column item can't be found, your cleaning step left it out. A later step can only use what the step before it kept.

</details>

[← 14. Does this number ever repeat?](014-does-this-number-ever-repeat.md) · [All videos](../README.md#the-videos) · [16. Save points with Git →](016-save-points-with-git.md)
