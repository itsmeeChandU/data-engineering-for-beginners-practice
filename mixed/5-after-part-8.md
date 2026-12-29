# Mixed tasks 5

After the part "Keep it running". Five tasks: three at the computer, two on paper. It's a long page, so take it in two sittings. The solutions are in [solutions/5-after-part-8.md](solutions/5-after-part-8.md).

Everything here is invented.

## 1. How far back?

Computer. A bakery's sales are in `bakery_sales`, with the day they belong to and the day they arrived. `bakery_copy` is our copy. Its load runs every night and goes back one day. The shop is closed on Sundays.

1. Count how many sales arrived 0 days late, 1 day late, and so on.
2. How far back would you let the load reach? Which sales would it still miss?
3. Find every day on which the copy differs from the shop, with both amounts.
4. On 9 August the shop has no sales, and neither has the copy. Is that a finding?
5. The owner says that the two totals differ by 91 euros. Give her three names and three amounts.

## 2. Who is still a member?

Computer. A sports club keeps a log of changes, `member_log`. The lines didn't arrive in the order in which they were written; `line` is the number that counts.

1. Show the members who exist at the end, each with the plan.
2. A colleague applies each line as it arrives. Whom does he have too many, and why?
3. Which plan did Rosalind have just before line 506? Can the table of members tell you?
4. He proposes to repair his copy by deleting the extra person by hand. What happens the next time?

## 3. One cent

Computer. Here are a shop's own book and the card company's, for the last three days of September: `shop_book` and `card_book`. Both have six lines. The totals are one cent apart, and the bookkeeper wants to close the month.

1. Check what she says about lines and totals.
2. How many lines are really open? Name each one.
3. Two of the open lines have the same amount and the same day. What do you suspect? What do you do with them today?

## 4. Everything is green

Paper. A machine that belongs to somebody else, Petra, ran your load tonight. This is the log. It's 6:40, and at 7:00 the manager reads the numbers.

```text
02:00:01  info   start, 3 shops expected
02:00:04  warn   harbour_2026-10-20.csv has 0 rows
02:00:09  info   mill 388 rows
02:00:15  info   tidewell 1204 rows
02:00:15  info   finished OK
```

1. Is tonight's data complete? Which line would you read out on the telephone?
2. Which check would have found this without anybody reading a log? Describe it in one sentence.
3. Your plan says: "An error rings the person on call." Nobody was rung. Change the plan.
4. What does the manager get at 7:00? Write the message.
5. What do you write to Petra, if anything?

## 5. Kilos and grams

Paper. The table `parcels` has a column `weight`, in kilos. Three programs read it. The new scales deliver grams. A colleague proposes: "We keep the name, so nothing breaks."

1. One of the programs prints a warning for parcels above 20. What does it do on the first day?
2. Put the steps in the right order: take `weight` away; add `weight_grams` beside it; look who still reads `weight`; tell the readers what changes, from when and until when; tell them that it's done.
3. On the announced day one program still reads the old column. Its owner doesn't answer. What do you do?
