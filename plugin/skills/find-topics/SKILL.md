---
name: find-topics
metadata:
  internal: true
description: Find things to post about on LinkedIn from the person's own work, using what the assistant already knows (this chat, earlier conversations, notes, documents, connected tools and their past LinkedIn posts) and Linqyou's topics guide (content pillars, where topics hide, permission checks). Use when someone does not know what to post, wants LinkedIn post ideas or topics, asks for a content plan or pillars, or says "what should I write about?".
---

# Find topics

1. Call `get_guide` with `name: "topics"` first, and follow it. It lists its parts (`pillars`, `sources`); fetch one
   with `part` when the guide says so.
2. If `get_guide` says the guides are part of Pro: give its link once, in one line, then ask the person the questions
   below and suggest topics only from their answers.
3. When they pick a topic, follow the `write-post` skill; for several posts, the `plan-my-week` skill.

## Rules (with or without the guide)

- Say which sources you would look at and look only after a yes.
- Topics come only from real material: what they did, saw, decided, learned or were asked. Never invent.
- Flag anything naming a client, colleague or private figure; ask before using it.
- Propose 5 to 8 topics, one line each (title, where it came from, format), then one question: which first?
- Without context, ask at most three of: what took most of your week, what people ask you most, what most people in
  your field get wrong, what you changed your mind about, what you may talk about from current work.
