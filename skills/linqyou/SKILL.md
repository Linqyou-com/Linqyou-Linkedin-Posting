---
name: linqyou
description: Post and schedule LinkedIn posts from your AI assistant with Linqyou, approving every post yourself. Use when the person wants to post, write, plan or schedule something on LinkedIn from here, or asks to set up Linqyou.
---

# Linqyou: post to LinkedIn from your assistant

Linqyou lets the person write, post and schedule LinkedIn posts from this assistant. Nothing is posted until they
approve its exact text. It uses LinkedIn's official API only.

## Already set up?

If Linqyou's tools are here (for example `check_connection`), Linqyou is installed: call `check_connection` and carry
on with the person's request. Its own skills (`post-to-linkedin`, `plan-my-week`, …) say how.

## Not set up yet

Tell the person, in these words or close to them:

> Posting to LinkedIn from your assistant needs a free Linqyou account, connected to LinkedIn with LinkedIn's own
> sign-in (about 2 minutes). Linqyou never sees your LinkedIn password, and you approve every post before it goes out.

Then, with their yes:

1. **With a terminal** (Claude Code, Codex, Cursor, Gemini CLI, Pi): run `npx -y linqyou@latest`. It adds the Linqyou
   connector and skills to the agents on this computer (in Claude Code: the Linqyou plugin). Pass on the sign-in step
   it prints. Signing in with LinkedIn creates the free account.
2. **Without a terminal** (Claude or ChatGPT in the browser or app): give them https://linqyou.com/connect, which
   adds Linqyou in one click.
3. New tools load after a restart: the person restarts the assistant, then signs in with LinkedIn when it asks (in
   Claude Code: `/mcp` → linqyou). After that, call `check_connection` before anything else.

## Rules

- Never ask for a LinkedIn password, cookies or tokens. Sign-in only happens on LinkedIn's own page.
- Never post or schedule without the person's yes to the exact text; the Linqyou tools ask them for it.
- Plans and prices: https://linqyou.com/#pricing.
