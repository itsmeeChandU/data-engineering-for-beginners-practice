# Mock interview: a first job with data

An interview that you can sit alone: 14 questions, all for a first job. We chose them from longer pages for data engineers and analysts, only what a beginner can answer after this course, with the easy ones first. Those pages were written in December 2026. An AI model wrote this page, and no person has sat this interview yet. No company has seen it or approved it.

You fetch data, put it into tables, and see to it that a number is right tomorrow as well. In a first job much of the day is looking: why is this row here twice, and why is that one missing?

**Read the duties, not the title.** The same title stands for different work:

| The work | What the advert may say | What we'd expect questions on |
|---|---|---|
| Loading data every night | junior data engineer, ETL | a load that runs twice, a file that is missing |
| Answering questions with SQL | data analyst, reporting | joins, empty values, what one row is |
| Building tables for others | analytics engineer, BI developer | a changed query, tests, a review |
| Keeping lists in order | data support, data quality | a complaint, and how you follow it to its cause |

## How to sit it

One round at a time, on different days, with a clock. Answer **aloud**, then answer the two questions that follow, and only then open the fold. Give yourself points on the sheet at the end before you read on. Better: give the page to a friend who reads the questions and keeps asking "how do you know?".

All of them are for a first job, and the easy ones come first in each round.

For the SQL tasks any DuckDB will do: `pip install duckdb`, or its shell in the browser. If you have never used it, read the input and the result, and write the query on paper first.

Under each answer stand the videos of this course that help you to answer. Seeing a video isn't doing the work. Say "I practised this" only about something you did.

## May you use an AI assistant?

It differs by company, and often by round. Ask the recruiter in writing, for each round: "May I use an assistant here, which one, and shall I share my screen?" If nobody answers, take it as a no.

These eight pages are the companies' own. We read them on 29 December 2026, and the words are ours. None of these companies has seen or approved this page. Their pages change, so open the link before your interview.

| Company | In the interview | What its page says |
|---|---|---|
| [Canva](https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews) | allowed, and expected | Candidates for backend, frontend and machine learning posts are expected to use such tools in technical interviews. The page is from June 2025. |
| [Meta](https://www.metacareers.com/hiring-process/) | allowed where it is built in | Many interviews have an assistant inside the shared editor, for some roles. Tools from outside are not permitted. |
| [GitLab](https://about.gitlab.com/jobs/ai-interview-process/) | allowed in technical tasks | Open use is welcome in technical assessments if you can explain your prompts and decisions. In live talks you shouldn't read out its answers. |
| [Red Hat](https://redhat.com/en/jobs/ai-usage-guidelines) | ask first | In technical interviews you ask the interviewer, and you name the tool. In business and panel interviews it is forbidden. |
| [OpenAI](https://openai.com/interview-guide/) | ask first | Some formats allow it on purpose, others test you without. The preparation papers say which. |
| [LinkedIn](https://careers.linkedin.com/Howwehire/ai-usage) | forbidden unless told | Not in live interviews unless the recruiting team said so beforehand. In coding tasks only if the task or the interviewer says so. |
| [Anthropic](https://www.anthropic.com/candidate-ai-guidance) | forbidden unless told | Live interviews and tasks at home are done without it unless they tell you otherwise. The page is from July 2025. |
| [ServiceNow](https://careers.servicenow.com/using-ai-during-the-hiring-process/) | forbidden unless told | All steps in which you are assessed are done without help from AI, unless they say otherwise. |

So practise both ways. **Without one:** read unknown files aloud, and find the place yourself. **With one:** say first what the files do, ask small questions, look up each answer in the files, and see a test fail before you believe a repair. The question about files you have never seen is made for this.

## The rounds

This is a usual shape, not one company's plan. Ask the recruiter for the real one.

| Round | Time | Questions | What they want to see |
|---|---|---|---|
| First call | 15 min | 1 | One small thing you made, told in order. |
| SQL and Python | 45 min | 2 to 6 | You say what one row is before you type. |
| Files you have never seen | 40 min | 7 | Read first, then change one thing. |
| Tables and work with others | 30 min | 8, 9 | You think of the person who reads it. |
| Something broke | 30 min | 10 to 12 | You look before you repair. |
| People | 20 min | 13, 14 | You ask what it is for. |

## The questions

### First call

#### Question 1 (first job)

Walk me through one pipeline you owned, from the source to the person who used the result.

- *Then:* How many rows and how many gigabytes a day, how long did a run take, and what did it cost?
- *Then:* Which decision in it was yours, and what would you do differently now?

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- Starts with who used the result and for which decision
- Names source, load method, storage, transformation, schedule and checks in order
- Gives volume, run time and freshness as numbers
- Separates own work from the team's
- Names one weakness and what it cost

**What gives a bluffer away:** Lists tools instead of a flow, says "we" throughout, and has no number for size, time or money.

**Where to practise it**

- video [Now you: load one small file safely, twice](exercises/060-now-you-load-one-small-file-safely-twice.md)
- [The ferry](mixed/6-the-ferry.md)
- video [A payment's journey](exercises/034-a-payments-journey.md)

For a first job, take the small load from the last part of the course. Say "this was practice". A small true number is better than a large borrowed one.

</details>

### SQL and Python

#### Question 2 (first job)

Our list of customers and their orders in May has lost everybody who ordered nothing. Somebody added one filter last week. Where do you look, and what would you write instead?

- *Then:* The same filter in ON, in WHERE and in HAVING: what does each of them do here?
- *Then:* NOT IN with a null in the list?

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- ON decides matches, WHERE removes rows after, HAVING filters groups
- WHERE on the right side turns a left join into an inner join
- NOT IN with null returns nothing; use NOT EXISTS
- Shows it on a report: customers without orders vanish
- Knows null in count and average

**What gives a bluffer away:** Recites the order of the clauses, and doesn't find the filter.

**Where to practise it**

- video [Which hospitals have no match in a SQL LEFT JOIN?](exercises/020-which-hospitals-have-no-match-in-a-sql-left-join.md)
- video [Same name, another hospital](exercises/021-same-name-another-hospital.md)
- [Mixed tasks 2](mixed/2-after-part-4.md): The choir's money

</details>

#### Question 3 (first job, hands-on)

Revenue per customer from orders, order lines and refunds: goods plus shipping minus refunds. Here are the tables.

- *Then:* Why does the direct join give a wrong total, exactly?
- *Then:* How would you make this mistake impossible for the next person?

**Do it.** DuckDB. Input:

```sql
create or replace table orders(order_id int, customer_id int, shipping decimal(10,2));
create or replace table order_lines(order_id int, line_no int, amount decimal(10,2));
create or replace table refunds(refund_id int, order_id int, amount decimal(10,2));
insert into orders values (1,1,5.00),(2,1,5.00),(3,2,0.00),(4,3,7.00);
insert into order_lines values (1,1,30.00),(1,2,20.00),(2,1,10.00),(3,1,40.00),(3,2,5.00),(3,3,5.00);
insert into refunds values (1,1,10.00),(2,1,5.00),(3,3,40.00);
```

<details>
<summary>Expected result</summary>

```text
customer_id  goods  shipping  refunded  net_revenue
1            60.00  10.00     15.00     55.00
2            50.00  0.00      40.00     10.00
3            0.00   7.00      0.00      7.00
```

</details>

<details>
<summary>One good solution</summary>

```sql
with lines as (select order_id, sum(amount) as goods from order_lines group by order_id),
     back  as (select order_id, sum(amount) as refunded from refunds group by order_id)
select o.customer_id,
       sum(coalesce(l.goods, 0))                                        as goods,
       sum(o.shipping)                                                  as shipping,
       sum(coalesce(b.refunded, 0))                                     as refunded,
       sum(coalesce(l.goods, 0) + o.shipping - coalesce(b.refunded, 0)) as net_revenue
from orders o
left join lines l using (order_id)
left join back  b using (order_id)
group by o.customer_id
order by o.customer_id;
```

The usual wrong answer:

```sql
select o.customer_id, sum(l.amount) + sum(o.shipping) - sum(r.amount) as net_revenue
from orders o
join order_lines l using (order_id)
left join refunds r using (order_id)
group by o.customer_id
order by o.customer_id;
```

It gives:

```text
customer_id  net_revenue
1            105.00
2            -70.00
```

</details>

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- Adds up lines and refunds to one row per order before joining
- Shipping is counted once per order
- Left joins and coalesce: orders without lines or refunds stay
- Checks the total against each source table
- Puts the result in one tested model at order grain

**What gives a bluffer away:** Joins all three and repairs the total with DISTINCT.

**Where to practise it**

- video [Why did a SQL JOIN turn 100 hospital beds into 600?](exercises/019-why-did-a-sql-join-turn-100-hospital-beds-into-600.md)
- video [Numbers in the middle, words around them](exercises/028-numbers-in-the-middle-words-around-them.md)

</details>

#### Question 4 (first job, hands-on)

Here is a feed of changes from an orders database: inserts, updates and deletes, some delivered twice. Give me the current state of every order.

- *Then:* Two changes have the same timestamp. How do you know which is last?
- *Then:* The table has four billion changes and you run this every ten minutes. What changes?

**Do it.** DuckDB. Input:

```sql
create or replace table order_changes(lsn bigint, op varchar, order_id int, status varchar, amount decimal(10,2), changed_at timestamp);
insert into order_changes values
 (101,'I',1,'placed', 50.00,'2026-03-01 10:00:00'),
 (102,'I',2,'placed', 80.00,'2026-03-01 10:01:00'),
 (103,'U',1,'paid',   50.00,'2026-03-01 10:05:00'),
 (104,'U',1,'shipped',50.00,'2026-03-01 10:05:00'),
 (105,'D',2,null,     null, '2026-03-01 10:06:00'),
 (103,'U',1,'paid',   50.00,'2026-03-01 10:05:00'),
 (106,'I',3,'placed', 20.00,'2026-03-01 10:07:00'),
 (107,'D',3,null,     null, '2026-03-01 10:08:00'),
 (108,'I',3,'placed', 25.00,'2026-03-01 10:09:00');
```

<details>
<summary>Expected result</summary>

```text
order_id  status   amount
1         shipped  50.00
3         placed   25.00
```

</details>

<details>
<summary>One good solution</summary>

```sql
select order_id, status, amount
from (
  select *, row_number() over (partition by order_id order by lsn desc) as rn
  from order_changes
)
where rn = 1 and op <> 'D'
order by order_id;
```

</details>

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- Orders by the log position, not by the clock
- Takes the last change per key with row_number
- Removes the deleted keys after ranking, not before
- A key deleted and inserted again is alive
- At scale: merge only new changes into the current table, guarded by the stored log position

**What gives a bluffer away:** Filters out deletes first, so deleted orders come back to life; orders by changed_at.

**Where to practise it**

- video [The newest row of each group](exercises/038-the-newest-row-of-each-group.md)
- video [The diary of a database](exercises/052-the-diary-of-a-database.md)
- video [The row somebody deleted](exercises/053-the-row-somebody-deleted.md)

</details>

#### Question 5 (first job, hands-on)

Join each sale to the price that was valid at the moment of the sale. Some sales happened before we had any price.

- *Then:* A sale falls exactly on the border of two prices. How many rows do you get?
- *Then:* How do you prove that no two price periods of one product overlap, and that the join did not change the number of sales?

**Do it.** DuckDB. Input:

```sql
create or replace table price_history(product_id int, price decimal(10,2), valid_from timestamp, valid_to timestamp);
insert into price_history values
 (7,10.00,'2026-01-01 00:00:00','2026-02-01 00:00:00'),
 (7,12.00,'2026-02-01 00:00:00',null),
 (8, 5.00,'2026-01-15 00:00:00',null);
create or replace table sales(sale_id int, product_id int, sold_at timestamp, qty int);
insert into sales values
 (1,7,'2026-01-31 23:59:59',1),
 (2,7,'2026-02-01 00:00:00',2),
 (3,8,'2026-01-10 09:00:00',3),
 (4,8,'2026-01-20 09:00:00',1);
```

<details>
<summary>Expected result</summary>

```text
sale_id  price  revenue
1        10.00  10.00
2        12.00  24.00
3
4        5.00   5.00
```

</details>

<details>
<summary>One good solution</summary>

```sql
select s.sale_id, p.price, s.qty * p.price as revenue
from sales s
left join price_history p
  on  p.product_id = s.product_id
  and s.sold_at >= p.valid_from
  and (s.sold_at < p.valid_to or p.valid_to is null)
order by s.sale_id;
```

The usual wrong answer:

```sql
select s.sale_id, p.price
from sales s join price_history p
  on p.product_id = s.product_id
 and s.sold_at between p.valid_from and coalesce(p.valid_to, timestamp '9999-01-01')
order by 1, 2;
```

It gives:

```text
sale_id  price
1        10.00
2        10.00
2        12.00
4        5.00
```

</details>

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- Half-open interval: from included, to excluded
- Left join, so a sale without a price is visible as missing
- Row count before and after is equal
- A window check with lead or lag for overlaps
- Asks what the business wants for the sale without a price

**What gives a bluffer away:** Uses BETWEEN and doubles the border sale; uses an inner join and loses a sale without noticing.

**Where to practise it**

- video [The rate on the day](exercises/040-the-rate-on-the-day.md)
- video [Which rate did they have that day?](exercises/059-which-rate-did-they-have-that-day.md)

</details>

#### Question 6 (first job, hands-on)

Write the nightly load of daily revenue so that it can be run twice, and so that a payment that arrives a day late lands on the right day.

- *Then:* The job dies between the delete and the insert. What does the reader see?
- *Then:* A payment arrives 40 days late and the month is already closed and reported. What do you do?

**Do it.** DuckDB. Input:

```sql
create or replace table raw_payments(payment_id int, paid_on date, amount decimal(10,2), loaded_at timestamp);
create or replace table daily_revenue(paid_on date primary key, revenue decimal(12,2));
insert into daily_revenue values ('2026-03-01', 25.00);   -- written by last night's run
insert into raw_payments values
 (1,'2026-03-01',10.00,'2026-03-01 23:00:00'),
 (2,'2026-03-01',15.00,'2026-03-01 23:00:00'),
 (3,'2026-03-02', 7.00,'2026-03-02 23:00:00'),
 (4,'2026-03-01', 5.00,'2026-03-02 23:00:00'),            -- late: belongs to the day before
 (3,'2026-03-02', 7.00,'2026-03-02 23:30:00');            -- delivered twice
```

Your load has to give the same result when it is run twice.

The last run finished on 2 March at 00:00.

<details>
<summary>Expected result</summary>

```text
paid_on     revenue
2026-03-01  30.00
2026-03-02  7.00
```

</details>

<details>
<summary>One good solution</summary>

```sql
begin;
create or replace temp table touched as
  select distinct paid_on from raw_payments where loaded_at > timestamp '2026-03-02 00:00:00';
delete from daily_revenue where paid_on in (select paid_on from touched);
insert into daily_revenue
  select paid_on, sum(amount)
  from (select distinct payment_id, paid_on, amount from raw_payments)
  where paid_on in (select paid_on from touched)
  group by paid_on;
commit;
select * from daily_revenue order by paid_on;
```

</details>

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- Finds the affected days by load time, rebuilds them by business date
- Delete and insert in one transaction, or a merge on the key
- Removes duplicate deliveries by payment id
- Running it again gives the same table
- A closed period needs a rule agreed with finance: reopen, or book an adjustment in the open month

**What gives a bluffer away:** Appends today's rows; confuses the date of the event with the date of loading.

**Where to practise it**

- video [Why does running a data load twice double the total?](exercises/037-why-does-running-a-data-load-twice-double-the-total.md)
- video [Later than you allowed for](exercises/051-later-than-you-allowed-for.md)
- [Mixed tasks 4](mixed/4-after-part-7.md): The night of the hotel bookings

</details>

### Files you have never seen

#### Question 7 (first job, hands-on)

A campsite sends you four files and one sentence: "Ana has paid everything, and the list says she still owes us 90."

You have never seen these files. You may use an assistant, or not: do it once each way.

`bookings.csv`

```text
booking_id,guest,price
1,Ana,90
2,Ben,60
3,Cleo,40
```

`payments.csv`

```text
payment_id,booking_id,amount
11,1,45
12,1,45
13,2,60
```

`open_bills.sql`

```sql
select b.guest,
       sum(b.price)  as price,
       sum(p.amount) as paid,
       sum(b.price) - sum(p.amount) as still_open
from bookings b
join payments p on p.booking_id = b.booking_id
group by b.guest
order by b.guest;
```

`run.py`

```python
import csv, sqlite3

def rows(sql_file="open_bills.sql"):
    db = sqlite3.connect(":memory:")
    db.execute("create table bookings(booking_id int, guest text, price int)")
    db.execute("create table payments(payment_id int, booking_id int, amount int)")
    for name in ("bookings", "payments"):
        lines = list(csv.reader(open(name + ".csv")))[1:]
        db.executemany(f"insert into {name} values (?, ?, ?)", lines)
    return db.execute(open(sql_file).read()).fetchall()

if __name__ == "__main__":
    for row in rows():
        print(row)
```

`python run.py` prints:

```text
('Ana', 180, 90, 90)
('Ben', 60, 60, 0)
```

**Do it** in this order, aloud, in 40 minutes:

1. Say what the files do together, before you ask anybody or change anything.
2. Write down two narrow questions for an assistant. Check each of its answers in the files.
3. Write a test that fails now, for the reason in the letter.
4. Repair one fault. Run the test again.
5. Explain it to the person who wrote the letter, in three sentences.

- *Then:* Which sentence of the assistant did you not believe, and how did you check it?
- *Then:* What else could be wrong here that you have not looked at?

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**What the files do.** The query puts each booking beside its payments, adds up per guest, and shows what is still open.

**Narrow questions**, and where to look yourself

- "What is one row after the join, before the group by?" Then look yourself: take the group by away and count Ana's rows.
- "What happens to a booking without a payment in this join?" Then check with Cleo.

**The fault.** Ana paid in two parts, so her booking stands there twice and her price counts twice. And Cleo, who has paid nothing, is missing altogether: the plain join drops her. Nobody had complained about her.

**A test that fails first**

```python
from run import rows

still_open = {row[0]: row[3] for row in rows()}
expected = {"Ana": 0, "Ben": 0, "Cleo": 40}
print("expected", expected)
print("got     ", still_open)
raise SystemExit(still_open != expected)
```

Before the repair:

```text
expected {'Ana': 0, 'Ben': 0, 'Cleo': 40}
got      {'Ana': 90, 'Ben': 0}
```

**The repair**, `open_bills.sql`:

```sql
with paid as (
    select booking_id, sum(amount) as amount
    from payments
    group by booking_id
)
select b.guest,
       sum(b.price)               as price,
       sum(coalesce(p.amount, 0)) as paid,
       sum(b.price) - sum(coalesce(p.amount, 0)) as still_open
from bookings b
left join paid p on p.booking_id = b.booking_id
group by b.guest
order by b.guest;
```

Afterwards the same test says:

```text
expected {'Ana': 0, 'Ben': 0, 'Cleo': 40}
got      {'Ana': 0, 'Ben': 0, 'Cleo': 40}
```

**Three sentences**

- A booking with two payments was counted twice.
- I add up the payments per booking first, and keep bookings without a payment.
- The three guests in the files are right now; I have not seen a guest with a refund.

**What gives a bluffer away:** Writes `distinct` into the sum until Ana is right, and doesn't notice that Cleo is missing.

**Where to practise it**

- video [Why did a SQL JOIN turn 100 hospital beds into 600?](exercises/019-why-did-a-sql-join-turn-100-hospital-beds-into-600.md)
- video [Which hospitals have no match in a SQL LEFT JOIN?](exercises/020-which-hospitals-have-no-match-in-a-sql-left-join.md)
- video [Your first pull request](exercises/033-your-first-pull-request.md)

</details>

### Tables and work with others

#### Question 8 (first job)

Model orders, customers and products for analysis. What is one row of your main table?

- *Then:* The customer moves to another city. Show how last year's revenue by city stays the same.
- *Then:* Marketing now wants several campaigns per order. What happens to your revenue total?

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- Says the grain in one sentence before the columns
- Facts at order-line grain, dimensions with their own keys
- Type 2 history with valid from and to, joined at order time
- A bridge table or allocation weights for many-to-many
- Tests: unique key, not null, relationships, total against the source

**What gives a bluffer away:** Starts with column names; joins campaigns directly and doubles revenue.

**Where to practise it**

- video [What does one row in a CSV file stand for?](exercises/002-what-does-one-row-in-a-csv-file-stand-for.md)
- video [From a story to tables](exercises/058-from-a-story-to-tables.md)
- video [Which rate did they have that day?](exercises/059-which-rate-did-they-have-that-day.md)

</details>

#### Question 9 (first job)

What happens in your team between opening a pull request on a model and it being live?

- *Then:* How does the reviewer see what the change does to the numbers?
- *Then:* You rename a column that 12 dashboards use.

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- CI builds changed models and dependants in a separate schema and runs tests
- Compares old and new data: rows, sums, by key
- Knows the readers through lineage and exposures
- Rename in steps: add new, move readers, remove old
- Deployment by the pipeline, not by hand

**What gives a bluffer away:** "I run dbt on my laptop against production."

**Where to practise it**

- video [Your first pull request](exercises/033-your-first-pull-request.md)
- video [How can a data test notice hospitals that shouldn't be there?](exercises/030-how-can-a-data-test-notice-hospitals-that-shouldnt-be-there.md)
- video [Save points with Git](exercises/016-save-points-with-git.md)

</details>

### Something broke

#### Question 10 (first job)

A dashboard is empty this morning. dbt says that all models passed. Where do you look?

- *Then:* The source table has rows, but the newest are from Friday.
- *Then:* Who should have known before the reader did?

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- Goes back from the dashboard: filter, model, source, load
- Freshness of the source, not only success of the run
- Tells readers with a next time
- Fixes, then adds a freshness check at the source
- Knows that zero rows pass most tests

**What gives a bluffer away:** Runs dbt again.

**Where to practise it**

- video [The nightly job is green. Why is the data still missing?](exercises/047-the-nightly-job-is-green-why-is-the-data-still-missing.md)
- video [Is the file finished?](exercises/046-is-the-file-finished.md)
- [Mixed tasks 5](mixed/5-after-part-8.md): Everything is green

</details>

#### Question 11 (first job)

Take one Airflow or Dagster job you wrote. What happens when the third of five steps fails at 3 in the morning?

- *Then:* Which of your steps is safe to retry, and how do you know?
- *Then:* You must re-run the last 30 days after a bug fix. How do you do that without blocking tonight's run?

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- Retries with a wait, then an alert with owner and link
- Each run has its own date or partition and writes only that
- Retrying is safe because writes replace, not append
- Backfill in limited parallel, in its own pool or queue
- Downstream does not publish a half result

**What gives a bluffer away:** "I restart it by hand."

**Where to practise it**

- video [Which step waits for which?](exercises/036-which-step-waits-for-which.md)
- video [It fails at six in the morning](exercises/048-it-fails-at-six-in-the-morning.md)
- video [Why does running a data load twice double the total?](exercises/037-why-does-running-a-data-load-twice-double-the-total.md)

</details>

#### Question 12 (first job)

A nightly job that ran for months fails: a column in the source changed from number to text. What do you do now, and what next week?

- *Then:* The change came without an error and half the values became null. How would you have known?
- *Then:* The source team says that they owe you no notice. What then?

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- Stops the damage: keeps the last good data and says that it is old
- Looks at what the new values mean before casting
- Reloads what was loaded wrongly
- Next: a schema check at the entry and an agreement with the owner
- A null-rate or distribution check for the silent case

**What gives a bluffer away:** Casts it and moves on.

**Where to practise it**

- video [A column gets a new name](exercises/056-a-column-gets-a-new-name.md)
- video [Why will SQL AVG not accept this rating column?](exercises/009-why-will-sql-avg-not-accept-this-rating-column.md)

</details>

### People

#### Question 13 (first job)

A leader asks you for "a dashboard with everything about customers". What do you do in the first meeting?

- *Then:* They answer: "I'll know it when I see it."
- *Then:* You think that no dashboard is needed at all.

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- Asks for the decision and the last time it was made
- Offers a sketch or a one-off answer first
- Agrees on what is not included
- Names an owner and an end date
- Checks later whether it was used

**What gives a bluffer away:** Writes down 30 metrics and starts.

**Where to practise it**

- video [What do they really need?](exercises/027-what-do-they-really-need.md)
- [Mixed tasks 1](mixed/1-after-part-2.md): The bread van

</details>

#### Question 14 (first job)

You get five requests this week and can do two. How do you choose, and what do you say to the other three?

- *Then:* Your manager's request is the least useful one.
- *Then:* One of the refused people goes round you to an analyst. What do you do?

<details>
<summary>A strong answer, a bluffer's answer, and where to practise it</summary>

**A strong answer has**

- Asks which decision each request serves and by when
- Weighs value, effort and risk of harm in the open
- Says no with a reason and an alternative or date
- Raises a conflict with the manager with facts
- Notes what was decided

**What gives a bluffer away:** Works longer, or takes the loudest.

**Where to practise it**

- [Mixed tasks 3](mixed/3-after-part-6.md): Eight tickets
- Not taught in this course: how to weigh requests from several teams against each other.

</details>

## Score sheet

0: nothing, or something wrong. 1: right, and it stays general. 2: right, with an example, and you said where it ends. Give the points before you open the fold.

| Question | Level | My points | What was missing |
|---|---|---|---|
| 1 One load, from the source to the reader | first job | | |
| 2 Customers who ordered nothing | first job | | |
| 3 Revenue per customer from three tables | first job | | |
| 4 The current state of every order | first job | | |
| 5 The price at the moment of the sale | first job | | |
| 6 A load that can run twice | first job | | |
| 7 A query somebody else wrote | first job | | |
| 8 What is one row of your main table? | first job | | |
| 9 From a change to the live table | first job | | |
| 10 The empty dashboard | first job | | |
| 11 Step three of five fails | first job | | |
| 12 A column changed its type | first job | | |
| 13 "A dashboard with everything" | first job | | |
| 14 Five requests, time for two | first job | | |

Our rule of thumb, tested on nobody: you're ready to talk when no question of your level has 0 and most have 2. For each 0, do the practice named in the fold, and sit the question again a few days later.

## When they ask for more than this course had

- **A company's size.** Your tables here have hundreds or a few thousand rows. Say so before you are asked.
- **One product by name.** Adverts name warehouses and scheduling tools. You know what they do, and one evening with a free version lets you say "I have tried it for one evening".
- **Colleagues.** You have offered a change and read a review here. Nobody disagreed with you.
- **A real night.** The jobs in the tasks fail when you want them to.
