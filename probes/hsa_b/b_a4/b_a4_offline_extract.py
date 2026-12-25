# B-A4 result (offline part): pioneer citation counts present in Manokhin's frozen audit
# + FINDING: published JSON lacks the 52-name roster (12 pioneers only, LeCun/Bengio only,
#   no comparator hit-counts, no Hinton) -> the paper's Fisher test is NOT fully reproducible
#   from the released replication data. Full matched-control arm requires OpenAlex (throttled).
import json, pathlib
B = pathlib.Path(r"C:\Users\akbon\research\hidden-soviet-ai-lane\data\hiddensovietai\data")
d = json.load(open(B / "LeCun_Bengio_OpenAlex_Raw_Audit_2026-12-14.json", encoding="utf-8"))
rows = []
for who in ("lecun", "bengio"):
    for name, h in d[who]["pioneer_hits"].items():
        rows.append((who, name, h["citing_works_count"], h["unique_refs_matched"]))
rows.sort(key=lambda r: (r[0], -r[2]))
for r in rows: print(f"{r[0]:7s} {r[1]:14s} citing_works={r[2]:4d} uniq_refs={r[3]:4d}")
# descriptive: how many of the 12 have >=1 citing work
for who in ("lecun","bengio"):
    hits = [n for n,h in d[who]["pioneer_hits"].items() if h["citing_works_count"]>=1]
    print(who, "pioneers with >=1 citing work:", len(hits), "/", 12, "|", sorted(hits))
