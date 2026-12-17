"""Paper 38, Keeping Records for a Century: computations.

1. Genesis-paid endowment: price = cost of 200 years at 0.5%/yr decline; perpetuity condition (Prop 1).
2. Token-denominated endowment: survival under token price shocks and random paths (Prop 2).
3. Custodian replication over a century, independent and with common-mode failure (Prop 3).
"""
import numpy as np

print("=== 1. Arweave-style price and perpetuity ===")
d0, H = 0.005, 200
E = (1 - (1 - d0) ** H) / d0   # in units of first-year cost c0, payments at t=0..H-1
print(f"Upfront price = {E:.1f} years of today's storage cost (200 years at 0.5%/yr decline)")
print(f"Perpetual iff d + r >= about 1/E = {100/E:.2f}%/yr (exact: E >= (1+r)/(r+d))")
def life(Ereal, d, r=0.0, cap=10000):
    bal, t, c = Ereal, 0, 1.0
    while t < cap:
        if bal < c: return t
        bal = (bal - c) * (1 + r); c *= (1 - d); t += 1
    return np.inf
for d in [0.0, 0.005, 0.01, 0.03, 0.06, 0.09]:
    print(f"  cost decline {100*d:4.1f}%/yr, r=0: lasts {life(E, d)} years")
print("Historic HDD $/GB: 2009 $0.114 -> Nov 2022 $0.0144 (~0.5%/month); 2017-2022 >9%/yr (Backblaze)")
print(f"  implied 2009-2022 annual decline: {100*(1-(0.0144/0.114)**(1/13.9)):.1f}%/yr")

print("\n=== 2. Endowment held in the native token ===")
for X in [1.0, 0.5, 0.13, 0.021]:
    out = []
    for d in [0.0, 0.03, 0.06, 0.09]:
        L = life(E * X, d)
        out.append(f"d={100*d:.0f}%: {'perpetual' if L == np.inf else str(L)+' y'}")
    print(f"token value ratio X={X:5.3f}: " + "; ".join(out))
print(f"AR: all-time high $89.24 (4 Nov 2021), ~$1.90 (Dec 2026): ratio {1.90/89.24:.3f}")
print(f"Perpetual needs X >= 1/(E*(d+r)): at d=6% X >= {1/(E*0.06):.3f}; at 3% {1/(E*0.03):.3f}; at 9% {1/(E*0.09):.3f}")

rng = np.random.default_rng(38)
def mc(d, sigma, years=100, n=20000, mu=None):
    if mu is None: mu = -sigma**2/2  # martingale price (zero expected return)
    tokens = np.full(n, E)   # bought at price 1 with E units of first-year cost
    price = np.ones(n); alive = np.ones(n, bool); c = 1.0; died = np.full(n, years+1)
    for t in range(years):
        need = c / price
        fail = alive & (tokens < need)
        died[fail] = t; alive &= ~fail
        tokens = np.where(alive, tokens - need, tokens)
        price = price * np.exp(mu + sigma * rng.standard_normal(n))
        c *= (1 - d)
    return alive.mean(), np.median(died)
print("Monte Carlo, single cohort, endowment held in token, zero expected token return:")
for sigma in [0.0, 0.2, 0.4, 0.6, 0.8]:
    row = []
    for d in [0.0, 0.03, 0.06, 0.09, 0.138]:
        p, med = mc(d, sigma)
        row.append(f"d={100*d:.0f}%: P(100y)={p:.2f}")
    print(f"  volatility {sigma:.1f}: " + "; ".join(row))

print("Sensitivity: median-preserving token price (mu = 0, positive expected return):")
for sigma in [0.4, 0.8]:
    row = []
    for d in [0.0, 0.06, 0.138]:
        p, med = mc(d, sigma, mu=0.0)
        row.append(f"d={100*d:.0f}%: P(100y)={p:.2f}")
    print(f"  volatility {sigma:.1f}: " + "; ".join(row))

print("\n=== 3. Custodians over a century ===")
for h in [0.01, 0.02, 0.05]:
    s1 = (1 - h) ** 100
    row = []
    for k in [1, 3, 5, 10, 20]:
        indep = 1 - (1 - s1) ** k
        row.append(f"k={k}: {indep:.2f}")
    print(f"annual custodian failure {100*h:.0f}% (single survives 100y {s1:.3f}): " + "; ".join(row))
# common-mode: each year with prob b a shock kills all custodians that depend on one funding source
for b in [0.0, 0.005, 0.01, 0.02]:
    s1 = 0.98 ** 100
    indep = 1 - (1 - s1) ** 20
    print(f"common-mode annual shock {100*b:.1f}%: 20 custodians at 2%/yr survive 100y with prob {indep*(1-b)**100:.2f} (ceiling {(1-b)**100:.2f})")
print("\nScale: Filecoin Q3 2025 active storage 1,110 PiB, capacity 3.0 EiB (36% utilised), fees ~$793k/quarter (99.5% penalties)")

print("\n=== 4. Implied cost and a stable-unit plan ===")
ar_per_tb = 0.007 * 1e6          # $0.007/MB (ArDrive, undated) -> $/TB
c0_implied = ar_per_tb / E
print(f"Arweave quoted ~$0.007/MB = ${ar_per_tb:,.0f}/TB -> implied first-year cost of all replicas ${c0_implied:.0f}/TB-yr")
for c_copy in [5.0, 12.0, 25.0]:
    for k in [3, 5]:
        for d, r in [(0.03, 0.0), (0.03, 0.01), (0.0, 0.02)]:
            Ek = c_copy * k * (1 + r) / (r + d)
            print(f"  ${c_copy:.0f}/TB-yr per copy, k={k}, d={100*d:.0f}%, r={100*r:.0f}%: perpetual endowment ${Ek:,.0f}/TB; century survival with yearly repair (h=2%) {(1-0.02**k)**100:.4f}")

print("\n=== 5. Custodians with repair (failed copies re-made from survivors each year) ===")
for h in [0.02, 0.05, 0.10]:
    row = []
    for k in [1, 2, 3, 5]:
        row.append(f"k={k}: {(1 - h**k)**100:.4f}")
    print(f"h={100*h:.0f}%: " + "; ".join(row))
for b in [0.005, 0.01, 0.02]:
    print(f"with common-mode shock b={100*b:.1f}%/yr: cap {(1-b)**100:.2f} (k=5, h=5%: {(1-0.05**5)**100*(1-b)**100:.2f})")
