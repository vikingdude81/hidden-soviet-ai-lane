# B-A4 step 2: drill into lecun/bengio audit structure
import json, pathlib
B = pathlib.Path(r"C:\Users\akbon\research\hidden-soviet-ai-lane\data\hiddensovietai\data")
d = json.load(open(B / "LeCun_Bengio_OpenAlex_Raw_Audit_2026-12-14.json", encoding="utf-8"))
for who in ("lecun", "bengio"):
    a = d[who]
    print("===", who, "keys:", list(a.keys()))
    for k, v in a.items():
        if isinstance(v, list) and v:
            print("  list", k, "len", len(v), "first:", json.dumps(v[0])[:300])
        elif isinstance(v, dict):
            print("  dict", k, "keys:", list(v)[:12])
            fk = next(iter(v))
            print("     sample:", fk, "->", json.dumps(v[fk])[:300])
