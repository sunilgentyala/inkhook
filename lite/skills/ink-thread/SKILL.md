---
name: ink-thread
description: Build an X or Threads thread where every post stands alone and the first post earns the click, with per-post character checks. Use whenever the user wants a thread, a multi-post explainer, a tweetstorm or a reply chain on X, Threads or Bluesky.
---

# ink-thread

A thread is read in pieces, shared in pieces and abandoned in pieces. Make every piece worth keeping.

## Steps

1. Ask for the single takeaway and the reader. One takeaway per thread.
2. Outline 4 to 9 posts. Post 1 states the claim or the open loop in a form that could be a post by itself. Each later post carries one idea and one concrete detail. The last post gives the takeaway and, if the user wants, one pointer.
3. Number posts only if order matters. Do not add "1/" mechanically.
4. Write each post and check limits with `ink-fold x` (280 characters) or `ink-fold threads` (500). Report any over the limit and trim without losing the detail.
5. Run the full text through `bylint`.

## Rules

- No "A thread" or "Let's dive in". Start with the point.
- No invented numbers or quotes. Missing detail becomes `[add: ...]`.
- Do not post. The user posts and replies.
