# probe2b: Semantic Scholar reproduction of citation-absence claims (OpenAlex 429s from this IP)
import json, urllib.request, urllib.parse, time

def get(url):
    for a in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"audit-lane research"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if a < 4: time.sleep(10*(a+1)); continue
            raise

def s2search(t, y):
    q = urllib.parse.quote(t)
    j = get(f"https://api.semanticscholar.org/graph/v1/paper/search?query={q}&year={y}&fields=title,year,citationCount,externalIds&limit=3")
    return j["data"][0] if j.get("data") else None

out = {}
for key, title, year in [
    ("kalman1960", "A New Approach to Linear Filtering and Prediction Problems", 1960),
    ("vaswani2017", "Attention Is All You Need", 2017),
    ("watkins_dayan1992", "Q-learning", 1992),
]:
    p = s2search(title, year)
    if not p:
        out[key] = {"found": False}; continue
    time.sleep(2)
    pid = p["paperId"]
    refs = get(f"https://api.semanticscholar.org/graph/v1/paper/{pid}/references?fields=title,year,externalIds&limit=200")
    names = [(r["citedPaper"].get("title") or "") for r in refs.get("data", [])]
    hits = [t for t in names if any(k in t for k in ("Nadaraya","Aizerman","Kolmogorov","Stratonovich","kernel regression","potential function"))]
    out[key] = {"title": p["title"], "year": p["year"], "n_refs": len(names), "soviet_kernel_hits": hits}
    time.sleep(2)

print(json.dumps(out, indent=1))
open(r"C:\Users\akbon\research\hidden-soviet-ai-lane\probes\probe2b_s2_result.json","w",encoding="utf-8").write(json.dumps(out,indent=1))
