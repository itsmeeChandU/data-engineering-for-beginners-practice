# Mixed tasks 4

After the part "Data from outside". Four tasks, two of them at the computer. They also reach back to earlier parts. The solutions are in [solutions/4-after-part-7.md](solutions/4-after-part-7.md).

Everything here is invented.

## 1. Three farms at six o'clock

Computer. Three farms send their crates of fruit into the folder `practice/mixed/farms`. It is six in the evening, and your load for the market has to start.

1. In the terminal, list the folder and count the lines of the three lists.
2. For each farm decide: load it, or wait? Look at everything that lies in the folder.
3. The market needs a list at half past six, whatever happens. What does it say about the farms you didn't load?
4. Your neighbour says: "maple.csv ends with a whole line and hasn't grown for a minute. It's finished." Answer him.

## 2. Where is parcel A?

Computer. A delivery service sends you a message for every step of a parcel. They lie in `parcel_messages`, in the order in which they arrived. `sent_at` is the time at which the driver pressed the button.

1. Which message came twice?
2. Show the newest known step of each parcel.
3. What would the page say about parcel A if it showed the message that arrived last, after the repeats are thrown away?
4. The numbers run from m-1 to m-7. What do you notice, and what does it mean for parcel B? Whom do you ask, and for what?

## 3. The night of the hotel bookings

Paper. A program fetches bookings, page by page. This is its log:

```text
02:00:00  page 1   200  use it
02:00:04  page 2   503  ask again
02:00:04  page 2   503  ask again
02:00:05  page 2   503  ask again
02:00:05  page 2   gave up, going on with page 3
02:00:06  page 3   200  use it
02:00:10  page 4   401  ticket expired, new ticket
02:00:11  page 5   200  use it
02:00:15  page 6   403  this ticket may not read page 6: other hotel
02:00:15  page 6   403  new ticket, ask again
02:00:16  page 6   403  new ticket, ask again
02:00:17  page 6   403  gave up
02:00:17  finished OK, 3 pages
```

1. Find three decisions that were wrong. What should have happened instead?
2. Which pages are missing from the table, and would anybody notice in the morning?
3. Write the line that the log should have ended with.

## 4. Five minutes in the group chat

Paper. On Friday at 16:50 a colleague posts a screenshot into the team's chat to show an error. In the picture you can read the key of the booking service. At 16:55 he sees it and deletes the picture. "All good," he writes, "nobody has looked."

1. Put these in order, and cross out what you don't need: ask who saw the picture; make a new key at the booking service and cancel the old one; look through the service's log for strange requests; put the new key where the program reads it; delete the picture from everybody's phone; try the old key once.
2. It's Friday evening, and the new key means that tonight's load will fail until somebody changes it on the server. Is that a reason to wait until Monday?
3. Write two sentences to the colleague.
