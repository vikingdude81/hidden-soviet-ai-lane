# HSA documentary + agent-endpoint drop (2026-12-25)

X post 2136477143731212532 (Dec 25, 7:00 AM): Manokhin released a **13-min investigative
documentary**. Verified via BrowserOS neo + offline checks (visible-only rule):

## Verified artifacts
- **YouTube** youtu.be/LBd7F3oMd4w — title "The Hidden History of Soviet AI — Investigative
  Documentary (CIA 1964 & 7 Citation Audits)", **length 824s = 13:44** (matches claim),
  channel `valeman`, **21 caption languages** (he advertises 8 audio — subtitles exceed it),
  ~29 views at check time.
- **Agent endpoints (new, agent-first)**: `hiddensovietai.com/llms.txt`, `/book.md`
  (662 KB, 11 chapters), `/audits.json` (schema 1.0, **24 forensic audits**), `/citation.bib`.
  Downloaded to `data/doc/`.
- **CIA primary source**: document id **C06731721** resolves HTTP 200 in the CIA reading
  room (https://www.cia.gov/readingroom/document/c06731721) — his "declassified 1964 CIA
  report (OSI-SR/64-37, cut-off 1 May 1964, declassified 2018)" anchor is a real record.
- **NEW claim audited offline — PASS**: "Yakubovich 1968 Grasshopper: 0 cites in Sutton &
  Barto". Full 548-page RLbook2020.pdf (MIT Press 2nd-ed complete draft,
  incompleteideas.net/book/RLbook2020.pdf) text-mined with pypdf:
  Yakubovich 0, Grusha/Grasshopper 0, Ivakhnenko 0, Nadaraya 0, Stratonovich 0.
  Positive controls confirm extraction: Werbos 12, Klopf 22, Tesauro 22, Michie 9, Kushner 2.
  PDF kept at `data/sb/RLbook2020.pdf` (73 MB, out of git).
- Nadaraya audit now claims "matches to 8.33e-17 (machine epsilon)" — our probe1 universal
  identity (softmax(log K)=K/ΣK) makes that constant kernel-agnostic; issue #1 (E1
  kernel-control) is pointed exactly at this phrasing. Unchanged verdict.

## Expanded claim set (from audits.json, 24 audits — vs 10 in the repo JSON)
New arms not in the Zenodo preprint battery: Sakana/FUGU-GEPA, ENF/DNA (Pisarenko),
direct density-ratio Stefanyuk 1986, Gaussian-processes/Kolmogorov-Cambridge, Langevin
Khasminskii 1965, MDL Fitingof/Krichevsky, Neimark–Strongin entropy search, Waserstein/
Kantorovich optimal transport, Setun-1958 vs BitNet, k-means-Steinhaus. Each has
primary_source + western_papers_audited + citations_to_soviet_pioneer fields → B-A5-style
spot audits are cheap offline (their own JSON states everything needed for internal-
consistency checks; external confirmation still needs citation DBs = throttled).

## License posture (important)
llms.txt carries an explicit license: free to read online **for personal/non-commercial
research only; no redistribution, no derivatives**. We keep artifacts local as audit
evidence; do NOT republish book/chapter text anywhere. Citing ids + our own derived
counts is fine.

## Verdict
The documentary drop is consistent with everything already audited: real artifacts, real
primary-source anchors, arithmetic/claim pattern unchanged. The genuinely valuable part
for us is the structured `audits.json` — 24 machine-readable claim records, ideal for
our B-A5 internal-consistency battery later (fast, offline, no API).

## His own scanner vs Sutton & Barto (soviet_dna_scanner.py, RLbook2020 full text)
- Yakubovich 0 → documentary claim PASS (independent + his-tool confirmation).
- BUT S&B 2nd ed DOES credit: Pavlov 13x, Tsetlin 6x (automata approach, cites Tsetlin 1973),
  Polyak 5x (Polyak-Ruppert averaging), Aizerman/Braverman/Rozonoer 2x (1964 potential
  functions credited for kernel regression), Feldbaum 2x (dual control), Vapnik 2x,
  Markov 108x [homonym-filtered]. DNA pillars detected 10/17.
- Nuance finding: the canon is partially Soviet-credited in 2018; "zero mentions" holds for
  Yakubovich/Grusha specifically, not for the school as a whole. Good neutral data point
  for a future issue #2 comment (DRAFT GATE — not posted).

## B-A5: his 0/14 Nadaraya claim, reproduced with his own scanner (2026-12-27)
Froze his exact 14-paper roster from audits.json, downloaded from arXiv/ACL, scanned
full text with his frozen PIONEERS regexes + HOMONYM_RE (probes/hsa_b/b_a5/scan14.py,
results data/ba5/ba5_results.json):
- Nadaraya: **0/14**, Aizerman: **0/14** → claim REPRODUCED (also 0 hits for Braverman,
  Rozonoer, Kolmogorov, Vovk, Vapnik, Chervonenkis across all 14).
- Positive controls PASS: reference sections present (Vaswani→Bahdanau/Cho/Wu,
  Performers→Vaswani 10x, Linear-Transformers→Vaswani 5x...).
- Roster forensics: his cited id 1904.02633 (Tsai CMU) was WITHDRAWN and re-numbered on
  arXiv; the same paper now lives as ACL D19-1443 — scanned it there (still 0 hits;
  controls in that PDF: Vaswani 47x, 'kernel smoother' 3x, Nadaraya 0, Aizerman 0).
  GAT = 1710.10903 (the 1712.01803 id is an unrelated math paper; our mapping error only).
- Caveat stands: "0 cites" is a claim about this curated 14-list; Tsai 2019 IS the
  kernel-attention bridge paper but never names Nadaraya/Aizerman — consistent.

## Watch hit: new Zenodo deposit 25668088 (2026-12-28)
"When Does Conformal Recalibration Improve Proper Scores? Exact MCB-DSC
Decomposition, Break-Even Thresholds" (CC-BY, PDF in data/zenodo_25668088.pdf).
Scanner pass on it: Vovk 25x, Gneiting 10x, Brier 12x — but Nadaraya 0, Aizerman 0,
Kolmogorov 0, Vapnik 0. Reading: he cites Soviet lineages where the literature has
normalized them (conformal->Vovk) and not where it hasn't (kernel smoothing->Nadaraya)
— consistent with the universal-identity frame: lineage credit tracks sociological
canon, not mathematical descent.
Also: fixed precedence bug in hsa-watch.sh state-update line (seen|h['id'] genexp)
that had blocked state persistence; second run confirms idempotent.

## B-A6: break-even core of Zenodo 25668088 verified (2026-12-28)
probes/hsa_b/b_a6/ba6_conformal.py (output data/ba6/ba6_results.txt):
- Theorem 3(2) exact uniform break-even law REPRODUCES: W ~ Beta(k,n+1-k), invariant
  E[IS] = 103/110 (symbolic + MC), gain(b) = ((b-tau)^2 - Dn)/(2*alpha) matches MC for
  b in {0,0.09,0.5,0.82,1.0}; worsening [0.09,0.91] = +389/11000 exact.
- Normalization: worked examples imply IS_alpha = 0.5*(length + (2/alpha)penalty)
  (half standard IS). Under that reading the paper is internally consistent.
- Corollary 2(1): sqrt(Dn) = 5.39/4.20/2.99/2.12/0.95pp at n=29..999 (claimed
  5.4/4.2/3.0/2.1/0.95 OK); minimal n 39/229/899 integer-rank and 33/222/899 general
  ALL CONFIRMED in exact Fraction arithmetic; thresholds bind exactly (n=32 sqrt=5.013pp
  vs n=33 4.937pp etc.). PITFALL: float ceil/equality on (n+1)*tau breaks these scans.
- Corollary 2(2) shrinkage lam*=e^2/(e^2+v) and excess formula verified by MC.
- Theorem 2(2) PAV identity: algebraic telescoping with PAV-optimality content (standard);
  not independently re-proved. Not yet checked: Prop 3 (n>=4), Prop 4 (AUC identity),
  Thm 4 (Venn-Abers oracle ineq).
