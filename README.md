# Data engineering for beginners: the exercises

This repository holds the exercises, the solutions and everything you need to run them. The videos are on YouTube, in [this playlist](https://www.youtube.com/playlist?list=PLXIMMfijWeUs). Watch one, open its page here, and do the task on your own computer.

**Set up once:** download [practice.zip](https://github.com/itsmeeChandU/data-engineering-for-beginners-practice/releases/latest/download/practice.zip) and follow [the setup page](setup/1-get-ready.md). Your copy is yours: nothing you do changes anybody else's.

A bakery sells as much as on any Tuesday, and its screen shows twice the money. Somebody has to find out why, and make sure that it doesn't happen again. That's the work you learn here, on your own computer.

**Begin here.** Watch the [welcome](https://youtu.be/4mhBHhMeEvY) and the [roadmap](https://youtu.be/Xn8NMxOtX8g), or read [the roadmap](roadmap.md): what the work is, and why each part is in the course. Then do the first exercise.

**For whom.** You can use a computer, and you've never written a program or a query. If you've never opened a terminal, start here all the same: the setup page shows every step.

**Not for whom.** If you load data at work every day, you'll know most of this. It isn't a course on dashboards, on artificial intelligence or on a particular cloud.

**At the end you can**

- take a small file you've never seen and say what one row is
- ask it honest questions in SQL, clean it and join it to another
- load it so that a second run does no harm, and test it
- notice when a night's data is missing although everything looks green

You do every one of these yourself, on your own computer, with practice files that go wrong the way real ones do. From there you can go on to "Data engineering in production", or to a file from your own life.

**What you need.** A Windows computer or a Mac on which you may install programs. No account, and nothing costs money. [Get ready](setup/1-get-ready.md) comes before the third video, [Git and an editor](setup/2-git-and-editor.md) before part 3, and [dbt](setup/3-dbt.md) in part 5.

**How to work with it**

1. Watch one video. When it asks you something, stop and answer first.
2. Do the small task under it.
3. Open the solution when you have an answer of your own.
4. On another day, do the mixed tasks. They don't say which idea you need: after [part 2](mixed/1-after-part-2.md), [part 4](mixed/2-after-part-4.md), [part 6](mixed/3-after-part-6.md), [part 7](mixed/4-after-part-7.md) and [part 8](mixed/5-after-part-8.md). At the end you do [the ferry](mixed/6-the-ferry.md) alone.

**A short way in.** Take part 1, then part 2 without "Who may be in the ranking?" and "Does this number ever repeat?". From part 4 take the two videos with JOIN in their titles and the one about INSERT. Then "How can a data test notice hospitals that shouldn't be there?", "Why does running a data load twice double the total?", "The nightly job is green" and the last video. Maya calls this the short course.

**Back after a break?** Do the last mixed page you've finished once more, without looking.

**Who you hear.** Maya is your teacher. In some videos Emma asks for a number, George checks one, and Eric, a colleague, has the quick ideas. A computer made all the voices.

**Who made it.** Sai Chandra Madduri, who is called Chandu in the videos.

**Whose work it rests on.** [Other people's work](others.md) names those whose data, papers and guides we used or recommend. They haven't checked this course.

**How it was made.** Openly with the help of AI. Programs check the exercises where a program can, and AI readers went through the texts. No class of people has tried it yet. If you find a mistake, tell us.

Practise talking about the work: [a mock interview for data engineers](interview.md). It aims higher than this course, so begin with the questions marked mid.

## The videos

60 videos in 9 parts, 5 hours 55 minutes to watch. Each title opens the page with its task and solution. To download: [the folder `practice`](https://github.com/itsmeeChandU/data-engineering-for-beginners-practice/releases/latest/download/practice.zip).

### Part 1: Meet the data

| | Video | Length |
|---|---|---|
| 1 | [What does a data engineer do when a total is suddenly twice as high?](exercises/001-what-does-a-data-engineer-do-when-a-total-is-suddenly-twice.md) | 6:28 |
| 2 | [What does one row in a CSV file stand for?](exercises/002-what-does-one-row-in-a-csv-file-stand-for.md) | 5:51 |
| 3 | [Why does the terminal count one extra line in this CSV file?](exercises/003-why-does-the-terminal-count-one-extra-line-in-this-csv-file.md) | 5:09 |

### Part 2: Ask a table questions

| | Video | Length |
|---|---|---|
| 4 | [How can SQL SELECT show just hospital names and cities?](exercises/004-how-can-sql-select-show-just-hospital-names-and-cities.md) | 5:41 |
| 5 | [Which hospitals will SQL WHERE keep?](exercises/005-which-hospitals-will-sql-where-keep.md) | 6:11 |
| 6 | [SQL GROUP BY, from zero](exercises/006-sql-group-by-from-zero.md) | 8:06 |
| 7 | [Do two matching names mean duplicate records in SQL?](exercises/007-do-two-matching-names-mean-duplicate-records-in-sql.md) | 5:25 |
| 8 | [How does SQL COUNT handle two clinics with NULL ratings?](exercises/008-how-does-sql-count-handle-two-clinics-with-null-ratings.md) | 5:28 |
| 9 | [Why will SQL AVG not accept this rating column?](exercises/009-why-will-sql-avg-not-accept-this-rating-column.md) | 6:55 |
| 10 | [Will the same SQL query give the same first line without ORDER BY?](exercises/010-will-the-same-sql-query-give-the-same-first-line-without.md) | 5:25 |
| 11 | [Who does this hospital SQL AVG actually describe?](exercises/011-who-does-this-hospital-sql-avg-actually-describe.md) | 4:35 |
| 12 | [Who may be in the ranking?](exercises/012-who-may-be-in-the-ranking.md) | 6:03 |
| 13 | [How can a SQL CTE name the cleaned hospital table?](exercises/013-how-can-a-sql-cte-name-the-cleaned-hospital-table.md) | 5:41 |
| 14 | [Does this number ever repeat?](exercises/014-does-this-number-ever-repeat.md) | 4:47 |
| 15 | [Now you: what can SQL tell you about unfamiliar library loans?](exercises/015-now-you-what-can-sql-tell-you-about-unfamiliar-library-loans.md) | 6:16 |

### Part 3: Keep your work, and let a program repeat it

| | Video | Length |
|---|---|---|
| 16 | [Save points with Git](exercises/016-save-points-with-git.md) | 6:35 |
| 17 | [Counting with a list and a finger](exercises/017-counting-with-a-list-and-a-finger.md) | 6:34 |
| 18 | [The same count on the real file](exercises/018-the-same-count-on-the-real-file.md) | 7:07 |

### Part 4: Two tables

| | Video | Length |
|---|---|---|
| 19 | [Why did a SQL JOIN turn 100 hospital beds into 600?](exercises/019-why-did-a-sql-join-turn-100-hospital-beds-into-600.md) | 6:13 |
| 20 | [Which hospitals have no match in a SQL LEFT JOIN?](exercises/020-which-hospitals-have-no-match-in-a-sql-left-join.md) | 6:12 |
| 21 | [Same name, another hospital](exercises/021-same-name-another-hospital.md) | 5:53 |
| 22 | [Two averages, two questions](exercises/022-two-averages-two-questions.md) | 5:03 |
| 23 | [The number beside the rate](exercises/023-the-number-beside-the-rate.md) | 6:18 |
| 24 | [What is typical?](exercises/024-what-is-typical.md) | 7:02 |
| 25 | [Now you: two tables](exercises/025-now-you-two-tables.md) | 6:36 |
| 26 | [How do you put new rows into a table with SQL INSERT?](exercises/026-how-do-you-put-new-rows-into-a-table-with-sql-insert.md) | 3:36 |

### Part 5: Work that other people rely on

| | Video | Length |
|---|---|---|
| 27 | [What do they really need?](exercises/027-what-do-they-really-need.md) | 6:11 |
| 28 | [Numbers in the middle, words around them](exercises/028-numbers-in-the-middle-words-around-them.md) | 6:58 |
| 29 | [A query that stays: your first dbt model](exercises/029-a-query-that-stays-your-first-dbt-model.md) | 6:29 |
| 30 | [How can a data test notice hospitals that shouldn't be there?](exercises/030-how-can-a-data-test-notice-hospitals-that-shouldnt-be-there.md) | 6:00 |
| 31 | [A promise about a file](exercises/031-a-promise-about-a-file.md) | 7:08 |
| 32 | [A side line for a change](exercises/032-a-side-line-for-a-change.md) | 5:45 |
| 33 | [Your first pull request](exercises/033-your-first-pull-request.md) | 6:13 |

### Part 6: Money, and work that runs every night

| | Video | Length |
|---|---|---|
| 34 | [A payment's journey](exercises/034-a-payments-journey.md) | 5:55 |
| 35 | [Where do the cents go?](exercises/035-where-do-the-cents-go.md) | 5:58 |
| 36 | [Which step waits for which?](exercises/036-which-step-waits-for-which.md) | 6:04 |
| 37 | [Why does running a data load twice double the total?](exercises/037-why-does-running-a-data-load-twice-double-the-total.md) | 5:32 |
| 38 | [The newest row of each group](exercises/038-the-newest-row-of-each-group.md) | 6:00 |
| 39 | [One row back](exercises/039-one-row-back.md) | 6:20 |
| 40 | [The rate on the day](exercises/040-the-rate-on-the-day.md) | 6:11 |
| 41 | [Now you: a load for every day](exercises/041-now-you-a-load-for-every-day.md) | 5:21 |

### Part 7: Data from outside

| | Video | Length |
|---|---|---|
| 42 | [Ask another computer for data](exercises/042-ask-another-computer-for-data.md) | 5:39 |
| 43 | [The key in the commit](exercises/043-the-key-in-the-commit.md) | 5:02 |
| 44 | [Your ticket runs out in the middle](exercises/044-your-ticket-runs-out-in-the-middle.md) | 6:08 |
| 45 | [When they call you](exercises/045-when-they-call-you.md) | 5:38 |
| 46 | [Is the file finished?](exercises/046-is-the-file-finished.md) | 5:24 |

### Part 8: Keep it running

| | Video | Length |
|---|---|---|
| 47 | [The nightly job is green. Why is the data still missing?](exercises/047-the-nightly-job-is-green-why-is-the-data-still-missing.md) | 6:55 |
| 48 | [It fails at six in the morning](exercises/048-it-fails-at-six-in-the-morning.md) | 4:54 |
| 49 | [A machine that isn't yours](exercises/049-a-machine-that-isnt-yours.md) | 5:57 |
| 50 | [Reading only what is new](exercises/050-reading-only-what-is-new.md) | 5:32 |
| 51 | [Later than you allowed for](exercises/051-later-than-you-allowed-for.md) | 5:24 |
| 52 | [The diary of a database](exercises/052-the-diary-of-a-database.md) | 6:13 |
| 53 | [The row somebody deleted](exercises/053-the-row-somebody-deleted.md) | 5:39 |
| 54 | [Check before anybody reads](exercises/054-check-before-anybody-reads.md) | 6:16 |
| 55 | [Two apart, forty-eight open](exercises/055-two-apart-forty-eight-open.md) | 5:12 |
| 56 | [A column gets a new name](exercises/056-a-column-gets-a-new-name.md) | 6:02 |

### Part 9: Show what you can do

| | Video | Length |
|---|---|---|
| 57 | [Think aloud: a question in SQL](exercises/057-think-aloud-a-question-in-sql.md) | 5:42 |
| 58 | [From a story to tables](exercises/058-from-a-story-to-tables.md) | 5:49 |
| 59 | [Which rate did they have that day?](exercises/059-which-rate-did-they-have-that-day.md) | 5:12 |
| 60 | [Now you: load one small file safely, twice](exercises/060-now-you-load-one-small-file-safely-twice.md) | 4:44 |

## Take part

**Find the mistake.** This course was made with the help of AI, and we say so. We checked it, and something will still be wrong. [Show us where](https://github.com/itsmeeChandU/data-engineering-for-beginners-practice/issues/new/choose). We repair it, and we name you here if you like.

## Before you use it

This course is for learning. It's not professional, legal or financial advice, and it promises no job, certificate or result. It may contain mistakes or go out of date, so try things on a copy, and check the maker's own guide before you change something that matters. Test only systems that are yours, or whose owner has said yes in writing. Cloud services and rented machines can cost money, and those costs are yours. People, firms and cases are invented unless a source is named. Product names and brands belong to their owners, who have no part in this course. What isn't ours is listed in [NOTICE](NOTICE.md).
