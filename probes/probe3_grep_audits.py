# probe3: verbatim grep reproduction of Audit II (Sutton-Barto) and Audit I (Vaswani) claims
# CAVEAT recorded: S&B file = Jan-1-2018 public draft (bookdraft2018jan1.pdf), NOT the 2020 printed PDF
# the paper audited. Counts may drift slightly between editions; direction is what we test.
import pypdf, re, pathlib, json
D = pathlib.Path(r"C:\Users\akbon\research\hidden-soviet-ai-lane\data")

def text_of(name):
    r = pypdf.PdfReader(str(D/name))
    return "\n".join((p.extract_text() or "") for p in r.pages)

sb = text_of("sutton_barto_2018.pdf")
va = text_of("vaswani_2017.pdf")

soviet_rl = ["Anokhin","Pontryagin","Stratonovich","Varshavsky","Vorontsova","Tsypkin","Yakubovich","Krasovsky","Sragovich","Dynkin","Yushkevich"]
fair = ["Pavlov","Tsetlin","Feldbaum"]
out = {"sutton_barto_draft_2018jan1": {
    "chars": len(sb),
    "omitted_pillars_hits": {k: len(re.findall(k, sb)) for k in soviet_rl},
    "fair_credit_hits": {k: len(re.findall(k, sb)) for k in fair},
    "momentum_p306_note": "see doc",
}}
out["vaswani_2017"] = {"chars": len(va),
    "hits": {k: len(re.findall(k, va)) for k in ["Nadaraya","Aizerman","Watson","kernel regression","Kernel Regression"]}}
print(json.dumps(out, indent=1))
(D/"probe3_grep_result.json").write_text(json.dumps(out,indent=1), encoding="utf-8")
