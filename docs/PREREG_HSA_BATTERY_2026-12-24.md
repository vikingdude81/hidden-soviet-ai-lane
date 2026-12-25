# PREREG — HSA falsification battery (frozen 2026-12-24)
Target claims: Manokhin "Hidden History of Soviet AI" (Zenodo 25420505) + hiddensovietai.com.
Namespace: probes/hsa_b/ (one dir per arm). Amendments append-only below this line.
Standing gate: review by fresh-context lane ('Dot') BEFORE running arms; archive to docs/reviews/.

## B-A1 Reference-list reproduction (citation-absence, PDF-native)
6 anchor papers: Vaswani 2017, Bahdanau 2014, Kipf–Welling 2017, Ho 2020, Watkins–Dayan 1992,
Mnih 2015 DQN. Extract full reference lists from open PDFs; count refs whose title/author hits
{Nadaraya, Aizerman, Rozonoer, Stratonovich, Ivakhnenko}.
PASS: 0/6 anchors contain any hit (matches paper). FAIL: any anchor contains a hit → paper's
audit tables materially wrong. NULL: paper unobtainable for an anchor (record per-anchor).

## B-A2 Universal-identity tax (COMPLETE — probe1, 2026-12-24)
Claim "Nadaraya ≡ softmax attention to 8.33e-17" = universal identity softmax(log K)=K/ΣK for any
kernel. probe1 reproduces same-magnitude constants for three unrelated kernels incl. rational-L1.
VERDICT: definitional identity, zero genealogy content. Standing filter adopted: any "verified to
1e-16" attribution claim must state whether the identity is kernel-parameterized (universal) or
architecture-specific (informative).

## B-A3 Dossier lag sampling
Sample 8 of 92 dossiers (stratified: 3 CIA, 2 JPRS, 1 RAND, 1 NASA TT, 1 FTD) from CIA Reading
Room/DTIC; recompute original→translation lag from document dates.
PASS: ≥6/8 lag values within ±1 month of the paper's ledger entries. FAIL: ≥3 mismatches.
Spot-checks already done informally (SWM 86-20051, RM-2799-PR: exact) — formalize here.

## B-A4 Matched-control citation test (fixes author's n_W=4 comparator flaw)
For each of the 48 Soviet pioneers pick the nearest non-Soviet contemporary in the SAME subfield
(same OpenAlex topics, comparable career window). Recompute one-sided Fisher on the 96-roster
against Hinton/LeCun/Bengio reference sets (or S2 equivalent if OpenAlex 429 persists; hub IP
currently throttled by both — schedule from a cooled window or alternate egress).
PASS(claim survives): p < 0.05 with matched comparators. DOWNGRADE: p ≥ 0.05 → author's p=0.0088
is comparator-composition artifact, paper's own caveat confirmed as load-bearing.

## B-A5 Transmission-graph mechanism (from paper Sec 4.3, our front-run)
Test: P(pioneer A cited in author X's work) ~ f(collaborator-graph proximity between A's lineage
and X), controlling for subfield. Predicts the Vapnik→LeCun(34x)/Sutskever→Hinton(2013) pattern
generalizes. Free lane (OpenAlex/S2 coauthor edges). Outcome would feed Bearer 2.0 as a measured
bearer-transmission graph. Eligibility: after B-A1/A4.

## B-A6 DEFERRED (eligibility = source acquisition)
Galushkin 1974 p.185 arctan-surrogate bitwise diff vs SpikingJelly ATan (needs Russian monograph
scan; site claims 0.0 diff). Do not run until scan in hand.

## Null-control requirement (standing)
B-A4 doubles as the state-matched null for the paper's headline Fisher claim. No verdict upgrade
on Audit III without it.
