"""Checks for the review of paper 4 (One Person, One Key?) against Measures That Hold.
Python 3 + NumPy (standard-library NormalDist), seed 15. Output: output.txt beside this file.
R1 stamp scoring with correlated honest holdings (Gaussian copula, one latent factor)
R2 honest-route cap: attacker cost per identity = min(forge cost, rental price of a real identity)
R3 k-of-K gates over heterogeneous schemes; randomised check draws with and without free retries
R4 occlusion against iris deduplication: Daugman's bit-count normalisation pushes a sparse comparison toward 0.5
"""
import itertools, numpy as np
from statistics import NormalDist
_N = NormalDist()
class norm:
    cdf = staticmethod(lambda x: _N.cdf(float(x)))
    ppf = staticmethod(lambda q: np.array([_N.inv_cdf(float(v)) for v in np.atleast_1d(q)]))
rng = np.random.default_rng(15)
def line(t): print("=" * 78); print(t)

# ---------------- R1: same stamps as code/04-personhood/personhood.py
stamps = [("phone number", 2.0, 0.80, 1.0), ("email/social login", 1.0, 0.95, 0.2), ("second social account", 2.0, 0.60, 2.0),
    ("aged wallet with history", 4.0, 0.40, 8.0), ("ENS-style name", 3.0, 0.15, 5.0), ("on-chain stake / deposit", 5.0, 0.20, 15.0),
    ("government-ID check (KYC vendor)", 8.0, 0.25, 30.0), ("biometric credential", 10.0, 0.10, 60.0)]
W = np.array([s[1] for s in stamps]); ph = np.array([s[2] for s in stamps]); cost = np.array([s[3] for s in stamps])
def attacker_cost(th, cap=np.inf):
    best = np.inf
    for mask in range(1, 1 << len(W)):
        sel = np.array([(mask >> i) & 1 for i in range(len(W))], bool)
        if W[sel].sum() >= th: best = min(best, cost[sel].sum())
    return min(best, cap)
line("R1. STAMP SCORING WITH CORRELATED HONEST HOLDINGS (one latent factor, loading r; marginals unchanged)")
print("   threshold:            5      10      15      20      25   (share of 200,000 honest users passing)")
thr = (5, 10, 15, 20, 25); n = 200000
for r in (0.0, 0.3, 0.5, 0.7):
    z = r * rng.standard_normal((n, 1)) + np.sqrt(1 - r * r) * rng.standard_normal((n, len(W)))
    H = z < norm.ppf(ph); s = H @ W
    print(f"   r = {r:.1f}          " + "  ".join(f"{np.mean(s >= t):6.1%}" for t in thr))
print("   attacker cost         " + "  ".join(f"${attacker_cost(t):5.1f}" for t in thr) + "   (unchanged by r)")

line("R2. HONEST-ROUTE CAP: renting a real person's credentials bounds every forge cost")
print("   Attacker cost per identity = min(cheapest forge, rental price R). R values are assumptions; the one")
print("   reported market price is ~$30 for a World ID credential bought in Cambodia/Africa (The Block, May 2023).")
for R in (np.inf, 50, 30, 10):
    lab = "no rental" if R == np.inf else f"R = ${R:.0f}"
    print(f"   {lab:<10} " + "  ".join(f"th{t}: ${attacker_cost(t, R):5.1f}" for t in thr))
print("   A rented identity also carries its owner's stamps, so above the threshold where forge cost passes R")
print("   raising the threshold adds no attacker cost and still removes honest users.")

line("R3. k-of-K OVER HETEROGENEOUS SCHEMES (paper 4 section 6 values; honest independent)")
sch = {"passport-ZK": (30.0, 0.55), "biometric": (60.0, 0.30), "graph/vouching": (10.0, 0.50), "stamps@10": (14.2, 0.44)}
names = list(sch); c = np.array([sch[k][0] for k in names]); p = np.array([sch[k][1] for k in names]); K = len(names)
def pass_k(k, pv):
    tot = 0.0
    for m in range(k, len(pv) + 1):
        for S in itertools.combinations(range(len(pv)), m):
            tot += np.prod([pv[i] if i in S else 1 - pv[i] for i in range(len(pv))])
    return tot
for k in range(1, K + 1):
    print(f"   {k}-of-{K}: attacker pays the {k} cheapest = ${np.sort(c)[:k].sum():6.1f};  honest pass {pass_k(k, p):6.1%}")
print("   Static credentials of unequal cost: a k-of-K gate prices a fake at the k cheapest, as MTH Prop. 3 warns.")
print("   Randomised draw: after the attacker commits to holding a set S, the verifier draws j of the K schemes and")
print("   requires all j. Attacker holding the m cheapest passes one draw with probability C(m,j)/C(K,j).")
for j in (1, 2):
    print(f"   draw {j} of {K}, require all {j}:  honest pass {np.mean([np.prod(p[list(S)]) for S in itertools.combinations(range(K), j)]):6.1%}")
    for m in range(j, K + 1):
        q = len(list(itertools.combinations(range(m), j))) / len(list(itertools.combinations(range(K), j)))
        print(f"      attacker holds {m} cheapest (${np.sort(c)[:m].sum():6.1f}): one-shot pass {q:6.1%};  with free retries ~100% after {1/q:4.1f} tries")
print("   Random draws raise the cost of a one-shot pass only if a failed draw costs the attacker the identity;")
print("   with free retries the attacker holds the j cheapest and redraws.")

line("R4. OCCLUSION AGAINST IRIS DEDUPLICATION (Daugman 2005, TR-635 eq. 2: HDnorm = 0.5 - (0.5 - HDraw) sqrt(n/911))")
print("   Same-eye raw HD ~ N(0.11, 0.065) (Daugman's non-ideal imaging, as in paper 4). n = bits compared.")
print("   A re-enrolling person is missed (Sybil succeeds) when HDnorm > threshold.")
print("      n bits   mean HDnorm   miss @0.28   miss @0.30   both-eyes-must-match miss @0.30")
for nb in (911, 700, 500, 400, 300, 200, 100):
    f = np.sqrt(nb / 911); mu = 0.5 - (0.5 - 0.11) * f; sd = 0.065 * f
    m28 = 1 - norm.cdf((0.28 - mu) / sd); m30 = 1 - norm.cdf((0.30 - mu) / sd)
    print(f"      {nb:>5}      {mu:6.3f}       {m28:7.2%}      {m30:7.2%}      {1-(1-m30)**2:7.2%}")
for th in (0.28, 0.30):
    nstar = 911 * ((0.5 - th) / (0.5 - 0.11)) ** 2
    print(f"   At threshold {th}, a median genuine comparison is missed once fewer than ~{nstar:.0f} bits are compared.")
print("   Normalisation is right for honest data (few bits are weak evidence); against an attacker who controls")
print("   occlusion it converts a deliberately poor capture into a guaranteed non-match unless a minimum-bits")
print("   or quality gate refuses the capture, and that gate's failure-to-enrol falls on honest people too.")
