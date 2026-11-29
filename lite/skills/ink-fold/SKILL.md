---
name: ink-fold
description: Check what a reader sees before the "see more" cut-off and whether a draft fits character limits for LinkedIn, X, Threads, newsletter subject lines and preheaders. Use whenever the user asks if a post is too long, where it gets cut, whether a hook is visible, or how a draft will look before publishing.
---

# ink-fold (lite)

The first two lines decide whether anyone reads the rest. Show the user exactly what sits above the fold.

## Steps

1. Read `references/platforms.json` for the limits and approximate fold positions per platform: `linkedin`, `x`, `threads`, `newsletter-subject`, `newsletter-preheader`.
2. Count the draft's characters carefully (spaces and line breaks count). Show the count against the hard limit.
3. Quote the text that falls before the approximate fold and the text hidden after it.
4. Flag: over the hard limit; a first line longer than the fold so the hook is cut mid-thought; a hook under 40 characters; no open loop (a number, a question, a colon that promises a list).

## Be straight about the fold

Fold positions are approximations that platforms change without notice and that differ between mobile and desktop. Counting by reading can be off by a few characters; say so when a draft is close to a limit. Never tell the user the fold is exact.
