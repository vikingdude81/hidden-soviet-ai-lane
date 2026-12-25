# HSA lane → project integration memo (2026-12-24)

What the valeman/hiddensovietai audit yielded for our own lanes. Delivered artifacts:
upstream issues #1–#3 + B-A4 comment (issue #3 comment 8060458035); offline probes in
`probes/hsa_b/`; conformal prototype in `probes/hsa_b/b_conformal/conformal_bands.py`.

## 1. LPF (direct, quantified) — bands need split conformal, not Gauss-MAD
Manokhin's repo Listing E.8 (Gauss-MAD under-coverage vs conformal) reproduced on our
own lpf_3dte archive (6,046 forecasts, 69 tickers, walk-forward expanding window):

| band | raw coverage | conformal (global additive, per-tail α/2) | width cost |
|---|---|---|---|
| p5–p95 (nominal 90%) | 74.8% | **91.5%** | 1.070 → 1.411 log |
| p25–p75 (nominal 50%) | 48.2% | 64.6% (union-bound conservative) | 0.342 → 1.005 log |

- The spectra_bridge finding ("90% band covers 72%, lpf_sane gate wrongly prefers narrow")
  is the SAME failure mode Manokhin catalogs — Gaussian-tail quantiles on fat-tailed
  realized returns. Conformal fixes coverage distribution-free.
- Candidate production change (NOT yet applied, needs its own backtest per standing gate):
  recalibrate lpf_3dte bands walk-forward before gate_report.py / wall_gate consumes them;
  give the lpf_sane gate width-aware numbers so it stops rewarding artificially narrow bands.
- Scale-normalized arm FAILED (÷ band-width scores explode for tight bands, 95.6% coverage
  at log-width 7.8) — global additive is the working arm; per-vol-strata calibration is the
  obvious next arm if we productize.

## 2. Prereg/gate discipline (methodological, all lanes)
B-A4 showed the paper's headline Fisher (p=0.0088) is **under-determined by its own released
data**: 2-author cut reproduces 17/52 but only 3/4 comparators cited → p=0.0967. Lesson for
our own significance gates (FourD, computational-metaphysics, vixhal, cirno):
- A headline statistic whose reproduction requires data not shipped is a record-vs-bearer gap
  → our preregs must ship the exact roster/seed namespace AND the recomputation script.
- Always publish leave-one-out / roster-sensitivity ranges for hypergeometric-style tests;
  comparator sets are a researcher degree of freedom (Manokhin himself disclosed p→0.0812).

## 3. Audit-lane pattern reuse
This lane ran the same skeleton as vixhal-lane and cirno-lane: frozen-claim capture →
offline reproduction from the claimant's OWN released artifacts → matched-control design →
upstream issue/PR with numbers, no accusations → watch cron. The three lanes now share a
verifiable template (see external-claim-audit skill). HSA adds one new move: when the
claimant's released data is INCOMPLETE for the headline test, that gap is itself the
finding (post it neutrally, as done on issue #3).

## Open follow-ups (queued, not run)
- B-A4 matched-external-control Fisher: needs OpenAlex (API cooldown; throttled batch later).
- PR to hiddensovietai: Fisher-recompute script + sensitivity table (offered in issue #3 comment).
- LPF conformal-band production arm: own prereg + backtest (gate_report integration) — only if user greenlights.
