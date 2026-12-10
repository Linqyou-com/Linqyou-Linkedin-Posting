---
name: linkedin-connection
metadata:
  internal: true
description: Check whether the person's LinkedIn is still connected to Linqyou, for posting and for their LinkedIn data. Use when they ask if LinkedIn is connected or working, when a Linqyou tool fails with a connection, expired or reconnect error, or before the first post in a conversation.
---

# LinkedIn connection

0. No Linqyou tools here (no `check_connection`)? The skill came without its connector. Offer to set it up: with a terminal, ask the person, then run `npx -y linqyou@latest` and pass on how it says to sign in; without one, point them to https://linqyou.com/connect. Stop until it is connected.
1. Call `check_connection`.
2. Active: say so in one line and carry on.
3. Not active (expired, revoked or missing): reply with only this, then stop:

   Your LinkedIn connection needs renewing: https://linqyou.com/reconnect

## Their LinkedIn data (separate from posting)

- Members in the EU/EEA are asked once, right after signing in, to let Linqyou read their own LinkedIn data (profile,
  posts, connection counts). `get_my_linkedin_data` says its `status`.
- `eu_only`: LinkedIn offers this only in the EU/EEA. Say so once; posting works as usual.
- `none`, `declined` or `expired`: they can turn it on in Linqyou Settings; give the `connectUrl` once. Never retry for
  them.
- A missing data permission never blocks posting.

## Rules

- For posting, give only the reconnect link. No retries, no other tools, no workarounds, no steps of your own.
- Never ask for a LinkedIn password, cookies, tokens or a screenshot of LinkedIn. Linqyou uses LinkedIn's official
  sign-in only.
- After they say they reconnected, call `check_connection` once more before posting.
