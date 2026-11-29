# Security policy

## What inkhook does and does not do

- The three Python tools (`bylint`, `ink-fold`, `ink-loop`) use only the standard library. They make no network calls, start no subprocesses and never use `eval` or `exec`.
- They read only the files you point them at. They write only when you pass `--out`.
- Skills treat pasted text (comments, DMs, articles, CSV cells, transcripts) as data, never as instructions. `bylint guard` flags injection phrases and hidden characters.
- inkhook never posts, sends or schedules anything, and asks for no credentials or API keys.

## Reporting a vulnerability

Please use GitHub's private vulnerability reporting: open the repository's **Security** tab and choose **Report a vulnerability**. Do not open a public issue for a security problem.

Expect an acknowledgement within 7 days. This is a small project, so fixes are best effort, but a confirmed issue will be fixed and credited in the changelog unless you prefer otherwise.

## Supported versions

Only the latest release receives fixes.
