// The safety hook: Claude Code must ask before any Linqyou publish/schedule call. Run with `bun test`.
import { describe, expect, test } from 'bun:test';
import { readFileSync } from 'node:fs';

const dir = new URL('.', import.meta.url).pathname;
const hooks = JSON.parse(readFileSync(`${dir}hooks.json`, 'utf8'));
const entry = hooks.hooks.PreToolUse[0];

function run(stdin: string) {
  const p = Bun.spawnSync(['sh', `${dir}confirm-post.sh`], { stdin: Buffer.from(stdin) });
  return { code: p.exitCode, out: p.stdout.toString().trim() };
}
const input = (tool_name: string) => JSON.stringify({
  session_id: 's', hook_event_name: 'PreToolUse', permission_mode: 'bypassPermissions', tool_name,
  tool_input: { postId: 'p1', note: 'text with "tool_name": "Bash" inside' }, tool_use_id: 'toolu_1',
});

describe('hooks.json', () => {
  const re = new RegExp(`^(?:${entry.matcher})$`);
  test.each([
    'mcp__plugin_linqyou_linqyou__publish_post',   // installed as this plugin
    'mcp__plugin_linqyou_linqyou__schedule_post',
    'mcp__linqyou__publish_post',                  // added as a plain connector
    'mcp__claude_ai_Linqyou__schedule_post',        // a claude.ai connector named Linqyou
  ])('matches %s', (name) => expect(re.test(name)).toBe(true));
  test.each(['mcp__plugin_linqyou_linqyou__save_draft', 'mcp__linqyou__cancel_post', 'Bash', 'mcp__other__publish_post'])(
    'does not match %s', (name) => expect(re.test(name)).toBe(false));
  test('runs the script from the plugin root', () => {
    expect(entry.hooks[0]).toEqual({ type: 'command', command: 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/confirm-post.sh"' });
  });
});

describe('confirm-post.sh', () => {
  test.each([
    ['mcp__plugin_linqyou_linqyou__publish_post', 'publish this post to LinkedIn now'],
    ['mcp__linqyou__schedule_post', 'schedule this post on LinkedIn'],
    ['mcp__claude_ai_Linqyou__publish_post', 'publish this post to LinkedIn now'],
  ])('%s → ask, with a one-line reason', (tool, what) => {
    const { code, out } = run(input(tool));
    expect(code).toBe(0);
    expect(out.split('\n')).toHaveLength(1);
    const json = JSON.parse(out);
    expect(json.hookSpecificOutput.hookEventName).toBe('PreToolUse');
    expect(json.hookSpecificOutput.permissionDecision).toBe('ask');
    expect(json.hookSpecificOutput.permissionDecisionReason).toContain(what);
  });

  test('another tool: no opinion', () => {
    expect(run(input('mcp__linqyou__save_draft'))).toEqual({ code: 0, out: '' });
  });

  test('unreadable input still asks', () => {
    expect(JSON.parse(run('not json').out).hookSpecificOutput.permissionDecision).toBe('ask');
  });
});
