# Virelune Labs — Pinterest posting pack

These are files only; nothing here posts anything. Post only from the official Virelune Labs Pinterest business account.

| File | What it is |
|---|---|
| `pins.csv` | 100 pins: `image,title,description,link,board` |
| `titles.txt` | The same 100 titles, in CSV order |
| `schedule-soft.csv` | **Start with this one.** 10 pins a day for days 1–7, then 20 a day (530 rows) |
| `schedule.csv` | Full volume: 30 days × 20 pins a day (600 rows) |
| `x-posts.txt` | 40 X posts, one per line, no links |
| `video-scripts.txt` | 50 fifteen-second scripts (HOOK / BEAT / CTA) |
| `images/README.md` | The 100 images to make, with a description of each |
| `tools/pinterest_bulk.py` | Converts pins + schedule into Pinterest's bulk-upload format |
| `tools/pinterest_post.py` | Posts pins through the Pinterest API, see `tools/README-pinterest-api.md` |

Every caption ends with: "For laboratory use only. Not for human use. Not medical advice."

## Boards

Create these 5 boards first, spelled exactly like this:

1. Peptide Research
2. Purity & Batch Testing
3. Research Compounds
4. Lab Reports Explained
5. Offers

The brief asked for "Dog Research", "Cat Research" and "Horse Research" boards. I replaced them because those names suggest animal use and aim the content at pet owners. Both break the site rule that nothing may suggest animal or human use. Rename a board in `pins.csv` and `schedule.csv` if you want different names.

## 1. Make and save the images

- Make 100 images listed in `images/README.md`: 1000 × 1500 px (2:3), JPG.
- Name them exactly `pin-01.jpg` … `pin-99.jpg`, `pin-100.jpg`, with two-digit numbers and a leading zero.
- Save them in `images/`.
- Pinterest's bulk tool only accepts **public image URLs**. Upload the 100 files to a public folder, for example `https://www.virelunelabs.com/pins/` through a site deploy, or any public file host. Check that one URL opens in a private browser window.

## 2. Build the bulk-upload files

```bash
python3 tools/pinterest_bulk.py --image-base https://www.virelunelabs.com/pins/ --days 7
```

- This writes `out/pinterest-bulk-01.csv` and onward, with at most 200 rows per file, which is Pinterest's limit.
- The columns are Title, Media URL, Pinterest board, Thumbnail, Description, Link, Publish date and Keywords.
- Publish dates are converted to UTC. The schedule's times default to `America/Los_Angeles`; pass `--tz` to change that.
- Upload one week at a time (`--days 7`, then `--start YYYY-MM-DD` for the next week). Pinterest only accepts publish dates a limited time ahead.

## 3. Upload in Pinterest

1. Open Pinterest on a desktop browser, signed in to the Virelune Labs business account.
2. Go to **Create** → **Create Pins in bulk** (Pin builder → "Bulk create").
3. Upload one `out/pinterest-bulk-NN.csv` file.
4. Fix any rows Pinterest flags, which are usually an image URL or board name. Then confirm.
5. Check the scheduled pins in **Created** → **Scheduled**.

Compare the headers against Pinterest's current sample CSV in the upload screen before the first upload. Pinterest changes them from time to time.

## Which schedule to use

Start with **`schedule-soft.csv`**. A new account posting 20 pins a day from day one is more likely to be flagged.

- **Days 1–7 (2026-12-10 to 2026-12-16):** 10 pins a day, at every other time slot: 07:00, 08:28, 09:56, 11:24, 12:52, 14:20, 15:48, 17:16, 18:44 and 20:12.
- **Day 8 onward (from 2026-12-17):** all 20 slots a day.
- Content still runs 1–100 in order, with no repeat within a day.

`schedule.csv` is the full-volume version, with 20 a day from day one. Use it only if the account is already established.

Both files have the same format. Pass either one to the converter (`--schedule schedule-soft.csv` is the default).

## Daily posting times

There are 20 slots a day, 44 minutes apart, in your local time (Pacific by default):

07:00 · 07:44 · 08:28 · 09:12 · 09:56 · 10:40 · 11:24 · 12:08 · 12:52 · 13:36 · 14:20 · 15:04 · 15:48 · 16:32 · 17:16 · 18:00 · 18:44 · 19:28 · 20:12 · 20:56

Both schedules run from 2026-12-10 to 2027-01-08. Content 1–100 goes in order, so each pin comes round every 5 days at full volume: 6 times in `schedule.csv`, 5–6 times in `schedule-soft.csv`.

## Risks to watch

- **Policy:** Pinterest restricts content promoting drugs and regulated substances. YouTube has already removed 2 Virelune videos under a similar policy. Start with fewer pins a day and watch for warnings before you scale up.
- **Volume:** 20 pins a day with the same pin repeated every 5 days can look like spam to Pinterest. If reach drops or pins are flagged, cut to 5–10 a day.
- **Products covered (7):** BPC-157, TB-500, GHK-Cu, Selank, NAD+, Tesamorelin, and the CJC-1295 (no DAC) / Ipamorelin Research Blend (batch 071426, 99.86%, $63.96, `/product-cjc-1295-ipamorelin-blend`).
- **Prices and figures** are as of 2026-12-09. Update `pins.csv` if a batch or price changes, especially the pack prices ($455.10 and $492).
