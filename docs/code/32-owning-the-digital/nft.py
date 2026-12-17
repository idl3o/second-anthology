"""Paper 32, Owning the Digital: investigation script (numpy only).
Sales and royalty data set against four claims made for NFTs.
1. Market record (CryptoSlam annual totals; weekly run rate Nov 2026).
2. Wash trading: organic vs reported volume (CoinGecko/Footprint, Jan 2022 and Feb 2023).
3. Royalty ceiling: creator income <= r * secondary volume (Prop 1).
4. Concentration of royalties: Zipf fit to Galaxy's top-10 and top-482 shares (Prop 2).
5. Layers of what a buyer holds: token, pointer, licence, service (Prop 3, illustrative)."""
import numpy as np

print("=" * 72); print("1. Market record (CryptoSlam, all chains, USD bn)"); print("=" * 72)
annual = {2021: 15.7, 2022: 23.7, 2023: 8.7, 2024: 8.83, 2025: 5.6}
for y, v in annual.items():
    print(f"  {y}: ${v:5.2f}bn")
wk = 30.4e6; buyers = 141_014; avg = 51.94
run = wk * 52
print(f"  Week to 28 Nov 2026: ${wk/1e6:.1f}m, {buyers:,} buyers, average sale ${avg}")
print(f"  Annualised run rate: ${run/1e9:.2f}bn = {run/23.7e9*100:.1f}% of 2022, {run/5.6e9*100:.0f}% of 2025")
print(f"  Implied sales per week ~ {wk/avg:,.0f}")
n25 = 5.6e9 / 96; supply25 = 1.34e9
print(f"  2025: $5.6bn at average $96 -> ~{n25/1e6:.0f}m sales; tokens in existence 1.34bn -> {n25/supply25:.1%} traded once a year (upper bound on turnover share)")

print(); print("=" * 72); print("2. Wash trading (CoinGecko research, Footprint data, top six marketplaces)"); print("=" * 72)
pts = {"Jan 2022": (11.56e9, 0.671), "Feb 2023": (0.58e9, 0.234)}
org = {}
for k, (w, sh) in pts.items():
    tot = w / sh; o = tot - w; org[k] = (tot, o)
    print(f"  {k}: wash ${w/1e9:.2f}bn = {sh:.1%} of ${tot/1e9:.2f}bn reported; organic ${o/1e9:.2f}bn")
r_rep = org["Jan 2022"][0] / org["Feb 2023"][0]; r_org = org["Jan 2022"][1] / org["Feb 2023"][1]
print(f"  Reported volume fell {r_rep:.1f}x; organic volume fell {r_org:.1f}x")
print("  -> wash trading exaggerated both the peak and the fall from it")

print(); print("=" * 72); print("3. Prop 1: royalty ceiling  R <= r * V_secondary"); print("=" * 72)
peak_wk_roy = 76e6   # Nansen, weekly royalties, April 2022
for r in (0.025, 0.05, 0.075, 0.10):
    R = r * wk
    print(f"  r = {r:5.1%}: max weekly royalties at Nov 2026 volume ${R/1e6:5.2f}m = {R/peak_wk_roy*100:4.1f}% of Apr 2022 peak (${peak_wk_roy/1e6:.0f}m)")
# Implied secondary volume at peak if the average realised rate was 5-7.5%
for r in (0.05, 0.075):
    print(f"  Peak royalties imply secondary volume ~${peak_wk_roy/r/1e9:.2f}bn/week at realised rate {r:.1%}")
# Volume-fall comparisons against different baselines
base = {"2022 average week (CryptoSlam)": 23.7e9/52, "April 2022 organic week (DappRadar $3.8bn/month)": 3.8e9/(30/7), "peak-week implied at r=5%": peak_wk_roy/0.05, "peak-week implied at r=7.5%": peak_wk_roy/0.075}
for k, v in base.items():
    print(f"  {k}: ${v/1e9:.2f}bn/week -> {v/wk:.0f}x Nov 2026 weekly volume")
print(f"  June 2022 royalties ~$3.8m/week vs today's 5% ceiling ${0.05*wk/1e6:.2f}m: {3.8e6/(0.05*wk):.1f}x")
# Optional royalties: realised rate = sum share_i * rate_i * pay_i
print("  Optional-royalty venues: realised rate = sum(share * listed rate * share of trades paying)")
for pay in (1.0, 0.5, 0.2, 0.1):
    print(f"    listed 5%, paying fraction {pay:.0%}: realised {0.05*pay:.2%}; weekly ceiling ${0.05*pay*wk/1e6:.2f}m")

print(); print("=" * 72); print("4. Prop 2: concentration of royalties (Galaxy: top 10 = 27%, top 482 = 80% of $1.8bn)"); print("=" * 72)
def share(k, N, s):
    i = np.arange(1, N + 1, dtype=float); w = i ** (-s)
    return w[:k].sum() / w.sum()
best = None
for N in np.unique(np.round(np.logspace(np.log10(600), np.log10(2e5), 400)).astype(int)):
    # solve s from top-482 share = 0.80 by bisection
    lo, hi = 0.3, 3.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if share(482, N, mid) < 0.80: lo = mid
        else: hi = mid
    s = (lo + hi) / 2
    err = share(10, N, s) - 0.27
    if best is None or abs(err) < abs(best[2]): best = (N, s, err)
N, s, err = best
print(f"  Zipf fit: N = {N:,} royalty-earning collections, exponent s = {s:.3f} (top-10 error {err:+.4f})")
for k in (1, 10, 100, 482, 1000):
    if k <= N: print(f"    top {k:5d}: {share(k, N, s):.1%} of royalties = ${share(k, N, s)*1.8e9/1e6:,.0f}m")
med = (1.8e9 * (np.arange(1, N+1) ** -s) / (np.arange(1, N+1) ** -s).sum())[N//2]
print(f"    median collection earned ~${med:,.0f} in total royalties")
print(f"  Sensitivity: N from s range")
for s2 in (0.9, 1.0, 1.1, 1.2):
    for N2 in (2000, 10000, 50000):
        print(f"    s={s2:.1f}, N={N2:6d}: top10 {share(10,N2,s2):.1%}, top482 {share(482,N2,s2):.1%}")

print(); print("=" * 72); print("5. Prop 3: layers of what a buyer holds (illustrative)"); print("=" * 72)
store = {"on-chain": 0.2562, "IPFS": 0.3884, "centralised": 0.3168, "uncertain": 0.0386}   # Salem, top OpenSea NFTs
print("  Metadata storage, top-selling OpenSea NFTs:", {k: f"{v:.1%}" for k, v in store.items()})
# Annual probability the image becomes unreachable (assumptions for illustration)
haz = {"on-chain": 0.0, "IPFS": (0.01, 0.05), "centralised": (0.03, 0.10), "uncertain": (0.05, 0.15)}
for T in (10, 25):
    lo_s = store["on-chain"]; hi_s = store["on-chain"]
    for k in ("IPFS", "centralised", "uncertain"):
        a, b = haz[k]
        lo_s += store[k] * (1 - b) ** T; hi_s += store[k] * (1 - a) ** T
    print(f"  After {T} years: {lo_s:.0%}-{hi_s:.0%} of these NFTs still resolve to their image (hazards IPFS 1-5%/yr, central 3-10%/yr)")
print("  Licence layer: absent by default; a buyer holds no copyright without an assignment or licence (a16z 2022).")
print("  Hazard sensitivity at 25 years (all hazards scaled):")
for f in (0.5, 1.0, 2.0):
    lo_s = store["on-chain"]; hi_s = store["on-chain"]
    for k in ("IPFS", "centralised", "uncertain"):
        a, b = haz[k]
        lo_s += store[k] * (1 - b*f) ** 25; hi_s += store[k] * (1 - a*f) ** 25
    print(f"    x{f}: {lo_s:.0%}-{hi_s:.0%}")
