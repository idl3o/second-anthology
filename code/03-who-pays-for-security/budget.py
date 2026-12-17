"""Who pays for consensus security: annual payments by payer, transfer vs consumption, and value secured.
Inputs are cited in the paper (as of late Nov / 7 Dec 2026). Run: python3 budget.py"""

# prices, 7 Dec 2026 (CoinGecko via Cryptoticker)
BTC, ETH, SOL = 48_284, 1_466, 61.41

# Bitcoin
BTC_SUBSIDY, BTC_FEE_BLOCK, BLOCKS_YR = 3.125, 0.0229, 6*24*365
BTC_SUPPLY = 20.12e6                       # derived from issuance schedule
# Ethereum (stake.fish, 24 Nov 2026; TokenPost 9 Nov 2026; DefiLlama via Castle Labs 8 Dec 2026)
ETH_ISSUE_YR = 1.09e6                      # annualised from last 30 days
ETH_EL_SHARE = 0.05                        # priority fees + MEV as share of issuance (Sep-Oct 2026)
ETH_BURN_30D = 3_298
ETH_SUPPLY, ETH_STAKED = 122_247_062, 44_190_774   # supply 24 Nov (stake.fish); stake 9 Nov (TokenPost, which gives 35.38% on its own supply basis)
ETH_STABLES = 128.43e9
# Solana (Bitcoinist 8 Nov 2026; Helius Jun 2026; Blockworks Q3 2026; Castle Labs)
SOL_STAKED, SOL_STAKED_SHARE = 434.15e6, 0.6814
SOL_INFL_JUN = 0.0382                      # 1 Jun 2026, old schedule (-15%/yr)
SOL_Q3_STAKER_REV, SOL_Q3_ISSUE_SHARE, SOL_Q3_REV = 495.0e6, 0.98, 75.7e6
SOL_STABLES = 13.31e9
SOL_Q3_STAKED_USD, SOL_Q3_STAKED = 52.6e9, 441e6   # Blockworks Q3: staked value and record staked SOL -> implied Q3 price
STOLEN_2025 = 3.41e9                       # Chainalysis, Jan-early Dec 2025

def bn(x): return f"${x/1e9:,.2f}bn"
def pct(x): return f"{x:.2%}"
rows=[]

# --- Bitcoin ---
b_issue = BTC_SUBSIDY*BLOCKS_YR*BTC; b_fees = BTC_FEE_BLOCK*BLOCKS_YR*BTC
b_mcap = BTC_SUPPLY*BTC; b_gross = b_issue+b_fees
print("BITCOIN")
print(f"  issuance {bn(b_issue)}/yr ({pct(BTC_SUBSIDY*BLOCKS_YR/BTC_SUPPLY)} of supply); fees {bn(b_fees)}/yr; gross {bn(b_gross)}")
print(f"  paid by holders (dilution) {pct(b_issue/b_gross)}, by users (fees) {pct(b_fees/b_gross)}")
print(f"  value secured (market value) {bn(b_mcap)}; gross / value = {pct(b_gross/b_mcap)}")
print(f"  after 2028 halving, same price & fees: gross {bn(b_issue/2+b_fees)} = {pct((b_issue/2+b_fees)/b_mcap)} of value; fees needed to restore gross: x{(b_gross-b_issue/2)/b_fees:.0f}")
rows.append(("Bitcoin",b_gross,b_mcap))

# --- Ethereum ---
e_issue = ETH_ISSUE_YR*ETH; e_el = ETH_EL_SHARE*e_issue; e_burn = ETH_BURN_30D*365/30*ETH
e_share = ETH_STAKED/ETH_SUPPLY; e_mcap = ETH_SUPPLY*ETH; e_gross = e_issue+e_el
e_transfer = e_issue*(1-e_share)
print("ETHEREUM")
print(f"  issuance {bn(e_issue)}/yr ({pct(ETH_ISSUE_YR/ETH_SUPPLY)} of supply); check 166.3*sqrt(S) = {166.3*ETH_STAKED**0.5/1e6:.3f}m ETH")
print(f"  priority fees + MEV ~{bn(e_el)}/yr; base-fee burn ~{bn(e_burn)}/yr; gross to stakers {bn(e_gross)}")
e_net = e_issue-e_burn; e_users = e_el+e_burn
print(f"  staked share {pct(e_share)}; net issuance {pct((ETH_ISSUE_YR-ETH_BURN_30D*365/30)/ETH_SUPPLY)} of supply")
print(f"  NET INCIDENCE of gross {bn(e_gross)}: users (fees+MEV+burn) {bn(e_users)} ({pct(e_users/e_gross)}); non-stakers {bn(e_net*(1-e_share))} ({pct(e_net*(1-e_share)/e_gross)}); stakers' self-payment {bn(e_net*e_share)} ({pct(e_net*e_share/e_gross)})")
print(f"  value secured: market value {bn(e_mcap)} + stablecoins {bn(ETH_STABLES)} = {bn(e_mcap+ETH_STABLES)}; gross / value = {pct(e_gross/(e_mcap+ETH_STABLES))}")
print(f"  slashable at 1/3 of stake: {bn(ETH_STAKED*ETH/3)} = {pct(ETH_STAKED*ETH/3/(e_mcap+ETH_STABLES))} of value secured")
rows.append(("Ethereum",e_gross,e_mcap+ETH_STABLES))

# --- Solana ---
s_supply = SOL_STAKED/SOL_STAKED_SHARE
s_infl_dec = SOL_INFL_JUN*0.85**0.5          # half a year of -15%/yr disinflation
s_issue = s_infl_dec*s_supply*SOL
s_q3_issue_yr = SOL_Q3_STAKER_REV*SOL_Q3_ISSUE_SHARE*4
q3_price = SOL_Q3_STAKED_USD/SOL_Q3_STAKED
s_rev_yr = SOL_Q3_REV/q3_price*4*SOL          # Q3 fees+tips in SOL, annualised, valued at Dec price
s_mcap = s_supply*SOL; s_transfer = s_issue*(1-SOL_STAKED_SHARE)
print("SOLANA")
print(f"  supply ~{s_supply/1e6:,.0f}m SOL; inflation ~{pct(s_infl_dec)} (Dec 2026, old schedule); issuance at Dec price {bn(s_issue)}/yr")
print(f"  cross-check: Q3 2026 staker revenue x 98% issuance, annualised at Q3 prices = {bn(s_q3_issue_yr)}/yr")
print(f"  implied Q3 SOL price ${q3_price:,.2f}; fees + tips (REV) in SOL annualised, at Dec price: {bn(s_rev_yr)}/yr")
print(f"  NET INCIDENCE of gross {bn(s_issue+s_rev_yr)}: users {bn(s_rev_yr)} ({pct(s_rev_yr/(s_issue+s_rev_yr))}); non-stakers {bn(s_transfer)} ({pct(s_transfer/(s_issue+s_rev_yr))}); stakers' self-payment {bn(s_issue*SOL_STAKED_SHARE)} ({pct(s_issue*SOL_STAKED_SHARE/(s_issue+s_rev_yr))})")
print(f"  value secured: market value {bn(s_mcap)} + stablecoins {bn(SOL_STABLES)} = {bn(s_mcap+SOL_STABLES)}; gross / value = {pct((s_issue+s_rev_yr)/(s_mcap+SOL_STABLES))}")
print(f"  stake at threshold / gross payment: ETH {ETH_STAKED*ETH/3/e_gross:.1f}x, SOL {SOL_STAKED*SOL*0.2/(s_issue+s_rev_yr):.1f}x")
print(f"  20% of stake (Alpenglow threshold): {bn(SOL_STAKED*SOL*0.2)} = {pct(SOL_STAKED*SOL*0.2/(s_mcap+SOL_STABLES))} of value secured; not slashable")
rows.append(("Solana",s_issue+s_rev_yr,s_mcap+SOL_STABLES))

tot=sum(r[1] for r in rows)
print("TOTAL")
print(f"  gross consensus security payments, three chains: {bn(tot)}/yr; of which Bitcoin {pct(rows[0][1]/tot)}")
print(f"  funds stolen in 2025 (Chainalysis, all chains, above consensus): {bn(STOLEN_2025)} = {pct(STOLEN_2025/tot)} of the three chains' consensus spend")
