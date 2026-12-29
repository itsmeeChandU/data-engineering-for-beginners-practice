# Solutions to mixed tasks 2

## 1. A program that forgets

After the first row the paper says Oak. Then the program takes a new, empty sheet, and it says Elm alone; then another one, and it says Ash. The line `counts = {}` stands inside the loop, so every row begins a fresh sheet, and only the last one is printed.

```python
import csv

counts = {}
with open("campsite.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        field = row["field"]
        counts[field] = counts.get(field, 0) + int(row["people"])
print(counts)
```

It prints:

```text
{'Oak': 29, 'Elm': 32, 'Ash': 26, 'Fir': 23}
```

The query gives the same four numbers:

```sql
select field, sum(people) as people
from read_csv('mixed/campsite.csv')
group by field
order by field
```

```text
field | people
Ash | 26
Elm | 32
Fir | 23
Oak | 29
(4 rows)
```

They agree, and one is still too high. Booking R129 is in the file twice, and both ways of counting believed the file. Elm has 30 people and not 32. Two counts that agree prove that they counted the same rows. They can't see what is wrong with the rows.

Go back to: "Counting with a list and a finger" and "The same count on the real file".

## 2. The choir's money

There are seven rows in `choir_members`, and Iris is there twice with everything the same. So six lines. The fees add up to 100 euros, and the list may show at most that.

```sql
with members as (
  select distinct member_no, name, voice from choir_members
), paid as (
  select member_no, sum(euros) as euros from choir_fees group by member_no
)
select m.member_no, m.name, p.euros
from members m
left join paid p on p.member_no = m.member_no
order by m.member_no
```

```text
member_no | name | euros
1 | Greta | 20
2 | Hamid | 20
3 | Iris | 20
4 | Jan | NULL
5 | Greta | 20
6 | Kofi | NULL
(6 rows)
```

Six lines and six different numbers. Jan and Kofi haven't paid. The four amounts make 80, and 100 came in, so 20 are still without a name:

```sql
select f.receipt_no, f.name, f.euros
from choir_fees f
left join choir_members m on m.member_no = f.member_no
where m.member_no is null
```

```text
receipt_no | name | euros
76 | Lena | 20
(1 row)
```

Lena paid under the number 9, and no member has it. She may be new, or she may have left. The treasurer knows.

Hamid paid in two halves. That's why the fees are added up before the join; otherwise he would have two lines. The empty cells of Jan and Kofi mean that no payment was found. Here you may read that as zero euros, because the treasurer's receipts are complete. Write it as a zero only if you're sure of that.

Joined on the name, each of the two Gretas would have found two payments, hers and the other one's. Both would have seemed to pay 40.

Go back to: "Now you: two tables", "Why did a SQL JOIN turn 100 hospital beds into 600?" and "Same name, another hospital".

## 3. "Twelve days on average"

The nine numbers add up to 108, and 108 / 9 is 12. The sum is right.

A patient would expect about 6 days, the one in the middle. Eight of nine practices are below the average, and one with 60 pulls it up.

Forty were asked and nine answered. The average speaks for nine. Perhaps the busy ones didn't have time to answer, and then even 6 is too friendly.

Below 12, and by a lot. Counted patient by patient, the 60 days are ten voices among 810. If you want the number: 48 days times 100 patients is 4,800, and 600 come from the slow practice, together 5,400 for 810 patients, which is about 6.7.

For the paper, for example: "At a typical practice patients wait about 6 days. Nine of 40 practices answered; at one of them it takes 60." Yours may differ. It needs the nine, and it mustn't let the 60 speak for everyone.

Go back to: "What is typical?", "Two averages, two questions" and "The number beside the rate".

## 4. What is in the file?

| | File | Newest save point |
|---|---|---|
| 1 | 10 | 10 |
| 2 | 12 | 10 |
| 3 | 12 | 12 |
| 4 | 15 | 12 |
| 5 | 12 | 12 |
| 6 | 10 | 12 |

The 15 is nowhere. It was never committed. After step 6 the old 10 lies in the folder while the newest save point still says 12; bringing back an old version doesn't make a save point.

Go back to: "Save points with Git".
