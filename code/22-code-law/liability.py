"""Paper 22, Code, Law and Jurisdiction: where liability has landed, coded case by case.
Each case is coded (by the author, from the sources cited in the paper) on five factors:
  U  the defendant could change the code at issue (upgrade key, admin, governance control)
  O  the defendant operated an off-chain service (website, interface, relayer, coordinator server)
  F  the defendant took fees or profit from the service
  K  knowledge of specific illicit use was alleged with evidence (or, for civil cases, of the harm)
  G  the case relied on the defendant's role in the protocol's governance (votes, governance tokens, DAO membership);
     owning or founding the company that runs a service is not counted here
Outcome: 1 liability found or admitted; 0.5 partial, pending or plausible at the pleading stage; 0 rejected or no action.
The codes are judgements and are printed so a reader can dispute them. Run: python3 liability.py > output.txt"""
cases = [
 # name, jurisdiction/regime, date, U, O, F, K, G, outcome, note
 ("Van Loon v. Treasury", "US sanctions (5th Cir.)", "2024-11-26", 0, 0, 0, 0, 0, 0.0, "immutable contracts are not property; delisted 2025-03-21"),
 ("US v. Storm", "US criminal (SDNY)", "2025-08", 0, 1, 1, 1, 1, 0.5, "convicted on unlicensed money transmitting conspiracy; jury hung on laundering and sanctions; retrial Apr 2027"),
 ("Netherlands v. Pertsev", "Dutch criminal", "2024-05-14", 0, 1, 1, 1, 1, 1.0, "64 months for facilitating laundering; on appeal"),
 ("US v. Rodriguez and Hill (Samourai)", "US criminal (SDNY)", "2025-11", 1, 1, 1, 1, 0, 1.0, "5 and 4 years; ran wallet and mixing coordinator"),
 ("CFTC v. Ooki DAO", "US commodities (N.D. Cal.)", "2023-06-08", 1, 1, 1, 0, 1, 1.0, "default judgment; DAO is a 'person'; $643,542"),
 ("Samuels v. Lido DAO", "US civil (N.D. Cal.)", "2024-11-18", 1, 0, 1, 0, 1, 0.5, "investors who govern plausibly general partners; motion to dismiss denied"),
 ("Tulip Trading v. Van der Laan", "English civil (CA)", "2023-02-03", 1, 0, 0, 0, 0, 0.0, "arguable fiduciary duty (CA 2023); claim discontinued April 2024"),
 ("Risley v. Uniswap Labs", "US civil (2d Cir.; SDNY)", "2026-03-02", 0, 1, 1, 0, 0, 0.0, "no liability for third-party scam tokens; 'defies logic'"),
 ("SEC inquiry into Uniswap Labs", "US securities", "2025-02-25", 0, 1, 1, 0, 0, 0.0, "closed without action after a 2024 Wells notice"),
]
print("=" * 78)
print("1. CODED CASES")
print(f"   {'case':<38}{'U O F K G':<11}{'outcome':<8} regime")
for c in cases:
    print(f"   {c[0]:<38}{' '.join(str(v) for v in c[3:8]):<11}{c[8]:<8} {c[1]}, {c[2]}\n      {c[9]}")

print("=" * 78)
print("2. CANDIDATE RULES: which combination of factors separates outcomes?")
rules = {
 "code alone (U)":                lambda u,o,f,k,g: u,
 "service (O)":                    lambda u,o,f,k,g: o,
 "service and profit (O and F)":   lambda u,o,f,k,g: o and f,
 "O and F and K":                  lambda u,o,f,k,g: o and f and k,
 "F and (K or G)":                 lambda u,o,f,k,g: f and (k or g),
 "(O or U) and F and (K or G)":    lambda u,o,f,k,g: (o or u) and f and (k or g),
}
for name, r in rules.items():
    agree = 0; wrong = []
    for c in cases:
        pred = 1 if r(*c[3:8]) else 0
        out = c[8]
        ok = (pred == 1 and out > 0) or (pred == 0 and out < 1)   # a 0.5 outcome is consistent with either
        strict = (pred == 1 and out == 1) or (pred == 0 and out == 0)
        agree += ok
        if not ok: wrong.append(c[0])
    n_strict = sum(1 for c in cases if (1 if r(*c[3:8]) else 0) == c[8])
    print(f"   {name:<32} consistent with {agree}/{len(cases)} (exact on {n_strict} of the {sum(1 for c in cases if c[8] in (0,1))} settled); misfits: {', '.join(wrong) or 'none'}")

print("=" * 78)
print("3. LIABILITY MAP BY ACTOR (from the coded cases and the rules in force, December 2026)")
actors = [
 ("Author of immutable code, no service", "low: Van Loon; Risley; DOJ memo (no charges for end users' acts without willfulness); MiCA recital 22"),
 ("Operator of interface or relayer, with fees", "medium: Storm (money transmitting conspiracy), Pertsev; low where no knowledge (Risley, SEC closure)"),
 ("Operator with evidence of knowing illicit use", "high: Samourai (pleaded), Pertsev; criminal in US and EU"),
 ("Holder of upgrade or admin keys", "medium: control makes code 'property' (Van Loon, by contrast), arguable fiduciary duties (Tulip)"),
 ("Governance voter with large stake", "medium: partnership liability plausible (Lido); DAO itself a 'person' (Ooki); wrappers (DUNA) aim to cap it"),
 ("Validator or block producer", "low so far: no case found; sanctions compliance is voluntary practice (paper 10)"),
 ("User of a mixer or protocol", "regime-dependent: EU AMLR bars providers from anonymous accounts and privacy coins from 2027; users of sanctioned services risk sanctions"),
]
for a, b in actors: print(f"   {a:<46}\n      {b}")
print("=" * 78)
print("4. HOW UNIQUE IS THE FIT? All rules of the forms A, A and B, A and B and C, and A and (B or C)")
print("   over the five factors, tested against the nine cases (a 0.5 outcome is consistent with either prediction).")
import itertools
names = "UOFKG"
def consistent(fn):
    for c in cases:
        p = 1 if fn(dict(zip(names, c[3:8]))) else 0
        if (p == 1 and c[8] == 0) or (p == 0 and c[8] == 1): return False
    return True
fits = []
for a in names:
    if consistent(lambda d, a=a: d[a]): fits.append(a)
for a, b in itertools.combinations(names, 2):
    if consistent(lambda d, a=a, b=b: d[a] and d[b]): fits.append(f"{a}&{b}")
for a, b, c in itertools.combinations(names, 3):
    if consistent(lambda d, a=a, b=b, c=c: d[a] and d[b] and d[c]): fits.append(f"{a}&{b}&{c}")
for a in names:
    for b, c in itertools.combinations([x for x in names if x != a], 2):
        if consistent(lambda d, a=a, b=b, c=c: d[a] and (d[b] or d[c])): fits.append(f"{a}&({b}|{c})")
tested = 5 + 10 + 10 + 5 * 6
print(f"   {len(fits)} of {tested} simple rules fit all nine cases: {', '.join(fits)}")
print("   With nine hand-coded cases, several rules fit; the cases are consistent with the rule that profit plus either")
print("   knowledge or a governance role is present wherever liability was found, but they cannot single it out.")
print("   Every fitting rule pairs a service or profit (O or F) with control, knowledge or governance (U, K or G);")
print("   no single factor fits, and in particular the ability to change code (U) alone does not.")
print("=" * 78)
print("5. SENSITIVITY: the same enumeration under contestable recodings")
recodes = [
 ("Samourai G = 1 (founders as owners)", {"US v. Rodriguez and Hill (Samourai)": {"G": 1}}),
 ("Pertsev U = 1 (design choices, ~30% of votes)", {"Netherlands v. Pertsev": {"U": 1}}),
 ("Storm U = 1 (same reasoning)", {"US v. Storm": {"U": 1}}),
 ("Uniswap G = 1 (team's UNI, both Uniswap cases)", {"Risley v. Uniswap Labs": {"G": 1}, "SEC inquiry into Uniswap Labs": {"G": 1}}),
 ("Risley F = 0 (fee postdates the trades)", {"Risley v. Uniswap Labs": {"F": 1 - 1}}),
]
base = [list(c) for c in cases]
idx = {n: i for i, n in enumerate(names)}
def enumerate_fits(cs):
    def cons(fn):
        for c in cs:
            p = 1 if fn(dict(zip(names, c[3:8]))) else 0
            if (p == 1 and c[8] == 0) or (p == 0 and c[8] == 1): return False
        return True
    f = [a for a in names if cons(lambda d, a=a: d[a])]
    f += [f"{a}&{b}" for a, b in itertools.combinations(names, 2) if cons(lambda d, a=a, b=b: d[a] and d[b])]
    f += [f"{a}&{b}&{c}" for a, b, c in itertools.combinations(names, 3) if cons(lambda d, a=a, b=b, c=c: d[a] and d[b] and d[c])]
    for a in names:
        for b, c in itertools.combinations([x for x in names if x != a], 2):
            if cons(lambda d, a=a, b=b, c=c: d[a] and (d[b] or d[c])): f.append(f"{a}&({b}|{c})")
    return f
for label, ch in recodes:
    cs = [list(c) for c in base]
    for c in cs:
        for k, v in ch.get(c[0], {}).items(): c[3 + idx[k]] = v
    f = enumerate_fits(cs)
    singles = [x for x in f if len(x) == 1]
    print(f"   {label:<48} {len(f):2d} rules fit; single-factor fits: {', '.join(singles) or 'none'}")
    print(f"      {', '.join(f)}")
print("   Rules that fit under the paper's codes and under every recoding above: O&(U|K) and F&(U|K):")
print("   a service or profit, together with control of the code or knowledge of illicit use.")
