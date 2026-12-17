"""Paper 11, Pricing Blockspace: the Ethereum blob fee controller (EIP-4844 with EIP-7918's reserve, BPO2 parameters)
driven by a stylised demand curve. Integer arithmetic follows the EIP specifications.
Run: python3 fees.py > output.txt"""
import numpy as np

GAS_PER_BLOB = 2**17
BLOB_BASE_COST = 2**13
SCHEDULES = {  # name: (target, max, update fraction)   [EIP-4844, EIP-7691, EIP-7892 via alloy-eips]
    "Cancun (3/6)": (3, 6, 3338477),
    "Prague (6/9)": (6, 9, 5007716),
    "BPO1 (10/15)": (10, 15, 8346193),
    "BPO2 (14/21)": (14, 21, 11684671),
}

def fake_exponential(factor, numerator, denominator):
    i, output, acc = 1, 0, factor * denominator
    while acc > 0:
        output += acc
        acc = (acc * numerator) // (denominator * i)
        i += 1
    return output // denominator

def run(demand_at_reserve, eps=1.0, base_fee_gwei=0.15, blocks=20000, sched="BPO2 (14/21)", reserve=True,
        seed=11, jump_at=None, jump_mult=1.0, choke=1.0):
    """Demand: mean blobs per block n(p) = D * min(1, (c*r/p)^eps), Poisson, capped at max; r = today's reserve
    price per blob, c = choke multiple. Below c*r rollups post what they need (inelastic); above it they economise."""
    tgt, mx, F = SCHEDULES[sched]
    rng = np.random.default_rng(seed)
    base_fee = int(base_fee_gwei * 1e9)
    r_blob = BLOB_BASE_COST * base_fee            # reserve price per blob, wei
    excess = int(F * np.log(r_blob / GAS_PER_BLOB))  # start near the reserve
    fees, used_l, below = [], [], []
    D = demand_at_reserve
    for b in range(blocks):
        if jump_at is not None and b == jump_at:
            D = demand_at_reserve * jump_mult
        fee_gas = fake_exponential(1, excess, F)
        p_blob = fee_gas * GAS_PER_BLOB
        # users pay max(blob fee, nothing else); the reserve acts through the excess update, not as a direct floor
        mean = D * min(1.0, (choke * r_blob / max(p_blob, 1)) ** eps)
        used = int(min(mx, rng.poisson(min(mean, 1e6))))
        fees.append(p_blob); used_l.append(used)
        cond = reserve and BLOB_BASE_COST * base_fee > GAS_PER_BLOB * fee_gas
        below.append(cond)
        if cond:
            excess = excess + used * GAS_PER_BLOB * (mx - tgt) // mx
        else:
            excess = max(0, excess + used * GAS_PER_BLOB - tgt * GAS_PER_BLOB)
    fees = np.array(fees, float); used_l = np.array(used_l)
    # note: the spec floors excess at 0 before the reserve branch; irrelevant here (excess ~1e8 >> target)
    return dict(fees=fees, used=used_l, r=r_blob, below=float(np.mean(below[2000:])), tgt=tgt, mx=mx)

def summary(d, skip=2000):
    f, u = d['fees'][skip:], d['used'][skip:]
    rev = (f * u).sum() / len(u) / 1e18  # ETH per block
    return (f"mean blobs {u.mean():5.2f} (target {d['tgt']})  median fee/reserve {np.median(f)/d['r']:7.3f}  "
            f"below-reserve blocks {d['below']:5.1%}  blob revenue {rev*7200:9.4f} ETH/day  "
            f"per blob {np.median(f)/1e18:.2e} ETH")

print("=" * 78)
print("1. CONTROLLER ARITHMETIC: largest change in the blob base fee per block, by schedule")
for name, (t, m, F) in SCHEDULES.items():
    up = np.exp((m - t) * GAS_PER_BLOB / F) - 1; dn = 1 - np.exp(-t * GAS_PER_BLOB / F)
    print(f"  {name:14s} full block: +{up:5.1%}   empty block: -{dn:5.1%}   (up/down ratio {up/dn:.2f})")
print("  Under the reserve (EIP-7918), excess rises by used*(max-target)/max: a full BPO2 block lifts the fee by "
      f"{np.exp(21*7/21*GAS_PER_BLOB/11684671)-1:.1%}, an empty one leaves it unchanged.")
print("=" * 78)
print("2. THE RESERVE PRICE AND THE BURN SHARE (accounting identities)")
for g in (0.05, 0.15, 0.5, 1.0, 5.0):
    r = BLOB_BASE_COST * g * 1e9 / 1e18
    print(f"  base fee {g:5.2f} gwei -> reserve {r:.2e} ETH per blob")
print("  If blobs are priced at the reserve, blob fees / execution base-fee burn = 8192 * n / g_used.")
for n, gu in ((6.16, 30e6), (6.16, 45e6), (14, 30e6), (21, 30e6)):
    print(f"   n = {n:5.2f} blobs, gas used {gu/1e6:.0f}M -> {BLOB_BASE_COST*n/gu:.3%}")
print(f"  Published one-day figures (Grey, 12 Nov 2026): 0.055 ETH for 44,364 blobs = {0.055/44364:.2e} ETH/blob; "
      f"blob/gas burn = {0.055/30.7:.3%}")
print(f"  Implied execution base fee if blobs paid the reserve: {0.055/44364/8192*1e9:.3f} gwei")
print("=" * 78)
print("3. TODAY'S REGIME: inelastic need of 6.16 blobs per block below the choke price c*r (BPO2, base fee 0.15 gwei)")
for c in (1.0, 10.0, 100.0):
    print(f"  choke c={c:5.0f}: " + summary(run(6.16, choke=c)))
print("  Stationarity identity: share of blocks below reserve = (1 - n/T)/(1 - n/M)")
for (n, T, M) in ((6.16, 14, 21), (6.16, 10, 15)):
    print(f"   n={n}, T={T}, M={M}: {(1-n/T)/(1-n/M):.1%}")
print("  same demand without EIP-7918 (pure EIP-4844):")
d = run(6.16, reserve=False)
print("  " + summary(d) + f"   min fee per blob gas {d['fees'][2000:].min()/GAS_PER_BLOB:.0f} wei")
print("=" * 78)
print("4. LIFT-OFF: growth in need before scarcity, not the reserve, sets the price (eps = 1, choke c = 10)")
for mult in (1.0, 1.5, 2.0, 2.2, 2.4, 2.6, 3.0, 4.0, 6.0):
    print(f"  need x{mult:3.1f} ({6.16*mult:5.1f} blobs): " + summary(run(6.16 * mult, choke=10.0)))
print("=" * 78)
print("5. CAPACITY OUTRUNS DEMAND: the same need (6.16 blobs, c = 10) under each schedule")
for name in SCHEDULES:
    print(f"  {name:14s} " + summary(run(6.16, sched=name, choke=10.0)))
print("  Without the reserve (as before Fusaka):")
for name in SCHEDULES:
    d = run(6.16, sched=name, reserve=False, choke=10.0)
    print(f"  {name:14s} " + summary(d) + f"  median fee per blob gas {np.median(d['fees'][2000:])/GAS_PER_BLOB:.0f} wei")
print("=" * 78)
print("6. STEP RESPONSE: need jumps from 6.16 to 30 blobs at block 5000 (BPO2, eps = 1); blocks until the fee reaches 90% of clearing")
for c in (1.0, 10.0, 100.0):
    d = run(6.16, eps=1.0, jump_at=5000, jump_mult=30 / 6.16, blocks=9000, choke=c)
    pstar = c * d['r'] * (30 / 14)            # n(p*) = 14
    f = d['fees']; hit = np.where(f[5000:] >= 0.9 * pstar)[0]
    t = int(hit[0]) if len(hit) else None
    full = (d['used'][5000:5000 + t] == 21).mean() if t else float('nan')
    print(f"  choke c={c:5.0f}: clearing p*/r = {pstar/d['r']:6.1f}; reached after {t} blocks (~{(t or 0)*12/60:.0f} min); "
          f"full blocks meanwhile {full:.0%}; analytic minimum {np.log(0.9*pstar/d['r'])/np.log(1.0817):.0f} blocks")
print("  While the fee climbs, inclusion is rationed by priority fees and block space at the 21-blob cap, not by the base fee.")
