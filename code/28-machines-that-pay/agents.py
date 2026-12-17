"""Paper 28, Machines That Pay: investigation script (numpy only).
1. Compromise probability of an agent that reads untrusted inputs (per-input injection success eps).
2. Authority bounds: loss under compromise, and the hot-balance / daily-cap trade-off.
3. Fee floors: smallest payment whose fee is <= 10% of value, card vs on-chain.
4. Reported vs screened vs agentic x402 volume."""
import numpy as np
rng = np.random.default_rng(28)

print("=" * 72); print("1. P(at least one successful injection) over 30 days"); print("=" * 72)
# eps from AutoDojo (arXiv 2606.15057): static ASR no defence: Claude-Haiku-4.5 0.3%, GPT-5.4-mini 6.9%;
# system-level defence under adaptive attack (Progent) ~7.7%; filter under adaptive attack 28%.
# Here eps is the success probability per *adversarial* input; a = share of untrusted inputs that are adversarial.
eps_list = [0.001, 0.003, 0.03, 0.077, 0.28]
print(f"{'eps':>6s} {'adv inputs/day':>15s} {'P(day)':>8s} {'P(30 days)':>11s} {'expected days to compromise':>28s}")
for eps in eps_list:
    for k in (0.1, 1, 10):
        pd_ = 1 - (1 - eps) ** k
        p30 = 1 - (1 - pd_) ** 30
        print(f"{eps:6.3f} {k:15.1f} {pd_:8.4f} {p30:11.3f} {1/pd_:28.0f}")
# eps needed for <1% compromise per year at k adversarial inputs per day
for k in (0.1, 1, 10):
    eps_req = 1 - (0.99) ** (1 / (365 * k))
    print(f"For P(year) < 1% with {k} adversarial inputs/day, eps must be < {eps_req:.2e}")

print(); print("=" * 72); print("2. Authority bounds"); print("=" * 72)
# Legit spend: n payments/day, lognormal sizes (median $0.05, sigma 1.5) -> API/data micropayments
def legit_day(n=200, med=0.05, sig=1.5):
    return rng.lognormal(np.log(med), sig, n)
days = np.array([legit_day().sum() for _ in range(5000)])
q = np.quantile(days, [0.5, 0.9, 0.99, 0.999])
print(f"Legit daily spend: median ${q[0]:.2f}, p90 ${q[1]:.2f}, p99 ${q[2]:.2f}, p99.9 ${q[3]:.2f}")
# Loss under compromise: L = min(B, D*tau) with daily cap D, detection tau days, hot balance B.
# Blocked legit spend when cap binds: E[max(0, S - D)].
pc_day = 0.01  # illustrative compromise probability per day
tau = 1.0
print(f"Illustrative compromise rate {pc_day:.0%}/day, detection {tau:.0f} day")
print(f"{'cap D':>8s} {'blocked legit $/day':>20s} {'loss|compromise':>16s} {'expected loss $/day':>20s}")
for D in (q[0], q[1], q[2], q[3], 10 * q[3]):
    blocked = np.maximum(0, days - D).mean()
    L = D * tau
    print(f"{D:8.2f} {blocked:20.3f} {L:16.2f} {pc_day*L:20.3f}")
# Newsvendor optimum: minimise v*E[(S-D)+] + pc*tau*D  =>  P(S > D*) = pc*tau/v
for pc in (0.001, 0.01, 0.05):
    for v in (1.0, 3.0):
        crit = pc * tau / v
        Dstar = np.quantile(days, 1 - crit) if crit < 1 else 0.0
        print(f"  pc={pc:.3f}/day, value of blocked spend v={v:.0f}: optimal cap = {1-crit:.4f} quantile = ${Dstar:.2f}")
# Hot balance beyond D*refill adds loss without utility:
for B_mult in (1, 3, 30):
    D = q[2]; B = B_mult * D
    print(f"Hot balance {B_mult}x cap (${B:.2f}): loss|compromise = min(B, D*tau)=${min(B, D*tau):.2f} if cap enforced "
          f"outside the agent; = ${B:.2f} if cap enforced by the agent itself")
# Mandate-bound payment (AP2-style closed mandate, payee+amount fixed): loss limited to mandated amount to wrong
# outcome only if mandate itself is forged; with signed mandates attacker can only redirect within mandate.

print(); print("=" * 72); print("3. Fee floors: smallest payment with fee <= 10% of value"); print("=" * 72)
rails = {
 "Card (US, $0.30 + 2.9%)": (0.30, 0.029),
 "Card, illustrative small-ticket ($0.10 + 2.9%)": (0.10, 0.029),
 "Base L2 stablecoin transfer (~$0.001 gas)": (0.001, 0.0),
 "Base + Coinbase facilitator fee ($0.001 + $0.001)": (0.002, 0.0),
 "Solana stablecoin transfer (~$0.00025)": (0.00025, 0.0),
 "Ethereum L1 transfer (~$0.035, Nov 2026 median)": (0.035, 0.0),
}
for k, (f, r) in rails.items():
    floor = f / (0.10 - r)
    print(f"  {k:45s} floor ${floor:10.4f}")
print("Mean x402 payment (agenteconomy.to, 9 Dec 2026): $44,294,048 / 212,932,136 = "
      f"${44294048/212932136:.3f}")

print(); print("=" * 72); print("4. Reported vs screened vs agentic x402 volume"); print("=" * 72)
total, screened = 52.7e6, 25.62e6   # TRM Labs, Sept 2026, May 2025 onward
for lab, share in (("strict", 0.006), ("permissive", 0.075)):
    print(f"  TRM {lab:10s}: {share:.1%} of screened = ${screened*share/1e6:.2f}m; headline/agentic = {total/(screened*share):.0f}x")
print(f"  Run-rate 2026 agentic spend $5k-11k/month = ${5e3*12/1e3:.0f}k-${11e3*12/1e3:.0f}k/year")
print(f"  CoinDesk Mar 2026 'real commerce' ~$28k/day = ${28e3*365/1e6:.1f}m/year (broader definition)")
