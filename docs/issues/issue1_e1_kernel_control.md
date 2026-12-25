**Scope:** `verify_appendix_e.py` Listing E.1 / paper §4.1 & App E.1.

First: the arithmetic in this repo is excellent — I independently re-derived every published statistic (hypergeometric Fisher p = C(17,4)/C(52,4) = 0.0087912; GT coverage 1−7895/27390 = 71.18%; Chao1_bc = 29,040.8; the lag percentages) and all reproduce exactly, and `verify_appendix_e.py` runs clean (numpy 2.x, Python 3.13).

**Observation.** The E.1 identity `NW == softmax(log K)` is *kernel-independent*: for **any** pointwise-positive kernel K, `softmax(log K)_j = K_j/ΣK_j` by algebra. The Gaussian form in E.1 is not doing any work.

**Executable control** (stdlib+numpy, deterministic seed 7): replacing the Gaussian kernel in E.1 with (a) rational `K = 1/(1+||q−k||₁)` and (b) compact-support `K = max(0, 1−||q−k||₂)` reproduces the same machine-precision agreement (max |diff| ≤ 1.4e-17 across three random regimes; probe script: https://github.com/vikingdude81/hidden-soviet-ai-lane `probes/probe1_nadaraya_identity.py`).

**Why it matters under this repo's own standard #2** ("separate *algebraic equivalence* from *explicit bibliographic credit*"): as written, a reader can take "verified to 1e-16" as evidence that Nadaraya's 1964 operator *is* the Transformer attention operator. It is an implementation check for one kernel — the same constant appears for any kernel of any vintage, so the constant carries no genealogical information. The paper itself concedes this at §4.1 ("implementation check rather than proof of historical transmission"); the repo/table layer does not currently carry the caveat.

**Proposed fix (happy to PR):**
1. Add a `E.1b` control cell running the identity for a non-Gaussian kernel, labeled "universality control".
2. Rename the headline claim in README/Table-7 layer to "Nadaraya kernel regression written in attention notation (universal identity for positive kernels)", keeping the (real and important) priority claim for fixed-kernel nonparametric regression 1962–64.
