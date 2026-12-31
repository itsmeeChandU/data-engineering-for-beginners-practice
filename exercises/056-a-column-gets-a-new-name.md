# 56. A column gets a new name

Keep it running · 6:02 · [watch the video](https://youtu.be/w2tr7lX3vlk)

A column gets a better name, and at seven in the morning somebody's report stops. Renaming takes one second. The part that needs care is telling people, keeping both names for a while, and taking the old one away last.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

Paper: In a library's table `loans` the column `days` will be called `days_kept`. Three people read it: Lena's weekly report, the program that writes reminder letters, and somebody whose name you don't know.

1. Write the first message: what changes, what stays, from when, until when, and a question back.
2. Write the second, for the week before the old name goes. Lena is on holiday.
3. Write the third, for the day after.
4. While you are at it, somebody proposes to store hours in place of days, "under the old name, so that nothing breaks". What happens to the reminder letters?

<details>
<summary>Open the solution when you have an answer of your own</summary>


First, for example: "From 4 May the table loans has a new column days_kept. It holds the same numbers as days. Until 31 May both are there, and after that days goes away. Do you read this table? Please answer with the name of your report or program, even if you've changed it already."

The question at the end is how you find the third reader. If nobody answers, look at who still uses the old name before you take it away; most databases can tell you.

Second: "On 31 May the column days will be removed. The reminder letters are changed. Lena's report isn't, and she's away until 3 June, so the date moves to 10 June. Anyone else?" Moving the date costs you a line. Keeping it costs Lena her first morning back.

Third: "days is gone since yesterday, days_kept has taken its place. If something looks strange, call me," with a number.

Hours under the old name break nothing that you can see. The letters go out after 21 "days" that are now 21 hours, so people get reminded of books they took home yesterday. A column that changes its meaning needs a new name, because an error message is the kinder of the two outcomes.

</details>

[← 55. Two apart, forty-eight open](055-two-apart-forty-eight-open.md) · [All videos](../README.md#the-videos) · [57. Think aloud: a question in SQL →](057-think-aloud-a-question-in-sql.md)
