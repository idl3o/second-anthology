"""Paper 18, Crossing Between Chains: investigation script.
1. Losses by trust model and failure layer, gross and net of returns/recoveries.
2. Effective threshold: correlated custody and common-mode failure in k-of-n verification.
3. Honeypot size by design: stock (lock-and-mint vault) vs flow x settlement time (intents).
4. Optimistic window: capital cost of a challenge period vs the attack it deters.
numpy only. Amounts are USD millions at time of incident, as reported (sources in paper)."""
import numpy as np
from math import comb

print("=" * 72)
print("1. Bridge losses by trust model and failure layer")
print("=" * 72)
# name, date, gross, recovered/returned to users or protocol, trust model, failure layer, k_eff note
# trust: EXT = external committee/multisig/MPC; CFG = app-configured verifier set (1-of-1 here);
#        LC = light-client / native proof verification; OPT = optimistic; APP = app-level contract logic
# layer: KEY = keys/operators compromised or controlled; VER = message/proof verification bug;
#        OBS = verifier's view of source chain poisoned; INIT = initialisation/upgrade bug; LOGIC = deposit/event logic
D = [
    ("Poly Network",      "2021-08", 611.0, 611.0, "EXT", "VER",   "keeper set replaced via crafted call"),
    ("Qubit",             "2022-01",  80.0,   0.0, "APP", "LOGIC", "legacy deposit accepted zero address"),
    ("Wormhole",          "2022-02", 326.0, 140.0, "EXT", "VER",   "signature check bypassed; backer replenished; ~$140m clawed back Feb 2023"),
    ("Ronin",             "2022-03", 624.0,  30.0, "EXT", "KEY",   "5 of 9 keys; 4 + 1 delegated at one firm"),
    ("Harmony Horizon",   "2022-06", 100.0,   0.0, "EXT", "KEY",   "2 of 5 multisig keys"),
    ("Nomad",             "2022-08", 190.0,  38.8, "OPT", "INIT",  "upgrade made zero root valid"),
    ("BNB Token Hub",     "2022-10", 560.0, 433.0, "LC",  "VER",   "proof forged; ~$127m left chain, rest stayed"),
    ("Multichain",        "2023-07", 126.0,   0.0, "EXT", "KEY",   "MPC keys held by CEO and family"),
    ("Orbit",             "2023-12",  81.5,   0.0, "EXT", "KEY",   "multisig keys compromised"),
    ("Hyperbridge",       "2026-04",   2.5,   0.0, "LC",  "VER",   "forged message accepted"),
    ("Kelp rsETH (LZ)",   "2026-04", 292.0,  71.0, "CFG", "OBS",   "1-of-1 DVN fed by poisoned RPCs"),
    ("Verus",             "2026-05",  11.6,   8.5, "EXT", "LOGIC", "payout amount unchecked; notaries signed; 4,052 ETH returned"),
]
gross = sum(d[2] for d in D); rec = sum(d[3] for d in D)
print(f"{len(D)} incidents: gross ${gross:,.0f}m, recovered ${rec:,.0f}m, net ${gross-rec:,.0f}m")
print(f"{'name':18s} {'date':8s} {'gross':>7s} {'net':>7s} {'trust':5s} {'layer':5s}  note")
for n, dt, g, r, t, l, note in D:
    print(f"{n:18s} {dt:8s} {g:7.1f} {g-r:7.1f} {t:5s} {l:5s}  {note}")
def tab(idx, label):
    keys = sorted(set(d[idx] for d in D))
    print(f"\nBy {label}:")
    print(f"  {'':6s} {'n':>3s} {'gross':>8s} {'share':>6s} {'net':>8s} {'share':>6s}")
    for k in keys:
        g = sum(d[2] for d in D if d[idx] == k); r = sum(d[3] for d in D if d[idx] == k)
        n = sum(1 for d in D if d[idx] == k)
        print(f"  {k:6s} {n:3d} {g:8.1f} {100*g/gross:5.1f}% {g-r:8.1f} {100*(g-r)/(gross-rec):5.1f}%")
tab(4, "trust model"); tab(5, "failure layer")
# Sensitivity: the rest of Wormhole's loss was made good by a backer; count it as recovered
print("\nSensitivity: treat Wormhole as recovered (backer replenished):")
net2 = gross - rec - (326.0 - 140.0)
key_net = sum(d[2]-d[3] for d in D if d[5] == "KEY")
print(f"  net ${net2:,.0f}m; KEY share of net {100*key_net/net2:.1f}%")
# keys + config/observation (single point of trust)
sp = sum(d[2]-d[3] for d in D if d[5] in ("KEY", "OBS"))
print(f"  single-party trust (KEY + OBS) share of net: {100*sp/(gross-rec):.1f}% (base), {100*sp/net2:.1f}% (sensitivity)")
code = sum(d[2]-d[3] for d in D if d[5] in ("VER", "INIT", "LOGIC"))
print(f"  code (VER + INIT + LOGIC) share of net: {100*code/(gross-rec):.1f}% (base)")

print()
print("=" * 72)
print("2. Effective threshold under correlated custody and common-mode failure")
print("=" * 72)
def tail(k, n, q):
    return sum(comb(n, j) * q**j * (1-q)**(n-j) for j in range(k, n+1))
print("P(breach per year) = s + (1-s) * P[>= k of n independent custodians compromised]")
print("q = annual compromise probability per independent custodian; s = common-mode term")
cases = [("1-of-1 (Kelp DVN, Multichain)", 1, 1),
         ("2-of-5 (Harmony)", 2, 5),
         ("5-of-9 nominal (Ronin)", 5, 9),
         ("Ronin effective: 1 firm", 1, 1),
         ("13-of-19 (Wormhole guardians)", 13, 19),
         ("7-of-10", 7, 10)]
print(f"{'configuration':32s} " + " ".join(f"{'q='+str(q):>10s}" for q in (0.02, 0.05, 0.10)))
for lab, k, n in cases:
    print(f"{lab:32s} " + " ".join(f"{tail(k,n,q):10.2e}" for q in (0.02, 0.05, 0.10)))
print("\nWith a common-mode term s (shared RPC, client, signing software, operator):")
for s in (0.0, 0.005, 0.02):
    vals = [s + (1-s)*tail(k, n, 0.05) for _, k, n in cases]
    print(f"  s={s:5.3f}: " + "  ".join(f"{v:8.2e}" for v in vals))
print("  (columns in the order of the configurations above, q = 0.05)")
print("\nEffective threshold: custodians controlling m keys each count once.")
print("  Ronin: 9 keys, 5 needed; Sky Mavis held 4 and could sign for Axie DAO (1):")
print("  compromising one organisation gave 5 signatures -> k_eff = 1.")
print("\nExpected annual loss per $1bn locked, q=0.05:")
for lab, k, n in cases:
    for s in (0.0, 0.02):
        p = s + (1-s)*tail(k, n, 0.05)
        print(f"  {lab:32s} s={s:4.2f}: ${p*1000:8.2f}m")

print()
print("=" * 72)
print("3. Honeypot: stock vs flow x settlement time (Little's law)")
print("=" * 72)
# Intent volumes, 1 Jun - 1 Nov 2025 (Augusto et al. 2026): Across 3.61bn, deBridge 4.78bn, Mayan Swift 0.852bn over 153 days
days = 153
for name, vol in (("Across", 3610.0), ("deBridge", 4780.0), ("Mayan Swift", 852.0)):
    lam = vol / days
    for tau_h in (0.5, 2.0, 24.0):
        print(f"  {name:11s} flow ${lam:6.1f}m/day, settlement {tau_h:5.1f} h -> in flight ${lam*tau_h/24:7.2f}m")
print("  Compare a lock-and-mint vault: the whole stock is at risk (Kelp adapter: $292m in one message).")
print("  Ratio for Across at 2 h vs a $292m vault: "
      f"{292.0/(3610.0/days*2/24):.0f}x smaller exposure")

print()
print("=" * 72)
print("4. Optimistic bridges: what a challenge window costs and buys")
print("=" * 72)
print("Cost of delay to a user = value x r x w; a liquidity provider who fronts the funds charges ~ this.")
for r in (0.04, 0.10):
    for w_days in (0.5, 7.0):
        print(f"  r={r:.2f}, window {w_days:4.1f} d: {1e4*r*w_days/365:6.1f} bp of value")
print("Security: one honest watcher who sees the fraud and gets a challenge included within w.")
print("Probability no watcher acts, N independent watchers each failing with prob f:")
for N in (1, 3, 10):
    print(f"  N={N:2d}: " + "  ".join(f"f={f}: {f**N:.1e}" for f in (0.1, 0.5)))
