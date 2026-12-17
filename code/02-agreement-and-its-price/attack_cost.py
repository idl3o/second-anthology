"""Price of a safety attack on three chains, from cited inputs (as of 7 Dec 2026).
Every input is listed with its source in the paper's reference list. Run: python3 attack_cost.py"""

# --- inputs (cited in the paper) ---
BTC_USD = 48_284          # CoinGecko via Cryptoticker, 7 Dec 2026 06:51 UTC
ETH_USD = 1_466           # same source, 03:48 UTC
SOL_USD = 61.41           # same source, 03:48 UTC
BTC_SUBSIDY = 3.125       # BTC per block since April 2024 halving
BTC_FEES_PER_BLOCK = 0.0229   # Luxor average, 16 Nov 2026 (via CryptoSlate)
BTC_DIFFICULTY = 134.82e12    # after 14 Nov 2026 adjustment (via CryptoSlate)
BTC_SUPPLY = 20.12e6      # derived: ~19.69M at the April 2024 halving + 450 BTC/day x ~961 days
ETH_STAKED = 44_190_774   # 9 Nov 2026 (TokenPost)
SOL_STAKED = 434.15e6     # 8 Nov 2026 (Bitcoinist / Cryptoticker)
ETH_SLASH_MULT = 3        # PROPORTIONAL_SLASHING_MULTIPLIER (consensus specs)
ETH_STAKED_SHARE = 0.3538 # staked share of supply (TokenPost)
SOL_THRESHOLD = 0.20      # Alpenglow: tolerates 20% adversarial stake (live 21 Oct 2026)

# --- Bitcoin: a flow cost ---
blocks_per_hour = 6
rev_hour_btc = blocks_per_hour * (BTC_SUBSIDY + BTC_FEES_PER_BLOCK)
rev_hour_usd = rev_hour_btc * BTC_USD
rev_year_usd = rev_hour_usd * 24 * 365
hashrate = BTC_DIFFICULTY * 2**32 / 600          # H/s implied by difficulty
fee_share = BTC_FEES_PER_BLOCK / (BTC_SUBSIDY + BTC_FEES_PER_BLOCK)
btc_mcap = BTC_SUPPLY * BTC_USD

# --- Ethereum: a stock, destroyed on a safety violation ---
eth_staked_usd = ETH_STAKED * ETH_USD
eth_third_usd = eth_staked_usd / 3
eth_burn_fraction = min(ETH_SLASH_MULT * (1/3), 1.0)   # correlation penalty at 1/3 slashed
eth_destroyed_usd = eth_third_usd * eth_burn_fraction

# --- Solana: a stock, not destroyed by protocol rule ---
sol_staked_usd = SOL_STAKED * SOL_USD
sol_third_usd = sol_staked_usd / 3
sol_alpen_usd = sol_staked_usd * SOL_THRESHOLD
eth_mcap = ETH_STAKED / ETH_STAKED_SHARE * ETH_USD
hashrate_proj = 146.24e12 * 2**32 / 600

def b(x): return f"${x/1e9:,.2f}bn"
def m(x): return f"${x/1e6:,.2f}m"
print(f"Bitcoin implied hashrate: {hashrate/1e18:,.0f} EH/s")
print(f"Bitcoin miner revenue: {rev_hour_btc:.3f} BTC/h = {m(rev_hour_usd)}/h; {b(rev_year_usd)}/yr; fee share {fee_share:.2%}")
print(f"Bitcoin market value ~{b(btc_mcap)}; annual security spend / market value = {rev_year_usd/btc_mcap:.2%}")
print(f"Bitcoin: one hour of majority hash at revenue-equivalent cost ~{m(rev_hour_usd)}; six-block attack (1h) / market value = {rev_hour_usd/btc_mcap:.6%}")
print(f"Ethereum staked value {b(eth_staked_usd)}; one third {b(eth_third_usd)}; burn fraction at 1/3 = {eth_burn_fraction:.0%}; destroyed on safety attack {b(eth_destroyed_usd)}")
print(f"Ethereum market value ~{b(eth_mcap)}; destroyed stake / market value = {eth_destroyed_usd/eth_mcap:.1%}")
print(f"Solana staked value {b(sol_staked_usd)}; Alpenglow 20% = {b(sol_alpen_usd)} (one third would be {b(sol_third_usd)}); destroyed by protocol rule: $0 (no live slashing found)")
print(f"Bitcoin hashrate at projected late-Nov difficulty 146.24T: {hashrate_proj/1e18:,.0f} EH/s")
print(f"Six-block reorg in one hour needs attacker share q with 7/q = 6/(1-q): q = {7/13:.1%}")
