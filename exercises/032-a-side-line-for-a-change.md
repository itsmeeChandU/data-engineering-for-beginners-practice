# 32. A side line for a change

Work that other people rely on · 5:45 · [watch the video](https://youtu.be/llOywyWPnI0)

You want to try four stars in place of five, and tonight's report must not notice. A branch gives you a side line for that. You switch back and forth and say each time what the file will show.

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

Computer: In the terminal:

```text
cd ~/de-course
mkdir hours
cd hours
git init -b main
```

1. Make a file `hours.txt` with one line, `Open Monday to Friday, 9 to 17`. Add it and commit it.
2. Start a side line: `git switch -c saturday`. Change the line to `Open Monday to Saturday, 9 to 17`, save, and commit with `git commit -am "Open on Saturday"`.
3. Type `git switch main`. Before you look: what does the file say now? Check with `cat hours.txt`.
4. Now stay on main, write `Open every day` into the file, save, and don't commit. Type `git switch saturday`. What does Git do, and what does it protect?
5. Put the file back, then bring Saturday into main.

<details>
<summary>Open the solution when you have an answer of your own</summary>


On main the file says `Open Monday to Friday, 9 to 17`. Your Saturday isn't lost. It lies in the save point of the side line, and the one file in the folder shows the version of the line you're standing on.

In step 4 Git refuses:

```text
error: Your local changes to the following files would be overwritten by checkout:
	hours.txt
Please commit your changes or stash them before you switch branches.
Aborting
```

"Open every day" is in no save point. Switching would have written over it, and there would be no way back. So you decide first: `git restore hours.txt` throws it away.

Then `git merge saturday` on main. Git says "Fast-forward", and `cat hours.txt` shows Saturday. `git log --oneline` lists two save points.

If switching worked in step 4 without a word, you had probably not saved the file in the editor.

</details>

[← 31. A promise about a file](031-a-promise-about-a-file.md) · [All videos](../README.md#the-videos) · [33. Your first pull request →](033-your-first-pull-request.md)
