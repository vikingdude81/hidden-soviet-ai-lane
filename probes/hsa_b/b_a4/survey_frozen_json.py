# B-A4 (offline): structure survey of Manokhin's frozen audit datasets
import json, pathlib
B = pathlib.Path(r"C:\Users\akbon\research\hidden-soviet-ai-lane\data\hiddensovietai\data")
for f in ("LeCun_Bengio_OpenAlex_Raw_Audit_2026-12-14.json",
          "godfathers_scientific_audit.json",
          "soviet_share_40_pillars.json",
          "declassified_us_intel_dossiers_2026.json"):
    d = json.load(open(B / f, encoding="utf-8"))
    print("===", f, type(d).__name__, len(d))
    if isinstance(d, dict):
        for k in list(d)[:10]:
            v = d[k]
            print("  key:", k, "->", (str(v)[:250]))
    else:
        print("  first item:", json.dumps(d[0])[:400])
