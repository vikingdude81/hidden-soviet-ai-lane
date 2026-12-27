# B-A5: reproduce "0/14 attention papers cite Nadaraya/Aizerman" using his own frozen patterns
import re, sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "data" / "hiddensovietai" / "scripts"))
from soviet_dna_scanner import PIONEERS, HOMONYM_RE
from pypdf import PdfReader

ROSTER = {
    "1308.0850": "Graves 2013 Generating Sequences with RNNs",
    "1409.0473": "Bahdanau-Bengio 2014 Neural MT alignment",
    "1411.4555": "Vinyals 2015 Show and Tell",
    "1503.08895": "Sukhbaatar 2015 End-to-end Memory Networks",
    "1508.04025": "Luong 2015 Effective Attention NMT",
    "1703.05175": "Snell 2017 Prototypical Networks",
    "1706.03762": "Vaswani 2017 Attention Is All You Need",
    "1711.07971": "Wang-Gupta 2017 Non-local Neural Networks",
    "1710.10903": "Velickovic 2017 GAT (Graph Attention Networks)",
    "1810.00825": "Ramsauer 2018 Set Transformer",
    "1901.05761": "Kim 2019 Attentive Neural Processes",
    "tsai-emnlp": "Tsai 2019 Transformer Dissection (EMNLP; ACL D19-1443)",
    "2006.16236": "Katharopoulos 2020 Linear Transformers",
    "2009.14794": "Choromanski 2020 Performers",
}
TARGETS = ["Nadaraya", "Aizerman", "Braverman", "Rozonoer", "Kolmogorov", "Vovk", "Vapnik", "Chervonenkis"]

out = {}
here = Path(__file__).resolve().parents[3] / "data" / "ba5"
for aid, name in ROSTER.items():
    pdf = here / f"{aid}.pdf"
    text = "\n".join((p.extract_text() or "") for p in PdfReader(str(pdf)).pages)
    hits = {}
    for label, pat in PIONEERS:
        if label not in TARGETS:
            continue
        ms = list(re.finditer(pat, text, re.I))
        clean = [m for m in ms if not HOMONYM_RE.search(text[max(0, m.start()-60):m.end()+60])]
        if ms:
            hits[label] = {"raw": len(ms), "clean": len(clean),
                           "ctx": [text[max(0, m.start()-70):m.end()+70].replace("\n", " ") for m in clean[:3]]}
    out[aid] = {"name": name, "chars": len(text), "hits": hits}

nNad = sum(1 for v in out.values() if "Nadaraya" in v["hits"])
nAzi = sum(1 for v in out.values() if "Aizerman" in v["hits"])
print(f"papers_scanned={len(out)}  papers_with_Nadaraya={nNad}  papers_with_Aizerman={nAzi}")
for aid, v in out.items():
    print(aid, v["name"], "chars:", v["chars"], "hits:", {k: v2["clean"] for k, v2 in v["hits"].items()} or "NONE")
with open(here / "ba5_results.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
print("saved ba5_results.json")
