"""Paper 6, Stablecoins After the Rules: a sequential-service run model with fire-sale haircuts and
redemption gates, applied to regulated reserve designs, USDC (March 2023) and Tether (30 Sep 2026).
Inputs are cited in the paper; haircuts are stated assumptions. Run: python3 runs.py > output.txt"""

def late_payoff(x, V, lam, h):
    """Per-token payoff to holders who wait, when a fraction x redeems first at par.
    Reserve value V per token: lam liquid at par, the rest (V - lam) sold at haircut h when needed,
    held to maturity at face otherwise."""
    if x <= lam:
        return (V - x) / (1 - x)
    sold = (x - lam) / (1 - h)            # face value of term assets sold to pay x - lam
    rest = V - lam - sold
    return max(rest, 0.0) / (1 - x) if x < 1 else float('nan')

def buffer_needed(lam, h):
    return (1 - lam) * h / (1 - h)

print("=" * 72)
print("1. RUN-PROOF BUFFER: late holders get par after any run iff V >= 1 + (1-lam) h/(1-h)")
designs = [
    ("GENIUS/OCC (5% daily liquid)", 0.05),
    ("MiCA non-significant (20% daily)", 0.20),
    ("BoE systemic (30% at BoE)", 0.30),
    ("MiCA significant (40% daily)", 0.40),
]
for name, lam in designs:
    row = ", ".join(f"h={h:.1%}: {buffer_needed(lam, h):.2%}" for h in (0.001, 0.005, 0.02, 0.05))
    print(f"  {name:34s} {row}")
print("  late payoff at V=1.000, lam=0.05, h=0.5%:",
      ", ".join(f"x={x:.2f}: {late_payoff(x, 1.0, 0.05, 0.005):.4f}" for x in (0.2, 0.5, 0.8, 0.9, 0.95)))
print("  late payoff at V=1.005, lam=0.05, h=0.5%:",
      ", ".join(f"x={x:.2f}: {late_payoff(x, 1.005, 0.05, 0.005):.4f}" for x in (0.2, 0.5, 0.8, 0.9, 0.95)))

print("=" * 72)
print("2. BANK-DEPOSIT EXPOSURE: share of reserve frozen if the largest bank fails")
print("  USDC Mar 2023: $3.3bn at SVB of >$40bn reserves -> about 8%")
for label, share in [("MiCA, G-SII/O-SII cap", 0.25), ("MiCA, other large bank cap", 0.15), ("MiCA, other bank cap", 0.05)]:
    print(f"  {label:30s}: up to {share:.0%} of reserve in one bank")
print("  BoE systemic: 30% at the central bank, no commercial-bank exposure required")

print("=" * 72)
print("3. THE GATE SETS THE PRICE: p = 1 - pi*L - rho*T  (USDC, 10-13 March 2023)")
L, T_days = 0.08, 2.5   # 8% of reserves at SVB; Friday night to Monday morning
for p in (0.86, 0.90):
    for pi in (1.0, 0.5, 0.25):
        rho_T = 1 - p - pi * L
        print(f"  trough {p:.2f}, P(loss)={pi:.2f}: liquidity discount rho*T = {rho_T:.3f};"
              f" rho = {rho_T/T_days:.2%}/day = {rho_T/T_days*365:,.0%}/yr simple")
print(f"  worst case with full loss of the SVB deposit: fundamental floor {1-L:.2f}; trough below it by {1-L-0.86:.2f}")

print("=" * 72)
print("4. TETHER, 30 Sep 2026 (BDO attestation): break-even drawdown on non-GENIUS assets")
assets = {"T-bills + repos": 132.4, "precious metals": 19.08, "bitcoin": 8.37, "equities": 4.18,
          "secured loans": 14.18, "other": 6.0}
assets["unitemised (cash, MMFs, etc.)"] = round(191.45 - sum(assets.values()), 2)
liab, excess = 183.50, 191.45 - 183.50
risky = sum(v for k, v in assets.items() if k not in ("T-bills + repos", "unitemised (cash, MMFs, etc.)"))
print(f"  unitemised remainder treated as permitted: ${assets['unitemised (cash, MMFs, etc.)']:.2f}bn")
print(f"  total assets ${sum(assets.values()):.2f}bn (reported 191.45); liabilities ${liab}bn; excess ${excess:.2f}bn = {excess/liab:.2%}")
print(f"  assets outside GENIUS's permitted list: ${risky:.2f}bn = {risky/liab:.1%} of liabilities")
print(f"  uniform drawdown on them that exhausts the excess: {excess/risky:.1%}")
scen = {"mild": dict(gold=0.10, btc=0.30, eq=0.20, loans=0.05, other=0.10),
        "2022-like": dict(gold=0.15, btc=0.60, eq=0.30, loans=0.20, other=0.30)}
for nm, s in scen.items():
    loss = (assets["precious metals"]*s["gold"] + assets["bitcoin"]*s["btc"] + assets["equities"]*s["eq"]
            + assets["secured loans"]*s["loans"] + assets["other"]*s["other"])
    V = (191.45 - loss) / liab
    print(f"  {nm:9s} scenario loss ${loss:.2f}bn -> reserve per token V = {V:.4f}")
    for lam, h in [(0.05, 0.005)]:
        print(f"    late payoff after a 50% run (lam={lam}, h={h}): {late_payoff(0.5, V, lam, h):.4f}")
