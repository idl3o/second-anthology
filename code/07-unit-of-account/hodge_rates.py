"""
Paper 7, The Unit of Account and Its Failure: rate-graph experiments.

What this script does
---------------------
1. Builds token graphs of seven shapes (complete, one hub, two hubs, ring,
   sparse random, two hub-clusters joined by a bridge, and the one-hub graph
   after its hub fails).
2. For each shape it computes beta_1 of the clique complex (the number of
   independent "holes" a rate inconsistency can hide in).
3. It draws consistent log-prices, adds independent quote noise to every pool,
   charges a fee on every pool, and lets arbitrageurs trade until no profitable
   loop of the kind they search for remains. Two kinds of arbitrageur:
     - "triangle": checks only three-token loops (the local check);
     - "full": finds any profitable loop (Bellman-Ford negative cycle).
4. After arbitrage it splits the remaining log-rate field into gradient (a
   single unit of account), curl (triangle inconsistency) and harmonic (loop
   inconsistency with no local signature), and reports the residual.
5. analyse_snapshot() does the same split on a real pool snapshot given as
   JSON, for anyone with node access (this environment had none).

Conventions: omega[e] for edge e=(i,j), i<j, is the log of the number of
units of j paid for one unit of i... read as phi_j - phi_i when consistent.
Fees: a pool with fee f passes on a fraction (1-f); its log cost is c=-log(1-f).

Only numpy is needed. Run:  python3 hodge_rates.py > output.txt
"""
import itertools
import json
import sys

import numpy as np

N_TOKENS = 12
SEEDS = 50
NOISE = 0.02          # 2% independent quote noise per pool before arbitrage
FEE_TIERS = np.array([0.0005, 0.003, 0.01])
FEE_PROBS = np.array([0.4, 0.4, 0.2])


# ---------------------------------------------------------------- topology
def edges_complete(n, rng):
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


def edges_hub(n, rng, p=0.15):
    E = {(0, j) for j in range(1, n)}
    for i in range(1, n):
        for j in range(i + 1, n):
            if rng.random() < p:
                E.add((i, j))
    return sorted(E)


def edges_two_hubs(n, rng, p=0.10):
    E = {(0, 1)} | {(h, j) for h in (0, 1) for j in range(2, n)}
    for i in range(2, n):
        for j in range(i + 1, n):
            if rng.random() < p:
                E.add((i, j))
    return sorted(E)


def edges_ring(n, rng):
    return sorted({tuple(sorted((i, (i + 1) % n))) for i in range(n)})


def connected(n, E):
    adj = {i: set() for i in range(n)}
    for i, j in E:
        adj[i].add(j)
        adj[j].add(i)
    seen, stack = {0}, [0]
    while stack:
        v = stack.pop()
        for w in adj[v] - seen:
            seen.add(w)
            stack.append(w)
    return len(seen) == n


def edges_sparse(n, rng, p=0.25):
    # random graph with no vertex adjacent to all others; retry until connected
    while True:
        E = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < p]
        deg = np.zeros(n, int)
        for i, j in E:
            deg[i] += 1
            deg[j] += 1
        if connected(n, E) and deg.max() < n - 1:
            return E


def edges_two_clusters(n, rng, p=0.3):
    h = n // 2
    E = set()
    for base in (0, h):
        hub = base
        for j in range(base + 1, base + h):
            E.add((hub, j))
        for i in range(base + 1, base + h):
            for j in range(i + 1, base + h):
                if rng.random() < p:
                    E.add((i, j))
    # two bridges between non-hub tokens (e.g. bridged wrapped assets)
    E.add((1, h + 1))
    E.add((2, h + 2))
    return sorted(E)


def edges_hub_failed(n, rng, p=0.15):
    # the one-hub graph with its hub (vertex 0) removed; relabel 1..n-1 -> 0..n-2
    while True:
        E = [(i - 1, j - 1) for (i, j) in edges_hub(n, rng, p) if i != 0]
        if connected(n - 1, E):
            return n - 1, E


# ----------------------------------------------------------- complex, Hodge
def triangles(n, E):
    Es = set(E)
    return [(i, j, k) for (i, j) in E for k in range(j + 1, n)
            if (i, k) in Es and (j, k) in Es]


def boundary_maps(n, E, T):
    idx = {e: a for a, e in enumerate(E)}
    B1 = np.zeros((n, len(E)))          # vertices x edges
    for a, (i, j) in enumerate(E):
        B1[i, a], B1[j, a] = -1.0, 1.0  # (delta phi)_e = phi_j - phi_i
    B2 = np.zeros((len(E), len(T)))     # edges x triangles
    for t, (i, j, k) in enumerate(T):
        B2[idx[(i, j)], t] = 1.0
        B2[idx[(j, k)], t] = 1.0
        B2[idx[(i, k)], t] = -1.0
    return B1, B2


def rank(M):
    return 0 if M.size == 0 else int(np.linalg.matrix_rank(M))


def beta1(n, E, T):
    B1, B2 = boundary_maps(n, E, T)
    return len(E) - rank(B1) - rank(B2)


def proj(A, x):
    """Orthogonal projection of x onto the column space of A."""
    if A.size == 0 or A.shape[1] == 0:
        return np.zeros_like(x)
    coef, *_ = np.linalg.lstsq(A, x, rcond=None)
    return A @ coef


def hodge(n, E, T, omega):
    B1, B2 = boundary_maps(n, E, T)
    g = proj(B1.T, omega)               # gradient: one unit of account
    c = proj(B2, omega)                 # curl: local (triangle) inconsistency
    h = omega - g - c                   # harmonic: global, no local signature
    return g, c, h


# --------------------------------------------------------------- arbitrage
def cycle_sum(cycle, E_idx, omega):
    """Signed log-rate sum round an oriented vertex cycle, and its edge list."""
    s, path = 0.0, []
    for a, b in zip(cycle, cycle[1:] + cycle[:1]):
        if (a, b) in E_idx:
            e = E_idx[(a, b)]
            s += omega[e]
            path.append((e, 1.0))
        else:
            e = E_idx[(b, a)]
            s -= omega[e]
            path.append((e, -1.0))
    return s, path


def close_cycle(path, s, cost, omega):
    """Trade round the loop until its gain is exactly the fees it pays."""
    excess = abs(s) - cost
    if excess <= 0:
        return False
    step = np.sign(s) * excess / len(path)
    for e, sgn in path:
        omega[e] -= sgn * step
    return True


def arb_triangles(n, E, T, omega, c, max_rounds=10000):
    E_idx = {e: a for a, e in enumerate(E)}
    for _ in range(max_rounds):
        changed = False
        for (i, j, k) in T:
            s, path = cycle_sum([i, j, k], E_idx, omega)
            cost = sum(c[e] for e, _ in path)
            if close_cycle(path, s, cost + 1e-12, omega):
                changed = True
        if not changed:
            return omega
    return omega


def profitable_cycle(n, E, omega, c):
    """Bellman-Ford on weights cost - gain; returns a vertex cycle or None."""
    arcs = []
    for a, (i, j) in enumerate(E):
        arcs.append((i, j, c[a] - omega[a]))   # gain +omega going i->j
        arcs.append((j, i, c[a] + omega[a]))   # gain -omega going j->i
    dist = np.zeros(n)
    pred = [-1] * n
    x = -1
    for _ in range(n):
        x = -1
        for u, v, w in arcs:
            if dist[u] + w < dist[v] - 1e-9:
                dist[v] = dist[u] + w
                pred[v] = u
                x = v
    if x == -1:
        return None
    for _ in range(n):
        x = pred[x]
    cyc, v = [x], pred[x]
    while v != x:
        cyc.append(v)
        v = pred[v]
    cyc.reverse()
    return cyc


def arb_full(n, E, T, omega, c, max_rounds=5000):
    E_idx = {e: a for a, e in enumerate(E)}
    omega = arb_triangles(n, E, T, omega, c)
    for _ in range(max_rounds):
        cyc = profitable_cycle(n, E, omega, c)
        if cyc is None:
            return omega
        s, path = cycle_sum(cyc, E_idx, omega)
        cost = sum(c[e] for e, _ in path)
        if not close_cycle(path, s, cost + 1e-12, omega):
            return omega
    return omega


# -------------------------------------------------------------- experiment
def run_shape(name, maker, rng):
    rows = []
    for _ in range(SEEDS):
        out = maker(N_TOKENS, rng)
        n, E = out if isinstance(out, tuple) else (N_TOKENS, out)
        T = triangles(n, E)
        b1 = beta1(n, E, T)
        phi = rng.normal(0, 1, n)
        B1, _ = boundary_maps(n, E, T)
        f = rng.choice(FEE_TIERS, size=len(E), p=FEE_PROBS)
        c = -np.log1p(-f)
        omega0 = B1.T @ phi + rng.normal(0, NOISE, len(E))
        res = {"beta1": b1, "edges": len(E), "tri": len(T)}
        for regime, arb in (("triangle", arb_triangles), ("full", arb_full)):
            om = arb(n, E, T, omega0.copy(), c)
            g, cu, h = hodge(n, E, T, om)
            resid = om - g
            cyc = profitable_cycle(n, E, om, c)
            left = cyc is not None
            excess, bound_ok = 0.0, True
            if left:
                E_idx = {e: a for a, e in enumerate(E)}
                s_, path = cycle_sum(cyc, E_idx, om)
                cost = sum(c[e] for e, _ in path)
                excess = abs(s_) - cost
                if name in ("one hub", "two hubs", "complete"):
                    # cone bound: |S(C)| <= sum of fees on C + 2 * fees on hub edges to C
                    hub_cost = sum(c[E_idx[(0, v)]] for v in cyc if v != 0)
                    bound_ok = abs(s_) <= cost + 2 * hub_cost + 1e-9
            res[regime] = {
                "rms_resid_bp": 1e4 * np.sqrt(np.mean(resid ** 2)),
                "curl_bp": 1e4 * np.sqrt(np.mean(cu ** 2)),
                "harm_bp": 1e4 * np.sqrt(np.mean(h ** 2)),
                "max_resid_bp": 1e4 * np.max(np.abs(resid)),
                "loop_left": left,
                "loop_excess_bp": 1e4 * excess,
                "cone_bound_ok": bound_ok,
            }
        rows.append(res)
    return rows


def summarise(name, rows):
    m = lambda f: np.mean([f(r) for r in rows])
    line = (f"{name:<16} edges {m(lambda r: r['edges']):5.1f}  "
            f"triangles {m(lambda r: r['tri']):6.1f}  "
            f"beta1 mean {m(lambda r: r['beta1']):4.2f} "
            f"(max {max(r['beta1'] for r in rows)})")
    print(line)
    for regime in ("triangle", "full"):
        q = lambda k: m(lambda r: r[regime][k])
        print(f"   {regime:<8} residual rms {q('rms_resid_bp'):6.1f} bp  "
              f"curl {q('curl_bp'):6.1f}  harmonic {q('harm_bp'):6.1f}  "
              f"max {q('max_resid_bp'):6.1f} bp  "
              f"profitable loop left in {100 * q('loop_left'):5.1f}% of draws "
              f"(excess over fees of the loop found, mean {q('loop_excess_bp'):5.1f} bp"
              + (f"; cone bound held in {100 * q('cone_bound_ok'):5.1f}%)"
                 if name in ("complete", "one hub", "two hubs") else ")"))


# ----------------------------------------------------------- real snapshot
def analyse_snapshot(path):
    """
    JSON: {"pools": [{"a": "WETH", "b": "USDC", "price": 3000.0, "fee": 0.0005}, ...]}
    price = units of b per unit of a at the pool's marginal (mid) price.
    Parallel pools on one pair are merged by taking the lowest-fee pool.
    """
    data = json.load(open(path))
    names = sorted({p[k] for p in data["pools"] for k in ("a", "b")})
    ix = {s: i for i, s in enumerate(names)}
    best = {}
    for p in data["pools"]:
        i, j, w = ix[p["a"]], ix[p["b"]], np.log(p["price"])
        if i > j:
            i, j, w = j, i, -w
        if (i, j) not in best or p["fee"] < best[(i, j)][1]:
            best[(i, j)] = (w, p["fee"])
    E = sorted(best)
    n = len(names)
    T = triangles(n, E)
    om = np.array([best[e][0] for e in E])
    c = -np.log1p(-np.array([best[e][1] for e in E]))
    g, cu, h = hodge(n, E, T, om)
    print(f"tokens {n}, pools {len(E)}, triangles {len(T)}, beta1 {beta1(n, E, T)}")
    print(f"residual rms {1e4*np.sqrt(np.mean((om-g)**2)):.2f} bp, "
          f"curl {1e4*np.sqrt(np.mean(cu**2)):.2f} bp, "
          f"harmonic {1e4*np.sqrt(np.mean(h**2)):.2f} bp")
    cyc = profitable_cycle(n, E, om, c)
    print("profitable loop after fees:", None if cyc is None else [names[v] for v in cyc])


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--snapshot":
        analyse_snapshot(sys.argv[2])
        return
    rng = np.random.default_rng(7)
    print(f"Paper 7 rate-graph experiment: {N_TOKENS} tokens, {SEEDS} draws per shape,")
    print(f"quote noise {NOISE:.0%} per pool, fees {FEE_TIERS.tolist()} with probs {FEE_PROBS.tolist()}")
    print("bp = basis points of log-rate; residual = observed log-rate minus best single unit\n")
    shapes = [
        ("complete", edges_complete),
        ("one hub", edges_hub),
        ("two hubs", edges_two_hubs),
        ("ring", edges_ring),
        ("sparse, no hub", edges_sparse),
        ("two clusters", edges_two_clusters),
        ("hub failed", edges_hub_failed),
    ]
    for name, maker in shapes:
        summarise(name, run_shape(name, maker, rng))
    # the cone fact, checked directly: any graph with a universal vertex has beta1 = 0
    worst = 0
    for _ in range(500):
        E = edges_hub(N_TOKENS, rng, p=rng.random())
        worst = max(worst, beta1(N_TOKENS, E, triangles(N_TOKENS, E)))
    print(f"\nCone check: max beta1 over 500 random graphs with a universal vertex = {worst}")
    # fee band on a ring: largest inconsistency that survives full arbitrage
    n = N_TOKENS
    E = edges_ring(n, rng)
    c = np.full(len(E), -np.log1p(-0.003))
    print(f"Ring of {n} pools at 0.30%: loop band = {1e4*c.sum():.1f} bp of log-rate "
          f"(about {100*(np.exp(c.sum())-1):.2f}% round trip) can persist with no profitable trade")
    tri = 3 * -np.log1p(-0.003)
    print(f"Triangle of 0.30% pools: band = {1e4*tri:.1f} bp")


if __name__ == "__main__":
    main()
