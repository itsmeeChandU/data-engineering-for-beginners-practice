# 52. The diary of a database

Keep it running · 6:13 · [watch the video](https://youtu.be/3-YSF9Mm9Nk)

The table remembers that a charge is captured, and nothing of how it got there. The database's own list of changes knows every step. You replay it on paper, line by line, and arrive where the table is.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

Paper: Five changes to one charge of 120 dollars have reached you, in this order. Each line carries the number that the database gave it.

| Line | What changed |
|---|---|
| 701 | created |
| 702 | captured: the money was taken |
| 902 | the customer disputes the payment; 20 are already refunded |
| 960 | dispute lost, everything refunded |
| 815 | 20 refunded |

1. Play them in the order of arrival. Write state, refunded and kept after each line. Where do you end?
2. Play them again in the order of their numbers. Where do you end now?
3. What was the state just after line 815? Could the table tell you that today?
4. Your colleague wants to sort by the time stamps in place of the numbers. When does that go wrong?

<details>
<summary>Open the solution when you have an answer of your own</summary>


By arrival, the last line you write down is 815: captured, 20 refunded, 100 kept. That is wrong by a hundred dollars.

By number:

| Line | State | Refunded | Kept |
|---|---|---|---|
| 701 | created | 0 | nothing taken yet |
| 702 | captured | 0 | 120 |
| 815 | captured | 20 | 100 |
| 902 | disputed | 20 | 100 |
| 960 | refunded | 120 | 0 |

After 815 the charge was captured with 100 kept. The table shows only the end, so it has forgotten this. The list of changes still knows.

Two changes can carry the same second, and then the time stamp doesn't say which came first. Clocks on two machines can differ as well. The number is given out by one counter, one after the other.

If you got 140 refunded, you added every amount you saw. Line 902 repeats the 20 that line 815 had already brought; it tells the state, it isn't a new refund.

</details>

**Good to know:** "Captured" means that the money was taken from the customer's card. The diary here is the database's own list of changes, not the log that a job writes about itself.

[← 51. Later than you allowed for](051-later-than-you-allowed-for.md) · [All videos](../README.md#the-videos) · [53. The row somebody deleted →](053-the-row-somebody-deleted.md)
