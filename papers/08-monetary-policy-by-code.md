---
title: "Monetary Policy by Code"
subtitle: "Fixed supply, issuance schedules, the burn, staking yield, and what happens to security when issuance ends"
series: "Second Anthology, Part II: Money and Value"
paper: 8
version: "v0.2"
date: 2026-12-09
status: "draft"
license: "CC BY 4.0"
---

# Monetary Policy by Code

*Second Anthology, Paper 8 · v0.2 · 9 December 2026*

## Abstract

A blockchain's monetary policy is written into its software: how many coins exist, how fast new ones appear, and what is destroyed. This paper asks what such a policy is for, what it buys, and whether writing it in code makes it a commitment. It compares the schedules of Bitcoin, Ethereum, Solana and Monero as of December 2026, and models each against the security it pays for. Four results follow. First, Bitcoin's security payment measured against the value it protects is a ratio in bitcoin, so the price of bitcoin cancels out of it. The ratio is 0.82 per cent a year today and will halve at each halving unless fees rise. Holding today's ratio after the April 2028 halving needs about 71 times today's fees per block; holding it in 2040 needs about 134 times, which is fee growth of about 44 per cent a year in bitcoin terms, sustained for fourteen years. Second, in a proof-of-stake system where staking is open to all, the issuance curve mainly chooses *how much* stake there is. At equilibrium, total rewards equal the marginal staker's cost times the stake; if stakers' costs were identical, issuance would set the quantity of stake and not its price at all. A model calibrated to Ethereum's 44.19 million staked ETH finds that the two leading issuance-reduction designs, Elowsson's tempered curve and EIP-8363's tapered burn, would cut issuance by 42 to 57 per cent and slashable stake by 24 to 48 per cent, and that the authors' static estimate (consensus yield falling from 2.6 to 1.2 per cent at a 33 per cent staking ratio) overstates the long-run cut, because stake leaves until the consensus yield recovers to about 1.8 to 2.2 per cent. Third, when issuance ends, both designs fall back on fees: a proof-of-work chain spends its fee flow on hardware and power, and a proof-of-stake chain holds a stake equal to its fee flow divided by the marginal staker's cost. At Ethereum's current fees to stakers and costs, that is 2.1 to 7.1 million ETH depending on how stakers' costs are spread, between one-twentieth and one-sixth of today's stake. Fourth, a catalogue of eleven changes to coded monetary rules across six chains since 2010 shows that code is a commitment of a particular shape. Every change that passed cut gross issuance, redirected it, ended a burn in favour of the validators who voted for it, or restored a rule that had been broken. None raised gross issuance against holders' expectations. The classic worry about discretionary monetary policy is a bias towards inflation. On these chains the measured bias runs the other way, towards less issuance and so towards less security, and it falls on the future.

## Plain-language summary

Bitcoin, Ethereum and other blockchains create new coins on a schedule written into their software. Those new coins pay the people who keep the network safe. Bitcoin's schedule halves the payment every four years, and in the end stops it, leaving only the fees that users pay. This paper works out how much fees would have to grow to keep Bitcoin as well protected as it is today, relative to its value, and the answer is a lot: more than a hundred times today's fees, within about fifteen years. Ethereum pays people who lock up their coins as a deposit. The paper shows that cutting Ethereum's payment does not make security cheaper. It makes the deposit smaller, because some depositors leave until the pay is worth it again. When new coins stop altogether, both kinds of chain have only fees to pay with, and today's fees would support only a small part of today's protection. Finally, the paper looks at every time these schedules have been changed. Changes that create fewer coins tend to pass, because current holders gain. Changes that create more coins do not. So the schedules are firm against inflation and soft against cuts, and cuts can weaken the protection that future users will rely on.

---

## 1. The question

Every money has a monetary policy, even a money that claims to have none. A central bank sets an interest rate and buys or sells assets; a gold standard ties the quantity of money to a mine's output; a blockchain writes a schedule into the rules that every node checks. Bitcoin's schedule is the best known: a block subsidy that started at 50 bitcoin and halves every 210,000 blocks, so that supply approaches 21 million and the subsidy reaches zero around 2140 [1]. Ethereum's is a function of how much ETH is staked, offset by a burn of part of every transaction fee [2][3]. Solana's falls by a fixed fraction each year to a floor [4]. Monero's fell on a smooth curve and then, from June 2022, settled at a fixed 0.6 XMR per block forever [5][31].

These rules are often discussed as money, in the language of scarcity and inflation. This paper treats them first as a payment. On a public blockchain, new issuance is the main way the system pays for its own security, and fees are the other. Paper 3 of this series measured who bears that payment today. This paper asks a forward question. **What does a coded monetary policy buy, how does the purchase change as the schedule runs, and is a schedule in code a commitment that can be relied on?**

The question matters because the schedules were set early, by small groups, for reasons that mixed economics with signalling, and because three of the four chains studied here are, in December 2026, either running towards a scheduled cut, debating one, or waiting to activate one. Bitcoin's fifth halving is due at block 1,050,000, estimated for mid-April 2028 [6]. Ethereum's researchers proposed in July 2026 to burn a rising share of staking rewards, then withdrew the proposal from the next upgrade on 1 October 2026 so that it could be argued in a separate process [7][8]. Solana's validators voted in August 2026 to double the speed at which its inflation falls; the change awaits a prerequisite and has no activation date [9][10].

## 2. Background

### 2.1 What a schedule fixes

A monetary schedule fixes up to three quantities: the stock of coins, the flow of new coins, and the share of fees destroyed. Fixing the stock (a cap) fixes the long-run flow at zero. Fixing the flow (a tail emission) lets the stock grow without bound while the growth rate falls towards zero. Destroying fees (a burn) makes the net flow depend on how much the chain is used.

Bitcoin fixes the stock. Monero fixes the long-run flow. Ethereum fixes neither: its issuance is a formula in the amount staked, and its burn is a formula in demand for blockspace. Solana fixes a path for the rate of growth, not the flow.

### 2.2 The two jobs issuance does

Issuance does two jobs at once. It distributes the coin, and it pays for security. In the early years the first job dominates: a new coin needs owners, and paying them for running the network is one way to find them. As the coin matures the second job dominates, and the question becomes whether the payment buys enough security for the value the chain carries.

Economists have a precise version of "enough" for proof of work. Budish showed that if attackers can rent hardware, the cost of an attack is a flow (what it costs to outrun the honest network for the duration of the attack), while the gain from an attack can be a stock (everything that can be double-spent) [11][12]. For security, the flow paid to honest miners must be large relative to the value at stake. The ratio of the annual security payment to the value of the coins is therefore the quantity to watch. It is not a sufficient measure of safety, and nothing here claims a threshold below which a chain fails. It is a measure of trend.

For proof of stake the attack cost is mainly a stock: the stake an attacker must hold and, for some attacks, would lose. Paper 3 measured that stock and found Ethereum's slashable deposit to be about thirteen times its annual payment. What sets the size of the stock is the question this paper adds.

### 2.3 Terms

*Subsidy* is new coin paid per block. *Issuance* is new coin per year. *Burn* is coin destroyed per year. *Net issuance* is issuance minus burn. *Security ratio* (for proof of work) is the annual reward to block producers, subsidy plus fees, divided by the coin's supply; both are in coin, so the price cancels. *Staking ratio* is staked coin divided by supply. *Yield* is annual reward per staked coin. *Marginal staker's cost* is the yield at which the last staker is indifferent between staking and not, counting operating cost, lost liquidity and risk.

## 3. State of the art

### 3.1 The design intent

Nakamoto's paper explains the subsidy as a way "to initially distribute coins into circulation" and says that "once a predetermined number of coins have entered circulation, the incentive can transition entirely to transaction fees and be completely inflation free" [1]. The design intent, then, was that fees would replace issuance. The schedule was not derived from a security requirement; it was chosen, and the choice has never been changed.

### 3.2 What happens when fees replace the subsidy

Three lines of research ask what happens to proof of work when fees dominate. Carlsten, Kalodner, Weinberg and Narayanan showed in simulation that when rewards come mostly from fees, which vary block to block, miners gain from forking rich blocks and from leaving fees unclaimed to attract others to their chain; mining becomes unstable [13]. Easley, O'Hara and Basu modelled the fee market as a queue and showed that fees rise with congestion, so fee revenue depends on demand pressing against capacity, not on the value of the coin [14]. Pagnotta modelled the price of bitcoin and the security of its chain jointly, and showed that the two feed back: a higher price buys more hashing, and more hashing supports the price, with multiple equilibria possible [15]. None of this work produces a number for how much fee revenue Bitcoin needs. It produces reasons to expect the transition to be harder than the design intent assumed.

### 3.3 Staking equilibrium

For proof of stake, the central fact is that the staking ratio and the yield are set together. Cong, He and Tang show that the equilibrium reward rate and staking ratio are a joint fixed point, that emission acts as an inflation tax that transfers wealth from non-stakers to stakers, and that in panel data a higher reward ratio goes with a higher staking ratio (by up to 7.8 percentage points per 10 points of reward ratio, and less with controls), while in the time series the two move in opposite directions, because more staking dilutes each staker's reward [16]. Ethereum's issuance curve was designed with this in mind. The maximum annual issuance is 940.8659 × √N ETH for N validators [2], which with 32 ETH per validator is 166.3 × √D for D staked ETH. Yield therefore falls as 1/√D: more stake, lower yield per staker, more total issuance.

### 3.4 Proposals to change the curve

Two proposals frame the 2026 debate on Ethereum. Elowsson's "tempered issuance" (April 2024) divides the current curve by (1 + D/k), with k = 2²⁶ (about 67 million ETH) as a first step and k = 2²⁵ (about 34 million ETH) as a possible final setting; issuance falls once stake grows beyond what security needs, and yield stays positive [17]. EIP-8363, "Tapered Issuance Burn" (created 14 July 2026, by six authors including Justin Drake), keeps the current issuance and burns a fraction b = (D/60.25M)^1.5 of it, so that net issuance reaches zero when half the supply is staked; a temporary doubling of the base reward factor cushions the first eighteen months [7]. Its authors estimate that at a 33 per cent staking ratio the full burn would cut the consensus yield from about 2.6 to about 1.2 per cent [7]. On 1 October 2026 the authors withdrew it from consideration for the Hegota upgrade, saying a fork-scoping exercise "was not the right venue to settle an issuance policy change", and proposed a series of forums ending at EthCC in April 2027 [8].

### 3.5 Rules and discretion

Outside crypto, the case for writing monetary policy as a rule has a long history. Friedman proposed that the money stock grow at a fixed percentage each year, so that policy could not be bent by short-run pressure [18]. Kydland and Prescott showed why discretion fails even with good intentions, and Barro and Gordon applied the argument to monetary policy [35]: a policymaker who can re-optimise each period has an incentive to create surprise inflation, the public anticipates it, and the result is higher inflation with no gain; a binding rule does better [19]. Blockchains take the rule to its limit. The schedule is not a promise by an institution; it is a condition of validity that every node enforces. Whether that makes it binding in Kydland and Prescott's sense is an empirical question this paper takes up in §4.6.

### 3.6 The gap

The literature has the pieces but not the joined-up picture. Budish gives the ratio to watch but not its path under the schedules. Staking models give the joint fixed point but have not been run against the 2026 proposals. And the rules-versus-discretion literature has not been tested against the record of how coded schedules have actually changed. This paper fills those three gaps with calculations a reader can rerun.

## 4. Investigation

### 4.1 Method

All calculations are in `code/08-monetary-policy/monpol.py`, with output in `output.txt`. The script is deterministic and uses only the standard library and numpy. The proxy this work runs behind blocks chain RPCs and market-data APIs, so inputs are published figures, each cited: Bitcoin's height (about 959,800 on 27 July 2026 [6], projected forward at 144 blocks a day to 979,240 on 9 December), fees of 0.0229 BTC per block in mid-November 2026 [20], over 800,000 transactions a day [21]; Ethereum's supply of 122,247,062 ETH and a burn of 3,298 ETH in 30 days (24 November 2026) [3], and 44.19 million ETH staked (9 November, published 16 November) [22]; Solana's 3.82 per cent inflation at 1 June 2026 and its 15 per cent annual taper to a 1.5 per cent floor [4]; Monero's 0.6 XMR per two-minute block and a supply of about 18.132 million at the end of May 2022 [5].

Five investigations follow: the schedules side by side (§4.2), Bitcoin's security ratio (§4.3), the staking equilibrium under Ethereum's current and proposed curves (§4.4), security when issuance ends (§4.5), and a catalogue of changes to coded rules (§4.6).

### 4.2 Four schedules side by side

| | Bitcoin | Ethereum | Solana | Monero |
|---|---|---|---|---|
| What is fixed | stock (21M) | formula in stake, minus burn | path of growth rate | long-run flow |
| New coin, Dec 2026 | 164,250 BTC/yr (3.125/block) | ~1.106M ETH/yr (ideal, at 44.19M staked) | 3.82% → falling | 157,680 XMR/yr |
| Gross issuance, % of supply | 0.82% | 0.90% | ~3.5% (mid-taper) | 0.84% |
| Burn | none | ~40,000 ETH/yr at the November rate | 50% of base fees; priority fees not burned since February 2025 [30][32] | none |
| Net issuance | 0.82% | 0.87% | ~3.5% | 0.84% |
| Long-run issuance | zero (~2140) | depends on stake and burn | 1.5% a year | falls as 1/supply: 0.70% in 2050, 0.52% in 2100 |

*Table 1. Schedules compared. Ethereum's gross figure is the ideal-participation maximum, close to the 1.09M ETH/yr stake.fish reports [3]; the supply change between 5 October (122.1M, rounded [23]) and 24 November (122,247,062 [3]) implies about 1.07M ETH/yr net, consistent with issuance less a small burn.*

Two facts stand out. First, in December 2026 the four chains have similar net issuance, between 0.8 and 0.9 per cent a year, except Solana, which is higher and falling. Ethereum's burn, which for most of the period from the Merge in September 2022 to early 2024 exceeded issuance [23], now offsets about 4 per cent of it. To offset all of it the chain would need to burn about 3,030 ETH a day; in the 30 days to 24 November it burned about 110. Second, the four designs differ most in where they end. Bitcoin's issuance goes to zero; Monero's stays positive forever but shrinks as a share; Solana's settles at 1.5 per cent; Ethereum's has no fixed end and depends on how much is staked and how much the chain is used.

On Solana, the approved change to a 30 per cent taper would, if it had applied from 1 June 2026, bring inflation to its floor in 2.6 years instead of 5.75 and lower cumulative supply growth over ten years from 24.1 to 20.5 per cent. It has not yet activated; with activation on 1 January 2027 the floor comes after 2.9 years, and after 3.2 years if activation slips to June 2027 (output §6). The change was approved by validator vote on 28 August 2026 [9]; Anza has said it can be scheduled only after SIMD-0607, which replaces floating-point reward arithmetic with fixed-point arithmetic so that the two validator clients agree, is merged [10].

### 4.3 Bitcoin: a ratio that halves

**Proposition 1 (derived).** *Let R be the reward per block in bitcoin, subsidy plus fees, and Q the supply. Bitcoin's annual security payment as a share of the value of its coins is 52,560·R/Q. The price of bitcoin does not appear. The ratio therefore halves at each halving unless fees, measured in bitcoin, rise to replace the subsidy.*

The proof is one line: the security payment in dollars is 52,560·R·P, the value of the coins is Q·P, and P cancels. The point is not deep, but it removes a common confusion. A rise in the price of bitcoin raises the dollar security budget, and so raises the dollar cost of an attack, but it raises the dollar value an attack could steal in exactly the same proportion. What matters for the comparison Budish identifies is the ratio [11], and the ratio is set by the schedule and by fees measured in bitcoin. Price cannot rescue it. (This assumes that the value an attacker could steal moves with the coin's market value; Budish's stock is the double-spendable value, which is a fraction of it.)

Today R is 3.125 + 0.0229 = 3.148 BTC, fees are 0.73 per cent of it, and the ratio is 0.822 per cent a year. Table 2 shows the path if fees stay at their current level in bitcoin, and the fees per block that would be needed to hold today's ratio.

| Year | Subsidy (BTC) | Ratio at today's fees | Fee/block to hold 0.822% | Multiple of today's fees | Fee per transaction (sat) |
|---|---|---|---|---|---|
| Dec 2026 | 3.125 | 0.822% | 0.023 | 1× | 412 |
| mid-2028 | 1.5625 | 0.409% | 1.62 | 71× | 29,200 |
| mid-2032 | 0.78125 | 0.204% | 2.45 | 107× | 44,200 |
| mid-2036 | 0.3906 | 0.104% | 2.87 | 125× | 51,700 |
| mid-2040 | 0.1953 | 0.055% | 3.08 | 134× | 55,400 |
| mid-2050 | 0.0488 | 0.018% | 3.23 | 141× | 58,200 |
| 2100 onward | ~0 | 0.006% | 3.29 | 143× | 59,100 |

*Table 2. Bitcoin's security ratio under its schedule. Fee per transaction assumes 5,556 transactions per block (800,000 a day [21]) and is today's count; more transactions per block would lower it.*

Three readings follow. First, the 2028 halving alone halves the ratio, from 0.82 to 0.41 per cent, unless fees rise about seventy-fold in bitcoin terms within roughly sixteen months. Second, the gap that fees must close grows quickly and then levels off: about 2.5 BTC per block by 2032 and about 3.1 by 2040, because after that the subsidy is too small to matter. Third, holding today's ratio is a high bar, not a necessary one. Nobody knows the ratio Bitcoin needs, and nothing here says 0.82 per cent is it. What the table shows is the size of the bet: on the current schedule, either fees rise by two orders of magnitude in bitcoin terms within about fifteen years, or the security payment relative to the value at stake falls by two orders of magnitude.

How fast would fees need to grow? From today's 0.0229 BTC per block, holding today's ratio needs fee growth of about 132 per cent a year to 2032, or about 44 per cent a year to 2040, compounded in bitcoin terms (output §1b). Table 3 shows the ratio under steady fee growth.

| Fee growth (BTC terms) | 2028 | 2032 | 2036 | 2040 | 2050 |
|---|---|---|---|---|---|
| 0% | 0.409% (1% fees) | 0.204% (3%) | 0.104% (6%) | 0.055% (10%) | 0.018% (32%) |
| 10% a year | 0.410% (2%) | 0.208% (5%) | 0.113% (13%) | 0.070% (30%) | 0.066% (82%) |
| 25% a year | 0.412% (2%) | 0.219% (9%) | 0.147% (33%) | 0.168% (71%) | 1.11% (99%) |

*Table 3. The ratio under steady fee growth, with fees as a share of the reward in brackets.*

Even 25 per cent a year compounded, which multiplies fees by about 40 by 2043, leaves the ratio below today's level until about 2049. Faster growth cannot run for long: a fee per block is a fee per transaction times the transactions a block can hold, and both are bounded. At today's count of about 5,600 transactions per block [21], fee revenue of 3 BTC per block means users paying on average about 55,000 satoshis per transaction (about 0.00055 BTC), against 412 today. Whether they would pay that is a question about demand, not about the schedule. Easley, O'Hara and Basu's result is that fees rise when demand presses on capacity [14]; Bitcoin's 2026 activity, in which about 80 per cent of transactions moved less than 0.01 BTC, much of it attributed to Runes, Ordinals, BRC-20 and OP_RETURN use [21], is not obviously demand that would pay a hundred times more.

The second problem is variance. Carlsten and colleagues' instability arises when fees vary from block to block and dominate the reward [13]. Table 3 shows when that regime arrives: fees pass half the reward in about 2040 at 25 per cent growth and about 2044 at 10 per cent (output §6). The schedule does not just shrink the security payment; it changes its composition towards the part that makes mining unstable.

### 4.4 Ethereum: issuance buys quantity, not price

Ethereum's design is different, and so is its question. The protocol pays stakers. Anyone with ETH can stake. So the amount staked is not set by the protocol; it adjusts until the yield just pays the marginal staker.

**Proposition 2 (derived).** *In a proof-of-stake system with free entry, in equilibrium the total reward to stakers equals the marginal staker's cost times the stake: I(D) + F = c·D, where I is issuance, F is fees and tips paid to stakers, and c is the marginal cost. If all stakers have the same cost, c is fixed, and the issuance curve sets D but not c. Scaling the curve by λ < 1 cuts stake and issuance together; with negligible fees both fall by λ². With differing costs, a cut also lowers c, because the high-cost stakers leave.*

The proof: the marginal staker stakes until yield equals cost, (I + F)/D = c, so I + F = cD. With I = λ·166.3·√D and F = 0, the condition gives √D = λ·166.3/c, so D and I both scale with λ². With fees, the scaling is milder but the identity holds.

The proposition says something that the debate often blurs. Issuance on Ethereum is not mainly the price of security; the price is c, set by stakers' alternatives. Issuance chiefly sets the quantity of security bought, moving along stakers' supply curve. A cut in issuance does not make security cheaper. It buys less of it. Whether less is enough is a separate question, and one with a reasonable case on both sides; Elowsson's argument is precisely that Ethereum is buying more stake than it needs and paying for it with dilution of non-stakers [17].

With identical costs, the result is stark. A curve half as generous holds 13.9 million ETH staked instead of 44.2 million (output §3b). Stakers do not have identical costs: some run their own hardware, some use liquid staking tokens whose opportunity cost is nearly zero, some are exchanges. To capture that, the script draws stakers' reservation yields from a lognormal distribution, calibrated so that today's curve and today's total yield (2.63 per cent, including about 0.125 per cent from priority fees and MEV, which paper 3 put at about 5 per cent of issuance) give today's 36.1 per cent staking ratio. The dispersion σ is not known; the script reports σ = 0.25, 0.5 and 1.0. With wider dispersion, more stakers have low costs and stay when the yield falls.

| Curve | Staked (M ETH) | Issuance (ETH/yr) | Yield | Slashable third (M ETH) |
|---|---|---|---|---|
| Current | 44.19 | 1,105,622 | 2.63% | 14.73 |
| Elowsson, k = 2²⁶ | 28.4 – 33.8 | 623,000 – 643,000 | 2.07 – 2.39% | 9.5 – 11.3 |
| Elowsson, k = 2²⁵ | 23.0 – 29.1 | 473,000 – 481,000 | 1.84 – 2.30% | 7.7 – 9.7 |
| EIP-8363, after transition | 27.7 – 32.0 | 577,000 – 603,000 | 1.98 – 2.38% | 9.2 – 10.7 |
| EIP-8363, at activation (factor 128) | 39.9 – 40.8 | 940,000 – 969,000 | 2.44 – 2.57% | 13.3 – 13.6 |

*Table 4. Equilibrium stake under four curves. Ranges run from σ = 0.25 (larger fall in stake) to σ = 1.0. "Slashable third" is one-third of stake, the amount an attacker who finalised conflicting blocks would forfeit at minimum (paper 3).*

Three results come out of the table.

First, the two proposals are close in effect. Elowsson's first step and EIP-8363's end state each cut issuance by 42 to 48 per cent and stake by 24 to 37 per cent. Elowsson's final setting cuts issuance by about 57 per cent and stake by 34 to 48 per cent.

Second, the static and equilibrium readings of EIP-8363 differ. Its authors' estimate, a fall in consensus yield from 2.6 to 1.2 per cent at a 33 per cent staking ratio, is correct as a statement about the formula (the script reproduces it: 2.62 to 1.18 per cent; at today's 36.1 per cent the static fall is from 2.50 to 0.93 per cent). But it is not where the system settles. Stake leaves until the yield again pays the marginal staker, and the model puts the long-run consensus yield at 1.80 to 2.18 per cent (1.98 to 2.38 per cent including fees and MEV), not 1.2. The burn's effect lands on the quantity of stake, not mainly on the yield.

Third, issuance falls faster than stake. Under every curve and every σ, issuance per unit of stake falls (from 2.50 to between 1.65 and 2.20 per cent), because the marginal stakers who leave are the high-cost ones, and the ones who remain accept less. That is the heterogeneous version of Proposition 2: a cut buys less stake, but it also buys the remaining stake more cheaply, because it moves down the supply curve of stakers.

Paper 3 found that most of Ethereum's issuance is a transfer from holders who do not stake to those who do. The script's §4 restates the same fact in rates. At today's burn, net issuance is 0.87 per cent; a non-staker is diluted by 0.86 per cent a year; a staker's yield, net of dilution, is 1.74 per cent. Using paper 3's method, net issuance times the unstaked share, the transfer from non-stakers is about 680,000 ETH a year, 59 per cent of the gross payment to stakers (output §6). This is the cost that the proposals are trying to cut. Table 4 shows what it buys.

### 4.5 When issuance ends

What happens to security when issuance reaches zero is the forward question every schedule must face. Bitcoin's schedule answers it by design, with zero. Ethereum's could reach it by burn or by a curve change. Proposition 2 gives the proof-of-stake answer directly.

**Proposition 3 (derived).** *With no issuance, a proof-of-work chain's annual security spend equals its annual fee revenue, and a proof-of-stake chain's stake equals its annual fee revenue divided by the marginal staker's cost: D = F/c. Proof of stake turns a fee flow into a stock at the rate 1/c.*

For Bitcoin, Table 2's last row is the answer: at today's fees the security spend would be about 1,200 BTC a year, 0.006 per cent of the 21 million cap. For Ethereum, at today's fee and MEV income to stakers (about 55,000 ETH a year in the calibration) and today's marginal cost of 2.63 per cent held fixed (identical costs), stake would settle at 2.1 million ETH, about one-twentieth of today's 44.19 million, and the slashable third at about 0.7 million ETH. With the lognormal costs of §4.4, the low-cost stakers stay and fee-only stake is 3.1, 4.3 and 7.1 million ETH at σ = 0.25, 0.5 and 1.0 (output §6). The figure is sensitive to both inputs (output §5): doubling fees doubles it; halving the marginal cost doubles it again. At five times today's fees and a marginal cost of 0.5 per cent, which is roughly what a liquid staking token with no loss of liquidity might imply, a fee-only Ethereum would hold 55 million ETH staked, more than today. The lesson is not a forecast. It is that a fee-only proof-of-stake chain's security depends on two numbers, fees and the cost of staking, and that the second can be pushed down by financial engineering in a way that the cost of electricity cannot.

That contrast is the main structural difference the schedule exposes. Proof of work consumes its reward: security spend equals reward, and the attack cost is a flow. Proof of stake capitalises its reward: stake equals reward divided by c, and the attack cost is a stock. At c = 2.63 per cent, one ETH of annual reward holds about 38 ETH of stake and about 13 ETH of slashable third. The ratio of what is at risk to what is paid each year is 1/(3c) for proof of stake, which is the "thirteen times" paper 3 measured, and roughly the duration of an attack for proof of work. The schedule decides the reward; the design decides how far each unit of reward goes.

### 4.6 Is a schedule in code a commitment?

A schedule in code is binding only as long as the people who run the code accept it. It can be changed by a fork. So the question Kydland and Prescott asked of central banks [19] applies: when the temptation to change policy arrives, does the rule hold?

The record is short but informative. Table 5 lists eleven changes, or reaffirmations, of monetary rules in code across six chains since 2010 that the author could find and verify.

| Date | Chain | Change | Direction for holders |
|---|---|---|---|
| 15 Aug 2010 | Bitcoin | Value-overflow bug created 184 billion BTC in block 74,638; a soft fork within five hours rejected the outputs, and the fixed chain overtook at block 74,691 [24] | restored the cap |
| Feb 2014 | Dogecoin | Creator announced that supply would have no cap; accounts differ on whether a 100-billion cap had been intended [25][33] | kept issuance (disputed) |
| 16 Oct 2017 | Ethereum | Byzantium: block reward 5 → 3 ETH (EIP-649) [26][27] | cut issuance |
| 28 Feb 2019 | Ethereum | Constantinople: block reward 3 → 2 ETH (EIP-1234) [26][28] | cut issuance |
| 5 Aug 2021 | Ethereum | London: EIP-1559 burns the base fee [26] | cut net issuance |
| 9 Jun 2022 | Monero | Tail emission starts at 0.6 XMR/block (block 2,641,623), as fixed in the emission rules years in advance [5][31] | kept issuance (pre-committed) |
| 15 Sep 2022 | Ethereum | The Merge ends proof-of-work rewards [26] | cut issuance |
| 23 Nov 2024 | Zcash | NU6 with halving: 20% of subsidy redirected to a lockbox (12%) and community grants (8%) [29] | redirected issuance |
| 13 Feb 2025 | Solana | SIMD-0096 (approved May 2024) ends the 50% burn of priority fees; all go to block producers [30][32] | raised net issuance; paid to validators |
| 28 Aug 2026 | Solana | Validators approve doubling the disinflation rate (SIMD-0550); activation pending [9][10] | cut issuance |
| 1 Oct 2026 | Ethereum | EIP-8363 (burn of staking rewards) withdrawn from Hegota for separate process [8] | cut proposed, not passed |

*Table 5. Changes to coded monetary rules, 2010–2026. Not a complete census; selection is by prominence and verifiability.*

**Observation 4 (reported pattern, judgement).** *In this sample, every change that passed cut gross issuance, redirected it without raising it, restored a rule that had been broken, or (once, Solana's SIMD-0096) ended a burn so that fees went to the validators who voted for the change. Monero's tail emission was fixed years in advance, and Dogecoin's uncapped supply was announced within weeks of launch. No chain in the sample raised gross issuance above what holders expected.*

The sample is small and selected, and §7 takes up what that means. SIMD-0096 is the instructive exception: it raised net issuance, but the beneficiaries were the deciders themselves. The common thread is that changes pass when they benefit the people who decide now. The shape is suggestive. Kydland and Prescott's problem is a bias towards inflation: a policymaker who can create surprise money is tempted to, because the gain comes now and the cost later. On these chains the decision is made by current holders, validators and developers, and for them the gain from an issuance cut comes now (less dilution, a better story for the coin), while the cost, a smaller security payment, comes later and falls partly on future users. The bias that a coded rule must resist is therefore not towards inflation but towards cuts. A schedule in code is a strong commitment against inflation, because raising issuance against holders is the one change no chain has managed, and a weak commitment against cuts, which pass with some regularity.

That has a direct consequence for Bitcoin. Its schedule's main risk, §4.3 argues, is that the subsidy falls faster than fees rise. The one remedy that would address it directly, a tail emission, is the kind of change Table 5 suggests is hardest to pass. Bitcoin's monetary rule is therefore likely to stay as it is. The commitment is credible precisely in the direction that makes the security question harder.

### 4.7 Findings

1. A proof-of-work chain's security payment, measured against the value it protects, is a ratio in its own coin; price does not affect it. Bitcoin's is 0.82 per cent and halves in April 2028 unless fees rise about seventy-fold in bitcoin terms (derived and measured inputs).
2. Holding today's ratio through 2040 needs about 44 per cent annual fee growth in bitcoin terms, sustained, and implies average fees of about 55,000 satoshis per transaction (modelled).
3. In proof of stake with free entry, total reward equals marginal cost times stake. Issuance sets the quantity of stake, not its price (derived).
4. The two leading Ethereum proposals would cut issuance by 42 to 57 per cent and stake by 24 to 48 per cent; EIP-8363's long-run consensus yield is 1.8 to 2.2 per cent, not the static 1.2 (modelled).
5. When issuance ends, proof-of-stake stake equals fee revenue divided by the marginal staker's cost: 2.1 to 7.1 million ETH at today's figures (modelled; very sensitive to inputs and to the cost distribution).
6. Coded schedules have been changed often, but only towards less issuance or to restore a rule. The commitment is firm against inflation and soft against cuts (reported pattern; judgement).

## 5. The four lenses

### 5.1 Technical

A schedule is easy to write and hard to read. Bitcoin's is a few lines, yet even it has needed repair: beyond the 2010 overflow in Table 5, BIP 42 (2014) fixed a latent bug that would have restarted the subsidy after 64 halvings, and CVE-2018-17144 (2018) was a bug that could have let a miner create coins by spending the same output twice in one block [34]. Ethereum's is spread across a formula in stake, a fee burn that depends on blob and gas markets, and penalties; its effective issuance is not visible in any single place. The technical cost of a dynamic schedule is that its outcome cannot be predicted without a model of how people respond, which is what §4.4 builds. A second technical point is easy to miss: Solana's change is waiting not on politics but on arithmetic. Reward calculations in floating point gave slightly different results in different clients, which is tolerable while one client dominates and not when two must agree to the last lamport [10]. Monetary policy by code inherits the precision of the code.

### 5.2 Economic

The economics divides cleanly into the two jobs of §2.2. For distribution, early issuance did its work: Bitcoin is about 96 per cent mined, and Ethereum's and Solana's supply is widely held. For security, issuance is a payment, and the right comparison is with what it buys. On proof of work, it buys a flow of consumed resources whose ratio to value is falling on a fixed schedule. On proof of stake, it buys a quantity of stake at a price set outside the protocol. In both, the schedule's choices are choices about the quantity of security, and their costs fall on non-stakers (proof of stake) or on all holders (proof of work). Holders who prefer less dilution are, whether they say so or not, voting for less security; a reasonable vote, if the security is more than needed, but a vote with a cost.

### 5.3 Institutional

A coded schedule moves monetary policy from an institution to a process. The process is less accountable than a central bank, since no one is charged with getting it right, and less flexible, since changing it takes rough consensus among people with different interests. Table 5 shows that the process works in one direction and not the other. The EIP-8363 withdrawal shows the process discovering that it has no proper venue for monetary decisions: its authors concluded that a fork-scoping meeting was the wrong place and proposed a series of forums [8]. Solana's case shows the opposite: a formal stake-weighted vote passed with 67.001 per cent of decisive votes [9], a mechanism closer to a shareholder vote than to a monetary committee. Neither is a central bank, and neither has to answer to people who hold the coin without staking it.

### 5.4 Human and ecological

For people, the schedule's effect is mostly felt as price and fees. Low issuance supports the narrative of scarcity that draws savers; high fees, which Bitcoin's schedule needs (§4.3), price out the small transactions that make up most of its activity, whether payments or token and inscription traffic [21]. There is a tension here that the design intent did not face: the payment Bitcoin needs from fees is a payment from users, and the users most able to pay it are the ones least in need of a cheap settlement network. Ecologically, the schedule is the footprint. Paper 25 showed that proof-of-work energy scales with the reward; a halving roughly halves the reward in bitcoin, and so, at fixed prices and efficiency, halves the energy. The schedule that worries a security analyst reassures an ecologist, and both are reading the same table.

## 6. Synthesis

The four schedules began as distribution plans and have become security plans without being redesigned for the purpose. In each, the schedule mainly chooses a quantity: how much is spent on hashing, or how much stake is held. None of them sets a price directly. Bitcoin's subsidy falls on a fixed path; whether fees replace it depends on demand for blockspace in bitcoin terms, which on current evidence would need to rise by two orders of magnitude within fifteen years to hold the security ratio constant. Ethereum's curve sets how much stake sits behind the chain; the 2026 proposals would roughly halve issuance and cut stake by a quarter to a half. In both, when issuance ends, fees are all that is left, and today's fees would support a small fraction of today's security.

This paper adds one result that its predecessors in the series did not: the commitment that a coded schedule provides runs in one direction. Writing monetary policy in code solves the inflation problem it was designed to solve. It does not solve, and may sharpen, the opposite problem: a bias towards issuance cuts that benefit current holders and weaken future security.

The first anthology's paper *What the Burn Buys* argued that Bitcoin's heat is a certificate of cost, not a tax, but that heat growing with security is a design choice rather than a law: the "fare structure" of proof of work could have been different. This paper reaches a parallel conclusion about time. The path of the payment is also a choice, set once in 2009 for reasons of distribution, and not revisited. Neither paper's conclusion depends on the other's; the parallel is that both find the security of a chain resting on a schedule that was chosen for other purposes.

## 7. The strongest case against

**"The security ratio is the wrong measure."** A falling ratio is not a failing chain. Budish's own framework says the risk depends on the attack's gain, which depends on what can be double-spent and on whether attackers can rent hardware [11]. Bitcoin's ASIC market makes renting harder than his baseline assumes, and an attacker who destroys confidence may destroy the value of their own hardware. Paper 3 showed that no successful majority attack has happened on these chains. This is a fair objection, and the paper does not claim a threshold. It does claim that the ratio falls by two orders of magnitude on the schedule unless fees rise, and that nobody, including the chain's defenders, has a model in which that does not matter at all.

**"Fees will rise, as they have before."** Fees have spiked several times, in 2017, in 2021 and with inscriptions in 2023–2024. A world in which Bitcoin settles large volumes of value through batching, rollups or other layer-2 systems could generate much larger fees per transaction. This is possible. Table 3 shows what it would take: sustained growth in bitcoin terms, not spikes, and growth fast enough to outpace halvings. The 2026 evidence (fees 0.73 per cent of the reward; 80 per cent of transactions small) points the other way, but it is one year.

**"The staking model is too simple."** The lognormal cost distribution is an assumption, the dispersion is unknown, fees and MEV are held fixed, and the model ignores liquid staking tokens' effect on stakers' costs, the entry and exit queues, and the risk that a cut drives stake towards a few large operators, which is what EIP-8363's authors fear from the other direction [7]. All true. The model's purpose is to show that the static estimate is wrong in a predictable direction and to bound the size of the effect, not to forecast. The identity at the core of Proposition 2, I + F = c·D, holds for any cost distribution; the stronger reading, that issuance leaves c unchanged, needs identical costs, and Table 4 shows c falling to 1.84–2.39 per cent when costs differ.

**"Table 5 is cherry-picked."** The catalogue is of prominent changes the author could verify, and a different selection might include, for example, changes that raised issuance on smaller chains. The observation is about major chains with large holder bases, where the incentives described are strongest. A systematic census would test it.

**"Code is a commitment because forks are costly, not because of who votes."** Some argue the rule holds because changing it would split the community and the chain, and that the costs of a fork, not holders' interests, are what bind. That may be right, and it is consistent with Observation 4: a fork that cuts issuance divides fewer people than one that raises it, which is exactly why cuts pass.

## 8. What would change the conclusion

- **Sustained fee growth on Bitcoin.** If fees per block grew at 25 per cent a year or more in bitcoin terms for several years, §4.3's concern would ease. The 2028 halving is the first test: fees per block in the year after it, against 1.62 BTC.
- **A measured staking supply curve.** If Ethereum's staking ratio barely moved after a yield change, the cost distribution would be wider than σ = 1.0 and the stake cuts in Table 4 would be smaller. EIP-8363's eighteen-month transition, if ever enacted, would give the first natural experiment.
- **A tail emission on Bitcoin, or an issuance increase on Ethereum, that passes.** Either would contradict Observation 4.
- **Evidence of attack.** A majority attack on a large proof-of-work chain whose ratio had fallen, or on a proof-of-stake chain whose stake had shrunk, would move the security questions from hypothetical to measured.
- **A large fall in the cost of staking.** If restaking and liquid staking push the marginal staker's cost towards zero, Proposition 3's fee-only stake grows large, and the proof-of-stake case for low issuance strengthens.

## 9. What is declined

This paper does not forecast prices or fees, or say what security ratio or stake is enough. It does not assess the merits of any proposal as policy. It does not model MEV, restaking (paper 17), or the distribution of stake across operators. The catalogue is not a census. The proxy this work runs behind blocks chain RPCs and data APIs, so no figure here was read from a chain: all are published figures or projections, each cited, and the procedure to refresh them is in Appendix A. Solana's model is a schedule, not an equilibrium, because its stake is two-thirds of supply and its staking response is not modelled here.

## Related papers in this series

Paper 3 (*Who Pays for Security*) measures today's payment and its incidence; this paper projects it. Paper 2 (*Agreement and Its Price*) sets out what security means for consensus. Paper 5 (*What Money Is, for Builders*) treats issuance as part of what makes a token money. Paper 11 (*Pricing Blockspace*) analyses the fee market on which §4.3's fees depend. Paper 17 (*Borrowed Security*) covers restaking, which changes the marginal staker's cost in §4.5. Paper 21 (*Ruling a Protocol*) analyses the governance processes of §5.3. Paper 25 (*The Physical Footprint*) links the reward to energy.

## Appendix A. Computation

The script `code/08-monetary-policy/monpol.py` has five sections.

1. Bitcoin supply and subsidy by height (exact integer halvings), the security ratio 52,560·R/Q, the fee per block needed to hold today's ratio at each date, and steady-growth scenarios.
2. Ethereum's ideal issuance 166.32·√D (from 940.8659·√N at 32 ETH per validator), net issuance at the November burn, Solana's taper at 15 and 30 per cent, and Monero's tail inflation.
3. Staking equilibrium. Fraction staked f solves f = Φ((ln y(fS) − μ)/σ), where y is total yield under the curve, including fees and MEV F = 0.05 × issuance at 44.19M staked (about 55,000 ETH a year, paper 3's ratio). μ is set so that today's curve gives f = 0.3615. Curves: current; Elowsson with k = 2²⁶ and 2²⁵; EIP-8363 with b = min(1, (D/60.25M)^1.5) at base reward factor 64 and 128. Bisection on f. Section 3b solves the homogeneous case exactly.
4. Dilution of non-stakers and real yield of stakers at four burn levels.
5. Fee-only security for proof of work (spend = fees) and proof of stake (D = F/c) under a grid of fees and costs.

To refresh with live data, replace the constants at the top of each section (height, fees, transactions per block, supply, staked, burn) with values from a node or block explorer and rerun. The script prints every figure the paper quotes.

## Claim status summary

| Claim | Status |
|---|---|
| Bitcoin's security ratio is independent of price (Prop. 1) | derived |
| Ratio 0.822% today, 0.409% after 2028 at today's fees | derived from reported inputs |
| 71× fees to hold ratio in 2028; 134× in 2040; 44%/yr growth | modelled |
| Rewards = marginal cost × stake; issuance sets quantity (Prop. 2) | derived |
| Proposals cut issuance 42–57%, stake 24–48% | modelled (cost distribution assumed) |
| EIP-8363 long-run consensus yield 1.8–2.2%, not static 1.2% | modelled |
| Fee-only stake D = F/c (Prop. 3); 2.1–7.1M ETH at today's inputs | derived; modelled |
| ETH net issuance 0.87%, non-staker dilution 0.86% | derived from reported inputs |
| Solana taper: floor in 2.6–3.2 vs 5.75 years (depends on activation date) | derived from reported schedule |
| SIMD-0550 approved, awaiting SIMD-0607 | reported |
| EIP-8363 withdrawn from Hegota, 1 Oct 2026 | reported |
| Coded changes have run only towards less issuance (Obs. 4) | reported pattern; judgement |
| The commitment is firm against inflation, soft against cuts | judgement |

## References

[1] Nakamoto, S. (2008). *Bitcoin: A Peer-to-Peer Electronic Cash System*, §6. https://bitcoin.org/bitcoin.pdf

[2] Edgington, B. *Upgrading Ethereum*, Part 2: Issuance (max annual issuance 940.8659 × √N for N validators). https://eth2book.info/latest/part2/incentives/issuance/

[3] stake.fish (2026). ETH real yield 2026: staking rewards vs supply growth, 24 November 2026 (issuance ~1.09M ETH/yr; 3,298 ETH burned in 30 days; supply 122,247,062). https://blog.stake.fish/eth-real-yield-supply-growth/

[4] Helius (2026). SIMD-550: Solana disinflation (inflation 3.82% at 1 June 2026; schedule 8% initial, −15% a year, 1.5% terminal), 16 June 2026. https://helius.dev/blog/simd-550-solana-disinflation

[5] Monero Project. Technical specs (tail emission 0.6 XMR per 2-minute block after main emission; ~18.132M by end of May 2022). https://docs.getmonero.org/technical-specs/

[6] Crypto Briefing (2026). Bitcoin halving progresses to 57%, with roughly 90,000 blocks left until 2028 reward cut, 27 July 2026. https://cryptobriefing.com/bitcoin-halving-57-percent-progress-2028/

[7] pintail, de Tychey, J., dapplion, pa7x1, von Daniels, L. and Drake, J. (2026). EIP-8363: Tapered Issuance Burn (Draft, created 14 July 2026). https://eips.ethereum.org/EIPS/eip-8363

[8] The Block (2026). Ethereum staking reward burn proposal EIP-8363 pulled from Hegota upgrade, 1 October 2026. https://theblock.co/news/ecosystems/2026-10-01-ethereum-staking-reward-burn-proposal-eip-8363-pulled-hegota-upgrade-417419

[9] Devrels (2026). SGP-0002: vote passed, SIMD-0550 still to activate (vote closed 28 August 2026, 67.001% in favour). https://devrels.xyz/articles/solana-double-disinflation-simd-0550

[10] Solana Compass (2026). SIMD-0607 must merge before Solana's disinflation rate can activate, Anza says. https://solanacompass.com/news/simd-0607-must-merge-before-solanas-disinflation-rate-can-activate-anza-says

[11] Budish, E. (2025). Trust at scale: the economic limits of cryptocurrencies and blockchains. *Quarterly Journal of Economics* 140(1), 1–62.

[12] Budish, E. (2018). *The Economic Limits of Bitcoin and the Blockchain.* NBER Working Paper 24717.

[13] Carlsten, M., Kalodner, H., Weinberg, S. M. and Narayanan, A. (2016). On the instability of Bitcoin without the block reward. *Proceedings of ACM CCS 2016*, 154–167.

[14] Easley, D., O'Hara, M. and Basu, S. (2019). From mining to markets: the evolution of bitcoin transaction fees. *Journal of Financial Economics* 134(1), 91–109.

[15] Pagnotta, E. S. (2022). Decentralizing money: Bitcoin prices and blockchain security. *Review of Financial Studies* 35(2), 866–907.

[16] Cong, L. W., He, Z. and Tang, K. (2025). *The Tokenomics of Staking.* NBER Working Paper 33640.

[17] Elowsson, A. (2024). Reward curve with tempered issuance: EIP research post. Ethereum Research, 1 April 2024. https://ethresear.ch/t/reward-curve-with-tempered-issuance-eip-research-post/19171

[18] Friedman, M. (1960). *A Program for Monetary Stability.* New York: Fordham University Press.

[19] Kydland, F. E. and Prescott, E. C. (1977). Rules rather than discretion: the inconsistency of optimal plans. *Journal of Political Economy* 85(3), 473–491.

[20] CryptoSlate (2026). Bitcoin miners face a new profitability cliff as difficulty heads for an 8.5% jump (Luxor fee data, 16 November 2026). https://cryptoslate.com/bitcoin-miners-face-shrinking-revenue-and-tighter-electricity-margins-as-a-projected-difficulty-increase-threatens-less-efficient-machines/

[21] The Block (2026). CryptoQuant says bitcoin microtransactions now make up 80% of daily transactions, 18 June 2026. https://www.theblock.co/post/405340/cryptoquant-bitcoin-micro-transactions-btc

[22] TokenPost (2026). Staking weekly: ether staked reaches 44.19 million ETH, 16 November 2026. https://www.tokenpost.com/news/investing/58350

[23] 24/7 Wall St. (2026). Ethereum's supply: are we seeing inflation again at $2,700?, 5 October 2026. https://247wallst.com/investing/cryptocurrency/2026/10/05/ethereums-supply-are-we-seeing-inflation-again-at-2700/

[24] Bitcoin Wiki. Value overflow incident (CVE-2010-5139). https://en.bitcoin.it/wiki/CVE-2010-5139

[25] Daily Dot (2014). Dogecoin will have no mining limit, 5 February 2014. https://dailydot.com/dogecoin-no-mining-limit-infinite

[26] ethereum.org. The history of Ethereum (Byzantium 16 Oct 2017; Constantinople 28 Feb 2019; London 5 Aug 2021; Paris/The Merge 15 Sep 2022). https://ethereum.org/history

[27] Schoedon, A. and Buterin, V. (2017). EIP-649: Metropolis difficulty bomb delay and block reward reduction. https://eips.ethereum.org/EIPS/eip-649

[28] Schoedon, A. (2018). EIP-1234: Constantinople difficulty bomb delay and block reward adjustment. https://eips.ethereum.org/EIPS/eip-1234

[29] Electric Coin Company (2024). Zcash halvening and NU6: embracing the new dev fund. https://zodl.com/zcash-halvening-nu6-embracing-the-new-dev-fund

[30] The Block (2024). Solana validators to receive full priority fees as SIMD-0096 proposal gains approval, 28 May 2024 (50% base-fee burn retained). https://www.theblock.co/post/296932/solana-validators-to-receive-full-priority-fees-as-simd-0096-proposal-gains-approval

[31] Revuo Monero Weekly (2022). Issue 123, 9 June 2022 (tail emission begins at block 2,641,623). https://git.hackliberty.org/Git-Mirrors/revuo-weekly/raw/commit/69bfc2da4c88823991cda9300aa081d39c04f7de/_posts/2022-06-09-issue-123.md

[32] The Defiant (2025). Solana proposal to pay full priority fees to validators goes live (13 February 2025). https://thedefiant.io/solana-proposal-to-pay-full-priority-fees-to-validators-goes-live

[33] Wikipedia. Dogecoin (supply history: initial intended limit of 100 billion; February 2014 announcement that no limit would be added). https://en.wikipedia.org/wiki/Dogecoin

[34] Bitcoin Optech. CVE-2018-17144. https://bitcoinops.org/en/topics/cve-2018-17144/ ; Wuille, P. (2014). BIP 42: A finite monetary supply for Bitcoin. https://github.com/bitcoin/bips/blob/master/bip-0042.mediawiki

[35] Barro, R. J. and Gordon, D. B. (1983). Rules, discretion and reputation in a model of monetary policy. *Journal of Monetary Economics* 12(1), 101–121.

---

*Monetary Policy by Code, v0.2 draft, 9 December 2026. v0.2 applies the cold read and reference audit: EIP-8363 yields compared on a consensus basis; Proposition 2's claim that issuance leaves the price of stake unchanged limited to identical costs; fee-only stake reported under heterogeneous costs (2.1–7.1M ETH); Solana's SIMD-0096 added to the catalogue and Observation 4 restated; Dogecoin's cap history marked disputed; Monero's tail-emission date corrected to June 2022; Bitcoin's later supply bugs (BIP 42, CVE-2018-17144) noted; Solana taper timing conditioned on activation; transfer computed by paper 3's method. Corrections will be made in place and logged in the series errata.*
