"""Computations for 'What a Personhood Check Verifies' (companion paper S1).
Python 3 + NumPy, standard-library NormalDist; deterministic except S5 (seed 16). Output: output.txt.
S1 binding vs uniqueness: attacker cost against the designer's security parameter
S2 sale under secret revocation: buyer's value and the price a sale can carry
S3 re-verification against rental: the design window
S4 randomised draws with a burn penalty (paper 4's four schemes)
S5 humanity as detection: separation, base rate, honest exclusion, the TV bound
S6 field data: what deployed filters' flag rates imply
"""
import itertools, math, numpy as np
from statistics import NormalDist
N = NormalDist(); Phi = N.cdf; Phinv = N.inv_cdf
def line(t): print("=" * 78); print(t)

line("S1. BINDING SCALES WITH THE SECURITY PARAMETER; UNIQUENESS DOES NOT")
print("   Impersonating an existing key: ~2^lambda hash/group operations. A new identity: one enrolment.")
print("   lambda   ops to impersonate   cost of one more identity (scheme, fixed)")
for lam in (64, 80, 112, 128, 192, 256):
    print(f"   {lam:>6}   {2.0**lam:>16.2e}   unchanged: enrolment price, capped by rental R")

line("S2. SALE UNDER SECRET REVOCATION (MACI-style key change; reclaim by re-enrolment)")
print("   Identity worth V to whoever controls it at the moment of use. Seller can revoke secretly at cost k;")
print("   if the buyer cannot detect revocation, no reputation forms and the seller revokes whenever V > k.")
print("   Buyer's value = V * P(seller does not revoke). With a fraction h of sellers who never revoke (honest")
print("   vendors), and buyers unable to tell them apart, a sale can carry at most h*V.")
V = 100.0
print("   V = $100.   k (revocation cost)   h (non-revoking share)   max price a sale carries")
for k, h in ((0, 0.0), (0, 0.3), (0, 0.7), (50, 0.0), (150, 0.0)):
    keep = 1.0 if k >= V else h
    print(f"               ${k:>5.0f}                  {h:.1f}                     ${V*keep:6.1f}")
print("   Detectable revocation lets vendors build reputations, so h rises toward 1 in a repeated market;")
print("   undetectable revocation is what keeps h at the share of sellers who are honest by temperament.")

line("S3. RE-VERIFICATION AGAINST RENTAL: when does a design window exist?")
print("   f checks per period. Honest cost per check c_h (time, travel). A renter must pay the real person")
print("   c_h + pi per check (pi = premium for lending oneself). Identity worth v per period to the attacker.")
print("   Attack unprofitable iff f*(c_h+pi) > v. Honest burden acceptable iff f*c_h <= b (tolerance).")
print("   A window exists iff v/(c_h+pi) < b/c_h, i.e. pi > c_h*(v/b - 1). The ratio attacker/honest is")
print("   (c_h+pi)/c_h at every f: frequency rescales both, only the premium separates them.")
ch, b = 2.0, 6.0
print(f"   c_h = ${ch:.0f}, honest tolerance b = ${b:.0f}/period (illustrative)")
print("   v ($/period)   premium needed    f range that works (checks/period)")
for v in (5, 10, 30, 100):
    need = ch * (v / b - 1)
    for pi in (5.0, 20.0, 100.0):
        lo, hi = v / (ch + pi), b / ch
        ok = f"{lo:5.2f} < f <= {hi:4.1f}" if lo < hi else "none"
        print(f"   {v:>6.0f}         pi > ${max(need,0):6.1f}    pi=${pi:>5.0f}: {ok}")

line("S4. RANDOMISED DRAWS WITH A BURN PENALTY (paper 4 schemes; honest independent)")
sch = {"passport-ZK": (30.0, 0.55), "biometric": (60.0, 0.30), "graph/vouching": (10.0, 0.50), "stamps@10": (14.2, 0.44)}
c = np.array([v[0] for v in sch.values()]); p = np.array([v[1] for v in sch.values()]); K = len(c)
cs = np.sort(c)
def pass_k(k):
    t = 0.0
    for m in range(k, K + 1):
        for S in itertools.combinations(range(K), m):
            t += np.prod([p[i] if i in S else 1 - p[i] for i in range(K)])
    return t
print("   design                               attacker cost/identity   honest pass")
print(f"   any-of (1-of-4)                       ${cs[0]:8.1f}              {pass_k(1):6.1%}")
print(f"   static 2-of-4                         ${cs[:2].sum():8.1f}              {pass_k(2):6.1%}")
print(f"   all-of (4-of-4)                       ${cs.sum():8.1f}              {pass_k(4):6.1%}")
for j in (1, 2, 3):
    hon = np.mean([np.prod(p[list(S)]) for S in itertools.combinations(range(K), j)])
    free = cs[:j].sum()
    burn = min(cs[:m].sum() / (math.comb(m, j) / math.comb(K, j)) for m in range(j, K + 1))
    print(f"   draw {j} of 4, free retries              ${free:8.1f}              {pass_k(j):6.1%}  (honest holders of any {j} also redraw)")
    print(f"   draw {j} of 4, failure burns identity    ${burn:8.1f}              {hon:6.1%}")
print("   With a burn, the attacker either holds everything or pays for the identities it loses on bad draws.")
print("   With free retries the honest pass equals static j-of-4; the burn cuts it to the one-shot rate.")

line("S5. HUMANITY AS DETECTION: behaviour score, humans N(0,1), bots N(d,1)")
print("   TV(d) = 2*Phi(d/2) - 1; Sadasivan et al. bound: AUROC <= 1/2 + TV - TV^2/2 (any detector).")
print("   Gaussian AUROC = Phi(d/sqrt2). Threshold set to catch 90% of bots.")
print("     d     TV     AUROC  bound   honest flagged   precision @ bot share 1% / 10% / 50%")
for d in (4.0, 3.0, 2.0, 1.0, 0.5, 0.2):
    tv = 2 * Phi(d / 2) - 1; auc = Phi(d / math.sqrt(2)); bnd = 0.5 + tv - tv * tv / 2
    t = d + Phinv(0.10); fpr = 1 - Phi(t)
    prec = [0.9 * s / (0.9 * s + fpr * (1 - s)) for s in (0.01, 0.10, 0.50)]
    print(f"   {d:4.1f}  {tv:5.3f}  {auc:5.3f}  {bnd:5.3f}   {fpr:12.2%}      " + " / ".join(f"{x:5.1%}" for x in prec))
print("   As capability closes the gap (d -> 0), catching 90% of bots means flagging ~90% of humans.")
print("   Adaptive bot: d(s) = d0*exp(-s/s0) for spend s (assumed form). d0 = 3, s0 = $5.")
for s in (0, 5, 10, 20):
    d = 3 * math.exp(-s / 5); t = d + Phinv(0.10)
    print(f"     spend ${s:>3}: d = {d:4.2f}, humans flagged at 90% bot catch = {1-Phi(t):6.1%}")

line("S6. WHAT DEPLOYED FILTERS' FLAG RATES IMPLY")
f, inc = 0.358, 0.221
print(f"   Gitcoin GR14 (2022): flagged {f:.1%} of contributor accounts; estimated incidence {inc:.1%}.")
print(f"   Even if every Sybil was flagged, {f-inc:.1%} of all accounts were honest and flagged:")
print(f"   honest false-positive rate >= {(f-inc)/(1-inc):.1%}; precision <= {inc/f:.1%}.")
for i2 in (0.191, 0.251):
    print(f"   at incidence {i2:.1%} (95% CI end): honest FP >= {(f-i2)/(1-i2):.1%}; precision <= {i2/f:.1%}")
lin_f, lin_t = 516960, 1297203
print(f"   Linea (Jan 2025): {lin_f:,} of {lin_t:,} eligible addresses filtered = {lin_f/lin_t:.1%}. No incidence estimate published.")
print("   LayerZero (May 2024): ~2 million addresses initially flagged, final list 803,093: the flagged set moved by")
print(f"   a factor of {2e6/803093:.1f} with the criteria, before appeals. Precision cannot be computed without ground truth.")

line("S7. THE COST OF HIDING COORDINATION ACROSS N ACCOUNTS")
print("   Model: each of N accounts emits T standardised observations x_it = sqrt(rho)*f_t + sqrt(1-rho)*e_it,")
print("   f the operator's shared component. Detector: S = sample variance of (sum_i x_it)/sqrt(N) over t, minus 1.")
print("   E[S] = (N-1)*rho; under independence sd(S) ~ sqrt(2/T). Flag at z = 3 sd: undetected iff rho < 3*sqrt(2/T)/(N-1).")
rng7 = np.random.default_rng(16)
T = 200; z = 3.0
print(f"   T = {T}. Monte Carlo (400 groups per cell): share of groups flagged when rho = c*rho*(N), rho* = z*sqrt(2/T)/(N-1)")
null_sd = math.sqrt(2 / T)
print("      N     rho*      flagged at c=0.5   c=1.0   c=2.0")
for Nn in (10, 30, 100, 300):
    rs = z * null_sd / (Nn - 1); row = []
    for cmul in (0.5, 1.0, 2.0):
        rho = cmul * rs; hits = 0
        for _ in range(400):
            f = rng7.standard_normal(T); e = rng7.standard_normal((Nn, T))
            x = math.sqrt(rho) * f + math.sqrt(1 - rho) * e
            s = x.sum(0) / math.sqrt(Nn); S = s.var(ddof=1) - 1
            hits += S > z * null_sd
        row.append(hits / 400)
    print(f"   {Nn:>5}   {rs:8.5f}        {row[0]:6.1%}        {row[1]:6.1%}   {row[2]:6.1%}")
print("   Required residual correlation falls as 1/N (and as 1/sqrt(T)): the larger the group, the cleaner each account must be.")
print("   Operator's total cost N*c(rho*(N)) for per-account cost of reaching residual rho:")
forms = {"removable source, c = c0 (flat)": lambda r: 1.0,
         "c = c0*log(1/rho)": lambda r: math.log(1 / r),
         "c = c0*rho^-0.5": lambda r: r ** -0.5,
         "c = c0*rho^-1": lambda r: 1 / r}
Ns = (10, 30, 100, 300, 1000)
print("      form                              " + "  ".join(f"N={n:>5}" for n in Ns) + "   (cost per account, c0 = 1)")
for name, cf in forms.items():
    vals = [cf(z * null_sd / (n - 1)) for n in Ns]
    print(f"      {name:<34}" + "  ".join(f"{v:7.1f}" for v in vals))
rho_min = 0.002
print(f"   Floor: if a shared component cannot be pushed below rho_min = {rho_min} (same model, same payout address),")
print(f"   the largest undetected group is N* = 1 + z*sqrt(2/T)/rho_min = {1 + z*null_sd/rho_min:.0f} at T = {T};")
for T2 in (50, 200, 1000, 5000):
    print(f"      T = {T2:>5}: N* = {1 + z*math.sqrt(2/T2)/rho_min:6.0f}")
print("   Exponential growth in N would need c(rho) to grow like exp(1/rho); no correlation source examined has that form.")
