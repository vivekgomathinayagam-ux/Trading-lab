"""Foundry batch 10 (pre-registered: research/foundry/PREREG_batch10.md, committed c8bbba9 before computing).

H34 gap-day first hour: count (session extreme by 10:30) and trade with / fade the gap from 10:30, stop at
the 09:30-10:30 extreme. H34b: drop desk signals against the day's gap before 10:30. H35: same-bar tie,
3x twin or SPXU instead of the spec's priority. H36 (report only): Flux first extreme-band tag fade.

  python -m lab.foundry.batch10 h34 <out dir> L5=<alpaca5m dir> L1=<alpaca1m dir>
  python -m lab.foundry.batch10 desks <out dir> <alpaca1m dir> <signals.pkl>
  python -m lab.foundry.batch10 flux <out dir> <flux dir> <etf1m dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from lab.foundry import batch8 as b8
from lab.foundry import batch9 as b9

SYMS = ["SPY", "QQQ"]
SIG_M = 55              # the 10:25 bar closes 10:30; fill at the 10:30 open
RND_LO, RND_HI = 55, 270
GAPS = (("G0.3", 0.003), ("G0.6", 0.006))
N_DECISION = 13
DESK_GAP = 0.003
DESK_CUT_M = 60         # signal bars starting before 10:30
DEV_END = "2025-12-31"
UND = {"SPY": ("SPY", 1), "QQQ": ("QQQ", 1), "UPRO": ("SPY", 1), "TQQQ": ("QQQ", 1),
       "SPXU": ("SPY", -1), "SQQQ": ("QQQ", -1)}
TWIN3X = {"SPY": "UPRO", "QQQ": "TQQQ"}


# ------------------------------------------------------------------ H34
def gap_of(s: dict):
    if s["pc"] is None or not len(s["m"]) or s["m"][0] != 0:
        return None
    return s["o"][0] / s["pc"] - 1


def extreme_by_1030(s: dict):
    """(gap, low_by_1030, high_by_1030) for the count; uses the whole day (descriptive, not a rule)."""
    g = gap_of(s)
    if g is None:
        return None
    early = s["m"] <= SIG_M
    if not early.any() or early.all():
        return None
    return g, bool(s["l"][early].min() <= s["l"].min()), bool(s["h"][early].max() >= s["h"].max())


def h34_session(s: dict, sym: str) -> list:
    """Trades decided at the close of the 10:25 bar; only bars m <= 55 are read for the decision."""
    g = gap_of(s)
    if g is None:
        return []
    idx = np.where(s["m"] == SIG_M)[0]
    if not len(idx):
        return []
    i = int(idx[0])
    if i + 1 >= len(s["m"]):
        return []
    lo, hi = float(s["l"][: i + 1].min()), float(s["h"][: i + 1].max())
    gdir = 1 if g > 0 else -1
    e = s["o"][i + 1]
    out = []
    for gname, gmin in GAPS:
        if abs(g) < gmin:
            continue
        for how, side in (("with", gdir), ("fade", -gdir)):
            stop = lo if side > 0 else hi
            if (side > 0 and e <= stop) or (side < 0 and e >= stop):
                continue
            t = b8._trade(s, sym, f"{how}_{gname}", i, side, stop=stop,
                          extra={"win_lo": RND_LO, "win_hi": RND_HI, "gap": g,
                                 "stop_pct": abs(e / stop - 1)})
            if t:
                out.append(t)
    return out


def run_h34(archives: dict) -> dict:
    res = {}
    for name, path in archives.items():
        by_day, trades, cnt = {}, [], []
        for sym in SYMS:
            f = Path(path) / f"{sym}.csv.gz"
            if not f.exists():
                continue
            ss = b8.sessions(f)
            for s in ss:
                by_day[(sym, s["day"])] = s
                trades += h34_session(s, sym)
                x = extreme_by_1030(s)
                if x:
                    cnt.append(dict(sym=sym, day=s["day"], gap=x[0], low_early=x[1], high_early=x[2]))
        T, C = pd.DataFrame(trades), pd.DataFrame(cnt)
        hv = b8.HALVES.get(name)
        big = name in ("L5", "L1")
        r = {"sessions": len({k[1] for k in by_day}), "count": count_table(C), "H34a": {}}
        if not T.empty:
            for cell, g in T.groupby("cell"):
                r["H34a"][cell] = b9.stats(g, by_day, hv, big)
                r["H34a"][cell]["ci_bonf"] = b9.boot_ci_level(g, 1 - 0.05 / N_DECISION)
                r["H34a"][cell]["by_gap"] = {("up" if k > 0 else "down"): [int(len(x)), round(float(x.net.mean()) * 100, 4)]
                                             for k, x in g.groupby(np.sign(g.gap))}
        res[name] = r
        res[name]["_trades"] = T
    return res


def count_table(C: pd.DataFrame) -> dict:
    if C.empty:
        return {}
    up, dn = C[C.gap >= DESK_GAP], C[C.gap <= -DESK_GAP]
    return {"all_days_low_by_1030": round(float(C.low_early.mean()), 3),
            "all_days_high_by_1030": round(float(C.high_early.mean()), 3),
            "gap_up_low_by_1030": [int(len(up)), round(float(up.low_early.mean()), 3) if len(up) else None],
            "gap_down_high_by_1030": [int(len(dn)), round(float(dn.high_early.mean()), 3) if len(dn) else None],
            "gap_up_high_by_1030": round(float(up.high_early.mean()), 3) if len(up) else None,
            "gap_down_low_by_1030": round(float(dn.low_early.mean()), 3) if len(dn) else None}


def h34_pass(L5: dict, L1: dict) -> bool:
    return bool(b8.passes(L5, L1) and L5.get("ci_bonf") and L5["ci_bonf"][0] is not None and L5["ci_bonf"][0] > 0)


# ------------------------------------------------------------------ H34b / H35 (desk signal tables)
def day_gaps(data: dict) -> dict:
    """{(underlying, day): gap} from 1-min sessions: first open / previous session's last close."""
    out = {}
    for u in ("SPY", "QQQ"):
        d = data[u]
        g = d.groupby("day", sort=True)
        o, c = g["o"].first(), g["c"].last()
        pc = c.shift(1)
        for day in o.index:
            if not np.isnan(pc.get(day, np.nan)):
                out[(u, day)] = float(o[day] / pc[day] - 1)
    return out


def against_gap(sig: pd.DataFrame, gaps: dict) -> np.ndarray:
    """True where the signal's side opposes its underlying's gap (|gap| >= 0.3%) and the bar starts before 10:30."""
    t = sig["t"].dt.tz_convert("America/New_York")
    m = (t.dt.hour * 60 + t.dt.minute - 570).values
    res = np.zeros(len(sig), dtype=bool)
    for k, (sym, day) in enumerate(zip(sig.sym.values, sig.day.values)):
        u, sgn = UND[sym]
        g = gaps.get((u, day))
        if g is None or abs(g) < DESK_GAP or m[k] >= DESK_CUT_M:
            continue
        res[k] = (sgn > 0 and g < 0) or (sgn < 0 and g > 0)
    return res


def paired(base: pd.DataFrame, alt: pd.DataFrame, col: str = "pnl") -> pd.DataFrame:
    """Per-session P&L of two pick() results over the union of their sessions (no trade = 0)."""
    a = base.set_index("day")[col]
    b = alt.set_index("day")[col]
    idx = a.index.union(b.index)
    return pd.DataFrame({"base": a.reindex(idx).fillna(0.0), "alt": b.reindex(idx).fillna(0.0)})


def diff_stats(p: pd.DataFrame, level: float = 0.95, n: int = 2000, seed: int = 7) -> dict:
    d = (p.alt - p.base).values
    if len(d) < 2:
        return {"n": int(len(d))}
    rng = np.random.default_rng(seed)
    m = rng.choice(d, size=(n, len(d)), replace=True).mean(1)
    a = (1 - level) / 2 * 100
    return {"n": int(len(d)), "n_changed": int((d != 0).sum()), "mean": round(float(d.mean()), 4),
            "ci": [round(float(np.percentile(m, a)), 4), round(float(np.percentile(m, 100 - a)), 4)]}


def h34b(sig: pd.DataFrame, gaps: dict, rule: str) -> dict:
    from lab.foundry.batch7 import pick
    s = sig[sig.rule == rule].reset_index(drop=True)
    mask = ~against_gap(s, gaps)
    out = {}
    for part, sel in (("dev", s.day <= DEV_END), ("h1", s.day <= "2023-12-31"),
                      ("h2", (s.day > "2023-12-31") & (s.day <= DEV_END)), ("holdout", s.day > DEV_END)):
        ss = s[sel.values]
        mm = mask[sel.values]
        base, alt = pick(ss), pick(ss, mm)
        r = diff_stats(paired(base, alt))
        r2 = diff_stats(paired(base, alt, "pnl2"))
        r["mean_2x"] = r2.get("mean")
        if part == "dev":
            r["ci_bonf"] = diff_stats(paired(base, alt), 1 - 0.05 / N_DECISION)["ci"]
            r["base_mean_per_trade"] = round(float(base.pnl.mean()), 4)
            r["alt_mean_per_trade"] = round(float(alt.pnl.mean()), 4)
            bm, am = base.set_index("day"), alt.set_index("day")
            r["sessions_changed"] = int(sum(1 for d in bm.index if d not in am.index
                                            or am.at[d, "t"] != bm.at[d, "t"] or am.at[d, "sym"] != bm.at[d, "sym"]))
        out[part] = r
    return out


def diff_pass(r: dict, min_n: int = 0) -> bool:
    dv = r.get("dev", {})
    return bool(dv.get("n_changed", 0) >= min_n and dv.get("mean", 0) > 0 and dv.get("ci", [0])[0] > 0
                and (dv.get("ci_bonf") or [0])[0] > 0 and r.get("h1", {}).get("mean", 0) > 0
                and r.get("h2", {}).get("mean", 0) > 0 and (dv.get("mean_2x") or 0) > 0
                and r.get("holdout", {}).get("mean", -1) >= 0)


def tie_alt(group: pd.DataFrame, kind: str):
    """group = all valid signals of one rule on the spec pick's bar (sorted by priority).
    Returns the alternative row or None when the bar is not a tie of this kind."""
    spec = group.iloc[0]
    syms = list(group.sym)
    if kind == "long3x":
        if spec.sym in TWIN3X:
            for s3 in ("TQQQ", "UPRO"):
                if s3 in syms:
                    return group[group.sym == s3].iloc[0]
        return None
    if kind == "spxu":
        if spec.sym == "SQQQ" and "SPXU" in syms:
            return group[group.sym == "SPXU"].iloc[0]
        return None
    raise ValueError(kind)


def h35(sig: pd.DataFrame, rule: str) -> dict:
    from lab.foundry.batch7 import pick
    s = sig[(sig.rule == rule) & sig.valid].reset_index(drop=True)
    base = pick(s)
    bykey = {k: g for k, g in s.groupby(["day", "t"], sort=False)}
    out = {}
    for kind in ("long3x", "spxu"):
        rows = []
        for r in base.itertuples():
            g = bykey[(r.day, r.t)].sort_values("prio")
            a = tie_alt(g, kind)
            if a is None:
                continue
            rows.append(dict(day=r.day, base=r.pnl, alt=a.pnl, base2=r.pnl2, alt2=a.pnl2,
                             third=a.pnl / 3.0, base_sym=r.sym, alt_sym=a.sym,
                             base_stop=r.reason == "stop", alt_stop=a.reason == "stop"))
        T = pd.DataFrame(rows)
        res = {}
        if T.empty:
            out[kind] = {"dev": {"n": 0}}
            continue
        for part, sel in (("dev", T.day <= DEV_END), ("h1", T.day <= "2023-12-31"),
                          ("h2", (T.day > "2023-12-31") & (T.day <= DEV_END)), ("holdout", T.day > DEV_END)):
            x = T[sel]
            p = pd.DataFrame({"base": x.base.values, "alt": x.alt.values})
            r = diff_stats(p)
            r["mean_2x"] = diff_stats(pd.DataFrame({"base": x.base2.values, "alt": x.alt2.values})).get("mean")
            r["third_minus_base"] = round(float((x.third - x.base).mean()), 4) if len(x) else None
            r["stop_rate_base_alt"] = [round(float(x.base_stop.mean()), 3), round(float(x.alt_stop.mean()), 3)] if len(x) else None
            if part == "dev":
                r["ci_bonf"] = diff_stats(p, 1 - 0.05 / N_DECISION)["ci"] if len(x) > 1 else None
                r["n_changed"] = int(len(x))
            res[part] = r
        out[kind] = res
    return out


# ------------------------------------------------------------------ H36 Flux first tag
def flux_points(path: Path) -> pd.DataFrame:
    j = json.loads(Path(path).read_text())
    pts = j.get("points") or (j.get("data") or {}).get("points") or []
    rows = [dict(time=int(p["time"]), price=p.get("price"), xl=(p.get("extreme") or {}).get("lower"),
                 xu=(p.get("extreme") or {}).get("upper")) for p in pts]
    f = pd.DataFrame(rows)
    if f.empty:
        return f
    f["ts"] = pd.to_datetime(f.time, unit="s", utc=True).dt.tz_convert("America/New_York").dt.floor("min")
    return f.drop_duplicates("ts").set_index("ts")


def align_flux(f: pd.DataFrame, bars: pd.DataFrame) -> tuple[int, pd.DataFrame]:
    """Shift k in {0, 1}: the point stamped t carries the close of bar t-k. Returns (k, points re-keyed to
    the bar whose close they carry). Pick the k that matches more prices (within 0.02%)."""
    best = None
    for k in (0, 1):
        carried = f.index - pd.Timedelta(minutes=k)
        c = bars["c"].reindex(carried).values
        ok = np.abs(f.price.values / c - 1) < 0.0002
        score = int(np.nansum(ok))
        if best is None or score > best[0]:
            best = (score, k)
    k = best[1]
    g = f.copy()
    g.index = f.index - pd.Timedelta(minutes=k)
    return k, g


def first_tags(f: pd.DataFrame, bars: pd.DataFrame) -> dict:
    """{side: bar timestamp of the decision}; the point keyed to bar t is known at bar t's close, so the
    decision is made at bar t's close and filled at the next bar's open."""
    out = {}
    day_bars = bars
    for t, r in f.iterrows():
        if t.hour * 60 + t.minute < 600 or t not in day_bars.index:
            continue
        c = day_bars.at[t, "c"]
        if 1 not in out and r.xl is not None and c <= r.xl:
            out[1] = t
        if -1 not in out and r.xu is not None and c >= r.xu:
            out[-1] = t
        if len(out) == 2:
            break
    return out


def fx_trade(bars: pd.DataFrame, t, side: int, exit_kind: str):
    pos = bars.index.get_loc(t)
    if pos + 1 >= len(bars):
        return None
    e = bars.o.iloc[pos + 1]
    stop = e * (1 - 0.005) if side > 0 else e * (1 + 0.005)
    end_t = bars.index[pos + 1] + pd.Timedelta(minutes=30) if exit_kind == "30m" else None
    for k in range(pos + 1, len(bars)):
        b = bars.iloc[k]
        ts = bars.index[k]
        if exit_kind == "stop" and ((side > 0 and b.l <= stop) or (side < 0 and b.h >= stop)):
            x = min(b.o, stop) if side > 0 else max(b.o, stop)
            return side * (x / e - 1) - b8.COST
        if (end_t is not None and ts >= end_t) or ts.hour * 60 + ts.minute >= 955 or k == len(bars) - 1:
            return side * (b.c / e - 1) - b8.COST if end_t is None else side * (b.o / e - 1) - b8.COST
    return None


def run_flux(flux_dir: Path, etf1m: Path, seed: int = 21) -> dict:
    rng = np.random.default_rng(seed)
    bars_all = {}
    for sym in SYMS:
        from lab.foundry.rules import load_bars
        bars_all[sym] = load_bars(Path(etf1m) / f"{sym}.csv.gz")
    rows, shifts = [], []
    for p in sorted(Path(flux_dir).glob("*.json")):
        day, sym = p.stem.split("_")
        if sym not in bars_all:
            continue
        b = bars_all[sym]
        b = b[b.index.date.astype(str) == day] if hasattr(b.index.date, "astype") else b[[str(x) == day for x in b.index.date]]
        if b.empty:
            continue
        f = flux_points(p)
        if f.empty:
            continue
        k, g = align_flux(f, b)
        shifts.append(dict(day=day, sym=sym, shift=k))
        for side, t in first_tags(g, b).items():
            r = dict(day=day, sym=sym, side=side, t=str(t))
            for ex in ("30m", "eod", "stop"):
                r[ex] = fx_trade(b, t, side, ex)
                cand = [x for x in b.index if 600 <= x.hour * 60 + x.minute <= 900]
                draws = [fx_trade(b, cand[rng.integers(0, len(cand))], side, ex) for _ in range(50)]
                draws = [d for d in draws if d is not None]
                r[f"rnd_{ex}"] = float(np.mean(draws)) if draws else None
            rows.append(r)
    T = pd.DataFrame(rows)
    S = pd.DataFrame(shifts)
    out = {"files": int(len(S)), "shift_counts": S.groupby("shift").size().to_dict() if len(S) else {},
           "shift1_days": sorted(S[S["shift"] == 1].day.unique().tolist()) if len(S) else []}
    for side in (1, -1):
        x = T[T.side == side] if len(T) else T
        name = "long_at_lower" if side > 0 else "short_at_upper"
        out[name] = {ex: {"n": int(x[ex].notna().sum()), "mean": round(float(x[ex].mean()) * 100, 4) if len(x) else None,
                          "pos": int((x[ex] > 0).sum()), "rnd_mean": round(float(x[f"rnd_{ex}"].mean()) * 100, 4) if len(x) else None}
                     for ex in ("30m", "eod", "stop")}
    out["_trades"] = T
    return out


# ------------------------------------------------------------------ main
def main(argv=None) -> int:
    argv = argv or sys.argv[1:]
    mode, out = argv[0], Path(argv[1])
    out.mkdir(parents=True, exist_ok=True)
    if mode == "h34":
        arch = dict(a.split("=", 1) for a in argv[2:])
        res = run_h34(arch)
        for name, r in res.items():
            T = r.pop("_trades")
            if not T.empty:
                T.to_csv(out / f"h34_{name}.csv", index=False)
        res["verdict"] = {c: h34_pass(res.get("L5", {}).get("H34a", {}).get(c, {}),
                                      res.get("L1", {}).get("H34a", {}).get(c, {}))
                          for c in [f"{h}_{g}" for h in ("with", "fade") for g, _ in GAPS]}
        (out / "h34.json").write_text(json.dumps(res, indent=1, default=str))
    elif mode == "desks":
        from lab.foundry.batch7 import load_all
        data = load_all(Path(argv[2]))
        sig = pd.read_pickle(argv[3])
        gaps = day_gaps(data)
        res = {"H34b": {}, "H35": {}, "verdict": {}}
        for rule in ("volspike", "orb_3x", "ema_3x"):
            res["H34b"][rule] = h34b(sig, gaps, rule)
            res["verdict"][f"H34b:{rule}"] = diff_pass(res["H34b"][rule])
            res["H35"][rule] = h35(sig, rule)
            for kind in ("long3x", "spxu"):
                res["verdict"][f"H35:{rule}:{kind}"] = diff_pass(res["H35"][rule][kind], 30)
        (out / "desks.json").write_text(json.dumps(res, indent=1, default=str))
    elif mode == "flux":
        res = run_flux(Path(argv[2]), Path(argv[3]))
        T = res.pop("_trades")
        T.to_csv(out / "h36_flux.csv", index=False)
        (out / "h36.json").write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps(res.get("verdict", res), indent=1, default=str)[:4000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
