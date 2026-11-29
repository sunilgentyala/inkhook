# Roadmap

Planned skills and work, in rough order. Nothing here is built until it appears in the changelog.

## Next

- **Language packs for bylint.** Lexicons and structural tells for French, Spanish, German, Portuguese, Arabic and Hindi. Needs native-speaker review, so each pack ships with a named reviewer.
- **Calibration set.** A small public, consented corpus of posts by volunteers, so the voice score can be validated beyond five samples. Method and results go in the README.
- **Approval queue CLI.** A tiny local tool for `~/.inkhook/queue.md`: statuses, who approved, nothing posted without it.
- **Platform adapter files.** Per-platform JSON for limits, formatting and link behavior, so adding a network is a data change.

## Later

- **ink-bluesky and ink-mastodon.** Short-form adapters.
- **ink-video-script.** Hook, beats and caption for short video, with on-screen text checks.
- **ink-calendar-export.** Export the plan as an .ics file for the user's own calendar.
- **ink-persona.** Several voices for one person (personal, company, newsletter) with separate voice folders.
- **ink-podcast-notes.** Show notes and quote cards from a transcript, with accurate timestamps.
- **ink-accessibility.** Alt text, readable emoji use, and caption checks.

## Not planned

- Auto-posting, scheduling bots, scraping, mass outreach, or anything built to defeat a platform's or a detector's rules.

Ideas and pull requests welcome. Open an issue first for new skills so the scope stays tight.
