# 33. Your first pull request

Work that other people rely on · 6:13 · [watch the video](https://youtu.be/8YFA2Cfa5cA)

Eric's test passes on his laptop and fails on a clean machine. Nothing is wrong with the machine. You read his change, find what it quietly leaned on, and write the kind of question a colleague likes to get.

**Who you hear:** Maya, your teacher; Eric, colleague who opened the pull request. All voices are made by a computer.

## Do it yourself

Paper: Open the card `change-request.md`. Eric wants to join a side line into main, and you are the one who reads it.

1. Say in one sentence what the change does.
2. The test passes on his laptop. Will it pass on a clean machine, which has only what is in Git? Give the line that decides it.
3. The query could come back empty by mistake. Would his test notice?
4. Write one comment to Eric: friendly, about one line, and a question he can answer.

Files: [`cards/change-request.md`](../practice/cards/change-request.md)

<details>
<summary>Open the solution when you have an answer of your own</summary>


The list of clinics now contains those that are open on Saturday too, and a test comes with it.

It fails on a clean machine. The line that decides is `read_csv('data/clinics.csv')`, together with `data/` in the file `.gitignore`: Git was told to leave that folder out. On his laptop the file has been lying around for months.

The test wouldn't notice an empty list. It looks for a clinic that is closed on both days and passes when it finds none, and in an empty list there is none. A test with three rows of its own, two that belong in the list and one that doesn't, can also check that exactly two come out.

A comment might read: "Nice and short! One question about line 3 of the test: where does data/clinics.csv come from on a machine that isn't yours? If the test made three rows itself, we'd also see when the list comes out empty." It's about the line and not about Eric. Two or three comments in a row are fine at work. Writing one at a time teaches you to choose.

</details>

**Good to know:** duckdb, the name that appears in Eric's test, is the database program behind the query tool of this course.

[← 32. A side line for a change](032-a-side-line-for-a-change.md) · [All videos](../README.md#the-videos) · [34. A payment's journey →](034-a-payments-journey.md)
