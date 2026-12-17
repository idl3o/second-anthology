"""Paper 27, Physical Networks on Ledgers: token incentives against measured paid service,
the self-dealing bound, and the verification bound. Inputs are cited in the paper.
Run: python3 depin.py > output.txt"""

HNT_PRICE = (0.167, 0.19, 0.25)   # ATL 14 Aug 2026; ~early Dec 2026 (CMC); an upper Q3 bracket (assumption)
FIL_PRICE = 0.87                  # CoinGecko, early Dec 2026 (page undated)

# Helium (Blockworks Advisory, Q3 2026 tokenholder report)
H = {
 "Q2 2026": dict(hnt_burn=4.38e6, dc_total=3.35e6, dc_iot=23.1e3, issue_total=2.02e6, issue_part=2.02e6, rgb_tb=8_780, r_per_gb=0.143),
 "Q3 2026": dict(hnt_burn=2.98e6, dc_total=718e3, dc_iot=17.7e3, issue_total=13.58e6, issue_part=2.60e6, rgb_tb=6_977, r_per_gb=0.255),
}
# Filecoin (Blockworks Intel, Oct 2026; KuCoin/FilecoinTLDR, Sep 2026)
FIL_BLOCK_REWARD_YR = 21e6
FIL_VESTING_YR = 66.7e6           # ended 15 Oct 2026
FIL_PAY_ARR = 138e3               # Filecoin Pay annualised run rate, 17 Oct 2026
FIL_PAY_ARR_AUG = 59_327          # end Aug 2026
FIL_GAS_BURN_YR = 1.9e6
FIL_RAW_EIB = 1.3
FIL_SERVICE_SHARE0 = 0.05
WARM_TIB_MONTH, FILONE_TB_MONTH = 2.50, 5.99
S3_GB_MONTH, DEEP_ARCHIVE_GB_MONTH = 0.023, 0.00099
# Others
RENDER_REV_YR = 2.65e6            # DefiLlama BME, trailing year
GEOD_REV_Q3 = 2.8e6               # Crypto Briefing, Q3 2026
DEPIN_REV_2025, DEPIN_MCAP = 72e6, 10e9   # Messari via Decrypt

print("=" * 72)
print("1. HELIUM: ISSUANCE AGAINST PAID SERVICE (per quarter)")
for q, d in H.items():
    dc_mob = d["dc_total"] - d["dc_iot"]
    price_gb = dc_mob / (d["rgb_tb"] * 1e3)
    print(f"  {q}: data credits ${d['dc_total']/1e6:.3f}m (mobile ${dc_mob/1e6:.3f}m); rewarded data {d['rgb_tb']:,} TB"
          f" -> paid ${price_gb:.3f} per rewarded GB")
    implied = d["dc_total"] / d["hnt_burn"]
    print(f"    implied average HNT price (DC settled / HNT burned): ${implied:.3f}")
    for p in sorted(set(HNT_PRICE + (round(implied, 3),))):
        part = d["issue_part"] * p; tot = d["issue_total"] * p
        rgb = d["r_per_gb"] * p
        print(f"    HNT ${p:.3f}: participant issuance ${part/1e6:5.2f}m ({part/d['dc_total']:4.2f}x DC); total issuance"
              f" ${tot/1e6:5.2f}m ({tot/d['dc_total']:4.2f}x DC); deployer reward ${rgb:.3f}/GB = {rgb/price_gb:4.2f} of paid price")
    print(f"    self-dealing threshold price p* = paid price / reward per GB = ${price_gb/d['r_per_gb']:.2f} per HNT")
print(f"  change Q2->Q3: DC {H['Q3 2026']['dc_total']/H['Q2 2026']['dc_total']-1:+.0%}; rewarded data "
      f"{H['Q3 2026']['rgb_tb']/H['Q2 2026']['rgb_tb']-1:+.0%}; reward per GB (HNT) {H['Q3 2026']['r_per_gb']/H['Q2 2026']['r_per_gb']-1:+.0%}")

print("=" * 72)
print("2. FILECOIN: ISSUANCE AGAINST PAID SERVICE (per year)")
br = FIL_BLOCK_REWARD_YR * FIL_PRICE
vest = FIL_VESTING_YR * FIL_PRICE
print(f"  block rewards {FIL_BLOCK_REWARD_YR/1e6:.0f}m FIL = ${br/1e6:.1f}m/yr at ${FIL_PRICE}; vesting (to 15 Oct) ${vest/1e6:.1f}m/yr")
print(f"  Filecoin Pay run rate ${FIL_PAY_ARR/1e3:.0f}k/yr (Aug: ${FIL_PAY_ARR_AUG/1e3:.1f}k)")
print(f"  block rewards / on-chain paid service: {br/FIL_PAY_ARR:,.0f}x;  incl. vesting: {(br+vest)/FIL_PAY_ARR:,.0f}x")
print(f"  gas burn {FIL_GAS_BURN_YR/1e6:.1f}m FIL = ${FIL_GAS_BURN_YR*FIL_PRICE/1e6:.2f}m/yr")
tib = FIL_RAW_EIB * 1024**2
print(f"  raw capacity {FIL_RAW_EIB} EiB = {tib/1e6:.2f}m TiB; block reward per TiB-month ${br/tib/12:.2f}")
print(f"  prices per TiB-month: Filecoin Warm ${WARM_TIB_MONTH:.2f}; Fil One ${FILONE_TB_MONTH*1.0995:.2f};"
      f" S3 Standard ${S3_GB_MONTH*1024:.2f}; Deep Archive ${DEEP_ARCHIVE_GB_MONTH*1024:.2f}")
print(f"  revenue if all raw capacity sold at Warm price: ${tib*WARM_TIB_MONTH*12/1e6:,.1f}m/yr = {tib*WARM_TIB_MONTH*12/br:.1f}x block rewards")
print(f"  share of raw capacity paid at Warm price implied by Pay run rate: {FIL_PAY_ARR/(tib*WARM_TIB_MONTH*12):.4%}")
q_br = br / 4
print(f"  block rewards per quarter ${q_br/1e6:.2f}m; each 5pp service step = ${0.05*q_br/1e6:.3f}m per quarter")
print(f"  Filecoin Pay run rate per quarter ${FIL_PAY_ARR/4/1e3:.1f}k")
print("  Solstice gates (Blockworks Intel: 8 steps, $3.5k/quarter rising 2.7x per step to $3.66m):")
for n in range(1, 9):
    T = 3.5e3 * 2.7 ** (n - 1)
    share = 0.05 + 0.05 * n
    print(f"    gate {n}: target ${T/1e3:8.1f}k/q -> service share {share:.0%} = ${share*q_br/1e6:.2f}m/q;"
          f" marginal step ${0.05*q_br/1e6:.3f}m = {0.05*q_br/T:6.2f} per $ of target; cumulative {share*q_br/T:6.2f} per $;"
          f" {'met by current run rate' if FIL_PAY_ARR/4 >= T else 'not yet met'}")
print("=" * 72)
print("3. OTHERS AND THE SECTOR")
print(f"  Render BME revenue ${RENDER_REV_YR/1e6:.2f}m/yr; GEODNET Q3 ${GEOD_REV_Q3/1e6:.1f}m (annualised ${GEOD_REV_Q3*4/1e6:.1f}m)")
print(f"  sector: on-chain revenue 2025 ${DEPIN_REV_2025/1e6:.0f}m vs market cap ${DEPIN_MCAP/1e9:.0f}bn: {DEPIN_MCAP/DEPIN_REV_2025:.0f}x")

print("=" * 72)
print("4. THE VERIFICATION BOUND (model)")
print("  honest unit earns r; faking a unit costs c_f; detection prob q per period; penalty P (stake + future rewards)")
print("  faking is unprofitable iff r <= c_f + q*P. With r in tokens, r$ = r_tok * price.")
for c_f, q, P in [(0.0, 0.0, 0.0), (0.02, 0.1, 0.5), (0.02, 0.5, 0.5)]:
    for p in (0.19, 0.39, 1.0):
        r = H["Q3 2026"]["r_per_gb"] * p
        ok = r <= c_f + q * P
        print(f"    c_f=${c_f:.2f}/GB q={q:.1f} P=${P:.2f}/GB, HNT ${p:.2f}: r=${r:.3f}/GB -> {'safe' if ok else 'faking pays'}")
