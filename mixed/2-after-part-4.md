# Mixed tasks 2

After the parts "Keep your work, and let a program repeat it" and "Two tables". Four tasks, two of them at the computer. The solutions are in [solutions/2-after-part-4.md](solutions/2-after-part-4.md).

Everything here is invented.

## 1. A program that forgets

**Run it with a click.** In Visual Studio Code, open the folder `de-course`. On the left choose **Run and Debug**, the arrow with the small bug. In the list at the top, choose this line and click the green arrow. The answer appears below, in the window's own terminal.

- **mixed 2 tally.py**

First time? [Run it with a click](../setup/run-it-with-a-click.md) shows each step with a picture.

<details>
<summary>The same, typed in a terminal</summary>

In the folder `de-course/mixed`:

```text
python tally.py
```

</details>

Computer. The campsite's owner has a small program that adds up the people for each field, `practice/mixed/tally.py`. It runs without an error. In the folder `mixed`, `tally.py` prints:

```text
{'Elm': 4}
```

There are four fields.

1. Play the program with your finger for the first three rows of `campsite.csv`. What is on its paper after each row?
2. Which line stands in the wrong place? Move it, and change nothing else.
3. Check the new result against a query. Do both agree?
4. You know something about this file from the first mixed page. Are the numbers right now?

## 2. The choir's money

Computer. Every member of a choir pays 20 euros a year. The tables are `choir_members` and `choir_fees`. The treasurer wants a list: each member once, with what he or she has paid so far.

1. Before you type: how many lines must the list have, and to how many euros may it add up?
2. Write the query from an empty box.
3. Prove with counts that nobody was lost or doubled.
4. Who hasn't paid? And whose money belongs to nobody on the list?
5. The treasurer's old list was joined on the name. What was wrong with it?

## 3. "Twelve days on average"

Paper. A town's paper writes: "Dentists: patients wait 12 days on average, says a survey of 40 practices." You find the survey. Nine practices answered:

```text
4   5   5   6   6   7   7   8   60     (days)
```

1. Is 12 right?
2. What would a patient expect who picks one of these practices by chance?
3. What is wrong with "of 40 practices"?
4. The practice with 60 days sees 10 patients a month, and the other eight see 100 each. The town asks: "How long does a patient wait on average?" You don't have to finish the sum. Will the answer lie above 12 or below, and why?
5. Write the sentence for the paper again.

## 4. What is in the file?

Paper. Somebody works in a folder with one file, `price.txt`. Follow the steps and fill in the table: what does the file say, and what does the newest save point say?

| | Step | File | Newest save point |
|---|---|---|---|
| 1 | writes "10", saves, commits | | |
| 2 | changes it to "12", saves | | |
| 3 | commits | | |
| 4 | changes it to "15", saves | | |
| 5 | `git restore price.txt` | | |
| 6 | `git restore --source HEAD~1 price.txt` | | |

Where can you still find the 15?
