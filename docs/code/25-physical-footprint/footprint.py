"""Paper 25, The Physical Footprint: energy per unit of security, the equilibrium energy of proof of work,
the Landauer floor against real hardware, and an e-waste reconciliation.
Inputs are cited in the paper. Run: python3 footprint.py > output.txt"""
import math

# ---------- inputs ----------
HOURS = 8760
# Bitcoin
BTC_PRICE_7DEC = 48_284                 # paper 3 (CoinGecko, 7 Dec 2026)
BTC_GROSS_7DEC = 7.99e9                 # paper 3: issuance + fees, $/yr at 7 Dec price
BTC_GROSS_POST2028 = 4.02e9             # paper 3: after 2028 halving, same price and fees
BTC_VALUE = 971.47e9                    # paper 3: market value
BTC_ATTACK_HOUR = BTC_GROSS_7DEC / HOURS  # Budish floor, $/hour of majority hash
HASHRATE_THS = 1_033e6                  # 1,033 EH/s, 7-day SMA, Hashrate Index 23 Nov 2026
E_SURVEY_TWH = {"CCAF 2025 report (mid-2024)": 138.0, "CCAF prelim. (Dec 2025 rate)": 190.0}
ELEC_MEDIAN = 45.0                      # $/MWh, CCAF 2025 median electricity-only
ELEC_ALLIN = 55.5                       # $/MWh, all-in
EM_BTC_MT = 39.8                        # MtCO2e, CCAF 2025 (survey method)
# Ethereum and Solana
ETH_TWH, ETH_VALUE, ETH_SLASHABLE = 7.87e-3, 307.64e9, 21.59e9     # CCAF 2026; paper 3
ETH_EM_KT = 2.37
SOL_TWH, SOL_VALUE, SOL_STAKE20 = 13.48e-3, 52.44e9, 5.33e9        # CCAF via CMC 2026; paper 3
ETH_PREMERGE_TWH = 23.0                 # CCRI 2022 (~2.4 GW continuous per CCAF 2026)

# hardware
J_TH_BEST = 9.5                         # Antminer S23 Hydro 3U (2026)
J_TH_S21 = 17.5                         # Antminer S21 (2023/24), 200 TH/s, 3.5 kW, 15.4 kg
S21_TH, S21_KG = 200.0, 15.4
# physics
K_B, T = 1.380649e-23, 300.0
LANDAUER = K_B * T * math.log(2)        # J per erased bit
BITOPS_PER_HASH = (1e5, 3e5, 1e6)       # irreversible bit operations per double-SHA-256 (low, central, high)

def twh(x): return f"{x:,.1f} TWh"
print("=" * 72)
print("1. THREE ESTIMATES OF BITCOIN'S ELECTRICITY")
for k, v in E_SURVEY_TWH.items():
    gw = v * 1e12 / HOURS / 1e9
    print(f"  survey   {k:32s} {twh(v):>12}  = {gw:5.1f} GW; implied fleet J/TH at 1,033 EH/s: {gw*1e9/HASHRATE_THS:5.1f}")
for jth, lab in [(J_TH_BEST, "all S23-class (9.5 J/TH)"), (J_TH_S21, "all S21-class (17.5 J/TH)"), (25.0, "fleet mean 25 J/TH")]:
    p = HASHRATE_THS * jth * 1.10      # PUE 1.10 (CBECI best-guess)
    print(f"  bottom-up {lab:31s} {twh(p*HOURS/1e12):>12}  ({p/1e9:5.1f} GW, PUE 1.10)")
print("  top-down (Proposition 1): E = phi * R / p")
for phi in (0.5, 0.6, 0.8, 1.0):
    for price in (ELEC_MEDIAN, ELEC_ALLIN):
        e = phi * BTC_GROSS_7DEC / price / 1e6   # MWh -> TWh
        print(f"    phi={phi:.1f} p=${price:5.1f}/MWh  R=$7.99bn -> {twh(e)}")
print(f"  revenue at 7 Dec price would pay for at most {BTC_GROSS_7DEC/ELEC_MEDIAN/1e6:,.0f} TWh at the median price;")
print(f"  the 190 TWh rate would cost ${190e6*ELEC_MEDIAN/1e9:,.2f}bn a year at $45/MWh, {190e6*ELEC_MEDIAN/BTC_GROSS_7DEC:.0%} of 7 Dec revenue")
print("  after the 2028 halving (same price, fees): ", ", ".join(
    f"phi={phi}: {twh(phi*BTC_GROSS_POST2028/ELEC_MEDIAN/1e6)}" for phi in (0.6, 1.0)))

print("=" * 72)
print("2. ENERGY PER UNIT OF SECURITY")
btc_e = 190.0
rows = [
    ("Bitcoin (190 TWh)", btc_e, BTC_VALUE),
    ("Bitcoin (138 TWh)", 138.0, BTC_VALUE),
    ("Ethereum", ETH_TWH, ETH_VALUE),
    ("Solana", SOL_TWH, SOL_VALUE),
]
print(f"  {'chain':20s} {'energy/yr':>12} {'value secured':>14} {'Wh per $ secured per yr':>24}")
for n, e, v in rows:
    print(f"  {n:20s} {e:12.4f} {v/1e9:12.1f}bn {e*1e12/v:24.4f}")
print(f"  ratio Bitcoin(190)/Ethereum per $ secured: {(190e12/BTC_VALUE)/(ETH_TWH*1e12/ETH_VALUE):,.0f}x")
print(f"  ratio Bitcoin(138)/Ethereum per $ secured: {(138e12/BTC_VALUE)/(ETH_TWH*1e12/ETH_VALUE):,.0f}x")
print(f"  ratio Solana/Ethereum per $ secured:        {(SOL_TWH/SOL_VALUE)/(ETH_TWH/ETH_VALUE):,.1f}x")
# PoW: energy per $ of hourly attack cost
for e in (138.0, 190.0):
    eh = e * 1e9 / HOURS   # kWh per hour
    print(f"  Bitcoin {e:.0f} TWh: {eh/1e6:5.1f} GWh per hour of honest mining vs attack floor ${BTC_ATTACK_HOUR/1e6:.2f}m/h"
          f" -> {eh/BTC_ATTACK_HOUR:5.1f} kWh per $ of hourly attack cost")
for phi in (0.6, 1.0):
    print(f"  Proposition 2 check: phi/p = {phi}/{ELEC_MEDIAN} $/MWh = {phi/ELEC_MEDIAN*1e3:5.1f} kWh per $")
print(f"  Ethereum: {ETH_TWH*1e12/ETH_SLASHABLE:.3f} Wh per $ of slashable stake per year")
print(f"  Solana:   {SOL_TWH*1e12/SOL_STAKE20:.3f} Wh per $ of threshold stake (20%) per year")
print(f"  Ethereum pre-Merge {ETH_PREMERGE_TWH} TWh -> post {ETH_TWH*1e3:.2f} GWh: reduction {1-ETH_TWH/ETH_PREMERGE_TWH:.4%}")
print(f"  emissions per $bn secured per yr: BTC {EM_BTC_MT*1e3/(BTC_VALUE/1e9):.1f} ktCO2e; ETH {ETH_EM_KT/(ETH_VALUE/1e9):.4f} ktCO2e")

print("=" * 72)
print("3. THE LANDAUER FLOOR AGAINST REAL HARDWARE")
print(f"  kT ln 2 at {T:.0f} K = {LANDAUER:.3e} J per erased bit")
for ops in BITOPS_PER_HASH:
    jth = ops * LANDAUER * 1e12
    print(f"  {ops:8.0e} bit-ops/hash -> floor {jth:.2e} J/TH; S23 gap {J_TH_BEST/jth:9.0f}x; S21 gap {J_TH_S21/jth:9.0f}x;"
          f" network at floor {HASHRATE_THS*jth/1e6:6.2f} MW")
print(f"  Ethereum, all of it: {ETH_TWH*1e12/HOURS/1e6:.2f} MW")
gap = J_TH_BEST/(3e5*LANDAUER*1e12)
print(f"  doublings of efficiency left to the floor (central): {math.log2(gap):.1f}")

print("=" * 72)
print("4. HARDWARE MASS AND TURNOVER (e-waste reconciliation)")
units = HASHRATE_THS / S21_TH
mass_kt = units * S21_KG / 1e6
print(f"  installed fleet if S21-equivalent: {units/1e6:.2f}m units, {mass_kt:,.1f} kt")
for life in (1.3, 2.0, 3.0, 4.0, 5.0, 6.0):
    print(f"    economic life {life:3.1f} yr -> retired {mass_kt/life:6.1f} kt/yr; if 86.9% resold/repurposed/recycled -> landfill-bound {mass_kt/life*0.131:5.1f} kt/yr")
print("  published: de Vries & Stoll 30.7 kt (May 2021; life < 1.29 yr, all retirements counted)")
print("             CCAF 2.3 kt (2024; 61.8 EH/s = 11.1% of hash rate phased out, 86.9% repurposed/recycled, remainder counted)")
dv = mass_kt / 1.29
cc = mass_kt * 0.111 * 0.131
print(f"  same 2026 fleet, de Vries convention (1.29 yr, all counted): {dv:5.1f} kt/yr")
print(f"  same 2026 fleet, CCAF convention (11.1%/yr retired, 13.1% counted): {cc:5.2f} kt/yr")
print(f"  ratio of conventions on one fleet: {dv/cc:5.0f}x  (life factor {1/1.29/0.111:4.1f}x, counting factor {1/0.131:4.1f}x); published ratio {30.7/2.3:4.1f}x")
print("=" * 72)
print("5. FLEXIBILITY")
print(f"  CCAF: 888 GWh curtailed in 2023 = {888e-3/138:.2%} of 138 TWh (network); {888e-3/(138*0.48):.2%} of respondents' implied use (48% of activity)")
print(f"  Riot Aug 2023: $31.7m credits vs 333 BTC (~$8.9m) mined: credits {31.7/8.9:.1f}x mining revenue")

print("=" * 72)
print("6. HASHPRICE CHECK (Hashrate Index, 23 Nov 2026: $29.36 per PH/s per day)")
HP = 29.36 / 1000   # $ per TH/s per day
for jth in (J_TH_BEST, J_TH_S21, 25.0, 30.0):
    kwh = jth * 24 / 1000 * 1.10
    for price in (ELEC_MEDIAN, ELEC_ALLIN):
        print(f"  {jth:5.1f} J/TH at ${price}/MWh: electricity {kwh*price/1000/HP:5.0%} of revenue")
hp_rev = HP*HASHRATE_THS*365
print(f"  hashprice x hashrate, annualised: ${hp_rev/1e9:,.2f}bn at 23 Nov price; scaled to 7 Dec price ${hp_rev*BTC_PRICE_7DEC/61_606/1e9:,.2f}bn (paper 3: $7.99bn)")
for jth in (J_TH_S21, 25.0):
    kwh = jth * 24 / 1000 * 1.10
    print(f"  at 7 Dec price, {jth} J/TH at $45/MWh: electricity {kwh*ELEC_MEDIAN/1000/(HP*BTC_PRICE_7DEC/61_606):5.0%} of revenue")
