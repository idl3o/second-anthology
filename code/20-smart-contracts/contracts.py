"""Paper 20, When Code Is the Contract: investigation script.
1. Taxonomy of major code-level exploits and the cheapest method that would plausibly have caught each.
2. Unseen bugs: what the share of bugs found by a single auditor implies about bugs found by none
   (beta-binomial detection model).
3. Bug-bounty discovery curve: fit of Immunefi's share-of-programs-with-a-critical by age.
4. Containment: loss bound under an outflow cap and response time.
Recovered = taken back from the attacker (returned, frozen, seized or clawed back); backer
replenishment (Jump refilling Wormhole, Sui compensating Cetus users) is NOT counted.
numpy only. Amounts US$ million at the time, as reported (sources in paper)."""
import numpy as np
from math import lgamma, exp, log

print("=" * 72)
print("1. Major code-level exploits: class and cheapest catching method")
print("=" * 72)
# methods ordered by cost: S static/known-pattern, T unit/integration test of intended behaviour,
# F fuzz/invariant test of a stated invariant, V formal verification of a stated invariant,
# E economic/adversarial model (oracle, governance), C compiler/toolchain verification
# generic = would a protocol-agnostic invariant (solvency, health-after-action, conservation,
#           access-only-by-owner, no-mint-without-deposit) have exposed it?
D = [
 # name, year, gross, recovered, class, cheapest, generic, audited
 ("The DAO",            2016,  50.0,  50.0, "reentrancy",        "S", True,  False),
 ("Parity multisig",    2017, 150.0,   0.0, "access/init",       "T", True,  True),
 ("Poly Network",       2021, 611.0, 611.0, "access/init",       "V", True,  True),
 ("Cream (Oct 2021)",   2021, 130.0,   0.0, "oracle",            "E", False, True),
 ("Wormhole",           2022, 326.0, 140.0, "verification",      "T", True,  True),
 ("Beanstalk",          2022, 182.0,   0.0, "governance",        "E", False, True),
 ("Nomad",              2022, 190.0,  38.8, "access/init",       "T", True,  True),
 ("Mango Markets",      2022, 114.0,  67.0, "oracle",            "E", False, False),
 ("Euler",              2023, 197.0, 177.0, "accounting",        "F", True,  True),
 ("Curve/Vyper",        2023,  70.0,  52.0, "compiler",          "C", False, True),
 ("KyberSwap Elastic",  2023,  48.0,   4.7, "arithmetic",        "F", True,  True),
 ("Cetus",              2025, 223.0, 162.0, "arithmetic",        "V", True,  True),
 ("Balancer v2",        2025, 128.0,  28.0, "arithmetic",        "F", True,  True),
 ("Truebit",            2026,  26.4,   0.0, "arithmetic",        "F", True,  False),
 ("Verus",              2026,  11.6,   8.5, "accounting",        "F", True,  False),
]
G = sum(d[2] for d in D); R = sum(d[3] for d in D)
print(f"{len(D)} incidents: gross ${G:,.0f}m, recovered/returned/frozen ${R:,.0f}m, net ${G-R:,.0f}m")
for d in D:
    print(f"  {d[0]:18s} {d[1]} {d[2]:7.1f} {d[2]-d[3]:7.1f} {d[4]:13s} {d[5]} generic={d[6]!s:5s} audited={d[7]}")
def by(idx, lab):
    print(f"\nBy {lab}:")
    for k in sorted(set(d[idx] for d in D), key=str):
        g = sum(d[2] for d in D if d[idx] == k); n = sum(d[2]-d[3] for d in D if d[idx] == k)
        c = sum(1 for d in D if d[idx] == k)
        print(f"  {str(k):13s} n={c:2d} gross {g:7.1f} ({100*g/G:4.1f}%) net {n:7.1f} ({100*n/(G-R):4.1f}%)")
by(5, "cheapest catching method"); by(4, "bug class"); by(6, "generic invariant suffices"); by(7, "audited before")
inside = [d for d in D if d[5] in "STFV"]
print(f"\nCaught by code-level methods given a stated property (S/T/F/V): n={len(inside)}, "
      f"net share {100*sum(d[2]-d[3] for d in inside)/(G-R):.1f}%")
# sensitivity: Liquid Network (Sep 2026, node-software range-proof bug, not a contract): ~320 gross, ~273 returned
DL = D + [("Liquid Network", 2026, 320.0, 273.0, "verification", "T", True, False)]
GL = sum(d[2]-d[3] for d in DL)
print(f"Sensitivity, adding Liquid Network: net ${GL:,.0f}m, generic share "
      f"{100*sum(d[2]-d[3] for d in DL if d[6])/GL:.1f}%, code-level share {100*sum(d[2]-d[3] for d in DL if d[5] in 'STFV')/GL:.1f}%")
for nm in ("Mango Markets", "Cream (Oct 2021)"):
    pass
def share_if(names):
    return 100*sum(d[2]-d[3] for d in D if d[6] or d[0] in names)/(G-R)
print(f"Sensitivity, recoding as generic: Mango {share_if(['Mango Markets']):.1f}%, Cream {share_if(['Cream (Oct 2021)']):.1f}%, "
      f"both {share_if(['Mango Markets','Cream (Oct 2021)']):.1f}%")
print(f"Sensitivity, Wormhole as static analysis: S share {100*(D[4][2]-D[4][3])/(G-R):.1f}% moves from T")
out = [d for d in D if d[5] in "EC"]
print(f"Outside the contract's own code (economic E, compiler C): n={len(out)}, "
      f"net share {100*sum(d[2]-d[3] for d in out)/(G-R):.1f}%")

print()
print("=" * 72)
print("2. Unseen bugs: beta-binomial detection model")
print("=" * 72)
# Each bug i has a per-auditor detection probability p_i ~ Beta(a, b); n auditors search independently.
# K_i ~ BetaBinomial(n, a, b). Observed: among bugs found (K>=1), share with K==1 is ~0.54 (Zhang et al. 2023).
def lbeta(x, y): return lgamma(x) + lgamma(y) - lgamma(x + y)
def pmf(k, n, a, b):
    return exp(lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1) + lbeta(k+a, n-k+b) - lbeta(a, b))
def singleton_share(n, a, b):
    p0 = pmf(0, n, a, b); p1 = pmf(1, n, a, b)
    return p1 / (1 - p0), p0
TARGET = 0.54
print(f"Target: {TARGET:.0%} of detected bugs found by exactly one auditor.")
print(f"{'n':>4s} {'a':>5s} {'b solving':>10s} {'mean p':>8s} {'undetected':>11s}")
for n in (10, 30, 100):
    for a in (0.1, 0.3, 1.0, 3.0, 30.0):
        lo, hi = 1e-3, 1e6
        # singleton share increases with b (harder bugs); bisection in log space
        for _ in range(200):
            mid = (lo * hi) ** 0.5
            s, _ = singleton_share(n, a, mid)
            if s < TARGET: lo = mid
            else: hi = mid
        b = (lo * hi) ** 0.5
        s, p0 = singleton_share(n, a, b)
        print(f"{n:4d} {a:5.1f} {b:10.2f} {a/(a+b):8.4f} {p0:11.1%}")
print("Good-Turing check: with f1 singletons among N found and sample size large, missing mass")
print("is of the order f1/(total detections); singleton-heavy samples imply much unfound.")

print()
print("=" * 72)
print("3. Bug-bounty discovery curve (Immunefi, programs by age)")
print("=" * 72)
ages = np.array([1, 2, 3, 4, 5], float)
share = np.array([0.614, 0.739, 0.872, 0.929, 0.939])
best = None
for pi in np.linspace(0.90, 1.0, 101):
    for h in np.linspace(0.05, 3.0, 591):
        pred = pi * (1 - np.exp(-h * ages))
        sse = float(((pred - share) ** 2).sum())
        if best is None or sse < best[0]:
            best = (sse, pi, h)
sse, pi, h = best
print(f"F(t) = pi (1 - exp(-h t)): pi = {pi:.3f}, h = {h:.3f}/yr (half-life {np.log(2)/h:.2f} yr), SSE {sse:.5f}")
for t, s in zip(ages, share):
    print(f"  age {t:.0f}+ yr: observed {s:.3f}, fitted {pi*(1-np.exp(-h*t)):.3f}")
print("Median critical payout $20,000; mean $114,355; total $107.3m over 593 programs (Immunefi 2026).")
print(f"  mean/median = {114355/20000:.1f}: heavy right tail")

print()
print("=" * 72)
print("4. Containment: loss bound under an outflow cap")
print("=" * 72)
print("Max loss <= min(exploitable value, c * tau * TVL), c = cap per hour as share of TVL,")
print("tau = hours from first malicious outflow to effective pause.")
for c in (0.02, 0.05, 0.10):
    print(f"  c = {c:.0%}/h: " + "  ".join(f"tau={t:>4}h -> {min(1.0, c*t):5.1%}" for t in (0.25, 1, 6)))
print("Observed drain durations (reported): Drift ~12 min of withdrawals; Kelp paused after 46 min;")
print("Cetus and Balancer drained within minutes to hours. A cap binds only if it is set below the")
print("drain rate and the response is faster than (exploitable value)/(c*TVL).")
