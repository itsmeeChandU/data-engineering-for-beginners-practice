# 28. Numbers in the middle, words around them

Work that other people rely on · 6:58 · [watch the video](https://youtu.be/7G8q34992nU)

When a hospital changes its name, in a wide table that means six places to correct and one that gets forgotten. You sort the columns into two heaps, so that every fact stands in one place.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

Paper: Here is one row of a wide table about a hospital and one kind of treatment. The full table has six such rows for this hospital.

| id | name | city | state | star rating | treatment | discharges | excess ratio |
|---|---|---|---|---|---|---|---|
| 260096 | North Kansas City Hospital | North Kansas City | MO | 4 | heart failure | 728 | 0.9043 |

1. Make two heaps: what is counted for each treatment, and what describes the hospital. For each column ask whether it stays the same on all six rows.
2. One column goes into both heaps. Which, and what for?
3. The star rating is a number. Why isn't it in the heap with the other numbers?
4. A colleague wants to add "telephone number of the hospital". Where does it go, and how many times is it written down for this hospital?

<details>
<summary>Open the solution when you have an answer of your own</summary>


In the middle, one row for each hospital and treatment: id, treatment, discharges, excess ratio. Around it, one row for each hospital: id, name, city, state, star rating.

The id is in both. In the middle it says whose numbers these are, and it leads to the row with the name.

The rating is a number, but it belongs to the hospital and is the same on all six rows. "Is it a number?" is the wrong question. "What is it a fact about?" is the right one. For the same reason the treatment, a word, stands in the middle.

The telephone number describes the hospital, so it is written once. In the wide table it would have been written six times, and one day four of them would be corrected.

</details>

[← 27. What do they really need?](027-what-do-they-really-need.md) · [All videos](../README.md#the-videos) · [29. A query that stays: your first dbt model →](029-a-query-that-stays-your-first-dbt-model.md)
