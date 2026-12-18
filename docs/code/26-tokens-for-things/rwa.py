"""Paper 26, Tokens for Things: investigation script (numpy only).
1. Legal path: expected annual loss from the links between a token and the asset, by structure.
2. Settlement speed: (a) clearing-margin scaling calibrated to NSCC's T+1 change;
   (b) liquidity needed for atomic (real-time gross) settlement vs deferred net settlement,
       with and without intraday recycling of cash, and with a cross-ledger lag.
3. Market facts: tokenized Treasury concentration and average holding."""
import numpy as np
rng = np.random.default_rng(26)

print("=" * 72); print("1. Legal path: expected annual loss by structure (bp of value per year)"); print("=" * 72)
# Each link: (name, annual failure probability p, loss given failure LGD). Ranges low/central/high.
# Default rates and recoveries are illustrative, of the order of rating-agency long-run averages:
# 1-yr default ~0.05% (A), ~0.2% (Baa), ~1% (Ba), ~3-4% (B); senior unsecured recovery ~40%.
S = {
 "Native register (issuer's own on-chain register)": [
    ("register keeper / chain operational error, corrected from master record", (0.002, 0.005, 0.02), (0.00, 0.01, 0.05)),
 ],
 "Mirrored token over an off-chain register": [
    ("mirror diverges from register; register wins, holder must prove claim", (0.005, 0.01, 0.03), (0.00, 0.02, 0.10)),
 ],
 "Custodial entitlement (segregated, UCC 8 / trust)": [
    ("custodian insolvency", (0.002, 0.005, 0.02), (0.01, 0.05, 0.15)),   # shortfall + delay cost
    ("token issuer/platform failure (redemption path breaks)", (0.005, 0.01, 0.03), (0.00, 0.02, 0.10)),
 ],
 "Synthetic / tracker (sponsor's own obligation)": [
    ("sponsor default (unsecured, ~40% recovery)", (0.002, 0.01, 0.035), (0.6, 0.6, 0.6)),
 ],
 "Collateralised tracker (collateral with a security agent)": [
    ("sponsor default; collateral realised by agent", (0.002, 0.01, 0.035), (0.02, 0.08, 0.25)),
 ],
 "SPV/LLC interest in an operated asset (e.g. rental property)": [
    ("operator/manager failure", (0.01, 0.03, 0.08), (0.2, 0.4, 0.7)),
    ("asset-level legal event (code enforcement, title defect, tax)", (0.005, 0.02, 0.05), (0.1, 0.3, 0.6)),
 ],
}
print(f"{'structure':62s} {'low':>6s} {'central':>8s} {'high':>6s}")
EL = {}
for k, links in S.items():
    vals = []
    for j in range(3):
        surv = 1.0; el = 0.0
        for (_, p, l) in links:
            el += p[j] * l[j]
        vals.append(1e4 * el)
    EL[k] = vals
    print(f"{k:62s} {vals[0]:6.1f} {vals[1]:8.1f} {vals[2]:6.1f}")
print("Note: the underlying asset's own credit risk (e.g. a T-bill's) is common to all and excluded.")
print("Central synthetic vs native ratio: %.0fx" % (EL["Synthetic / tracker (sponsor's own obligation)"][1] /
                                               EL["Native register (issuer's own on-chain register)"][1]))

print(); print("=" * 72); print("2a. Clearing margin vs settlement cycle (NSCC calibration)"); print("=" * 72)
# Model: margin = F + s * sqrt(tau). Netted unsettled exposure over tau days of independent flows ~ sqrt(tau).
fall_obs = 0.23           # NSCC clearing fund fell ~23% (avg $3.0bn) after T+2 -> T+1 (DTCC)
fall_pure = 1 - np.sqrt(1 / 2)
share = fall_obs / fall_pure
fund_before = 12.8        # after-action report: about $12.8bn before, $9.8bn after (paper 26 §4.4)
print(f"pure sqrt(tau) model predicts fall {fall_pure:.1%}; observed {fall_obs:.0%}")
print(f"=> share of fund scaling with sqrt(tau) at T+2: {share:.2f}; fund before ~${fund_before:.1f}bn")
scal_T1 = share * fund_before * np.sqrt(1 / 2); fixed = fund_before * (1 - share)
for tau, lab in [(1, "T+1"), (0.5, "T+0.5"), (0.25, "same day, 6h"), (0.0, "atomic")]:
    m = fixed + scal_T1 * np.sqrt(tau)
    print(f"  {lab:14s} fund ~${m:5.1f}bn  (vs T+1 ${fixed + scal_T1:4.1f}bn)")
# alternative model: exposure ~ tau (positions not netted across days)
lin_share = fall_obs / 0.5
print(f"Alternative linear-in-tau model: scaling share {lin_share:.2f}; atomic fund ~${fund_before*(1-lin_share):.1f}bn")

print(); print("=" * 72); print("2b. Liquidity for atomic settlement vs deferred net settlement"); print("=" * 72)
# M participants, n trades/day each as buyer or seller vs CCP; trade sizes lognormal.
def sim(M=200, n=2000, drift=0.0, lag=0, batch=1, R=20):
    """Return gross, net, and peak running cash deficit summed over participants.
    drift: intraday pattern amplitude (share of trades whose sign follows a participant-specific
           morning/afternoon pattern). lag: incoming cash usable only after `lag` trades (cross-ledger).
    batch: settle in batches of `batch` trades (netting within a batch)."""
    out = []
    for _ in range(R):
        sizes = rng.lognormal(0, 1.0, (M, n))
        sign = rng.choice([-1, 1], (M, n))             # -1 = buy (cash out), +1 = sell (cash in)
        if drift > 0:
            phase = rng.choice([-1, 1], M)[:, None]
            t = np.linspace(0, 1, n)[None, :]
            pattern = np.where(t < 0.5, phase, -phase)
            use = rng.random((M, n)) < drift
            sign = np.where(use, pattern, sign)
        flow = sign * sizes
        gross = np.abs(flow).sum()
        net = np.maximum(0, -flow.sum(1)).sum()   # cash net payers must deliver at deferred net settlement
        netabs = np.abs(flow.sum(1)).sum()
        if batch > 1:
            nb = n // batch
            flow = flow[:, :nb * batch].reshape(M, nb, batch).sum(2)
        outflow = np.minimum(flow, 0); inflow = np.maximum(flow, 0)
        if lag > 0:
            inflow = np.concatenate([np.zeros((M, lag)), inflow[:, :-lag]], 1)
        cum = np.cumsum(outflow + inflow, 1)
        peak = np.maximum(0, -cum.min(1)).sum()
        noRecycle = -outflow.sum()
        out.append((gross, net, peak, noRecycle, netabs))
    return np.array(out).mean(0)
g, nt, pk, nr, na = sim()
print(f"Random flows: netting efficiency {1-na/g:.1%} (net |positions| / gross); ratios below are to net PAY-IN")
print(f"  atomic, no recycling (prefund every outflow): {nr/nt:5.1f}x net")
print(f"  atomic with instant recycling (peak deficit): {pk/nt:5.2f}x net pay-in = {pk/na:4.2f}x sum|net| "
      "(reflection principle: E[peak deficit] = E|net| for symmetric flow, so ~2x pay-in by construction)")
print(f"  gross / sum|net| = {g/na:.0f}x; no-reuse outflow / sum|net| = {nr/na:.0f}x")
for lag in (10, 100, 500):
    g, nt, pk, nr, na = sim(lag=lag)
    print(f"  atomic, cash usable after lag of {lag:4d} trades ({lag/2000:.1%} of day): {pk/nt:5.2f}x net")
for d in (0.05, 0.2):
    g, nt, pk, nr, na = sim(drift=d)
    print(f"  intraday pattern share {d:.0%}: netting {1-na/g:.1%}, peak deficit {pk/nt:5.2f}x net")
for b in (20, 200):
    g, nt, pk, nr, na = sim(batch=b)
    print(f"  batch netting every {b} trades: peak deficit {pk/nt:5.2f}x net")
# calibrate to NSCC: $2.2tn gross -> $33.5bn net (98.5%)
print("NSCC: ~$2.2tn/day netted to ~$33.5bn (98.5%), gross/net ~66x.")
g, nt, pk, nr, na = sim(M=100, n=9000, R=8)
print(f"Calibration run M=100, n=9000: netting {1-na/g:.1%}; peak/sum|net| {pk/na:.2f}; gross/sum|net| {g/na:.0f}x")
print(f"  reading NSCC's $33.5bn as sum|net| (both sides): atomic with instant reuse ~${33.5*pk/na:.0f}bn; "
      f"no reuse ~ buyers prefund every purchase ~${2200*nr/g:,.0f}bn")

print(); print("=" * 72); print("3. Market facts"); print("=" * 72)
total = 16.16e9; holders = 62948
top = {"USYC": 3.0, "BUIDL": 2.67, "BENJI": 2.45, "USDY": 2.15}
print(f"Tokenized Treasuries (3 Aug 2026, rwa.xyz via KuCoin): ${total/1e9:.2f}bn, {holders:,} holders, "
      f"mean holding ${total/holders:,.0f}")
print(f"Top four named: ${sum(top.values()):.2f}bn = {sum(top.values())/16.16:.0%} (source: top five ~71%)")
