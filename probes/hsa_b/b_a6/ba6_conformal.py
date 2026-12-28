# B-A6: audit of Manokhin Zenodo 25668088 ("When Does Conformal Recalibration Improve
# Proper Scores?") — numerical verification of the break-even core.
# VERDICT 2026-12-28: Theorem 3(2), Corollary 2(1), Corollary 2(2) all REPRODUCE.
#   - Worked examples (invariant score 103/110; worsening +389/11000 at [0.09,0.91];
#     -6.4% for raw [0,1]) imply normalization IS_alpha = 0.5*[length + (2/alpha)*penalty]
#     (half the standard interval score); under that normalization every number matches.
#   - Pitfall: threshold claims MUST be checked in exact integer/Fraction arithmetic —
#     float ceil/equality on (n+1)*tau gives wrong minimal n (62 vs true 33 for e=5pp).
import numpy as np
from fractions import Fraction
from math import ceil

rng = np.random.default_rng(20261228)
alpha = Fraction(1, 5)
tau = Fraction(4, 5)     # Thm 3(2): tau = 1-alpha = 0.8
tau9 = Fraction(9, 10)   # Corollary 2(1) works at tau = 0.90
n, k = 9, 8
m = n + 1 - k
p = Fraction(k, n + 1)
Dn = p * (1 - p) / (n + 2) + (p - tau) ** 2
print(f"n=9 alpha=0.2 k={k}: Dn={Dn} sqrt(Dn)={float(Dn)**0.5:.6f}")

# --- Theorem 3(2) MC: Unif(-1,1), raw [-b,b], full order-stat construction, half-norm IS ---
def sim_t3(b, N=1_000_000):
    cal = rng.uniform(-1, 1, size=(N, n))
    r = np.sort(np.abs(cal) - b, axis=1)[:, k - 1]
    W = b + r
    y = rng.uniform(-1, 1, size=N)
    IS = W + (1.0 / float(alpha)) * (np.maximum(-W - y, 0) + np.maximum(y - W, 0))  # = 0.5 std IS
    IS0 = b + (1.0 / float(alpha)) * (np.maximum(-b - y, 0) + np.maximum(y - b, 0))
    return IS.mean(), IS0.mean(), W

# symbolic invariant: E[IS_CQR] = E[W] + (1/2a)E[(1-W)^2], W~Beta(k, n+1-k)
EW, EW2 = Fraction(k, n + 1), Fraction(k * (k + 1), (n + 1) * (n + 2))
inv = EW + Fraction(1, 2) / alpha * (1 - 2 * EW + EW2)
print(f"predicted invariant E[IS_half] = {inv} ({float(inv):.6f}) | claimed 103/110 = {103/110:.6f}")

for b in (0.0, 0.09, 0.5, 0.82, 1.0):
    h, h0, W = sim_t3(b)
    pred_gain = (Fraction(b).limit_denominator(100) - tau) ** 2 - Dn
    pred_gain = float(pred_gain) / (2 * float(alpha))
    print(f"b={b:.2f}: E[IS_half]={h:.5f} gain_sim={h0-h:+.5f} gain_pred={pred_gain:+.5f} "
          f"E[W]={W.mean():.5f} (Beta mean {k/(n+1):.4f})")
print(f"claimed worsening [0.09,0.91] = 389/11000 = {389/11000:.6f}; "
      f"predicted = {-float(((Fraction(82,100)-tau)**2 - Dn)/(2*alpha)):.6f}")

# --- Corollary 2(1): EXACT arithmetic only (float ceil pitfall!) ---
def D_exact(nn):
    kk = -(-(9 * (nn + 1)) // 10)  # integer ceil(9(n+1)/10)
    pp = Fraction(kk, nn + 1)
    return pp * (1 - pp) / (nn + 2) + (pp - tau9) ** 2

print("\nCorollary 2(1) sqrt(Dn), integer-rank sizes:")
for nn in (29, 49, 99, 199, 999):
    print(f"  n={nn}: {100*float(tau9*(1-tau9)/(nn+2))**0.5:.2f}pp  (claimed 5.4,4.2,3.0,2.1,0.95)")
for e in (Fraction(5, 100), Fraction(2, 100), Fraction(1, 100)):
    ni = next(nn for nn in range(1, 6000) if (9 * (nn + 1)) % 10 == 0 and e * e > tau9 * (1 - tau9) / (nn + 2))
    ng = next(nn for nn in range(1, 6000) if e * e > D_exact(nn))
    print(f"  e={float(e):.3f}: min integer-rank n={ni} | min general n={ng}  (claimed 39/229/899 and 33/222/899)")

# --- Corollary 2(2): shrinkage ---
print("\nCorollary 2(2):")
for b in (0.7, 0.75):
    e = Fraction(7, 10) - tau if b == 0.7 else Fraction(3, 4) - tau
    v = Dn
    lam = float(e * e / (e * e + v))
    N = 500_000
    cal = rng.uniform(-1, 1, size=(N, n))
    W = b + np.sort(np.abs(cal) - b, axis=1)[:, k - 1]
    Wl = b + lam * (W - b)
    y = rng.uniform(-1, 1, size=N)
    exc = ((Wl - float(tau)) ** 2).mean() / (2 * float(alpha))
    pred = float(((1 - lam) ** 2 * e * e + lam * lam * v) / (2 * alpha))
    print(f"  b={b}: lam*={lam:.4f} excess_sim={exc:.5f} excess_pred={pred:.5f} "
          f"< min(e2,v)/(2a)={min(float(e)**2, float(v))/(2*float(alpha)):.5f}")
