---
description: "Set up inkhook once: create the ~/.inkhook folder, your voice file and your past-post samples"
---

Set up inkhook for this user.

1. Check whether `~/.inkhook/` exists. If it does not, tell the user what you will create (`voice.md`, a `voice/` folder for past posts, and later `queue.md`, `plan.md`, `insights.md`) and ask before creating it.
2. Ask for 4 or more of their real past posts (40 or more words each). Save each as its own .txt file in `~/.inkhook/voice/`. Do not invent or edit them.
3. Interview them in five short questions to fill `~/.inkhook/voice.md`: who they write for, how they sound, words they never use, topics they own, topics they will not post about. Use their words.
4. Run the bylint skill's `score` command on one of their own posts with `--voice ~/.inkhook/voice` as a sanity check, and explain the result in plain words, including that the voice score has low resolution with few samples.
5. Finish by listing the next three things they can try: `ink-plan` for this week, `ink-post` for one idea, `ink-profile` for their profile.

Never post, send or schedule anything. Never claim bylint beats AI detectors.
