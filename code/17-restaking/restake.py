"""Paper 17, Borrowed Security: stress-testing a stated restaking graph for cascading loss, in the model of
Durvasula and Roughgarden (2024). Operators v have stake sigma_v and restake it to services s. Service s can be
corrupted by a coalition holding at least alpha_s of the stake securing it; corrupting a set B of services yields
profit sum(pi_s). An attack (A, B) is profitable if sum(sigma_v, v in A) < sum(pi_s, s in B). After an attack the
coalition's stake is slashed (lost) and the attacked services are gone. A shock removes a fraction psi of stake.
Attack search: exhaustive over service subsets B (S <= 12), greedy coalition per B (an upper bound on attack cost,
so every attack found is real; some cheaper attacks may be missed).
Run: python3 restake.py > output.txt"""
import itertools, numpy as np

def make_graph(V=24, S=10, reuse=4, alpha=0.5, seed=17):
    rng = np.random.default_rng(seed)
    sigma = rng.pareto(1.5, V) + 1.0; sigma = sigma / sigma.sum() * 100.0      # total stake 100
    W = np.zeros((V, S), bool)
    for v in range(V):
        W[v, rng.choice(S, size=min(reuse, S), replace=False)] = True
    return sigma, W, np.full(S, alpha)

def min_cost_coalition(sigma, W, alpha, B, alive_v):
    need = {s: alpha[s] * sigma[alive_v & W[:, s]].sum() for s in B}
    if any(sigma[alive_v & W[:, s]].sum() <= 0 for s in B): return 0.0, []
    got = {s: 0.0 for s in B}; chosen = []; cost = 0.0
    cand = [v for v in range(len(sigma)) if alive_v[v] and W[v, list(B)].any()]
    while any(got[s] < need[s] - 1e-12 for s in B):
        best, bv = -1, None
        for v in cand:
            if v in chosen: continue
            gain = sum(min(sigma[v], max(0.0, need[s] - got[s])) for s in B if W[v, s])
            if gain <= 0: continue
            r = gain / sigma[v]
            if r > best: best, bv = r, v
        if bv is None: return np.inf, []
        chosen.append(bv); cost += sigma[bv]
        for s in B:
            if W[bv, s]: got[s] += sigma[bv]
    return cost, chosen

def find_attack(sigma, W, alpha, pi, alive_v, alive_s):
    S = [s for s in range(W.shape[1]) if alive_s[s]]
    best = None
    for r in range(1, len(S) + 1):
        for B in itertools.combinations(S, r):
            cost, A = min_cost_coalition(sigma, W, alpha, B, alive_v)
            prof = pi[list(B)].sum()
            if cost < prof:
                margin = prof - cost
                if best is None or margin > best[0]: best = (margin, A, B)
    return best

def overcollateralization(sigma, W, alpha, pi):
    """gamma = min over B of cost(B)/profit(B) - 1 (with greedy cost: an upper estimate of gamma)."""
    S = range(W.shape[1]); alive = np.ones(len(sigma), bool); g = np.inf
    for r in range(1, W.shape[1] + 1):
        for B in itertools.combinations(S, r):
            cost, _ = min_cost_coalition(sigma, W, alpha, B, alive)
            p = pi[list(B)].sum()
            if p > 0 and np.isfinite(cost): g = min(g, cost / p - 1)
    return g

def cascade(sigma, W, alpha, pi, shock_v, frac=None):
    """shock_v: operators hit. frac: if given, each hit operator loses this fraction of stake (else all of it)."""
    sigma = sigma.copy(); alive_v = np.ones(len(sigma), bool); alive_s = np.ones(W.shape[1], bool)
    if frac is None:
        lost = sigma[shock_v].sum(); alive_v[shock_v] = False
    else:
        lost = (sigma[shock_v] * frac).sum(); sigma[shock_v] *= (1 - frac)
    rounds = 0
    while True:
        a = find_attack(sigma, W, alpha, pi, alive_v, alive_s)
        if a is None: break
        _, A, B = a; lost += sigma[A].sum(); alive_v[A] = False; alive_s[list(B)] = False; rounds += 1
    return lost, rounds

def pis_for_gamma(sigma, W, alpha, target_gamma):
    """Set every service's profit proportional to the stake securing it, scaled so the network's gamma = target."""
    base = np.array([alpha[s] * sigma[W[:, s]].sum() for s in range(W.shape[1])])
    base = np.where(base > 0, base, 1e-9)
    g1 = overcollateralization(sigma, W, alpha, base)
    return base * (1 + g1) / (1 + target_gamma)

print("=" * 78)
print("1. ROBUSTNESS vs OVERCOLLATERALIZATION gamma (24 operators, 10 services, each operator on 4, alpha = 1/2)")
print("   Shock: the largest operator's stake is lost. Bound (Durvasula-Roughgarden): total loss <= (1 + 1/gamma) * shock")
sigma, W, alpha = make_graph()
big = int(np.argmax(sigma)); psi = sigma[big]
print(f"   total stake 100; largest operator {psi:.2f}; operators per service {W.sum(0).min()}-{W.sum(0).max()}")
for g in (1.0, 0.5, 0.25, 0.1, 0.05, 0.0):
    pi = pis_for_gamma(sigma, W, alpha, g)
    lost, k = cascade(sigma, W, alpha, pi, [big])
    bound = (1 + 1 / g) * psi if g > 0 else float('inf')
    print(f"   gamma {g:4.2f}: total loss {lost:6.2f} ({lost/psi:5.2f}x the shock) in {k} attack round(s); bound {bound:7.2f}")
print("=" * 78)
print("2. REUSE: services per operator (gamma = 0.1, same shock)")
for reuse in (1, 2, 4, 6, 8):
    sg, Wr, al = make_graph(reuse=reuse)
    pi = pis_for_gamma(sg, Wr, al, 0.1)
    b = int(np.argmax(sg)); lost, k = cascade(sg, Wr, al, pi, [b])
    print(f"   reuse {reuse}: shock {sg[b]:5.2f}, total loss {lost:6.2f} ({lost/sg[b]:5.2f}x), rounds {k}, bound {11*sg[b]:6.2f}")
print("=" * 78)
print("3. SHOCK SIZE: lose the k largest operators (gamma = 0.1, reuse 4)")
pi = pis_for_gamma(sigma, W, alpha, 0.1)
order = list(np.argsort(sigma)[::-1])
for k_ in (1, 2, 3, 5):
    shock = order[:k_]; s0 = sigma[shock].sum(); lost, k = cascade(sigma, W, alpha, pi, shock)
    print(f"   {k_} largest lost ({s0:5.2f}): total {lost:6.2f} ({lost/s0:5.2f}x), rounds {k}, bound {11*s0:6.2f}")
print("=" * 78)
print("4. CONCENTRATION: operator stake inequality (Pareto shape; lower = more concentrated), gamma = 0.1")
for shape in (3.0, 1.5, 1.0, 0.7):
    rng = np.random.default_rng(17); sg = rng.pareto(shape, 24) + 1.0; sg = sg / sg.sum() * 100
    Wc = make_graph()[1]; al = np.full(10, 0.5); pi = pis_for_gamma(sg, Wc, al, 0.1)
    b = int(np.argmax(sg)); lost, k = cascade(sg, Wc, al, pi, [b])
    print(f"   shape {shape:3.1f}: largest operator {sg[b]:5.2f}%, total loss {lost:6.2f} ({lost/sg[b]:5.2f}x), rounds {k}")
print("=" * 78)
print("5. PUBLISHED FIGURES")
print("   DefiLlama: EigenCloud (EigenLayer) TVL $4.18bn on 2 Dec 2026 (headline, retrieved 8 Dec); all-time high $22.06bn on 14 Aug 2025")
print(f"   Durvasula-Roughgarden example: gamma = 0.10, shock 0.1% -> bound {(1+1/0.1)*0.1:.1f}%")
print("=" * 78)
print("6. SMALL SHOCKS: every operator loses the same fraction psi of its stake (a correlated fault, e.g. a shared client")
print("   bug), reuse 4. Total loss as % of total stake, by psi. A uniform cut scales every attack cost by (1 - psi)")
print("   and leaves profits alone, so an attack opens exactly when (1 + gamma)(1 - psi) < 1, i.e. psi > gamma/(1 + gamma).")
for g in (0.5, 0.25, 0.1, 0.05):
    pi = pis_for_gamma(sigma, W, alpha, g)
    row = []
    for psi_ in (0.02, 0.04, 0.06, 0.09, 0.12, 0.18, 0.22, 0.30):
        lost, k = cascade(sigma, W, alpha, pi, list(range(len(sigma))), frac=psi_)
        row.append(f"{100*psi_:2.0f}%:{lost:5.1f}")
    print(f"   gamma {g:4.2f} (threshold gamma/(1+gamma) = {100*g/(1+g):4.1f}%): " + " ".join(row))
print("   Single mid-sized operator removed (median stake), by gamma:")
med = int(np.argsort(sigma)[len(sigma)//2])
for g in (0.5, 0.25, 0.1, 0.05, 0.0):
    pi = pis_for_gamma(sigma, W, alpha, g); lost, k = cascade(sigma, W, alpha, pi, [med])
    print(f"   gamma {g:4.2f}: shock {sigma[med]:4.2f}, total loss {lost:6.2f} ({lost/sigma[med]:5.2f}x), rounds {k}")
print("=" * 78)
print("7. ROBUSTNESS ACROSS 20 RANDOM GRAPHS (largest operator lost, reuse 4): share of graphs that cascade, mean multiple")
for g in (0.5, 0.25, 0.1):
    casc = 0; mults = []
    for sd in range(20):
        sg, Wg, al = make_graph(seed=100 + sd); pi = pis_for_gamma(sg, Wg, al, g)
        b = int(np.argmax(sg)); lost, k = cascade(sg, Wg, al, pi, [b])
        casc += k > 0; mults.append(lost / sg[b])
    print(f"   gamma {g:4.2f}: cascades in {casc}/20; multiple mean {np.mean(mults):4.2f}, max {np.max(mults):4.2f}, bound {1+1/g:5.1f}")
for reuse in (1, 2, 3, 4, 6):
    casc = 0; mults = []
    for sd in range(20):
        sg, Wg, al = make_graph(reuse=reuse, seed=100 + sd); pi = pis_for_gamma(sg, Wg, al, 0.1)
        b = int(np.argmax(sg)); lost, k = cascade(sg, Wg, al, pi, [b])
        casc += k > 0; mults.append(lost / sg[b])
    print(f"   reuse {reuse} (gamma 0.10): cascades in {casc}/20; multiple mean {np.mean(mults):4.2f}, max {np.max(mults):4.2f}")
print("=" * 78)
print("8. THE LIQUIDITY CHANNEL: a looped liquid-restaking-token position (deposit LRT, borrow ETH, buy LRT, repeat)")
print("   Loan-to-value per loop l gives leverage L = 1/(1-l). With liquidation threshold LT (LRT priced in ETH),")
print("   the position is liquidated when the LRT/ETH price falls by more than d* = 1 - l/LT = 1 - (1 - 1/L)/LT.")
for LT in (0.93, 0.95):
    print(f"   LT {LT:.2f}: " + "  ".join(f"L={L:>2}x d*={100*(1-(1-1/L)/LT):5.1f}%" for L in (3, 4, 6, 8, 10, 15)))
print("   Renzo ezETH, 24 Apr 2024: fell ~18% on aggregate markets (The Block), far more on thin DEX pools.")
for d in (0.07, 0.18):
    print(f"   Leverage above which a {100*d:.0f}% fall liquidates: " + ", ".join(f"LT {LT:.2f}: L > {1/(1-(1-d)*LT):4.1f}x" for LT in (0.93, 0.95)))
print("   The depeg came from redemptions not being live, not from slashing: no slashing occurred.")
print("=" * 78)
print("9. UNIQUE STAKE vs SHARED COLLATERAL (20 random graphs, reuse 4, largest operator lost)")
print("   Unique stake (EigenLayer since April 2025): each operator splits its stake evenly across its services and each")
print("   slice is slashable by one service only. Services are then independent: an attack on s costs the cheapest")
print("   coalition holding alpha of s's slices, and slashes only those slices. Profits proportional to each service's")
print("   stake, scaled so the network's gamma (the tightest service or set) is the target, as in sections 1-7.")
print("   Under unique stake there is no propagation: any loss beyond the shock is a direct attack on a weakened service.")
def unique_cascade(sigma, W, alpha, g, shock_v):
    V, S = W.shape; X = (sigma[:, None] * W) / W.sum(1, keepdims=True)
    def cost(Xc, s):
        col = np.sort(Xc[:, s])[::-1]; need = alpha[s] * col.sum(); c = 0.0
        for x in col:
            if c >= need - 1e-12: break
            c += x
        return c
    base = alpha * X.sum(0); c0 = np.array([cost(X, s) for s in range(S)])
    pi = base * (c0 / base).min() / (1 + g)          # same rule as pis_for_gamma: profit ~ stake, min ratio set to 1+g
    Xs = X.copy(); Xs[shock_v, :] = 0.0; lost = sigma[shock_v].sum()
    for s in range(S):
        c = cost(Xs, s)
        if c < pi[s]: lost += c
    return lost
for g in (0.5, 0.25, 0.1):
    mu, ms, cu, cs = [], [], 0, 0
    for sd in range(20):
        sg, Wg, al = make_graph(seed=100 + sd); b = int(np.argmax(sg))
        lu = unique_cascade(sg, Wg, al, g, [b]); mu.append(lu / sg[b]); cu += lu > sg[b] + 1e-9
        pi = pis_for_gamma(sg, Wg, al, g); ls, _ = cascade(sg, Wg, al, pi, [b]); ms.append(ls / sg[b]); cs += ls > sg[b] + 1e-9
    print(f"   gamma {g:4.2f}: unique stake cascades {cu:2d}/20, mean {np.mean(mu):4.2f}x, max {np.max(mu):4.2f}x | "
          f"shared {cs:2d}/20, mean {np.mean(ms):4.2f}x, max {np.max(ms):4.2f}x")
