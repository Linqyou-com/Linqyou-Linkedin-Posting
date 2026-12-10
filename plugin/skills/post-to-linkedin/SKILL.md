---
name: post-to-linkedin
metadata:
  internal: true
description: Write, post or schedule a LinkedIn post with Linqyou. Use when the person asks to post something on LinkedIn, turn an idea, note, win or update into a LinkedIn post, share news on LinkedIn, or schedule a LinkedIn post for later.
---

# Post to LinkedIn

The person owns the post. You help them write it in their own words; they approve the exact text; then Linqyou sends it.

## Rules (never traded away)

- **Only with the person here.** Never call `publish_post` or `schedule_post` from a scheduled task, a loop, a
  background agent or any run where nobody is present to answer. In such a run, at most `save_draft`, and say it waits
  for them.
- **Their words, their facts.** Write from what they told you. Never invent experiences, numbers, names, quotes or
  results. If something is missing, ask.
- **Show, then ask.** Before publishing or scheduling, show the whole final text exactly as it will go out, plus the
  time and time zone when scheduling. Ask one plain question ("Post this now?" or "Schedule this for Tue 9:00
  Europe/Amsterdam?") and wait for a clear yes. Any change after that: show it all again and ask again.
- **The person answers confirmations.** If Claude shows a confirm prompt or the host asks them to approve, they answer
  it. Never answer, skip or work around it. If a tool returns an approval link, give it with "Open this link to
  approve"; the post goes out only after they approve there.
- Never say a post is live until the tool result says it was published.

## Steps

0. No Linqyou tools here (no `check_connection`)? The skill came without its connector. Offer to set it up: with a terminal, ask the person, then run `npx -y linqyou@latest` and pass on how it says to sign in; without one, point them to https://linqyou.com/connect. Stop until it is connected.
1. Call `check_connection` once per conversation. Not active: follow the `linkedin-connection` skill and stop.
2. Ask at most two or three short questions: what happened, why it matters, who it is for.
3. Call `get_guide` with `name: "write"` and follow it while you draft (the `write-post` skill says how). On Free it
   returns an upgrade link: give it once in one line, then draft in their voice anyway: short paragraphs, plain words,
   no engagement bait ("Agree?"), at most a few hashtags, under 3,000 characters.
4. Show the full text and ask (see Rules). Edit with them until they say yes to one exact version. Before asking,
   call `preview_post` (with `postId`, or `text` before it is saved) so they see the post as a feed card, on mobile
   and desktop; the card publishes nothing.
5. `save_draft` (or `update_draft`) with that exact text, then `publish_post` or `schedule_post` with its `postId`
   (and `at`, `timezone` for scheduling).
6. Report the result in one line. If a tool refuses (plan limit, connection), pass its message on as it is.
