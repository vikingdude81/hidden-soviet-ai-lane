**Minor consistency fix.**

- Zenodo abstract (DOI 10.5281/zenodo.25420505) states the Nadaraya↔softmax agreement constant as **3.33e-16**.
- Table 7 in the preprint states **8.33e-17**.
- App E listings show both values (they are shape-dependent max reductions over different tensor shapes, e.g. (128,128) vs (128,128,256,128)).

Both are IEEE-754 double-precision roundoff and both are reproducible, but quoting two different "headline" constants in one document invites exactly the skeptical reading the rest of the repo preempts. Suggest one canonical shape + value in the abstract, table, and repo README (or report the pair explicitly as shape-indexed).

Also worth adding to any headline constant near Issue #1's universality caveat: the same 1e-16-class constant appears for *any* pointwise-positive kernel (see that issue's control), so readers should anchor on the 1962–64 priority claim, not the roundoff magnitude.
