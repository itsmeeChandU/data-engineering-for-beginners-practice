# Roadmap: Data engineer, the first steps

## What the work is

A data engineer makes sure that a number arrives, on time, and that it's right. Most of the day goes into data that others already use: loading it, checking it, and finding out why something looks odd.

## What you bring

The work asks for SQL, some Python, and patience with other people's files. You need none of it to begin here.

## What you work with

You'll work in SQL, on a small database called DuckDB. Git keeps your versions, dbt builds your tables, and a little Python loads the files. All of it runs on your own computer.

## The whole path, and why

| | You learn | You work with | Why it's here |
|---|---|---|---|
| 1 | [Read and ask](#1-read-and-ask) | SQL, DuckDB, CSV files | What is one row? |
| 2 | [Keep it, and join it](#2-keep-it-and-join-it) | Git, Python, SQL | A wrong join gives no error |
| 3 | [Make it reliable for others](#3-make-it-reliable-for-others) | dbt, SQL, Git | Others build on it |
| 4 | [Load it every night](#4-load-it-every-night) | SQL, Python | It will happen twice |
| 5 | [Keep it running, and show it](#5-keep-it-running-and-show-it) | SQL, DuckDB | The quiet mistake costs more |

### 1. Read and ask

You take one file and say what a single row means. Then you question it in SQL, up to groups, averages and missing values.

**Why it matters.** Almost every wrong number begins with somebody who was mistaken about what one row is.

In the course: [part 1, Meet the data](README.md#part-1-meet-the-data), [part 2, Ask a table questions](README.md#part-2-ask-a-table-questions).

### 2. Keep it, and join it

You save your work with Git, you count the same thing by hand and by program, and you join two tables without inflating a total.

**Why it matters.** A wrong join gives no error. It only gives a bigger number, and somebody believes it.

In the course: [part 3, Keep your work, and let a program repeat it](README.md#part-3-keep-your-work-and-let-a-program-repeat-it), [part 4, Two tables](README.md#part-4-two-tables).

### 3. Make it reliable for others

You ask what people really need, you build a first dbt model, you test it, and you hand it in for review.

**Why it matters.** From here on, other people build on your work, and they can't ask you each time.

In the course: [part 5, Work that other people rely on](README.md#part-5-work-that-other-people-rely-on).

### 4. Load it every night

You handle payments and exchange rates, you make a load safe to run twice, and you fetch data from another computer without giving away a key.

**Why it matters.** Everything that can happen twice will happen twice.

In the course: [part 6, Money, and work that runs every night](README.md#part-6-money-and-work-that-runs-every-night), [part 7, Data from outside](README.md#part-7-data-from-outside).

### 5. Keep it running, and show it

You find the missing day behind a green light, you bring back what was deleted, and you explain your steps aloud.

**Why it matters.** A quiet mistake costs more than a loud one, because nobody looks for it.

In the course: [part 8, Keep it running](README.md#part-8-keep-it-running), [part 9, Show what you can do](README.md#part-9-show-what-you-can-do).

## Your own piece of work

At the end, a ferry company needs its week added up. The files have been corrected, a price has changed, and you do it alone, from the first look to the answer.

## What you can do then

By the end you've built a load that runs every night and checks itself, with your own hands. The next file that somebody brings you, you can take on.

## Where to go on

Go on with "Data engineering in production". For more practice, the PostgreSQL Exercises and New York's taxi records are good places.

If you do only one thing: [NYC TLC trip records and data dictionaries](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page). Build another pipeline without lesson steps. Take one taxi file, join the zone names, check the totals, then load it again without adding duplicates. This brings the course's skills together.

All further links, sorted by what you want to do, stand on [Other people's work](others.md#where-to-go-on).

**Beside this course.** "Data engineering in production" goes on from here. "Analytics engineering" is the way towards numbers and the people who decide by them.

---

<sub>**What stands behind this page.** 60 videos in 9 parts, 5 hours 55 minutes, a task after each. For the background we read what employers and surveys say about the ordinary week, and let a program count words in 25,503 open job adverts from 203 employers, in December 2026. They come mostly from technology companies; there are few for beginners, few from Canada or India, and hardly any from banks, hospitals or public offices. What we made of it, and the order of the parts, is our own judgement.</sub>
