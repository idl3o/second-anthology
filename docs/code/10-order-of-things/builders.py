"""Paper 10, The Order of Things: a builder-auction model with exclusive order flow that follows win rates.
Per slot, builder i values the block at v_i = P + f_i*X + eps_i (public value P, exclusive flow share f_i of
exclusive value X, skill noise eps_i). The proposer is paid the second-highest value (competitive bidding);
the winner keeps v1 - v2. Each round, exclusive flow is reallocated: f_i proportional to w_i**alpha, where w_i
is builder i's win rate last round (providers want fast, reliable inclusion), blended with inertia.
A share 'shared' of exclusive flow is given to all builders equally (BuilderNet-style sharing).
Run: python3 builders.py > output.txt"""
import numpy as np

def simulate(N=10, P=1.0, X=0.3, s=0.15, alpha=0.8, shared=0.0, rounds=80, slots=4000, inertia=0.7, seed=10, q=None, f0=None):
    rng = np.random.default_rng(seed)
    qs = np.zeros(N) if q is None else np.asarray(q)   # persistent skill differences (latency, search quality)
    f = np.full(N, 1.0 / N) * (1 + 0.02 * rng.standard_normal(N)); f /= f.sum()
    if f0 is not None: f = np.asarray(f0, float) / np.sum(f0)
    for r in range(rounds):
        eff = shared / N + (1 - shared) * f            # effective share of exclusive value
        eps = s * rng.standard_normal((slots, N))
        v = P + qs + eff * X + eps
        order = np.sort(v, axis=1)
        win = v.argmax(axis=1)
        w = np.bincount(win, minlength=N) / slots
        target = w ** alpha; target = target / target.sum() if target.sum() > 0 else np.full(N, 1 / N)
        f = inertia * f + (1 - inertia) * target
    total = order[:, -1].mean()
    paid = order[:, -2].mean()
    shares = np.sort(w)[::-1]
    return dict(shares=shares, hhi=(w ** 2).sum(), top1=shares[0], top3=shares[:3].sum(),
                proposer_share=paid / total, margin=(total - paid) / total)

def row(label, d):
    return (f"  {label:44s} top1 {d['top1']:5.1%} top3 {d['top3']:5.1%} HHI {d['hhi']:.3f}"
            f"  proposer gets {d['proposer_share']:5.1%}  builder margin {d['margin']:5.2%}")

print("=" * 72)
print("1. CONCENTRATION AND SPLIT vs the strength of flow-follows-wins (alpha), X/P = 0.3, s = 0.15")
for a in (0.0, 0.5, 0.8, 0.9, 1.0, 1.2, 2.0):
    print(row(f"alpha={a}", simulate(alpha=a)))
print("=" * 72)
print("2. TIPPING: vs exclusive value relative to public value (X/P), alpha = 0.8 and 1.5")
for a in (0.8, 1.5):
    for X in (0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0):
        print(row(f"alpha={a} X/P={X}", simulate(alpha=a, X=X)))
print("=" * 72)
print("3. POLICY: pooling below threshold (alpha = 1.5, X/s = 2): never tips, shown for completeness")
for sh in (0.0, 0.25, 0.5, 0.75, 0.9, 1.0):
    print(row(f"shared={sh:.2f}", simulate(alpha=1.5, shared=sh)))
print("=" * 72)
print("4. HETEROGENEOUS SKILL, no flow feedback vs feedback (q = 0.06,0.04,0.02,0,... ; X/P = 0.3)")
qv = [0.06, 0.04, 0.02] + [0.0] * 7
for a in (0.0, 0.8, 1.0):
    print(row(f"skill gap, alpha={a}", simulate(alpha=a, q=qv)))
print("=" * 72)
print("5. SENSITIVITY: skill noise s (alpha = 0.8, X/P = 0.3) and seeds")
for s in (0.05, 0.1, 0.15, 0.3):
    print(row(f"s={s}", simulate(s=s)))
for seed in (1, 2, 3):
    print(row(f"seed={seed}", simulate(seed=seed)))
print("=" * 72)
print("6. PUBLISHED FIGURES FOR COMPARISON")
print("  Oz et al. (Oct 2023-Mar 2024): top 3 ~80% of blocks; margins beaverbuild 5.4%, rsync 3.25%, Titan 1.02%")
print(f"  beaverbuild aggregate: 7,342 ETH kept vs 49,872 ETH paid -> kept {7342/(7342+49872):.1%} of total value")
print("  Zhang et al. (Sep 2023-Aug 2025): exclusive flows 71% of trading revenue; Pahari-Canidio (2025) note Titan ~50%, top 3 >90%")
print("  Pahari-Canidio: exclusive txs paid 84% of fees in winning blocks (12.27 of 14.67 ETH)")
print("=" * 72)
print("7. TIPPING THRESHOLD: smallest X/s at which the market tips (top1 > 50%), by alpha (N = 10)")
for a in (0.8, 1.0, 1.5, 2.0, 3.0):
    thr = None
    for Xs in np.arange(0.5, 12.01, 0.25):
        d = simulate(alpha=a, X=Xs * 0.15, s=0.15, slots=2000, rounds=60)
        if d['top1'] > 0.5:
            thr = Xs; break
    print(f"  alpha={a}: tips at X/s ~ {thr}  (alpha * X/s = {a*thr if thr else float('nan'):.2f})")
from math import erf, sqrt, pi, exp
def c_N(N, n=200001):
    # d(win prob)/d(shift in sd units) for one of N iid normals at the symmetric point: int phi(z)^2 Phi(z)^(N-2) (N-1) dz
    z = np.linspace(-8, 8, n); phi = np.exp(-z**2 / 2) / sqrt(2 * pi)
    Phi = 0.5 * (1 + np.vectorize(erf)(z / sqrt(2)))
    return np.trapezoid(phi**2 * (N - 1) * Phi**(N - 2), z)
print("  Linearised gain at the symmetric state: G = alpha * c_N * N/(N-1) * X/s (rivals lose flow too); unstable when G > 1.")
for N in (5, 10, 20):
    c = c_N(N)
    print(f"  N={N}: c_N = {c:.3f} -> predicted threshold alpha*X/s = {(N-1)/(N*c):.2f}")
print("=" * 72)
print("8. NEAR THE THRESHOLD WITH SKILL GAPS (q as in 4, alpha = 1.5): partial concentration")
for Xs in (1.0, 2.0, 3.0, 4.0, 5.0):
    print(row(f"X/s={Xs}", simulate(alpha=1.5, X=Xs * 0.15, q=qv)))
print("  and pooling at X/s = 5: ")
for sh in (0.5, 0.8):
    print(row(f"X/s=5 shared={sh}", simulate(alpha=1.5, X=0.75, q=qv, shared=sh)))
print("=" * 72)
print("9. HYSTERESIS: start from a tipped state (builder 0 holds 91% of flow), alpha = 1.5, identical builders")
f0 = [0.91] + [0.01] * 9
for Xs in (1.0, 2.0, 3.0, 3.5, 5.0):
    print(row(f"start tipped, X/s={Xs}", simulate(alpha=1.5, X=Xs * 0.15, f0=f0)))
print("  start tipped with lasting skill advantages (q as in 4) and pooling, X/s = 5:")
for sh in (0.0, 0.5, 0.8):
    print(row(f"start tipped, X/s=5 shared={sh}", simulate(alpha=1.5, X=0.75, q=qv, shared=sh, f0=f0)))
