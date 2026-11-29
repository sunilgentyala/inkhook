---
name: ink-fold
description: Preview what a reader sees before the "see more" cut-off and check character limits for LinkedIn, X, Threads, newsletter subject lines and preheaders. Use whenever the user asks if a post is too long, where it gets cut, whether a hook is visible, or how a draft will look before publishing.
---

# ink-fold

The first two lines decide whether anyone reads the rest. Show the user exactly what is above the fold.

## Run

```
# <fold-folder> is the folder holding this SKILL.md (skills/ink-fold in a checkout)
python <fold-folder>/scripts/fold.py <platform> <draft.txt>
```

Platforms: `linkedin`, `x`, `threads`, `newsletter-subject`, `newsletter-preheader`.

## Read the result

- **Over the hard limit**: trim. Hard limits are published by the platforms.
- **First line longer than the fold**: the hook is cut mid-thought. Split it or shorten it.
- **Hook under 40 characters**: may not give a reader enough to want more. Consider adding the concrete detail.
- **Nothing signals more is coming**: add an open loop (a number, a question, a colon that promises a list).

## Be straight about the fold

Fold positions are approximations that platforms change without notice, and they differ between mobile and desktop. The script uses limits in `platforms.json` next to this SKILL.md. If the user finds their real fold differs, edit that file. Never tell the user the fold is exact.
