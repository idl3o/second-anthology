"""Paper 21, Ruling a Protocol: voting concentration and the cost of capturing token governance.
Published concentration figures are compiled in section 1 (the proxy blocks Snapshot, Tally and The Graph, so
no live data is read; the functions take holdings lists and can be pointed at an export). Sections 2-5 are models.
Run: python3 govern.py > output.txt"""
import numpy as np

def gini(x):
    x = np.sort(np.asarray(x, float)); n = len(x); c = np.cumsum(x)
    return (n + 1 - 2 * (c / c[-1]).sum()) / n

def nakamoto(x, share=0.5):
    x = np.sort(np.asarray(x, float))[::-1]; c = np.cumsum(x) / x.sum()
    return int(np.searchsorted(c, share, side='right') + 1)

print("=" * 78)
print("1. PUBLISHED CONCENTRATION FIGURES (as reported; samples, dates and definitions differ)")
rows = [
 ("Fritsch, Mueller, Wattenhofer 2022", "Compound / Uniswap / ENS, to 1 Mar 2022", "delegate Nakamoto 8 / 11 / 18; delegate Gini 0.987 / 0.995 / 0.908"),
 ("Feichtinger et al. 2023", "21 Ethereum DAOs, to 31 Jan 2023", "<10 participants hold a majority in 17 of 21; half have delegate Nakamoto <= 3"),
 ("Sun, Stasinakis, Sermpinis 2022", "MakerDAO polls, Aug 2019 - Oct 2021", "largest voter's share per poll: mean 52.7%, median 48.4%"),
 ("Falk, Pathan, Rigas, Tsoukalas 2024", "Aave, Compound, Lido, Uniswap", "top 3-4 holders could decide almost every vote; turnout 3.2-7.7% of supply"),
 ("Born et al. (ECB WP 3208) 2026", "Aave, Maker, Ampleforth, Uniswap; 2022-23", "top 100 holders 82-94% of tokens; top 5 36-59%"),
 ("Madhwal et al. 2026", "54 Tally DAOs, snapshot 5 Oct 2026", "median largest delegate 41.6%; median Nakamoto 2; largest alone meets quorum in 24 of 38; turnout 4.3%"),
]
for a, b, c in rows: print(f"   {a:<38} {b:<44}\n      {c}")

print("=" * 78)
print("2. MEASUREMENT: Gini is driven by dust wallets; the Nakamoto coefficient is not")
print("   200 holders with Pareto(1.2) balances (x1000), then wallets holding 0.001-0.01 tokens each added")
rng = np.random.default_rng(21)
core = (rng.pareto(1.2, 200) + 1) * 1000.0           # 200 substantive holders
for dust in (0, 1_000, 10_000, 100_000):
    x = np.concatenate([core, rng.uniform(0.001, 0.01, dust)])
    print(f"   {dust:>7} dust wallets added: Gini {gini(x):.3f}, Nakamoto {nakamoto(x)}, holders {len(x)}")

print("=" * 78)
print("3. THE PRICE OF A MAJORITY. Tokens are not slashed after a vote: an attacker who buys V votes and resells")
print("   loses only the round-trip price impact (iota) and the fall the attack causes (delta). A raid on an")
print("   extractable treasury X, by an attacker starting with no tokens, beats V_opp opposing votes when X > V_opp * P * (iota + delta).")
print("   With borrowed tokens and a snapshot after the borrow, the cost is the borrow fee alone.")
P = 24e6 / 499_000                                    # implied COMP price from Proposal 289 ($24m for 499,000 COMP)
v_for, v_against = 682_191, 633_636
print(f"   Compound Proposal 289 (July 2024): for {v_for:,}, against {v_against:,}; implied COMP price ${P:.2f}")
print(f"   value of the opposition's votes: ${v_against*P/1e6:.1f}m; the proposal moved ${24:.0f}m")
for d in (0.07, 0.15, 0.30):
    print(f"   if buying and the attack together cost {100*d:.0f}% of the tokens' value: attacker's cost ${v_against*P*d/1e6:5.1f}m against a $24m prize -> ratio {24e6/(v_against*P*d):4.1f}")
print(f"   turnout on 289: {(v_for+v_against)/1e7*100:.1f}% of the 10m COMP supply, against Falk et al.'s average of 7.7% for Compound")
print("   Threshold on the treasury-to-market-cap ratio X/M for a profitable raid, against turnout t opposing (cost t*(iota+delta)):")
for t in (0.02, 0.043, 0.08, 0.15):
    print(f"   opposing turnout {100*t:4.1f}% of supply: X/M > " + "  ".join(f"{100*t*c:5.2f}% (iota+delta {100*c:.0f}%)" for c in (0.1, 0.2, 0.4)))

print("=" * 78)
print("4. MOBILISATION: opposition turnout needed to defeat an attacker holding a share a of supply")
print("   Defenders must cast more than a; with typical turnout t0 the defence needs a mobilisation multiple a/t0.")
for a in (0.02, 0.05, 0.10):
    print(f"   attacker {100*a:4.1f}% of supply: multiple over 4.3% turnout {a/0.043:4.1f}x; over 7.7% {a/0.077:4.1f}x")

print("=" * 78)
print("5. QUADRATIC VOTING AND SYBILS. With QV a holder of x credits casts sqrt(x) votes. Splitting into k identities")
print("   gives k*sqrt(x/k) = sqrt(k*x) votes; with free identities and unit granularity (k = x) this is x: linear voting.")
hold = np.sort((rng.pareto(1.2, 500) + 1) * 100.0)[::-1]
print(f"   500 Pareto(1.2) holders: linear Nakamoto {nakamoto(hold)}, Gini {gini(hold):.3f}")
print(f"   QV, one identity each: Nakamoto {nakamoto(np.sqrt(hold))}, Gini {gini(np.sqrt(hold)):.3f}")
for c in (10000.0, 1000.0, 100.0, 10.0, 1.0, 0.0):
    # everyone has one identity free; each extra identity costs c credits from the same budget x.
    # votes sqrt(k * (x - (k-1)c)) are maximised at k* = (x + c)/(2c), kept within [1, x] and rounded down.
    if c == 0: k = np.floor(hold)
    else: k = np.clip(np.floor((hold + c) / (2 * c)), 1, np.floor(hold))
    votes = np.sqrt(k * np.maximum(hold - (k - 1) * c, 0))
    print(f"   QV with identity cost {c:6.1f} per identity: Nakamoto {nakamoto(votes):3d}, Gini {gini(votes):.3f}, identities used by largest holder {int(k[0])}")
