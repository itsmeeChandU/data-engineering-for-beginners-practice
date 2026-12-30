# 1. What does a data engineer do when a total is suddenly twice as high?

Meet the data · 6:28 · [watch the video](https://youtu.be/dwsAp6ZZZ-A)

Rosa's bakery sold what it sells on any Tuesday, and the screen says twice as much. You follow the number back to the place where the rows are kept, and see what a data engineer is there for.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

Paper: It happens again at Rosa's sister's flower shop, and this time it's worse. On Saturday the shop sold 240 bunches for 1,416.00 euros. On Sunday morning the screen says 4,248.00 euros and 720 sales.

1. How many times too big is the total? What does that tell you about where to look first?
2. The sister says: "Maybe we had a very good day." Which of the two numbers on the screen helps you answer her?
3. Her son wants to start the copy once more "to repair it". What will the screen say afterwards?
4. Write to the sister, in two sentences she can read while she serves customers, why the total is wrong and what you'll do.

<details>
<summary>Open the solution when you have an answer of your own</summary>


4,248 divided by 1,416 is exactly 3. A good day gives a crooked number, and a total that is exactly two or three times too big points to rows that were copied two or three times. So you look into the table that the night copy fills.

The number of sales settles it: 720 is three times 240. Nobody sells every bunch three times over.

One more run adds the same 240 rows again, so the screen would say 5,664.00 euros and 960 sales. The copy only knows how to add. A repaired copy first takes the day's rows out and then writes them once.

A message that works, for example: "Saturday's sales were copied into the table three times, so the screen shows 4,248 euros where 1,416 is right. I'm taking the extra copies out this morning, and please don't start the copy again until I write to you." Yours may read quite differently. It needs the right number, and it mustn't sound as if the shop had lost money.

</details>

**Good to know:** Maya speaks here of a short course. The first page says which videos belong to the short way and which to the longer one.

[All videos](../README.md#the-videos) · [2. What does one row in a CSV file stand for? →](002-what-does-one-row-in-a-csv-file-stand-for.md)
