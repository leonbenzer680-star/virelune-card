# Posting pins through the Pinterest API

`tools/pinterest_post.py` publishes the pins in `pins.csv` through Pinterest API v5 (`POST /v5/pins`), with no clicking.

- It posts each content id once. Every result is appended to `tools/posted.log`, and ids already posted successfully are skipped.
- Board names are resolved to ids with `GET /v5/boards` and cached in `tools/board_ids.json`.
- If any caption is missing the disclaimer line, it refuses to run.
- On a 429 it waits 30, 60 and then 120 seconds before retrying. After the third retry it stops and says so.
- A 401 or 403 (token refused) stops the run.

Post only from the official Virelune Labs Pinterest business account.

## 1. Create the developer app

1. Sign in to Pinterest as the **Virelune Labs business account**.
2. Go to https://developers.pinterest.com/apps/ → **Connect app** / **Create app**. Fill in the app name (for example "Virelune Labs poster"), the website `https://www.virelunelabs.com` and a short description. Accept the developer terms.
3. Pinterest reviews new apps. You start with **Trial access**, which only lets you create pins in the **sandbox**: they are not public. Use `--sandbox` until Pinterest grants **Standard access**, which you can request from the app page.

## 2. Get a token with `pins:write` and `boards:read`

The quick way is from the app page:

1. Open your app → **Generate token** (sometimes under "Access token").
2. Tick the scopes **`boards:read`** and **`pins:write`**. Also tick `pins:read` if offered; it helps if Pinterest's checks ask for it.
3. Generate it and copy it. Never paste it into chat, a file in this repo, or a commit.

The full OAuth flow is for tokens that refresh themselves: `https://www.pinterest.com/oauth/?client_id=APP_ID&redirect_uri=YOUR_REDIRECT&response_type=code&scope=boards:read,pins:write`, then exchange the code at `POST https://api.pinterest.com/v5/oauth/token`. Access tokens expire, so generate a new one when calls start returning 401.

## 3. Export the token (in your terminal only)

```bash
read -rs PINTEREST_TOKEN && export PINTEREST_TOKEN
```

This reads the token without showing it or saving it in shell history. Paste the token, then press Enter. It lasts until the terminal closes.

## 4. Host the images first

**Pins are created from public image URLs only.** Pinterest downloads the image from the URL in `media_source`, and the script checks that each image URL opens as a public image before posting.

- Make the 100 images listed in `images/README.md` (1000 × 1500 px JPG, named `pin-01.jpg` … `pin-100.jpg`).
- Host them where anyone can open them. The default is `https://www.virelunelabs.com/pins/`, which means adding a `pins/` folder to the virelune-frontend site and deploying it.
- To use another public host, pass `--image-base https://your-host/folder/` or set `PINTEREST_IMAGE_BASE`.
- Test one in a private browser window: `https://www.virelunelabs.com/pins/pin-01.jpg`.

Create the 5 boards on Pinterest first, with these exact names: Peptide Research, Purity & Batch Testing, Research Compounds, Lab Reports Explained, Offers.

## 5. Commands

Run all commands from the `posting/` folder. Install requests once: `pip install requests`.

**Dry run.** This sends nothing and logs nothing; it prints the request body:

```bash
python3 tools/pinterest_post.py --dry-run --content-id 01
```

**A single live pin:**

```bash
python3 tools/pinterest_post.py --content-id 01
```

**A batch of ten.** These are the next 10 not-yet-posted pins, 10 seconds apart:

```bash
python3 tools/pinterest_post.py --limit 10
```

**Following the soft schedule.** This posts only the slots in `schedule-soft.csv` whose time has passed, in Pacific time:

```bash
python3 tools/pinterest_post.py --schedule --limit 10
```

**Sandbox, while on Trial access:** add `--sandbox` to any command above.

## Notes

- `posted.log` is tab-separated: UTC timestamp, content id, pin id, HTTP status.
- Only 2xx rows count as posted. A failed id is tried again on the next run.
- Because posted ids are skipped, each of the 100 pins is posted once. The repeats in the schedules don't post again.
- `posted.log` and `board_ids.json` are local state and are git-ignored.
- Never commit a token. The script only reads it from `PINTEREST_TOKEN`.
