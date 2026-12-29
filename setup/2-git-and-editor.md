# Git and an editor

Do this page before "Save points with Git". You need [Get ready](1-get-ready.md) first.

Git keeps named copies of your files, and an editor is a program in which you write plain text. Both cost nothing and need no account. The versions were read on 29 December 2026.

## 1. An editor

Word and Pages don't work here. They put invisible things into a file, and a program stumbles over them. Visual Studio Code writes plain text. If you already use another editor for code, stay with it.

| Windows | Mac |
|---|---|
| Open [code.visualstudio.com](https://code.visualstudio.com/), click the download button, open the file and click through the installer. | Open [code.visualstudio.com](https://code.visualstudio.com/), click the download button, open the file and drag Visual Studio Code into Applications. |

The version is 1.151. Then:

1. Start it and choose **File**, **Open Folder**. Choose `de-course` in your home folder.
2. It asks whether you trust the authors of the files in this folder. They came with this course and you may read them all. Choose yes if you do.
3. On the left you see the folders and files. Click `data`, then `hospitals.csv`.

**A right result:** the first line says `id,name,city,state,rating`.

To make a file, click with the right mouse button on a folder on the left and choose **New File**. To save, press Ctrl and S, on a Mac Command and S. A white dot beside the file's name means that it isn't saved yet.

You can also have the terminal in this window: click with the right mouse button on a folder and choose **Open in Integrated Terminal**. On Windows it opens PowerShell; click the small arrow beside the plus sign and choose **Git Bash**.

## 2. Git

**Windows.** You have it already. It came with Git Bash.

**Mac.** Open the terminal and type:

```text
git --version
```

If Git isn't there yet, the Mac shows a window that offers to install the "command line developer tools". Click **Install** and wait; it can take a while, and the window tells you when it's done. Then type the line again.

**A right result**, on both systems: `git version` and a number. On Windows it is `2.56.1.windows.2`. On a Mac it's another one, and any number from 2.28 on is fine for this course.

## 3. Tell Git who you are

Git writes a name beside every save point. Type these two lines, with your own name and address between the quotation marks:

```text
git config --global user.name "Sam Example"
git config --global user.email "sam@example.com"
```

Nothing is printed. The two values stay on your computer until you share your work yourself. An invented address is fine for this course.

**See that it works:**

```text
git config --global user.name
```

It prints your name.

## What goes wrong most often

**"Please tell me who you are"** at your first save point. One of the two lines of step 3 is missing.

**The terminal shows a text you can't leave, with a colon or (END) at the bottom.** Git shows long answers page by page. Press `q`.

**You typed `git commit` without `-m`, and a strange editor fills the window.** Type `:q!` and press Enter. Then write the line again with `-m` and a message.

**"not a git repository".** You stand in a folder in which `git init` was never typed. Ask `pwd`.

## Remove everything again

- A folder's save points lie in a hidden folder `.git` inside it. Delete the folder, and they are gone too.
- Your name: `git config --global --unset user.name`, and the same with `user.email`.
- Visual Studio Code: on Windows under **Settings**, **Apps**, **Installed apps**; on a Mac move it from Applications to the bin.
- Git on Windows is in the same list. On a Mac the developer tools lie in `/Library/Developer/CommandLineTools`; leave them if you're not sure what else uses them.

Read on 29 December 2026: code.visualstudio.com and the release page of Git for Windows.
