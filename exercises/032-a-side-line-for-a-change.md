# 32. A side line for a change

Work that other people rely on · 5:45 · [watch the video](https://youtu.be/llOywyWPnI0)

You want to try four stars in place of five, and tonight's report must not notice. A branch gives you a side line for that. You switch back and forth and say each time what the file will show.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

Computer: Make a new folder `hours` in `de-course` and open it in Visual Studio Code with **File**, **Open Folder**. On the left click **Source Control**, then **Initialize Repository**.

1. Make a file `hours.txt` with one line, `Open Monday to Friday, 9 to 17`. Save it, click the plus sign, write a message, and click **Commit**.
2. Start a side line: at the bottom left stands `main`. Click it, choose **Create new branch...**, type `saturday` and press Enter. Change the line to `Open Monday to Saturday, 9 to 17`, save, and commit with the message `Open on Saturday`.
3. Click `saturday` at the bottom left and choose `main`. Before you look: what does the file say now?
4. Now stay on main, write `Open every day` into the file, save, and don't commit. Click `main` and choose `saturday`. What does the window ask, and what does it protect? Choose **Cancel**.
5. Put the file back with the curved arrow, **Discard Changes**. Then bring Saturday into main: click the three dots beside the word **Changes** in Source Control, then **Branch**, **Merge...**, and choose `saturday`.

<details>
<summary>The same, typed in a terminal, as in the video</summary>

```text
cd ~/de-course/hours
git init -b main
git add hours.txt
git commit -m "Opening hours"
git switch -c saturday
git commit -am "Open on Saturday"
git switch main
git switch saturday
git restore hours.txt
git merge saturday
```

</details>

<details>
<summary>Open the solution when you have an answer of your own</summary>


On main the file says `Open Monday to Friday, 9 to 17`. Your Saturday isn't lost. It lies in the save point of the side line, and the one file in the folder shows the version of the line you're standing on.

In step 4 a window says "Your local changes would be overwritten by checkout." In the terminal Git refuses with the same words:

```text
error: Your local changes to the following files would be overwritten by checkout:
	hours.txt
Please commit your changes or stash them before you switch branches.
Aborting
```

"Open every day" is in no save point. Switching would have written over it, and there would be no way back. Be careful with the button **Force Checkout**: it switches all the same and throws your line away. So you decide first, and **Cancel** gives you the time for it.

After the merge the file on main shows Saturday, and under **Graph** stand two save points. In the terminal Git calls this "Fast-forward": main had nothing new of its own and only moved along.

If switching worked in step 4 without a question, you had probably not saved the file.

</details>

[← 31. A promise about a file](031-a-promise-about-a-file.md) · [All videos](../README.md#the-videos) · [33. Your first pull request →](033-your-first-pull-request.md)
