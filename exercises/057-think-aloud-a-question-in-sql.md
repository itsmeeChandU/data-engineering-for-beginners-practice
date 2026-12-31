# 57. Think aloud: a question in SQL

Show what you can do · 5:42 · [watch the video](https://youtu.be/vdUaPN34Q4M)

An interviewer shows a small table and asks for the best day and the average. The hands want to type. Three questions first, about a tie, a missing value and a missing row, and the query afterwards is the easy part.

**Who you hear:** Maya, your teacher; George, interviewer. All voices are made by a computer.

## The question at the end of the video

<details>
<summary>Open the answer</summary>


For example:

1. **A tie:** if two drivers are equally fast, do you want to see both?
2. **A missing value:** some deliveries may have no minutes. Shall I leave them out, or can somebody find the times?
3. **A missing row:** a driver may not be in the table at all. Did that person not drive, or is something missing?

A fourth one is worth asking here: does "fastest" mean the one shortest delivery, or the best average?

</details>

## Do it yourself

Paper: George asks: "Who is our fastest driver, and how long does a delivery take on average?" This is all he shows you, and the table is invented.

| Driver | Order | Minutes |
|---|---|---|
| Ana | 1 | 22 |
| Ana | 2 | 30 |
| Bo | 3 | 22 |
| Bo | 4 | |
| Cy | 5 | 26 |

He has four drivers. The fourth is called Dee.

1. Write three questions to George before you type anything.
2. For each question, say how the answer changes the result.
3. George says: "Both if they're equal, leave out what isn't known, and Dee was ill." Work out his two answers on paper.
4. Say aloud, in half a minute, what you'd tell him, including what the numbers don't show.

<details>
<summary>Open the solution when you have an answer of your own</summary>


Three good questions: "If two drivers are equally fast, do you want both?" "Order 4 has no time. Was it never delivered, or did nobody write it down?" "Dee isn't in the table. Did she not drive, or are her deliveries missing?"

The first decides between one name and two, since Ana and Bo both have a 22. The second decides whether order 4 stays out of the average. The third decides whether the whole table can be trusted.

His answers: Ana and Bo, with 22 minutes each. The average is (22 + 30 + 22 + 26) / 4 = 25 minutes, over four of five deliveries.

Another honest reading of "fastest" is the best average for each driver: Bo 22, Cy 26, Ana 26. If you noticed that and asked about it, that was the best question of all.

Aloud, perhaps: "Ana and Bo share the fastest delivery, 22 minutes. On average it's 25, over four deliveries with a known time. One time is missing, and with one or two trips for each driver I wouldn't rank anybody yet."

</details>

[← 56. A column gets a new name](056-a-column-gets-a-new-name.md) · [All videos](../README.md#the-videos) · [58. From a story to tables →](058-from-a-story-to-tables.md)
