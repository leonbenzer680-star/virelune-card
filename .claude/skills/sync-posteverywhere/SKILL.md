---
name: sync-posteverywhere
description: Daily PostEverywhere health and analytics check for Virelune Labs' TikTok and YouTube. Use when the user says "sync PostEverywhere", "check social accounts", "/sync-posteverywhere", or asks how their social accounts are doing.
---

# Sync PostEverywhere

Run a read-only check of the PostEverywhere account and report back. Never publish, schedule, retry, or delete anything during this routine. Offer those as next steps instead.

## Steps

1. **Verify the connection.** Load the PostEverywhere tools with ToolSearch (`PostEverywhere`), then call `get_me`.
   - If the tools are missing or the call fails, stop. Tell the user the PostEverywhere MCP server is not connected. Locally they fix it with:
     `claude mcp add --scope user --transport http posteverywhere https://mcp.posteverywhere.ai`
     and then `/mcp` to sign in.
   - From `get_me`, note: plan, trial end date, account quota used/limit, AI credits left.

2. **List accounts + health.** Call `list_accounts`, then `get_account_health` for every account.
   - `needs_reconnection: true` or `can_post: false` → **RE-AUTH NEEDED**. Call `create_reconnect_link` for that account and give the user the link.
   - `token_expiring_soon` alone is normal. Tokens auto-refresh, so do not flag it unless `expired: true`.
   - `recent_permanent_failures` → pull the failed posts (`list_posts`, platform filter) and quote the `user_friendly_message`.

3. **Pull analytics.** In parallel:
   - `get_analytics_summary` with `period: "week"`
   - `get_account_insights` (`days: 7`) for each TikTok and YouTube account

4. **Report** in this format, short:

   ```
   PostEverywhere sync — <date>
   Connection: LIVE | DOWN
   Plan: <plan> (<trial/renewal note>) · Accounts <used>/<limit>

   | Account | Platform | Health | Followers | Views (7d) | Likes (7d) |

   Issues needing action:
   - <re-auth / failures / quota / trial ending within 3 days> or "None"

   Top post this week: <title> — <views>
   Next best posting slot: <from get_best_times, say it is platform-based if basis != personal>
   ```

5. Finish with at most 2 recommended actions. Ask before taking any that publish.

## Known context (verify each run, may be stale)
- Full setup, blockers and per-platform rules: `docs/posteverywhere-playbook.md`.
- Campaign "Professor Vee Lessons" (id 347) holds 8 unscheduled drafts (A, B, C, D, F, G, H, I). In the report, say how many are still drafts.
- TikTok: `L B6078` (@lb6078), id 12719. NOT an official Virelune account: the user said not to use it. Never post to it, and flag it in the report as taking up a slot.
- Instagram: the user said not to connect it.
- YouTube: `Virelune Labs` (@virelunelabs), id 12718
- YouTube hit its daily upload limit (`uploadLimitExceeded`) on 2026-12-05. Keep it to 2–3 uploads a day.
- Posts must keep the compliance line: "Not for human consumption and not for animal consumption. This is for laboratory use only. virelunelabs.com"
