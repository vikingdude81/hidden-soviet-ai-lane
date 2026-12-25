# probe2: independent OpenAlex reproduction of the load-bearing citation-absence counts
import json, urllib.request, urllib.parse, sys, time

def get(url):
    for attempt in range(5):
        try:
            sep = "&" if "?" in url else "?"
            req = urllib.request.Request(url + sep + "mailto=vikingdude81@users.noreply.github.com",
                                         headers={"User-Agent":"audit-lane research"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 4:
                time.sleep(8 * (attempt + 1)); continue
            raise

def search_work(title, year):
    q = urllib.parse.quote(title)
    j = get(f"https://api.openalex.org/works?search={q}&filter=publication_year:{year}&per-page=3")
    return j["results"][0] if j["results"] else None

out = {}

# 1. Kalman 1960 reference list (claim: 0 Kolmogorov, 0 Stratonovich; Wiener cited)
w = search_work("A New Approach to Linear Filtering and Prediction Problems", 1960)
refs = w.get("referenced_works", [])
out["kalman1960"] = {"id": w["id"], "n_refs": len(refs), "ref_ids": refs}
if refs:
    j = get("https://api.openalex.org/works?filter=openalex_id:" + "|".join(r.rsplit("/",1)[-1] for r in refs) + "&per-page=50")
    titles = [(x["display_name"][:80], x.get("authorships",[{}])[0].get("author",{}).get("display_name","")) for x in j["results"]]
    out["kalman1960"]["refs"] = titles

# 2. Vaswani 2017 (claim: 0/14 papers cite Nadaraya/Aizerman; check Vaswani's own refs)
w2 = search_work("Attention Is All You Need", 2017)
refs2 = w2.get("referenced_works", [])
out["vaswani2017"] = {"n_refs": len(refs2)}
j2 = get("https://api.openalex.org/works?filter=openalex_id:" + "|".join(r.rsplit("/",1)[-1] for r in refs2[:100]) + "&per-page=100")
bad = [x["display_name"] for x in j2["results"] if any(k in (x["display_name"] or "") for k in ("Nadaraya","Aizerman","Watson 1964","kernel regression"))]
out["vaswani2017"]["nadaraya_aizerman_refs"] = bad

# 3. Watkins & Dayan 1992 Q-learning refs
w3 = search_work("Q-learning", 1992)
out["watkins_dayan_1992"] = {"id": w3["id"], "n_refs": len(w3.get("referenced_works", []))}

# 4. Vapnik vs Chervonenkis career citation totals (claim: 233,675 vs 6,176)
for name, exp in (("Vapnik",233675),("Chervonenkis",6176)):
    j = get(f"https://api.openalex.org/authors?search=Vladimir%20{name}&per-page=5")
    a = max(j["results"], key=lambda a: a["works_count"]) if j["results"] else None
    if a:
        out[name] = {"id": a["id"], "works": a["works_count"], "cited_by": a["cited_by_count"], "claimed": exp, "ratio_note": True}

print(json.dumps(out, indent=1)[:6000])
