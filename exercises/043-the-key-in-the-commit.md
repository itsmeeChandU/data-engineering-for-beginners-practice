# 43. The key in the commit

Data from outside · 5:02 · [watch the video](https://youtu.be/ffxwlcYFBqM)

A password for a program went into this morning's saved work, and taking it out again changes nothing for anyone who already has a copy. George from security asks whether it still opens a door, and you show him.

**Who you hear:** Maya, your teacher; George, Security. All voices are made by a computer.

## Do it yourself

<details>
<summary>How to run this: open the terminal</summary>

First time? Do [Get ready](../setup/1-get-ready.md) once. It shows what to install. After that, each time:

1. Open the terminal. Mac: Command and space, type `terminal`, press Enter. Windows: Start menu, type `git bash`, press Enter.
2. Type `cd ~/de-course` and press Enter. Nothing is printed, and that's right.
3. Now type the lines of the task, one at a time, and press Enter after each. Where a line begins with `python`, a Mac needs `python3`.

If something else appears, look at "What goes wrong most often" on the page [Get ready](../setup/1-get-ready.md#what-goes-wrong-most-often).

</details>

Computer: You'll save a key by mistake, on purpose. The key is invented and opens nothing.

```text
cd ~/de-course
mkdir leaked-key
cd leaked-key
git init -b main
```

1. Make a file `job.txt` with one line, `key = practice-key-0000-fake`. Add it and commit it with the message "rates job".
2. Take the key out of the file, so that the line says `key =`, and commit with the message "take the key out".
3. Search the history: `git log --oneline -S practice-key-0000-fake`. How many save points does it list?
4. Show the old file: `git show HEAD~1:job.txt`.
5. Put the next key, `practice-key-1111-fake`, into a file named `.env`, and write `.env` into a file named `.gitignore`. Check with `git status` and `git check-ignore .env`.
6. If the first key had been real: what would you have done before any of this?

<details>
<summary>Open the solution when you have an answer of your own</summary>


The search lists two save points, the one that brought the key in and the one that took it out. `git show` prints `key = practice-key-0000-fake`. Everyone who copied the project in between has it, and your second save didn't reach their computers.

`git status` shows `.gitignore` as a new file and says nothing about `.env`. `git check-ignore .env` answers with `.env`, which means: this one is ignored.

First of all, and before tidying, you go to the service the key belongs to, cancel it and make a new one. From then on it doesn't matter who has the old one. Afterwards try the old key once and show George the refusal; "I've deleted the line" is nothing he can check.

If `git status` does list `.env`, look at the name of the other file. It begins with a dot, and some editors add `.txt` at the end. A file that was committed once is not ignored either, even when its name is on the list.

</details>

**Good to know:** A key here is a long secret word that a program sends along so that the other computer knows who is asking. Whoever has it can ask in your name.

[← 42. Ask another computer for data](042-ask-another-computer-for-data.md) · [All videos](../README.md#the-videos) · [44. Your ticket runs out in the middle →](044-your-ticket-runs-out-in-the-middle.md)
