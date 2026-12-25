# probe: Nadaraya-Watson vs softmax attention universality
# Claim under audit: "Nadaraya (1964) = constant-norm softmax weighting operator to 8.33e-17"
# Test 1: is NW==softmax-attention a UNIVERSAL identity (softmax(log K) == K/sum K) for ANY kernel?
# Test 2: what does attention have that NW 1964 does not? (query-adaptive kernel: kappa_ij depends on learned q_i)
import numpy as np
rng = np.random.default_rng(20261224)

# --- Test 1: universal identity ---
for kern, name in [
    (lambda d: np.exp(-np.sum(d*d, axis=-1)), "gaussian-ish (no sigma)"),
    (lambda d: 1.0/(1.0+np.sum(np.abs(d), axis=-1)), "weird rational L1 kernel"),
    (lambda d: np.maximum(0.0, 1.0-np.sum(d*d, axis=-1))**2, "compactly-supported quadratic"),
]:
    X = rng.normal(size=(10,4)); y = rng.normal(size=10); xq = rng.normal(size=4)
    K = kern(X - xq)                      # Nadaraya-Watson weights (1964): K_i / sum K
    nw = K / K.sum()
    sm = np.exp(np.log(K)) / np.exp(np.log(K)).sum()   # softmax(log K) == softmax-attention weights
    print(f"{name:32s} max|NW - softmax(logK)| = {np.max(np.abs(nw-sm)):.3e}")

# --- Test 2: functional gap: query-adaptive kernel (absent in NW 1964) ---
n, d = 12, 8
K_ = rng.normal(size=(n,d)); V_ = rng.normal(size=(n,3))
q1 = rng.normal(size=d); q2 = rng.normal(size=d)
def softmax(v):
    e = np.exp(v - v.max()); return e / e.sum()
def attn(q):
    w = softmax((K_ @ q)/np.sqrt(d))
    return w @ V_
a1, a2 = attn(q1), attn(q2)
print("adaptive: same keys, two queries -> outputs differ:", np.max(np.abs(a1-a2)) > 1e-9)
# NW analogue: single fixed query point only; kernel shape fixed, not learned per-query.
print("=> NW is attention with a FIXED, non-learned kernel evaluated at one point xq;")
print("   identity holds by definition for ANY kernel once you set kappa = log K; no genealogy content.")
