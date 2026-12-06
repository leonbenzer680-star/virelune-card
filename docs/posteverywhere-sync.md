# PostEverywhere sync: Claude + Grok

One PostEverywhere account feeds both assistants. Each assistant connects to the same MCP server and signs in to the same PostEverywhere login, so they see the same accounts, posts and analytics.

**MCP server URL:** `https://mcp.posteverywhere.ai`
**Connected accounts:** TikTok `L B6078` (id 12719), YouTube `Virelune Labs` (id 12718)

## One command for every AI app on your computer

Run this on your own computer (not in a cloud session). It finds the AI coding apps you have installed and adds PostEverywhere to each one:

```bash
npx add-mcp https://mcp.posteverywhere.ai -g -n posteverywhere -t http
```

- `-g` makes it work in every folder, not just one project.
- Pick the apps from its checklist, or add `--all -y` to write all of them without asking.
- Supported apps: Claude Code, Claude Desktop, Codex, Cursor, VS Code / Copilot, Gemini CLI, Grok Build, Windsurf, Zed, Cline, OpenCode, Goose, Kiro, Junie and more (`npx add-mcp list-agents`).
- Then open each app once and sign in to PostEverywhere when it asks.

Web-only apps aren't covered. Add the URL by hand in each one's connector settings: claude.ai, ChatGPT, and the Grok app on grok.com.

## Claude

| Where | Setup | Daily command |
|---|---|---|
| Claude Code cloud (this repo) | Already connected. The skill lives in `.claude/skills/sync-posteverywhere/` | `/sync-posteverywhere` |
| Claude Code on your computer | `claude mcp add --scope user --transport http posteverywhere https://mcp.posteverywhere.ai`, then `/mcp` to sign in | `/sync-posteverywhere` (from this repo), or say "sync PostEverywhere" |
| claude.ai / Claude Desktop | Settings → Connectors → Add custom connector → paste the URL above | Say "sync PostEverywhere" |

To use the skill in any folder on your computer (not just this repo), copy it to your user skills:

```bash
mkdir -p ~/.claude/skills && cp -r .claude/skills/sync-posteverywhere ~/.claude/skills/
```

## Grok

Grok's connector settings are on xAI's side, so Claude can't set them up for you.

1. In Grok, open its connectors / MCP settings, or use the xAI API's remote MCP tool.
2. Add a remote MCP server with the URL `https://mcp.posteverywhere.ai`.
3. Sign in with the **same** PostEverywhere login Claude uses (Virelune Labs). If Grok asks for an API key instead, create one in PostEverywhere → Settings → API keys. Keep it in Grok only and never paste it into chat or commit it.
4. Paste this into Grok as a saved prompt / custom instruction:

```
When I say "sync PostEverywhere" or "check social accounts", using the PostEverywhere tools (read-only, publish nothing):
1. Call get_me to confirm the connection; if it fails, say the connection is DOWN.
2. list_accounts, then get_account_health for each. Flag needs_reconnection or can_post=false as RE-AUTH NEEDED and call create_reconnect_link. Ignore token_expiring_soon unless expired.
3. get_analytics_summary (period week) and get_account_insights (days 7) for TikTok and YouTube.
4. Reply with: connection status, a table (account, platform, health, followers, 7-day views, likes), issues needing action, top post, next best posting time.
```

## Notes
- Both assistants act on the **same live account**. Anything either one publishes goes out for real, so let only one of them do the scheduling.
- Your plan (LITE, trial ends 2026-12-12) allows 2 social accounts. Both are in use.
