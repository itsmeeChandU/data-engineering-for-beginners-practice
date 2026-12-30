# 3. Why does the terminal count one extra line in this CSV file?

Meet the data · 5:09 · [watch the video](https://youtu.be/ZCL_v23ej3I)

The computer says 5,420, the file holds 5,419 hospitals, and nobody made a mistake. With five short commands you find a file, look at its top and count its lines.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

<details>
<summary>How to run this: open the terminal</summary>

First time? Do [Get ready](../setup/1-get-ready.md) once. It shows what to install. After that, each time:

1. Open the terminal. Mac: Command and space, type `terminal`, press Enter. Windows: Start menu, type `git bash`, press Enter.
2. Type `cd ~/de-course` and press Enter. Nothing is printed, and that's right.
3. Now type the lines of the task, one at a time, and press Enter after each. Where a line begins with `python`, a Mac needs `python3`.

If something else appears, look at "What goes wrong most often" on the page [Get ready](../setup/1-get-ready.md#what-goes-wrong-most-often).

</details>

Computer: You need the page [Get ready](../setup/1-get-ready.md) first. Open the terminal, on Windows the program Git Bash. In the folder `data` there is a second file, `quakes.csv`: every earthquake of magnitude 2.5 or more in August 2026.

1. Ask where you are, go into `de-course` and look at the names in `data`.
2. Show the first three lines of `quakes.csv`. Finish the sentence: one row is one ...
3. Write down how many lines you expect if the file holds 2,717 earthquakes. Then count them.
4. Go up one folder and type the same counting command again, letter for letter. What does the terminal say, and why?

Files: [`data/quakes.csv`](../practice/data/quakes.csv)

<details>
<summary>Open the solution when you have an answer of your own</summary>


```text
pwd
cd de-course
ls data
head -n 3 data/quakes.csv
wc -l data/quakes.csv
```

The first line of the file is `id,time,place,mag,depth`. One row is one earthquake.

You should expect 2,718, and `wc` says 2718. The extra line is the header. It is a line, and it isn't an earthquake, so it doesn't belong in the count of records.

One folder up you type `cd ..` and then the same command. The answer is "No such file or directory". Nothing happened to the file. From your home folder there is no `data` to look into. Type `cd de-course` and it works again.

If your first count failed already, ask `pwd`. In most cases the terminal was still standing in the home folder.

</details>

**Good to know:** The home folder on the screen is called sam. Yours has the name you log in with, and it holds more folders than the four in the picture. On Windows, Git Bash writes it as /c/Users/ and your name.

[← 2. What does one row in a CSV file stand for?](002-what-does-one-row-in-a-csv-file-stand-for.md) · [All videos](../README.md#the-videos) · [4. How can SQL SELECT show just hospital names and cities? →](004-how-can-sql-select-show-just-hospital-names-and-cities.md)
