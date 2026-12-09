#!/usr/bin/env python3
"""Publish the Virelune Labs pins through the Pinterest API v5.

Reads ../pins.csv (and ../schedule-soft.csv with --schedule), resolves board
names to ids, and calls POST /v5/pins once per content id. Every result is
appended to tools/posted.log; a content id already posted successfully is
never posted again.

Auth: the token is read from the PINTEREST_TOKEN environment variable only.
It is never printed, logged or written to disk.

Examples:
  python3 tools/pinterest_post.py --dry-run --content-id 01
  python3 tools/pinterest_post.py --content-id 01
  python3 tools/pinterest_post.py --limit 10
  python3 tools/pinterest_post.py --schedule --limit 10   # only slots now due

Standard library plus `requests`.
"""
import argparse
import csv
import datetime
import json
import os
import sys
import time
from zoneinfo import ZoneInfo

DISCLAIMER = "For laboratory use only. Not for human use. Not medical advice."
TOOLS = os.path.dirname(os.path.abspath(__file__))
PACK = os.path.dirname(TOOLS)
LOG = os.path.join(TOOLS, "posted.log")
BOARD_CACHE = os.path.join(TOOLS, "board_ids.json")
API = {"live": "https://api.pinterest.com/v5", "sandbox": "https://api-sandbox.pinterest.com/v5"}
RETRY_WAITS = [30, 60, 120]  # seconds, for 429 (Retry-After wins if Pinterest sends it)


def die(msg, code=1):
    print(f"STOP: {msg}", file=sys.stderr)
    sys.exit(code)


def parse_args():
    ap = argparse.ArgumentParser(description="Post Virelune pins via Pinterest API v5.")
    ap.add_argument("--dry-run", action="store_true", help="print request bodies, send nothing")
    ap.add_argument("--limit", type=int, default=None, help="post at most N pins this run")
    ap.add_argument("--content-id", help="post only this content id (01-100)")
    ap.add_argument("--schedule", nargs="?", const="schedule-soft.csv", default=None, metavar="FILE",
                    help="post only schedule slots that are due now (default file: schedule-soft.csv)")
    ap.add_argument("--tz", default="America/Los_Angeles", help="time zone of the schedule times")
    ap.add_argument("--image-base", default=os.environ.get("PINTEREST_IMAGE_BASE", "https://www.virelunelabs.com/pins/"),
                    help="public URL folder holding pin-01.jpg ... pin-100.jpg")
    ap.add_argument("--delay", type=float, default=10, help="seconds to wait between pins (default 10)")
    ap.add_argument("--sandbox", action="store_true", help="use api-sandbox.pinterest.com (Trial-access apps)")
    return ap.parse_args()


def load_pins():
    with open(os.path.join(PACK, "pins.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    pins = {}
    for i, row in enumerate(rows, 1):
        pins[f"{i:02d}"] = row
    # Refuse to run at all if any caption lost its disclaimer.
    bad = [cid for cid, p in pins.items() if not p["description"].rstrip().endswith(DISCLAIMER)]
    if bad:
        die(f"description does not end with the disclaimer for content id(s): {', '.join(bad)}")
    return pins


def posted_ids():
    """Content ids already posted successfully (HTTP 2xx) according to the log."""
    done = set()
    if os.path.exists(LOG):
        with open(LOG) as f:
            for line in f:
                parts = line.rstrip("\n").split("\t")
                if len(parts) >= 4 and parts[3].isdigit() and 200 <= int(parts[3]) < 300:
                    done.add(parts[1])
    return done


def log_result(cid, pin_id, status):
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(LOG, "a") as f:
        f.write(f"{ts}\t{cid}\t{pin_id or '-'}\t{status}\n")


def select_ids(args, pins):
    if args.content_id:
        cid = f"{int(args.content_id):02d}"
        if cid not in pins:
            die(f"content id {args.content_id} is not in pins.csv")
        return [cid]
    if args.schedule:
        path = os.path.join(PACK, args.schedule)
        if not os.path.exists(path):
            die(f"schedule file not found: {path}")
        tz = ZoneInfo(args.tz)
        now = datetime.datetime.now(tz)
        due = []
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                slot = datetime.datetime.combine(datetime.date.fromisoformat(row["date"]),
                                                 datetime.time.fromisoformat(row["time"]), tz)
                cid = f"{int(row['content_id']):02d}"
                if slot <= now and cid not in due:
                    due.append(cid)
        return due
    return list(pins)


def pin_body(pin, board_id, image_base):
    return {
        "board_id": board_id,
        "title": pin["title"],
        "description": pin["description"],
        "link": pin["link"],
        "media_source": {"source_type": "image_url",
                         "url": image_base.rstrip("/") + "/" + os.path.basename(pin["image"])},
    }


def request(session, method, url, **kw):
    """Send a request; on 429 wait and retry 3 times, then stop."""
    for attempt in range(len(RETRY_WAITS) + 1):
        r = session.request(method, url, timeout=30, **kw)
        if r.status_code != 429:
            return r
        if attempt == len(RETRY_WAITS):
            break
        wait = RETRY_WAITS[attempt]
        ra = r.headers.get("Retry-After", "")
        if ra.isdigit():
            wait = max(wait, int(ra))
        print(f"429 rate limited; waiting {wait}s (retry {attempt + 1} of {len(RETRY_WAITS)})")
        time.sleep(wait)
    return r  # still 429 after three retries


def resolve_boards(session, base, needed):
    cache = {}
    if os.path.exists(BOARD_CACHE):
        with open(BOARD_CACHE) as f:
            cache = json.load(f)
    if not needed - set(cache):
        return cache
    bookmark = None
    while True:
        params = {"page_size": 250}
        if bookmark:
            params["bookmark"] = bookmark
        r = request(session, "GET", f"{base}/boards", params=params)
        if r.status_code == 429:
            die("GET /v5/boards still rate limited (429) after 3 retries. Try again later.", 3)
        if r.status_code != 200:
            die(f"GET /v5/boards returned {r.status_code}: {r.text[:300]}")
        data = r.json()
        for b in data.get("items", []):
            cache[b["name"]] = b["id"]
        bookmark = data.get("bookmark")
        if not bookmark:
            break
    with open(BOARD_CACHE, "w") as f:
        json.dump(cache, f, indent=2, sort_keys=True)
    missing = needed - set(cache)
    if missing:
        die("board(s) not found on this Pinterest account, create them with these exact names: "
            + ", ".join(sorted(missing)))
    return cache


def main():
    args = parse_args()
    pins = load_pins()
    done = posted_ids()
    ids = [cid for cid in select_ids(args, pins) if cid not in done]
    skipped = len(select_ids(args, pins)) - len(ids)
    if args.limit is not None:
        ids = ids[: args.limit]
    if skipped:
        print(f"Skipping {skipped} content id(s) already in posted.log.")
    if not ids:
        print("Nothing to post.")
        return

    if args.dry_run:
        cache = {}
        if os.path.exists(BOARD_CACHE):
            with open(BOARD_CACHE) as f:
                cache = json.load(f)
        for cid in ids:
            p = pins[cid]
            board_id = cache.get(p["board"], f"<board id for '{p['board']}'>")
            print(f"--- DRY RUN content {cid}: POST {API['sandbox' if args.sandbox else 'live']}/pins")
            print(json.dumps(pin_body(p, board_id, args.image_base), indent=2, ensure_ascii=False))
        print(f"Dry run: {len(ids)} pin(s) shown, nothing sent, nothing logged.")
        return

    token = os.environ.get("PINTEREST_TOKEN", "").strip()
    if not token:
        die("PINTEREST_TOKEN is not set. Export it first (see tools/README-pinterest-api.md).")

    import requests  # imported here so --dry-run works without it
    base = API["sandbox" if args.sandbox else "live"]
    s = requests.Session()
    s.headers.update({"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    boards = resolve_boards(s, base, {pins[c]["board"] for c in ids})

    ok = 0
    for n, cid in enumerate(ids):
        p = pins[cid]
        body = pin_body(p, boards[p["board"]], args.image_base)
        # The image must be public; check before asking Pinterest to fetch it.
        try:
            h = requests.head(body["media_source"]["url"], timeout=15, allow_redirects=True)
            if h.status_code != 200 or not h.headers.get("Content-Type", "").startswith("image/"):
                die(f"image for {cid} is not a public image ({h.status_code}, "
                    f"{h.headers.get('Content-Type', '?')}): {body['media_source']['url']}")
        except requests.RequestException as e:
            die(f"image for {cid} could not be fetched: {e}")

        r = request(s, "POST", f"{base}/pins", json=body)
        pin_id = None
        if r.headers.get("Content-Type", "").startswith("application/json"):
            pin_id = (r.json() or {}).get("id")
        log_result(cid, pin_id if r.ok else None, r.status_code)
        if r.status_code == 429:
            die(f"still rate limited (429) after 3 retries at content {cid}. "
                f"{ok} pin(s) posted this run; rerun later to continue.", 3)
        if r.status_code in (401, 403):
            die(f"Pinterest refused the token ({r.status_code}): {r.text[:300]}")
        if r.ok:
            ok += 1
            print(f"posted {cid} -> pin {pin_id} ({r.status_code})")
        else:
            print(f"FAILED {cid} ({r.status_code}): {r.text[:300]}")
        if n < len(ids) - 1:
            time.sleep(args.delay)
    print(f"Done: {ok} of {len(ids)} posted. Log: {LOG}")


if __name__ == "__main__":
    main()
