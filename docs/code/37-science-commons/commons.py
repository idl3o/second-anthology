"""Paper 37, Science and Commons on Chain: computations.

1. Pooled credits with a floor eligibility rule: arbitrage drags the pool to the bottom (Prop 1).
2. Reward per artifact and spam: interior optimum for one spammer, free-entry spam share (Prop 2).
3. Scale comparisons from published figures.
"""
import numpy as np

print("=== 1. Pool with floor eligibility and redeemer's choice ===")
rng = np.random.default_rng(37)
# Eligible credits: market values (USD/t) across types/vintages, illustrative calibration:
# old renewables ~$1-2 (mid-2021), REDD ~$4, newer/higher-quality $6-15
n = 30_000
types = rng.choice(["old renewable", "REDD", "newer/high-quality"], size=n, p=[0.6, 0.25, 0.15])
val = np.where(types == "old renewable", rng.uniform(1, 2, n),
       np.where(types == "REDD", rng.uniform(3, 5, n), rng.uniform(6, 15, n)))
print(f"eligible supply mean value ${val.mean():.2f}/t; median ${np.median(val):.2f}; min ${val.min():.2f}")
def simulate(fee_dep=0.0, fee_red=0.0, rounds=60, p0=6.5, seed=1):
    r_ = np.random.default_rng(seed)
    outside = val.copy()                 # credits held outside the pool (owners can deposit)
    pool = np.array([])                  # values of credits inside the pool
    p = p0
    hist = []
    for t in range(rounds):
        # deposit: owner deposits credit if pool token price net of fee exceeds credit's own value
        dep = outside < p * (1 - fee_dep)
        # only a fraction act each round (frictions)
        dep &= r_.random(outside.size) < 0.2
        pool = np.concatenate([pool, outside[dep]])
        outside = outside[~dep]
        # redeem: token holders redeem the best credits worth more than p (plus fee)
        if pool.size:
            red = pool > p * (1 + fee_red)
            red &= r_.random(pool.size) < 0.5
            outside = np.concatenate([outside, pool[red]])  # redeemed credit sold/retired outside
            pool = pool[~red]
        # token price: market prices token at expected value of a credit redeemable from pool,
        # but best credits get redeemed first, so price moves toward pool mean of remaining credits
        if pool.size:
            p = 0.5 * p + 0.5 * pool.mean()
        hist.append((t, p, pool.size, pool.mean() if pool.size else np.nan,
                     (pool < 2).mean() if pool.size else np.nan))
    return hist
for fees in [(0, 0), (0.05, 0.05), (0.2, 0.2)]:
    h = simulate(*fees)
    print(f"fees dep/red {fees}: start p=$6.50 -> after 10 rounds p=${h[9][1]:.2f}, after 60 p=${h[-1][1]:.2f}; pool size {h[-1][2]}; share of pool < $2/t {h[-1][4]:.2f}")
# Allow-list (CHAR-style): only one narrow quality band eligible
band = val[(val >= 6) & (val <= 15)]
print(f"allow-list pool (only $6-15 credits): floor ${band.min():.2f}, mean ${band.mean():.2f}: pool converges to the band's floor, not the market's")
print("CarbonPlan (Apr 2022): >21.6m Verra credits bridged since Oct 2021; 84.8% pre-2013 registration; 28% 'zombie'; BCT $5-8 at launch -> $3-4")

print("\n=== 2. Reward per artifact and spam ===")
def one_spammer(R, H, wh, ws, c):
    # maximize R*x*ws/(H*wh + x*ws) - c*x
    x = (np.sqrt(R * ws * H * wh / c) - H * wh) / ws
    x = max(x, 0.0)
    gain = R * x * ws / (H * wh + x * ws) - c * x
    return x, gain
def free_entry_share(R, H, wh, ws, c):
    # spam enters until marginal reward per spam unit equals cost: R*ws/(H*wh + X*ws) = c
    X = max(R / c - H * wh / ws, 0.0)
    return X * ws / (H * wh + X * ws)
R = 1_000_000.0   # reward pool per period (illustrative)
H = 10_000        # honest artifacts registered
for metric, wh, ws in [("count of packages", 1.0, 1.0), ("real dependents (spam earns 1/100)", 1.0, 0.01)]:
    for c in [0.01, 1.0, 10.0, 100.0]:
        x, g = one_spammer(R, H, wh, ws, c)
        s = free_entry_share(R, H, wh, ws, c)
        print(f"{metric:36s} cost/spam ${c:7.2f}: one spammer x*={x:12.0f}, gain ${g:10.0f}; free-entry spam share {s:.3f}")
print("Spam pays iff R/(H*wh) > c/ws: reward per honest metric unit exceeds cost per spam metric unit.")
print(f"Threshold check at count metric: R/H = ${R/H:.0f} per package vs cost c.")
print("Observed: ~15,000 spam npm packages (Apr 2024, rewards shut off after ~3 weeks); 281,512 overnight (Jul 2024); >150,000 (Nov 2025); >1% of npm")

print("\n=== 3. Scale ===")
vita, nih = 4.7e6, 47.035e9
print(f"VitaDAO deployed ${vita/1e6:.1f}m over 31 projects; NIH FY2025 ${nih/1e9:.3f}bn; ratio 1:{nih/vita:,.0f}")
print(f"BCT on-chain market cap ~$13,019 at ~$0.00083 => ~{13019/0.00083/1e6:.1f}m tokens (from DefiLlama)")
print("ICVCM (Aug 2024): ~236m unretired renewable credits (32% of market) fail CCP additionality")
print("West et al. (2023): 5.4m of 89m potential REDD credits (6%) linked to additional reductions")

print("\n=== 4. Raising c with a slashable stake ===")
# A registrant posts stake K per artifact, lost with probability q if the artifact is spam.
# Expected cost of spam = c0 + q*K; spam deterred (count metric) iff q*K >= R/H - c0.
reward_per = R / H
for q in [0.05, 0.10, 0.25, 0.5]:
    K = reward_per / q
    print(f"detection prob {q:.2f}: stake per artifact needed ${K:,.0f} (reward per artifact ${reward_per:.0f}); honest capital lock for 10 packages ${10*K:,.0f}")
print("\n=== 5. Offsetting with credits of low additionality ===")
for a in [0.06, 0.25, 0.5, 1.0]:
    print(f"additionality {a:.2f}: 1,000 tokens retired -> {1000*a:.0f} t verified reduction; tokens needed for 1,000 t real: {1000/a:,.0f}")
