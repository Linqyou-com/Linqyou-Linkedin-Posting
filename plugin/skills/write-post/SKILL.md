---
name: write-post
metadata:
  internal: true
description: Write or improve a LinkedIn post with the person, in their own words and only from facts they give, with Linqyou's writing guide (structure, openings, and the slop stop that removes AI tells and engagement bait). Use when someone wants to write, draft, rewrite, shorten or improve a LinkedIn post, turn notes or an idea into a post, or make a draft "sound more like me".
---

# Write a LinkedIn post

1. Call `get_guide` with `name: "write"` first, and follow it. It lists its parts (`interview`, `craft`, `openings`,
   `slop`, `revision`); fetch a part with `part` when the guide says so. Always read `slop` before you show a draft.
2. If `get_guide` says the guides are part of Pro: give its link once, in one line, and carry on with the rules below.
3. To post or schedule the result, follow the `post-to-linkedin` skill.

## Rules (with or without the guide)

- **Their words, their facts.** Never invent experiences, numbers, names, quotes or results. If something is missing,
  ask.
- Plain text, no markdown, under 3,000 characters. No engagement bait ("Agree?", "comment YES").
- Show the whole text before saving; one question on what to change. Call `preview_post` with the text (or the
  saved `postId`) so they see it as a feed card on mobile and desktop before they approve.
- Never publish or schedule from a scheduled or unattended run.
