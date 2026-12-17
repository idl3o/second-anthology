"""Paper 35, Play, Ownership and Virtual Economies: investigation script (numpy only).
1. Prop 1: open-exit play-to-earn without outside revenue: average earnings over a tenure = entry spend - fees.
2. Calibration to Axie (Oct 2021): SLP mint/burn, cash-out implied, entrants required.
3. Prop 2: growth needed for lifetime earnings above the net entry price (closed form).
4. Closed vs open economies: EVE money-supply growth vs Axie token supply."""
import numpy as np

print("=" * 72); print("1. Prop 1: steady-state accounting of an open-exit game economy"); print("=" * 72)
entry = 350.0      # USD, minimum team of 3 Axies (Oct 2021)
fees = 0.0425      # marketplace take to treasury
for tenure in (30, 90, 180):
    delta = 1 / tenure
    per_day = entry * delta * (1 - fees)
    print(f"  mean tenure {tenure:3d} days: cash available to all players = ${per_day:.2f}/player/day; over a tenure ${per_day*tenure:.0f} vs ${entry:.0f} paid in")
print("  In steady state (players constant, no outside revenue), players as a group recover entry spend minus fees: negative-sum.")

print(); print("=" * 72); print("2. Calibration to Axie, October 2021"); print("=" * 72)
dau = 2.0e6
for mint, burn in ((100e6, 50e6), (150e6, 60e6), (200e6, 100e6)):
    for p in (0.05, 0.07, 0.10):
        cash = p * (mint - burn)
        print(f"  mint {mint/1e6:.0f}m, burn {burn/1e6:.0f}m SLP/day, price ${p:.2f}: SLP sold for cash ~${cash/1e6:.1f}m/day = ${cash*365/1e9:.2f}bn/yr; "
              f"= {cash/entry:,.0f} new $350 entrants/day; ${cash/dau:.2f} per DAU")
wage = 537 / 50.0   # NCR minimum wage PHP 537/day (2021) at ~50 PHP/USD
need = wage * dau
print(f"  To pay every DAU the Manila minimum wage (~${wage:.2f}/day): ${need/1e6:.1f}m/day = {need/entry:,.0f} entrants/day = ${need*365/1e9:.1f}bn/yr")
print(f"  Season 20 (Feb 2022): emissions cut by >130m SLP/day (-56% of daily supply) -> pre-cut supply ~{130/0.56:.0f}m/day")

print(); print("=" * 72); print("3. Prop 2: earnings above the churn rate require growth"); print("=" * 72)
# cash per player per day = k * E/N = k * (delta + g), k = entry spend net of fees, g = daily growth of N
k = entry * (1 - fees)
for w in (1.0, 3.15, 10.74):
    for tenure in (30, 90, 180):
        delta = 1 / tenure
        g = w / k - delta
        dbl = np.log(2) / np.log(1 + g) if g > 0 else float("inf")
        print(f"  pay ${w:5.2f}/player/day, tenure {tenure:3d}d: required growth {g*100:+.2f}%/day"
              + (f" (doubling every {dbl:.0f} days; x{(1+g)**365:,.0f} a year)" if g > 0 else " (shrinking player base suffices)"))

print(); print("=" * 72); print("4. Closed vs open"); print("=" * 72)
print("  EVE (closed: ISK cannot legally be cashed out): money supply +5.5% in Nov 2025, ~+7.5% y/y; ISK spent 1,115.6tn in Nov 2025")
print("  Axie (open): DAU ~2.7m peak -> ~250,000 (Apr 2023) -> ~5,500 (2026, DappRadar via Caladan); SLP -99% from peak")
