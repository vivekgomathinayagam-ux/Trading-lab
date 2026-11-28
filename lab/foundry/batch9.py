"""Foundry batch 9 (pre-registered: research/foundry/PREREG_batch9.md, committed e40d9bf before computing).

H32 gap-day reclaim of the open: after a gap and a 0.5% move against it, the first 5-min close back
through the 09:30 open (by 12:00); trade with the gap or fade it, eod or 0.5% stop.
H33 regime-aligned opening-range break: side allowed by the prior close vs its 200-session mean.

  python -m lab.foundry.batch9 <out dir> L5=<alpaca5m dir> L1=<alpaca1m dir> Y1=<etf1m dir> Y5=<etf5m dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from lab.foundry import batch8 as b8
from lab.foundry.rules import COST

SYMS = ["SPY", "QQQ"]
AGAINST = 0.005
RECLAIM_END_M = 145          # bar starting 11:55 closes 12:00
H32_RND_HI = 270             # 14:00 bar
STOP_PCT = 0.005
OR_LAST_M = 10               # 09:40 bar is the last opening-range bar
ORB_LO_M, ORB_HI_M = 15, 145
SMA_N = 200
N_DECISION = 10


# ------------------------------------------------------------------ H32
def reclaim(s: dict, g_min: float):
    """(gap_dir, T_r index) or None; uses bars up to T_r only."""
    if s["pc"] is None or len(s["m"]) < 10 or s["m"][0] != 0:
        return None
    o0 = s["o"][0]
    gap = o0 / s["pc"] - 1
    if abs(gap) < g_min:
        return None
    up = gap > 0
    against_i = None
    for i in range(len(s["m"])):
        if s["m"][i] > RECLAIM_END_M:
            return None
        if against_i is None:
            if (up and s["l"][i] <= o0 * (1 - AGAINST)) or (not up and s["h"][i] >= o0 * (1 + AGAINST)):
                against_i = i
                # the against-move bar itself can also close back through the open: not a reclaim
            continue
        if (up and s["c"][i] >= o0) or (not up and s["c"][i] <= o0):
            return (1 if up else -1), i
    return None


def h32(ss: list[dict], sym: str) -> list:
    out = []
    for s in ss:
        for gname, g in (("G0.5", 0.005), ("G1.0", 0.010)):
            r = reclaim(s, g)
            if not r:
                continue
            gdir, i = r
            for how, side in (("with", gdir), ("fade", -gdir)):
                for ex in ("eod", "stop0.5"):
                    stop = None
                    if ex == "stop0.5":
                        if i + 1 >= len(s["m"]):
                            continue
                        e = s["o"][i + 1]
                        stop = e * (1 - STOP_PCT) if side > 0 else e * (1 + STOP_PCT)
                    t = b8._trade(s, sym, f"{how}_{gname}_{ex}", i, side, stop=stop,
                                  extra={"win_lo": int(s["m"][i]), "win_hi": H32_RND_HI,
                                         "gap_dir": gdir,
                                         "stop_pct": STOP_PCT if stop is not None else np.nan})
                    if t:
                        out.append(t)
    return out


# ------------------------------------------------------------------ H33
def regimes(daily: pd.Series) -> dict:
    """day -> 'bull'/'bear' using only closes BEFORE that day."""
    daily = daily.sort_index()
    sma = daily.rolling(SMA_N).mean().shift(1)      # mean of the 200 closes before the day
    prev = daily.shift(1)
    out = {}
    for d in daily.index:
        if pd.isna(sma[d]):
            continue
        out[d] = "bull" if prev[d] >= sma[d] else "bear"
    return out


def orb_session(s: dict, sym: str, regime: str | None) -> list:
    if regime is None or len(s["m"]) < 6 or s["m"][0] != 0:
        return []
    k = [i for i in range(len(s["m"])) if s["m"][i] <= OR_LAST_M]
    if len(k) < 3:
        return []
    hi, lo = max(s["h"][i] for i in k), min(s["l"][i] for i in k)
    out, done = [], {1: False, -1: False}
    for i in range(len(s["m"])):
        m = s["m"][i]
        if m < ORB_LO_M or m > ORB_HI_M:
            continue
        for side in (1, -1):
            if done[side]:
                continue
            if (side > 0 and s["c"][i] > hi) or (side < 0 and s["c"][i] < lo):
                done[side] = True
                stop = lo if side > 0 else hi
                gate = "aligned" if (side > 0) == (regime == "bull") else "counter"
                t = b8._trade(s, sym, f"{gate}_{'long' if side > 0 else 'short'}", i, side, stop=stop,
                              extra={"win_lo": ORB_LO_M, "win_hi": ORB_HI_M, "regime": regime})
                if t:
                    e = s["o"][i + 1]
                    t["stop_pct"] = abs(stop / e - 1)
                    out.append(t)
    return out


def daily_closes(ss: list[dict]) -> pd.Series:
    return pd.Series({s["day"]: float(s["c"][-1]) for s in ss})


# ------------------------------------------------------------------ stats
def boot_ci_level(t: pd.DataFrame, level: float, col="net", n=4000, seed=7):
    g = t.groupby("day")[col].agg(["sum", "count"])
    if len(g) < 2:
        return [None, None]
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(g), size=(n, len(g)))
    m = g["sum"].values[idx].sum(1) / g["count"].values[idx].sum(1)
    a = (1 - level) / 2 * 100
    return [round(float(np.percentile(m, a)) * 100, 4), round(float(np.percentile(m, 100 - a)) * 100, 4)]


def stats(t, by_day, halves, rnd):
    out = b8.stats(t, by_day, halves, rnd=rnd)
    if out.get("n", 0) >= 2:
        out["ci_bonf"] = boot_ci_level(t, 1 - 0.05 / N_DECISION)
        out["by_sym"] = {s: round(float(x.net.mean()) * 100, 4) for s, x in t.groupby("sym")}
        out["by_year"] = {y: [int(len(x)), round(float(x.net.mean()) * 100, 4)]
                          for y, x in t.groupby(t.day.str[:4])}
    return out


def passes(L5: dict, L1: dict) -> bool:
    if not b8.passes(L5, L1):
        return False
    return bool(L5.get("ci_bonf") and L5["ci_bonf"][0] is not None and L5["ci_bonf"][0] > 0)


def run(archives: dict) -> dict:
    # regime closes: L5 daily closes first, then each archive's own sessions after L5 ends
    base = {}
    if "L5" in archives:
        for sym in SYMS:
            f = Path(archives["L5"]) / f"{sym}.csv.gz"
            if f.exists():
                base[sym] = daily_closes(b8.sessions(f))
    res = {}
    for name, path in archives.items():
        by_day, t32, t33 = {}, [], []
        for sym in SYMS:
            f = Path(path) / f"{sym}.csv.gz"
            if not f.exists():
                continue
            ss = b8.sessions(f)
            for s in ss:
                by_day[(sym, s["day"])] = s
            t32 += h32(ss, sym)
            own = daily_closes(ss)
            d = base.get(sym, pd.Series(dtype=float))
            d = pd.concat([d, own[~own.index.isin(d.index)]]).sort_index()
            reg = regimes(d)
            for s in ss:
                t33 += orb_session(s, sym, reg.get(s["day"]))
        T32, T33 = pd.DataFrame(t32), pd.DataFrame(t33)
        hv = b8.HALVES.get(name)
        big = name in ("L5", "L1")
        r = {"sessions": len({k[1] for k in by_day}), "H32": {}, "H33": {}}
        if not T32.empty:
            for cell, g in T32.groupby("cell"):
                r["H32"][cell] = stats(g, by_day, hv, big)
                r["H32"][cell]["by_gap"] = {("up" if k > 0 else "down"): [int(len(x)), round(float(x.net.mean()) * 100, 4)]
                                            for k, x in g.groupby("gap_dir")}
        if not T33.empty:
            for cell, g in T33.groupby("cell"):
                r["H33"][cell] = stats(g, by_day, hv, big)
            for side in ("long", "short"):
                g = T33[T33.cell.str.endswith(side)]
                r["H33"][f"all_{side}"] = stats(g, by_day, hv, False)
        res[name] = r
        res[name]["_trades"] = (T32, T33)
    return res


DECISION = {"H32": [f"{h}_{g}_{e}" for h in ("with", "fade") for g in ("G0.5", "G1.0") for e in ("eod", "stop0.5")],
            "H33": ["aligned_long", "aligned_short"]}


def main(argv=None) -> int:
    argv = argv or sys.argv[1:]
    out = Path(argv[0])
    out.mkdir(parents=True, exist_ok=True)
    arch = dict(a.split("=", 1) for a in argv[1:])
    res = run(arch)
    for name, r in res.items():
        T32, T33 = r.pop("_trades")
        if not T32.empty:
            T32.to_csv(out / f"h32_{name}.csv", index=False)
        if not T33.empty:
            T33.to_csv(out / f"h33_{name}.csv", index=False)
    verdict = {}
    for h, cells in DECISION.items():
        for c in cells:
            verdict[f"{h}:{c}"] = passes(res.get("L5", {}).get(h, {}).get(c, {}),
                                         res.get("L1", {}).get(h, {}).get(c, {}))
    res["verdict"] = verdict
    assert sum(len(v) for v in DECISION.values()) == N_DECISION
    (out / "summary.json").write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps(res["verdict"], indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
