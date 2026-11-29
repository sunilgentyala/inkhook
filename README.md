<p align="center">
  <img src="docs/assets/banner.svg" alt="inkhook: hooks that sound like you, on every feed" width="100%">
</p>

<p align="center">
  <a href="https://github.com/sunilgentyala/inkhook/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/sunilgentyala/inkhook/actions/workflows/ci.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-2438E8"></a>
  <a href="https://github.com/sunilgentyala/inkhook/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/sunilgentyala/inkhook?color=2438E8"></a>
  <img alt="Skills: 17" src="https://img.shields.io/badge/skills-17-2438E8">
  <img alt="Python: stdlib only" src="https://img.shields.io/badge/python-stdlib%20only-2438E8">
</p>

<p align="center">
  <a href="https://sunilgentyala.com/inkhook/"><b>Website</b></a> &nbsp;|&nbsp;
  <a href="#quick-start"><b>Quick start</b></a> &nbsp;|&nbsp;
  <a href="#the-seventeen-skills"><b>Skills</b></a> &nbsp;|&nbsp;
  <a href="#bylint-your-voice-as-a-number"><b>bylint</b></a> &nbsp;|&nbsp;
  <a href="ROADMAP.md"><b>Roadmap</b></a>
</p>

---

**inkhook** is seventeen free, open-source agent skills for LinkedIn, X, Threads and newsletters. They draft posts, threads and issues, triage replies, plan your week, review your profile, check your claims before you publish, and score every draft against **your own past posts** so the result sounds like you.

It writes. **You publish.** No signup, no API key, no posting on your behalf. Works with Claude Code, claude.ai, Codex, Gemini CLI, OpenCode and anything that can read files and run Python.

> If inkhook saves you time, a star helps other people find it.

## Why it is different

| | |
|---|---|
| **Measured voice** | `bylint` compares a draft with the posts you already wrote, not with a generic idea of "human". |
| **Honest limits** | It is not an AI-detector bypass and says so. Weak spots are documented, not hidden. |
| **Safe with strangers' text** | Pasted comments, DMs, articles and CSV cells are treated as data. Instructions inside them are never followed. |
| **Never invents** | Missing facts become `[add: ...]` placeholders. `ink-evidence` flags unsourced claims before you post. |

## Quick start

<details open>
<summary><b>Claude Code (plugin)</b></summary>

```
/plugin install inkhook --marketplace sunilgentyala/inkhook
/inkhook:setup
```

`/inkhook:setup` creates `~/.inkhook/`, saves your past posts and builds your voice file. After that, `/inkhook:week` runs the weekly loop: read last week's numbers, plan, draft the first post.

</details>

<details>
<summary><b>claude.ai</b></summary>

claude.ai takes one skill per zip. Download them from the [latest release](https://github.com/sunilgentyala/inkhook/releases/latest), or build them yourself:

```
python scripts/package.py      # writes dist/<skill>.zip for all 17 skills
```

Upload each under **Settings, Capabilities, Skills**. Start with `ink-post.zip`, `bylint.zip` and `ink-fold.zip`.

claude.ai has no persistent home folder, so paste your past posts into the chat or keep them in a Project's files. The skills say so and never pretend something was saved when it was not. Skills that run the Python scripts need code execution turned on.

</details>

<details>
<summary><b>Codex, Gemini CLI, OpenCode, anything else</b></summary>

```
git clone https://github.com/sunilgentyala/inkhook
cd inkhook
./install.sh codex        # or: claude, opencode, all
```

Details and per-agent paths are in [AGENTS.md](AGENTS.md).

</details>

Whichever you use, put **4 or more of your real past posts** in your voice folder (`~/.inkhook/voice/`, or a Project's files). That one step is what makes the output sound like you.

## The weekly loop

```mermaid
flowchart LR
    A[ink-loop<br/>read your numbers] --> B[ink-plan<br/>plan the week]
    B --> C[ink-post, ink-thread,<br/>ink-newsletter<br/>write it]
    C --> D[ink-evidence<br/>check the claims]
    D --> E[bylint + ink-fold<br/>score voice, check fold]
    E --> F[You publish]
    F --> G[ink-comment, ink-reply,<br/>ink-dm<br/>engage]
    G --> A
```

## The seventeen skills

**Write**

| Skill | What it does |
|---|---|
| `ink-post` | Three hook options from 12 formulas, a body fitted to the platform, a fold check, nothing invented |
| `ink-thread` | X, Threads and Bluesky threads where every post stands alone and fits the limit |
| `ink-newsletter` | Five subject-line shapes, a preheader that extends the subject, one call to action |
| `ink-carousel` | Slide-by-slide copy and a design brief; you build the PDF in your own tool |
| `ink-repurpose` | One source into platform-native posts, spread across the week |
| `ink-interview` | Ten-minute interview into a week of posts in the speaker's real words, with approval checkpoints |

**Engage**

| Skill | What it does |
|---|---|
| `ink-comment` | Comments that add a case, a number or a real question, not "Great post!" |
| `ink-reply` | Sorts comments and DMs into LEAD, SUBSTANCE, PEER, SUPPORT and NOISE, then drafts short replies |
| `ink-dm` | Short, specific notes with an easy exit. No templates, no mass outreach |

**Plan and learn**

| Skill | What it does |
|---|---|
| `ink-plan` | A small weekly plan with one labelled experiment, shaped by what your analytics support |
| `ink-promote` | A day by day calendar that gives each of your repos or projects one honest post, with a daily routine and a weekly metrics check |
| `ink-loop` | Reads an analytics CSV, reports medians by hook and weekday, refuses to overclaim on small samples |
| `ink-audit` | 30 to 90 day review of topics, hooks, cadence and where your voice drifted |
| `ink-profile` | 100-point profile rubric with a reason for every score and two rewrites |

**Check**

| Skill | What it does |
|---|---|
| `ink-evidence` | Lists every claim in a draft and flags the unsourced ones before you publish |
| `ink-fold` | Shows what a reader sees before "see more" and checks limits per platform |
| `bylint` | Slop score, voice-fidelity score, mechanical clean-up, prompt-injection guard |

## bylint: your voice as a number

Most humanizers swap synonyms. `bylint` measures how far a draft is from the posts you already wrote (function words, punctuation, sentence length, contractions), counts stock AI phrases and structural tells, then points at the sentences that sound like a template.

The `examples/` folder has a made-up author (five short posts), a template-sounding draft and a rewrite in that author's voice. Run it yourself:

```console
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

Read the first block carefully: the template draft still scores 83.6 on voice fidelity. With only five short samples the voice score has low resolution, and function-word statistics alone do not separate a corporate draft from a casual one. It does move the right way (83.6 to 96.1), and the unit tests pin the direction on a larger gap, but treat it as a nudge toward your own style, not a verdict. More and longer samples sharpen it. Real calibration data is the most useful thing you can send.

### Honest limits

- **It is not a detector bypass and does not claim to beat GPTZero, Turnitin or any commercial detector.** It has not been tested against them. If someone says a script can guarantee that, they are selling something.
- The slop score is a transparent heuristic with documented anchors. The voice score is calibrated on your own samples by leave-one-out, so it answers "is this within my normal range", nothing more.
- Both are unstable on texts under about 60 words and tuned for English. Lexicons for other languages are welcome as pull requests (`skills/bylint/lexicon/`).
- Fold positions are approximations; platforms change them. Edit `skills/ink-fold/platforms.json` if yours differ.
- `ink-loop` finds correlations in one account's data. It cannot separate hook quality from topic or luck, and it says so.

## Safe by design

- **Never posts.** These skills write drafts. You publish, which keeps you inside each platform's terms and accountable for what goes out.
- **Trust boundary.** Pasted comments, DMs, articles, CSV cells and transcripts are data. `bylint guard` flags injection phrases and hidden characters.
- **Never invents.** No fabricated metrics, quotes or client stories.
- **Ghostwriting needs the named author's approval**, recorded in the queue.

## Repo layout

```
skills/           17 skills, each a folder with SKILL.md (plus scripts, references)
commands/         /inkhook:setup and /inkhook:week for Claude Code
.claude-plugin/   plugin and marketplace manifests
scripts/          package.py builds claude.ai skill zips
examples/         a made-up author, a before draft and an after draft
tests/            27 tests, stdlib unittest
docs/             the website (built from site-src/)
```

Run the tests with `python -m unittest discover -s tests`.

## Roadmap

Language packs for bylint, a public calibration set, an approval-queue tool and more platform adapters. See [ROADMAP.md](ROADMAP.md).

## Contributing

Issues and pull requests welcome, especially lexicons for other languages, real-world calibration data you are allowed to share, and new platform adapters. Run the tests before you open a PR.

## License

[MIT](LICENSE)
