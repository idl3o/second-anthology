"""Paper 29, Who Crypto Serves: benefits and harms read together.
1 remittance cost stack; 2 parallel-rate gain; 3 saving in a high-inflation economy; 4 the US harm ledger;
5 global scale; 6 why most retail investors lose: feedback entry."""
import numpy as np
from math import erf, sqrt, log
rng = np.random.default_rng(29)
def line(t): print("=" * 78); print(t)
Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))

line("1. THE REMITTANCE COST STACK (published figures)")
rpw, ssa, sdg, chain = 6.36, 8.46, 3.0, 0.4
print(f"   World Bank global average cost {rpw}%; sub-Saharan Africa {ssa}% (RPW, Q3 2025); SDG target {sdg}%")
print(f"   Banca d'Italia USDC test: on-chain leg about {chain}%; end-to-end 0.3% to 9% (ramps, FX spreads, card fees)")
for inc in (rpw, ssa):
    print(f"   crypto route beats an incumbent at {inc}% only if on-ramp + off-ramp + FX < {inc - chain:.2f}%")
bi = {"Brazil->Italy": (2.21, 4.68), "South Africa corridor": (5.44, 15.23)}
for k, (c, t) in bi.items(): print(f"   {k}: USDC {c}% vs comparator {t}% -> saving {t-c:.2f} points")
print(f"   share of a {rpw}% average cost that the on-chain leg could remove at most: {chain/rpw:.0%} is the chain's own cost;"
      f" the rest ({(rpw-chain)/rpw:.0%}) is outside the chain")

line("2. THE PARALLEL-RATE GAIN (Argentina, 29 September 2023)")
eo, ep = 350.0, 800.0
print(f"   official AR${eo:.0f}/US$, parallel AR${ep:.0f}/US$: gap {ep/eo-1:.1%}")
for amt in (200, 500):
    print(f"   a US${amt} remittance: AR${amt*eo:,.0f} through official channels, AR${amt*ep:,.0f} via stablecoin sold at the parallel rate "
          f"(gain AR${amt*(ep-eo):,.0f}, {ep/eo-1:.0%})")
print("   A 6.36% fee is small beside a 128.6% gap: where controls bind, the exchange rate, not the fee, decides the channel.")

line("3. SAVING IN A HIGH-INFLATION ECONOMY: local cash, a dollar stablecoin, bitcoin (one year)")
for name, pi in (("Argentina 2024", 1.178), ("Nigeria 2024", 0.348)):
    print(f"   {name}: inflation {pi:.1%}; local cash loses {1-1/(1+pi):.0%} of its real value")
e0, e1 = 808.0, 1032.0   # official ARS per USD, end-2023 and end-2024 (approximate)
print(f"   Argentina 2024, dollar holding: peso fell {e1/e0-1:.0%} against the dollar while prices rose 117.8%; a dollar kept "
      f"{e1/e0/2.178:.0%} of its local purchasing power (lost {1-e1/e0/2.178:.0%}), versus {1/2.178:.0%} for peso cash")
print("   A dollar stablecoin keeps its dollar value (less US inflation, about 3%), so its local real return depends on")
print("   whether the currency depreciates faster or slower than prices rise; it removes the cash loss only if the peso tracks inflation.")
print("   Bitcoin held one year, lognormal, zero drift, volatility sigma (an assumption, not a forecast):")
for s in (0.5, 0.7):
    for th in (0.2, 0.5):
        p = Phi((log(1 - th) + 0.5 * s * s) / s)
        print(f"   sigma {s}: probability of losing more than {th:.0%} in dollar terms in a year {p:.0%}")
print("   With Nigeria's 34.8% inflation, cash loses 26% for certain; bitcoin at sigma 0.7 loses >20% with the probability above,")
print("   so bitcoin is a hedge against inflation only on average and only for savers who can wait out its variance.")

line("4. THE US HARM LEDGER (FBI IC3, 2025)")
tot, comp = 11.366e9, 181565
rows = [("all crypto-related", 11.366e9, 181565), ("investment fraud", 7.2e9, 61559),
        ("victims aged 60+", 4.4e9, 44555), ("crypto ATM / kiosk", 389e6, 13460)]
for k, L, n in rows: print(f"   {k:<20} ${L/1e9:>6.2f}bn over {n:>7,} complaints: mean ${L/n:>9,.0f}")
adults, use = 260e6, 0.19
users = adults * use
print(f"   US adults about {adults/1e6:.0f}m (approximate), 19% have ever used crypto (Pew 2026): about {users/1e6:.0f}m people")
print(f"   reported crypto losses per ever-user: ${tot/users:,.0f} a year; complaints per 1,000 ever-users: {1000*comp/users:.1f}")
print(f"   share of crypto losses borne by those 60+: {4.4/11.366:.0%}; Pew: only 10% of those 50+ have used crypto")
print(f"   ratio of crypto losses to all IC3 losses ($20.9bn): {11.366/20.9:.0%}")

line("5. GLOBAL SCALE: REMITTANCE SAVINGS AGAINST SCAM LOSSES")
R, scam, R25 = 685e9, 17e9, 728.6e9
best = R * (rpw - sdg) / 100
print(f"   remittances to low- and middle-income countries 2024: ${R/1e9:.0f}bn")
print(f"   if every dollar moved from {rpw}% to the {sdg}% target: saving ${best/1e9:.1f}bn a year (a rough ceiling: {rpw}% is a simple average for $200)")
print(f"   at the 2025 volume of ${R25/1e9:.1f}bn (IFAD): ${R25*(rpw-sdg)/100/1e9:.1f}bn")
for share, saving in ((0.05, 2.0), (0.2, 2.0), (0.5, 3.36)):
    print(f"   crypto carries {share:.0%} of remittances at {saving} points cheaper: ${R*share*saving/100/1e9:.1f}bn a year")
print(f"   Chainalysis estimated crypto scam revenue 2025: ${scam/1e9:.0f}bn; break-even share at 2 points saving: {scam/(R*0.02):.0%}"
      " (above 100%: not reachable)")
print("   The two sums fall on different people: savings to remittance families in poorer countries, scam losses mostly")
print("   elsewhere; they cannot be netted against each other as welfare, only compared in scale.")

line("6. WHY MOST RETAIL INVESTORS LOSE: ENTRY THAT FOLLOWS PRICE")
def run(paths=2000, years=7, sigma=0.8, mu=0.0, k=3.0):
    D = 365 * years; dt = 1 / 365
    out_u, out_f, med_ret = [], [], []
    for _ in range(paths):
        r = rng.normal((mu - 0.5 * sigma**2) * dt, sigma * sqrt(dt), D)
        lp = np.cumsum(r); P = np.exp(lp)
        trail = np.concatenate([np.zeros(90), lp[90:] - lp[:-90]])
        w = np.exp(k * trail); w[:90] = 1.0; w /= w.sum()          # entry intensity rises with 90-day return
        loss = P[-1] < P                                            # an entrant on day t is under water at the end
        out_u.append(loss.mean()); out_f.append((w * loss).sum()); med_ret.append(P[-1])
    return np.mean(out_u), np.mean(out_f), np.median(med_ret)
for mu in (0.0, 0.3, 0.82):
    for k in (0.0, 2.0, 4.0):
        u, f, m = run(mu=mu, k=k, paths=600)
        print(f"   drift {mu:.2f}/yr, entry sensitivity k {k}: share of entrants under water at end: uniform entry {u:.0%}, "
              f"price-following entry {f:.0%}")
print("   Returns here are i.i.d., so future returns do not depend on entry; yet price-following entry still raises the")
print("   loser share, because buying after rallies concentrates purchases at the path's local highs, measured against a")
print("   common end date.")
print("   Closed form for uniform entry, holding time T: P(loss) = Phi((sigma^2/2 - mu) sqrt(T) / sigma); averaged over T:")
from math import sqrt as _s
for mu in (0.0, 0.3, 0.82):
    Ts = np.linspace(1/365, 7, 2000)
    print(f"   drift {mu:.2f}, sigma 0.8: {np.mean([Phi((0.32 - mu) * _s(T) / 0.8) for T in Ts]):.0%}")
print("   A majority of losers needs no bad timing at all when volatility drag (sigma^2/2 = 0.32) exceeds the drift.")
print("   mu = 0.82 corresponds to a median growth of about 0.5 a year in log terms, roughly bitcoin's 2015-22 record.")
print("   Pooled over paths (all losers / all entrants) instead of averaging each path's share:")
def pooled(mu, k, paths=600, years=7, sigma=0.8):
    D = 365 * years; dt = 1 / 365; num = den = 0.0
    for _ in range(paths):
        r = rng.normal((mu - 0.5 * sigma**2) * dt, sigma * sqrt(dt), D); lp = np.cumsum(r); P = np.exp(lp)
        trail = np.concatenate([np.zeros(90), lp[90:] - lp[:-90]]); w = np.exp(k * trail); w[:90] = 1.0
        num += (w * (P[-1] < P)).sum(); den += w.sum()
    return num / den
for k in (0.0, 4.0):
    print(f"   drift 0.0, k {k}: pooled share under water {pooled(0.0, k):.0%}")
print("   Price-following raises the loser share within a realised history measured at a common date; pooled across")
print("   histories (where heavy entry after rallies is followed by further gains as often as by losses) it does not.")
