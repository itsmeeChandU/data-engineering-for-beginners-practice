# 48. It fails at six in the morning

Keep it running · 4:54 · [watch the video](https://youtu.be/egemwLxk6Kw)

At six in the morning a server is busy for two minutes. One plan wakes somebody for nothing, another waits and is done before breakfast. You decide on an ordinary afternoon who gets rung, when, and why.

**Who you hear:** Maya, your teacher. All voices are made by a computer.

## Do it yourself

Paper: A theatre's program fetches the evening's bookings at 15:00. The box office needs them at 16:00. The booking server is sometimes busy for a few minutes. On call this week is Hanna, and next week Yusuf.

1. Write a plan of five lines: when it starts and how it repeats; what gets another try; what doesn't; who is rung and when at the latest; what the later steps do in the meantime.
2. Test it on three afternoons: the server is down for three minutes; it is down all afternoon; it answers 401 at once.
3. A colleague proposes "try every second until it works". Give two reasons against it.

<details>
<summary>Open the solution when you have an answer of your own</summary>


One plan that holds:

- Start at 15:00. Tries again after 1, 2, 4 and 8 minutes, so the fifth and last is at 15:15.
- 503 and 429 get another try.
- 401, 403 and 404 don't. They ring somebody at once.
- After the last try, at 15:15, the person on call is rung. This week that is Hanna, and the list with the numbers hangs beside the plan.
- "Print the seat list" and "send the reminder" don't start before the bookings are there.

Three minutes down: the tries at 15:00, 15:01 and 15:03 meet a busy server or its last moments, and 15:07 at the latest succeeds. Nobody is rung. All afternoon: Hanna is rung at 15:15 and has forty-five minutes. The 401: she is rung at 15:00, because the server doesn't accept us and waiting won't change that.

Every second means 3,600 questions an hour to a server that is already struggling. And nobody hears about it, since the program never gives up and so never rings.

If your plan says "ring somebody", put a name there. "The team" doesn't pick up the phone.

</details>

[← 47. The nightly job is green. Why is the data still missing?](047-the-nightly-job-is-green-why-is-the-data-still-missing.md) · [All videos](../README.md#the-videos) · [49. A machine that isn't yours →](049-a-machine-that-isnt-yours.md)
