# Changelog

## 0.3.0

- New skill `ink-promote`: turns a list of your own repos or projects into a day by day promotion calendar, one honest post per weekday, a daily routine and a weekly metrics check. It never asks for stars or follows and does not post for you.
- Skill count is now seventeen.

## 0.2.2
- Added `lite/`, a Markdown-only edition for directories that accept no scripts, built by `scripts/build_lite.py`.
- Added PRIVACY.md and linked it from the lite manifest.

- Fixed invalid YAML in the two slash command descriptions (now quoted).
- bylint reports "too short to score" under 15 words instead of a misleading 100.
- Clear errors for missing files and folders in bylint, ink-fold and ink-loop.
- bylint guard merges overlapping matches for one injection.
- Site description now says sixteen skills.
- CI: least-privilege token, actions pinned to commit SHAs, no persisted credentials.
- Added SECURITY.md.

## 0.2.1

- README redesign: banner, badges, collapsible install per agent, weekly-loop diagram, skills grouped by job.
- Rebuilt claude.ai skill zips.

## 0.2.0

- Claude Code plugin polish: author and repository metadata, `/inkhook:setup` and `/inkhook:week` commands, passes `claude plugin validate`.
- claude.ai: `scripts/package.py` builds one uploadable zip per skill; skills no longer assume a repo checkout path or a persistent home folder.

## 0.1.0

- Sixteen skills: ink-post, ink-thread, ink-newsletter, ink-comment, ink-reply, ink-dm, ink-carousel, ink-repurpose, ink-plan, ink-interview, ink-profile, ink-audit, ink-evidence, ink-loop, ink-fold, bylint.
- ROADMAP.md with planned language packs, calibration set and adapters.
- bylint: slop score, voice fidelity calibrated on your own posts, mechanical fix, prompt-injection guard.
- ink-fold: fold and limit preview for LinkedIn, X, Threads, newsletter subject and preheader.
- ink-loop: analytics CSV summary with small-sample caveats.
- Trust boundary for all third-party text. Multi-agent install notes. Unit tests and CI.
