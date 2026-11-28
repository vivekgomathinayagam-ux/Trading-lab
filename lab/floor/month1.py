"""Month-1 / weekly paper numbers beyond paper_report: with and without the running-volume trades
(LESSONS 56), daily Sharpe vs SPY, one week's per-desk result, and Newsie's market_read accuracy.

  python -m lab.floor.month1 <daytrade_trades.csv> <etf1m dir> <news/calls dir> [week_start] [week_end]

Everything is computed here from the raw ledger and bars; nothing is typed in by hand.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from .paper_report import bootstrap_ci

PAPER_DESKS = ["orb_vol", "ema_vol", "volspike", "ema_vol_v2"]
# Running-volume entries (research/foundry/volguard_REPORT.md; 12 independent, 15 rows with v2 copies)
FLAGGED = {"volspike": {"2026-10-27", "2026-10-28", "2026-11-13", "2026-11-19", "2026-11-25"},
           "orb_vol": {"2026-10-29", "2026-11-02", "2026-11-11", "2026-11-12"},
           "ema_vol": {"2026-11-04", "2026-11-10", "2026-11-18"},
           "ema_vol_v2": {"2026-11-04", "2026-11-10", "2026-11-18"}}
START_EQ = 1000.0


def load(trades_csv) -> pd.DataFrame:
    t = pd.read_csv(trades_csv)
    t["day"] = t.entry_t.str[:10]
    t["flagged"] = [d in FLAGGED.get(k, set()) for k, d in zip(t.desk, t.day)]
    return t


def spy_daily(etf1m: Path) -> pd.DataFrame:
    d = pd.read_csv(Path(etf1m) / "SPY.csv.gz")
    d = d[d.v > 0] if "v" in d else d
    d["day"] = d.t.str[:10]
    g = d.groupby("day").agg(o=("o", "first"), c=("c", "last"))
    return g


def _pf(x):
    w, l = x[x > 0].sum(), -x[x < 0].sum()
    return round(float(w / l), 2) if l > 0 else None


def desk_block(t: pd.DataFrame) -> dict:
    x = t.pnl_pct_equity.astype(float)
    if x.empty:
        return {"n": 0}
    lo, hi = bootstrap_ci(list(x))
    eq = START_EQ + t.pnl_usd.cumsum()
    dd = float(((eq - np.maximum.accumulate(np.r_[START_EQ, eq.values])[1:]) /
                np.maximum.accumulate(np.r_[START_EQ, eq.values])[1:]).min() * 100)
    return {"n": int(len(x)), "win": round(float((x > 0).mean()) * 100, 1), "exp": round(float(x.mean()), 3),
            "ci": [round(lo, 3), round(hi, 3)], "pf": _pf(x), "ret_pct": round(float(t.pnl_usd.sum()) / START_EQ * 100, 2),
            "max_dd": round(min(dd, 0.0), 2), "usd": round(float(t.pnl_usd.sum()), 2)}


def sharpe(daily_pct: pd.Series) -> float | None:
    if len(daily_pct) < 5 or daily_pct.std() == 0:
        return None
    return round(float(daily_pct.mean() / daily_pct.std() * math.sqrt(252)), 2)


def run(trades_csv, etf1m, calls_dir, wk=("2026-11-23", "2026-11-27")) -> dict:
    t = load(trades_csv)
    spy = spy_daily(etf1m)
    first = t.day.min()
    days = [d for d in spy.index if d >= first]
    spy_ret = spy.c.pct_change().reindex(days) * 100
    spy_ret.iloc[0] = (spy.c.loc[days[0]] / spy.o.loc[days[0]] - 1) * 100
    out = {"period": [days[0], days[-1]], "sessions": len(days),
           "spy": {"ret_pct": round(float(spy.c.loc[days[-1]] / spy.o.loc[days[0]] * 100 - 100), 2),
                   "sharpe": sharpe(spy_ret)}, "desks": {}, "week": {}, "flag_rows": int(t.flagged.sum())}
    for k in PAPER_DESKS + ["cvd_spy", "cvd_tqqq"]:
        dt = t[t.desk == k]
        if dt.empty:
            continue
        daily = (dt.groupby("day").pnl_usd.sum() / START_EQ * 100).reindex(days, fill_value=0.0)
        out["desks"][k] = {"all": desk_block(dt), "clean": desk_block(dt[~dt.flagged]),
                           "sharpe": sharpe(daily), "days_traded": int(dt.day.nunique()),
                           "exits": dt.reason.value_counts().to_dict()}
        w = dt[(dt.day >= wk[0]) & (dt.day <= wk[1])]
        out["week"][k] = {"n": int(len(w)), "usd": round(float(w.pnl_usd.sum()), 2),
                          "wins": int((w.pnl_usd > 0).sum())}
    wd = [d for d in days if wk[0] <= d <= wk[1]]
    out["week"]["SPY_pct"] = round(float(spy.c.loc[wd[-1]] / spy.c.shift(1).loc[wd[0]] * 100 - 100), 2) if wd else None
    # Newsie market_read: bias direction vs open-to-close of that symbol
    nr = []
    for f in sorted(Path(calls_dir).glob("20*.json")):
        nc = json.loads(f.read_text())
        mr = nc.get("market_read") or {}
        for sym in ("SPY", "QQQ"):
            b = (mr.get(f"{sym.lower()}_bias") or {}).get("direction")
            d = pd.read_csv(Path(etf1m) / f"{sym}.csv.gz")
            d = d[(d.t.str[:10] == f.stem) & (d.v > 0)]
            if d.empty or b is None:
                continue
            oc = float(d.c.iloc[-1] / d.o.iloc[0] * 100 - 100)
            res = "none" if b == "neutral" else ("right" if (oc > 0) == (b == "up") else "wrong")
            nr.append({"day": f.stem, "sym": sym, "bias": b, "oc_pct": round(oc, 2), "result": res})
    out["newsie_bias"] = nr
    out["newsie_bias_tally"] = pd.Series([x["result"] for x in nr]).value_counts().to_dict()
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    wk = (a[3], a[4]) if len(a) >= 5 else ("2026-11-23", "2026-11-27")
    print(json.dumps(run(Path(a[0]), Path(a[1]), Path(a[2]), wk), indent=1, default=str))
