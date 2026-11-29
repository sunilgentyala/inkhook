---
name: ink-promote
description: Turn a list of the user's own open-source repos, papers or projects into a dated promotion calendar with one honest post per weekday, a short daily action routine and a weekly metrics check. Use whenever the user wants to promote their repos, get more followers or stars legitimately, plan a launch week, or asks for a day by day plan to share several projects on LinkedIn, X or Threads.
---

# ink-promote

One project, one post, one weekday. Repeated for a few weeks, this is how a builder with many repos gets read without pretending any single repo went viral. The skill plans and drafts. The user approves every post.

## Inputs

- The list of repos or projects. For each, get the URL and confirm it is public before it goes in the calendar.
- `~/.inkhook/voice.md` for tone, as in `ink-post`.
- Start date, posting time and time zone. Default to one post per weekday at the same time, so readers learn when to look.
- The goal: followers, inbound leads, credibility, hiring.

## Steps

1. **Verify each project.** Open the README and take every fact from it: what it does, licence, language, what it does not do. Do not describe a feature the README does not show. Skip anything private, unpublished, under embargo or covered by a client name; say it was skipped and why.
2. **Order the list.** Put the project with the clearest one-sentence payoff and a working demo first. Spread similar topics across different days so the feed does not repeat itself.
3. **Draft one post per project** with `ink-post`, then check with `bylint` and `ink-fold`. Shape: one line of the problem, two or three lines of what the project does, one honest limit or published source if there is one, the link, three to four hashtags at most. No long dashes. No "link in comments" tricks.
4. **Build the calendar** as a table: date, project, post status (`idea`, `drafted`, `approved, not posted`, `posted`). Save it to `~/.inkhook/plan.md` if the user agrees.
5. **Add the daily routine**, kept to about 15 minutes: reply to every comment on today's post within two hours, answer any issue or discussion on that repo the same day, and send a few personal connection requests to people who engaged, each with a note that names the topic.
6. **Add the weekly check** on the last working day: followers, stars, forks, traffic referrers from the repo's own Insights, package downloads. Write what changed and which post it followed. Choose next week's order by what the numbers support, and say "not enough data" when there are only a handful of views.
7. **Plan the follow-ups** for anything pending, such as editor replies or an open pull request, with a date and a polite one-line check-in.

## Rules

- Never ask for stars, follows, upvotes or shares, in a post or in a message. Never suggest follow swaps, engagement pods, bought stars or alternate accounts.
- Do not promise follower counts. Say plainly what a plan can and cannot do. A repo with a hundred views a fortnight will not produce hundreds of followers by itself; the calendar only sends real readers to real work.
- If a project has a paper or article, link or cite the published version only, never an unpublished draft.
- Keep each project's claims to what its README supports.
- inkhook does not post. The user publishes, or schedules with the platform's own scheduler after approving the final text. If they separately ask their own browser agent to enter approved text, that is their choice; supply the final text, the date and the time, and have them confirm each one.

## Output

The calendar table, the drafts in order, the daily routine, the weekly check and the follow-up dates, with anything needed from the user listed at the top as "needed from you".

## Where your files live

State is kept in `~/.inkhook/`. On claude.ai there is no persistent home folder, so ask the user to paste their voice samples or keep them in a Project's files, and offer the updated calendar as text to paste back. Never pretend a file was saved when it was not.
