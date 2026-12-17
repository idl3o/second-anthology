"""Paper 12, Contagion in Composable Finance.
A. Liquidation spiral: one collateral asset, one lending market, liquidations sold into a constant-product pool.
   Market-price oracle vs a hard peg (oracle fixed at par).
B. Looping: exposure and loss per unit of equity when a collateral token is re-lent at loan-to-value l.
C. A stylised dependency graph of DeFi assets, issuers, lenders and oracles: single-node failures, cascades with buffers.
Run: python3 contagion.py > output.txt"""
import numpy as np

print("=" * 78)
print("A. LIQUIDATION SPIRAL vs ORACLE DESIGN")
def spiral(shock, depth, oracle="market", n=4000, collat=1.0, lt=0.8, bonus=0.05, fundamental=None, seed=12, close=0.5, hf_mu=1.6, hf_sd=0.3, steps=1):
    """n borrowers, total collateral `collat` (units of the asset, price 1 before the shock), health factors
    lognormal (median hf_mu, log-sd hf_sd). Liquidation threshold lt. Close factor `close` (Aave-style 50%; 100% below HF 0.95). Liquidators repay debt, seize collateral*(1+bonus) and sell
    it into a constant-product pool with `depth` units of the asset (and depth units of the stablecoin).
    oracle='market': liquidations use the pool price. oracle='peg': the oracle reports 1 always.
    fundamental: true value of the asset after the shock (for bad-debt accounting); default = market price."""
    rng = np.random.default_rng(seed)
    hf = 1.05 + np.exp(rng.normal(np.log(hf_mu - 1.05), 2 * hf_sd, n))   # every position healthy (HF >= 1.05) at the start
    c = np.full(n, collat / n)                 # collateral units
    d = c * lt / hf                            # debt in stablecoin
    x, y = depth, depth                        # pool: x asset, y stable
    # exogenous shock: someone sells into the pool until price = 1 - shock
    sold_total = 0.0; bad_liq = 0.0
    step_factor = (1 - shock) ** (1.0 / steps)   # exogenous selling in `steps` equal proportional steps
    for st in range(steps):
      kk = x * y; p_new = (y / x) * step_factor
      x = np.sqrt(kk / p_new); y = np.sqrt(kk * p_new)
      for it in range(500):
          p = y / x
          po = p if oracle == "market" else 1.0
          liq = (c * po * lt < d) & (c > 0)
          if not liq.any(): break
          hf_now = c[liq] * po * lt / d[liq]
          cf = np.where(hf_now < 0.95, 1.0, close)
          repay = d[liq] * cf
          seize = np.minimum(c[liq], repay * (1 + bonus) / po)
          repaid = seize * po / (1 + bonus)            # liquidator repays only what the seized collateral covers
          short = np.where(seize >= c[liq] - 1e-15, d[liq] - repaid, 0.0)   # collateral exhausted: remainder is bad debt
          bad_liq += short.sum()
          c[liq] -= seize; d[liq] = np.where(short > 0, 0.0, d[liq] - repaid)
          q = seize.sum(); sold_total += q
          k = x * y; x += q; y = k / x
    p = y / x
    v = p if fundamental is None else fundamental
    bad = np.maximum(0, d - c * v).sum() + bad_liq
    total_debt0 = (np.full(n, collat / n) * lt / hf).sum()
    return dict(price=p, sold=sold_total, bad=bad / total_debt0, rounds=it)

print("  Collateral 1.0 (units), threshold 0.8, bonus 5%, close factor 50%, health factors 1.05 + lognormal excess (median HF 1.6, log-sd 0.6 on the excess).")
print("  Depth = asset reserve of the pool liquidators sell into, relative to total collateral.")
for depth in (10.0, 5.0, 2.0, 1.0, 0.5, 0.25):
    row = []
    for shock in (0.1, 0.2, 0.3):
        r = spiral(shock, depth)
        row.append(f"shock {shock:.0%}: final fall {1-r['price']:5.1%} (sold {r['sold']:.2f}, bad debt {r['bad']:5.1%})")
    print(f"  depth {depth:4.2f} | " + " | ".join(row))
print("  Amplification = final fall / initial shock:")
for depth in (10.0, 5.0, 2.0, 1.0, 0.5, 0.25):
    print(f"   depth {depth:4.2f}: " + "  ".join(f"{(1-spiral(s, depth)['price'])/s:4.2f}x" for s in (0.1, 0.2, 0.3)))
print("  Spiral threshold for a 20% shock, by depth")
for d_ in (20, 10, 5, 3, 2.5, 2, 1.5, 1):
    r = spiral(0.2, float(d_)); print(f"   depth {d_:>4}: amplification {(1-r['price'])/0.2:5.2f}x, bad debt {r['bad']:5.1%}")
# local gain: selling q into a constant-product pool with asset reserve x moves price by ~ -2q/x (relative).
# s(p) = collateral (units) that must be sold per unit relative fall in price, at price p, from static liquidation.
def sold_static(p, n=4000, lt=0.8, bonus=0.05, seed=12, hf_mu=1.6, hf_sd=0.3):
    rng = np.random.default_rng(seed)
    hf = 1.05 + np.exp(rng.normal(np.log(hf_mu - 1.05), 2 * hf_sd, n)); c = np.full(n, 1.0 / n); d = c * lt / hf
    under = c * p * lt < d
    # first liquidation round only (close factor 50%, or 100% below 0.95)
    hf_now = c[under] * p * lt / d[under]; cf = np.where(hf_now < 0.95, 1.0, 0.5)
    return np.minimum(c[under], d[under] * cf * (1 + bonus) / p).sum()
ps = np.linspace(1.0, 0.5, 501); q = np.array([sold_static(p) for p in ps])
sp = -np.gradient(q, np.log(ps))            # units sold per unit fall in log price
print("  Static liquidation curve: collateral sold per unit fall in log price, s(p); runaway where 2*s(p)/depth > 1")
for p_ in (0.95, 0.9, 0.85, 0.8, 0.75, 0.7, 0.6):
    i = np.argmin(abs(ps - p_)); print(f"   p={p_:.2f}: s = {sp[i]:5.2f}  -> critical depth 2s = {2*sp[i]:5.2f}")
print(f"   max over p in [0.7, 1]: critical depth {2*sp[ps>=0.7].max():.2f}")
print("  Note: D is the pool's asset reserve BEFORE the shock; after an outside sale to price p it is D/sqrt(p),")
print("  so the runaway condition in terms of pre-shock depth is D < 2 s(p) sqrt(p).")
for p_ in (0.8, 0.75, 0.7):
    i = np.argmin(abs(ps - p_)); print(f"   p={p_:.2f}: critical pre-shock depth 2 s sqrt(p) = {2*sp[i]*np.sqrt(p_):.2f}")
rng = np.random.default_rng(12); hf0 = 1.05 + np.exp(rng.normal(np.log(0.55), 0.6, 4000))
print(f"  Lowest starting health factor: {hf0.min():.3f} -> first liquidation below price {1/hf0.min():.3f}")
print("  Hard peg (oracle reports par) when the asset's true value falls (no liquidations happen):")
for fund in (0.97, 0.9, 0.75, 0.5, 0.26):
    r = spiral(0.0, 1.0, oracle="peg", fundamental=fund)
    print(f"   true value {fund:.2f}: liquidations sold {r['sold']:.2f}; bad debt {r['bad']:5.1%} of debt")
print("  Same falls with a market oracle and deep liquidity (depth 10), losses valued at the TRUE value:")
for fund in (0.97, 0.9, 0.75, 0.5, 0.26):
    r1 = spiral(1 - fund, 10.0, fundamental=fund); r20 = spiral(1 - fund, 10.0, fundamental=fund, steps=20)
    print(f"   fall to {fund:.2f}: one-step jump bad debt {r1['bad']:5.1%}; gradual (20 steps) bad debt {r20['bad']:5.1%}")
print("  Market oracle, thin liquidity (depth 1), true value as above, gradual fall (20 steps):")
for fund in (0.9, 0.75, 0.5):
    r = spiral(1 - fund, 1.0, fundamental=fund, steps=20)
    print(f"   true value {fund:.2f}: final pool price {r['price']:.3f}; bad debt at true value {r['bad']:5.1%}")

print("=" * 78)
print("B. LOOPING: deposit, borrow at loan-to-value l, buy more collateral, redeposit (to the limit)")
print("  Gross exposure per $1 of equity = 1/(1-l); lender loss per $1 of loans if collateral falls to v: max(0, 1 - v/l)")
for l in (0.5, 0.75, 0.8, 0.9, 0.93):
    e = 1 / (1 - l)
    losses = "  ".join(f"v={v:.2f}: {max(0, 1 - v / l):5.1%}" for v in (0.95, 0.9, 0.75, 0.26))
    print(f"  l={l:.2f}: exposure {e:5.1f}x; equity wiped at a fall of {1-l:.0%}; lender loss {losses}")
print(f"  Stream/xUSD (community estimate): backing $170M vs liabilities $530M -> backing ratio {170/530:.2f} "
      f"(liabilities/backing {530/170:.1f}x); traded low 0.26")

print("=" * 78)
print("C. DEPENDENCY GRAPH (stylised, $bn; anchors sourced in the paper, others illustrative)")
# node: buffer (loss it can absorb before failing, $bn)
nodes = {
    "USDC": 3.0, "USDT": 7.0, "USDe": 0.6, "stETH": 1.0, "ChainlinkETH": 0.0, "Aave": 0.5, "Morpho_vaults": 0.05,
    "Euler_vaults": 0.03, "Sky_USDS": 1.0, "Pendle_PT": 0.0, "Curve_pools": 0.0, "xUSD": 0.0, "deUSD": 0.01,
    "Curator_A": 0.005, "Binance_margin": 1.0,
}
# edges (source -> exposed, exposure $bn, kind): if source fails, exposed loses exposure * LGD(kind)
edges = [
    ("USDC", "Aave", 4.0, "collateral"), ("USDT", "Aave", 3.0, "collateral"), ("USDC", "Sky_USDS", 2.0, "backing"),
    ("USDC", "USDe", 1.0, "backing"), ("USDT", "USDe", 1.5, "backing"), ("stETH", "Aave", 6.0, "collateral"),
    ("USDe", "Aave", 2.4, "collateral"), ("USDe", "Pendle_PT", 4.2, "underlying"), ("Pendle_PT", "Aave", 4.2, "collateral"),
    ("USDe", "Binance_margin", 1.0, "collateral"), ("ChainlinkETH", "Aave", 8.0, "oracle"),
    ("ChainlinkETH", "Morpho_vaults", 1.0, "oracle"), ("USDC", "Morpho_vaults", 2.0, "collateral"),
    ("xUSD", "Curator_A", 0.124, "collateral"), ("xUSD", "deUSD", 0.068, "backing"), ("deUSD", "Euler_vaults", 0.05, "collateral"),
    ("xUSD", "Euler_vaults", 0.04, "collateral"), ("xUSD", "Morpho_vaults", 0.06, "collateral"),
    ("Curve_pools", "Aave", 0.5, "liquidity"), ("Sky_USDS", "Aave", 1.0, "collateral"),
]
LGD = {"collateral": 0.25, "backing": 0.6, "underlying": 0.6, "oracle": 0.1, "liquidity": 0.1}
print("  Loss given failure by link: " + ", ".join(f"{k} {v:.0%}" for k, v in LGD.items()))
def cascade(start):
    failed = {start}; loss = {n: 0.0 for n in nodes}; frontier = [start]; depth = {start: 0}
    while frontier:
        nxt = []
        for s in frontier:
            for (a, b, x, kind) in edges:
                if a == s and b not in failed:
                    loss[b] += x * LGD[kind]
                    if loss[b] > nodes[b]:
                        failed.add(b); nxt.append(b); depth[b] = depth[s] + 1
        frontier = nxt
    direct = sum(x * LGD[k] for (a, b, x, k) in edges if a == start)
    return failed, sum(loss.values()), direct, max(depth.values())
res = []
for n in nodes:
    f, tot, direct, dmax = cascade(n)
    res.append((tot, n, len(f) - 1, direct, dmax, sorted(f - {n})))
res.sort(reverse=True)
for tot, n, k, direct, dmax, f in res:
    if tot == 0: continue
    print(f"  {n:15s} losses {tot:6.2f} (direct {direct:5.2f}), further failures {k}, longest path {dmax}: {', '.join(f) if f else '-'}")
print("  Sensitivity: halve every buffer")
for n in list(nodes): nodes[n] *= 0.5
for n in ("USDe", "stETH", "xUSD", "ChainlinkETH", "USDC"):
    f, tot, direct, dmax = cascade(n)
    print(f"  {n:15s} losses {tot:6.2f}, further failures {len(f)-1}: {', '.join(sorted(f - {n})) or '-'}")
