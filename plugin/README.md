# Linqyou for Claude

Post and schedule to LinkedIn from Claude. **You approve every post.**

## Install

```
npx linqyou
```

That sets up every coding agent it finds (Claude Code, Codex, Cursor, Gemini CLI, Pi). Or, in Claude Code:

```
/plugin marketplace add Linqyou-com/Linqyou-Linkedin-Posting
/plugin install linqyou@linqyou
```

Then sign in when Claude asks: it opens linqyou.com, where you connect LinkedIn once.

## What it does

- **Linqyou connector** (`https://linqyou.com/mcp`): drafts, posts, schedules and lists your LinkedIn posts.
- **Skills**: `post-to-linkedin` (write a post with you in your words), `plan-my-week` (plan a few posts, approve each
  one), `linkedin-connection` (check the connection; when it lapsed, the reconnect link).
- **Pro skills**: `write-post` (write and improve posts, with the slop stop), `make-post-media` (images drawn in code,
  added to the post), `make-carousel` (a slide deck as a PDF document post), `make-document` (a checklist, one-pager,
  framework or template PDF), `linkedin-report` (a report from your LinkedIn analytics export). The visual ones work in
  your own style, set once. They follow Linqyou's guides (`get_guide`), which come with Pro.
- **A safety hook**: before any post is published or scheduled, Claude Code asks you, even if you allowed all tools.

## The approval rule

Nothing reaches LinkedIn until you have seen its exact text and said yes: in Claude's confirm prompt, in the
approval request your assistant shows, or on the approval link. An assistant can draft, edit and ask; it can never
approve. Linqyou uses LinkedIn's official API only.

Plans and prices: https://linqyou.com/#pricing.

## Licence

MIT, see [LICENSE](LICENSE).
