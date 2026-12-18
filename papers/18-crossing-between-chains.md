---
title: "Crossing Between Chains"
subtitle: "Bridges and interoperability: what a bridge has to trust, where the losses came from, and what the newer designs change"
series: "Second Anthology, Part IV: Scale, Security and Durability"
paper: 18
version: "v0.2"
date: 2026-12-09
status: "draft"
license: "CC BY 4.0"
---

# Crossing Between Chains

*Second Anthology, Paper 18 · v0.2 · 9 December 2026*

## Abstract

A blockchain can verify only its own history. To move value or messages between chains, something must tell the destination chain what happened on the source chain, and whatever does so is trusted. Bridges have been the largest single source of losses in the industry. This paper asks what each kind of bridge has to trust, where the losses actually came from, and what the newer designs change. It reaches four results. First, sorting twelve major bridge losses from 2021 to 2026, about $3.0 billion gross and $1.7 billion net of returns and recoveries, by trust model and by the layer that failed shows that bridges verified by an external committee account for about two-thirds of net losses. This agrees with an independent 2024 survey's 65.8 per cent. But within that group the failures split between compromised keys and bugs in the code that checks signatures. Across all designs, cases in which a single party could authorise a withdrawal — through keys, or through one verifier's view of the source chain — account for about 67 per cent of net losses, and code bugs for about 33 per cent. Second, nominal thresholds mislead. Ronin required five of nine signatures, but one firm controlled five, so its effective threshold was one. In April 2026 Kelp's rsETH bridge relied on a single verifier, LayerZero Labs' own, which was fed forged data by two poisoned servers and released about $292 million. A simple model shows why. Breach risk is a common-mode term plus a binomial tail over *independent* custodians, so once custody is correlated or infrastructure is shared, raising the nominal threshold buys almost nothing. Third, the design of a bridge decides what is at risk. A lock-and-mint bridge exposes its whole vault. An intent-based bridge exposes only the value in flight, which by Little's law is flow times settlement time: about $2 million for Across at a two-hour settlement, against $292 million drained from one adapter in one message. Fourth, a bridge's security is the minimum over every layer it composes — source chain, verification, destination chain, issuer and upgrade keys — never more. Light-client and zero-knowledge bridges raise the verification layer to the source chain's own security, but they add verification code, which has failed. Interoperability that does not add trust is possible for messages between rollups that share a base layer, and for value moved by intents with small exposure. For everything else, the question is not whether a bridge is trusted but whom, and how independently.

## Plain-language summary

Blockchains cannot see each other. If you want to move a token from one chain to another, a "bridge" usually locks your token on the first chain and creates a stand-in on the second. Something has to tell the second chain that the lock really happened. Sometimes that is a small group of signers, sometimes a piece of code that checks the first chain's own records, and sometimes a company. Bridges have lost billions of dollars to hackers. This paper sorts the biggest losses and finds two main causes: stolen or misused signing keys, and bugs in the code that checks messages. It shows that "five of nine signers must agree" means little if one company holds five keys, and that adding signers helps only if they are truly independent and do not all rely on the same systems. Newer designs, where a professional trader fronts you the money on the other chain and is repaid later, put far less money at risk at any moment. The most secure options are those that let one chain check another's records directly, but even these depend on code that has to be right.

---

## 1. The question

A blockchain is a machine for agreeing on its own history (paper 1). It cannot, by itself, know anything about another chain's history: that a deposit was made, that a message was sent, that a token was burned. Paper 13 called this the problem of outside truth and studied it for prices and real-world events. A bridge is the same problem with a special feature: the outside truth is itself the state of a blockchain, which in principle can be verified rather than reported.

Buterin's 2016 report on chain interoperability classified the ways of crossing into three families: notary schemes, in which a trusted party or committee attests to events; relays, in which one chain verifies another's block headers and proofs; and hash-locking, in which two parties swap assets atomically with conditional payments [1]. A decade later the families are the same, with one addition: liquidity networks and intents, in which a third party fronts the funds on the destination and is reimbursed later.

The question is what each design has to trust and what that has cost. In August 2022 Chainalysis estimated that about $2 billion had been stolen from bridges in that year alone, about 69 per cent of all funds stolen to that date in 2022 [7]. In April 2026 a single bridge drain took about $292 million [17]. Three questions are central here. *What must a participant trust?* For a bridge, the answer is everything between the two chains. *What fails, and how?* Bridges have failed loudly and often, which makes them the best-documented failure surface in the field. *What is the unit of composition?* A bridged asset is a composite of two chains and a mechanism between them, and its properties are those of the composite.

The first anthology studied composition directly. *Gluing the Gates* modelled nested mechanisms as layers that must agree, and found that, absent a property that glues them, "a holarchy's security is the minimum over its levels rather than the product" [31]. A bridge is the simplest holarchy: two chains and a gate between them. This paper does not rely on that result, but its §4.5 arrives at the same rule from the incident record.

## 2. Background

### 2.1 What a bridge does

Most bridges follow one of three patterns.

- **Lock and mint.** Tokens are locked in a vault contract on the source chain, and a representation ("wrapped" token) is minted on the destination. Redeeming burns the representation and unlocks the original. The vault holds the whole stock of bridged value.
- **Burn and mint.** The token's issuer burns it on one chain and mints it on another; nothing is locked. Circle's cross-chain transfer protocol works this way for USDC [32]. The trust is in the issuer, who is already trusted for the token's value.
- **Liquidity and intents.** A user states what they want ("100 USDC on chain B for 100.1 USDC on chain A"); a solver or filler delivers on chain B from its own inventory, and is repaid on chain A once the fill is verified. The user is exposed for seconds; the solver carries the settlement risk.

In every pattern something must convince one chain that an event happened on another. That is the *verification* layer.

### 2.2 Who verifies

Following the surveys [2][3][4], verification falls into four kinds.

- **External verification.** A committee, multisig, MPC group or oracle network signs attestations. The destination checks signatures, not the source chain. Security is that of the committee: how many members, how independent, how well they keep their keys. Ronin, Harmony Horizon, Multichain, Wormhole's guardians and most "message protocols" are of this kind, as are LayerZero applications, which choose their own set of verifiers ("DVNs") and threshold.
- **Native (light-client) verification.** The destination chain runs a light client of the source chain: it checks block headers against the source's consensus rules and checks inclusion proofs for the events. IBC, the Cosmos inter-blockchain protocol, works this way [33]. Security is that of the source chain's consensus, plus the correctness of the verification code. A zero-knowledge light client proves the same checks succinctly, so that a chain with expensive computation can afford them [34] (paper 16).
- **Optimistic verification.** A message is accepted unless someone proves it false within a challenge window. Security needs one honest watcher able to get a challenge included in time; the cost is the delay.
- **Local verification.** The parties themselves verify, as in hash-time-locked atomic swaps [29]. No third party is trusted, but the mechanism suits only bilateral exchanges, and it imposes a waiting time and an option-like advantage on whichever party moves second.

### 2.3 Rollup bridges

A rollup's canonical bridge to its base layer is a special case. The base layer verifies the rollup's state by a validity proof or a fraud-proof game, so the bridge inherits the base layer's security, except for whoever can upgrade the bridge contract (paper 15). Paper 15 found that upgrade keys are the binding constraint for all six largest rollups. Moving between two rollups on the same base layer can in principle be done without new trust, by routing through the base layer, but slowly. Faster cross-rollup designs add a liquidity provider or a shared sequencer.

## 3. State of the art

### 3.1 The incident record

Four surveys catalogue bridge attacks. Lee, Murashkin, Derka and Gorzny (2022) classified exploits by the bridge role that failed: custodian, debt issuer, communicator and token interface [5]. Belenkov and co-authors extended this to 2023 [6]. Zhang and co-authors catalogued 31 attacks from July 2021 to July 2023 and grouped them as permission, logic, event and front-end issues; permission issues, including leaked keys and invalid signatures, dominated [4]. Augusto and co-authors counted over $3.1 billion lost to bridge hacks from May 2021 to June 2023 and found that 65.8 per cent of stolen funds came from projects secured by permissioned intermediary networks with unsecured key operations [3].

The major incidents used in this paper, each from a primary report or a reputable secondary source, are these.

- **Poly Network (August 2021, about $611 million).** A crafted cross-chain call replaced the keepers that authorised withdrawals. The attacker returned all the funds [10].
- **Wormhole (February 2022, about $326 million).** A flaw in signature verification on Solana let the attacker mint about 120,000 wrapped ether without guardian approval [5]. The bridge's backer replenished the funds, and a year later recovered about $140 million from the attacker under an English court order [41].
- **Ronin (March 2022, about $624 million).** Withdrawals needed five of nine validator signatures. Sky Mavis ran four validators and could still sign for the Axie DAO under an arrangement that had expired but whose permission was never revoked. Compromising one firm yielded five signatures. The theft went unnoticed for six days [8]. US authorities recovered about $30 million [9].
- **Harmony Horizon (June 2022, about $100 million).** Two of five multisig keys compromised [6].
- **Nomad (August 2022, about $190 million).** An upgrade made the zero root valid, so any message could be proven; hundreds of addresses copied the first exploit. About $22.4 million had been returned within days [13], and Nomad reported a recovered pool of about $38.8 million by November 2022 [11].
- **BNB Chain Token Hub (October 2022, about $560 million).** A bug in proof verification let the attacker forge messages and obtain two million BNB. Validators halted the chain; about $127 million left it, and the rest stayed where it could be frozen [12]. The same class of bug in the Cosmos SDK's proof library prompted the "Dragonberry" advisory [23].
- **Multichain (July 2023, about $126 million).** The MPC nodes ran on the chief executive's personal cloud server; after his detention, his family moved user funds [14].
- **Orbit (December 2023, about $81.5 million).** Multisig keys of a bridge run by a single operator were compromised [15][16]; the operator later alleged that a departing security officer had weakened its firewall beforehand [37].
- **Kelp rsETH on LayerZero (April 2026, about $292 million).** Discussed in §3.2.
- **Hyperbridge (April 2026, about $2.5 million realised) and Verus (May 2026, about $11.6 million).** Respectively, a forged cross-chain message was accepted [21], and a transfer whose payout was not checked against its input was signed by the bridge's notaries and drained reserves [38]. The Verus exploiter returned 4,052 ETH, about $8.5 million, keeping about $2.8 million as a bounty [30]; a second attack through the same flaw took about $7.5 million in July 2026 [39].

Apart from Orbit, this paper found no bridge loss in 2024 or 2025 above about $12 million. Ronin lost about $12 million in August 2024 to an upgrade bug, and white hats returned the funds [40]. Shibarium lost about $2.4 million in September 2025: an attacker who held most of its validators' signing keys used flash-loaned stake to sign a fraudulent checkpoint [36]. PeckShield counted about $328.6 million lost in eight cross-chain bridge incidents from February to mid-May 2026 [22].

### 3.2 The Kelp drain

The Kelp incident shows a failure the earlier taxonomies did not name. Kelp's rsETH, a liquid restaking token (paper 17), moved between chains through LayerZero. Each LayerZero application chooses which verifier networks (DVNs) must attest to a message, and how many. On 18 April 2026 rsETH's configuration was one of one: LayerZero Labs' own DVN was the only verifier [17]. The attacker obtained the list of RPC nodes the DVN used to read the source chain, compromised two of them, and replaced their software with versions that showed the DVN a forged transaction while answering everyone else truthfully. The attacker then flooded the uncompromised nodes so that the DVN failed over to the poisoned ones. The DVN, whose keys and code were never compromised, attested to a transaction that had not happened, and the bridge released about 116,500 rsETH. LayerZero attributed the attack provisionally to North Korea's Lazarus Group [17].

Kelp paused its contracts 46 minutes later, blocking follow-up attempts [19]. The stolen rsETH had been used as collateral on Aave, which faced an estimated $124 to $230 million of bad debt. Arbitrum's Security Council froze about 30,766 ether, about $71 million, linked to the theft on 20 April [35]; the Arbitrum DAO later voted to release it to a recovery effort, which raised over $300 million [18]. Who chose the one-of-one setting became the dispute. Kelp said it reflected LayerZero's documented default; LayerZero said it had recommended diversity [19]. LayerZero's incident report said rsETH had earlier run a two-of-two configuration and moved to one-of-one before the attack [20]. LayerZero later apologised, saying it had "made a mistake by allowing our DVN to act as a 1/1 DVN for high-value transactions", and moved its defaults to at least five verifiers where possible, with a floor of three [18][20]. A Dune analysis cited by Kelp found that about 47 per cent of roughly 2,665 active LayerZero applications used the same single-verifier setting at the time [18].

The lesson is that a verifier is only as good as its view of the source chain. Earlier failures attacked the verifier's keys or its code. This one attacked its eyes.

### 3.3 The newer designs

Three developments since 2024 change the landscape.

**Intents.** Intent-based bridges, in which solvers front funds, have grown quickly. Across, deBridge and Mayan Swift together moved about $9.24 billion in 3.5 million intents from June to November 2025 [26]. Solver concentration varies: deBridge's top solver handled 94 per cent of fills, while Across had 60 solvers and its top solver handled about a quarter (24 per cent). Intent solvers now routinely win orders of $50,000 or more, which were once thought too large for them [27]. A 2026 study showed that an attacker can exhaust solvers' liquidity and suppress service, at a cost that an optimised strategy cuts by up to 90.5 per cent [26]. Ethereum's ERC-7683 standardises the format of cross-chain intents [28], and the Open Intents Framework provides shared contracts and a reference solver [24].

**Native interoperability for rollups.** The Ethereum Foundation's Ethereum Interop Layer, proposed in November 2025, lets a wallet initiate and settle cross-rollup actions directly, built on account abstraction, with liquidity providers who never see users' transactions [25]. A fast confirmation rule targeting strong confirmations in 15 to 30 seconds, against 13 to 19 minutes for full finality, is meant to cut the settlement time that cross-rollup designs depend on [24].

**Proof-based bridges.** Zero-knowledge light clients verify a source chain's consensus in a succinct proof [34]. Paper 16 found that proving costs have fallen to cents per Ethereum block. The remaining risk is the correctness of the proving system, the circuit and the light-client logic.

### 3.4 The gap

The surveys classify failures by mechanism, and the industry classifies bridges by trust model. What is missing is the cross-tabulation, net of returns: which trust models lost money, through which layer, and how much stayed lost. Also missing is a model that explains why nominal thresholds have protected so little, and a comparison of designs by what they put at risk rather than by what they trust.

## 4. Investigation

### 4.1 Method

The proxy that serves this project blocks block explorers and incident databases' interfaces, so the investigation uses published incident reports and a numpy script (`code/18-bridges/bridges.py`, Appendix A). Each incident is coded by trust model (external committee, application-configured verifier set, light client, optimistic, or application logic) and by failure layer (keys or operators; the verifier's view of the source chain; verification code; initialisation or upgrade; deposit or event logic). Amounts are in US dollars at the time of the incident, gross and net of funds returned, frozen or recovered. Funds made good by a backer or a recovery fund are *not* counted as recovered in the base case, since someone bore the loss; a sensitivity treats Wormhole's replenishment as recovery.

### 4.2 Where the losses came from

**Table 1. Twelve major bridge losses, by trust model and failure layer (US$ million).**

| Incident | Date | Gross | Net | Trust model | Failure layer |
|---|---|---|---|---|---|
| Poly Network | Aug 2021 | 611 | 0 | External | Verification code |
| Qubit | Jan 2022 | 80 | 80 | App logic | Deposit logic |
| Wormhole | Feb 2022 | 326 | 186 | External | Verification code |
| Ronin | Mar 2022 | 624 | 594 | External | Keys |
| Harmony Horizon | Jun 2022 | 100 | 100 | External | Keys |
| Nomad | Aug 2022 | 190 | 151 | Optimistic | Initialisation |
| BNB Token Hub | Oct 2022 | 560 | 127 | Light client | Verification code |
| Multichain | Jul 2023 | 126 | 126 | External | Keys (operator) |
| Orbit | Dec 2023 | 81.5 | 81.5 | External | Keys |
| Hyperbridge | Apr 2026 | 2.5 | 2.5 | Light client | Verification code |
| Kelp rsETH (LayerZero) | Apr 2026 | 292 | 221 | Configured verifier (1-of-1) | Source observation |
| Verus | May 2026 | 11.6 | 3.1 | External (notaries) | Payout logic |
| **Total** | | **3,005** | **1,672** | | |

**Table 2. Shares by trust model and by failure layer.**

| Trust model | Gross share | Net share | | Failure layer | Gross share | Net share |
|---|---|---|---|---|---|---|
| External committee | 63% | 68% | | Keys or operators | 31% | 50% |
| Configured verifier | 10% | 12% | | Source observation | 10% | 12% |
| Light client | 19% | 7% | | Verification code | 50% | 25% |
| Optimistic | 6% | 8% | | Initialisation | 6% | 8% |
| Application logic | 3% | 4% | | Deposit or payout logic | 3% | 5% |

**Observation 1.** External committees account for about two-thirds of net losses, in line with Augusto et al.'s 65.8 per cent from a different sample [3]. But "external committee" is not one failure. Of the committees' $1.1 billion net, about $900 million was lost through keys and about $190 million through code that checked signatures (Wormhole, net of the $140 million recovered). Grouping instead by whether a single party could authorise a withdrawal — through keys it controlled, as at Ronin and Multichain, or through its sole view of the source chain, as at Kelp — gives about 67 per cent of net losses. Code bugs give about 33 per cent. If Wormhole's replenishment is counted as recovery, the single-party share rises to about 76 per cent.

**Observation 2.** Gross and net differ most for light-client bridges. The BNB Token Hub loss was the third-largest gross, but about three-quarters of it never left the chain, because the chain's validators halted it [12]. The design that removes trusted parties from verification was saved by the ability of a small validator set to stop the chain. A light-client bridge to a chain whose validators cannot coordinate a halt would not have that backstop.

**Observation 3.** No major loss in the sample came from a failure of a source chain's consensus, or from an honest-majority committee being outvoted by independent attackers. Every key-layer loss involved custody that was concentrated (Ronin, Multichain, and Orbit, a bridge run by one operator) or a small threshold (Harmony's two of five), or both. The nearest case to a validator-set takeover is Shibarium's small 2025 loss, in which the attacker held most validators' keys [36]: a key compromise, not independent validators outvoted.

The sample is twelve incidents, chosen for size and documentation, and it is dominated by three: Ronin, Poly and BNB. Shares move by several points if one of them is recoded. Poly Network, coded here as verification code, could be coded as access control; that moves nothing in net terms, since all its funds were returned.

### 4.3 Why thresholds protected so little

**Proposition 1 (effective threshold).** Let a bridge require k of n signatures, held by n_eff ≤ n independent custodians, of whom k_eff must be compromised to obtain k signatures. Let each independent custodian be compromised in a year with probability q, and let s be the probability of a common-mode failure that defeats all of them at once (a shared RPC provider, signing software, client bug or operator). Then the annual breach probability is

P = s + (1 − s) · Σ_{j ≥ k_eff} C(n_eff, j) q^j (1 − q)^{n_eff − j}.

Raising the nominal k or n lowers P only through k_eff and n_eff, and never below s.

*Derivation.* Signatures held by one custodian fall together, so the event "k signatures obtained" is the event "k_eff custodians compromised". Independent compromises give the binomial tail; a common-mode event bypasses it. ∎

**Table 3. Annual breach probability at q = 0.05.**

| Configuration | s = 0 | s = 0.005 | s = 0.02 |
|---|---|---|---|
| 1 of 1 (Kelp's DVN; Multichain's operator) | 5.0% | 5.5% | 6.9% |
| 2 of 5 (Harmony) | 2.3% | 2.8% | 4.2% |
| 5 of 9, independent | 0.003% | 0.50% | 2.0% |
| 5 of 9, one firm holds 5 (Ronin's effective) | 5.0% | 5.5% | 6.9% |
| 7 of 10, independent | ~10⁻⁷ | 0.50% | 2.0% |
| 13 of 19, independent (Wormhole's guardians) | ~10⁻¹³ | 0.50% | 2.0% |

The table makes two points. First, Ronin's nine validators gave it the protection of one, because the effective threshold was one firm. Second, once a common-mode term exists, every configuration above a modest threshold converges on s: a 13-of-19 committee and a 7-of-10 committee are equally safe, and exactly as safe as their shared infrastructure. On a $1 billion vault, s = 0.02 means $20 million of expected annual loss for any threshold above a few independent custodians.

q and s are illustrative. The point does not depend on their values: the binomial tail falls geometrically with independent custodians, while s does not fall at all, so beyond a few independent custodians s dominates. Kelp is the limiting case. A one-of-one DVN has k_eff = 1, and its RPC nodes were a common-mode term that even a multi-DVN set would have shared if all its members read the source chain through the same providers. LayerZero's post-incident changes — at least five verifiers by default where possible and never fewer than three, a second client implementation in a different language, and quorum controls on RPC sources [18] — address k_eff, client diversity and observation diversity in turn: each is a lever in Proposition 1.

The first anthology's *Independent and Expensive* [31] reached the general form of this point: in its model, independence and expense are claims on one budget, and richness partitions the budget rather than multiplying it. A committee's extra members add security only to the extent that each is separately paid for.

### 4.4 What a design puts at risk

**Proposition 2 (stock against flow).** A lock-and-mint bridge exposes, at any moment, the value V held in its vault. An intent-based bridge with flow λ (value per unit time) and settlement time τ (the time from a solver's fill to its repayment) exposes, on average, λτ, the value in flight. The ratio of exposures is V/(λτ).

*Derivation.* Little's law: the average quantity in a queue equals arrival rate times time in the queue. The value awaiting settlement is the queue. In a lock-and-mint design, the whole vault backs every representation, so a forged release can take all of it. ∎

**Table 4. Value in flight on three intent bridges, 1 June to 1 November 2025 ($ million).**

| Protocol | Flow ($m/day) | τ = 30 min | τ = 2 h | τ = 24 h |
|---|---|---|---|---|
| Across | 23.6 | 0.5 | 2.0 | 23.6 |
| deBridge | 31.2 | 0.7 | 2.6 | 31.2 |
| Mayan Swift | 5.6 | 0.1 | 0.5 | 5.6 |

Flows are total volumes from Augusto et al. [26] divided by the 153 days of their dataset. At a two-hour settlement, Across's value in flight is about $2 million, about 150 times smaller than the $292 million drained from Kelp's adapter in one forged message.

The proposition does not say intents are safe. It says they move the risk. A forged settlement message can still cheat solvers, and the solver's inventory is exposed to whatever verifies its repayment. Concentrated solver markets add a liveness risk: if deBridge's top solver, which handled 94 per cent of fills, withdrew, service would degrade [26]. And intents do not create new assets on the destination chain. They exchange existing ones, so they cannot replace lock-and-mint bridges for tokens with no native presence on the destination. What they do is cap the honeypot: an attacker who breaks an intent bridge's verification can take value in flight and solver inventory, not a vault built up over years.

### 4.5 Composition is a minimum

**Proposition 3 (the weakest layer).** A bridged representation of an asset is redeemable only if the source chain does not revert the lock, the verification layer does not accept a forged message, the destination chain enforces the representation's contract, and no party with upgrade or administrative rights over the bridge, the token or the verifier set misuses them. The probability that the representation is sound is therefore at most the smallest of the per-layer soundness probabilities, and at least their product if failures are independent or positively correlated.

*Derivation.* The representation is sound only if every layer holds; the probability of an intersection is bounded above by the probability of each of its events and below by the product under independence. ∎

The upper bound is the useful one. It explains why a light-client bridge between two strong chains can be no stronger than its verification code (BNB Token Hub, Hyperbridge), why a rollup bridge is no stronger than its upgrade keys (paper 15), and why a strong committee is no stronger than its view of the source chain (Kelp). It also explains the reach of a bridge failure: the bad rsETH became collateral on Aave, so the weakest layer of a bridge became a layer of a lending market (paper 12). In the first anthology's terms, the bridge is a holarchy without gluing, and its security is the minimum over its levels.

### 4.6 What a challenge window costs

An optimistic bridge trades delay for trust. The cost of delay w to someone holding value at opportunity cost r is about r·w of the value. At 4 to 10 per cent a year, a seven-day window costs about 8 to 19 basis points; a 12-hour window under 1.5. Liquidity providers who front funds and wait out the window charge roughly this, which is why fast withdrawals from optimistic rollups exist as a market. Security needs only one honest watcher who sees the fraud and can get a challenge included in time. With N independent watchers each failing with probability f, all fail with probability f^N: one in a thousand for three watchers at f = 0.1, but one in eight at f = 0.5. Nomad's loss was not a failure of the optimistic model. It was an upgrade bug that made every message valid, a failure of the initialisation layer that no watcher could challenge.

### 4.7 Findings

1. External committees account for about two-thirds of net bridge losses in the sample, consistent with a 2024 survey; single-party trust (keys or a sole verifier's view) accounts for about 67 per cent, and code bugs for about 33 per cent (Observation 1; coded from reports).
2. The largest gross light-client loss was mostly contained by halting the chain, a centralised backstop (Observation 2; reported).
3. No major loss came from source-chain consensus failure or from independent members of an honest-majority committee being outvoted (Observation 3; coded).
4. Breach risk is a common-mode term plus a tail over independent custodians; nominal thresholds above a few independent custodians buy little (Proposition 1; derived, parameters illustrative).
5. Intent bridges expose flow times settlement time instead of a vault; about $2 million for Across at two hours (Proposition 2; derived from reported volumes).
6. A bridged asset is no sounder than its weakest layer, and its weakest layer becomes a layer of anything that accepts it as collateral (Proposition 3; derived).
7. A seven-day optimistic window costs about 8 to 19 basis points of value (derived).

## 5. The four lenses

### 5.1 Technical

The technical lens shows three verification layers, each with its own way of failing. Committees fail through keys and through operators. Light clients fail through the code that parses headers and proofs: the BNB and Cosmos proof bugs were in libraries that checked Merkle proofs [12][23]. Verifiers fail through what they read: Kelp's DVN signed what its RPC nodes told it [17]. Each layer has a known engineering response. Committees need custody that is actually distributed: hardware security, separate organisations, and thresholds set on independent custodians, not keys. Light-client code needs formal verification and differential testing against the source chain's own client. Verifiers need several independent views of the source chain, from different providers and clients, and must refuse to sign when the views disagree.

Zero-knowledge light clients are the convergence point. They let a destination chain check a source chain's consensus as cheaply as checking a signature, and paper 16 found that the cost of proving has stopped being the obstacle. They move the trust from a committee to a proof system and a circuit, which is an improvement if the proof system is sound and the circuit complete, and paper 16 found that most real failures of proof systems have been incomplete circuits.

### 5.2 Economic

The economic lens explains why committees persist despite their record. A committee is cheap to run, fast, and works for any chain, including chains with no light client. A light client must be built for each pair of chains and paid for in gas or proving. An intent bridge needs solvers with inventory on both sides, who earn margins: the 2026 study measured solver margins of 1.13 per cent on deBridge, 0.38 per cent on Mayan Swift and 0.02 per cent on Across [26]. The differences reflect competition: Across's 60 solvers compete margins away, while deBridge's concentrated market does not.

The honeypot shapes the attacker's economics. An attacker who can compromise k_eff custodians at cost C attacks if C < V, where V is the vault. Lock-and-mint designs let V grow with adoption while C stays fixed, so a bridge that is safe when small becomes a target when large. Ronin's vault had grown with Axie Infinity's popularity; Kelp's adapter held a large share of rsETH's cross-chain supply. Intent designs keep the exposure proportional to flow, which grows more slowly than stock. Burn-and-mint designs remove the vault but concentrate the trust in the issuer, which for a stablecoin is already where it was.

### 5.3 Institutional

Bridges are where the industry's most capable adversary has concentrated. LayerZero attributed the Kelp drain to North Korea's Lazarus Group [17], an analyst suggested the same group at Orbit [15], and US authorities traced and seized part of the Ronin proceeds [9]. Paper 22 discussed how law reaches on-chain activity; bridges are the case in which the attacker is a state that the law does not reach, and the defence is recovery after the fact: freezing at the destination, as Arbitrum's Security Council did [35], and pooling losses, as the DeFi United effort did [18]. Both are institutional responses, and both rely on parties with power to intervene.

The Kelp dispute raised a second institutional question: who is responsible for a configuration. LayerZero's protocol lets each application choose its verifiers; its own verifier signed for an application configured to rely on it alone; and the documented starting configuration, according to Kelp and a researcher who read the code, was single-verifier [19]. Where a protocol's defaults are what most users run — and nearly half of LayerZero's applications ran one-of-one [18] — the default is a security decision, whoever formally chooses it. LayerZero's new floor of three verifiers acknowledges this.

### 5.4 Human and ecological

For people, the human cost of bridge failures falls on those who held the wrapped asset, often without knowing that it was a claim on a vault guarded by a committee. Ronin's users were players of a game; Multichain's were users of many chains that had chosen it as their default bridge. A user who sees "ETH" on a destination chain may not know which bridge made it, and wallets seldom say. The disclosure that paper 15 recommended for rollups, naming who can upgrade what, applies with more force to bridged assets.

The ecological lens finds little: bridges consume no meaningful energy beyond the chains they connect. The relevant footprint is the attack surface, which grows with every new chain and every new bridge between them.

## 6. Synthesis

Three conclusions follow.

The first is that bridges have mostly failed where one party could authorise a withdrawal. That party could be a firm holding most keys, an operator running the MPC nodes on his own server, or a single verifier reading the source chain through poisoned servers. Nominal thresholds disguised this: what protects a bridge is the number of independent custodians, and above a few, the infrastructure they share (Proposition 1).

The second is that design decides what is at risk. A vault is a stock that grows with success, and every lock-and-mint bridge is a bet that its verification will outgrow its vault. Intents cap exposure at flow times settlement time and move the remaining risk to professional solvers (Proposition 2). Burn-and-mint designs remove the vault for issuers who are already trusted.

The third is that a bridge is a composition and inherits its weakest layer (Proposition 3). Light-client and zero-knowledge bridges remove the committee but keep the code, and the code has failed. Rollup bridges remove the committee but keep the upgrade keys. Interoperability that adds no trust is achievable between rollups on a shared base layer, and approximately through intents with small exposure. Everything else is trusted. The useful questions are whom, how independently, and with how much at stake.

## 7. The strongest case against

**"The sample is cherry-picked."** It is chosen for size and documentation, and it omits dozens of smaller incidents. Zhang et al.'s 31-incident catalogue and Augusto et al.'s 33 incidents [3][4] cover more cases and reach the same dominance of permission and key failures. The shares in Table 2 would move with a different sample; the observation that single-party trust and code dominate, and that consensus failures are absent, would not.

**"Proposition 1 is obvious."** It is, once written down. Its use is diagnostic: it says that the number to report for a bridge is k_eff over n_eff, with a statement of shared infrastructure, not k over n. Ronin's "five of nine" and Kelp's choice of one verifier show that the obvious was not being applied.

**"Intents just move the risk to solvers."** Yes, and Proposition 2 says so. The claim is that they reduce the size of the risk at any moment, from a stock to a flow, and place it on professionals who price it. Liquidity-exhaustion attacks [26] show that solvers can be harmed, but the harm is bounded by inventory, not by years of deposits.

**"Light clients are the answer, and the losses are teething problems."** Light clients are the right direction, and zero-knowledge proofs make them affordable. But their record includes the third-largest gross loss in the sample, saved by a halt, and their verification code is as complex as any. Proposition 3 says they are as strong as their code, which has to be verified like any other critical software.

**"Kelp was a configuration error, not a bridge failure."** It was both. The protocol did what it was configured to do; the configuration, which nearly half of applications shared, made one operator's view of the source chain decisive. A design in which the insecure configuration is the easy one is a design problem.

## 8. What would change the conclusion

- A major loss from a source-chain consensus attack or from an honest-majority committee outvoted by independent attackers would contradict Observation 3 and shift attention from custody to consensus.
- A published measurement of k_eff, n_eff and shared infrastructure for the largest committee bridges would let Proposition 1 be applied with real parameters.
- Evidence that intent bridges' settlement layers were compromised at a scale comparable to vault drains would weaken Proposition 2's practical force.
- A zero-knowledge light client securing large value for several years without a verification failure would strengthen the case that native verification has matured.
- Wallet and explorer conventions that disclose, for each bridged asset, its bridge, verifier set and upgrade keys would change the human lens.

## 9. What is declined

The paper does not rank bridges or audit any implementation. It does not reproduce on-chain flows: the proxy blocks explorers and incident databases, so amounts come from published reports, and coding is the author's from those reports. It does not treat shared sequencers, cross-chain MEV or bridge governance tokens. It does not evaluate legal recovery or the merits of the Kelp–LayerZero dispute. Bitcoin bridges (BitVM and similar) are mentioned only in passing.

## Related papers in this series

Paper 13 (*The Problem of Outside Truth*) treats oracles, of which bridge verifiers are a special case. Paper 15 (*Rollups and the Data Question*) treats rollup bridges and upgrade keys. Paper 16 (*Proofs Without Disclosure*) treats the proof systems behind zero-knowledge light clients. Paper 17 (*Borrowed Security*) treats the restaking tokens, such as rsETH, that bridges carry. Paper 12 (*Contagion in Composable Finance*) treats how a bad collateral asset spreads. Paper 22 (*Code, Law and Jurisdiction*) treats law and recovery.

## Appendix A. Computation

`code/18-bridges/bridges.py`, output in `output.txt`:

1. Twelve incidents with gross amount, amount returned, frozen or recovered, trust model and failure layer; totals and shares, gross and net; sensitivity counting Wormhole's replenishment as recovery.
2. Proposition 1: P = s + (1 − s)·binomial tail for k_eff of n_eff at q ∈ {0.02, 0.05, 0.10}, s ∈ {0, 0.005, 0.02}; expected annual loss per $1 billion.
3. Proposition 2: flows of $3.61bn, $4.78bn and $0.852bn over 153 days; value in flight at τ ∈ {0.5, 2, 24} hours.
4. Challenge-window cost r·w for r ∈ {4%, 10%}, w ∈ {0.5, 7} days; watcher failure f^N.

## Claim status summary

| Claim | Status |
|---|---|
| Twelve losses total ~$3.0bn gross, ~$1.8bn net | derived from reported figures |
| External committees ~two-thirds of net losses | coded from reports; agrees with [3] |
| Single-party trust ~67% of net, code ~33% | coded from reports |
| BNB Token Hub loss mostly contained by halting the chain | reported [12] |
| No major loss from consensus failure in the sample | coded |
| Effective-threshold model (Prop. 1) | derived; q and s illustrative |
| Ronin's effective threshold was one firm | reported [8] |
| Kelp: 1-of-1 DVN, two poisoned RPC nodes, ~$292m | reported [17][18] |
| ~47% of ~2,665 LayerZero apps used 1-of-1 | reported (Dune analysis cited by Kelp) [18] |
| Intent exposure = flow × settlement time (Prop. 2) | derived (Little's law) |
| Across in flight ~$2m at 2 h | derived from reported volumes |
| Composition bounded by weakest layer (Prop. 3) | derived |
| Seven-day window costs 8–19 bp | derived |
| Interoperability without added trust is limited to shared-base rollups and small-exposure intents | judgement |

## References

[1] Buterin, V. (2016). Chain interoperability. R3 Research, 1 September 2016. https://r3.com/chain-interoperability

[2] Zamyatin, A., Al-Bassam, M., Zindros, D., Kokoris-Kogias, E., Moreno-Sanchez, P., Kiayias, A. and Knottenbelt, W. J. (2021). SoK: communication across distributed ledgers. *Financial Cryptography and Data Security 2021*.

[3] Augusto, A., Belchior, R., Correia, M., Vasconcelos, A., Zhang, L. and Hardjono, T. (2024). SoK: security and privacy of blockchain interoperability. *IEEE Symposium on Security and Privacy 2024*. Extended version: https://www.dpss.inesc-id.pt/~mpc/pubs/augusto2024.pdf

[4] Zhang, M., Zhang, X., Barbee, J., Zhang, Y. and Lin, Z. (2024). SoK: security of cross-chain bridges: attack surfaces, defenses, and open problems. *RAID 2024*. doi:10.1145/3678890.3678894. arXiv:2312.12573.

[5] Lee, S.-S., Murashkin, A., Derka, M. and Gorzny, J. (2022). SoK: not quite water under the bridge: review of cross-chain bridge hacks. arXiv:2210.16209. https://arxiv.org/abs/2210.16209

[6] Belenkov, N., Callens, V., Murashkin, A., Bak, K., Derka, M., Gorzny, J. and Lee, S.-S. (2023). SoK: a review of cross-chain bridge hacks in 2023. arXiv:2501.03423. https://arxiv.org/abs/2501.03423

[7] Cointelegraph (2022). $2B in crypto stolen from cross-chain bridges this year: Chainalysis. August 2022. https://cointelegraph.com/news/2b-in-crypto-stolen-from-cross-chain-bridges-this-year-chainalysis

[8] rekt.news (2022). Ronin Network — REKT. 29 March 2022. https://rekt.news/ronin-rekt

[9] The Block (2022). Chainalysis and US law enforcement recover $30 million from North Korea-linked Ronin exploit. 8 September 2022. https://www.theblock.co/post/168663/chainalysis-and-us-law-enforcement-recover-30-million-from-north-korea-linked-ronin-exploit

[10] CNBC (2021). Poly Network hacker returns remaining cryptocurrency. 23 August 2021. https://www.cnbc.com/2021/08/23/poly-network-hacker-returns-remaining-cryptocurrency.html

[11] Nomad (2022). Recovery wallet operations. Nomad blog, November 2022. https://medium.com/nomad-xyz-blog/recovery-wallet-operations-612d7f9644d3

[12] The Block (2022). BNB Chain resumes service after hacker siphons at least $100 million. 7 October 2022. https://www.theblock.co/news/regulation/2022-10-07-biance-bnb-chain-is-back-up-after-bridge-exploit-175437

[13] The Block (2022). Nomad has recovered $22.4 million after hackers drained $190 million. 5 August 2022, updated 1 October 2022. https://www.theblock.co/post/161715/nomad-has-recovered-22-4-million-after-hackers-drained-190-million

[14] Blockworks (2023). Multichain: arrested founder and family held all the keys. July 2023 (reporting over $130 million of unauthorised withdrawals; $126 million was the figure first reported for the 6–7 July outflows). https://blockworks.co/news/multichain-founder-family-arrested

[15] CoinDesk (2024). Orbit Chain loses $81M in cross-chain bridge exploit. 2 January 2024. https://www.coindesk.com/business/2024/01/02/orbit-chain-loses-81m-in-cross-chain-bridge-exploit/

[16] Halborn (2024). Explained: the Orbit Bridge hack (December 2023). https://www.halborn.com/blog/post/explained-the-orbit-bridge-hack-december-2023

[17] LayerZero (2026). KelpDAO incident statement. April 2026. https://layerzero.network/blog/kelpdao-incident-statement

[18] The Block (2026). LayerZero issues public apology for Kelp DAO exploit response, admits fault in single-verifier setup. 9 May 2026. https://www.theblock.co/post/400629

[19] CoinDesk (2026). Kelp DAO claims LayerZero's 'default' settings are what actually caused the massive $290 million disaster. 20 April 2026. https://www.coindesk.com/tech/2026/04/20/kelp-dao-claims-layerzero-s-default-settings-are-what-actually-caused-the-usd290-million-disaster

[20] The Defiant (2026). LayerZero's incident report says Kelp downgraded from 2-of-2 to 1-of-1 before $292M exploit. 20 May 2026 (on LayerZero's report of 18 May). https://thedefiant.io/layerzero-s-incident-report-says-kelp-downgraded-from-2-of-2-to-1-of-1-before-usd292m-exploit

[21] 1inch (2026). Why crypto bridges still get hacked in 2026. https://1inch.com/blog/post/the-biggest-bridge-hacks-in-2026

[22] Mintlayer (2026). Anatomy of 2026's bridge exploits. https://www.mintlayer.com/blog/anatomy-of-2026-bridge-exploits/

[23] Cosmos Forum (2022). Cosmos-SDK & IBC vulnerability retrospective: security advisories Dragonberry and Elderflower (October 2022). https://forum.cosmos.network/t/cosmos-sdk-ibc-vulnerability-retrospective-security-advisories-dragonberry-and-elderflower-october-2022/8735

[24] Monnot, B. and Rudolf, J. (2025). Protocol update 003 — improve UX. Ethereum Foundation blog, 29 August 2025. https://blog.ethereum.org/2025/08/29/protocol-update-003

[25] Weiss, Y. and the Account & Chain Abstraction Team (2025). Making Ethereum feel like one chain again. Ethereum Foundation blog, 18 November 2025 (a team proposal). https://blog.ethereum.org/2025/11/18/eil

[26] Augusto, A., Ferreira Torres, C., Vasconcelos, A. and Correia, M. (2026). Exploiting liquidity exhaustion attacks in intent-based cross-chain bridges. arXiv:2602.17805. https://arxiv.org/abs/2602.17805

[27] LI.FI (2025). 4 trends that explain bridging right now. 30 September 2025. https://li.fi/knowledge-hub/4-trends-that-explain-bridging-right-now

[28] Giordano, M., Toda, M., Rice, M., Pai, N., Lindgren, A., Gretzke, D. and Cashwell, J. (2024). ERC-7683: cross chain intents. Draft, created 11 April 2024. Ethereum Improvement Proposals. https://eips.ethereum.org/EIPS/eip-7683

[29] Herlihy, M. (2018). Atomic cross-chain swaps. *ACM Symposium on Principles of Distributed Computing (PODC 2018)*, 245–254.

[30] The Block (2026). Verus bridge exploiter returns 4,052 ETH, retains $2.8 million bounty. 22 May 2026. https://www.theblock.co/post/402319/verus-bridge-exploiter-returns-4052-eth

[31] *Gluing the Gates: Holarchy and the Obstruction to Composing Combination Proofs* (2026). First anthology (Derivation of Value). `dov-papers/gluing-the-gates.md`; *Independent and Expensive: An Exclusion Principle for the Projections of One Substrate* (2026). `dov-papers/independent-and-expensive.md`.

[32] Circle. Cross-Chain Transfer Protocol (CCTP) documentation. https://developers.circle.com/cctp

[33] Goes, C. (2020). The interblockchain communication protocol: an overview. arXiv:2006.15918. https://arxiv.org/abs/2006.15918

[34] Xie, T., Zhang, J., Cheng, Z., Zhang, F., Zhang, Y., Jia, Y., Boneh, D. and Song, D. (2022). zkBridge: trustless cross-chain bridges made practical. *ACM CCS 2022*. arXiv:2210.00264.

[35] CoinDesk (2026). Arbitrum freezes $71 million in ether tied to Kelp DAO exploit. 21 April 2026. https://www.coindesk.com/markets/2026/04/21/arbitrum-freezes-usd71-million-in-ether-tied-to-kelp-dao-exploit

[36] rekt.news (2025). Shibarium — REKT. September 2025. https://alpha.rekt.news/shibarium-rekt; The Block (2025). Shibarium bridge suffers 'sophisticated' flash loan attack, with $2.4 million drained. https://www.theblock.co/amp/post/370536/shibarium-bridge-suffers-sophisticated-flash-loan-attack-with-2-4-million-drained

[37] The Block (2024). Orbit Bridge alleges firewall sabotage before exploit. https://www.theblock.co/post/274411/orbit-bridge-firewall-sabotage-exploit

[38] Halborn (2026). Explained: the Verus–Ethereum bridge hack (May 2026). https://www.halborn.com/blog/post/explained-the-verus-ethereum-bridge-hack-may-2026

[39] The Block (2026). New Verus-Ethereum bridge attack drains $7.5 million through flaw used in May: Blockaid. 23 July 2026. https://www.theblock.co/news/ecosystems/2026-07-23-new-verus-ethereum-bridge-attack-409489

[40] The Block (2024). Ronin bridge pauses amid $11.8 million outflow to MEV bot white hats. 6 August 2024. https://theblock.co/news/regulation/2024-08-06-ronin-bridge-pauses-309707

[41] Blockworks (2023). Jump Crypto recovers $140M from Wormhole hacker. February 2023. https://blockworks.co/news/jump-crypto-wormhole-hack-recovery

---

*Crossing Between Chains, v0.2 draft, 9 December 2026. v0.2 applies the cold read and reference audit: intent flows recomputed over the dataset's 153 days (Across ~$2m in flight at two hours); Nomad's recovery updated to ~$38.8m and Verus's to the returned 4,052 ETH, with Verus recoded as notary-signed payout logic; shares recomputed (single-party trust ~62%, code ~38%); Kelp details corrected (LayerZero's own words, new default of five verifiers with a floor of three, the Security Council freeze); Shibarium, Ronin 2024 and Orbit's operator added to Observation 3 and the 2024–26 record; several references corrected and completed. Corrections will be made in place and logged in the series errata.*

*Corrected in place, 18 December 2026: a cross-reference to a list of seven questions in paper 1, which has no such list, removed with its labels; Wormhole's ~$140 million clawback counted as recovered (net losses $1,672m; single-party trust ~67 per cent, code ~33 per cent); reference [41] added. See the errata.*
