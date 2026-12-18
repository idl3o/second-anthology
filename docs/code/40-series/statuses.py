"""Tally claim statuses across the claim-status tables of papers 1-39,
and count errata bullets per paper. Reads only the series' own files."""
import re, glob, collections, os
base = os.path.dirname(os.path.abspath(__file__)) + "/../../"
cats = ["established","derived","measured","conjectured","judgement"]
def classify(st):
    s = st.lower()
    # first category word that appears decides; record mixed if more than one
    hits = [c for c in cats if c[:6] in s]
    alias = {"conjecture":"conjectured","proposed":"judgement","assumption":"conjectured",
             "illustrat":"measured","simulat":"measured","computed":"measured","model":"derived",
             "reported":"established","coded":"measured","observation":"derived","cited":"established","opinion":"judgement"}
    if not hits:
        for k,v in alias.items():
            if k in s: hits=[v]; break
    if not hits: return "other", False
    first = min(hits, key=lambda c: s.find(c[:6]) if c[:6] in s else 999)
    return first, len(set(hits))>1
tot = collections.Counter(); mixed = 0; rows_all = 0; per = {}; others=[]
for f in sorted(glob.glob(base+"papers/[0-3][0-9]-*.md")):
    n = int(os.path.basename(f)[:2])
    txt = open(f, encoding="utf-8").read()
    m = re.search(r"## Claim status summary(.*?)\n## ", txt, re.S)
    if not m: per[n]=None; continue
    c = collections.Counter()
    for line in m.group(1).splitlines():
        if not line.startswith("|") or "---" in line or line.lower().startswith("| claim"): continue
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(cells)<2: continue
        k, mx = classify(cells[-1]); c[k]+=1; mixed += mx; rows_all += 1
        if k=="other": others.append((n,cells[-1][:60]))
    per[n]=c; tot.update(c)
print("Claim rows parsed:", rows_all, " papers with tables:", sum(1 for v in per.values() if v))
for k in cats+["other"]:
    print(f"  {k:12s} {tot[k]:4d}  {100*tot[k]/rows_all:5.1f}%")
print("  rows naming more than one status (classified by first):", mixed)
print("Unclassified examples:", others[:8])
# per part
parts = {"I":range(1,5),"II":range(5,10),"III":range(10,15),"IV":range(15,21),"V":range(21,30),"VI":range(30,40)}
print("\nBy part (share of rows):")
for p,r in parts.items():
    c = collections.Counter()
    for n in r:
        if per.get(n): c.update(per[n])
    t = sum(c.values())
    print(f"  Part {p:3s} rows {t:3d}  " + "  ".join(f"{k[:4]} {100*c[k]/t:4.0f}%" for k in cats))
# errata entries: two formats (dated bullets "Paper N v0.2", and "## Paper N" sections)
er = open(base+"errata.md", encoding="utf-8").read()
ent = {}
for m in re.finditer(r"\*\*\d+ Dec 2026, Paper (\d+) v0\.2\.\*\*(.*?)(?=\n- \*\*|\n## |\Z)", er, re.S):
    ent[int(m.group(1))] = ent.get(int(m.group(1)),"") + m.group(2)
for m in re.finditer(r"\n## Paper (\d+),(.*?)(?=\n## |\Z)", er, re.S):
    ent[int(m.group(1))] = ent.get(int(m.group(1)),"") + m.group(2)
print("\nErrata: papers with an entry", len(ent), "of 39; missing:", [n for n in range(1,40) if n not in ent])
kw = {"stale or superseded fact":r"stale|superseded|updated|went live|had been paused|missed|since \d|now ",
      "measure mixed (gross/net, cumulative/annual, nominal)":r"gross|net of|cumulative|annual|nominal|budget",
      "attribution or quotation":r"attribut|quot|paraphras|said",
      "overstated or unscoped claim":r"overstat|scope|scoped|narrowed|softened|conditional|limited to|restated|only when",
      "model or formula corrected":r"proposition \d|threshold|formula|bound|simulat|calibrat"}
print("Share of papers whose errata entry contains each family (keyword match, rough):")
for k,r in kw.items():
    hit=[n for n,t in ent.items() if re.search(r,t,re.I)]
    print(f"  {k:52s} {len(hit):2d} of {len(ent)}")
