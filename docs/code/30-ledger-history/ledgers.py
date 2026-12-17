"""Paper 30, The Ledger Before the Blockchain: investigation script (numpy only).
1. Netting through history: net/gross ratios and the effective number of independent payments they imply.
2. Topology: bilateral vs hub vs replicated-ledger costs as the number of parties grows.
3. Coded record systems: what each trusted, where its recorded failures occurred (inside vs boundary)."""
import numpy as np
from math import pi, sqrt
rng = np.random.default_rng(30)

print("=" * 72); print("1. Netting through history"); print("=" * 72)
obs = [  # label, gross, settled, unit, source
 ("London clearing, 1810 (Bullion Report)", 4.7e6, 0.22e6, "GBP/day"),
 ("New York Clearing House, 1880", 121e6, 4.9e6, "USD/day"),
 ("US clearing houses, cumulative period to 1881 (Bailey)", 710e9, 48e9, "USD, cumulative"),
 ("NSCC, 2024 (DTCC)", 2.2e12, 33.5e9, "USD/day"),
]
# For a member making n equal, independent, random-sign payments, E|net|/gross = sqrt(2/(pi n)).
# Check by simulation and invert.
for n in (100, 1000):
    s = rng.choice([-1, 1], (20000, n)).sum(1)
    print(f"  check n={n}: simulated E|net|/gross {np.abs(s).mean()/n:.4f} vs formula {sqrt(2/(pi*n)):.4f}")
print(f"{'system':42s} {'settled/gross':>14s} {'implied n_eff':>14s}")
for lab, g, st, u in obs:
    r = st / g
    n_eff = 2 / (pi * r * r)
    print(f"{lab:42s} {r:14.3%} {n_eff:14.0f}")
print("Gold weight, New York 1880: 598 tons paid vs ~74,000 tons gross -> ratio", f"{598/74000:.2%}", "(below 4.1%: most balances paid in certificates, not coin)")

print(); print("=" * 72); print("2. Topology: links and messages as parties grow"); print("=" * 72)
print(f"{'n':>6s} {'bilateral pairs':>16s} {'hub links':>10s} {'replicated: copies':>19s} {'broadcast msgs/entry':>21s}")
for n in (10, 52, 100, 1000, 10000):
    print(f"{n:6d} {n*(n-1)//2:16,d} {n:10,d} {n:19,d} {n*(n-1):21,d}")
# New York 1853: 52 banks; messenger round 6-8 hours bilateral vs ~10 minutes at the clearing house
print("NY 1853: 52 banks -> 1,326 bilateral pairs, 2,652 directed deliveries; clearing reduced the round from 6-8 h to ~10 min")
# When does replication beat a hub? Hub: trust cost T per party (expected loss from hub failure/abuse) + fee f.
# Replication: each party stores and validates every entry: cost c per entry per party, E entries.
# Replicate iff n*c*E < n*(T+f)  <=> c*E < T + f : per-party validation cost below per-party trust+fee cost.
for cE, T in ((1, 10), (10, 10), (100, 10), (100, 1000)):
    print(f"  per-party validation cost {cE:5d} vs hub trust+fee {T:5d}: {'replicate' if cE < T else 'hub'}")

print(); print("=" * 72); print("3. Coded record systems and failures"); print("=" * 72)
# name, start, end(None=live), what it trusted, tamper-evidence mechanism
systems = [
 ("Clay tokens and envelopes (Near East)", -7500, -3100, "temple/administrator", "sealed envelope impressed with contents"),
 ("Cuneiform accounts", -3100, 75, "scribe and seal", "seals, witnesses, duplicates"),
 ("Exchequer tallies (England)", 1100, 1826, "Exchequer", "split stick: stock and foil must match"),
 ("Double-entry bookkeeping", 1340, None, "bookkeeper, later auditor", "every entry twice; trial balance"),
 ("Notarial protocols (civil law)", 1200, None, "notary", "public official's protocol book"),
 ("Bank of Amsterdam ledger", 1609, 1820, "city-guaranteed bank", "public ledger of accounts; city oversight"),
 ("London clearing", 1775, None, "clearing members", "daily settlement of balances"),
 ("New York Clearing House", 1853, None, "association of banks", "daily settlement; examinations"),
 ("Torrens land registration", 1858, None, "state registrar", "title by registration; state guarantee"),
 ("Yap stone money (rai), observed c.1900", None, None, "community memory", "common knowledge of ownership"),
 ("Central securities depository (DTC)", 1973, None, "depository", "book entry; immobilised certificates"),
 ("Hash-chained timestamping (Surety)", 1995, None, "publication in a newspaper", "weekly hash in NYT classifieds"),
 ("Bitcoin", 2009, None, "majority of hash power", "proof of work over a hash chain"),
]
for nm, a, b, t, m in systems:
    if a is None:
        print(f"  {nm:40s}  origin undated              trusts: {t:28s} | {m}"); continue
    life = (2026 if b is None else b) - a
    print(f"  {nm:40s} {a:6d}-{'now' if b is None else b:>5}  ~{life:5d} yrs  trusts: {t:28s} | {m}")
# Recorded ledger failures: where did they occur? I = inside the ledger (entries altered/forged within the record);
# B = at the boundary (the ledger's claim about the world was false: assets, loans, deposits that did not exist or were hidden)
failures = [
 ("Bank of Amsterdam, hidden VOC lending (to 1790s)", "B"),
 ("Bicknor, treasurer of Ireland 1307-14: payments without tallies, forged authorisations (audit 1325)", "B"),
 ("Paperwork crisis, Wall Street 1968-70 (brokers' books diverged from certificates held)", "B"),
 ("Enron 2001 (off-balance-sheet entities)", "B"),
 ("Parmalat 2003 (EUR 3.95bn non-existent bank account)", "B"),
 ("Lehman Repo 105, 2008 (temporary removal of assets)", "B"),
 ("Madoff 2008 (fictitious trades and statements)", "B"),
 ("Wirecard 2020 (EUR 1.9bn non-existent trust cash)", "B"),
 ("FTX 2022 (customer assets not where ledger said)", "B"),
 ("Mt Gox 2014 (exchange ledger vs wallets)", "B"),
 ("Bitcoin value-overflow bug, Aug 2010 (184bn BTC created; patched chain overtook it)", "I"),
 ("Bitcoin Gold 51% attack, May 2018 (history rewritten, >=$18m double-spent)", "I"),
 ("Ethereum Classic 51% attacks, Aug 2020 (history rewritten, >$5m)", "I"),
]
nb = sum(1 for _, k in failures if k == "B"); ni = len(failures) - nb
print("(Convenience sample of well-documented cases, not a random sample: the share is illustrative, not a rate.)")
print(f"\nCoded failures: {len(failures)}; boundary {nb} ({nb/len(failures):.0%}), inside {ni}")
print("  pre-1968 cases:", 2, "; all inside failures are on public blockchains")
for f, k in failures:
    print(f"  [{k}] {f}")
