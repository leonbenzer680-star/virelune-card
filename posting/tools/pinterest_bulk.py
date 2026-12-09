#!/usr/bin/env python3
"""Turn pins.csv + schedule-soft.csv (or schedule.csv) into Pinterest bulk-upload files.

Pinterest's bulk tool needs PUBLIC image URLs (not local paths), its own
column names, and at most 200 rows per file. Publish times go in UTC.

Usage:
  python3 tools/pinterest_bulk.py --image-base https://www.virelunelabs.com/pins/ \
      [--tz America/Los_Angeles] [--days 7]

Writes out/pinterest-bulk-01.csv, -02.csv ... (200 rows each).
--days limits how many schedule days are included (Pinterest only accepts
publish dates a limited time ahead, so upload one week at a time).
"""
import argparse, csv, datetime, os
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ap = argparse.ArgumentParser()
ap.add_argument("--image-base", required=True, help="public URL folder holding pin-01.jpg ... pin-100.jpg")
ap.add_argument("--tz", default="America/Los_Angeles", help="time zone of the times in schedule.csv")
ap.add_argument("--days", type=int, default=30, help="how many schedule days to include")
ap.add_argument("--schedule", default="schedule-soft.csv", help="schedule-soft.csv (default) or schedule.csv")
ap.add_argument("--start", help="first date to include, YYYY-MM-DD (default: first date in schedule.csv)")
a = ap.parse_args()

with open(os.path.join(HERE, "pins.csv"), newline="") as f:
    pins = {i + 1: row for i, row in enumerate(csv.DictReader(f))}
with open(os.path.join(HERE, a.schedule), newline="") as f:
    sched = list(csv.DictReader(f))

first = datetime.date.fromisoformat(a.start or sched[0]["date"])
last = first + datetime.timedelta(days=a.days - 1)
tz = ZoneInfo(a.tz)
base = a.image_base.rstrip("/") + "/"

rows = []
for s in sched:
    day = datetime.date.fromisoformat(s["date"])
    if not first <= day <= last:
        continue
    p = pins[int(s["content_id"])]
    local = datetime.datetime.combine(day, datetime.time.fromisoformat(s["time"]), tz)
    utc = local.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
    rows.append([p["title"], base + os.path.basename(p["image"]), s["board"], "",
                 p["description"], p["link"], utc, ""])

os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
header = ["Title", "Media URL", "Pinterest board", "Thumbnail", "Description", "Link", "Publish date", "Keywords"]
for i in range(0, len(rows), 200):
    name = os.path.join(HERE, "out", f"pinterest-bulk-{i // 200 + 1:02d}.csv")
    with open(name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows[i:i + 200])
    print(name, len(rows[i:i + 200]), "rows")
