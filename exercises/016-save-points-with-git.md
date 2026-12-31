# 16. Save points with Git

Keep your work, and let a program repeat it · 6:35 · [watch the video](https://youtu.be/-KhPGp6Ay68)

You delete most of a file, press save, and look at the ruin. Then one command brings the work back, because you had told Git to keep a copy. At the end you know what is in the folder and what is in the save points.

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

Computer: The page [Git and an editor](../setup/2-git-and-editor.md) has to be done first. Make a folder and a file in the terminal:

```text
cd ~/de-course
mkdir saving
cd saving
git init -b main
```

1. In your editor, make a file `shopping.txt` in that folder with four things to buy, one on each line. Save it.
2. Make a save point: `git add shopping.txt`, then `git commit -m "Four things to buy"`.
3. Add two lines, save, and make a second save point.
4. Delete everything but the first line and save in the editor. Before you type anything else: how many lines are in the file, and how many in the newest save point?
5. Look at `git status`, then type `git restore shopping.txt`. Open the file.
6. Add one line and save, but don't commit. Ruin the file again and restore it. What about that one line?

<details>
<summary>Open the solution when you have an answer of your own</summary>


In step 4 the file has one line and the newest save point has six. The editor writes over the file in the folder, and it never touches a save point.

`git status` says `modified: shopping.txt`. After `git restore shopping.txt` the six lines are back. Git prints nothing when it works. If your editor still shows the old text, close the file and open it again.

The line from step 6 is lost. It was in the file and in no save point, so there was nothing to bring it back from. That's a good reason for small save points: what you haven't committed can't be restored.

With `git log --oneline` you see your two save points, each with a short code and your message. The code is different on every computer. The version with four lines is still there too: `git restore --source HEAD~1 shopping.txt` fetches it.

If the commit stopped with "Please tell me who you are", go back to the setup page; two lines with your name are missing.

</details>

[← 15. Now you: what can SQL tell you about unfamiliar library loans?](015-now-you-what-can-sql-tell-you-about-unfamiliar-library-loans.md) · [All videos](../README.md#the-videos) · [17. Counting with a list and a finger →](017-counting-with-a-list-and-a-finger.md)
