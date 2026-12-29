# Mixed tasks 3

After the parts "Work that other people rely on" and "Money, and work that runs every night". Four tasks, two of them at the computer. Task 1 is the longest. The solutions are in [solutions/3-after-part-6.md](solutions/3-after-part-6.md).

Everything here is invented.

## 1. The rain gauge

Computer. A rain gauge sends one file a day. On the evening of 10 June came `practice/mixed/rain_sent_2026-06-10.csv`, on the evening of 11 June `practice/mixed/rain_sent_2026-06-11.csv`. Somebody wants to know every morning how much rain fell on each day.

1. Look into both files before you write anything. What does the second one hold?
2. From an empty box, write a load that can run twice. Load the first file, then the second, then the second once more.
3. Show the millimetres for each day, with the number of hours beside them.
4. Write one promise about the table, as a query whose right answer is no rows, that would have raised the alarm if your load had doubled a day.
5. The millimetres of 10 June are different after the second file. Is that a fault?

## 2. The electricity bill

Computer. `meter_readings` holds what a meter showed on the first of each month, and `power_prices` the price of a kilowatt hour, in cents. A flat share wants to know what each month cost.

1. What does one row of `meter_readings` stand for? Is it an amount of electricity?
2. Work out how much was used in January, February, March and April.
3. What did each month cost? A month pays the price that was valid on its first day.
4. What does your query show for May, and what do you tell the flat share about it?

## 3. "Tests are green again"

Paper. A colleague opens a pull request for the load of task 1. He writes: "The test was red all morning, so I repaired it." This is what changed:

```diff
 promise_hours.sql
 select day, count(*) from rain
 group by day
-having count(*) <> 24
+having count(*) > 48

 load_rain.sql
 begin transaction;
-delete from rain where day in (select day from new_file);
 insert into rain select * from new_file;
 commit;
```

1. Say what each of the two changes does.
2. Why is the test green now?
3. What do you think happened this morning before he changed anything?
4. Write your comment. He is proud of having found it alone.

## 4. Eight tickets

Paper. A choir sells 8 tickets for 12.50 dollars by card on a Saturday evening. For each payment the card company keeps 2.9 percent plus 30 cents, rounded to whole cents, halves up. On Monday it pays out the rest in one sum.

1. What do these three show on Saturday evening: the choir's cash book, the card company's balance for the choir, the choir's bank account?
2. Give every difference a name and an amount.
3. The choir's leader works out the fee herself: "8 times 12.50 is 100, 2.9 percent of that is 2.90, plus 8 times 30 cents, that's 5.30." She is two cents away from the card company. Who is wrong?
4. She asks you: "How much did the concert make?" What do you ask back?
