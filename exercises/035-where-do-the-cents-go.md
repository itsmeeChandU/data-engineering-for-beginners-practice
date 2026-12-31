# 35. Where do the cents go?

Money, and work that runs every night · 5:58 · [watch the video](https://youtu.be/mebC4Rf2s3w)

Two people add up the same fees and end one cent apart. Neither made a mistake. You do both sums with your own hand, and write down in one sentence where the rounding happens from now on.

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

Computer: A stand sells three things with 7 percent tax. The prices are 1.50, 2.50 and 4.50.

1. Work out the tax for each price, round it to whole cents, halves up, and add the three.
2. Add the three exact taxes and round once.
3. The till prints a receipt after every single sale and keeps the tax it printed. Which of the two sums matches the money in the drawer? Write the rule in one sentence.
4. Check both sums with a query.

<details>
<summary>Open the solution when you have an answer of your own</summary>


Exact taxes: 0.105, 0.175 and 0.315. Rounded one by one: 0.11 + 0.18 + 0.32 = 0.61. Added first: 0.595, rounded once: 0.60.

```sql
select sum(round(price * 0.07, 2)) as each_one, round(sum(price * 0.07), 2) as once
from (values (1.50::decimal(4, 2)), (2.50), (4.50)) as sales(price)
```

```text
each_one | once
0.61 | 0.60
(1 row)
```

The drawer holds 61 cents, because each customer paid a rounded tax. So: "Tax is rounded to whole cents for each sale, halves up, and a total is the sum of these rounded amounts."

The other rule isn't wrong in itself. If one customer had bought all three things on one receipt, 0.60 would have been printed. What matters is that the rule follows how the money moved, and that it's written where the next person looks.

If you got 0.60 both times, look at 0.105. Halves up makes 0.11 of it.

</details>

[← 34. A payment's journey](034-a-payments-journey.md) · [All videos](../README.md#the-videos) · [36. Which step waits for which? →](036-which-step-waits-for-which.md)
