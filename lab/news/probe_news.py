"""Probe the Alpaca historical news query (research only; prints status codes, counts and timestamps; keys never printed).

The 2026-11-17 probe got HTTP 200 with 0 items for 2024-03-01 13:00-15:00Z (no symbols). This tries the query
shapes that could explain it: with/without symbols, date-only vs RFC 3339 bounds, sort asc/desc, wider windows,
and paging, and reports the time range each one actually returned.

  python -m lab.news.probe_news
"""
import os
import requests

H = {"APCA-API-KEY-ID": os.environ.get("ALPACA_KEY_ID", ""), "APCA-API-SECRET-KEY": os.environ.get("ALPACA_SECRET_KEY", "")}
URL = "https://data.alpaca.markets/v1beta1/news"

CASES = {
    "A_nosym_rfc_2h": {"start": "2024-03-01T13:00:00Z", "end": "2024-03-01T15:00:00Z", "limit": 50},
    "B_sym_rfc_2h": {"symbols": "AAPL,SPY,NVDA", "start": "2024-03-01T13:00:00Z", "end": "2024-03-01T15:00:00Z", "limit": 50},
    "C_nosym_date": {"start": "2024-03-01", "end": "2024-03-02", "limit": 50},
    "D_sym_date": {"symbols": "AAPL", "start": "2024-03-01", "end": "2024-03-08", "limit": 50},
    "E_nosym_rfc_asc": {"start": "2024-03-01T13:00:00Z", "end": "2024-03-01T15:00:00Z", "limit": 50, "sort": "asc"},
    "F_nosym_day_desc": {"start": "2024-03-01T00:00:00Z", "end": "2024-03-02T00:00:00Z", "limit": 50, "sort": "desc"},
    "G_sym_2025": {"symbols": "NVDA", "start": "2025-06-02T00:00:00Z", "end": "2025-06-03T00:00:00Z", "limit": 50},
    "H_sym_2022": {"symbols": "TSLA", "start": "2022-01-03T00:00:00Z", "end": "2022-01-05T00:00:00Z", "limit": 50},
    "I_start_only": {"start": "2024-03-01T13:00:00Z", "limit": 50, "sort": "asc"},
    "J_end_only": {"end": "2024-03-01T15:00:00Z", "limit": 50},
}


def show(name, params):
    try:
        r = requests.get(URL, params=params, headers=H, timeout=30)
        j = r.json() if r.headers.get("content-type", "").startswith("application/json") else {}
        news = j.get("news", []) if isinstance(j, dict) else []
        ts = sorted(x.get("created_at", "") for x in news)
        msg = (j.get("message") if isinstance(j, dict) else "") or ""
        print(f"{name}: HTTP {r.status_code} n={len(news)} first={ts[0] if ts else '-'} last={ts[-1] if ts else '-'} "
              f"next_page={'yes' if j.get('next_page_token') else 'no'} {msg[:80]}")
        return j
    except Exception as e:  # noqa: BLE001
        print(f"{name}: error {type(e).__name__}")
        return {}


if __name__ == "__main__":
    for k, p in CASES.items():
        show(k, p)
    # paging: walk back from the newest item 5 pages, report how far back it gets
    p = {"limit": 50, "sort": "desc"}
    for i in range(5):
        j = show(f"P{i}_page_desc", p)
        tok = j.get("next_page_token")
        if not tok:
            break
        p = {"limit": 50, "sort": "desc", "page_token": tok}
