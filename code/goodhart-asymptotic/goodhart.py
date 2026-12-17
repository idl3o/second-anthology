"""Three checks on the Goodhart-asymptotic principle (anthology-2 review, 14 Dec 2026).

E1  When does a K-way conjunction multiply an attacker's cost, and when does it only add?
E2  What does a K-way conjunction do to the honest participant's pass rate (completeness)?
E3  Weak vs strong Goodhart under selection pressure: light- vs heavy-tailed proxy error
    (replicates the qualitative claim of El-Mhamdi & Hoang 2024).
Seeded, numpy only, runs in a few seconds.
"""
import numpy as np

rng = np.random.default_rng(20261214)

print("E1  attacker cost of passing K checks, each passed by a random attempt with prob p")
p, trials = 0.1, 4000
for K in (1, 2, 3, 4):
    # decomposable: the attacker searches for each check's witness separately, then combines
    dec = rng.geometric(p, size=(trials, K)).sum(axis=1).mean()
    # joint: one committed attempt must pass all K at once (independent events)
    joint = rng.geometric(p ** K, size=trials).mean()
    # joint but correlated: checks share a latent (rho = 0.7 latent weight)
    rho, n = 0.7, 200000
    z = rng.standard_normal(n)
    thr = 1.2815515655446004  # P(N(0,1) > thr) = 0.1
    passes = np.ones(n, bool)
    for _ in range(K):
        passes &= (np.sqrt(rho) * z + np.sqrt(1 - rho) * rng.standard_normal(n)) > thr
    pc = passes.mean()
    print(f"  K={K}: decomposable {dec:8.1f} (theory K/p={K/p:.0f})   joint-independent {joint:9.1f} "
          f"(theory p^-K={p**-K:.0f})   joint-correlated(rho=.7) {1/pc:8.1f}")

print("\nE2  honest pass rate under a K-way gate, per-check completeness c")
for c in (0.99, 0.95, 0.9):
    print("  c=%.2f: " % c + "  ".join(f"K={K}: {c**K:.3f}" for K in (1, 2, 4, 8, 16)))

print("\nE3  E[true goal of the winner] when selecting the best of n on proxy = goal + error")
print("    goal ~ N(0,1); error light (N(0,1)) or heavy (Student t, df=1.5)")
reps = 400
for n in (10, 100, 1000, 10000):
    out = []
    for kind in ("light", "heavy"):
        vals = []
        for _ in range(reps):
            q = rng.standard_normal(n)
            e = rng.standard_normal(n) if kind == "light" else rng.standard_t(1.5, n)
            vals.append(q[np.argmax(q + e)])
        out.append(np.mean(vals))
    print(f"  n={n:6d}: light-tailed error -> {out[0]:.3f}   heavy-tailed error -> {out[1]:.3f}"
          f"   (oracle best-of-n goal ~ {np.sqrt(2*np.log(n)):.2f})")


# ---------------------------------------------------------------------------
# Added for the paper (v0.1, 14 Dec 2026). E4 and E5 use no randomness; E6 and E3b use a
# second RNG stream (rng2), so E1-E3 above are unchanged.
from math import comb, log, sqrt
rng2 = np.random.default_rng(141226)


def binom_tail(n, k, p):
    """P(Binomial(n, p) >= k)."""
    return sum(comb(n, j) * p**j * (1 - p)**(n - j) for j in range(k, n + 1))


print("\nE4  all-of-K gate vs k-of-K threshold gate (exact binomial, no simulation)")
print("    honest passes each check w.p. c; attacker w.p. p (independent, jointly committed)")
for c, p, K in ((0.95, 0.5, 16), (0.95, 0.5, 32), (0.9, 0.6, 32), (0.99, 0.3, 8)):
    allh, alla = c**K, p**K
    # threshold set halfway between the attacker's and the honest per-check pass rates
    k = int(np.ceil(K * (c + p) / 2))
    print(f"  c={c}, p={p}, K={K}: all-of-K honest {allh:.3f} attacker {alla:.2e} gap {allh-alla:.3f} | "
          f"{k}-of-{K} honest {binom_tail(K, k, c):.4f} attacker {binom_tail(K, k, p):.2e} "
          f"gap {binom_tail(K, k, c)-binom_tail(K, k, p):.4f}")

print("\nE5  coverage (deterministic arithmetic, an illustration of Prop. 4): goal U = sum_j sqrt(x_j) over D attributes, budget B = D;")
print("    a proxy measuring K of them is maximised (x = B/K on measured, 0 elsewhere)")
D = 10
for K in (1, 2, 5, 8, 10):
    U_proxy = K * sqrt(D / K)
    U_goal = D * 1.0  # balanced allocation x_j = 1
    print(f"  K={K:2d} of D={D}: goal achieved {U_proxy:5.2f} of {U_goal:.0f} = {U_proxy/U_goal:.2f} (theory sqrt(K/D) = {sqrt(K/D):.2f})")
print("    if the goal is the minimum over attributes instead of the sum, any K < D gives 0.")

print("\nE6  weight copying (agreement-scored validators), with and without commitment")
print("    true miner quality drifts as a random walk with step s per epoch; honest validators")
print("    observe it with noise sd 1; a copier submits the consensus (mean of honest weights)")
print("    without commitment it copies this epoch's consensus, with commit-reveal last epoch's.")
n_miners, n_val, epochs = 64, 16, 300
for s in (0.0, 0.25, 0.5, 1.0, 2.0):
    q = rng2.standard_normal(n_miners)
    prev_cons = None
    err_h, err_now, err_cr = [], [], []
    for t in range(epochs):
        q = q + s * rng2.standard_normal(n_miners)
        W = q + rng2.standard_normal((n_val, n_miners))
        cons = W.mean(axis=0)
        # agreement score = mean squared distance to consensus (lower is better)
        err_h.append(((W[0] - cons) ** 2).mean())
        err_now.append(((cons - cons) ** 2).mean())
        if prev_cons is not None:
            err_cr.append(((prev_cons - cons) ** 2).mean())
        prev_cons = cons
    print(f"  drift s={s:4.2f}: honest distance {np.mean(err_h):.3f}   copier (no commit) {np.mean(err_now):.3f}"
          f"   copier (commit-reveal) {np.mean(err_cr):.3f}   -> copier {'beats' if np.mean(err_cr) < np.mean(err_h) else 'loses to'} honest under commitment")

print("\nE3b check: Gaussian error, E[goal of winner] = E[max of n N(0,1+s^2)]/(1+s^2), s=1")
for n in (10, 100, 1000, 10000):
    m = np.mean(np.max(rng2.standard_normal((2000 if n < 10000 else 300, n)), axis=1))
    print(f"  n={n:6d}: predicted {m*sqrt(2)/2:.3f}   exact oracle E[M_n] {m:.3f}")
