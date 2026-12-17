"""Paper 39, The Ideas Behind Web3: coded synthesis with recoding sensitivity.

Each idea from a founding text is coded C (carried out, 1.0), P (partly, 0.5) or D (dropped, 0.0)
against evidence cited in the paper. 'Kind' records whether the idea can be achieved by code
alone ('code') or needs others' behaviour or institutions to change ('institution').
Borderline codes are flagged; the sensitivity test recodes every flagged idea one step up and down.
"""
import itertools
import numpy as np

ideas = [
 # id, idea, tradition, kind, code, borderline
 ("I1", "Payments without a financial intermediary", "Bitcoin", "code", "P", True),
 ("I2", "Anyone can verify validity", "Bitcoin", "code", "C", False),
 ("I3", "Fixed, rule-bound supply", "Bitcoin", "code", "C", False),
 ("I4", "Programmable contracts", "Cypherpunk/Szabo", "code", "C", False),
 ("I5", "Open, permissionless participation", "Web3", "code", "C", True),
 ("I6", "Censorship-resistant inclusion", "Cypherpunk", "code", "P", True),
 ("I7", "Privacy by default", "Cypherpunk", "code", "D", True),
 ("I8", "Many independent operators", "Bitcoin/Web3", "institution", "P", True),
 ("I9", "Credibly neutral rules", "Ethereum", "institution", "P", True),
 ("I10", "Users own data and identity", "Web3/DeSoc", "institution", "P", True),
 ("I11", "Democratic member control", "Cooperative", "institution", "D", True),
 ("I12", "Commons governed by users", "Commons", "institution", "P", True),
 ("I13", "Anonymous commerce beyond taxation", "Crypto-anarchy", "institution", "D", True),
 ("I14", "Escape from state jurisdiction", "Cyber-libertarian", "institution", "D", True),
]
val = {"C": 1.0, "P": 0.5, "D": 0.0}
order = ["D", "P", "C"]
def score(codes, kind=None):
    xs = [val[c] for (i, n, t, k, _, b), c in zip(ideas, codes) if kind is None or k == kind]
    return np.mean(xs), len(xs)
base = [x[4] for x in ideas]
for kind in [None, "code", "institution"]:
    m, n = score(base, kind)
    print(f"{('all' if kind is None else kind):12s} n={n:2d}: mean realisation {m:.2f}")
counts = {k: {c: sum(1 for x in ideas if x[3] == k and x[4] == c) for c in "CPD"} for k in ["code", "institution"]}
print("counts:", counts)
# sensitivity: each borderline idea may move one step up or down (or stay)
flag = [j for j, x in enumerate(ideas) if x[5]]
gaps = []; outcomes = set()
for moves in itertools.product([-1, 0, 1], repeat=len(flag)):
    codes = list(base)
    for j, mv in zip(flag, moves):
        idx = min(2, max(0, order.index(codes[j]) + mv))
        codes[j] = order[idx]
    g = score(codes, "code")[0] - score(codes, "institution")[0]
    gaps.append(g); outcomes.add((tuple(codes), g))
gaps = np.array(gaps)
og = np.array([g for _, g in outcomes])
print(f"negative gaps: {(gaps<0).sum()}; zero gaps: {(np.abs(gaps)<1e-12).sum()}; distinct outcomes {len(og)}, share with gap > 0: {(og>0).mean():.3f}")
print(f"borderline ideas: {len(flag)}; recodings tested: {len(gaps)}")
print(f"gap (code minus institution): base {score(base,'code')[0]-score(base,'institution')[0]:.2f}; min {gaps.min():.2f}; 5th pct {np.percentile(gaps,5):.2f}; median {np.median(gaps):.2f}; share of recodings with gap > 0: {(gaps>0).mean():.3f}")
# adversarial: move all code-kind borderlines down and institution-kind borderlines up
codes = list(base)
for j in flag:
    k = ideas[j][3]
    idx = order.index(codes[j]) + (-1 if k == "code" else 1)
    codes[j] = order[min(2, max(0, idx))]
print(f"adversarial recoding gap: {score(codes,'code')[0]-score(codes,'institution')[0]:.2f}  (code {score(codes,'code')[0]:.2f}, institution {score(codes,'institution')[0]:.2f})")

# gap among borderline ideas only (base codes)
bl = [x for x in ideas if x[5]]
for k in ["code", "institution"]:
    xs = [val[x[4]] for x in bl if x[3] == k]
    print(f"borderline-only {k}: n={len(xs)} mean {np.mean(xs):.2f}")
# alternative classification: 'mass of users' counted as outsiders -> I1, I7 become institution-kind
alt = [(i,n,t,("institution" if i in ("I1","I7") else k),c,b) for (i,n,t,k,c,b) in ideas]
cm = np.mean([val[x[4]] for x in alt if x[3]=="code"]); im = np.mean([val[x[4]] for x in alt if x[3]=="institution"])
print(f"alternative kind (users as outsiders): code {cm:.2f}, institution {im:.2f}, gap {cm-im:.2f}")
# alternative coding: escape from jurisdiction and anonymous commerce coded 'partly' (achieved by lawbreakers)
alt2 = [(i,n,t,k,("P" if i in ("I13","I14") else c),b) for (i,n,t,k,c,b) in ideas]
cm = np.mean([val[x[4]] for x in alt2 if x[3]=="code"]); im = np.mean([val[x[4]] for x in alt2 if x[3]=="institution"])
print(f"I13, I14 coded partly: code {cm:.2f}, institution {im:.2f}, gap {cm-im:.2f}")
