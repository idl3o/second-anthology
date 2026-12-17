"""Paper 31, What Trust Is: investigation script (numpy only).
1. Where 'trustless' consensus places trust: smallest coalition of named entities over each safety threshold.
2. Selfish-mining threshold (Eyal-Sirer) vs the largest pool share.
3. Trust inventory: parties a user must trust, by system, and how each is held to account."""
import numpy as np

print("=" * 72); print("1. Smallest coalition over each threshold"); print("=" * 72)
btc_now = {"Foundry USA": 24.2, "AntPool": 21.4, "F2Pool": 16.6, "ViaBTC": 8.6}   # mempool.space, blocks in month to 8 Dec 2026
btc = {"Foundry USA": 30.1, "AntPool": 18.3, "ViaBTC": 13.0, "F2Pool": 10.0, "SpiderPool": 8.8,
       "MARA Pool": 5.7, "SecPool": 4.9, "Luxor": 3.4, "Binance Pool": 2.3, "SBI Crypto": 1.3}   # Hashrate Index, 31 Dec 2025
eth = {"Lido (30 Nov 2026)": 21.9, "Bitmine (22 Nov 2026: 5.227m of 44.6m)": 100*5.227037/44.6, "Coinbase (mid-2026)": 10.9, "Binance (mid-2026)": 7.9}
print("Matched-date check: Lido 30 Jun 2026 21.18% + Bitmine mid-2026 11.5% =", round(21.18+11.5,2), "% (below 33.3)")
def coalition(shares, thr):
    s = sorted(shares.items(), key=lambda x: -x[1]); tot = 0; names = []
    for k, v in s:
        tot += v; names.append(k)
        if tot > thr: return len(names), tot, names
    return None, tot, names
for lab, sh, thrs in (("Bitcoin pools, month to 8 Dec 2026", btc_now, [25, 33.3, 50, 66.7]), ("Bitcoin pools, 31 Dec 2025", btc, [25, 33.3, 50, 66.7]), ("Ethereum staking entities", eth, [33.3, 50, 66.7])):
    print(lab)
    for t in thrs:
        n, tot, names = coalition(sh, t)
        print(f"  > {t:5.1f}%: {n if n else 'not reached by listed entities'} entities ({tot:.1f}%) {names if n else ''}")
print("Codes: L legal, pL partly legal (some parties or jurisdictions), E economic, R reputational, X exit, N none.")
print("Note: pools coordinate hash they do not own (miners can switch pools); Lido is a protocol over many node operators.")

print(); print("=" * 72); print("2. Selfish mining (Eyal-Sirer 2014): profitable iff alpha > (1-g)/(3-2g)"); print("=" * 72)
# gamma = share of honest miners who build on the selfish pool's block in a tie
for g in (0.0, 0.25, 0.5, 0.75, 1.0):
    thr = (1 - g) / (3 - 2 * g)
    print(f"  gamma={g:4.2f}: threshold alpha = {thr:.3f}; largest pool now 0.242 {'ABOVE' if 0.242 > thr else 'below'}; end-2025 0.301 {'ABOVE' if 0.301 > thr else 'below'}; top two now 0.456 {'ABOVE' if 0.456 > thr else 'below'}")
# gamma at which a pool reaches the threshold: (1-g)/(3-2g) = a -> g = (1-3a)/(1-2a)
for a in (0.242, 0.301):
    print(f"  pool of {a:.3f} crosses threshold when gamma > {(1-3*a)/(1-2*a):.3f}")

print(); print("=" * 72); print("3. Trust inventory"); print("=" * 72)
# system: list of (party, trusted for, accountability: L legal, R reputational, E economic stake/slashing, X exit only, N none)
inv = {
 "Bitcoin (self-custody)": [("pool operators (top 2 ~46%)", "ordering, censorship resistance", "R,X,pL"),
                            ("miners collectively", "no majority reorg", "E"),
                            ("core developers and reviewers", "correct software", "R"),
                            ("own key storage", "custody", "N")],
 "Ethereum (self-custody)": [("largest staking entities (top 2 ~34%)", "liveness/finality", "E,pL"),
                             ("client teams", "correct software", "R"),
                             ("relays and builders", "ordering, censorship resistance", "R,X")],
 "Stage-0 rollup": [("sequencer operator", "ordering, liveness", "L,R"),
                    ("upgrade key holders", "not to change rules or seize", "L,R"),
                    ("Ethereum (as above)", "data and settlement", "E")],
 "Fiat-backed stablecoin": [("issuer", "reserves exist and redeem at par", "L"),
                            ("custodian banks", "hold reserves", "L"),
                            ("auditor/attestor", "reserve reports true", "L,R"),
                            ("issuer's freeze key", "not to freeze arbitrarily", "L")],
 "Multisig bridge (k of n)": [("signers (k of n)", "not to collude or be compromised", "R,pL"),
                              ("relayers/oracles", "report source chain truly", "R"),
                              ("upgrade admin", "not to change contract", "R")],
 "Bank deposit": [("bank", "repay on demand", "L"),
                  ("deposit insurer", "cover up to limit", "L"),
                  ("regulator/supervisor", "monitor bank", "L")],
}
for k, rows in inv.items():
    acc = [r[2] for r in rows]
    nL = sum(1 for a in acc if "L" in a.replace("pL", ""))
    npL = sum(1 for a in acc if "pL" in a)
    print(f"  {k:26s} trusted parties {len(rows)}; full legal accountability {nL}; partial (pL: some parties/jurisdictions) {npL}")
    for p, f, a in rows:
        print(f"      {p:42s} for {f:38s} [{a}]")

print(); print("=" * 72); print("4. Encapsulated interest: franchise value vs one-off gain (Prop 2)"); print("=" * 72)
# Hardin: a party is trustworthy while its interests encapsulate the truster's.
# A pool operator's stake in honesty is its franchise: the PV of its margin on the hash power it coordinates.
price = 47_300.0          # USD/BTC, 9 Dec 2026 (press report)
subsidy_blocks = 3.125 * 52_560   # BTC/yr
fee_share = 0.02          # fees ~2% of miner revenue (assumption, low-fee regime)
R_year = subsidy_blocks / (1 - fee_share) * price
supply = 20.12e6   # 20m mined 9 Mar 2026, ~450/day since
mcap = supply * price
alpha = 0.242
print(f"  BTC price ${price:,.0f}; miner revenue/yr ${R_year/1e9:.2f}bn; market cap ${mcap/1e9:.0f}bn")
print(f"  Revenue coordinated by a {alpha:.1%} pool: ${alpha*R_year/1e9:.2f}bn/yr")
for m in (0.005, 0.01, 0.02):
    for r in (0.10, 0.20):
        F = m * alpha * R_year / r
        print(f"    margin {m:.1%}, discount {r:.0%}: franchise ${F/1e6:,.0f}m = {F/mcap*100:.4f}% of market cap")
# Selfish mining relative revenue (Eyal-Sirer 2014, eq. 8)
def es_rev(a, g):
    num = a*(1-a)**2*(4*a + g*(1-2*a)) - a**3
    den = 1 - a*(1 + (2-a)*a)
    return num/den
for a2 in (0.456,):
    lo = 0.005*a2*R_year/0.20; hi = 0.02*a2*R_year/0.10
    print(f"  Franchise of a {a2:.1%} coalition at the same margins/discounts: ${lo/1e6:,.0f}-{hi/1e6:,.0f}m")
print("  Selfish-mining gain (long-run revenue share, reached only after difficulty adjusts; loses before):")
for a in (0.242, 0.301, 0.456):
    for g in (0.25, 0.5, 0.75):
        Rs = es_rev(a, g)
        gain = (Rs - a) * R_year
        pv = [gain / r for r in (0.10, 0.20)]
        print(f"    alpha {a:.3f} gamma {g:.2f}: share {Rs:.3f}; extra ${gain/1e6:,.0f}m/yr; PV at 10-20% ${pv[1]/1e6:,.0f}-{pv[0]/1e6:,.0f}m (to the pool's miners)")
# Operator keeps only its margin unless it deviates for itself; if pool shares gain fully with miners, operator gain = m*gain
print("  Note: gain accrues to the pool's miners; the operator keeps it only if it does not pass it on.")
print("  Bribe threshold for one-off censorship/deviation that forfeits the franchise: G* = franchise.")
