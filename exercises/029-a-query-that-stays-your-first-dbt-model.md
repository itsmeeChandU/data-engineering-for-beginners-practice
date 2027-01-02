# 29. A query that stays: your first dbt model

Work that other people rely on · 6:29 · [watch the video](https://youtu.be/jLKZOKiPQMw)

Two saved queries, and the second one reads what the first has built. Run them in the wrong order and you get yesterday's answer with a straight face. A tool called dbt works out the order for you.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

**Run it with a click.** In Visual Studio Code, open the folder `de-course`. On the left choose **Run and Debug**, the arrow with the small bug. In the list at the top, choose this line and click the green arrow. The answer appears below, in the window's own terminal.

- **029 look.py**

First time? [Run it with a click](../setup/run-it-with-a-click.md) shows each step with a picture.

<details>
<summary>The same, typed in a terminal</summary>

In the folder `de-course/dbt`:

```text
python look.py
```

</details>

Computer: Do the page [dbt](../setup/3-dbt.md) first. The folder `de-course/dbt` is a small project with two models, `hospitals.sql` and `by_rating.sql`.

1. Open both files. Which one needs the other, and which word tells you so?
2. In the folder `models`, make a third file, `best_and_worst.sql`. It reads from `by_rating` through `ref` and keeps the ratings '1' and '5'.
3. Write down the order in which dbt will build the three. The alphabet would begin with yours.
4. dbt is a tool for the terminal. In Visual Studio Code, click the folder `dbt` with the right mouse button, choose **Open in Integrated Terminal**, and type `dbt run`. Compare the order. Then `look.py` shows the tables.
5. Make a Git save point of the project, with the clicks from "Save points with Git": open the folder `dbt` on its own, **Source Control**, **Initialize Repository**.

Files: [`dbt/models/hospitals.sql`](../practice/dbt/models/hospitals.sql), [`dbt/models/by_rating.sql`](../practice/dbt/models/by_rating.sql), [`dbt/dbt_project.yml`](../practice/dbt/dbt_project.yml), [`dbt/profiles.yml`](../practice/dbt/profiles.yml), [`dbt/look.py`](../practice/dbt/look.py)

<details>
<summary>Open the solution when you have an answer of your own</summary>


```text
select *
from {{ ref('by_rating') }}
where rating in ('1', '5')
```

`by_rating` needs `hospitals`, and `ref` says so. Your model needs `by_rating`. So the order is hospitals, by_rating, best_and_worst, whatever the alphabet thinks. These lines of dbt's report show it (the times on the left are left out):

```text
1 of 3 OK created sql table model main.hospitals ............................... [OK 3174 in 0.09s]
2 of 3 OK created sql table model main.by_rating ............................... [OK 5 in 0.04s]
3 of 3 OK created sql table model main.best_and_worst .......................... [OK 2 in 0.02s]
Done. PASS=3 WARN=0 ERROR=0 SKIP=0 NO-OP=0 REUSED=0 TOTAL=3
```

`look.py` shows two rows in your table: rating 1 with 170 hospitals and 1.048, rating 5 with 290 hospitals and 0.966.

If you wrote the name of the table in place of `ref`, it may even work today, because `by_rating` is still there from the last run. On a new computer it fails.

For the save point: `git init -b main`, `git add .`, `git commit -m "Three models"`. The file `.gitignore` in the folder keeps the built database out of it.

</details>

[← 28. Numbers in the middle, words around them](028-numbers-in-the-middle-words-around-them.md) · [All videos](../README.md#the-videos) · [30. How can a data test notice hospitals that shouldn't be there? →](030-how-can-a-data-test-notice-hospitals-that-shouldnt-be-there.md)
