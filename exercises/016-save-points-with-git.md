# 16. Save points with Git

Keep your work, and let a program repeat it · 6:35 · [watch the video](https://youtu.be/-KhPGp6Ay68)

You delete most of a file, press save, and look at the ruin. Then one click brings the work back, because you had told Git to keep a copy. At the end you know what is in the folder and what is in the save points.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

Computer: The page [Git and an editor](../setup/2-git-and-editor.md) has to be done first. Make a new folder `saving` in `de-course`. In Visual Studio Code choose **File**, **Open Folder**, and open `saving` itself. On the left click **Source Control**, the small branch with three dots, and then **Initialize Repository**. From now on Git looks after this folder.

1. Make a file `shopping.txt` with four things to buy, one on each line. Save it.
2. Make a save point: under **Source Control** point at `shopping.txt` and click the plus sign. Type the message `Four things to buy` into the box above and click **Commit**.
3. Add two lines, save, and make a second save point.
4. Delete everything but the first line and save. Before you click anything else: how many lines are in the file, and how many in the newest save point?
5. Under **Source Control** the file stands below **Changes**, with an M for "modified". Click its name and look at both versions side by side. Then point at it, click the curved arrow, **Discard Changes**, and confirm with **Discard File**. Open the file.
6. Add one line and save, but don't commit. Ruin the file again and bring it back. What about that one line?

<details>
<summary>The same, typed in a terminal, as in the video</summary>

```text
cd ~/de-course/saving
git init -b main
git add shopping.txt
git commit -m "Four things to buy"
git status
git restore shopping.txt
```

The plus sign is `git add`, the curved arrow is `git restore`.

</details>

<details>
<summary>Open the solution when you have an answer of your own</summary>


In step 4 the file has one line and the newest save point has six. The editor writes over the file in the folder, and it never touches a save point.

After **Discard File** the six lines are back. In the side-by-side view before that you saw the five missing lines in red. In the terminal `git status` says `modified: shopping.txt`, and `git restore shopping.txt` prints nothing when it works.

The line from step 6 is lost. It was in the file and in no save point, so there was nothing to bring it back from. That's a good reason for small save points: what you haven't committed can't be restored.

Below the changes, under **Graph**, stand your two save points with your messages. The version with four lines is still there too. Click "Four things to buy" and then the file below it, and you see it. To fetch it you need the terminal: `git restore --source HEAD~1 shopping.txt`.

If Commit stopped with a message about your name, go back to the setup page; two lines with your name are missing. The button **Publish Branch**, which appears after a save point, would send your folder to GitHub. Leave it alone here.

</details>

[← 15. Now you: what can SQL tell you about unfamiliar library loans?](015-now-you-what-can-sql-tell-you-about-unfamiliar-library-loans.md) · [All videos](../README.md#the-videos) · [17. Counting with a list and a finger →](017-counting-with-a-list-and-a-finger.md)
