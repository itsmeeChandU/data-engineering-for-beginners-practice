# 44. Your ticket runs out in the middle

Data from outside · 6:08 · [watch the video](https://youtu.be/M9PWrwfEWWg)

Page seven of twelve is refused, and the ticket was good a second ago. "Who are you?" and "You may not" sound alike and need different answers: one a new ticket, the other a letter.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

Paper: Your program downloads the bookings of a hotel portal. Here are six replies from one week. Sort them: a new ticket helps, or somebody has to write to the portal.

```text
A  403  token accepted, bookings of other hotels are not visible to you
B  401  this session has ended
C  401  forbidden
D  403  please sign in as an administrator
E  401  no ticket was sent
F  403  your contract ended on 30 June
```

1. Which reply has words that lead you astray?
2. Reply B came at page 19 of 40. Which page does the program ask for next?
3. After C, the program fetched a new ticket and got 401 again. What now?
4. A colleague writes a rule: "On any refusal, get a new ticket and try again." What happens with F?

<details>
<summary>Open the solution when you have an answer of your own</summary>


A new ticket: B, C, E. Write to the portal: A, D, F. The number decides, all three 401 on one side and all three 403 on the other.

C misleads with the word forbidden, and D with "please sign in". D knows very well who you are; you aren't an administrator, and a fresh ticket won't make you one.

After B, the program signs in and asks for page 19 again. Page 20 would leave a hole of one page, and starting from page 1 would fetch 18 pages twice.

A second 401 right after a new ticket means that the sign-in itself isn't accepted, so the program stops and a person looks. Otherwise it goes round in circles.

With F, the colleague's program signs in, is refused, signs in, is refused, all night, for a contract that ended in June. A limit of one new ticket for each refusal would have stopped it at once.

</details>

[← 43. The key in the commit](043-the-key-in-the-commit.md) · [All videos](../README.md#the-videos) · [45. When they call you →](045-when-they-call-you.md)
