# Linqyou: post to LinkedIn from your AI assistant

Write, post and schedule LinkedIn posts from Claude, ChatGPT, Claude Code, Codex, Cursor, Gemini CLI or Pi.
**You approve every post.** Linqyou uses LinkedIn's official API only.

Posting needs a free [Linqyou](https://linqyou.com) account, connected with LinkedIn's own sign-in (about 2 minutes).

## Install

Coding agents (Claude Code, Codex, Cursor, Gemini CLI, Pi):

```
npx linqyou
```

Claude Code plugin only:

```
/plugin marketplace add Linqyou-com/Linqyou-Linkedin-Posting
/plugin install linqyou@linqyou
```

Skill only ([skills.sh](https://skills.sh/Linqyou-com/Linqyou-Linkedin-Posting)): `npx skills add Linqyou-com/Linqyou-Linkedin-Posting`.
It guides your agent through the setup above.

Claude or ChatGPT in the browser: [linqyou.com/connect](https://linqyou.com/connect).

## What's here

- `skills/linqyou`: the setup skill listed on skills.sh.
- `plugin/`: the Claude Code plugin (connector, skills, and a hook that always asks before a post goes out).

This repository is published from Linqyou's main codebase; changes made here are overwritten.

MIT licence.
