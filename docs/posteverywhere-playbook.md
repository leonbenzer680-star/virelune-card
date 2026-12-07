# PostEverywhere playbook: Virelune Labs

Status as of 2026-12-07.

## Already set up (by Claude)
- **Campaign:** "Professor Vee Lessons" (id 347).
- **8 drafts** in that campaign, one per safe video (A, B, C, D, F, G, H, I). Each has:
  - the reviewed caption, ending "For laboratory use only. Not for human use. Not medical advice."
  - a YouTube Short title and the Education category.
  - no accounts attached yet. Drafts never publish until someone schedules them.
- **Held, no drafts:** E (Units and Scales) and Meet Professor Vee. YouTube removed both under its regulated-goods policy.
- **Media to use:** the newest A–I uploads (Dec 6, 03:10 UTC) and Meet (Dec 5, 20:10 UTC). The library also holds 2–3 older copies of each file. Don't attach those.

## Audit findings (2026-12-07)
- **TikTok L B6078:** 20 Virelune posts went to this personal account, each lesson twice: Dec 5 with the old 33-second files, Dec 6 with the new files. TikTok shows only 9 videos on it.
- **Mislabeled TikTok posts (Dec 5 batch):** "Spotting Missing Identifiers" used video A (Reading Lab Reports), and "Reading Lab Reports" used video I (Spotting Missing Identifiers).
- **PostEverywhere YouTube history:** the 4 failed posts (daily upload limit, one with the wrong video) were deleted on 2026-12-07. YouTube health no longer shows failures. The live YouTube videos were uploaded outside PostEverywhere.
- **Old media: cleaned up 2026-12-07.** The 21 old-voice copies were deleted, along with the 4 failed YouTube records. The library now holds only the current set plus the separate welcome clip:
  - A `dbe1d477`
  - B `78ac8bc9`
  - C `10cb1f88`
  - D `0b835866`
  - E `e892c28c`
  - F `4c49a09b`
  - G `ecbd0b6b`
  - H `7232324b`
  - I `6a937280`
  - Meet `1bafa2d8`
- **Drafts:** all 8 checked. Each has the right video, caption, YouTube title and category.
- **YouTube:** 2 removals for regulated goods. Check Studio → Content → Restrictions, and the channel's strike status.

## Blockers only you can clear
| # | Blocker | Fix |
|---|---|---|
| 1 | LITE plan = 2 account slots, both full | Upgrade in app → Settings → Billing. Starter: 5 slots. Growth: 10. Check the current prices at posteverywhere.ai/pricing |
| 2 | One slot is used by TikTok **L B6078**, which isn't an official Virelune account | Disconnect it in app → Accounts, or connect an official Virelune TikTok in its place |
| 3 | Trial ends **2026-12-12** | Pick a plan before then, or scheduled posts stop |
| 4 | LinkedIn, Pinterest, X and Bluesky aren't connected | App → Accounts → Connect. LinkedIn: choose page **144222052** (or 144200212, whichever you keep). Bluesky: use an **app password** (Bluesky → Settings → App Passwords), never your main password. Don't paste it into chat |
| 5 | No Brand Kit | App → Brand. Paste the text below |
| 6 | No posting queue | App → Settings → Posting Queue. Add the slots below |

### Brand Kit text to paste
- **What we do:** Laboratory-document education and research documentation. Short lessons on reading lab reports, COAs, units, revisions and record-keeping.
- **Voice:** Calm, plain, teacher-like ("Professor Vee"). Short sentences.
- **Required at the end of every post:** "For laboratory use only. Not for human use. Not medical advice."
- **Banned words and topics:** dosage, dose, inject, cycle, stack, results/benefits for people, health, weight loss, muscle, anti-aging, cure, treat, buy, price, discount, sale, links to product pages.
- **Hashtags (optional):** #LabDocuments #QualityControl #ResearchDocumentation

### Posting queue slots (Pacific time)
These come from PostEverywhere's averages for each platform, not your own data yet.
- Sun 5:00 PM
- Mon 11:00 AM
- Wed 10:00 PM
- Fri 1:00 PM
- Sat 5:00 PM

## Platforms PostEverywhere can't reach
Post to these by hand or with a browser agent:
- **Rumble**
- **Odysee**
- **Vimeo**
- **Dailymotion**
- **Mastodon**
- **virelunelabs.com:** a "Learn" page with the videos embedded. Safest home, since no platform can take it down.

PostEverywhere does support WordPress and Telegram/Discord if you ever use them.

## Rules for each platform
- **YouTube:** at most 2–3 uploads a day (it hit `uploadLimitExceeded` on Dec 5). Don't upload the same file under 2 titles. Don't re-upload E or Meet.
- **Pinterest:** pick a board when scheduling. Pins already exist for all 10, so don't post them again.
- **LinkedIn / X / Bluesky / Rumble:** Marley's Dec 6 email says all 10 are already live. Check each profile before you schedule anything, or you'll post duplicates.
- **Never** post to Instagram, Facebook, Reddit, personal L B accounts or peptide forums.

## Publishing (needs your OK every time)
Tell Claude, for example: "schedule the Professor Vee drafts to LinkedIn and X, best times". Claude then attaches the account IDs and schedules each draft with `schedule_post`. PostEverywhere checks every post before it goes out and reports any blocker.
