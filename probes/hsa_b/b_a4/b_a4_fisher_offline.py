# B-A4 offline: recompute paper's Fisher from frozen roster + roster-sensitivity battery
# (matched-external-control arm stays PREREG-blocked on OpenAlex cooldown; this quantifies
#  the author's own disclosed comparator sensitivity on HIS data.)
import json, pathlib, math
B = pathlib.Path(r"C:\Users\akbon\research\hidden-soviet-ai-lane\data\hiddensovietai\data")
d = json.load(open(B / "LeCun_Bengio_OpenAlex_Raw_Audit_2026-12-14.json", encoding="utf-8"))
COMPARATORS = set(d["comparators"])

# union cited set: name cited by LeCun OR Bengio (citing_works_count>=1)
names = set()
cited = set()
for who in ("lecun", "bengio"):
    for n, h in d[who]["pioneer_hits"].items():
        names.add(n)
        if h["citing_works_count"] >= 1:
            cited.add(n)
N, K = len(names), len(cited)
kC = len(COMPARATORS & cited)
def phy(N, K, k): return math.comb(K, k) / math.comb(N, k)
p_all4 = phy(N, K, len(COMPARATORS)) if kC == len(COMPARATORS) else None
print(f"roster N={N}  cited-by-LeCun-or-Bengio K={K}  comparators cited {kC}/{len(COMPARATORS)} = {sorted(COMPARATORS & cited)}")
print(f"paper claims p = C(17,4)/C(52,4) = 0.0087912")
print(f"recomputed from frozen data: C({K},{len(COMPARATORS)})/C({N},{len(COMPARATORS)}) = {p_all4:.7f}" if p_all4 else "not all comparators cited in this two-author cut — see below")
# per-author cuts
for who in ("lecun", "bengio"):
    c2 = {n for n, h in d[who]["pioneer_hits"].items() if h["citing_works_count"] >= 1}
    print(f"  {who}: K={len(c2)}, comparators cited={sorted(COMPARATORS & c2)}")
# leave-one-name-out sensitivity: drop each comparator from roster entirely (author's disclosed stress)
rows=[]
for drop in sorted(COMPARATORS):
    names2 = names - {drop}
    cited2 = cited - {drop}
    rest = [c for c in COMPARATORS if c != drop]
    k = len(rest)
    p = phy(len(names2), len(cited2), k)
    rows.append((drop, len(names2), len(cited2), p))
    print(f"drop {drop:12s}: N={len(names2)} K={len(cited2)} p=C({len(cited2)},{k})/C({len(names2)},{k}) = {p:.4f}")
out = {"N": N, "K": K, "comparators_cited": sorted(COMPARATORS & cited),
       "p_union": p_all4, "leave_one_out": rows}
pathlib.Path(__file__).with_name("b_a4_fisher_result.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
