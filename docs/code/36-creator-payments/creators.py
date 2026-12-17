"""Paper 36, Paying Creators by the Minute: computations.

1. Settlement interval and minimum exposure on each rail (Prop 1).
2. Flow-protocol cost per change of recipient against dwell time (Prop 1b).
3. Metering vs bundling with mental transaction cost (Prop 2; Bakos-Brynjolfsson setting).
4. Pro-rata vs user-centric payout, and streaming-fraud profitability (Prop 3).
All inputs are cited in the paper; illustrative parameters are labelled.
"""
import numpy as np

print("=== 1. Settlement interval: fee share <= s needs accrued amount rT >= f/(s - rho) ===")
s = 0.10
BTC = 47_300.0           # USD, 9 Dec 2026 (paper 31)
sat = BTC / 1e8
rails = {
    # name: (fixed fee f in USD, proportional rho)
    "US card ($0.30 + 2.9%)": (0.30, 0.029),
    "Ethereum L1 transfer (~$0.035)": (0.035, 0.0),
    "Base stablecoin + facilitator (~$0.002)": (0.002, 0.0),
    "Base stablecoin (~$0.001)": (0.001, 0.0),
    "Solana stablecoin (~$0.00025)": (0.00025, 0.0),
    "Lightning, 3 hops (1 sat base + 143 ppm each)": (3 * 1 * sat, 3 * 143e-6),
}
streams = {
    "music, $0.004 per 200 s play": 0.004 / 200,
    "podcast, 10 sats/min (illustrative)": 10 * sat / 60,
    "news, $0.25 per 4-min article": 0.25 / 240,
    "subscription-equivalent, $10/month over 30 h use": 10 / (30 * 3600),
}
print(f"sat = ${sat:.6f}")
for rn, (f, rho) in rails.items():
    floor = f / (s - rho)
    print(f"\n{rn}: min accrued amount (fee floor) = ${floor:.4f}")
    for sn, r in streams.items():
        T = floor / r
        print(f"   {sn:52s} r=${r*3600:.4f}/h  settle every {T/60:10.1f} min ({T/3600:8.2f} h)")

print("\n=== 1b. Flow protocol: one transaction per change of recipient ===")
print("Fixed fee per switch must be <= (s - rho) * r * dwell")
for sn, r, dwell in [("music track, 200 s", 0.004/200, 200),
                     ("podcast episode, 45 min", 10*sat/60, 2700),
                     ("monthly patronage, 30 days", 5/(30*86400), 30*86400)]:
    cap = s * r * dwell
    ok = [rn.split(" (")[0] for rn, (f, rho) in rails.items() if rho < s and f <= (s - rho) * r * dwell]
    print(f"{sn:28s} value per dwell ${r*dwell:.5f}; max fee per switch ${cap:.6f}; rails that pass: {ok}")
# Superfluid buffer: 4 hours of flow locked
for sn, r in streams.items():
    print(f"Superfluid 4h buffer for {sn}: ${4*3600*r:.4f}")

print("\n=== 2. Metering vs bundling (N goods, zero marginal cost) ===")
rng = np.random.default_rng(36)
def market(N, m, n=20000, dist="uniform"):
    if dist == "uniform":
        v = rng.uniform(0, 1, size=(n, N))
    else:  # lognormal, mean 0.5
        v = rng.lognormal(mean=np.log(0.5) - 0.5, sigma=1.0, size=(n, N))
    # metered: best single per-item price, consumer buys item if v - p - m > 0
    ps = np.linspace(0.01, 2.0, 200)
    revs = [(p * ((v - p - m) > 0).sum()) / n for p in ps]
    i = int(np.argmax(revs)); p = ps[i]
    buy = (v - p - m) > 0
    rev_m = revs[i]
    cs_m = ((v - p - m) * buy).sum() / n
    use_m = buy.sum() / n
    # bundle: one price P for all N, no per-item decision
    tot = v.sum(axis=1)
    Ps = np.quantile(tot, np.linspace(0.001, 0.999, 400))
    brevs = [P * (tot > P).mean() for P in Ps]
    j = int(np.argmax(brevs)); P = Ps[j]
    take = tot > P
    rev_b = brevs[j]
    cs_b = ((tot - P) * take).sum() / n
    use_b = (take[:, None] * (v > 0)).sum() / n  # subscriber consumes every item of positive value
    first_best = tot.mean()
    return dict(p=p, rev_m=rev_m, cs_m=cs_m, use_m=use_m, P=P, rev_b=rev_b, cs_b=cs_b,
                use_b=use_b, fb=first_best, part_b=take.mean())
for dist in ["uniform", "lognormal"]:
    print(f"-- valuations {dist}, per item mean 0.5 --")
    for N in [1, 10, 100, 1000]:
        for m in [0.0, 0.1]:
            nn = 20000 if N <= 100 else 2000
            r = market(N, m, n=nn, dist=dist)
            print(f"N={N:5d} m={m:.1f}: metered p={r['p']:.2f} rev/fb={r['rev_m']/r['fb']:.3f} "
                  f"welfare/fb={(r['rev_m']+r['cs_m'])/r['fb']:.3f} | bundle rev/fb={r['rev_b']/r['fb']:.3f} "
                  f"welfare/fb={(r['rev_b']+r['cs_b'])/r['fb']:.3f} part={r['part_b']:.3f} "
                  f"| usage bundle/metered={r['use_b']/max(r['use_m'],1e-9):.2f}")

print("\n=== 2b. Niche buyer: values only k of N items (others 0) ===")
def niche(N, k, m, n=20000):
    v = np.zeros((n, N))
    for i in range(n):
        idx = rng.choice(N, size=k, replace=False)
        v[i, idx] = rng.uniform(0, 1, size=k)
    return v
for N, k in [(100, 5), (100, 50), (1000, 10)]:
    v = niche(N, k, 0.0, n=4000)
    for m in [0.0, 0.05]:
        ps = np.linspace(0.01, 1.0, 100)
        revs = [(p * ((v - p - m) > 0).sum()) / len(v) for p in ps]
        rm = max(revs)
        tot = v.sum(axis=1)
        Ps = np.quantile(tot, np.linspace(0.001, 0.999, 400))
        rb = max(P * (tot > P).mean() for P in Ps)
        print(f"N={N} k={k} m={m}: metered rev {rm:.3f}, bundle rev {rb:.3f}, ratio bundle/metered {rb/rm:.2f}, first best {tot.mean():.3f}")

print("\n=== 3. Pro-rata vs user-centric payout ===")
rng = np.random.default_rng(3636)
U, A = 100_000, 20_000
price, share = 10.0, 0.70
pool_per_user = price * share
pop = 1 / np.arange(1, A + 1) ** 1.0; pop /= pop.sum()
genre_top = np.arange(A) < 2000  # 'mainstream' head
def run(kappa, sigma=1.0, seed=0):
    r_ = np.random.default_rng(seed)
    vol = r_.lognormal(np.log(600) - sigma**2/2, sigma, U)  # monthly plays, mean 600 (illustrative)
    z = (np.log(vol) - np.log(vol).mean()) / np.log(vol).std()
    tilt = np.clip(0.5 + 0.25 * kappa * z, 0.05, 0.95)   # share of a user's plays to the head
    head_p = pop * genre_top; head_p /= head_p.sum()
    tail_p = pop * ~genre_top; tail_p /= tail_p.sum()
    plays = (vol * tilt).sum() * head_p + (vol * (1 - tilt)).sum() * tail_p
    pr = pool_per_user * U * plays / plays.sum()
    uc = (pool_per_user * tilt).sum() * head_p + (pool_per_user * (1 - tilt)).sum() * tail_p
    order = np.argsort(-pr)
    t10 = uc[order[:10]].sum() / pr[order[:10]].sum() - 1
    moved = np.clip(uc - pr, 0, None).sum() / pr.sum()
    beyond = (uc[order[10000:]] - pr[order[10000:]]).mean() / pr[order[10000:]].mean()
    return t10, moved, beyond
# calibrate kappa to CNM's top-10 change: -12.5% (Spotify data) and -17.2% (Deezer data)
def solve(target):
    lo, hi = 0.0, 3.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if run(mid)[0] > target: lo = mid
        else: hi = mid
    return (lo + hi) / 2
for kappa in [0.0, 0.25, 0.5, 1.0]:
    t10, moved, beyond = run(kappa)
    print(f"kappa={kappa:.2f}: top-10 change {100*t10:+.1f}%, share of pool that moves {100*moved:.1f}%, mean change for artists ranked >10,000 {100*beyond:+.1f}%")
for target, label in [(-0.125, "CNM Spotify -12.5%"), (-0.172, "CNM Deezer -17.2%")]:
    kappa = solve(target)
    res = [run(kappa, seed=k) for k in range(5)]
    t10 = np.median([x[0] for x in res]); moved = np.median([x[1] for x in res]); beyond = np.median([x[2] for x in res])
    print(f"calibrated to {label}: kappa={kappa:.3f}; median over 5 draws: top-10 {100*t10:+.1f}%, pool moved {100*moved:.1f}%, ranked >10,000 {100*beyond:+.1f}%")
print("Note: in this toy, every head artist outranks every tail artist, so 'ranked >10,000' is tail-only;")
print("CNM's absolute per-artist gain beyond rank 10,000 was 'a few euros a year' because those artists' base is tiny.")

print("\n=== 3b. Streaming fraud: account paying c, streaming S plays/month ===")
c = 11.0  # USD/month premium (illustrative)
per_stream = 0.004
for S in [500, 2000, 12_960]:
    gain_pr = S * per_stream
    gain_uc = share * c
    print(f"S={S:6d}: pro-rata gain ${gain_pr:7.2f} vs cost ${c:.2f} -> {'profit' if gain_pr > c else 'loss'}; "
          f"user-centric gain <= ${gain_uc:.2f} -> loss always")
print(f"Pro-rata break-even plays/month at $0.004: {c/per_stream:.0f}  (24/7 bot: {30*86400/200:.0f})")
