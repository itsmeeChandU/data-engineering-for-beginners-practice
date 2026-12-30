# 5. Which hospitals will SQL WHERE keep?

Ask a table questions · 6:11 · [watch the video](https://youtu.be/WOhR8qFGK3E)

Eight hospitals lie on the table, and a query asks each one the same question. You say who stays and who goes before the computer does, and you meet the answer with no rows in it.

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

Computer: Look at the table `sample` with `SELECT * FROM sample`. Then predict, on paper, how many rows each of these gives, and write the names down.

```text
A   SELECT name, city FROM sample WHERE state = 'OH'
B   SELECT name, city FROM sample WHERE name = 'MEMORIAL HOSPITAL'
C   SELECT name, city FROM sample WHERE state = 'Oh'
```

1. Run all three and compare.
2. Now the full table: write a query that shows the name and the city of the hospitals in Vermont, state VT. How many are there?

<details>
<summary>Open the solution when you have an answer of your own</summary>


A keeps one row, Good Samaritan in Cincinnati. Ohio County Hospital looks as if it belonged there, and its state column says KY. The question is asked of one column, and the name isn't that column.

B keeps two rows, in Logansport and in Belleville. The name is the same, and they are two hospitals.

C keeps none. `Oh` and `OH` are different letters for this tool. An answer with no rows isn't an error, so look at how the values are written before you believe that nothing is there.

```sql
SELECT name, city
FROM hospitals
WHERE state = 'VT'
```

Vermont has 17 rows. If you got a message about VT that isn't found, the quotation marks were missing: without them the tool looks for a column called VT.

</details>

[← 4. How can SQL SELECT show just hospital names and cities?](004-how-can-sql-select-show-just-hospital-names-and-cities.md) · [All videos](../README.md#the-videos) · [6. SQL GROUP BY, from zero →](006-sql-group-by-from-zero.md)
