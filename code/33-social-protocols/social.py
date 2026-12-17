"""Paper 33, Social Networks Without Owners: investigation script (numpy only).
1. Where hosting concentrates (published figures).
2. Prop 1: reach of a bad server under federated moderation (Zipf servers, calibrated).
3. Prop 2: what survives an exit (portability inventory).
4. Prop 3: cost of the shared layers: relay vs moderation (illustrative)."""
import numpy as np

print("=" * 72); print("1. Hosting concentration"); print("=" * 72)
bsky_total = {"end 2025 (transparency report)": 41.41e6, "Aug 2026 (estimate)": 47e6}
indep, indep_nobridge = 148_072, 98_337
for k, v in bsky_total.items():
    print(f"  Bluesky accounts {k}: {v/1e6:.1f}m; on independent PDSes {indep_nobridge:,} (excl. bridge) = {indep_nobridge/v:.2%}; incl. bridge {indep/v:.2%}")
for mau in (12e6, 27e6):
    print(f"    against MAU {mau/1e6:.0f}m (independent list counts only accounts that posted): {indep_nobridge/mau:.2%}")
top_indep = [20750, 14511, 9555, 7234, 5311, 2899, 2629, 2214, 1811, 1496]
print(f"  Top 10 independent PDSes hold {sum(top_indep):,} = {sum(top_indep)/indep_nobridge:.0%} of non-bridge independent accounts (4,283 PDSes excl. bridge)")
print("  Mastodon: mastodon.social >=1m of ~10.5m registered (>=~10%); MAU <1m network-wide")
print("  Farcaster: one client ~90% share (2025); protocol, clients sold to Neynar Jan 2026; MAU <250k")

print(); print("=" * 72); print("2. Prop 1: reach of a bad server in a federated network"); print("=" * 72)
N = 10_000
def zipf_sizes(s):
    w = np.arange(1, N + 1, dtype=float) ** (-s); return w / w.sum()
lo, hi = 0.5, 2.0
for _ in range(60):
    mid = (lo + hi) / 2
    if zipf_sizes(mid)[0] < 0.10: lo = mid
    else: hi = mid
s = (lo + hi) / 2; w = zipf_sizes(s)
print(f"  Zipf exponent s = {s:.3f} puts the largest of {N:,} servers at {w[0]:.1%} of accounts")
print(f"  top 10 servers {w[:10].sum():.1%}, top 100 {w[:100].sum():.1%}, top 1000 {w[:1000].sum():.1%}")
rng = np.random.default_rng(33)
print("  Reach = share of accounts on servers that federate with the bad server")
for k in (0, 1, 10, 100):
    for q in (0.0, 0.25, 0.5, 0.9):
        reach = []
        for _ in range(200):
            block = np.zeros(N, bool); block[:k] = True
            block[k:] |= rng.random(N - k) < q
            reach.append(w[~block].sum())
        print(f"    top {k:3d} block, {q:4.0%} of the rest on a shared blocklist: median reach {np.median(reach):.1%}")
print("  Every server can enforce its own rules while the network as a whole still carries the content.")

print(); print("=" * 72); print("3. Prop 2: what survives an exit"); print("=" * 72)
inv = [("AT Protocol (Bluesky)", "DID kept; repo and followers move; posts move with repo", "old PDS cooperates, or user holds a rotation key", "PLC directory (Swiss association since Sep 2026)"),
       ("ActivityPub (Mastodon)", "followers redirected; follows exported; posts stay behind", "old server online and cooperating", "each server's domain"),
       ("Nostr", "key is the identity; posts republishable to any relay", "user keeps the private key (no rotation in base protocol)", "none"),
       ("Farcaster", "FID on chain with recovery address; data replicated", "custody or recovery key", "ID registry contract on OP Mainnet")]
for p, moves, needs, root in inv:
    print(f"  {p:24s} moves: {moves}\n  {'':24s} needs: {needs}\n  {'':24s} identity root: {root}")

print(); print("=" * 72); print("4. Prop 3: cost of shared layers (illustrative)"); print("=" * 72)
relay_month = 34.0
users = 41.41e6
reports = 9.97e6; removals = 2_446_334; labels = 16.49e6
print(f"  Full-network relay: ${relay_month}/month = ${relay_month*12:,.0f}/yr = ${relay_month*12/users*1e6:.2f} per million accounts per year")
print(f"  2025 moderation volume: {reports/1e6:.2f}m reports ({reports/users:.2f} per account), {removals/1e6:.2f}m removals, {labels/1e6:.1f}m labels")
for c in (0.10, 0.50, 2.00):
    print(f"    at ${c:.2f} per report handled: ${reports*c/1e6:.1f}m/yr = {reports*c/(relay_month*12):,.0f}x the relay")
print("  Farcaster: $180m raised (returned); protocol revenue incl. Clanker Q1-Q3 2026 $%.2fm" % (27.88 + 3.88 + 0.246))
