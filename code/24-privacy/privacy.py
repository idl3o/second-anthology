"""Paper 24, Privacy on a Public Ledger: what a public address reveals, on synthetic data.
Sections: 1 UTXO clustering; 2 timezone from timestamps; 3 mixer anonymity under timing; 4 amount linking;
5 privacy-pool association sets; 6 the anonymity set as a shared good."""
import numpy as np
rng = np.random.default_rng(24)

def line(t): print("=" * 78); print(t)

# ---------------------------------------------------------------- 1
line("1. CLUSTERING A SYNTHETIC UTXO ECONOMY (common-input + one-time change heuristics)")
U, T, EX = 400, 6000, 5                      # users, transactions, exchanges (users 0..4 are exchanges)
owner, utxos = [], {u: [] for u in range(U)}  # address -> owner; per user list of (addr, value)
def new_addr(u): owner.append(u); return len(owner) - 1
for u in range(U):
    for _ in range(3): utxos[u].append((new_addr(u), rng.lognormal(3, 1)))
parent = list(range(10**6))
def find(a):
    while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
    return a
def union(a, b): parent[find(a)] = find(b)
seen_recv = {}                                # addr -> times received
touch_ex = set()                              # addresses that sent to or received from an exchange
COINJOIN = float(__import__('os').environ.get('COINJOIN', '0.03'))   # share of rounds that are 5-party CoinJoins
coinjoins = 0; cj_users = set()
for t in range(T):
    if rng.random() < COINJOIN:
        party = rng.choice(np.arange(EX, U), 5, replace=False)
        if all(utxos[q] for q in party):
            ins = [utxos[q].pop(0) for q in party]; coinjoins += 1; cj_users.update(int(q) for q in party)
            for a, _ in ins[1:]: union(ins[0][0], a)               # the common-input heuristic wrongly merges the parties
            m = min(v for _, v in ins)
            for q, (a, v) in zip(party, ins):
                utxos[q].append((new_addr(q), m)); utxos[q].append((new_addr(q), v - m))
            continue
    s = rng.integers(EX, U) if rng.random() < 0.8 else rng.integers(0, EX)
    r = rng.integers(0, U)
    if r == s or not utxos[s]: continue
    amt = rng.lognormal(2.5, 1)
    pool = sorted(utxos[s], key=lambda x: -x[1]); ins, tot = [], 0
    for a, v in pool:
        ins.append((a, v)); tot += v
        if tot >= amt: break
    if tot < amt: amt = tot * 0.9
    for a, v in ins: utxos[s].remove((a, v))
    for a, _ in ins[1:]: union(ins[0][0], a)                   # common-input heuristic
    pay = new_addr(r) if (r < EX or rng.random() < 0.9) else (utxos[r][0][0] if utxos[r] else new_addr(r))
    utxos[r].append((pay, amt))
    ch = new_addr(s); utxos[s].append((ch, tot - amt))
    # one-time change heuristic: if payment address was seen before and change is fresh, link change to inputs
    if seen_recv.get(pay, 0) > 0: union(ins[0][0], ch)
    elif rng.random() < 0.55: union(ins[0][0], ch)              # stand-in for round-amount / script-type tells (55% hit rate, no errors)
    seen_recv[pay] = seen_recv.get(pay, 0) + 1
    if r < EX or s < EX: touch_ex.update([a for a, _ in ins] + [pay, ch])
A = len(owner)
own = np.array(owner); roots = np.array([find(a) for a in range(A)])
users = range(EX, U)
clusters = {}
for a in range(A):
    if own[a] >= EX: clusters.setdefault(roots[a], []).append(a)
largest_frac = []
for u in users:
    addrs = np.where(own == u)[0]
    vals, cnt = np.unique(roots[addrs], return_counts=True)
    largest_frac.append(cnt.max() / len(addrs))
pure = np.mean([len(set(own[c])) == 1 for c in clusters.values()])
wrong = np.mean([len(set(own[c])) > 1 for c in clusters.values() if len(c) > 1])
merged_users = len({u for c in clusters.values() if len(set(own[c])) > 1 for u in set(own[c])})
print(f"   {coinjoins} CoinJoin rounds ({COINJOIN:.0%} of rounds); multi-address clusters with more than one owner: {wrong:.1%}; "
      f"users caught in a false merge: {merged_users/(U-EX):.0%}")
bad = {u for c in clusters.values() if len(set(own[c])) > 1 for u in set(own[c])}
non = [u for u in users if u not in cj_users]
print(f"   users who took part in a CoinJoin themselves: {len(cj_users)/(U-EX):.0%}; of the {len(non)} who never did, "
      f"{sum(u in bad for u in non)} were caught in a false merge")
print(f"   {U-EX} users, {A:,} addresses (about {A/(U-EX):.0f} per user), {len(clusters):,} clusters found; clusters containing one owner only: {pure:.1%}")
print(f"   share of a user's addresses in that user's largest cluster: median {np.median(largest_frac):.0%}, mean {np.mean(largest_frac):.0%}")
named = set()
for u in users:
    addrs = np.where(own == u)[0]
    if any(a in touch_ex for a in addrs): named.add(u)
# value whose owner can be named: addresses in a cluster that touched an exchange
ex_roots = {roots[a] for a in touch_ex if own[a] >= EX}
named_addr = np.mean([roots[a] in ex_roots for a in range(A) if own[a] >= EX])
print(f"   users with at least one address that touched an exchange (identity known to that exchange): {len(named)/(U-EX):.0%}")
print(f"   share of all user addresses in a cluster that touched an exchange (nameable by propagation): {named_addr:.0%}")

# ---------------------------------------------------------------- 2
line("2. AN ACCOUNT'S TIMESTAMPS REVEAL ITS TIME ZONE")
def activity(offset, n):
    local = np.concatenate([rng.normal(9.5, 1.5, n // 2), rng.normal(20, 2.0, n - n // 2)]) % 24
    return (local - offset) % 24                               # UTC hours observed on chain
template = np.histogram(activity(0, 200000), bins=24, range=(0, 24))[0].astype(float); template /= template.sum()
for n in (10, 20, 50, 100):
    hits = 0; err = []
    for _ in range(400):
        off = rng.integers(-11, 13); h = np.histogram(activity(off, n), bins=24, range=(0, 24))[0]
        ll = [np.sum(h * np.log(np.roll(template, -o) + 1e-9)) for o in range(-11, 13)]
        est = range(-11, 13)[int(np.argmax(ll))]; d = min(abs(est - off), 24 - abs(est - off))
        hits += d <= 1; err.append(d)
    print(f"   {n:>3} transactions: time zone within one hour in {hits/400:.0%} of accounts (mean error {np.mean(err):.1f} h)")

# ---------------------------------------------------------------- 3
line("3. A FIXED-DENOMINATION MIXER: NOMINAL VS EFFECTIVE ANONYMITY SET UNDER TIMING")
def eff_set(lam, w, horizon=4000.0, trials=300):
    out = []
    for _ in range(trials):
        dep = np.sort(rng.uniform(0, horizon, rng.poisson(lam * horizon)))
        i = rng.integers(len(dep) // 2, len(dep)); t = dep[i] + rng.exponential(w)
        cand = dep[dep <= t]; p = np.exp(-(t - cand) / w); p /= p.sum()
        H = -np.sum(p * np.log(p + 1e-300)); out.append((len(cand), np.exp(H), p[np.where(cand == dep[i])[0][0]]))
    o = np.array(out); return o[:, 0].mean(), o[:, 1].mean(), o[:, 2].mean()
print("   deposits arrive at rate lam per hour; a user withdraws after an exponential delay of mean w hours; the adversary")
print("   knows that delay distribution. Effective set = exp(entropy of the adversary's posterior over deposits).")
for lam, w in ((1, 1), (1, 24), (5, 24), (1, 168), (0.2, 24), (2, 1), (2, 168)):
    nom, eff, pt = eff_set(lam, w)
    print(f"   lam {lam:>4}/h, w {w:>4} h: nominal set {nom:>6,.0f}; effective {eff:>7.1f}; e*lam*w = {np.e*lam*w:>7.1f}; "
          f"adversary's mean probability on the true deposit {pt:.3f}")
print("   Behavioural leaks (Wang et al.; Beres et al.): a share x of users who reuse an address or a unique gas price")
for x in (0.1, 0.3):
    print(f"   x = {x:.0%}: those users are linked outright; removing their deposits leaves everyone else {(1-x):.0%} of the set (arithmetic)")

# ---------------------------------------------------------------- 4
line("4. ARBITRARY AMOUNTS: LINKING A DEPOSIT TO A WITHDRAWAL BY VALUE")
for n in (100, 1000, 10000):
    for digits in (2, 4):
        dep = np.round(rng.lognormal(0, 1.5, n), digits)
        vals, cnt = np.unique(dep, return_counts=True)
        uniq = np.isin(dep, vals[cnt == 1]).mean()
        print(f"   {n:>6} deposits in the pool, amounts to {digits} decimals: {uniq:.0%} have a unique amount (linkable if withdrawn whole)")

# ---------------------------------------------------------------- 5
line("5. PRIVACY POOLS: ASSOCIATION SETS (Buterin et al. 2023)")
N = 10000
print("   N deposits; share b illicit; the association-set provider catches illicit deposits with probability d and wrongly")
print("   excludes honest ones with probability f. An honest withdrawer's set is the approved deposits.")
for b, d, f in ((0.02, 0.9, 0.01), (0.02, 0.5, 0.01), (0.10, 0.9, 0.05), (0.10, 0.5, 0.05), (0.30, 0.9, 0.05)):
    A_h = N * ((1 - b) * (1 - f) + b * (1 - d)); taint = N * b * (1 - d) / A_h
    print(f"   b {b:.0%}, d {d:.0%}, f {f:.0%}: honest set {A_h:>6,.0f} of {N:,} ({A_h/N:.0%}); illicit share of the set {taint:.2%}; "
          f"honest users excluded {N*(1-b)*f:,.0f}")
print("   Several providers: a user proving membership of the sets of providers 1..j stands in their intersection.")
sets = [rng.random(N) > 0.03 for _ in range(4)]               # each provider independently excludes 3% (errors uncorrelated)
inter = np.ones(N, bool)
for j, s in enumerate(sets, 1):
    inter &= s; print(f"   {j} provider(s), each excluding an independent 3%: set {inter.sum():,}")
print("   Revocation: if the provider later flags a share r of approved deposits, the set of anyone withdrawing afterwards")
print("   shrinks by r, and those flagged must leave publicly ('ragequit'), revealing the deposit they made.")

# ---------------------------------------------------------------- 6
line("6. THE ANONYMITY SET IS A SHARED GOOD: JOINING DEPENDS ON WHO ELSE JOINS")
print("   A user joins if benefit v*g(S) exceeds cost c, where S = effective set and g = log2 (bits of privacy).")
print("   With v uniform on [0, 1] and an effective set of 2,000 when everyone joins (S = 2000 x share joining):")
for c in (0.5, 1.0, 1.5, 2.0):
    out = []
    for s0 in (0.001, 0.5):
        s = s0
        for _ in range(200):
            S = max(s * 2000, 1.0); s = float(np.clip(1 - c / max(np.log2(S), 1e-9), 0, 1)) if S > 1 else 0.0
        out.append(s)
    print(f"   cost c = {c}: start almost empty -> share joining {out[0]:.2f}; start half full -> {out[1]:.2f}")
for c in (0.5, 1.0, 1.5, 2.0):
    lo = 1
    while not (1 - c / np.log2(lo + 1) > (lo + 1) / 2000 if lo > 0 else False): lo += 1
    print(f"   cost c = {c}: critical mass about {lo} joiners of 2,000 (below it the share falls to zero)")
print("   An empty pool is always an equilibrium; with these parameters the critical mass is only a handful of users.")
