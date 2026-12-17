"""Paper 8, Monetary Policy by Code: supply schedules, Bitcoin's security ratio,
Ethereum staking equilibrium under issuance curves. numpy + math only. Deterministic."""
import math
import numpy as np

def Phi(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
def hdr(s): print("\n"+"="*72+"\n"+s+"\n"+"="*72)

# ---------------------------------------------------------------- 1. Bitcoin schedule
hdr("1. Bitcoin: supply, subsidy and security ratio by year")
BLOCKS_YR = 52560
def btc_supply(h):
    s, era, sub = 0.0, 0, 50.0
    while h > 0 and sub >= 1e-8:
        n = min(h, 210000); s += n*sub; h -= n; sub /= 2
    return s
def btc_subsidy(h): return 50.0/2**(h//210000)
H_NOW = 959_800 + 135*144          # ~27 Jul 2026 height + blocks to 9 Dec 2026
print(f"height now ~{H_NOW:,}; supply ~{btc_supply(H_NOW):,.0f} BTC; subsidy {btc_subsidy(H_NOW)}")
FEE_NOW = 0.0229                     # BTC/block, mid-Nov 2026 (Luxor via CryptoSlate)
TX_PER_BLOCK = 800_000/144           # >800k tx/day (CryptoQuant via The Block, Jun 2026)
R_NOW = btc_subsidy(H_NOW)+FEE_NOW
s_now = R_NOW*BLOCKS_YR/btc_supply(H_NOW)
print(f"tx/block ~{TX_PER_BLOCK:,.0f}; fee/tx now ~{FEE_NOW/TX_PER_BLOCK*1e8:,.0f} sat")
print(f"security ratio now (annual reward / supply) = {100*s_now:.3f}%  (fee share {100*FEE_NOW/R_NOW:.2f}%)")
print("\nYear  height     subsidy   supply(M)  ratio@fees-now  fee/block to hold today's ratio  multiple  sat/tx")
for yr in [2026.94, 2028.5, 2032.5, 2036.5, 2040.5, 2050.5, 2100.5, 2140.5]:
    h = int(H_NOW + (yr-2026.94)*BLOCKS_YR)
    sub, sup = btc_subsidy(h), btc_supply(h)
    ratio = (sub+FEE_NOW)*BLOCKS_YR/sup
    need = max(0.0, s_now*sup/BLOCKS_YR - sub)
    print(f"{yr:6.1f} {h:9,d} {sub:10.6f} {sup/1e6:9.4f} {100*ratio:12.4f}%  {need:12.3f} BTC {need/FEE_NOW:12.0f}x {need/TX_PER_BLOCK*1e8:10,.0f}")
print("Halving 5 at block 1,050,000; years from now:", round((1_050_000-H_NOW)/BLOCKS_YR,2))

hdr("1b. Fee-growth scenarios (fees per block grow g/yr in BTC terms from 0.0229)")
print("g      " + "  ".join(f"{y:>14d}" for y in [2028,2032,2036,2040,2050]))
for g in [0.0, 0.10, 0.25, 0.50]:
    row=[]
    for y in [2028,2032,2036,2040,2050]:
        t=y+0.5-2026.94; h=int(H_NOW+t*BLOCKS_YR)
        fee=FEE_NOW*(1+g)**t; sub=btc_subsidy(h); sup=btc_supply(h)
        row.append(f"{100*(sub+fee)*BLOCKS_YR/sup:6.3f}% ({100*fee/(sub+fee):3.0f}%f)")
    print(f"{g:4.2f}  " + "  ".join(f"{r:>14s}" for r in row))
print("(ratio, and fee share of reward in brackets)")
# break-even growth to hold today's ratio at 2032.5
for target_y in [2032.5, 2040.5]:
    t=target_y-2026.94; h=int(H_NOW+t*BLOCKS_YR)
    need=s_now*btc_supply(h)/BLOCKS_YR-btc_subsidy(h)
    g=(need/FEE_NOW)**(1/t)-1
    print(f"fee growth needed to hold today's ratio at {target_y}: {100*g:.1f}%/yr in BTC terms")

# ---------------------------------------------------------------- 2. Other schedules
hdr("2. Other schedules: Ethereum net issuance, Solana taper, Monero tail")
S_ETH = 122_247_062; STAKED = 44.19e6
def eth_issuance(D, brf=64): return 166.32*(brf/64)*math.sqrt(D)     # ETH/yr, ideal
I0 = eth_issuance(STAKED)
print(f"ETH ideal issuance at {STAKED/1e6:.2f}M staked: {I0:,.0f} ETH/yr = {100*I0/S_ETH:.3f}% of supply;"
      f" consensus yield {100*I0/STAKED:.3f}%")
burn_now = 3298*365/30
print(f"burn at 3,298 ETH/30d -> {burn_now:,.0f} ETH/yr; net issuance {100*(I0-burn_now)/S_ETH:.3f}%/yr")
print("check vs supply data: 122.1M (5 Oct) -> 122,247,062 (24 Nov) = "
      f"{(S_ETH-122.1e6)/50*365:,.0f} ETH/yr (rounding of the 5 Oct figure dominates)")
print("burn needed for zero net issuance:", f"{I0:,.0f} ETH/yr = {I0/365:,.0f}/day")
# Solana
print("\nSolana: inflation 3.82% at 1 Jun 2026, floor 1.5%")
for tap in [0.15, 0.30]:
    yrs = math.log(1.5/3.82)/math.log(1-tap)
    s=1.0; infl=3.82
    for k in range(10):
        s*= 1+infl/100; infl=max(1.5, infl*(1-tap))
    print(f"  taper {tap:.0%}: floor reached after {yrs:.2f} yr; supply x{s:.4f} over 10 yr")
# Monero
xmr = 18.132e6 + (2026.94-2022.42)*0.6*262800
print(f"\nMonero: supply ~{xmr/1e6:.3f}M; tail 157,680 XMR/yr -> {100*157680/xmr:.3f}%;"
      f" in 2050 {100*157680/(xmr+23*157680):.3f}%; 2100 {100*157680/(xmr+73*157680):.3f}%")

# ---------------------------------------------------------------- 3. Staking equilibrium
hdr("3. Ethereum staking equilibrium under four issuance curves")
FEE_ETH = 0.05*eth_issuance(STAKED)   # priority fees + MEV to stakers, ETH/yr (~5% of issuance, as paper 3)
SAT = 60.25e6
def gross_yield(D, curve, brf=64):
    I = eth_issuance(D, brf)
    if curve=="current": pass
    elif curve=="elowsson26": I = I/(1+D/2**26)
    elif curve=="elowsson25": I = I/(1+D/2**25)
    elif curve=="eip8363": I = I*(1-min(1.0,(D/SAT)**1.5))
    return I, (I+FEE_ETH)/D
y_now = gross_yield(STAKED,"current")[1]
f_now = STAKED/S_ETH
print(f"calibration: f={f_now:.4f} at total yield {100*y_now:.3f}% (incl. {100*FEE_ETH/STAKED:.3f}% fees/MEV = {FEE_ETH:,.0f} ETH/yr)")
print("check EIP-8363 page: f=33% -> consensus yield",
      f"{100*eth_issuance(0.33*S_ETH)/(0.33*S_ETH):.2f}% -> net",
      f"{100*gross_yield(0.33*S_ETH,'eip8363')[0]/(0.33*S_ETH):.2f}%")
def equilibrium(curve, sigma, brf=64):
    mu = math.log(y_now) - sigma*inv_phi(f_now)
    lo, hi = 1e-4, 0.999
    for _ in range(200):
        f=(lo+hi)/2; D=f*S_ETH
        g = f - Phi((math.log(gross_yield(D,curve,brf)[1])-mu)/sigma)
        if g>0: hi=f
        else: lo=f
    D=f*S_ETH; I,y=gross_yield(D,curve,brf)
    return f, D, I, y
def inv_phi(p):
    lo,hi=-10,10
    for _ in range(200):
        m=(lo+hi)/2
        if Phi(m)<p: lo=m
        else: hi=m
    return m
print("\nsigma = dispersion of stakers' log reservation yield (0.25 tight ... 1.0 wide)")
print(f"{'curve':14s} {'sigma':>5s} {'staked(M)':>10s} {'f':>6s} {'issuance':>11s} {'%supply':>8s} {'yield':>7s} {'slashable 1/3 (M)':>18s} {'I/staked':>9s}")
for curve in ["current","elowsson26","elowsson25","eip8363"]:
    for sigma in [0.25,0.5,1.0]:
        f,D,I,y=equilibrium(curve,sigma)
        print(f"{curve:14s} {sigma:5.2f} {D/1e6:10.2f} {f:6.3f} {I:11,.0f} {100*I/S_ETH:7.3f}% {100*y:6.2f}% {D/3e6:18.2f} {100*I/D:8.2f}%")
print("\nEIP-8363 transition start (BRF 128, burn active):")
for sigma in [0.25,0.5,1.0]:
    f,D,I,y=equilibrium("eip8363",sigma,brf=128)
    print(f"  sigma {sigma}: staked {D/1e6:.2f}M, issuance {I:,.0f}, yield {100*y:.2f}%")

hdr("3b. Homogeneous-cost identity: rewards = marginal cost x stake")
c = y_now
for lam in [1.0, 0.5, 0.25, 0.0]:
    # y(D) = (lam*166.32*sqrt(D) + F)/D = c  ->  solve quadratic in sqrt(D)
    a, b, cc = c, -lam*166.32, -FEE_ETH
    x = (-b+math.sqrt(b*b-4*a*cc))/(2*a); D=x*x
    I = lam*166.32*x
    print(f"curve x{lam:4.2f}: staked {D/1e6:7.2f}M  issuance {I:11,.0f}  fees {FEE_ETH:9,.0f}  (I+F)/D = {100*(I+FEE_ETH)/D:.3f}%  slashable/3 {D/3e6:6.2f}M")
print("issuance -> 0: staked -> F/c =", f"{FEE_ETH/c/1e6:.2f}M ETH")

hdr("4. Who pays: dilution of non-stakers vs real yield of stakers (current curve, 44.19M staked)")
print(f"{'burn ETH/yr':>12s} {'net issuance %':>15s} {'non-staker dilution':>20s} {'staker real yield':>18s}")
for B in [burn_now, 400_000, I0, 2_000_000]:
    net=(I0-B)/S_ETH
    staker_nominal = (I0+FEE_ETH)/STAKED
    print(f"{B:12,.0f} {100*net:14.3f}% {100*net/(1+net):19.3f}% {100*((1+staker_nominal)/(1+net)-1):17.3f}%")
print("transfer from non-stakers to stakers per year (issuance share falling on non-stakers):",
      f"{I0*(1-f_now):,.0f} ETH ({100*(1-f_now):.1f}% of issuance)")

hdr("5. Fee-only security: PoW and PoS on one ledger")
# both: long-run security spend per year = reward flow (free entry). PoW burns it; PoS pays it to capital.
print("PoW: annual security spend = reward flow (BTC/yr).  PoS: stake = reward flow / marginal cost.")
for fee_btc in [FEE_NOW, 0.25, 1.0, 3.0]:
    print(f"  BTC fee-only at {fee_btc:5.3f} BTC/block: spend {fee_btc*BLOCKS_YR:9,.0f} BTC/yr = {100*fee_btc*BLOCKS_YR/21e6:.3f}% of 21M")
for Fm in [1.0, 2.0, 5.0]:
    F = FEE_ETH*Fm
    for cst in [y_now, 0.015, 0.005]:
        print(f"  ETH fee-only, fees {F:9,.0f}/yr, marginal cost {100*cst:.1f}%: staked {F/cst/1e6:6.2f}M  slashable/3 {F/cst/3e6:5.2f}M")

hdr("6. Review checks: fee-only equilibrium with heterogeneous costs; crossing years; Solana lag")
class _Z: pass
def equilibrium_feeonly(sigma):
    mu = math.log(y_now) - sigma*inv_phi(f_now)
    lo, hi = 1e-6, 0.999
    for _ in range(200):
        f=(lo+hi)/2; D=f*S_ETH
        g = f - Phi((math.log(FEE_ETH/D)-mu)/sigma)
        if g>0: hi=f
        else: lo=f
    return f*S_ETH
for sigma in [0.25,0.5,1.0]:
    print(f"fee-only (no issuance), lognormal sigma {sigma}: staked {equilibrium_feeonly(sigma)/1e6:.2f}M ETH")
print("consensus-only yields (I/D) under EIP-8363 long run: see I/staked column in section 3")
print(f"static consensus yield at today's f={f_now:.4f}: {100*eth_issuance(STAKED)/STAKED:.2f}% -> "
      f"{100*gross_yield(STAKED,'eip8363')[0]/STAKED:.2f}% with full burn")
for g in [0.10,0.25]:
    t=0.0; cross=None; back=None
    while t<40:
        h=int(H_NOW+t*BLOCKS_YR); fee=FEE_NOW*(1+g)**t; sub=btc_subsidy(h); sup=btc_supply(h)
        if cross is None and fee>sub: cross=2026.94+t
        if back is None and t>1.5 and (sub+fee)*BLOCKS_YR/sup>=s_now: back=2026.94+t
        t+=0.01
    print(f"fee growth {g:.0%}: fees exceed half of reward from {cross:.1f}; ratio regains today's level in {back}")
# paper 3 incidence method: transfer = (issuance - burn) x (1 - f)
print(f"transfer, paper-3 method (I-B)(1-f): {(I0-burn_now)*(1-f_now):,.0f} ETH/yr = {100*(I0-burn_now)*(1-f_now)/(I0+FEE_ETH):.1f}% of gross payment (I+F)")
# Solana with activation lag: 15% taper until activation at 1 Jan 2027 (0.583 yr after 1 Jun 2026), then 30%
for lag in [0.0, 7/12, 1.0]:
    infl0=3.82*(0.85**lag); yrs=lag+math.log(1.5/infl0)/math.log(0.70)
    print(f"Solana, 30% taper activating {lag:.2f} yr after 1 Jun 2026: floor after {yrs:.2f} yr")
