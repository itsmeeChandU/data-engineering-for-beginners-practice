# 24. What is typical?

Two tables · 7:02 · [watch the video](https://youtu.be/JD_-PteIbLw)

Seven people earn ordinary salaries, until one of them gets a million. The average salary jumps, and nobody else has a cent more. You compare the average with the one in the middle, and learn what a gap between them says.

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

Computer: The table `rents` holds the monthly rent of seven flats in one house. Six are ordinary, one is on the roof.

1. Look at the seven rows and guess: average and middle.
2. Ask for both, with the count beside them. The middle is called `median` in this tool.
3. How many of the seven flats cost more than the average?
4. The owner advertises a flat for 1,650 "below the average rent in this house". Is that true? What do you say to a friend who is looking for a flat?

<details>
<summary>Open the solution when you have an answer of your own</summary>


```sql
select round(avg(rent), 2) as average, median(rent) as middle, count(*) as flats
from rents
```

```text
average | middle | flats
1707.14 | 1200.0 | 7
(1 row)
```

One flat of seven costs more than the average, the one on the roof with 4,800. Six people pay less than "the average rent", which tells you that the word doesn't describe them.

The owner's sentence is true: 1,650 is below 1,707.14. It is also 200 more than any of the six ordinary flats. To the friend you'd say: "A typical flat there costs about 1,200, and this one would be the most expensive after the penthouse."

If you got 1,150 or 1,300 for the middle, you may have counted in the order of the letters, or left one out. Sort by rent and take the fourth of seven.

</details>

[← 23. The number beside the rate](023-the-number-beside-the-rate.md) · [All videos](../README.md#the-videos) · [25. Now you: two tables →](025-now-you-two-tables.md)
