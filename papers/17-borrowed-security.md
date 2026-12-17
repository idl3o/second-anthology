---
title: "Borrowed Security"
subtitle: "Restaking stress-tested: when one stake secures many services, how far a loss travels, what the theory's bound does and does not say, and why the losses so far have come through liquidity rather than slashing"
series: "The Second Anthology"
part: "IV. Scale, security and durability"
number: 17
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (cascade simulations on stated restaking graphs, a derived threshold for correlated shocks, a comparison of shared and unique stake, and a liquidation identity for looped restaking tokens), with a literature synthesis on restaking security"
---

# Borrowed Security

*Restaking stress-tested: when one stake secures many services, how far a loss travels, what the theory's bound does and does not say, and why the losses so far have come through liquidity rather than slashing*

The Second Anthology · Paper 17 · v0.2 draft · 8 December 2026

---

## Abstract

Restaking lets a validator's stake, already put up to secure one blockchain, be put up again to secure other services: oracles, bridges, data layers, coprocessors. Each service gains security it did not have to raise, and each staker earns more than one reward on the same capital. The price is that the same stake now backs several promises at once, so a loss in one place can weaken all the others. Durvasula and Roughgarden (2024) gave the standard model of this risk and its central result: if every attack on the network would cost the attackers at least (1 + γ) times what it would earn them, a shock that destroys a fraction ψ of all stake can lead to a total loss of less than (1 + 1/γ)ψ, and no smaller bound holds for all networks. This paper stress-tests stated restaking graphs in that model and adds four results. First, for a correlated shock that cuts every stake by the same fraction, the answer is not a multiple but a threshold: no further loss at all while ψ < γ/(1 + γ), and a jump to large attacks as soon as ψ passes it, to a total loss of 41 to 51 per cent of stake just above the threshold in the base graph (Proposition 2). At the threshold the theorem's bound equals the whole stake, so it gives no guidance precisely where correlated shocks begin to bite. Second, across twenty random 24-operator, 10-service graphs, losing the largest operator produced losses well inside the bound but far from small: a mean of 3.1 and a maximum of 5.4 times the shock at γ = 0.1, against a bound of 11 (Proposition 3). Third, the "unique stake" design that EigenLayer adopted when slashing went live in April 2025, in which each slice of stake can be slashed by one service only, removes propagation altogether and cut the worst case by a fifth to a half, but under a calibration that holds each network's slack fixed it exposed weakened services to direct attack more often (Proposition 4). Fourth, the losses restaking has actually produced came through a different channel: liquid restaking tokens used as collateral in leveraged loops. A loop with leverage L and liquidation threshold LT is liquidated when the token falls by more than 1 − (1 − 1/L)/LT, so the 18 per cent fall of Renzo's ezETH in April 2024 would liquidate any loop above about 4.2 to 4.5 times on a market whose oracle tracked the aggregate price, with no slashing involved (Proposition 5). Restaking's largest protocol held $4.2 billion on 2 December 2026, down from $22.1 billion in August 2025 (in dollars; part of the fall is ether's own price), and no major slashing event had been reported by mid-2026. The theory of slashing cascades is sound and its bound is the right worst case; the dangers that have materialised are the leverage built on top and the correlated faults that the bound handles least well.

## Plain-language summary

When you stake coins to help run a blockchain, you put them up as a deposit that can be taken away if you cheat. Restaking means promising that same deposit to other services as well, so that one pile of money stands behind several promises. That is efficient, because new services do not have to raise their own deposits, and it pays the staker more. It is also risky, because if part of the pile is lost, every service it backed is suddenly less protected, and a service that is less protected may become worth attacking. If someone attacks it and loses their deposit as a penalty, the services that deposit backed are weakened in turn, and so on. That chain reaction is called a cascade.

Researchers have shown that if every attack would cost attackers a margin more than it would earn them, a cascade can only multiply the first loss by a limited amount: with a 10 per cent margin, by at most eleven times. This paper simulates restaking networks to see how that limit behaves. In the networks tested, losing the largest operator multiplied the loss by about three on average, inside the limit but not small. When every operator loses the same small share at once, as could happen if they all ran the same faulty software, the picture changes: nothing more is lost until the shared loss passes a definite tipping point, and then a large part of the network is attacked at once. A newer design, in which each part of a deposit is promised to only one service, stops losses spreading but leaves each service thinner on its own. Finally, the money people have actually lost around restaking so far did not come from deposits being taken. It came from people borrowing heavily against tradable receipts for restaked coins, which fell in price when holders could not yet redeem them.

## 1. The question

When the same stake secures several services, how far can a loss travel, what determines the distance, and which channels of loss have mattered in practice?

The question matters because restaking turned one of the cleaner ideas in blockchain design, that security is bought by putting value at risk of loss (paper 3), into a shared resource whose limits are not obvious. A blockchain secured by its own stake has one promise per unit of stake. A restaking network has several. The arithmetic of security then depends on the shape of a graph rather than on a single number, and the theory that describes it is recent.

The paper's answer, in brief: the worst-case bound from the literature is correct and tight, but it says least where correlated shocks bite; actual cascades in stated graphs run well below it; the main design change since 2024, unique stake, removes propagation at a cost in per-service thinness; and the realised losses came from leverage on restaking receipts, which the cascade theory does not model.

## 2. Background

### 2.1 What restaking is

In proof-of-stake systems a validator deposits stake that the protocol can destroy, or "slash", if the validator provably misbehaves, for example by signing two conflicting blocks. The deposit is what makes misbehaviour expensive (paper 2). Restaking extends this: a validator, or a staker who delegates to an operator, opts in to additional slashing conditions set by other services, called actively validated services (AVSs) on EigenLayer and networks on Symbiotic. If the operator breaks one of those conditions, the stake can be slashed on the service's behalf. The EigenLayer whitepaper (2023) framed this as "pooled security": rather than each service raising its own validator set and token, services rent security from stake that already exists [6].

The design is sometimes described as "borrowing Ethereum's security". The phrase is loose. What a service borrows is not Ethereum's consensus but the economic weight of stake that Ethereum's own rules also govern, together with an additional, service-specific slashing condition. A service is secure to the extent that corrupting it would cost more than it would earn, and that cost depends on how much stake can be slashed for that service and on whether the same stake is also promised elsewhere.

### 2.2 Liquid restaking tokens

Restaked positions are often wrapped in tradable receipts called liquid restaking tokens (LRTs), such as Renzo's ezETH or Ether.fi's eETH. An LRT represents a claim on restaked ether plus rewards, and can be used as collateral in lending markets. When redemption is slow or unavailable, the LRT's market price can fall below the value of the claim it represents. The first anthology's note *Earmark and Tier* made the general point in its own terms: an earmarked balance, such as a gift card trading steadily at 95 per cent of face, has a well-defined price in a common unit even though it is not money. An LRT is such a balance, and paper 6 found for stablecoins that the price of a claim is set by the gate through which it can be redeemed. Section 4.5 below applies that to LRTs.

### 2.3 The standard model

Durvasula and Roughgarden (2024) model a restaking network as a bipartite graph [1]. Validators (operators) v hold stake σ_v; services s each have a profit from corruption π_s, the value an attacker could extract by corrupting the service, and a threshold α_s, the fraction of the stake restaked to s that an attacker must control to corrupt it (one half for a majority-vote service, one third for many Byzantine fault-tolerant ones). A coalition of operators can attack a set of services if, for each service in the set, the coalition holds at least α_s of the stake restaked to it. The attack is profitable if the profits of the services attacked exceed the coalition's total stake, which the coalition loses by slashing. A network is secure if no profitable attack exists. It is secure with slack γ if every possible attack would cost at least (1 + γ) times its profit.

A shock removes a fraction ψ of all stake, for example through an unrelated slashing, a bug or an exit. With less stake, some attacks that were unprofitable may become profitable; if one is carried out, its attackers' stake is slashed, which removes more stake and may make further attacks profitable. The total fraction of stake lost, the shock included, is the cascade loss R_ψ.

### 2.4 Terms used below

- **Reuse**: the number of services each operator's stake is restaked to.
- **Shared collateral**: an operator's whole stake is slashable by each service it secures (the model of [1], and Symbiotic's restake delegators [13]).
- **Unique stake**: an operator divides its stake into slices, each slashable by one service only (EigenLayer since April 2025 [8], [10]).
- **Amplification multiple**: total loss divided by the initial shock.
- **Looping**: depositing an LRT as collateral, borrowing ether, buying more LRT and repeating, which multiplies exposure to the LRT's price.

## 3. State of the art

### 3.1 The cascade bound

Durvasula and Roughgarden's main theorem states that if the network is secure with slack γ, then for any shock ψ the total loss satisfies R_ψ < (1 + 1/γ)ψ [1]. Their worked example: with γ = 10 per cent, a shock of 0.1 per cent of stake leads to a total loss of at most 1.1 per cent. The bound is tight: for any γ > 0 and ψ with (1 + 1/γ)ψ ≤ 1 there are networks that come arbitrarily close to it. Without slack (γ = 0) a tiny shock can destroy all stake. They also give a local version, bounding losses within a part of the network that is overcollateralised even if other parts are not, and a bound on the number of attack rounds that, with equal stakes, grows only logarithmically with the network's size when γ > 0. Because computing γ exactly requires checking every set of services, they give a simpler sufficient condition that can be checked operator by operator. The paper appeared at ITCS 2025.

### 3.2 Incentives and attackers

Chitra and Pai (2024) extend the model with incentives: operators who respond to rewards, and an attacker whose profit is strictly submodular, meaning that attacking more services together earns less than the sum of attacking each alone [2]. In that setting, they find, large-scale cascades of the kind the worst-case model permits can be avoided, and they give an approximation algorithm for setting rewards to reach a target security level against an attacker limited in how many services it can attack at once. Their conclusion is that incentivised restaking can be secure if rewards are set properly. Chitra, Penna and Schneider (2025) show that no slashing mechanism can rule out both of two kinds of Sybil attack, in which an operator splits or merges identities to change its exposure; such attacks never help in homogeneous random graphs but can in graphs with even minimal community structure [4].

### 3.3 Elastic restaking

Bar-Zur and Eyal (2025) propose elastic restaking networks, in which operators may allocate more stake in total than they hold, and when one allocation is lost the remaining stake stretches to cover the others [3]. They find elastic networks more robust than the earlier approaches, and argue that restaking of this kind can strengthen, rather than weaken, the chain it draws on, against the community concern that it weakens it.

### 3.4 Architecture and correlation

Zhang, Cho and Marmolejo-Cossío (2026) compare collateral architectures directly [5]. Under unique stake, spreading fixed capital over more positions lowers risk towards a floor set by the correlation of slashing events; under shared collateral, risk grows roughly quadratically with the number of commitments when slashings are positively correlated. Risk aversion pushes allocators towards more positions under unique stake and fewer under shared collateral, and in competition allocators take on more exposure than a planner would. Their results come from synthetic environments, not calibrated estimates of live protocols.

### 3.5 What has happened

The ideas went live in stages. EigenLayer launched restaking deposits in 2023, without slashing. Slashing went live on its mainnet on 17 April 2025, through ELIPs 002 to 004, with operator sets and unique stake allocation [7], [8]. Eigen Labs described unique stake as letting operators "earmark" portions of delegated stake so that only one service can slash each portion, which "prevents cross-contamination of staking risk" [8]. A later proposal, ELIP-006, added redistributable operator sets, in which slashed funds can be paid to a chosen recipient rather than burned; EigenLayer's documentation now lists it as live on mainnet and warns of added risks: for stakers, malicious service governance, compromised operators and collusion between operators and services; and, among the risks for services, theft through a compromised slashing key together with the redistribution recipient's key [9], [10]. Symbiotic, which took collateral deposits from June 2024 and went fully live with slashing in January 2025, offers vaults whose delegators range from fully shared collateral ("restakes across multiple networks and multiple operators at once") to one network and one operator [13].

Restaking's scale has fallen sharply. DefiLlama recorded EigenCloud (formerly EigenLayer) at $4.18 billion on 2 December 2026, against an all-time high of $22.06 billion on 14 August 2025 [11]. A comparison page by Spark, describing figures "as of mid-2026" without attribution, reported no major slashing event across any restaking protocol [12]. Since then we found one unsourced report (July 2026) of a slashing caused by a misconfigured, unnamed service, with no confirmation from Eigen Labs or on-chain sources we could reach.

Two episodes outside the slashing model matter more for this paper. On 24 April 2024 Renzo's ezETH fell 18.3 per cent within minutes on aggregate markets, to about $2,642, and to around $700 on some trackers, after the announcement of its token distribution [14]; on Uniswap it touched $688 [16]. Withdrawals were not yet live, so holders who wanted out could only sell. Blockworks reported that "the issue was not one of insolvency, but illiquidity", that ezETH on the Morpho lending market exceeded $700 million, and, reporting Gearbox's co-founder speaking in a public audio session, that anyone with "over about 6x leverage got liquidated" [15]. Reported liquidations exceeded $60 million [16]. And in May 2023, before any of this, Ethereum's co-founder warned against application-layer projects extending the scope of Ethereum's consensus, urging the chain to "preserve the chain's minimalism" [17].

### 3.6 The gap

The theory gives a tight worst case and a set of refinements; the practice has moved to an architecture, unique stake, that the base model does not describe, and the realised losses came through a channel, leverage on LRTs, that the model leaves out. What is missing is a stress test of stated graphs that shows how far realised cascades fall below the bound, how correlated shocks behave, what unique stake changes, and how the liquidity channel compares. That is this paper's investigation.

## 4. Investigation

The script `code/17-restaking/restake.py` implements the model of section 2.3 and its output is in `output.txt` (Appendix A). Graphs have 24 operators with stake drawn from a Pareto distribution (shape 1.5 unless stated) and normalised to a total of 100, and 10 services, each with threshold α = 1/2. Each operator restakes to 4 services chosen at random unless stated. Service profits are set proportional to the stake securing each service and scaled so that the network's slack is a chosen γ. Attacks are found by checking every set of services and, for each, building a coalition greedily; the coalition found costs at least as much as the cheapest one, so every attack the script reports is a real profitable attack, though it may miss some cheaper ones. Two consequences follow: the slack the script computes may overstate the true slack, and the cascade losses it reports are lower bounds on what an optimal attacker could achieve in the same graph. Both are stated where they matter.

### 4.1 The bound and one graph

In the base graph (seed 17), the largest operator holds 32.85 per cent of stake, and each service is secured by 8 to 13 operators. Removing that operator:

| Slack γ | Total loss (% of stake) | Multiple of shock | Rounds | Bound (1 + 1/γ)ψ |
|---|---|---|---|---|
| 1.00 | 32.85 | 1.00 | 0 | 65.7 |
| 0.50 | 59.68 | 1.82 | 1 | 98.6 |
| 0.25 | 70.32 | 2.14 | 1 | 164.3 |
| 0.10 | 70.32 | 2.14 | 1 | 361.4 |
| 0.00 | 70.32 | 2.14 | 1 | unbounded |

**Proposition 1 (the cascade bound, from [1]).** If every attack would cost at least (1 + γ) times its profit, a shock of ψ leads to a total loss below (1 + 1/γ)ψ, and some network comes arbitrarily close to that.

Every loss is inside the printed bound and every cascade ends after one round of attack. (The printed bound uses the script's computed slack, which can overstate the true slack, so the comparison is approximate; see section 4.3.) The table shows the bound's character: it is a guarantee about the worst graph with a given slack, and in a particular graph the loss can stop well short of it. Here, once γ is below about 0.25, lowering it further changes nothing, because the same attack is chosen at every γ ≤ 0.25.

### 4.2 Correlated shocks: a threshold, not a multiple

The theorem's shock is any loss of a fraction ψ of stake. One kind of shock deserves separate treatment: a correlated fault that cuts every operator's stake by the same fraction, as a shared client bug, a common cloud provider's failure or a correlated slashing penalty might. For that shock the model gives an exact answer.

**Proposition 2 (threshold for proportional shocks).** If every operator loses the same fraction ψ of its stake, the cascade loss is exactly ψ while ψ < γ/(1 + γ), and an attack becomes profitable as soon as ψ > γ/(1 + γ), where γ is the network's true slack.

*Derivation.* The cheapest attack on any set of services costs the sum of some coalition's stakes, so it scales linearly with the stakes: cutting every stake by the factor (1 − ψ) cuts every attack cost by the same factor, and leaves the coalitions that qualify unchanged, since each holds the same fraction of each service's stake as before. Profits from corruption do not change. An attack on the tightest set, which cost (1 + γ) times its profit, now costs (1 + γ)(1 − ψ) times it, and becomes profitable exactly when (1 + γ)(1 − ψ) < 1, that is, ψ > γ/(1 + γ). Below that, no attack on any set is profitable, so nothing more is lost. ∎

Two things follow. The first is that the amplification multiple for such shocks is exactly 1 below the threshold and jumps above it: there is no gradual worsening. The second is that at the threshold the theorem's bound is (1 + 1/γ) · γ/(1 + γ) = 1, the whole stake. The bound is therefore silent, in the sense that it permits the loss of everything, at exactly the point where proportional shocks start to cascade. The script confirms both (output §6):

| γ | Threshold γ/(1+γ) | Loss at ψ just below | Loss at ψ just above |
|---|---|---|---|
| 0.50 | 33.3% | 30% → 30.0 | (above tested range) |
| 0.25 | 20.0% | 18% → 18.0 | 22% → 50.9 |
| 0.10 | 9.1% | 9% → 9.0 | 12% → 44.6 |
| 0.05 | 4.8% | 4% → 4.0 | 6% → 40.8 |

Once the threshold is passed, the loss jumps to between 41 and 51 per cent of all stake in this graph, regardless of γ, and reaches 56 per cent at a 30 per cent shock. What γ buys, against correlated faults, is distance to a cliff, not a gentler slope. The threshold is easy to compute from γ, and it is the number a service or a risk committee would want to know: with 10 per cent slack, a correlated 9.1 per cent loss is enough. Because the script's γ may overstate the true slack (section 4), the true threshold is at most the one computed; in the base graph the computed and observed thresholds agree to within the grid.

A small idiosyncratic shock behaves differently. Removing the median operator (2.54 per cent of stake) produced no cascade at γ = 0.5, 0.25 or 0.1, and at γ = 0.05 a loss of 37.3 per cent, 14.7 times the shock, inside the bound of 21 times. A small shock to the right operator in a thinly overcollateralised network can produce a large multiple; the theorem allows it and the graph delivers it.

### 4.3 Twenty graphs

One graph proves little. The script repeats the largest-operator shock on twenty graphs drawn with different seeds (output §7):

| γ | Graphs with a cascade | Mean multiple | Max multiple | Bound |
|---|---|---|---|---|
| 0.50 | 6 of 20 | 1.25 | 2.12 | 3.0 |
| 0.25 | 10 of 20 | 1.58 | 3.19 | 5.0 |
| 0.10 | 19 of 20 | 3.12 | 5.38 | 11.0 |

**Proposition 3 (realised cascades in stated graphs).** In these graphs, losing the largest operator produced losses inside the bound in every case, with a worst case of about half the bound at γ = 0.1 and about two thirds of it at γ = 0.25 and 0.5. The share of graphs that cascade rises steeply as slack falls.

Two biases pull in opposite directions. The script's attacker is greedy, so these losses are lower bounds on what an optimal attacker would achieve in the same graphs. But the script's slack is computed with the same greedy costs, so it can overstate the true slack, and the printed bound (1 + 1/γ) can then understate the bound that applies. The comparison with the bound is therefore approximate. The finding is not that the bound is loose. It is that the bound is attained by special graphs, and that ordinary random graphs with a dominant operator sit at a fraction of it; but that fraction, a mean of three times the shock at 10 per cent slack, is not small.

Reuse, the number of services per operator, matters less than the base graph suggested. In seed 17, reuse of 1 or 2 produced no cascade and reuse of 4 did, which looks like a threshold. Across twenty graphs at γ = 0.1, reuse 1 cascaded in 8 of 20 (mean multiple 1.13), and reuse 2, 3, 4 and 6 in 16 to 19 of 20 (means 2.1 to 3.1, maxima 5.0 to 7.4). The apparent threshold was a property of one graph. What reuse does robustly is lift the mean multiple from about 1.1 to 2 to 3: with reuse 1 every service is secured by stake that secures nothing else, so a loss can only expose the services the lost operator itself secured.

Concentration changes the multiple in the opposite direction from intuition. With the same graph shape and γ = 0.1, a flatter stake distribution (Pareto shape 3, largest operator 12.9 per cent) gave a multiple of 4.17, and a highly concentrated one (shape 0.7, largest operator 86.5 per cent) gave 1.09. The multiple is small when the shock is already most of the network, because there is little left to lose; total loss was higher, 94 per cent, in the concentrated case. Measured as a multiple, cascades look worst where the first loss is moderate; measured as total loss, concentration is worse. Removing more operators at once shows the same pattern in one graph: losing the 1, 2, 3 or 5 largest operators gave multiples of 2.14, 1.78, 1.67 and 1.54, and total losses of 70, 69, 74 and 83 per cent.

### 4.4 Unique stake against shared collateral

Unique stake changes the model. Each operator's stake is divided into slices, one per service, and each slice is slashable only by its own service. An attack on a service then risks only the attackers' slices for that service, and an attack on one service does not reduce the stake securing any other. The script models this by splitting each operator's stake evenly across its four services, setting profits by the same rule as before, and comparing the same twenty graphs (output §9):

| γ | Unique stake: graphs with loss beyond shock | Mean | Max | Shared: graphs | Mean | Max |
|---|---|---|---|---|---|---|
| 0.50 | 14 of 20 | 1.25 | 1.65 | 6 of 20 | 1.25 | 2.12 |
| 0.25 | 20 of 20 | 1.60 | 2.06 | 10 of 20 | 1.58 | 3.19 |
| 0.10 | 20 of 20 | 1.91 | 2.69 | 19 of 20 | 3.12 | 5.38 |

**Proposition 4 (unique stake trades the tail for frequency).** Under unique stake there is no propagation: every loss beyond the shock is a direct attack on a service the shock weakened, and it ends there. In these graphs that halved the worst case at γ = 0.1 and cut it by a fifth to a third at γ = 0.5 and 0.25; the mean fell only at γ = 0.1, from 3.1 to 1.9 times the shock. But weakened services were attacked in more graphs. Part of the reason is structural: under shared collateral an attacker on one service must put its whole stake at risk, while under unique stake it risks only the slice for that service. Part comes from the calibration: profits are set proportional to each service's stake and scaled so the network's slack is γ, and under unique stake nearly every service then sits close to slack γ, while under shared collateral the tightest point is a set of several services and single services keep more slack. The frequency result is therefore measured under this calibration, not derived.

The mechanism behind the second half is worth stating plainly. Shared collateral protects each service with stake that is also at stake elsewhere: to attack a weakened service, a coalition must forfeit everything it has restaked, which is a large deterrent for a small prize. Unique stake gives each service only its own slices. That is exactly what stops propagation, and exactly what makes each service thinner on its own. The trade matches what Zhang, Cho and Marmolejo-Cossío found by a different route [5], and it means that the change EigenLayer made in 2025 did not remove cascade risk so much as convert it: from rare, large and spreading to more frequent, smaller and contained. For a staker, the conversion is clearly favourable; for a service, it is not obviously so.

Two limits of this comparison should be kept in view. Slices here are equal; real operators choose them, and an operator that allocates most of its stake to one service and little to others gives those others little protection. And under both designs the restaked ether also secures Ethereum itself. Unique stake isolates services from each other, not from Ethereum's own slashing, so a correlated fault on the base chain still reaches every slice.

### 4.5 The liquidity channel

The losses restaking has actually caused came through LRTs used as collateral. A looped position deposits an LRT, borrows ether against it at a loan-to-value of l per loop, buys more LRT and repeats; leverage on the LRT's price is L = 1/(1 − l) (the looping identity of paper 12). The position's debt is a fraction l of its collateral's value at entry. If the lending market liquidates when debt exceeds a liquidation threshold LT of collateral value, the position is liquidated when the LRT's price, measured in ether, falls by more than

d* = 1 − l/LT = 1 − (1 − 1/L)/LT.

**Proposition 5 (liquidation depth for looped LRTs).** A loop with leverage L survives a fall in the LRT's ether price of at most 1 − (1 − 1/L)/LT, and no loop can exceed leverage 1/(1 − LT).

From the script (output §8):

| Leverage | d* at LT 0.93 | d* at LT 0.95 |
|---|---|---|
| 3× | 28.3% | 29.8% |
| 4× | 19.4% | 21.1% |
| 6× | 10.4% | 12.3% |
| 8× | 5.9% | 7.9% |
| 10× | 3.2% | 5.3% |

An 18 per cent fall, ezETH's on aggregate markets in April 2024, liquidates any loop above 4.2 times leverage at LT 0.93 and 4.5 times at 0.95; a hypothetical 7 per cent fall would liquidate loops above 7.4 to 8.6 times. Gearbox's report that loopers above about six times were liquidated implies that its price feed registered a smaller fall than the aggregate, about 10 to 12 per cent; each market used its own oracle, and a feed that tracked thin pools would have registered a deeper one. Nothing was slashed. The fall came from holders who wanted to exit and could not redeem, and the loss came from leverage built on a token whose price was set, in the absence of a redemption gate, by whoever was selling.

This is the channel the cascade theory does not model, and it has two features the slashing channel lacks. It is triggered by liquidity, not misbehaviour, so it can fire when every operator is honest. And its amplification is set by the leverage users choose, which can be pushed to the lending market's limit, not by the network's slack. Under any plausible slashing event, the price of every LRT exposed to it would fall at once; the loops on top would then add a liquidation wave to the slashing loss.

### 4.6 Three failures, walked through

*A correlated client bug.* Suppose a bug in widely used operator software causes 12 per cent of all restaked stake to be slashed, proportionally, across operators. In a network with 10 per cent slack the threshold is 9.1 per cent, so attacks open. In the base graph the total loss jumps to 44.6 per cent of stake. Under unique stake the slashing shrinks every slice, every service is equally thinner, and the services whose slack was smallest become attackable directly. The bound would have permitted the loss of everything.

*A redistribution key compromise.* Under redistributable slashing, an attacker who controls a service's slashing key and the redistribution recipient can slash operators who allocated to that service and take the funds [9]. This is not a cascade in the model's sense, since no stake is lost to attack profits, but it converts the slashing mechanism into a theft surface. Unique stake limits it to the slices allocated to that service.

*An LRT run.* Suppose an LRT's redemption queue lengthens because the underlying restaking protocol's withdrawal delay is long, and holders sell. The LRT falls 10 per cent against ether. Loops above about six to seven times leverage are liquidated (6.1 times at LT 0.93, 6.9 at 0.95); liquidators sell the seized LRT, which deepens the fall, and the next tier of loops follows. This is the spiral of paper 12 applied to a restaking receipt, and it can run with no slashing at all.

### 4.7 What it would take to measure γ

The model's safety margin γ depends on profits from corruption π_s, which no one publishes and which may not be well defined: what an attacker could extract from corrupting an oracle depends on every contract that reads it. A service can publish its slashable stake and its threshold; it cannot publish its π. A useful practical substitute would be for each service to publish an upper estimate of value dependent on it, from which a lower bound on γ follows, and for restaking protocols to publish the operator-by-operator condition of [1], which needs only stakes, thresholds and those estimates. Neither is standard practice.

## 5. The four lenses

### 5.1 Technical

The technical story is the move from shared collateral to unique stake. It solved the problem the theory emphasised, propagation, by removing the shared deposit that makes propagation possible, and in doing so it converted restaking from one pool securing many services into many small pools that happen to share an operator. Unique stake is close to what an operator would get by running separate deposits for each service, minus the capital efficiency that was restaking's selling point. What remains shared is the operator itself: its keys, its software, its infrastructure. Correlated operational faults are the residual cross-service risk, and section 4.2 shows how sharply they act.

### 5.2 Economic

Restaking sells security that the services did not raise themselves. Its economics depend on whether services pay enough to keep stake committed, and the fall from $22 billion to about $4 billion in sixteen months is partly a market answer: part of it reflects ether's own price fall over the period, but restaked deposits also shrank in ether terms, suggesting that for much of that stake the return did not justify the added risk once incentive programmes ended. A series in ether would separate the two. Chitra and Pai's result that incentives can be set to reach target security [2] is the right frame for the price side. On the risk side, Proposition 2 gives a reason why services should want slack well above the correlated-fault rate they fear: γ must exceed ψ/(1 − ψ) for the worst plausible proportional loss ψ, so guarding against a correlated 20 per cent loss requires γ above 25 per cent.

### 5.3 Institutional

Three institutional facts frame the risk. Slashing conditions are written by each service and, on EigenLayer, are opt-in for operators and stakers; who decides what counts as a slashable fault is a governance question, and redistribution makes it a question about who receives the funds as well [9], [10]. Lending markets decide which LRTs to accept as collateral and at what thresholds, which sets the liquidation depth of Proposition 5. And Ethereum's own social layer has long been wary of being drawn into restaked services' disputes [17]. A slashing event large enough to threaten Ethereum validators' balances would test that boundary.

### 5.4 Human and ecological

Restaking asks operators to run more software and monitor more conditions, which Buterin's 2023 post named as a cost in human effort [17], and it asks stakers to understand allocations that change after they delegate, which EigenLayer's documentation now places on them explicitly [10]. In energy terms restaking adds little: the services it secures are ordinary computation on operators' existing machines, so its footprint is that of the services rather than of the security (paper 25).

## 6. Synthesis

The cascade theory of restaking is correct, its bound is tight, and the stated graphs tested here sit well inside it, at a mean of about three times the shock at 10 per cent slack. Its blind spot is correlated faults, where the bound permits total loss exactly at the threshold at which loss begins, and the right number to track is γ/(1 + γ). The largest protocol has moved to an architecture, unique stake, that removes propagation and makes each service thinner, which favours stakers over services. The losses so far came from leverage on restaking receipts during a liquidity squeeze, with no slashing involved. Borrowed security has turned out to be safer from the risk the theory feared and more exposed to the risk built on top of it.

## 7. The strongest case against

*The model's profits are unknowable, so its conclusions are empty.* γ depends on π_s, which no one can measure, so neither the bound nor the threshold can be applied to a live network. Reply: the conclusions here are structural (a threshold, not a multiple; propagation removed by unique stake; liquidation depth from leverage) and hold for any π; what cannot be done is to put numbers on a specific network, and section 4.7 says what would.

*Slashing is barely used, so cascade analysis is premature.* With slashing opt-in and no major event reported, the slashing channel may never matter. Reply: that is consistent with this paper's emphasis on the liquidity channel. But opt-in slashing grows, and the analysis is cheapest before the first event, not after.

*Incentive-aware models remove the cascades.* Chitra and Pai show that with strategic operators and submodular attackers, large cascades can be avoided [2]; Bar-Zur and Eyal show elastic designs can be more robust [3]. Reply: both are design results, showing what a well-set system can achieve, and both are compatible with the stress tests here, which describe what a stated graph does without such design.

*Random graphs are not real networks.* Real operator-service graphs have structure: a few large operators on many services, and services with very different stake. Reply: correct, and section 9 says why the real graph is not used. The results that do not depend on the graph's shape, Propositions 2, 4's mechanism and 5, are the ones the synthesis rests on.

*The greedy attacker understates cascades.* Reply: yes, and the paper states that its losses are lower bounds for the graph. Against that, the script's slack can overstate the true slack, which makes the printed bound too low. The two biases pull in opposite directions, so the distance below the bound is approximate, which is why the paper does not call the bound loose.

## 8. What would change the conclusion

- A slashing event that propagates across services under unique stake, contrary to Proposition 4's mechanism, for example through governance actions rather than slashing.
- Evidence that real operator-service graphs sit close to the bound, from a published operator-by-operator check of the condition in [1].
- A liquidity event on an LRT in which redemption was available and fast but the price fell anyway, which would weaken the claim that the gate sets the price.
- A large correlated fault that did not open attacks despite exceeding a service's estimated γ/(1 + γ), which would suggest profits from corruption are smaller than assumed.

## 9. What is declined

- **The live restaking graph.** The environment's proxy blocks the Ethereum RPC endpoints and indexers needed to read EigenLayer and Symbiotic allocations, so the investigation uses stated random graphs, and the scripts take a graph as input. Applying `restake.py` to the live graph, with allocations read from the protocols' contracts and profits from published estimates of dependent value, is the procedure this paper provides.
- **A calibrated π_s.** No estimate of profit from corruption is defensible for any live service, for the reasons in section 4.7.
- **Bitcoin staking.** Babylon's design, which lets bitcoin be staked to secure other chains through time-locked scripts and extractable one-time signatures, raises different questions and is left to the bridges paper (paper 18).
- **Optimal attacks.** Exact minimum-cost coalitions are a covering problem; the script's greedy search is enough for the paper's claims, which are lower bounds or structural.

## Related papers in this series

Paper 2 (Agreement and Its Price) for slashing as the cost of misbehaviour; paper 3 (Who Pays for Security) for the security budget; paper 6 (Stablecoins After the Rules) for the gate that sets a claim's price; paper 12 (Contagion in Composable Finance) for the looping identity and liquidation spirals; paper 13 (The Problem of Outside Truth) for oracles, the commonest restaked service; paper 18 (Crossing Between Chains) for bridges and Bitcoin staking.

## Appendix A. Computation

`code/17-restaking/restake.py`, run with Python 3 and NumPy; output in `output.txt`, about two minutes on one core.

- **Graphs**: `make_graph(V=24, S=10, reuse=4, alpha=0.5, seed)`; stake Pareto(1.5) + 1, normalised to 100.
- **Attack search**: every non-empty set of live services; greedy coalition per set, choosing the operator with the most uncovered requirement per unit of stake. Reports the most profitable attack found; repeats until none.
- **Slack**: `overcollateralization` returns the minimum over sets of greedy cost/profit − 1; `pis_for_gamma` sets profits proportional to α times each service's stake and scales them to the target.
- **Sections of output**: §1 γ sweep; §2 reuse (one graph); §3 shock size; §4 concentration; §5 published figures; §6 proportional shocks and the median operator; §7 twenty graphs by γ and by reuse; §8 liquidation depth; §9 unique stake against shared collateral.
- **Unique stake**: `unique_cascade` splits each operator's stake evenly across its services; each service is attacked independently at the cost of the cheapest coalition of slices holding α of it.

## Claim status summary

| Claim | Status |
|---|---|
| Cascade bound R_ψ < (1 + 1/γ)ψ; tight; γ = 0 allows total loss | established [1] |
| Incentive-aware attackers can avoid large cascades | established in its model [2] |
| Elastic restaking more robust | established in its model [3] |
| Shared collateral risk grows roughly quadratically under correlated slashing | established in synthetic models [5] |
| Proposition 2: proportional shocks cascade iff ψ > γ/(1 + γ); bound equals 1 at the threshold | derived |
| Proposition 3: realised multiples in twenty random graphs (mean 3.1, max 5.4 at γ = 0.1) | measured in simulation (lower bounds for each graph) |
| Reuse threshold in one graph not robust; reuse lifts mean multiple | measured in simulation |
| Proposition 4: unique stake removes propagation; worst case cut by a fifth to a half; direct attacks more frequent | derived (no propagation); measured in simulation under a fixed-slack calibration (sizes, frequency) |
| Proposition 5: d* = 1 − (1 − 1/L)/LT; an 18% fall liquidates loops above ~4.2–4.5× where the oracle tracks the aggregate price | derived; applied to reported figures |
| EigenLayer slashing live 17 April 2025 with unique stake | established [7], [8] |
| Redistributable slashing live; adds theft and collusion risks | established (protocol documentation) [9], [10] |
| EigenCloud TVL $4.18bn (2 Dec 2026), peak $22.06bn (14 Aug 2025) | measured [11] |
| No major slashing event as of mid-2026 | reported [12]; one unsourced, unconfirmed report since |
| ezETH fell 18.3% (aggregate), $688 on Uniswap; loops above ~6× liquidated (as reported); >$60m liquidations | reported [14], [15], [16] |
| Restaking's realised losses have come through liquidity, not slashing | judgement |

## References

[1] Durvasula, N. and Roughgarden, T. (2024). Robust Restaking Networks. arXiv:2407.21785; *16th Innovations in Theoretical Computer Science Conference (ITCS 2025)*, LIPIcs. https://arxiv.org/abs/2407.21785

[2] Chitra, T. and Pai, M. (2024). How much should you pay for restaking security? arXiv:2408.00928. https://arxiv.org/abs/2408.00928

[3] Bar-Zur, R. and Eyal, I. (2025). Elastic Restaking Networks. arXiv:2503.00170 (v3, 16 April 2025). https://arxiv.org/abs/2503.00170

[4] Chitra, T., Penna, P. and Schneider, M. (2025). On Sybil-proofness in Restaking Networks. arXiv:2509.18338. https://arxiv.org/abs/2509.18338

[5] Zhang, Z., Cho, J. and Marmolejo-Cossío, F. (2026). Collateral Architecture and Correlated Slashing in Liquid Restaking. arXiv:2611.31700. https://arxiv.org/abs/2611.31700

[6] EigenLayer Team (2023). EigenLayer: The Restaking Collective. Whitepaper. https://docs.eigenlayer.xyz/assets/files/EigenLayer_WhitePaper-88c47923ca0319870c611decd6e562ad.pdf

[7] The Defiant (2025). EigenLayer Activates Mainnet Slashing on April 17, Implementing ELIPs 002–004 and Achieving Feature-Complete Status. 17 April 2025. https://thedefiant.io/news/blockchains/eigenlayer-activates-mainnet-slashing-on-april-17-implementing-elips-002-004-ecb683e0

[8] Eigen Labs (2025). Slashing Goes Live on Mainnet. Blog post, 17 April 2025. https://www.eigenlabs.org/blog/slashing-goes-live/

[9] EigenCloud (2026). Redistribution. EigenLayer documentation, retrieved 8 December 2026. https://docs.eigencloud.xyz/eigenlayer/concepts/slashing/redistribution

[10] EigenCloud (2026). Unique Stake; Slashable Stake Risks. EigenLayer documentation, retrieved 8 December 2026. https://docs.eigencloud.xyz/eigenlayer/concepts/slashing/unique-stake ; https://docs.eigencloud.xyz/eigenlayer/concepts/slashing/slashable-stake-risks

[11] DefiLlama (2026). EigenCloud: Total Value Locked. Retrieved 8 December 2026. https://defillama.com/protocol/eigencloud

[12] Spark (2026). Restaking Protocols Compared: EigenLayer, Symbiotic, Karak, Babylon. Figures "as of mid-2026". https://www.spark.money/tools/restaking-protocol-comparison

[13] Symbiotic (2026). Vault: Delegator. Documentation, retrieved 8 December 2026. https://docs.symbiotic.fi/modules/vault/delegator

[14] The Block (2024). Renzo's ezETH depegs 18.3% following REZ tokenomics announcement on Binance. 24 April 2024. https://www.theblock.co/post/290709/renzos-ezeth-depegs-18-3-following-rez-tokenomics-announcement-on-binance

[15] Blockworks (2024). What was behind the run on Renzo's liquid restaked ETH? April 2024. https://blockworks.co/news/renzo-liquid-staked-eth

[16] AMBCrypto (2024). Renzo Protocol rethinks strategy after $60M in liquidations. 25 April 2024. https://ambcrypto.com/renzo-protocol-rethinks-strategy-after-60m-in-liquidations/

[17] The Block (2023). Vitalik Buterin urges caution when it comes to re-staking on Ethereum. 22 May 2023 (reporting Buterin, "Don't overload Ethereum's consensus", 21 May 2023). https://www.theblock.co/post/231676/vitalik-buterin-urges-caution-when-it-comes-to-re-staking-on-ethereum

---

*v0.2 draft, 8 December 2026. Changes from v0.1 after a cold read and reference audit: Proposition 4's worst-case reduction restated per γ (a fifth to a half, not "roughly half at every γ"), and its higher attack frequency attributed partly to the fixed-slack calibration and labelled measured rather than derived; the ezETH inference restated (an 18% fall liquidates loops above 4.2–4.5× where the oracle tracks the aggregate price; Gearbox's ~6× implies a smaller fall on its feed), the 7% case marked hypothetical, and the Gearbox remark attributed to Blockworks' report; both biases of the greedy search (understated losses, overstated slack) stated; the conditions of the tightness and round-count results added; staker and service risks of redistribution separated; Symbiotic's June 2024 deposits noted; one unsourced July 2026 slashing report mentioned; the dollar fall in restaked value qualified for ether's own price; the script's TVL figure aligned with the paper's.*
