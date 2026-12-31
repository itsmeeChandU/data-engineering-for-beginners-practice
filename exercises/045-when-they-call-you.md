# 45. When they call you

Data from outside · 5:38 · [watch the video](https://youtu.be/F_f5_VePQnA)

Sam pays once and his message arrives twice; Lea pays and nothing arrives. Messages from another company do both. You keep each payment number once, and find the silent one with the sender's own list.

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

Computer: Six messages from a card company lie in the table `messages`, in the order in which they arrived.

1. By eye: which message is a repeat? Two others look like one. Why aren't they?
2. Keep every payment number once and add up the dollars.
3. In the evening the card company sends its own list, `sender_list`. Which payment never reached you?
4. The company's list is complete. How do you get to the right day from here: by adding the missing one, or in some other way?

<details>
<summary>Open the solution when you have an answer of your own</summary>


The second 202, the coat, is a repeat: same number, same thing. The two belts for 30.00 are payments 203 and 204. Two people may buy the same belt.

```sql
with numbered as (
  select *, row_number() over (partition by payment_no order by arrived) as n
  from messages
)
select count(*) as payments, sum(dollars) as total
from numbered
where n = 1
```

```text
payments | total
5 | 237.50
(1 row)
```

All six rows would have made 377.50.

```sql
select s.payment_no, s.dollars
from sender_list s
left join messages m on m.payment_no = s.payment_no
where m.payment_no is null
```

```text
payment_no | dollars
206 | 75.00
(1 row)
```

Clearing the day and writing it again from the complete list is the better way. It gives six payments and 312.50, however many messages were lost or doubled, and you may do it twice. Adding number 206 by hand works today, and tomorrow somebody forgets.

If you ended with four payments, you kept each thing and amount once, and a real belt went with the copies.

</details>

[← 44. Your ticket runs out in the middle](044-your-ticket-runs-out-in-the-middle.md) · [All videos](../README.md#the-videos) · [46. Is the file finished? →](046-is-the-file-finished.md)
