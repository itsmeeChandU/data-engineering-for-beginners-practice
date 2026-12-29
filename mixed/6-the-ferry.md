# The ferry

The last page, and one larger piece of work. You do it alone. Plan several evenings, and make a save point with Git whenever something works. The solution is in [solutions/6-the-ferry.md](solutions/6-the-ferry.md); open it when you've written your message to the harbour office.

Everything here is invented.

## What the office tells you

A small ferry crosses a bay three times a day with two boats. The harbour office writes:

> Every evening the till sends a file with that day's crossings. My colleague used to add it all up by hand and she has retired. By Monday I need to know what we took from Monday 6 July to Friday 10 July 2026, day by day. We raised one of the prices during the week. And I'd like this to run by itself some day, without me finding out in October that something was missing in July.

## What you have

In the folder `practice/final`:

- `crossings_2026-07-06.csv` to `crossings_2026-07-10.csv`, one file for each day
- `crossings_2026-07-07_corrected.csv` and `crossings_2026-07-09_corrected.csv`. The office sent them later and wrote only "please use these".
- `boats.csv` and `prices.csv`
- `office-answers.md`: what the office says when you ask. Open it after step 1.

In the query tool you read a file with `read_csv('final/crossings_2026-07-06.csv')`.

## What to do

1. **Before you type.** Look at the files. Write for each of the three kinds of file: one row is one ... Then write at least three questions to the office. Now open the answers.
2. **The door.** Write checks for one day's file, each a query whose right answer is no rows. Run them on all five files as they first came. Two files don't pass. What exactly is wrong with them?
3. **The load.** Write a load for one day, from an empty box, that can run twice. Load all days, with the corrected files where they're needed. Run at least one day twice, and prove that it changed nothing.
4. **The calendar.** Write the check that shows all five days, with a zero where nothing came.
5. **The answer.** What did the ferry take on each day? Each crossing pays the price that was valid on its day. Prove that the prices neither doubled nor lost a crossing.
6. **The message.** Write to the office, at most ten lines: the numbers, what they don't contain, and what you'd need to let it run by itself.

## How you know that you're finished

- Somebody else could take your folder and run your load.
- Your total has a sentence beside it that says which days it speaks for.
- You can say aloud, in two minutes and without the screen, what you did and why.
