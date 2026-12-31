# 17. Counting with a list and a finger

Keep your work, and let a program repeat it · 6:34 · [watch the video](https://youtu.be/nffIACKidwg)

Before the computer counts, your finger does. You go down a list of names, look each one up on a sheet of paper, add one, and find that a five-line Python program does nothing else.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## The question at the end of the video

<details>
<summary>Open the answer</summary>


It keeps each different name once, with one number beside it, in the order the names first came. It lets go of the lines themselves: which hospitals they were, and in which order the later ones arrived. If you need those, you have to go back to the list.

</details>

## Do it yourself

Paper: A bakery's orders come in as one list. Play the program with a pencil.

```text
names = ["rye", "bun", "rye", "rye", "oat"]
counts = {}
for name in names:
    counts[name] = counts.get(name, 0) + 1
print(counts)
```

1. Write your paper after each of the five names. The program prints only the last one.
2. A colleague changes the 0 in the fourth line to a 1. Play the program again. Which counts are wrong, and by how much?
3. The third order was "Rye" with a capital letter. What would the paper say?
4. Can you tell from the final paper who came first in the queue?

<details>
<summary>Open the solution when you have an answer of your own</summary>


After the names: rye 1. Then bun 1 beside it. Rye 2. Rye 3. Oat 1. The program prints:

```text
{'rye': 3, 'bun': 1, 'oat': 1}
```

With the 1, every name starts one too high: rye 4, bun 2, oat 2. The number in `get` is what your hand writes for a name that isn't on the paper yet, and before the first order nobody has ordered anything. Notice that every total is wrong by exactly one. A check of the biggest number alone, "rye is on top", would have found nothing.

"Rye" would get a line of its own: rye 2, bun 1, Rye 1, oat 1. For the program these are different names.

The paper keeps one number for each name. It no longer knows the order of the queue. If you need that, you need the list.

</details>

[← 16. Save points with Git](016-save-points-with-git.md) · [All videos](../README.md#the-videos) · [18. The same count on the real file →](018-the-same-count-on-the-real-file.md)
