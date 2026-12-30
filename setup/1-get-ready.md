# Get ready

[Watch these steps as a video](https://youtu.be/CEGCDuckSOU): what to install, and how to run an exercise.

Do this page before "Why does the terminal count one extra line in this CSV file?", the third video. The first two need only paper.

You don't have to know anything beforehand. You'll download a folder, install one or two programs with ordinary installers, and then type a few lines into a window that may be new to you. After each step you see what a right result looks like. If yours looks the same, go on. If it doesn't, look at the part "What goes wrong most often" before you try anything else.

It costs nothing and needs no account. Nothing in this course can damage your computer. You can stop after any step and go on tomorrow.

The versions here were read on 29 December 2026.

## Three words first

- **Terminal.** A window in which you type a line and press Enter, and the computer answers in text. Copy a line from this page, paste it, press Enter. One line at a time.
- **Folder.** The same folders you know from clicking. The terminal always stands in one of them.
- **Home folder.** The folder with your own name, in which Documents and Downloads lie.

Where a page of this course shows a grey box, that's something to type or something the computer answers. The text beside it says which.

## 1. Download the folder of the course

Download [the course's folder `practice`](https://github.com/itsmeeChandU/data-engineering-for-beginners-practice/releases/latest/download/practice.zip). It arrives as a file with the ending `.zip`, a parcel that you have to unpack.

| Windows | Mac |
|---|---|
| Open the folder Downloads. Click the zip file with the right mouse button and choose **Extract All**, then **Extract**. | Open the folder Downloads and double-click the zip file. If you only see a folder called practice, Safari has unpacked it already. |

**A right result:** a folder `practice` with other folders in it: `arriving`, `cards`, `counting`, `data` and more. If there is only one folder in it, and it's called practice again, use the inner one.

## 2. Python

Python is the program that runs the small tools of this course. You need version 3.14.

| Windows | Mac |
|---|---|
| Open [python.org, Python 3.14.11](https://www.python.org/downloads/release/python-31411/), scroll down to **Files** and click **Windows installer (64-bit)**. | Open [python.org, Python 3.14.11](https://www.python.org/downloads/release/python-31411/), scroll down to **Files** and click **macOS installer**. |
| Open the downloaded file `python-3.14.11-amd64.exe`. **Before you click anything else, tick "Add python.exe to PATH"** at the bottom of the window. | Open the downloaded file `python-3.14.11-macos11.pkg`. |
| Click **Install Now**. At the end it says "Setup was successful". | Click **Continue** until **Install**. The Mac asks for your own password. At the end it says that the installation was successful. |

The page may offer a newer Python, for example 3.15. Take 3.14 all the same: dbt, a tool that you'll meet in the middle of the course, names 3.14 as the newest version it supports.

## 3. Put the folder where the course expects it

The videos call it `de-course`, and it lies in your home folder.

| Windows | Mac |
|---|---|
| Open the Explorer, click into the address line at the top, type `%USERPROFILE%` and press Enter. This is your home folder. | Open the Finder. In the menu at the top choose **Go**, then **Home**. This is your home folder. |
| Drag the folder `practice` into it. | Drag the folder `practice` into it. |
| Click it with the right mouse button, choose **Rename**, and type `de-course`. | Click it once, press Enter, and type `de-course`. |

**A right result:** `de-course` lies beside Documents and Downloads. From now on, "the folder `practice`" on a page of this course means this folder. A file called `practice/mixed/campsite.csv` is in `de-course/mixed`.

## 4. Open the terminal

**Mac.** Press Command and the space bar, type `terminal`, press Enter. A window opens with your name and a `%` at the end of the line.

**Windows.** The videos use a terminal in which the commands are the same as on a Mac. It's called Git Bash and comes with the program Git, which you'll need later anyway.

1. Open [git-scm.com/downloads/win](https://git-scm.com/downloads/win) and click **Git for Windows/x64 Setup**. The version is 2.56.1.
2. Open the downloaded file. It asks many questions. You can leave every answer as it is and click **Next** each time, then **Install**.
3. Open the Start menu, type `git bash`, press Enter. A window opens with your name and a `$` in the line.

Don't take "Command Prompt" or "PowerShell" for this course. Some commands are missing there.

Now type this and press Enter, in both systems:

```text
pwd
```

**A right result:** one line with your name, `/Users/sam` on a Mac or `/c/Users/sam` on Windows. That's your home folder. Then go into the course's folder:

```text
cd de-course
```

Nothing is printed. That is how this command says yes.

**To paste:** Command and V on a Mac. In Git Bash the right mouse button and **Paste**, because Ctrl and V does something else there.

## 5. Install duckdb

duckdb is the small database program that answers your queries. Python fetches it. This is the one line that needs the internet.

| Windows | Mac |
|---|---|
| `python -m pip install duckdb==1.5.6` | `python3 -m pip install duckdb==1.5.6` |

**A right result:** a few lines, the last important one says `Successfully installed duckdb-1.5.6`. A line about "a new release of pip" may follow; you can leave it alone.

There is a newer duckdb. The videos were made with 1.5.6, so your messages will match what you see there.

**One difference to remember.** The pages of this course write `python`. On a Mac you type `python3`. The rest of the line is the same.

## 6. See that it works

Type:

```text
python check_setup.py
```

**A right result:**

```text
ok       Python 3.14.11
ok       duckdb 1.5.6
ok       data/hospitals.csv
ok       the folder is /Users/sam/de-course
ok       5419 hospitals counted

Everything works. You are ready for the course.
```

On Windows the folder is written `C:\Users\sam\de-course`. If a line says NOT YET, the end of the answer tells you which step to repeat.

You are ready for the third video now.

## 7. The query tool, for the fourth video

This is the page in which you'll write your queries. In the terminal, still in `de-course`, type:

```text
python query.py
```

The terminal says:

```text
The query tool is open at http://127.0.0.1:8471. Ctrl+C ends it.
```

and your browser opens a page with a **Query box**. On the left stand the tables. If no page opens, type that address into your browser. It leads to your own computer, not into the internet.

There is a query in the box already. Click **Run**.

![The query tool: the tables on the left, the query box, the button Run, and the answer below it](query-tool.jpg)

The picture shows a later query, from the video about WHERE. Yours looks the same with other words in it.

**A right result:** "5419 rows, the first 200 are shown", and below it a table with names and ratings. Southeast Health Medical Center stands first with a 4.

Now click on `sample` on the left. Eight hospitals appear, and the query that shows them stands in the box.

**The terminal seems to hang?** It doesn't. It's busy with the query tool as long as the page is in use. If you need a terminal as well, open a second window and type `cd de-course` there.

**To stop:** click into the terminal and press Ctrl and C together. On a Mac too it is Ctrl, not Command. It says "Closed." Tomorrow you open the terminal, type `cd de-course`, then `python query.py`.

You can't break anything in here. If a table is damaged, stop the tool and type `python query.py fresh`. It builds all tables again and throws away the ones you made yourself.

## What goes wrong most often

**`command not found: python`, on a Mac.** Type `python3`.

**`python: command not found`, or the Microsoft Store opens, on Windows.** The tick at "Add python.exe to PATH" was missing. Start the Python installer again, choose **Modify**, click **Next**, tick **Add Python to environment variables**, click **Install**. Then close Git Bash and open it again. If the Store still opens, look in the Start menu for "Manage app execution aliases" and switch off the two lines with python.

**`No such file or directory`.** The terminal stands in another folder, or a letter is different. Type `pwd`. If the line doesn't end in `de-course`, type `cd ~/de-course`. The sign `~` means your home folder.

**`duckdb is missing`.** Step 5 went to another Python. Take the line from step 5 again, with the same word, `python` or `python3`, that you use for `query.py`.

**"The query tool can't start. It is probably running already".** Find the other terminal window and press Ctrl and C there.

## Remove everything again

1. Stop the query tool with Ctrl and C and close the terminal.
2. Delete the folder `de-course`. Your own work is in it, so copy what you'd like to keep.
3. duckdb goes away together with Python. Without removing Python: `python -m pip uninstall duckdb`.
4. Python on Windows: **Settings**, **Apps**, **Installed apps**, Python 3.14.11, **Uninstall**. On a Mac: move the folder Python 3.14 from Applications to the bin, and delete `/Library/Frameworks/Python.framework/Versions/3.14`. Other programs may bring a Python of their own; leave those alone.
5. Git on Windows: in the same list as Python.

Nothing of this course starts by itself or runs in the background.

Read on 29 December 2026: the release page of Python 3.14.11 on python.org, the download page of Git for Windows, and the pages of duckdb and dbt on pypi.org.
