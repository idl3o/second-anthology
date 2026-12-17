"""
Companion synthesis code: "The Gain That Shows" (The Second Anthology, C1).
Reads the Goodhart-asymptotic (G1), personhood (S1) and bot-complexity (G2)
lines together. numpy + math only, seeded. Run:  python3 -I synth.py > output.txt

C1  Prop. 1: excess value per opportunity never exceeds the total variation
    distance between bot and human records. Checked on G2's per-opportunity
    model (react w.p. r, lognormal latency sigma 0.5, field takes the
    opportunity after Exp(12 s)), by numerical integration.
C2  Prop. 2: opportunities needed by a test on mean payoff that knows only the
    human rate (0/1 payoffs, size 1%, power 90%), and the excess extracted
    before detection. Exact binomial tails below 20,000, normal approx above.
C3  Prop. 4: the heterogeneity floor. Honest thresholds simulated; bot power
    by normal approximation with continuity correction.
C4  Prop. 2(b): worst-case excess per identity against lifetime T.
C5  Prop. 5: planted interventions against a copier in a slow world.
C6  Prop. 3: the bot's best edge against an identity price, under a
    sequential test on mean payoff.
"""
import math
import numpy as np

FIELD = 12.0                 # field capture time ~ Exp(mean 12 s), as in G2
H_R, H_M, SIG = 0.3, 6.0, 0.5  # human: reacts w.p. 0.3, lognormal latency median 6 s


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def lognorm_pdf(x, m, s):
    return np.exp(-(np.log(x / m)) ** 2 / (2 * s * s)) / (x * s * math.sqrt(2 * math.pi))


XS = np.exp(np.linspace(math.log(0.01), math.log(500.0), 200001))
DX = np.gradient(XS)


def value(r, m, s=SIG):
    """expected value per opportunity: r * E[exp(-latency/FIELD)]"""
    return r * float(np.sum(lognorm_pdf(XS, m, s) * np.exp(-XS / FIELD) * DX))


def tv(r1, m1, r2, m2, s=SIG):
    """total variation between records (reacted?, latency)"""
    no_react = abs((1 - r1) - (1 - r2))
    cont = float(np.sum(np.abs(r1 * lognorm_pdf(XS, m1, s) - r2 * lognorm_pdf(XS, m2, s)) * DX))
    return 0.5 * (no_react + cont)


def bc(r1, m1, r2, m2, s=SIG):
    """Bhattacharyya coefficient between the two records"""
    disc = math.sqrt((1 - r1) * (1 - r2))
    cont = float(np.sum(np.sqrt(r1 * lognorm_pdf(XS, m1, s) * r2 * lognorm_pdf(XS, m2, s)) * DX))
    return disc + cont


def c1():
    print("=" * 78)
    print("C1. Excess value per opportunity against TV distance (Prop. 1: dv <= TV)")
    print("    value = r * E[exp(-latency/12)]; human r 0.3, median 6 s, sigma 0.5\n")
    vh = value(H_R, H_M)
    print(f"  human value per opportunity: {vh:.4f}\n")
    print(f"  {'bot r':>6} {'median s':>9} {'value':>7} {'dv':>8} {'TV':>7} {'dv/TV':>6} {'BC':>7}")
    worst = 0.0
    for r in (0.3, 0.4, 0.6, 1.0):
        for m in (0.3, 1.0, 3.0, 4.5, 6.0, 9.0):
            v = value(r, m)
            t = tv(r, m, H_R, H_M)
            b = bc(r, m, H_R, H_M)
            ratio = abs(v - vh) / t if t > 1e-9 else float("nan")
            if t > 1e-9:
                worst = max(worst, ratio)
            print(f"  {r:6.1f} {m:9.1f} {v:7.4f} {v - vh:+8.4f} {t:7.4f} {ratio:6.3f} {b:7.4f}")
    print(f"\n  largest dv/TV over the grid: {worst:.3f} (bound says <= 1)")
    # a mimic that matches the record has dv = 0 exactly
    print(f"  exact mimic (r 0.3, 6 s): dv = {value(0.3, 6.0) - vh:+.2e}, TV = {tv(0.3, 6.0, H_R, H_M):.2e}")


def binom_sf(k, n, p):
    """P[Bin(n,p) >= k], computed in log space"""
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    ks = np.arange(k, n + 1)
    lg = (np.array([math.lgamma(n + 1)]) - np.vectorize(math.lgamma)(ks + 1)
          - np.vectorize(math.lgamma)(n - ks + 1) + ks * math.log(p) + (n - ks) * math.log1p(-p))
    mx = lg.max()
    return float(math.exp(mx) * np.sum(np.exp(lg - mx)))


def n_normal(p0, p1, za=2.3263, zb=1.2816):
    return int(math.ceil(((za * math.sqrt(p0 * (1 - p0)) + zb * math.sqrt(p1 * (1 - p1))) / (p1 - p0)) ** 2))


def n_needed(p0, p1, alpha=0.01, power=0.9, nmax=2_000_000):
    if n_normal(p0, p1) > 20000:      # exact sums get slow; normal approximation is accurate here
        return n_normal(p0, p1)
    """smallest n (searched on a geometric grid then bisected) for a one-sided
    fixed-n binomial test with size <= alpha and power >= power"""
    def ok(n):
        # threshold k: smallest k with P0[X>=k] <= alpha (normal start, exact adjust)
        k = int(math.ceil(n * p0 + 2.326 * math.sqrt(n * p0 * (1 - p0))))
        while k > 0 and binom_sf(k - 1, n, p0) <= alpha:
            k -= 1
        while binom_sf(k, n, p0) > alpha:
            k += 1
        return binom_sf(k, n, p1) >= power
    lo, hi = 1, 2
    while not ok(hi):
        lo, hi = hi, hi * 2
        if hi > nmax:
            return None
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid
    return hi


def c2():
    print("=" * 78)
    print("C2. Observation as a security parameter (Prop. 2)")
    print("    one-sided exact binomial test on value per opportunity, knowing only the")
    print("    human rate v_h; size 1%, power 90%. Value per opportunity is 0/1.\n")
    vh = 0.177
    print(f"  v_h = {vh}")
    print(f"  {'excess dv':>10} {'n needed':>10} {'n*dv^2':>8} {'excess before':>14} {'Hoeffding n':>12}")
    print(f"  {'':>10} {'':>10} {'':>8} {'detection n*dv':>14} {'(bound)':>12}")
    for dv in (0.4, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005):
        n = n_needed(vh, vh + dv)
        # Hoeffding: size and miss both <= exp(-n dv^2 / 2) with midpoint threshold;
        # need exp(-n dv^2/2) <= 0.01 -> n = 2 ln(100)/dv^2
        nh = 2 * math.log(100) / dv ** 2
        print(f"  {dv:10.3f} {n:10d} {n * dv * dv:8.2f} {n * dv:14.1f} {nh:12.0f}")
    print("\n  n*dv^2 is roughly constant (n ~ 1/dv^2), so the excess a bot extracts")
    print("  before a 90%-power detection, n*dv, grows like 1/dv.")


def c3():
    print("=" * 78)
    print("C3. The heterogeneity floor (Prop. 4)")
    print("    honest accounts differ in skill: per-account rate v_i ~ Beta with mean 0.177")
    print("    and sd s_skill. Threshold = 99th percentile of honest account means after n")
    print("    opportunities (1% of honest accounts flagged). Entry: bot excess dv caught")
    print("    with 90% probability (smallest dv on a 0.001 grid), by n. 20,000 honest")
    print("    accounts simulated per cell, seed 7.\n")
    rng = np.random.default_rng(7)
    vh = 0.177
    ns = (50, 200, 1000, 5000, 20000, 100000)
    print(f"  {'s_skill':>8} " + " ".join(f"{'n=' + str(n):>9}" for n in ns) + f" {'n->inf: z99*s':>14}")
    for s in (0.0, 0.01, 0.03, 0.06):
        row = []
        if s > 0:
            k = vh * (1 - vh) / s ** 2 - 1
            a, b = vh * k, (1 - vh) * k
        for n in ns:
            if s > 0:
                vi = rng.beta(a, b, 20000)
            else:
                vi = np.full(20000, vh)
            means = rng.binomial(n, vi) / n
            thr = np.quantile(means, 0.99)
            # bot: fixed rate vh + dv (bots are homogeneous; the operator picks dv)
            found = None
            for dv in np.arange(0.001, 0.5, 0.001):
                p = vh + dv
                # P[bot mean > thr] by normal approx with continuity
                z = (thr + 0.5 / n - p) / math.sqrt(p * (1 - p) / n)
                if 1 - phi(z) >= 0.9:
                    found = dv
                    break
            row.append(found)
        floor = 2.326 * s
        print(f"  {s:8.3f} " + " ".join(f"{x:9.3f}" for x in row) + f" {floor:14.3f}")
    print("\n  with s_skill = 0 the detectable excess keeps falling like 1/sqrt(n);")
    print("  with any spread it stalls near the 99th percentile of honest skill:")
    print("  a bot that earns no more than the best 1% of humans is never flagged.")


def c4():
    print("=" * 78)
    print("C4. Worst-case undetected excess per identity, by lifetime (Prop. 2(b))")
    print("    attacker picks dv to maximise excess extracted before a 90%-power flag,")
    print("    capped by lifetime: E(dv) = dv * min(T, n*(dv)); homogeneous humans, v_h 0.177.\n")
    vh = 0.177
    grid = np.unique(np.round(np.exp(np.linspace(math.log(0.0005), math.log(0.6), 80)), 4))
    nstar = {dv: n_needed(vh, min(vh + dv, 0.999)) for dv in grid}
    print(f"  {'lifetime T':>11} {'worst dv':>9} {'excess':>8} {'C=n*dv^2':>9} {'sqrt(C*T)':>10}")
    for T in (100, 1000, 10000, 100000, 1000000):
        best = max(grid, key=lambda d: d * min(T, nstar[d]))
        e = best * min(T, nstar[best])
        cc = nstar[best] * best * best
        print(f"  {T:11d} {best:9.4f} {e:8.1f} {cc:9.2f} {math.sqrt(cc * T):10.1f}")
    print("\n  the worst case grows like sqrt(T): re-scoring windows of length W turn a")
    print("  lifetime T into T/W windows, but the excess before each flag is only lost if")
    print("  a flag ends the identity. Without a burn, windows do not help.")


def c5():
    print("=" * 78)
    print("C5. Planted interventions against a copier in a slow world (Prop. 5)")
    print("    16 honest validators see truth + N(0,1) noise; truth drifts by s per epoch;")
    print("    commit-reveal with lag 1; the copier submits last epoch's consensus.")
    print("    In a random 10% of epochs (30 of 300) the designer adds a fresh shock")
    print("    delta ~ N(0, d^2) to the truth (an intervention it knows, which persists).")
    print("    Agreement = mean squared distance to consensus on ordinary epochs.")
    print("    Canary score = mean squared error against the designer's truth on shocked")
    print("    epochs. AUC = P(copier canary error > honest). 64 runs, seed 11.\n")
    rng = np.random.default_rng(11)
    N, E, R = 16, 300, 64
    print(f"  {'s':>5} {'d':>4} {'agreement h / c':>17} {'canary err h / c':>18} {'AUC':>6} {'AUC, shocks visible':>20}")
    for d in (1.0, 2.0):
        for s in (0.1, 0.25, 0.5):
            ag_h, ag_c, hs, cs, cs_vis = [], [], [], [], []
            for _ in range(R):
                is_can = np.zeros(E, bool)
                is_can[rng.choice(np.arange(1, E), 30, replace=False)] = True
                steps = rng.normal(0, s, E) + is_can * rng.normal(0, d, E)
                truth = np.cumsum(steps)
                obs = truth[None, :] + rng.normal(0, 1, (N, E))
                cons = obs.mean(0)
                copier = np.concatenate([[0.0], cons[:-1]])
                # a copier that can see which epochs are shocked works honestly on those only
                copier_vis = np.where(is_can, truth + rng.normal(0, 1, E), copier)
                m = ~is_can
                m[0] = False
                ag_h.append(np.mean((obs[0, m] - cons[m]) ** 2))
                ag_c.append(np.mean((copier[m] - cons[m]) ** 2))
                hs.append(np.mean((obs[0, is_can] - truth[is_can]) ** 2))
                cs.append(np.mean((copier[is_can] - truth[is_can]) ** 2))
                cs_vis.append(np.mean((copier_vis[is_can] - truth[is_can]) ** 2))
            hs, cs, cs_vis = map(np.array, (hs, cs, cs_vis))
            auc = np.mean(cs[:, None] > hs[None, :])
            auc_v = np.mean(cs_vis[:, None] > hs[None, :])
            print(f"  {s:5.2f} {d:4.1f} {np.mean(ag_h):7.3f} / {np.mean(ag_c):<7.3f} {np.mean(hs):8.2f} / {np.mean(cs):<7.2f} {auc:6.2f} {auc_v:20.2f}")
    print("\n  agreement scoring prefers the copier in all these slow worlds (G1 Prop. 7);")
    print("  scoring on the designer's interventions separates them, unless the copier")
    print("  can tell which epochs were intervened on (then AUC ~0.5).")


def c6():
    print("=" * 78)
    print("C6. Identity price against the bot's chosen edge (Prop. 3)")
    print("    sequential test on value per opportunity, checkpoints n_j = 16*2^j, size")
    print("    alpha_j = 1%/2^(j+1) (total size <= 1%), exact binomial thresholds for v_h 0.177.")
    print("    A flagged identity is lost; a new one costs c opportunity-values. The bot picks")
    print("    its edge dv to maximise profit per opportunity: (dv*E[N] - c)/E[N], N = opportunities")
    print("    until flagged (lifetime cap 2^24). 2,000 identities per dv, seed 13.\n")
    rng = np.random.default_rng(13)
    vh = 0.177
    J = 20
    cps = [16 * 2 ** j for j in range(J + 1)]
    ks = []
    for j, n in enumerate(cps):
        a = 0.01 / 2 ** (j + 1)
        if n <= 20000:
            k = int(math.ceil(n * vh + 3 * math.sqrt(n * vh * (1 - vh))))
            while k > 0 and binom_sf(k - 1, n, vh) <= a:
                k -= 1
            while binom_sf(k, n, vh) > a:
                k += 1
        else:
            # normal quantile by bisection on the tail
            lo, hi = 0.0, 10.0
            for _ in range(60):
                mid = (lo + hi) / 2
                if 1 - phi(mid) > a:
                    lo = mid
                else:
                    hi = mid
            k = int(math.ceil(n * vh + hi * math.sqrt(n * vh * (1 - vh)) + 0.5))
        ks.append(k)

    def run(p, m=2000):
        cnt = np.zeros(m, np.int64)
        flag_at = np.full(m, float(cps[-1]))
        alive = np.ones(m, bool)
        prev = 0
        for n, k in zip(cps, ks):
            cnt[alive] += rng.binomial(n - prev, p, alive.sum())
            hit = alive & (cnt >= k)
            flag_at[hit] = n
            alive &= ~hit
            prev = n
        return flag_at, 1 - alive.mean()

    _, honest_flag = run(vh, 20000)
    print(f"  honest identities ever flagged (lifetime cap): {honest_flag:.4f}\n")
    dvs = np.exp(np.linspace(math.log(0.002), math.log(0.6), 45))
    stats = {}
    for dv in dvs:
        fa, pf = run(min(vh + dv, 0.999))
        stats[dv] = (fa.mean(), pf)
    print(f"  {'identity c':>10} {'best dv':>8} {'E[N]':>10} {'excess/id':>10} {'profit/opp':>11} {'c*profit':>9}")
    for c in (1, 3, 10, 30, 100, 300, 1000):
        best = max(dvs, key=lambda d: d - c / stats[d][0])
        en = stats[best][0]
        prof = best - c / en
        print(f"  {c:10d} {best:8.4f} {en:10.0f} {best * en:10.1f} {prof:11.5f} {c * prof:9.2f}")
    print("\n  for a fixed edge, a high enough identity price makes rotation unprofitable;")
    print("  but the bot chooses its edge, lowers it, and keeps a positive profit rate that")
    print("  falls roughly as 1/c (c*profit roughly constant): identity price buys a rate,")
    print("  not a wall.")


if __name__ == "__main__":
    c1()
    c2()
    c3()
    c4()
    c5()
    c6()
