# Solutions to mixed tasks 5

## 1. How far back?

```sql
select arrived_on - sold_on as days_late, count(*) as sales
from bakery_sales
group by days_late
order by days_late
```

```text
days_late | sales
0 | 24
1 | 1
2 | 1
3 | 1
10 | 1
(5 rows)
```

A reach of three days catches everything but one. For the tenth day you'd have to rewrite eleven days every night for a single row, and the next one may be twelve days late. So three days for the night, and a full compare once a week.

```sql
with shop as (
  select sold_on, sum(euros) as euros from bakery_sales group by sold_on
), copy as (
  select sold_on, sum(euros) as euros from bakery_copy group by sold_on
)
select s.sold_on, s.euros as shop, c.euros as copy
from shop s
left join copy c on c.sold_on = s.sold_on
where c.euros is distinct from s.euros
order by s.sold_on
```

```text
sold_on | shop | copy
2026-08-03 | 109.00 | 49.00
2026-08-05 | 87.00 | 52.00
2026-08-06 | 45.00 | 49.00
(3 rows)
```

The 9th is a Sunday, and both sides are empty for a good reason. Notice that this compare can't show a day that is missing on both sides. For that you need the list of days that should be there.

The names: sale 904 for 3 August, ten days late, 60.00; sale 903 for the 5th, three days late, 35.00; refund 902 for the 6th, two days late, -4.00. Together 91.00. If you told her "one sale of 91 is missing", she'd have searched for something that never existed.

Go back to: "Reading only what is new", "Later than you allowed for" and "The nightly job is green. Why is the data still missing?".

## 2. Who is still a member?

```sql
with numbered as (
  select *, row_number() over (partition by member order by line desc) as n
  from member_log
)
select member, plan
from numbered
where n = 1 and change <> 'delete'
order by member
```

```text
member | plan
Rosalind | basic
Tilda | basic
(2 rows)
```

Your colleague has Stefan too many, with the family plan. Stefan was deleted in line 507. Line 503 arrived after that, an old change, and his copy had nothing left that could have told him it was old.

Before line 506 Rosalind had the family plan, from line 504. A table of members only knows basic. The log knows both.

If he deletes Stefan by hand, the next late line brings him back, or brings back somebody else. The mark of the deletion has to stay in the copy, with its number, so that an older line can be recognised.

Go back to: "The row somebody deleted" and "The diary of a database".

## 3. One cent

```sql
select (select count(*) from shop_book) as shop_lines, (select sum(dollars) from shop_book) as shop,
       (select count(*) from card_book) as card_lines, (select sum(dollars) from card_book) as card
```

```text
shop_lines | shop | card_lines | card
6 | 190.00 | 6 | 190.01
(1 row)
```

She's right about both. Now line by line:

```sql
select coalesce(s.sale, c.sale) as sale, s.dollars as shop, c.dollars as card
from shop_book s
full outer join card_book c on c.sale = s.sale
where s.dollars is distinct from c.dollars
order by sale
```

```text
sale | shop | card
s-02 | 35.00 | NULL
s-05 | 42.00 | 42.01
s-07 | NULL | 35.00
(3 rows)
```

Three open lines. s-05 is one cent apart, which is probably a question of where somebody rounds. s-02 is only in the shop's book and s-07 only in the card company's.

Both say 35.00 on 28 September, so it's likely that this is one sale that was written down under two numbers. Likely isn't settled. Today you write: "s-02 and s-07, 35.00 each, perhaps the same sale, asked the card company", and the month closes with three open lines that have names. Or it closes with a cent that nobody understands, over a hole of 35 dollars on each side.

Go back to: "Two apart, forty-eight open" and "Where do the cents go?".

## 4. Everything is green

No. The line to read out is `02:00:04 warn harbour_2026-10-20.csv has 0 rows`. "finished OK" says that the program came to its end.

A check that starts from what should be there: for each of the three shops and yesterday, count the rows, and complain when a shop that was open has none.

The plan needs one more line: "A shop with 0 rows on an opening day rings the person on call, by name, no later than 6:15, even if the job says OK. The report waits, or goes out with a remark."

For the manager: "The numbers for 20 October are here for mill and tidewell. Harbour is missing: its file arrived empty. I've asked the shop for a new one and will write again by 9:00. Please don't compare today's total with yesterday's." If there's no remark in your message, she'll read a bad day at the harbour.

To Petra nothing is needed for a repair. Her machine did its work, and the empty file came from the shop. If you do write, write that. The mistake would be to ask her to run the load again, because the same empty file would be loaded again.

Go back to: "It fails at six in the morning", "A machine that isn't yours" and "The nightly job is green. Why is the data still missing?".

## 5. Kilos and grams

It prints a warning for nearly every parcel, since anything above 20 grams is now "too heavy". That is the lucky case, because somebody will complain before noon. A program that adds up the weight for the lorries is a thousand times wrong and quiet about it.

Tell the readers; add `weight_grams`; look who still reads `weight`; take it away; tell them that it's done. The looking comes right before the taking away, and a first time at the beginning doesn't hurt.

If a program still reads the old column, the date moves. Find the person: whose name stands in the program, who gets its results? A silent reader isn't a yes. If you can't find anybody after a while, that is a decision for you and your team together, with the date written down beforehand, and with a way to bring the column back.

Go back to: "A column gets a new name".
