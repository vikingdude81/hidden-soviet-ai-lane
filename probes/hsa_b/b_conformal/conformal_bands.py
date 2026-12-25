"""conformal_bands.py — PROTOTYPE (hsa-lane B): split-conformal recalibration of LPF lpf_3dte p5–p95 bands.

Motigation: spectra_bridge score showed nominal-90% band covers ~72% and the lpf_sane
gate prefers narrow bands (classic Gauss-MAD failure; Manokhin repo Listing E.8 demos
the same contrast). Split conformal gives distribution-free walk-forward coverage.

Method (median-centered split conformal, log-return space):
  y_t   = log(c3/spot); m_t = log(p50/spot)
  s_t   = max(m_t - y_t, y_t - m_t)          nonconformity score
  q_hat = ceil((1-alpha)(n+1))-quantile of calibration scores (expanding window)
  band' = spot * exp([m - q_hat, m + q_hat])
Exchangeability caveat: expanding-window conformal on a regime-drifting series is
approximately valid; report per-year coverage honestly.
Prototype only — does not modify the production scorer.
"""
import json, math, os, pathlib, sys
from datetime import datetime
import numpy as np
import pandas as pd

ROOT = pathlib.Path(r"E:\lpf_pipeline")
DATA = pathlib.Path(os.environ.get("LPF_DATA_ROOT", r"E:\lpf_data"))

def load_forecasts():
    runs = sorted(p for p in (ROOT / "outputs").iterdir()
                  if p.is_dir() and p.name[:4] == "2026" and "_" in p.name)
    rows = []
    for rd in runs:
        try:
            run_date = datetime.strptime(rd.name[:13], "%Y-%m-%d_%H%M")
        except ValueError:
            continue
        for f in rd.glob("*_trade_sizing.json"):
            try:
                d = json.loads(f.read_text())
                q = d.get("lpf_3dte") or {}
                if not all(k in q for k in ("p5", "p25", "p50", "p75", "p95")):
                    continue
                spot = float(d["spot"]); tk = d["ticker"]
                pq = DATA / "history" / f"{tk}.parquet"
                if not pq.exists():
                    continue
                px = pd.read_parquet(pq); px["date"] = pd.to_datetime(px["date"])
                hist = px[px.date <= run_date]
                if len(hist) < 70:
                    continue
                i0 = int(np.argmin(np.abs(hist.close.values - spot)))
                fut = px[px.date > hist.date.iloc[i0]].reset_index(drop=True)
                if len(fut) < 4:
                    continue
                c3 = float(fut.close.iloc[3])
                rows.append(dict(run=rd.name, date=run_date, tk=tk, spot=spot, c3=c3,
                                 p5=q["p5"], p25=q["p25"], p50=q["p50"], p75=q["p75"], p95=q["p95"],
                                 sane=bool(d.get("lpf_sane", True))))
            except Exception:
                continue
    return pd.DataFrame(rows)

def conformal_eval(df, alpha, min_cal=60, normalize=True):
    # ASYMMETRIC split conformal: calibrate each tail separately (union bound, alpha/2 each),
    # preserving the band's native skew; q<0 shrinks, q>0 widens.
    df = df.sort_values("date").reset_index(drop=True)
    y = np.log(df.c3 / df.spot)
    lo0 = np.log(df.p5 / df.spot); hi0 = np.log(df.p95 / df.spot)
    if alpha > 0.5:  # cov50 mode: calibrate p25/p75 instead
        lo0, hi0 = np.log(df.p25 / df.spot), np.log(df.p75 / df.spot)
    scale = hi0 - lo0
    sl = lo0 - y; su = y - hi0
    keep = np.isfinite(sl) & np.isfinite(su) & np.isfinite(scale) & (scale > 1e-6)
    df = df[keep].reset_index(drop=True)
    y = np.log(df.c3 / df.spot)
    lo0 = np.log(df.p5 / df.spot); hi0 = np.log(df.p95 / df.spot)
    if alpha > 0.5:
        lo0, hi0 = np.log(df.p25 / df.spot), np.log(df.p75 / df.spot)
    scale = hi0 - lo0
    sl = lo0 - y; su = y - hi0
    a_side = alpha / 2
    RESULTS = []
    for norm in (False, True):
        s_lo = sl / scale if norm else sl
        s_hi = su / scale if norm else su
        cov, widths, evaled = [], [], 0
        for i in range(len(df)):
            if i < min_cal:
                continue
            n = i
            qlev = min(1.0, math.ceil((1 - a_side) * (n + 1)) / n)
            q_lo = float(np.quantile(s_lo.iloc[:i].values, qlev, method="higher"))
            q_hi = float(np.quantile(s_hi.iloc[:i].values, qlev, method="higher"))
            m = scale.iloc[i] if norm else 1.0
            lo, hi = lo0.iloc[i] - q_lo * m, hi0.iloc[i] + q_hi * m
            hit = (y.iloc[i] >= lo) & (y.iloc[i] <= hi)
            cov.append(int(hit)); widths.append(hi - lo); evaled += 1
        tag = "norm" if norm else "global"
        RESULTS.append((alpha, tag, evaled, float(np.mean(cov)), float(np.mean(widths))))
        print(f"  conformal alpha={alpha} [{tag}]: n={evaled} coverage {np.mean(cov):.1%} mean log width {np.mean(widths):.3f}")
    return RESULTS

def main():
    df = load_forecasts()
    if df.empty:
        print("no forecasts found"); return
    df["cov90_raw"] = ((df.c3 >= df.p5) & (df.c3 <= df.p95)).astype(int)
    df["cov50_raw"] = ((df.c3 >= df.p25) & (df.c3 <= df.p75)).astype(int)
    w90 = np.log(df.p95 / df.p5); w50 = np.log(df.p75 / df.p25)
    print(f"n={len(df)} forecasts, {df.tk.nunique()} tickers, sane={df.sane.mean():.0%}")
    print(f"raw cov90 {df.cov90_raw.mean():.1%} (width {w90.mean():.3f}) | raw cov50 {df.cov50_raw.mean():.1%} (width {w50.mean():.3f})")
    res = {"n": len(df), "raw": {"cov90": float(df.cov90_raw.mean()), "cov50": float(df.cov50_raw.mean())}}
    for alpha in (0.10, 0.50):
        for tag, sub in (("all", df), ("sane", df[df.sane])):
            print(f"[{tag}]")
            rows = conformal_eval(sub, alpha)
            for a, t, ev, cov, wid in rows:
                res[f"conf{alpha}_{tag}_{t}"] = dict(evaluated=ev, coverage=round(cov, 4), mean_log_width=round(wid, 4))
    out = pathlib.Path(r"C:\Users\akbon\research\hidden-soviet-ai-lane\probes\hsa_b\b_conformal\conformal_result.json")
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")

if __name__ == "__main__":
    main()
