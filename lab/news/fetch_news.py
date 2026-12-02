"""Archive Alpaca (Benzinga) news to a monthly JSONL.gz per month (research only; keys never printed).

The key's news history starts about 2026-04-29 (news-probe 2026-12-02: the oldest item returned for any start
date is 2026-04-29T02:31Z; every window before that returns 0, which was the 'query bug').
Resumes: months already complete in <out dir> are skipped, the current month is re-fetched.

  python -m lab.news.fetch_news <out dir> [start YYYY-MM-DD]
"""
from __future__ import annotations

import gzip
import json
import os
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path

import requests

URL = "https://data.alpaca.markets/v1beta1/news"
H = {"APCA-API-KEY-ID": os.environ.get("ALPACA_KEY_ID", ""), "APCA-API-SECRET-KEY": os.environ.get("ALPACA_SECRET_KEY", "")}
KEEP = ("id", "created_at", "updated_at", "headline", "symbols", "source", "author")


def slim(x: dict) -> dict:
    r = {k: x.get(k) for k in KEEP}
    r["summary"] = (x.get("summary") or "")[:400]
    return r


def months(start: date, end: date):
    y, m = start.year, start.month
    while (y, m) <= (end.year, end.month):
        a = date(y, m, 1)
        y2, m2 = (y + 1, 1) if m == 12 else (y, m + 1)
        yield a, date(y2, m2, 1)
        y, m = y2, m2


def fetch_range(a: str, b: str, sess=requests) -> list[dict]:
    out, tok = [], None
    while True:
        p = {"start": a, "end": b, "limit": 50, "sort": "asc"}
        if tok:
            p["page_token"] = tok
        for attempt in range(5):
            r = sess.get(URL, params=p, headers=H, timeout=30)
            if r.status_code == 429:
                time.sleep(2 + attempt * 3)
                continue
            r.raise_for_status()
            break
        j = r.json()
        out += [slim(x) for x in j.get("news", [])]
        tok = j.get("next_page_token")
        if not tok:
            return out
        time.sleep(0.31)        # stay under 200 requests a minute


def main(argv=None) -> int:
    argv = argv or sys.argv[1:]
    out = Path(argv[0])
    out.mkdir(parents=True, exist_ok=True)
    start = date.fromisoformat(argv[1]) if len(argv) > 1 else date(2026, 4, 1)
    today = datetime.now(timezone.utc).date()
    for a, b in months(start, today):
        f = out / f"news_{a:%Y-%m}.jsonl.gz"
        if f.exists() and b <= today:
            continue
        rows = fetch_range(f"{a}T00:00:00Z", f"{min(b, today)}T00:00:00Z" if b <= today else f"{today}T23:59:59Z")
        with gzip.open(f, "wt") as g:
            for x in rows:
                g.write(json.dumps(x) + "\n")
        print(f"{f.name}: {len(rows)} items")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
