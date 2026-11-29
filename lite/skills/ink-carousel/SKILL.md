---
name: ink-carousel
description: Turn an idea or an existing post into a slide-by-slide carousel outline (LinkedIn PDF carousel or Instagram-style swipe post) with slide text, speaker notes and a design brief. Use whenever the user asks for a carousel, a swipe post, a slide deck post or a visual explainer for social.
---

# ink-carousel

A carousel is read one slide at a time, so each slide must make sense alone and make the next one tempting.

## Steps

1. Ask for the one takeaway and the audience. If the user has a post, use it as the source and keep its facts exactly.
2. Plan 7 to 10 slides:
   - **Slide 1**: the hook, readable in two seconds, under 12 words.
   - **Slides 2 to N-1**: one idea each, a headline of 10 words or fewer, and at most 25 words of support.
   - **Last slide**: the takeaway restated and one clear next step. No "follow for more".
3. For each slide output: `n | headline | support text | what the visual shows`.
4. Give a design brief: one typeface pair, two colors plus a neutral, minimum text size that stays readable on a phone, and consistent margins. Do not specify a brand the user has not named.
5. Run the slide text through `bylint` and flag any slide that sounds generic.

## Rules

- Do not invent statistics. Missing numbers become `[add: ...]`.
- Do not generate or claim to generate the final PDF. The user builds it in their design tool; offer to adjust copy once they see it.
- Keep one idea per slide. If a slide needs two, split it.
