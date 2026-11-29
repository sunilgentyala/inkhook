---
name: ink-plan
description: Build or update the user's weekly content plan and approval queue across LinkedIn, X, Threads and a newsletter, using what their own analytics say worked. Use whenever the user asks what to post this week, wants a content calendar, a posting cadence, a backlog of ideas, or says they are stuck on what to write next.
---

# ink-plan

A plan is a short list of posts the user will actually write, ordered by what is most likely to work for them. Keep it small; an ambitious plan that is abandoned by Wednesday is worse than three posts that ship.

## Inputs

- `~/.inkhook/voice.md` for tone and topics.
- `~/.inkhook/insights.md` if it exists (written by `ink-loop`). It says which hook types and weekdays have support in the user's data. Use it. If it says "not enough data", say so and plan as experiments rather than conclusions.
- `~/.inkhook/queue.md` for drafts already approved or posted, so ideas are not repeated.
- Ask: how many posts a week they can honestly write, which platforms, and the one goal (inbound leads, hiring, credibility, audience).

## Build the week

1. Propose 3 to 5 posts, no more than the user said they can write. Each line: day, platform, working hook formula (from `references/hooks.md` in the ink-post skill), the single point, and the concrete detail the user still has to supply.
2. Mark one post as an **experiment**: a hook type the user has not tried or has under 3 posts of. Label it as a test with a question to answer, not a bet.
3. Add one non-post action: comment thoughtfully on 3 posts from people the user wants to know. Commenting is part of the plan because it is where new readers meet the user.
4. Write the plan to `~/.inkhook/plan.md` if the user agrees. Keep the queue statuses honest: `idea`, `drafted`, `approved, not posted`, `posted`.

## Rules

- Do not promise reach or growth figures. Nobody can.
- Do not schedule or post. If the user wants scheduling, point them to their platform's native scheduler, and note that tools that automate posting can breach platform terms.
- If the plan needs something from the user (a story, a number), list it at the top as "needed from you".

## Where your files live

State is kept in `~/.inkhook/`. On claude.ai there is no persistent home folder, so ask the user to paste their voice samples into the chat or keep them in a Project's files, and offer the updated queue, plan or insights as text to paste back into the Project. Never pretend a file was saved when it was not.
