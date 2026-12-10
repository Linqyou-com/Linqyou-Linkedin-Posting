#!/bin/sh
# PreToolUse hook: Claude Code always asks the person before a Linqyou post is published or scheduled,
# even when they allowed all tools. Reads the hook input on stdin; prints the "ask" decision as JSON.
# Plain POSIX sh, no jq. Another tool gets no output (no opinion); unreadable input still asks (fail safe).
input=$(cat)
tool=$(printf '%s' "$input" | tr -d '\n' | sed -n 's/.*"tool_name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')

case "$tool" in
  mcp__*[Ll]inq[Yy]ou*__publish_post)  what="publish this post to LinkedIn now" ;;
  mcp__*[Ll]inq[Yy]ou*__schedule_post) what="schedule this post on LinkedIn" ;;
  "") what="send this post to LinkedIn" ;;
  *) exit 0 ;;
esac

printf '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"ask","permissionDecisionReason":"Linqyou: only you can approve. Read the exact text first, then say yes to %s."}}\n' "$what"
