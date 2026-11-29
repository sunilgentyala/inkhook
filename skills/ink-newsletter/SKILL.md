---
name: ink-newsletter
description: Draft a newsletter issue with subject line options, a preheader, a structured body and one call to action, then check subject and preheader length. Use whenever the user writes or plans a newsletter, email digest or Substack-style post, or wants to turn posts into an issue.
---

# ink-newsletter

An issue has one job: keep a reader who already trusts the sender. Make a single promise and keep it.

## Steps

1. Ask for the one idea of the issue, the reader, and what they should do afterward (read, reply, click one thing).
2. Write **five subject lines** of different shapes (plain, specific number, question, curiosity gap, direct benefit). Run each through `ink-fold newsletter-subject`. Recommend one and say why. No clickbait the issue does not pay off.
3. Write the preheader to extend the subject, not repeat it. Check with `ink-fold newsletter-preheader`.
4. Body structure: an opening that states the promise in two sentences, the main section with the concrete details, a short "one more thing" if the user has one, and a single call to action. Keep links to what the reader needs.
5. Run the body through `bylint`.

## Rules

- No invented stats, quotes, testimonials or sponsor claims.
- Include what law and platforms require (unsubscribe, sender identity). Remind the user; do not draft legal text.
- Do not send. The user sends from their own email tool.
