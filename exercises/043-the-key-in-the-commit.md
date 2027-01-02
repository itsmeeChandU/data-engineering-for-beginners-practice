# 43. The key in the commit

Data from outside · 5:02 · [watch the video](https://youtu.be/ffxwlcYFBqM)

A password for a program went into this morning's saved work, and taking it out again changes nothing for anyone who already has a copy. George from security asks whether it still opens a door, and you show him.

**Who you hear:** Maya, your teacher; George, Security. All voices are made by a computer.

## Do it yourself

Computer: You'll save a key by mistake, on purpose. The key is invented and opens nothing. Make a new folder `leaked-key` in `de-course`, open it in Visual Studio Code with **File**, **Open Folder**, and choose **Source Control**, **Initialize Repository**.

1. Make a file `job.txt` with one line, `key = practice-key-0000-fake`. Save it and make a save point with the message `rates job`.
2. Take the key out of the file, so that the line says `key =`, save, and make a second save point, `take the key out`.
3. The key is gone from the file. Now play the curious visitor: under **Graph** click the save point `rates job` and then `job.txt` below it. What do you see?
4. In a project with a thousand save points nobody clicks through them all. Git can search: open the terminal with **Terminal**, **New Terminal**, and type `git log --oneline -S practice-key-0000-fake`. How many save points does it list?
5. Put the next key, `practice-key-1111-fake`, into a file named `.env`. Under **Source Control** click it with the right mouse button and choose **Add to .gitignore**. What has happened to `.env` in the list of changes, and which file is new?
6. If the first key had been real: what would you have done before any of this?

<details>
<summary>Open the solution when you have an answer of your own</summary>


Under **Graph** the first save point still shows `key = practice-key-0000-fake`. The search lists two save points, the one that brought the key in and the one that took it out. Everyone who copied the project in between has it, and your second save didn't reach their computers.

After **Add to .gitignore** the file `.env` disappears from the changes, and a new file `.gitignore` stands there, with one line in it: `.env`. To check it in the terminal, `git check-ignore .env` answers with `.env`, which means: this one is ignored.

First of all, and before tidying, you go to the service the key belongs to, cancel it and make a new one. From then on it doesn't matter who has the old one. Afterwards try the old key once and show George the refusal; "I've deleted the line" is nothing he can check.

If `.env` is still in the list, you may have clicked the plus sign before. Click the minus sign beside it first. A file that was committed once is not ignored either, even when its name is on the list.

</details>

**Good to know:** A key here is a long secret word that a program sends along so that the other computer knows who is asking. Whoever has it can ask in your name.

[← 42. Ask another computer for data](042-ask-another-computer-for-data.md) · [All videos](../README.md#the-videos) · [44. Your ticket runs out in the middle →](044-your-ticket-runs-out-in-the-middle.md)
