# 60. Now you: load one small file safely, twice

Show what you can do · 4:44 · [watch the video](https://youtu.be/FftatjvF1rE)

An empty folder, a small file of temperatures, and a load that must not mind being run twice. You build it from nothing, press it again, and say what an unchanged count proves and what it leaves open.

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

Computer: This time the file is yours. Take something you can count today: the steps on your stairs, the buses that pass, the temperature outside, hour by hour.

1. In the folder `de-course`, make a file `my_numbers.csv` in your editor: a header `day,hour,value`, then at least eight rows for one day.
2. In the query tool write the whole load, from an empty box: table if it doesn't exist, delete the day, insert, all in one transaction.
3. Run it twice. Compare the count of rows with the lines of the file.
4. Write one test, right answer no rows: no hour appears twice.
5. Take one row out of the file and load again. What does the table hold?
6. Say in one sentence what the equal count doesn't prove.

<details>
<summary>Open the solution when you have an answer of your own</summary>


Yours will have other names. This one has eight rows for 9 May 2026 and stands in the box as a whole:

```text
create table if not exists my_numbers (day date, hour integer, value decimal(6, 1));
begin transaction;
delete from my_numbers where day = date '2026-05-09';
insert into my_numbers
select * from read_csv('my_numbers.csv');
commit;
```

And the test:

```text
select day, hour, count(*)
from my_numbers
group by day, hour
having count(*) > 1
```

The first run gives eight rows, and so does the second. `wc -l my_numbers.csv` says 9 with the header; if it says 8, your last line has no line break at the end, and that's harmless. After you take a row out of the file and load again, the table has seven. The load doesn't add, it makes the table say what the file says about that day.

An equal count proves that nothing was doubled and nothing got lost on the way. Whether 19 degrees was really 19, only somebody at the window can say.

If the table grew to 16, the day in your `delete` isn't the day in the file. If the second run stopped with "already exists", `if not exists` is missing.

When it works, there is one more thing to try: the larger piece of work at the end of the course, [the ferry](../mixed/6-the-ferry.md).

</details>

[← 59. Which rate did they have that day?](059-which-rate-did-they-have-that-day.md) · [All videos](../README.md#the-videos)
