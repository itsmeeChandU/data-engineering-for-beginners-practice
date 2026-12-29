# Solutions to mixed tasks 4

## 1. Three farms at six o'clock

In `de-course`, `ls mixed/farms` shows three lists and two done files, for birch and for cedar. `wc -l mixed/farms/*.csv` counts:

```text
85 mixed/farms/birch.csv
62 mixed/farms/cedar.csv
74 mixed/farms/maple.csv
```

`cat mixed/farms/birch.done` says 84, and `cat mixed/farms/cedar.done` says 64.

Birch: 85 lines, one of them the header, 84 rows, and 84 were announced. Load it. Cedar: 61 rows and 64 announced. Wait, and ask the farm; three crates were lost on the way, or the farm counted wrongly. Maple: no done file, so wait.

The market's list says something like: "Birch complete, 84 crates. Cedar and Maple not confirmed at 18:30, not in this list." A list without those lines would look like an evening with little fruit.

To the neighbour: "A pause looks exactly like an end. Only Maple knows how many crates it wanted to send." Perhaps he's right. It would cost one telephone call to find out.

Go back to: "Is the file finished?".

## 2. Where is parcel A?

```sql
select message_no, count(*) as times
from parcel_messages
group by message_no
having count(*) > 1
```

```text
message_no | times
m-4 | 2
(1 row)
```

```sql
with numbered as (
  select parcel, says, sent_at,
         row_number() over (partition by parcel order by sent_at desc) as n
  from parcel_messages
)
select parcel, says, sent_at
from numbered
where n = 1
order by parcel
```

```text
parcel | says | sent_at
A | delivered | 2026-06-08 14:10:00
B | collected | 2026-06-08 08:05:00
C | delivered | 2026-06-08 15:00:00
(3 rows)
```

The repeat does no harm here, because only one of the two copies gets the number one. In a count of deliveries it would do harm.

By arrival, once the repeat is gone, the last message about A is m-3, "on the road", and the customer who holds the parcel in his hands would read that it's still coming. Sort by when it happened. The time stamps are good enough here; a number from the sender would be better, should two steps ever carry the same time.

m-6 is missing. B was collected and nothing more is known. It would fit well if m-6 said that B was delivered, but that is a guess. Ask the delivery service for its complete list of the day, compare it with what you have, and write the day again from that list.

Go back to: "When they call you" and "The newest row of each group".

## 3. The night of the hotel bookings

- Page 2: three tries within a second. The server had no time to recover. Wait 2 seconds, then 4, then 8. And giving up on a page while going on with the next leaves a hole; the job should have stopped, or remembered that page 2 is open.
- Page 4: after the new ticket, the program went on with page 5. The refused page has to be asked for again.
- Page 6: a 403 isn't cured by a new ticket. Stop, and have somebody write to the portal.

Pages 2, 4 and 6 are missing. In the morning nobody would notice, since the last line says OK and the table isn't empty.

Better: `02:00:17  stopped: 3 of 6 pages, missing 2, 4 and 6; page 6 refused (403), needs a person`.

Go back to: "Ask another computer for data", "Your ticket runs out in the middle" and "The nightly job is green. Why is the data still missing?".

## 4. Five minutes in the group chat

First make a new key and cancel the old one. Then put the new one where the program reads it, try the old key once to see it refused, and look through the log for the time since 16:50. Asking who saw the picture and hunting it on everybody's phone can be crossed out: the answers can't be checked, and with a cancelled key they no longer matter.

It is no reason to wait. Until Monday the key would open the door for anybody who has the picture. Changing the key on the server belongs to the same quarter of an hour. If nobody can do that tonight, cancel the key anyway and tell the readers that tomorrow's numbers will be late. A late report is an ordinary trouble.

To the colleague, perhaps: "Good that you said it at once. The key counts as read, so I'm changing it now, and you could help me by checking that tonight's load runs with the new one." If your sentences contain the word "careless", read them again as if they had been written to you.

Go back to: "The key in the commit".
