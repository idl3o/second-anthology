"""Paper 15, Rollups and the Data Question: trust assumptions of the largest rollups, from ETHBEAT (formerly L2BEAT)
project pages retrieved 8 December 2026, scored on published criteria; plus data-availability sampling arithmetic.
Run: python3 trust.py > output.txt"""
from math import log10

# name: TVS $bn, stage, proof, DA, upgrade signers needed (k of n, plus other required parties),
#       total delay U on the regular upgrade path in days (0 = none), forced-inclusion delay days (None = no mechanism),
#       withdrawal finality days (challenge period for optimistic; ~0 for validity), proposer open?, extra-trust TVS share
R = {
 "Base":        dict(tvs=12.28, stage=1, proof="fraud (TEE or ZK)", da="Ethereum", k=8, n=11, extra="+ 3 of 6 Coinbase signers",
                     window=0.0, fi=0.5, wd=None, prop_open=True, xshare=0.370, extra_k=3),
 "Arbitrum One":dict(tvs=7.50, stage=1, proof="fraud (BoLD)", da="Ethereum", k=9, n=12, extra="",
                     window=17 + 8/24, fi=1.0, wd=6 + 8/24, prop_open=True, xshare=0.503),
 "OP Mainnet":  dict(tvs=1.25, stage=1, proof="fraud (permissionless)", da="Ethereum", k=10, n=13, extra="",
                     window=0.0, fi=0.5, wd=None, prop_open=True, xshare=0.292),
 "Mantle":      dict(tvs=0.88, stage=0, proof="validity (OP Succinct)", da="Ethereum (EigenDA removed Apr 2026)", k=6, n=14, extra="",
                     window=0.0, fi=0.5, wd=0.0, prop_open=False, xshare=0.546),
 "Starknet":    dict(tvs=0.36, stage=1, proof="validity (STARK)", da="Ethereum (state diffs)", k=9, n=12, extra="",
                     window=7.0, fi=None, wd=0.0, prop_open=False, xshare=0.183),  # Starknet: 7d in risk summary, 8d DelayedExecutor,
 "Linea":       dict(tvs=0.22, stage=0, proof="validity (PLONK)", da="Ethereum", k=5, n=9, extra="",
                     window=0.0, fi=None, wd=0.0, prop_open=False, xshare=0.634),
}
SUMMARY_TOP10 = [("Base",12.28,1),("Arbitrum One",7.50,1),("OP Mainnet",1.25,1),("Mantle",0.87971,0),("Lighter",0.73958,0),
                 ("Ink",0.67614,1),("Starknet",0.35861,1),("Linea",0.22064,0),("ZKsync Era",0.15795,0),("Morph",0.115,0)]

print("=" * 78)
print("1. VALUE BY STAGE (ETHBEAT rollups table, 7-day TVS, retrieved 8 Dec 2026; sums over the 22 listed rollups)")
by = {0: 2.20, 1: 22.17, 2: 0.000088}
tot = sum(by.values())
for s_, v in by.items():
    print(f"  Stage {s_}: ${v:8.4f}bn  ({v/tot:6.2%})")
print(f"  Top 10 by TVS: {sum(v for _,v,_ in SUMMARY_TOP10):.2f}bn; top 3 share of all rollup TVS {sum(v for _,v,_ in SUMMARY_TOP10[:3])/tot:.1%}")

print("=" * 78)
print("2. WHO CAN CHANGE THE RULES: minimum signers for an instant (emergency) upgrade, and value behind them")
tv = 0.0
for name, r in R.items():
    print(f"  {name:13s} stage {r['stage']}  ${r['tvs']:5.2f}bn  {r['k']:>2}/{r['n']:<2} ({r['k']/r['n']:.0%}) {r['extra']:28s} "
          f"value per required signer ${r['tvs']/(r['k']+r.get('extra_k',0))*1000:6.0f}m")
    tv += r['tvs']
print(f"  All six: ${tv:.2f}bn; every one can be upgraded with no delay by its council or multisig (emergency path).")

print("=" * 78)
print("3. EXIT-WINDOW CONDITION: a total upgrade delay U protects a user against an unwanted regular upgrade only if")
print("   U > F + D + rho, where F = forced-inclusion delay (if the sequencer censors), D = withdrawal finality, rho = reaction time.")
print("   The usable exit window (ETHBEAT's 'exit window') is W = U - F - D, the time left to react.")
for name, r in R.items():
    U, F, D = r['window'], r['fi'], r['wd']
    if U == 0:
        print(f"  {name:13s} U = 0 (no delay on upgrades) -> no exit window; users rely on the council")
        continue
    if F is None:
        print(f"  {name:13s} U = {U:.1f}d, D ~ 0 (validity), no user-callable forced inclusion -> W = {U:.1f}d only if the operator "
              f"does not censor; otherwise depends on a council minority")
        continue
    W = U - F - D
    print(f"  {name:13s} U = {U:.2f}d, F = {F:.1f}d, D = {D:.2f}d -> W = {W:.2f}d to react ({W-2:.2f}d if a challenge adds 2d)")
print("=" * 78)
print("4. CENSORSHIP AND LIVENESS: forced-inclusion delay and proposer openness")
for name, r in R.items():
    fi = "none (no user-callable forced inclusion)" if r['fi'] is None else f"{r['fi']*24:.0f} h"
    pr = "anyone can propose" if r['prop_open'] else "whitelisted proposer: withdrawals freeze if it fails"
    print(f"  {name:13s} forced inclusion {fi:42s} {pr}")

print("=" * 78)
print("5. VALUE RELYING ON TRUST BEYOND THE ROLLUP (externally bridged or natively minted tokens), ETHBEAT's share")
x = 0.0
for name, r in R.items():
    print(f"  {name:13s} {r['xshare']:5.1%} of TVS (${r['tvs']*r['xshare']:.2f}bn)")
    x += r['tvs'] * r['xshare']
print(f"  Six rollups: ${x:.2f}bn of ${tv:.2f}bn ({x/tv:.1%}) carry additional trust assumptions")

print("=" * 78)
print("6. DATA AVAILABILITY SAMPLING: chance a single node is fooled by withholding, after k random samples")
print("   If data is erasure-coded so that any fraction q of it reconstructs the whole, an adversary must withhold more than 1-q;")
print("   each uniform sample then hits withheld data with probability > 1-q, so P(fooled) < q^k.")
for q, label in ((0.5, "1D extension x2 (PeerDAS-style: any 50% reconstructs)"), (0.75, "2D extension (Al-Bassam et al.: an unrecoverable pattern withholds >~25% of the square)")):
    row = "  ".join(f"k={k}: {q**k:.1e}" for k in (8, 16, 30, 75))
    print(f"  {label}\n    {row}")
print("  (Bounds are per node. Across nodes they do not simply multiply: a withholder can answer early requests")
print("   selectively, so independence across nodes cannot be assumed.)")
