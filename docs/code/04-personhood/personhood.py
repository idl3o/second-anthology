"""Paper 4, One Person, One Key?: Sybil resistance and proof of personhood.
1 biometric deduplication at scale; 2 social-graph Sybil detection (SybilRank-style);
3 stamp scoring (Passport-style); 4 what selective disclosure leaks; 5 the cost cap on identities."""
import numpy as np
from math import comb, lgamma, log, exp, sqrt, erf
rng = np.random.default_rng(4)
def line(t): print("=" * 78); print(t)
Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))

# ------------------------------------------------------------------ 1
line("1. BIOMETRIC DEDUPLICATION AT SCALE (iris, Daugman's binomial impostor model)")
DOF = 249   # Daugman: about 250 degrees of freedom; impostor HD ~ Binomial(DOF, 0.5)/DOF
def log_binom_cdf(k, n):
    # log P(X <= k) for X ~ Bin(n, 1/2), summed in log space
    terms = [lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1) - n * log(2) for i in range(0, k + 1)]
    m = max(terms); return m + log(sum(exp(t - m) for t in terms))
gen_mu, gen_sd = 0.11, 0.065   # genuine (same-eye) HD: Daugman's non-ideal cross-camera distribution (Fig. 9, d' = 7.3)
print("   single comparison (no rotation search), binomial model:")
print("   threshold   FMR per comparison   FNMR (genuine HD ~ N(0.11, 0.065), Daugman non-ideal imaging)")
fmr = {}
for th in (0.26, 0.28, 0.30, 0.32, 0.34):
    k = int(th * DOF); f = exp(log_binom_cdf(k, DOF)); fmr[th] = f
    print(f"   {th:.2f}        {f:.2e}             {1-Phi((th-gen_mu)/gen_sd):.2e}")
print("   N enrolled; expected false-match pairs N(N-1)/2 * FMR; chance a NEW honest person is wrongly flagged ~ N * FMR")
for N in (18e6, 1.3e9, 8e9):
    row = [f"{N*(N-1)/2*fmr[t]:.1e} / {min(1.0, N*fmr[t]):.1e}" for t in (0.26, 0.30, 0.32)]
    print(f"   N = {N:>8.1e}: (pairs / new-person flag) at 0.26: {row[0]};  0.30: {row[1]};  0.32: {row[2]}")
print("   Daugman's published Table 1 (best of 7 rotations, as deployed systems search over rotations):")
tab = {0.26: 1e-13, 0.28: 1e-11, 0.30: 1/1.5e9, 0.32: 1/26e6, 0.33: 1/4e6}
for th, f in tab.items():
    fn = 1 - Phi((th - gen_mu) / gen_sd)
    flags = "  ".join(f"N={N:.1e}: {min(1.0, N*f):.1e}" for N in (18e6, 1.3e9, 8e9))
    print(f"   {th:.2f}: FMR {f:.1e}, FNMR {fn:.1e}; new-person flag  {flags}")
print("   Each 0.01 lower threshold cuts FMR roughly tenfold (Daugman); the price is a rising FNMR.")
for N in (18e6, 1.3e9, 8e9):
    print(f"   N = {N:.1e}: FMR needed for <1% chance of wrongly flagging a new person: {0.01/N:.1e}; for <1 false pair in total: {2/N**2:.1e}")
print("   The tighter the threshold, the more duplicates slip through (FNMR); a single modality's two errors trade off,")
print("   and the trade worsens with N. Large systems fuse modalities (Aadhaar: 10 fingerprints + 2 irises) or use both eyes.")
fn30 = 1 - Phi((0.30 - gen_mu) / gen_sd)
print(f"   Two independent eyes at 0.30 (table FMR): FMR ~ {tab[0.30]**2:.1e}; FNMR if both eyes must match: {1-(1-fn30)**2:.1e}")

# ------------------------------------------------------------------ 2
line("2. SOCIAL-GRAPH SYBIL DETECTION: trust from honest seeds, degree-normalised (SybilRank-style)")
def build(n_h=4000, n_s=1000, deg=8, g=50, periph=200, periph_links=1):
    edges = []
    # honest core: random graph with average degree deg
    m = n_h * deg // 2
    a = rng.integers(0, n_h, m); b = rng.integers(0, n_h, m); keep = a != b; edges += list(zip(a[keep], b[keep]))
    # an honest periphery: small community (e.g. new or remote users) joined to the core by few edges
    P0 = n_h; pn = periph
    a = rng.integers(0, pn, pn * 3) + P0; b = rng.integers(0, pn, pn * 3) + P0; keep = a != b; edges += list(zip(a[keep], b[keep]))
    for i in range(periph_links): edges.append((P0 + i, rng.integers(0, n_h)))
    # Sybil region: dense random graph
    S0 = n_h + pn
    ms = n_s * 4
    a = rng.integers(0, n_s, ms) + S0; b = rng.integers(0, n_s, ms) + S0; keep = a != b; edges += list(zip(a[keep], b[keep]))
    for _ in range(g): edges.append((rng.integers(0, n_h), S0 + rng.integers(0, n_s)))   # attack edges
    E = np.array(edges); N = S0 + n_s
    return E, N, n_h, pn, n_s
def sybilrank(E, N, seeds, iters):
    deg = np.bincount(E[:, 0], minlength=N) + np.bincount(E[:, 1], minlength=N); deg = np.maximum(deg, 1)
    t = np.zeros(N); t[seeds] = 1.0 / len(seeds)
    for _ in range(iters):
        out = t / deg; new = np.zeros(N)
        np.add.at(new, E[:, 1], out[E[:, 0]]); np.add.at(new, E[:, 0], out[E[:, 1]]); t = new
    return t / deg
print("   4,000 honest core users (mean degree 8); an honest periphery of 200 users joined to the core by L edges;")
print("   1,000 Sybils (mean degree 8) joined by g attack edges. 12 iterations (~log2 N) of trust from 20 honest seeds.")
print("   Reported: each region's mean degree-normalised trust as a share of the honest core's (1.00 = indistinguishable).")
for g, L in ((10, 1), (100, 1), (1000, 1), (10, 10), (10, 100)):
    sy, pe, acc = [], [], []
    for _ in range(5):
        E, N, n_h, pn, n_s = build(g=g, periph_links=L)
        seeds = rng.choice(n_h, 20, replace=False)
        r = sybilrank(E, N, seeds, 12); S0 = n_h + pn; core = r[:n_h].mean()
        sy.append(r[S0:].mean() / core); pe.append(r[n_h:S0].mean() / core)
        cut = np.percentile(r[:n_h], 1); acc.append((r[S0:] >= cut).sum())
    print(f"   g = {g:>4} attack edges, L = {L:>3} periphery links: Sybil region {np.mean(sy):.3f}; honest periphery {np.mean(pe):.3f}; "
          f"Sybils above the core's 1st percentile {np.mean(acc):.0f}")
print("   Trust reaching a region depends on the edges that join it to the seeds, not on whether its members are honest:")
print("   a Sybil region with many attack edges and an honest community with few links are scored alike.")

# ------------------------------------------------------------------ 3
line("3. STAMP SCORING (Passport-style): attacker cost against honest exclusion")
stamps = [  # (name, weight, honest holding probability, attacker cost per identity in $; illustrative)
    ("phone number", 2.0, 0.80, 1.0), ("email/social login", 1.0, 0.95, 0.2), ("second social account", 2.0, 0.60, 2.0),
    ("aged wallet with history", 4.0, 0.40, 8.0), ("ENS-style name", 3.0, 0.15, 5.0), ("on-chain stake / deposit", 5.0, 0.20, 15.0),
    ("government-ID check (KYC vendor)", 8.0, 0.25, 30.0), ("biometric credential", 10.0, 0.10, 60.0)]
W = np.array([s[1] for s in stamps]); ph = np.array([s[2] for s in stamps]); cost = np.array([s[3] for s in stamps])
H = rng.random((100000, len(stamps))) < ph; hs = H @ W
order = np.argsort(cost / W)
def attacker_cost(th):
    best = None
    for mask in range(1 << len(stamps)):
        sel = np.array([(mask >> i) & 1 for i in range(len(stamps))], bool)
        if W[sel].sum() >= th:
            c = cost[sel].sum(); best = c if best is None or c < best else best
    return best
print("   threshold  honest users passing   attacker's cheapest cost per identity")
for th in (5, 10, 15, 20, 25):
    print(f"   {th:>5}      {np.mean(hs >= th):>6.0%}               ${attacker_cost(th):>6.1f}")
print("   Raising the threshold raises the attacker's cost roughly in proportion and excludes honest users faster;")
print("   compare paper 23: an identity on a popular quadratic-funding project was worth tens of dollars.")

# ------------------------------------------------------------------ 4
line("4. WHAT SELECTIVE DISCLOSURE LEAKS: anonymity sets in a synthetic 8-million-user credential base")
U = 8_000_000
ranks = np.arange(1, 131); p = 1 / ranks**1.1; p /= p.sum()
nat = rng.choice(130, U, p=p)
by = rng.integers(1950, 2008, U); bd = rng.integers(0, 365, U); sex = rng.integers(0, 2, U)
def sets(keys):
    k = np.zeros(U, np.int64)
    for arr, base in keys: k = k * base + arr
    _, inv, cnt = np.unique(k, return_inverse=True, return_counts=True)
    s = cnt[inv]; return np.median(s), np.mean(s <= 1), np.mean(s <= 10)
for label, keys in (("over 18 (one bit)", None), ("nationality", [(nat, 130)]), ("nationality + birth year", [(nat, 130), (by - 1950, 60)]),
                    ("nationality + birth year + sex", [(nat, 130), (by - 1950, 60), (sex, 2)]),
                    ("nationality + full birth date", [(nat, 130), (by - 1950, 60), (bd, 365)])):
    if keys is None: print(f"   {label:<32} every user in this synthetic base is an adult: the set is all {U:,}"); continue
    med, uniq, le10 = sets(keys)
    print(f"   {label:<32} median anonymity set {med:>10,.0f}; unique {uniq:>6.1%}; in a set of 10 or fewer {le10:>6.1%}")
print("   A per-application nullifier stops two apps linking the same person; it cannot stop attributes disclosed")
print("   to one app from narrowing who that person is.")

# ------------------------------------------------------------------ 5
line("5. THE COST CAP: how many identities a budget buys")
for c in (1, 10, 100):
    for B in (1e3, 1e5):
        print(f"   identity cost ${c:>3}, budget ${B:>9,.0f}: at most {B/c:>9,.0f} identities")
print("   A scheme does not make Sybils impossible; it sets their price. Whether the price is high enough depends on")
print("   what an identity unlocks: a vote, an airdrop, a matching subsidy (paper 23), a dating badge.")

# ------------------------------------------------------------------ 6
line("6. COMBINING SCHEMES: AND raises the price and multiplies exclusion; OR does the reverse")
schemes = {"passport-ZK": (30.0, 0.55), "biometric": (60.0, 0.30), "graph/vouching": (10.0, 0.50), "stamps@10": (14.2, 0.44)}
print("   (fake cost $, honest pass rate) per scheme, illustrative; schemes assumed independent for honest users")
for k, (c, p) in schemes.items(): print(f"   {k:<15} cost ${c:>5.1f}, honest pass {p:.0%}")
names = list(schemes)
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        (c1, p1), (c2, p2) = schemes[names[i]], schemes[names[j]]
        print(f"   {names[i]} + {names[j]}: AND cost ${c1+c2:>5.1f}, pass {p1*p2:.0%};  OR cost ${min(c1,c2):>5.1f}, pass {1-(1-p1)*(1-p2):.0%}")
print("   'Any one of k schemes' (pluralism for access) admits more honest people but prices fakes at the cheapest scheme;")
print("   'all of k' prices fakes at the sum but admits only those who pass every one.")
