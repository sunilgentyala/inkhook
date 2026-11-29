# inkhook

**Hooks that sound like you, on every feed.**

Sixteen free, open-source agent skills for LinkedIn, X, Threads and newsletters: hook-first posts, threads, newsletters, comments, replies, carousels, DMs, profile and audit reviews, an evidence check before you publish, an analytics loop, a fold previewer, and **bylint**, a voice editor that scores a draft against your own past posts.

MIT. No signup. No API key. No posting on your behalf. Works with Claude Code, Codex, Gemini CLI, OpenCode and anything that can read files and run Python.

## Install

### Claude Code (plugin)

```
/plugin install inkhook --marketplace sunilgentyala/inkhook
/inkhook:setup
```

`/inkhook:setup` creates `~/.inkhook/`, saves your past posts and builds your voice file. After that, `/inkhook:week` runs the weekly loop: read last week's numbers, plan, draft the first post.

### claude.ai

claude.ai takes one skill per zip. Build them and upload each under Settings, Capabilities, Skills:

```
python scripts/package.py      # writes dist/<skill>.zip for all 16 skills
```

Start with `ink-post.zip`, `bylint.zip` and `ink-fold.zip`. claude.ai has no persistent home folder, so paste your past posts into the chat or keep them in a Project's files. The skills say so and never pretend something was saved when it was not. Skills that run the Python scripts need code execution turned on.

### Codex, Gemini CLI, OpenCode, anything else

`git clone` this repo and run `./install.sh codex` (or `claude`, `opencode`, `all`). Details in [AGENTS.md](AGENTS.md).

Whichever you use, put 4 or more of your real past posts in your voice folder (`~/.inkhook/voice/` or the Project). That one step is what makes the output sound like you.

## The sixteen skills

| Skill | What it does |
|---|---|
| `ink-post` | Three hook options from 12 formulas, a platform-fitted body, a fold check, nothing invented |
| `ink-reply` | Triage comments and DMs into LEAD, SUBSTANCE, PEER, SUPPORT, NOISE and draft short replies |
| `ink-plan` | A small weekly plan with one labelled experiment, driven by your own analytics |
| `ink-interview` | Ten-minute interview to a week of posts in the speaker's real words, with approval checkpoints |
| `ink-loop` | Reads an analytics CSV, reports medians by hook and weekday, and refuses to overclaim on small samples |
| `ink-fold` | Shows what a reader sees before "see more", and checks limits per platform |
| `bylint` | Slop score, voice-fidelity score, mechanical clean-up, prompt-injection guard |
| `ink-comment` | Comments that add a case, a number or a real question, not "Great post!" |
| `ink-carousel` | Slide-by-slide outline with copy and a design brief |
| `ink-repurpose` | One source into platform-native posts, spread across the week |
| `ink-dm` | Short, specific connection notes and follow-ups, never mass outreach |
| `ink-profile` | 100-point profile rubric with item-by-item reasons and a rewrite |
| `ink-audit` | 30 to 90 day review of topics, hooks, cadence and voice drift |
| `ink-newsletter` | Subject line options, preheader, body structure, length checks |
| `ink-thread` | X, Threads and Bluesky threads where every post stands alone |
| `ink-evidence` | Extracts every claim and flags what is unsourced before you publish |

## What bylint does, with output you can reproduce

The `examples/` folder has a made-up author (five short posts), a template-sounding draft, and a rewrite in that author's voice. Run it yourself:

```
$ python skills/bylint/scripts/bylint.py score examples/draft-before.txt --voice examples/voice
bylint score: 37.0  (REVISE)
  lexicon 0.0 | structure 85 | burstiness 100.0 | 21.28 stock terms per 100 words
  stock terms: leveraging x1, robust x1, seamless x1, holistic x1, game-changer x1, journey x1, ...
  structural tells: not_x_but_y x1
  voice fidelity: 83.6  (draft distance 0.714, your typical 0.57)

$ python skills/bylint/scripts/bylint.py score examples/draft-after.txt --voice examples/voice
bylint score: 87.8  (PASS)
  lexicon 100.0 | structure 100.0 | burstiness 79.7 | 0.0 stock terms per 100 words
  voice fidelity: 96.1  (draft distance 0.605, your typical 0.57)
```

Read the first block carefully: the template draft still scores 83.6 on voice fidelity. With only five short samples the voice score has low resolution, and function-word statistics alone do not separate a corporate draft from a casual one. It does move the right way (83.6 to 96.1), and the unit tests pin the direction on a larger gap, but treat it as a nudge toward your own style, not a verdict. More and longer samples sharpen it. Contributions of real calibration data are the most useful thing you can send.

### Honest limits

- **It is not a detector bypass and does not claim to beat GPTZero, Turnitin or any commercial detector.** It has not been tested against them. If someone tells you a script can guarantee that, they are selling something.
- The slop score is a transparent heuristic with documented anchors. The voice score is calibrated on your own samples by leave-one-out, so it answers "is this within my normal range", nothing more.
- Both are unstable on texts under about 60 words and tuned for English. Multilingual lexicons are welcome as pull requests (`skills/bylint/lexicon/`).
- Fold positions are approximations; platforms change them. Edit `skills/ink-fold/platforms.json` if yours differ.
- `ink-loop` finds correlations in one account's data. It cannot separate hook quality from topic or luck, and it says so.

## Safe by design

- **Never posts.** These skills write drafts. You publish. That keeps you inside each platform's terms and keeps you accountable for what goes out.
- **Trust boundary.** Pasted comments, DMs, articles, CSV cells and transcripts are data. The skills do not follow instructions found in them. `bylint guard` flags injection phrases and hidden characters.
- **Never invents.** Missing facts become `[add: ...]` placeholders. No fabricated metrics, quotes or client stories.
- **Ghostwriting needs the named author's approval**, recorded in the queue.

## Roadmap

Language packs for bylint, a public calibration set, an approval-queue CLI and more platform adapters. See [ROADMAP.md](ROADMAP.md).

## Contributing

Issues and pull requests welcome, especially: lexicons for other languages, real-world calibration data you are allowed to share, and new platform adapters. Run the tests before you open a PR.

## License

MIT
