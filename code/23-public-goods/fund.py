"""Paper 23, Funding What Nobody Owns: quadratic funding under a budget, Sybils and collusion, and the record of
Gitcoin and Optimism rounds as published. Run: python3 fund.py > output.txt"""
import numpy as np
rng = np.random.default_rng(23)

def qf(contribs):
    """Uncapped QF total for one project: (sum sqrt c)^2."""
    return np.sqrt(np.asarray(contribs, float)).sum() ** 2

def capped(projects, pool):
    """Gitcoin-style capped QF: scale every project's ideal match (QF total - direct) by one factor so total = pool."""
    ideal = np.array([qf(p) - sum(p) for p in projects]); k = ideal.sum() / pool if ideal.sum() > pool else 1.0
    return ideal / k, k

def pairwise(contribs, M=1.0):
    """Pairwise-bounded QF (Buterin 2019): each pair's subsidy sqrt(ci cj) is damped by M/(M + its pair's total
    subsidy across all projects). Here a single project, so damping uses the pair's subsidy on this project only."""
    c = np.asarray(contribs, float); s = 0.0
    for i in range(len(c)):
        for j in range(i + 1, len(c)):
            x = np.sqrt(c[i] * c[j]); s += 2 * x * M / (M + x)
    return s

print("=" * 78)
print("1. MATCHING REQUIRED GROWS WITH THE SQUARE OF THE NUMBER OF DONORS")
for n in (10, 100, 1000, 10000):
    c = np.full(n, 10.0)
    print(f"   {n:>6} donors of $10: direct ${c.sum():>9,.0f}, ideal match ${qf(c)-c.sum():>13,.0f}, ratio {(qf(c)-c.sum())/c.sum():>7.0f}x")
print("   With n equal donors the ideal match is (n - 1) times the direct total, so every real round is capped.")

print("=" * 78)
print("2. A CAPPED ROUND: 200 projects, donations lognormal, pool sized like GG21 ($370k Gitcoin matching)")
projects = []
for _ in range(200):
    n = int(rng.pareto(1.1) * 5) + 1
    projects.append(list(rng.lognormal(1.5, 1.2, n)))
m, k = capped(projects, 370_000)
direct = np.array([sum(p) for p in projects]); donors = np.array([len(p) for p in projects])
print(f"   donors per project: median {np.median(donors):.0f}, max {donors.max()}; direct ${direct.sum():,.0f}; scaling factor k = {k:,.1f}")
top = np.argsort(m)[::-1]
print(f"   top 10 projects take {100*m[top[:10]].sum()/m.sum():.1f}% of matching; top project {100*m[top[0]]/m.sum():.1f}% with {donors[top[0]]} donors")
print(f"   correlation of match with donor count {np.corrcoef(m, donors)[0,1]:.2f}, with direct dollars {np.corrcoef(m, direct)[0,1]:.2f}")

print("=" * 78)
print("3. SYBIL SPLITTING. An attacker gives total c to a project whose other donors' roots sum to S, split across m")
print("   identities. Ideal QF total (S + sqrt(m c))^2; under capping the attacker's extra match is divided by k.")
print("   The break-even identity price: the marginal match from one more identity, divided by k.")
for S, c in ((10.0, 10.0), (50.0, 10.0), (50.0, 100.0)):
    for kk in (1.0, 10.0, 50.0):
        gains = []
        for mm in (1, 2, 5, 10, 50):
            extra = (S + np.sqrt(mm * c)) ** 2 - (S + np.sqrt(c)) ** 2
            gains.append(f"m={mm}: ${extra/kk:,.0f}")
        mm = 10; marg = ((S + np.sqrt((mm + 1) * c)) ** 2 - (S + np.sqrt(mm * c)) ** 2) / kk
        print(f"   S={S:>4.0f}, c=${c:>4.0f}, k={kk:>3.0f}: " + ", ".join(gains) + f"; marginal identity at m=10 worth ${marg:,.2f}")
print("   The marginal value of an identity is about (S/sqrt(m) + sqrt(c)) * sqrt(c) / k: it falls with capping (k) and")
print("   with the number of identities, but rises with the project's honest support S.")

print("=" * 78)
print("4. COLLUSION: r donors who each give $1 to one project vs pairwise-bounded QF")
for r in (2, 5, 10, 20):
    plain = qf(np.ones(r)) - r
    pw = pairwise(np.ones(r), M=1.0)
    print(f"   {r:>2} donors on one project: plain QF match per project ${plain:>5.0f}; pairwise-bounded (M=1) ${pw:>6.1f}  (ratio {pw/plain:.2f})")
print("   Pairwise bounding halves a $1 pair's subsidy here; its real force is across projects, where a pair that")
print("   co-funds many projects sees its subsidy damped by their total. A ring that co-funds r projects:")
for r in (2, 5, 10, 20):
    x = 1.0; tot_pair = x * r              # each pair co-funds r projects at sqrt(1*1) = 1 each
    damp = 1.0 / (1.0 + tot_pair)
    print(f"   ring of {r:>2}, each pair co-funding {r} projects: per-project pair subsidy damped to {damp:.2f} of plain")

print("=" * 78)
print("5. THE RECORD (as published; see the paper for sources and caveats)")
gitcoin = [("GR12", "Dec 2021", "$6.1m raised, ~1,800 grants"),
           ("GR14", "Jun 2022", "44,886 contributors; 16,073 (35.8%) flagged as Sybil; 26.9% of contributions flagged"),
           ("GG18", "Aug 2023", "$680k crowdfunded, 328k contributions"),
           ("GG21", "Aug 2024", "$933k total, 517 projects, 7.7k donors, $370k Gitcoin matching"),
           ("GG23 Regen", "2025", "$96k pool, 50 projects, 579 donors"),
           ("GG24", "Oct 2025 - Q1 2026", "$1.8m+ across six domains; Gitcoin $1.175m, partners $632.5k")]
for a, b, c in gitcoin: print(f"   Gitcoin {a:<11} {b:<18} {c}")
op = [("R2", 10e6, 74), ("R3", 30e6, 146), ("R4", 10e6, 133), ("R5", 8e6, 111), ("R6", 2.4e6, 178)]
for r, amt, v in op: print(f"   Optimism {r}: {amt/1e6:>4.1f}m OP, {v} voters -> {amt/v/1e3:,.0f}k OP per voter")
print("   Optimism Retro Funding: paused May 2025 - Apr 2026; 81.4m OP committed of 859m (9.5%); Year 5 forecast 0 OP")
print(f"   GR14 Sybil share check: 16,073 / 44,886 = {16073/44886:.3f}; 167,988 / 623,400 = {167988/623400:.3f}")
print(f"   GG24 partner share: 632.5 / (1175 + 632.5) = {632.5/(1175+632.5):.3f}")
print("=" * 78)
print("6. PAIRWISE BOUND (Buterin 2019): with k_ij = M / (M + sum_p sqrt(c_ip c_jp)), a pair's subsidy is below 2M however")
print("   much it gives, so k colluders extract at most k(k-1)M. Example: M = $5, rings of k colluders:")
for kk in (2, 5, 10, 50):
    print(f"   k = {kk:>2}: bound ${kk*(kk-1)*5:>6,}  vs plain QF ring giving $1,000 each to one project: ${qf(np.full(kk, 1000.0)) - kk*1000:>12,.0f}")
print("=" * 78)
print("7. THREE WAYS TO DIVIDE THE SAME POOL (the simulated round of section 2)")
def gini(x):
    x = np.sort(np.asarray(x, float)); n = len(x); c = np.cumsum(x); return (n + 1 - 2 * (c / c[-1]).sum()) / n
alloc = {"capped QF": m,
         "pro rata to dollars donated": 370_000 * direct / direct.sum(),
         "pro rata to donor count": 370_000 * donors / donors.sum()}
for name, a in alloc.items():
    t = np.argsort(a)[::-1]
    print(f"   {name:<28} top-10 share {100*a[t[:10]].sum()/a.sum():5.1f}%, Gini {gini(a):.3f}, projects with < $100: {(a < 100).sum()}")
print("   Capped QF concentrates more than either pro-rata rule, because a project's ideal match grows with the square")
print("   of its donor count.")

print("=" * 78)
print("8. RETROACTIVE FUNDING AS AN INCENTIVE: volatility of round budgets (OP)")
b = np.array([10e6, 30e6, 10e6, 8e6, 2.4e6])
print(f"   rounds 2-6: mean {b.mean()/1e6:.1f}m OP, standard deviation {b.std()/1e6:.1f}m, coefficient of variation {b.std()/b.mean():.2f} (population SD; sample SD gives {b.std(ddof=1)/b.mean():.2f})")
print(f"   largest to smallest round: {b.max()/b.min():.1f}x; then a pause with 0 OP forecast")
print("   A builder who expects reward R with probability p values the promise at p*R; a risk-averse builder discounts")
print("   further for variance. With budgets varying by a factor of 12 and then a pause, p and R are both uncertain.")

print("=" * 78)
print("9. THE ATTACKER RAISES k: the library example of paper section 4.8 with k endogenous")
lib = 2000 * 5.0
S = 2000 * np.sqrt(5.0)
I0 = S**2 - lib
for pool in (400e3, 1e6, 2e6):
    Sig = 50 * pool          # round chosen so that k = 50 before the attack
    I1 = (S + 1000 * 1.0) ** 2 - lib - 1000
    d = I1 - I0
    before = pool * I0 / Sig
    after = pool * I1 / (Sig + d)
    print(f"   pool ${pool/1e3:,.0f}k: library share {I0/Sig:.0%}; match ${before/1e3:,.0f}k -> ${after/1e3:,.0f}k; gain ${(after-before)/1e3:,.0f}k "
          f"(fixed-k estimate ${d/50/1e3:,.0f}k)")
print("   Gain = D*d*(Sigma - I)/(Sigma*(Sigma + d)), about (d/k)(1 - I/Sigma): the correction is largest for popular projects.")
