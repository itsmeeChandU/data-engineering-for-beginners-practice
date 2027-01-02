# Run it with a click

Every program of this course stands in a list in Visual Studio Code. You choose a line, click the green arrow, and read the answer. That's how most people start a program at work while they're writing it.

You need Python and Visual Studio Code. The first setup page of this course shows both.

## Once: two things to set up

1. **Open the folder.** In Visual Studio Code choose **File**, **Open Folder**, and choose `de-course`. Take the whole folder, and not one of the folders inside it, or the list stays empty. When it asks whether you trust the authors, look into a few files and then choose yes; without it nothing can be started.
2. **Add Python.** On the left click **Extensions**, the four squares. Type `python` into the search box, choose the one named **Python** by Microsoft, and click **Install**. It may have asked you already at the bottom right; then you click Install there.

## Each time: three clicks

![The three places to click: the arrow with the small bug on the left, the list at the top, and the green arrow beside it](run-list.jpg)

1. On the left choose **Run and Debug**, the arrow with the small bug.
2. Click the list at the top and choose the line that your task names. It begins with the number of the video, or with `mixed` and the number of the mixed page. Type the number into the search box, and only the lines of this video stay.
3. Click the green arrow to the left of the list.

![The answer of the program stands in the terminal, at the bottom of the window](run-answer.jpg)

**A right result:** the lower part of the window opens, and below a long line that Visual Studio Code writes for itself stands the answer of the program.

Changed a file? Save it first, with Ctrl and S, on a Mac Command and S. A dot beside the file's name means that it isn't saved yet. Then click the green arrow again. The list remembers your line.

**A program that keeps running**, for example a small server, is stopped with the red square in the bar at the top. You can start a second program meanwhile: choose its line and click the green arrow again. At the right edge of the terminal you switch between the two.

**A line with "asks for your words"** opens a box at the top. Type what belongs behind the name of the program and press Enter.

## What goes wrong most often

**"Couldn't find a debug adapter".** You were quicker than the Python extension, which is still waking up. Close the message and click the green arrow again. If it comes every time, the extension from the step "Add Python" is missing.

**There is no list, only a button that says "Run and Debug".** You have opened a folder inside `de-course`, or a single file. Choose **File**, **Open Folder**, and take `de-course` itself. If you opened the right folder, your copy may be older than this page: download it again.

**"No module named ...".** The program found another Python than the one in which you installed the packages. In the setup page, do the line with `pip install` once more, and then close Visual Studio Code and open it again.

**Nothing has changed after your repair.** The file wasn't saved.

## And the terminal?

Below the list of each task you can open "The same, typed in a terminal". On a server there is often no window to click in, and then you need it. At your own desk, take whichever you like.

Tried on 1 January 2027 with version 1.151 in a browser on Linux. On Windows and on a Mac the same places have the same names.
