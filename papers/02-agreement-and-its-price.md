---
title: "Agreement and Its Price"
subtitle: "What consensus among strangers costs, in theory and on three live chains"
series: "The Second Anthology"
part: "I. Foundations"
number: 2
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation, with a literature synthesis"
---

# Agreement and Its Price

*What consensus among strangers costs, in theory and on three live chains*

The Second Anthology · Paper 2 · v0.2 draft · 8 December 2026

---

## Abstract

Every blockchain runs a consensus protocol, and every consensus protocol pays for agreement with something. This paper collects the main impossibility results of distributed computing, from the Byzantine generals bound of 1982 to the permissionless-consensus results of 2023 and 2024, and reads each one as a price. Together they define a menu with five entries: replicas, timing assumptions, the trade between finality and availability, identity against resources, and whether the cost of security is a flow or a stock. The paper places six families of protocol on that menu: classical Byzantine fault tolerance, Nakamoto proof of work, longest-chain proof of stake, finality-gadget hybrids, DAG-based BFT, and metastable sampling. It then measures the price of a safety attack on three live chains as of 7 December 2026. On Bitcoin, security is a flow: miners earned about $0.91 million an hour, so one hour of majority hashing costs roughly that, against a market value near $970 billion. On Ethereum, security is a stock that a safety attack destroys: an attacker who causes conflicting finality by double-signing loses at least a third of the staked ether, about $21.6 billion. On Solana, whose new Alpenglow protocol tolerates a fifth of the stake acting maliciously, security is a stock that the protocol does not destroy, because automatic slashing was not live in any source found: a fifth of the stake is worth about $5.3 billion, and an attacker loses it only if the attack crashes the price. The finding is that the decisive design choice is not the protocol family but whether a safety violation leaves evidence that can be punished. Evidence turns security from a rent paid forever into a bond forfeited once, but only for attacks that require double-signing. A theorem of 2024 shows that, when the network can be partitioned, some safety attacks leave no such evidence, and the paper locates that gap in Ethereum's design.

## Plain-language summary

For strangers to agree on one record, they need a way to settle disputes about what happened first. Computer scientists proved decades ago that this cannot be done for free: you need enough honest participants, some assumptions about how fast messages travel, and a way to stop one person from pretending to be many. Blockchains pay these costs in different ways. Bitcoin pays miners continuously, like rent, so an attacker can buy security for an hour at roughly the hourly rent. Ethereum asks validators to put up a deposit that is destroyed if they are caught signing two contradictory things, so an attacker who cheats that way must be willing to lose about $21.6 billion. Solana also uses deposits but does not yet destroy them automatically. The paper argues that this difference, whether cheating leaves proof that can be punished, matters more than any other feature of the design.

---

## 1. The question

What does it cost a set of parties who do not trust each other to agree on one ordered history, and what does each way of paying buy?

Paper 1 of this series found that the one thing a blockchain offers that cheaper tools do not is open admission: no gatekeeper decides who takes part. This paper asks what open admission, and agreement in general, costs. The answer has two parts. Theory says what cannot be had at any price, and what must be given up to get the rest. Measurement says what the price is today on live systems. Both are needed: theory without prices does not say whether a design is affordable, and prices without theory do not say what they buy.

## 2. Background

### 2.1 The problem

A blockchain is an instance of **state machine replication**: many computers each hold a copy of a state (balances, contracts) and apply the same ordered list of commands to it, so that all copies stay identical. The hard part is agreeing on the order. That problem is called **consensus**.

A consensus protocol is judged on two properties, named in the sense of Alpern and Schneider [1]:

- **Safety**: nothing bad ever happens. Two honest participants never accept conflicting histories. A safety violation can be shown by a finite record: the two conflicting histories.
- **Liveness**: something good eventually happens. Every valid command is eventually added. A liveness failure can never be shown by a finite record, because the command might still be added later.

**Finality** is the point after which an entry cannot be reversed. It is **deterministic** if the protocol guarantees it absolutely, given its assumptions. It is **probabilistic** if reversal becomes less likely with time but never impossible.

### 2.2 Who might misbehave, and how

- A **crash fault** is a participant that stops. A **Byzantine fault** is a participant that does anything at all, including lying and sending different messages to different peers [26].
- The **threshold** is the largest share of faulty participants (or faulty resources) a protocol tolerates, usually written f out of n.

### 2.3 How fast messages travel

- **Synchronous**: every message arrives within a known time bound Δ.
- **Asynchronous**: messages arrive eventually, with no bound.
- **Partially synchronous**: the network may be asynchronous for a while, but after some unknown time (the "global stabilisation time") it behaves synchronously [17].

Real networks are best described as partially synchronous: usually fast, occasionally partitioned.

### 2.4 Who takes part

Lewis-Pye and Roughgarden give a hierarchy that is now standard [25]:

- **Permissioned**: the participants are fixed and known in advance.
- **Quasi-permissionless**: anyone can join by acquiring a resource that the protocol records (such as stake), and every holder of the resource is assumed to be active.
- **Dynamically available**: anyone can join by acquiring a recorded resource, but holders may come and go without notice.
- **Fully permissionless**: the protocol has no record of who holds the resource, and participants come and go freely. Proof of work is the main example: the protocol does not know who the miners are.

### 2.5 Paying with resources

Where there is no gatekeeper, one party could pretend to be many (a **Sybil attack**). Permissionless protocols prevent this by tying influence to a scarce resource [18]. In **proof of work**, the resource is computation: the right to propose a block goes to whoever first finds a number whose hash meets a target. In **proof of stake**, the resource is the protocol's own token, locked as a deposit. **Slashing** is the destruction of part or all of a deposit when its owner provably breaks the rules.

## 3. State of the art: the theorems as prices

The results below are well established. Each is stated with the price it imposes.

### 3.1 The classical results

**Byzantine generals (Lamport, Shostak and Pease, 1982).** With unsigned messages, agreement among n participants is possible only if fewer than a third are Byzantine: n ≥ 3f + 1 [26]. *Price: replicas.* To tolerate one liar you need four participants, not two.

**Signatures (Dolev and Strong, 1983).** With digital signatures and a synchronous network, one sender can broadcast a value that all honest participants agree on, however many others are faulty, in f + 1 rounds [16]. Full consensus, where every participant proposes a value, still needs an honest majority. *Price: timing.* Signatures relax the one-third bound only if message delay is known.

**FLP (Fischer, Lynch and Paterson, 1985).** In an asynchronous network, no deterministic protocol can guarantee agreement if even one participant may crash [20]. *Price: timing or randomness.* Every practical protocol either assumes some synchrony or uses randomness. Ben-Or showed in 1983 that randomised protocols escape FLP with probability one [5].

**Partial synchrony (Dwork, Lynch and Stockmeyer, 1988).** Under partial synchrony, agreement with Byzantine faults is possible exactly when fewer than a third are faulty, and safety then holds even while the network is asynchronous [17]. *Price: liveness during bad periods.* The protocol stays safe but may stall until the network recovers.

**CAP (Brewer, 2000; Gilbert and Lynch, 2002).** A replicated store cannot be both consistent and available during a network partition [10, 22]. *Price: a choice.* Under partition, either some participants stop accepting writes, or different sides accept conflicting ones.

### 3.2 Protocols that pay these prices

**PBFT** (Castro and Liskov, 1999) made Byzantine agreement practical for a known set of n ≥ 3f + 1 replicas under partial synchrony, with deterministic finality [12]. **Tendermint** (Buchman, Kwon and Milosevic, 2018) adapted the same approach to a weighted, changing validator set and is the basis of the Cosmos ecosystem [11]. **HotStuff** (Yin and colleagues, 2019) reduced the communication cost so that it grows linearly with the number of validators [37]. **Narwhal and Tusk** and **Bullshark** (Danezis, Spiegelman and colleagues, 2022) separate the dissemination of transactions, arranged as a directed acyclic graph (DAG) of batches, from the ordering of them, which raises throughput [15, 33].

**Nakamoto consensus** (2008) takes a different route: the longest chain of proof-of-work blocks is the history, and finality is probabilistic [27]. Garay, Kiayias and Leonardos proved its safety and liveness in a synchronous model when honest participants hold a majority of computation [21]. Pass, Seeman and shelat extended the proof to networks with bounded delay, and showed that the honest majority needed grows as the delay grows relative to the block interval [29]. Eyal and Sirer showed that the majority bound is not incentive-compatible: a miner can earn more than its share by withholding blocks once its share of computation passes a threshold that depends on γ, the fraction of honest miners who build on the withholder's block when two blocks tie. The threshold is a third when γ = 0, a quarter when γ = 1/2, and zero when γ = 1 [19].

**Longest-chain proof of stake** replaces computation with stake. Ouroboros (Kiayias and colleagues, 2017) was the first such protocol with a proof of security [24]; its successors Praos and Genesis tolerate adaptive adversaries and, in Genesis, participants who come and go [42, 43]. Cardano runs this family, without slashing. Algorand (Gilad and colleagues, 2017) takes the other path: a randomly sampled committee runs a BFT protocol, with deterministic finality [23]. **Metastable** protocols such as Avalanche (Team Rocket, 2018) let each participant repeatedly sample a few others and adopt the majority view, converging with high probability [35].

### 3.3 The permissionless results

Three recent lines of work state the price of open admission precisely.

**The availability–finality dilemma (Neu, Tas and Tse, 2021).** Restating the CAP theorem for blockchains, Neu, Tas and Tse put it this way: "no blockchain can be live under dynamic participation and safe under temporary network partitions" [28]. Longest-chain protocols choose liveness: they keep producing blocks however many participants are online, but a partition can produce conflicting chains. BFT protocols choose safety: they stop when too few participants are online. Neu, Tas and Tse proposed **ebb-and-flow** protocols that run both: a dynamically available chain, and a finalised prefix of it that is safe under partition. Ethereum's Gasper, which combines a longest-chain rule (LMD-GHOST) with a finality gadget (Casper FFG), has this structure [6, 7].

**The permissionless hierarchy (Lewis-Pye and Roughgarden, 2023).** In the fully permissionless setting, every deterministic protocol for Byzantine agreement has a non-terminating execution, even with severe limits on the adversary. In the dynamically available setting under partial synchrony, no protocol solves Byzantine agreement with high probability, even with no Byzantine participants at all. In the quasi-permissionless setting, deterministic protocols exist. And proof-of-stake protocols that use only what they call "time-malleable" cryptographic primitives, which include all standard signature schemes, are vulnerable to **long-range attacks**, in which keys that once held stake are used to forge an alternative history from far back [25].

**The economic limits (Budish, 2025; Budish, Lewis-Pye and Roughgarden, 2024).** Budish shows that for Nakamoto-style blockchains the recurring payment to miners must be large relative to the value an attacker could gain, so that the cost of trust scales with the value secured, and that this trust becomes more attractive only if an attacker also loses the value of their capital, which requires either the system's collapse or the rule of law [13]. Budish, Lewis-Pye and Roughgarden then ask which protocols can be **EAAC**, "expensive to attack in the absence of collapse": a protocol where a safety attack costs the attacker heavily, without harming honest participants, even if the system survives. They show that no protocol can be EAAC against an adversary with half the resources in the dynamically available setting, or a third in the partially synchronous quasi-permissionless setting, and that proof of stake can be EAAC in the synchronous quasi-permissionless setting against an adversary with less than two-thirds of the stake. All three results are optimal [14]. The second result matters below: under partial synchrony, which is the model Ethereum's finality rule is designed for, no protocol can make every safety attack by a third of the stake expensive without collapse.

### 3.4 Two things that are often called theorems and are not

The **scalability trilemma**, that a blockchain cannot be decentralised, secure and scalable at once, is a widely used design heuristic from the Ethereum community. It has no formal statement or proof. Abadi and Brunnermeier prove a different **blockchain trilemma** in an economic model: no ledger can be fully correct, fully decentralised and cost-efficient at once [2]. That result is about the cost of honesty, not about throughput, and it belongs with the economic limits above.

**"Nothing at stake"**, the claim that proof-of-stake validators can vote on every fork at no cost, was a real flaw in early proof-of-stake designs. Slashing for equivocation answers it for any validator whose two votes are both seen. It does not answer long-range attacks with old keys, which require **weak subjectivity**: a new participant must obtain a recent trusted checkpoint from somewhere outside the protocol [8].

## 4. Investigation

### 4.1 The menu

Reading §3 as a list of prices gives five entries. Every consensus protocol pays something under each.

| # | What must be paid | Source | Ways to pay |
|---|---|---|---|
| M1 | **Replicas** | Lamport–Shostak–Pease; Dolev–Strong | n ≥ 3f + 1, or signatures plus synchrony |
| M2 | **Timing** | FLP; Dwork–Lynch–Stockmeyer | assume synchrony, assume partial synchrony, or use randomness |
| M3 | **Finality or availability** | CAP; Neu–Tas–Tse | stall under partition (BFT), fork under partition (longest chain), or run both (ebb-and-flow) |
| M4 | **Identity or resource** | Douceur; Lewis-Pye–Roughgarden | a gatekeeper admits participants, or influence is tied to a recorded resource (stake), or to an unrecorded one (work) |
| M5 | **Flow or stock** | Budish; Budish–Lewis-Pye–Roughgarden | security is rent paid every block, or a deposit forfeited on attack, or a deposit kept |

*Status: M1 to M4 are established results arranged here. M5 is this paper's framing of [13] and [14].*

M5 needs a word. In proof of work, the protocol pays miners every block, and an attacker can match the honest miners by paying the same rate for as long as the attack lasts. Security is therefore a **flow**. In proof of stake with slashing, an attacker must hold stake, and a provable safety violation destroys it. Security is then a **stock** that is forfeited. In proof of stake without slashing, an attacker must hold stake but keeps it, losing value only if the attack makes the token worthless. Security is a stock that is merely **at risk**.

### 4.2 The six families on the menu

| Family | Examples | Participation (M4) | Network (M2) | Fault threshold (M1) | Under partition (M3) | Finality | Safety violation leaves evidence? | Security (M5) |
|---|---|---|---|---|---|---|---|---|
| Classical BFT | PBFT, HotStuff, permissioned ledgers | permissioned | partial synchrony | < 1/3 of replicas | stalls | deterministic | yes, if votes are signed [32] | identity and law |
| Nakamoto proof of work | Bitcoin | fully permissionless | synchrony, with delay ≪ block time | < 1/2 of hash; 0 to 1/3 for incentive-compatibility, depending on γ (1/4 at γ = 1/2) [19] | forks | probabilistic | no: a longer chain is not misbehaviour | flow |
| Longest-chain proof of stake | Ouroboros Praos/Genesis (Cardano) | dynamically available (Genesis) | synchrony | < 1/2 of stake | forks | probabilistic | equivocation is signed, but not punished on Cardano | stock, at risk |
| BFT proof of stake | Tendermint (Cosmos); Algorand | quasi-permissionless | partial synchrony | < 1/3 of stake | stalls | deterministic | Tendermint: yes [32]; Algorand: no [32] | Cosmos: forfeited by slashing; Algorand: at risk (no slashing) |
| Ebb-and-flow hybrid | Ethereum (Gasper) | dynamically available chain, quasi-permissionless finality | synchrony for the chain, partial synchrony for finality | < 1/2 for the chain; < 1/3 for finality | chain forks, finality stalls | probabilistic, then deterministic | yes, for finality [6, 32] | stock, forfeited |
| DAG BFT | Narwhal/Bullshark and successors | quasi-permissionless | partial synchrony (or asynchrony with randomness) | < 1/3 of stake | stalls | deterministic | yes where votes are signed (not separately analysed in [32]) | stock; at risk on chains that do not slash principal |
| Metastable sampling | Avalanche | quasi-permissionless | synchrony for its guarantees | parameter-dependent [35] | may stall | probabilistic | not analysed; no slashing | stock, at risk |

*Status: established from the cited protocol papers; the arrangement is this paper's. Solana sits outside the rows. Its original design combined a proof-of-stake leader schedule, a verifiable delay function for timekeeping ("proof of history") and a BFT voting rule called Tower BFT [36]. Since 21 October 2026 its voting layer is Alpenglow, which aims at finality in about 150 milliseconds and tolerates 20 per cent of stake acting maliciously plus a further 20 per cent offline [41]. That is a different point on M1: a lower malicious threshold bought in exchange for tolerance of absent validators and speed.*

Three observations follow directly from the table.

First, **nearly every family pays M1 and M2 in one of two standard ways.** Either more than two-thirds must be honest and the network partially synchronous, or more than half must be honest and the network synchronous relative to block time. The exceptions move to stricter thresholds, not looser ones: Alpenglow accepts a fifth malicious in return for speed and tolerance of absence, and Avalanche's threshold depends on parameters. No deployed protocol escapes both prices.

Second, **M3 divides the families cleanly.** Longest-chain designs keep going and risk forks; BFT designs stop and keep their history. Ethereum and Polkadot, which pairs a block-production rule with the GRANDPA finality gadget [44], run both, as the availability–finality dilemma recommends [28].

Third, **the column that varies most is the evidence column.** Whether a safety violation leaves proof depends on the design. In BFT protocols, two conflicting decisions mean some validators signed both, and the signatures are evidence: Sheng and colleagues show that this "forensic" property can identify about a third of the participants as culpable in the signed variants of PBFT and HotStuff, when no more than two-thirds are Byzantine. Variants that authenticate messages without signatures, and Algorand, have no such property [32]. In Nakamoto proof of work, a conflicting history is just a longer chain. Nobody signed anything contradictory, so there is no one to punish. That difference determines M5.

### 4.3 The price of a safety attack on three chains, 7 December 2026

This section measures what a safety attack, causing honest participants to accept conflicting histories, would cost on Bitcoin, Ethereum and Solana. The inputs, all cited, and the script are in `code/02-agreement-and-its-price/attack_cost.py`, whose output is reproduced in Appendix A.

**Inputs.** Prices on 7 December 2026: bitcoin $48,284, ether $1,466, SOL $61.41 [30]. Bitcoin: block subsidy 3.125 BTC since the April 2024 halving; fees averaged 0.0229 BTC per block in mid-November 2026; difficulty 134.82 trillion after the 14 November adjustment, with a rise of about 8.5 per cent projected for late November [31]. Ethereum: 44,190,774 ETH staked on 9 November 2026 [34]. Solana: 434.15 million SOL staked on 8 November 2026 [4]. Ethereum's correlation penalty multiplier is 3 [9]. Staked ether was 35.38 per cent of supply [34]. Alpenglow's malicious-stake threshold is 20 per cent [41]. Bitcoin's circulating supply, about 20.12 million, is derived from the issuance schedule (Appendix A).

**Bitcoin: a flow.** Miners earned 6 × (3.125 + 0.0229) ≈ 18.9 BTC an hour, about **$0.91 million an hour**, or about $8.0 billion a year. Fees were 0.73 per cent of that. The implied network hash rate is about 965 exahashes per second at the 14 November difficulty; at the projected late-November difficulty it would be about 1,050. In a competitive mining market, the cost of producing hash roughly equals the revenue it earns, so an attacker who could obtain a majority of hash would pay roughly the honest miners' hourly revenue for each hour of attack [13]. A six-block reorganisation, the conventional threshold for treating a Bitcoin payment as final, costs at least about one hour's revenue: about 0.0001 per cent of Bitcoin's market value of roughly $970 billion. This is a floor. To replace six honest blocks within an hour the attacker must mine about seven in that time, which needs roughly 54 per cent of total hash; an attacker with barely half would need much longer. *Status: measured from cited inputs; the equation of attack cost with revenue is Budish's model [13], and §7 states its main qualification.*

**Ethereum: a stock, forfeited.** Staked ether was worth about $64.8 billion. Under Gasper, if two conflicting checkpoints are finalised while the validator set is roughly constant, at least a third of the stake must have signed both, and that third is provably slashable [6, 32]. The correlation penalty takes from each slashed validator a fraction of its effective balance equal to three times the share of total active stake slashed in a window of 8,192 epochs (about 36 days), capped at all of it, applied about 18 days after the slashing; the evidence must be submitted on chain [9]. At one third slashed, the fraction is 3 × 1/3 = 1: the whole deposit. A double-signing attack on Ethereum's finality therefore destroys at least **$21.6 billion** of the attacker's stake, whether or not the price of ether falls.

That guarantee has a gap, and it is the one Budish, Lewis-Pye and Roughgarden's partial-synchrony result predicts [14]. If the network is partitioned for long enough, the inactivity leak (see F4) drains the stake of the validators each side cannot hear from, until each side holds two-thirds of what remains and can finalise on its own. Two conflicting histories can then be finalised without anyone signing both, and no one is slashable. An attacker who can split the network for weeks, and who holds a large minority of stake, can exploit this. The $21.6 billion is therefore the price of a safety attack by equivocation, not of every safety attack. *Status: derived from the specification and the cited stake figure; the gap is established in general by [14] and identified here in Ethereum's mechanism. Reorganising the unfinalised tip of the chain is much cheaper.*

**Solana: a stock, at risk.** Staked SOL was worth about $26.7 billion. Under Alpenglow, safety holds while malicious stake is below 20 per cent [41], so an attacker needs about a fifth of the stake, about **$5.3 billion**. A conflicting finalisation would require signed votes for both sides, so evidence could in principle be recorded. But slashing on Solana is still a proposal: SIMD-0204 creates a program to record reports of duplicate blocks, and SIMD-0212 proposes penalties, both described by Solana's core developers as under discussion [3]. A staking provider's guide updated in October 2026 also describes slashing as not active [45]. If that is still the case, an attacker keeps the stake after the attack and loses value only to the extent that the attack lowers the price of SOL. *Status: the stake figure is measured from cited inputs; the slashing status is established as of the latest source found and should be rechecked.*

| Chain | What an attacker needs | Kind of cost | Price, 7 Dec 2026 | Relative to value secured |
|---|---|---|---|---|
| Bitcoin | > 1/2 of hash for the attack's duration | flow | ≥ ~$0.91m per hour | 0.0001% of market value per hour |
| Ethereum (finality, by equivocation) | ≥ 1/3 of stake, provably slashed | stock, forfeited | ≥ $21.6bn | about 12% of ether's market value |
| Solana (Alpenglow) | ≥ 1/5 of stake, not slashed | stock, at risk | ~$5.3bn held, $0 destroyed by rule | depends on the price fall |

The ether share uses a supply of about 124.9 million ETH, implied by the staked amount being 35.38 per cent of supply [34]: $21.6 billion against about $183 billion is 11.8 per cent.

### 4.4 What the measurement shows

**F1. Agreement among strangers is paid for in one of three currencies.** Permissioned protocols pay with identity: a gatekeeper admits a known set, and misbehaviour is answered by law and reputation. Proof of work pays with a flow of resources. Proof of stake pays with a stock of the protocol's own token. Every protocol in §4.2 is one of these, or a combination. *Status: derived.*

The first anthology arrived at a version of this from a different direction. Its paper *Key and Census* argued that every mechanism it had built to secure a record, followed to its limit, became either a preimage check, the kind of hash puzzle proof of work uses, or a signature, the kind proof of stake and permissioned protocols use [38]. F1 is the same observation stated for consensus: work and keys are the only two currencies, and permissioned systems are keys whose holders are known by name.

**F2. The theorems set a menu, not a ranking.** No family dominates. Longest-chain protocols buy availability and pay with forks under partition. BFT protocols buy finality and pay with stalls. Permissionless protocols buy open admission and pay with either a flow or a stock. A design is good or bad only relative to what its users need: a payment network that must never reverse a settled payment should choose finality; a network that must keep accepting transactions through outages should choose availability. *Status: derived from §3.*

**F3. Evidence is what turns a rent into a bond.** The difference between Bitcoin's $0.91 million an hour and Ethereum's $21.6 billion is not mainly the size of the networks. It is that a safety violation on Ethereum leaves signed evidence that the protocol can act on, and a safety violation on Bitcoin does not. With evidence, a protocol can confiscate the attacker's deposit, and the cost of attack is a stock that is lost once. Without evidence, the protocol can only pay honest participants enough that renting their share is expensive, and the cost of attack is a flow that must be paid for as long as security is wanted. This is the mechanism behind Budish, Lewis-Pye and Roughgarden's result that proof of stake can be expensive to attack in the absence of collapse where proof of work cannot [14]. The same paper sets the limit: the bond binds only attacks that require equivocation. Under partial synchrony, an attacker who can partition the network has a route to conflicting histories that leaves no double signature, and §4.3 identifies that route in Ethereum's inactivity leak. *Status: derived; the theorem and its limit are established [14].*

**F4. Lying can be proven; withholding cannot be attributed.** A safety violation is two conflicting finalised histories, which is a finite record and can be proven, and equivocation is a signed act that names its author. A liveness attack, such as censoring a transaction or halting finality, is never proven by a finite record, because the transaction might yet be included [1]. A protocol can observe that a validator's vote is missing, but cannot tell deliberate withholding from a network failure. Protocols therefore cannot slash for liveness attacks the way they slash for equivocation. Ethereum's answer is the **inactivity leak**, which gradually drains the deposits of validators whose votes are missing while finality is stalled, whatever the cause, until the remaining active validators hold two-thirds and finality resumes [9]. The leak is slow by design, so an attacker with a third of the stake can halt finality for days at a cost far below $21.6 billion, and honest validators cut off by an outage pay the same penalty as the attacker. *Status: the safety/liveness asymmetry is established [1]; its application to slashing is derived.*

The first anthology's closing synthesis reached the same asymmetry for its own mechanisms: a finite record can witness that something went wrong, but can never witness that nothing will [39]. F4 is that observation applied to consensus. It is why a blockchain can punish lying precisely and can punish silence only bluntly, by penalising every absence alike.

**F5. A stock not forfeited is a weaker bond than it looks.** Solana's $5.3 billion is larger than Bitcoin's hourly cost by nearly four orders of magnitude, but an attacker does not lose it by rule. Whether they lose it in practice depends on how far the price falls, which is Budish's "collapse" condition [13]. A protocol with the evidence but no slashing has paid for the forensic property and not collected on it. *Status: derived, conditional on the slashing status in §4.3.*

## 5. The four lenses

### 5.1 Technical

The technical constraints are tight and old. Nearly every deployed protocol accepts either a one-third bound with partial synchrony or a one-half bound with synchrony, and the exceptions accept stricter bounds. Differences between protocols of the same family, such as the communication savings of HotStuff or the throughput of DAG-based ordering, are real engineering gains, but they move along the menu rather than off it. The one recent conceptual advance that has reached production at scale is the ebb-and-flow structure, which lets a single system offer both a fast available chain and a slower final prefix.

### 5.2 Economic

The economic lens explains most of the difference between designs. Proof of work's security is a rent. With the subsidy now at 3.125 BTC and fees under one per cent of miner revenue in November 2026, the rent depends almost entirely on new issuance, which halves every four years. Budish's analysis implies that if the value secured grows and issuance falls, the ratio of attack cost to attack gain falls unless fees rise to replace the subsidy [13]. Paper 8 of this series examines that schedule. Proof of stake's security is a bond. Its weakness is different: the bond is denominated in the protocol's own token, so a successful attack that crashes the token also shrinks the bond, and Budish's argument applies to it too, at the second order.

### 5.3 Institutional

Every design leans on institutions at some point. Permissioned BFT leans on them openly: the validators are known, and misconduct is a matter for contracts and courts. Proof of stake leans on them for weak subjectivity: a new node must obtain a recent checkpoint from a source it trusts, such as a client release or a block explorer, and Lewis-Pye and Roughgarden's long-range result shows this cannot be avoided with time-malleable cryptography, which includes all standard signatures [25]. Proof of work leans on them in crises. When a bug in 2010 let someone create 184 billion bitcoin [40], the fix was a software release that developers wrote and miners chose to run, which is a social decision made outside the protocol. In each case the protocol reduces the role of institutions without eliminating it.

### 5.4 Human and ecological

Who participates in consensus is concentrated in every family. Bitcoin mining is dominated by a few pools, and on Ethereum a few staking services and exchanges control large shares of stake. Concentration does not by itself violate the threshold assumptions, but it makes collusion easier to coordinate, and it means the "strangers" who agree are fewer than the user count suggests. The ecological cost differs by currency: proof of work converts electricity into security directly, at about $8 billion a year of miner revenue in late 2026, most of it spent on energy and hardware, while proof of stake's cost is mainly the opportunity cost of locked capital. Paper 25 of this series measures the energy side.

## 6. Synthesis

Agreement among strangers has a price that theory fixes in kind and markets fix in amount. Theory says what must be paid: enough honest participants, some bound on message delay, a choice between stopping and forking under partition, and either a gatekeeper or a scarce resource. Markets say how much: on 7 December 2026, about $0.91 million an hour to rent Bitcoin's majority, at least $21.6 billion forfeited to break Ethereum's finality by double-signing, and about $5.3 billion held but not forfeited to break Solana's.

The most consequential design choice is not which family a protocol belongs to but whether a safety violation leaves evidence the protocol can punish. With evidence and slashing, security is a bond that an attacker loses once. Without them, it is a rent that honest participants must be paid forever. The bond is also limited: it binds only attacks that need equivocation, so a long network partition can route around it; it cannot punish liveness attacks precisely; and it is denominated in a token whose value the attack may destroy.

Confidence in the menu (§4.1) and the family table (§4.2) is high, because they restate established results. Confidence in the dollar figures is high for their inputs and moderate for their meaning, because each depends on a model of how an attack would be carried out. Confidence in the Solana slashing status is moderate, because it rests on the latest source found rather than on a confirmed absence.

## 7. The strongest case against

**The argument.** The paper understates proof of work and overstates proof of stake. Bitcoin's attack cost is not an hour's revenue, because majority hash cannot be rented: there is no market deep enough, and the specialised machines that produce it are owned by miners whose investment would become worthless if Bitcoin were attacked. So the real cost of attack is the capital cost of the machines, a stock of many billions, which is destroyed by the attack's success through the price collapse. Proof of stake's $21.6 billion, meanwhile, is circular: the stake is valued in a token secured by the same stake, and the long-range problem means a new user must trust someone for a checkpoint, which is the very trust a blockchain was meant to remove. Proof of work's cost is external and objective, and needs no checkpoint.

**The answer.** The first point is substantially right, and Budish makes it himself: the specificity of mining hardware turns part of proof of work's flow into a stock, which is lost if the attack causes Bitcoin's collapse [13]. But that is exactly the collapse condition. The machines are lost only if the attack destroys confidence in Bitcoin. An attack small enough not to do so, such as a single large double spend, faces only the flow cost, plus the cost of acquiring hash, which is not lost. Ethereum's deposit, by contrast, is lost whether or not the attack causes a collapse. That is the EAAC distinction, and it survives the objection. The second point is conceded in part: weak subjectivity is a real dependence on outside trust (§5.3), and the bond's value is endogenous to the system (§5.2). Neither changes the measurement. Both are reasons the bond is worth less than its face value.

**What is conceded.** The hourly figure for Bitcoin should be read as a lower bound on the cost of attack under Budish's rental model, not as an estimate of what an attacker would actually pay, which depends on hardware markets that this paper does not measure.

## 8. What would change the conclusion

- **Automatic slashing enabled on Solana.** That would move Solana from "at risk" to "forfeited" and strengthen F3 by adding a second case.
- **A proof-of-work design with attributable safety violations**, where a reorganisation could be tied to identifiable parties and punished. That would refute F3's claim that evidence is absent for proof of work in general. Lewis-Pye and Roughgarden's results suggest this is impossible in the fully permissionless setting [25].
- **A sustained rise in Bitcoin fees** to a large share of miner revenue, which would change the flow figure and the analysis in §5.2.
- **A successful long-range attack on a major proof-of-stake chain**, which would show the institutional dependence of §5.3 to be a practical weakness rather than a theoretical one.
- **A safety violation on a slashing chain where the slashed stake was less than a third, outside a long partition**, which would contradict the forensic bound [32] as implemented.
- **A finality design that closes the partition gap of §4.3** under partial synchrony. Budish, Lewis-Pye and Roughgarden's result says this is impossible in their model [14], so such a design would have to change the model, for instance by assuming a bound on how long partitions last.

## 9. What is declined

- **That any family is best.** F2 argues the reverse.
- **That the dollar figures are what an attack would cost.** They are prices of the resource an attack requires, under stated models.
- **That proof of stake is secure because a deposit is large.** The deposit is in the protocol's own token, it does not cover liveness, and long-range attacks need outside checkpoints.
- **That the six families are exhaustive.** Many hybrids exist. The families were chosen because they cover the deployed systems with the most value.
- **That the $21.6 billion prices every attack on Ethereum's finality.** It prices attacks by equivocation; §4.3 describes the route that avoids it.

---

## Related papers in this series

Paper 1 (*What a Blockchain Is For*) explains why open admission is the one guarantee worth this price. Paper 3 (*Who Pays for Security*) extends §4.3 to more chains and to the value each secures. Paper 4 (*One Person, One Key?*) takes up M4. Paper 8 (*Monetary Policy by Code*) takes up the falling subsidy. Paper 17 (*Borrowed Security*) applies F3 to restaking.

## Appendix A. Computation

Script: `second-anthology/code/02-agreement-and-its-price/attack_cost.py`. Output (`output.txt`):

```
Bitcoin implied hashrate: 965 EH/s
Bitcoin miner revenue: 18.887 BTC/h = $0.91m/h; $7.99bn/yr; fee share 0.73%
Bitcoin market value ~$971.47bn; annual security spend / market value = 0.82%
Bitcoin: one hour of majority hash at revenue-equivalent cost ~$0.91m; six-block attack (1h) / market value = 0.000094%
Ethereum staked value $64.78bn; one third $21.59bn; burn fraction at 1/3 = 100%; destroyed on safety attack $21.59bn
Ethereum market value ~$183.11bn; destroyed stake / market value = 11.8%
Solana staked value $26.66bn; Alpenglow 20% = $5.33bn (one third would be $8.89bn); destroyed by protocol rule: $0 (no live slashing found)
Bitcoin hashrate at projected late-Nov difficulty 146.24T: 1,047 EH/s
Six-block reorg in one hour needs attacker share q with 7/q = 6/(1-q): q = 53.8%
```

Derived inputs: implied hash rate = difficulty × 2³² / 600 seconds. Bitcoin supply ≈ 19.69 million at the April 2024 halving plus 450 BTC a day for about 961 days. Ethereum's slashed fraction at one third = min(3 × 1/3, 1) = 1. Ether supply = staked amount / 0.3538. Solana's Alpenglow threshold = 20 per cent of stake. The six-block attacker share solves 7/q = 6/(1 − q).

## Claim status summary

| Claim | Status |
|---|---|
| The impossibility results of §3 | established [16, 17, 20, 22, 25, 26, 28] |
| The five-entry menu M1–M5 | M1–M4 established and arranged; M5 this paper's framing of [13, 14] |
| The family table (§4.2) | established from the protocol papers; arrangement original |
| Attack prices on three chains (§4.3) | measured from cited inputs |
| F1: three currencies | derived |
| F2: a menu, not a ranking | derived |
| F3: evidence turns a rent into a bond | derived; underlying theorem established [14] |
| F4: lying can be proven, withholding cannot be attributed | established principle [1], derived application |
| F5: a stock not forfeited is a weak bond | derived, conditional on Solana's slashing status |
| The partition gap in Ethereum's bond (§4.3) | general result established [14]; mechanism identified here (derived) |

## References

[1] Alpern, B. and Schneider, F. B. (1985). Defining liveness. *Information Processing Letters* 21(4), 181–185.

[2] Abadi, J. and Brunnermeier, M. (2018). *Blockchain Economics.* NBER Working Paper 25407. https://www.nber.org/papers/w25407

[3] Anza (2024–2025). SIMD-0204 and SIMD-0212: the first steps to slashing on Solana. https://www.anza.xyz/blog/simd-0204-the-first-step-to-slashing-on-solana ; https://anza.xyz/blog/simd-0212-slashing-on-solana

[4] Bitcoinist (2026). Solana staking holds near 69% even as SOL price crashes, 15 November 2026 (434.15 million SOL staked, 8 November 2026). https://bitcoinist.com/solana-staking-holds-near-69-even-as-sol-price-crashes-to-67-on-breakpoint-day

[5] Ben-Or, M. (1983). Another advantage of free choice: completely asynchronous agreement protocols. *Proceedings of PODC '83*, 27–30.

[6] Buterin, V., Hernandez, D., Kamphefner, T., Pham, K., Qiao, Z., Ryan, D., Sin, J., Wang, Y. and Zhang, Y. X. (2020). Combining GHOST and Casper. arXiv:2003.03052.

[7] Buterin, V. and Griffith, V. (2017). Casper the friendly finality gadget. arXiv:1710.09437.

[8] Buterin, V. (2014). Proof of stake: how I learned to love weak subjectivity. *Ethereum Blog*, 25 November 2014.

[9] Ethereum consensus specifications: `process_slashings` and `PROPORTIONAL_SLASHING_MULTIPLIER_BELLATRIX = 3`; inactivity leak. https://github.com/ethereum/consensus-specs ; and Chorus One (2025), *Ethereum's Pectra upgrade: slashing explained*. https://chorus.one/reports-research/ethereums-pectra-upgrade-slashing-explained

[10] Brewer, E. (2000). Towards robust distributed systems. Keynote, *PODC 2000*.

[11] Buchman, E., Kwon, J. and Milosevic, Z. (2018). The latest gossip on BFT consensus. arXiv:1807.04938.

[12] Castro, M. and Liskov, B. (1999). Practical Byzantine fault tolerance. *Proceedings of OSDI '99*, 173–186.

[13] Budish, E. (2025). Trust at scale: the economic limits of cryptocurrencies and blockchains. *Quarterly Journal of Economics* 140(1), 1–62. Earlier version: NBER Working Paper 24717 (2018).

[14] Budish, E., Lewis-Pye, A. and Roughgarden, T. (2024). The economic limits of permissionless consensus. arXiv:2405.09173.

[15] Danezis, G., Kokoris-Kogias, L., Sonnino, A. and Spiegelman, A. (2022). Narwhal and Tusk: a DAG-based mempool and efficient BFT consensus. *Proceedings of EuroSys '22*.

[16] Dolev, D. and Strong, H. R. (1983). Authenticated algorithms for Byzantine agreement. *SIAM Journal on Computing* 12(4), 656–666.

[17] Dwork, C., Lynch, N. and Stockmeyer, L. (1988). Consensus in the presence of partial synchrony. *Journal of the ACM* 35(2), 288–323.

[18] Douceur, J. R. (2002). The Sybil attack. *IPTPS 2002*, LNCS 2429, 251–260.

[19] Eyal, I. and Sirer, E. G. (2014). Majority is not enough: Bitcoin mining is vulnerable. *Financial Cryptography 2014*, LNCS 8437, 436–454.

[20] Fischer, M. J., Lynch, N. A. and Paterson, M. S. (1985). Impossibility of distributed consensus with one faulty process. *Journal of the ACM* 32(2), 374–382.

[21] Garay, J., Kiayias, A. and Leonardos, N. (2015). The Bitcoin backbone protocol: analysis and applications. *EUROCRYPT 2015*, LNCS 9057, 281–310.

[22] Gilbert, S. and Lynch, N. (2002). Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web services. *ACM SIGACT News* 33(2), 51–59.

[23] Gilad, Y., Hemo, R., Micali, S., Vlachos, G. and Zeldovich, N. (2017). Algorand: scaling Byzantine agreements for cryptocurrencies. *Proceedings of SOSP '17*, 51–68.

[24] Kiayias, A., Russell, A., David, B. and Oliynykov, R. (2017). Ouroboros: a provably secure proof-of-stake blockchain protocol. *CRYPTO 2017*, LNCS 10401, 357–388.

[25] Lewis-Pye, A. and Roughgarden, T. (2023). Permissionless consensus. arXiv:2304.14701 (v5, March 2024).

[26] Lamport, L., Shostak, R. and Pease, M. (1982). The Byzantine generals problem. *ACM Transactions on Programming Languages and Systems* 4(3), 382–401.

[27] Nakamoto, S. (2008). *Bitcoin: A Peer-to-Peer Electronic Cash System.* https://bitcoin.org/bitcoin.pdf

[28] Neu, J., Tas, E. N. and Tse, D. (2021). Ebb-and-flow protocols: a resolution of the availability-finality dilemma. *IEEE Symposium on Security and Privacy 2021*. IACR ePrint 2020/1091. https://eprint.iacr.org/2020/1091

[29] Pass, R., Seeman, L. and shelat, a. (2017). Analysis of the blockchain protocol in asynchronous networks. *EUROCRYPT 2017*, LNCS 10211, 643–673.

[30] Cryptoticker (2026). Crypto market December 7, 2026 (CoinGecko prices: BTC $48,284 at 06:51 UTC; ETH $1,466 and SOL $61.41 at 03:48 UTC). https://cryptoticker.io/en/crypto-market-december-7-2026/

[31] CryptoSlate (2026). Bitcoin miners face a new profitability cliff as difficulty heads for an 8.5% jump (difficulty 134.82T after 14 November; fees 0.0229 BTC per block, Luxor, 16 November). https://cryptoslate.com/bitcoin-miners-face-shrinking-revenue-and-tighter-electricity-margins-as-a-projected-difficulty-increase-threatens-less-efficient-machines/

[32] Sheng, P., Wang, G., Nayak, K., Kannan, S. and Viswanath, P. (2021). BFT protocol forensics. *Proceedings of ACM CCS 2021*, 1722–1743.

[33] Spiegelman, A., Giridharan, N., Sonnino, A. and Kokoris-Kogias, L. (2022). Bullshark: DAG BFT protocols made practical. *Proceedings of ACM CCS 2022*.

[34] TokenPost (2026). Staking weekly: ether staked reaches 44.19 million ETH; APR at 2.45%, 16 November 2026. https://www.tokenpost.com/news/investing/58350

[35] Team Rocket (2018). Snowflake to Avalanche: a novel metastable consensus protocol family for cryptocurrencies. Revised as Rocket, T., Yin, M., Sekniqi, K., van Renesse, R. and Sirer, E. G. (2019), Scalable and probabilistic leaderless BFT consensus through metastability, arXiv:1906.08936.

[36] Yakovenko, A. (2018). *Solana: a new architecture for a high performance blockchain*, v0.8.13. https://solana.com/solana-whitepaper.pdf

[37] Yin, M., Malkhi, D., Reiter, M. K., Gueta, G. G. and Abraham, I. (2019). HotStuff: BFT consensus with linearity and responsiveness. *Proceedings of PODC '19*, 347–356.

[38] *Key and Census* (2026). Derivation of Value anthology (the first anthology of this project; held in the project's files, not published), `anthology-2/dov-papers/key-and-census.md`.

[39] *The Loop and the Key* (2026). Master synthesis of the first anthology (held in the project's files, not published), §7 S6. `anthology-2/synthesis/the-loop-and-the-key.md`.

[40] Bitcoin Wiki. *Value overflow incident* (15 August 2010; CVE-2010-5139). https://en.bitcoin.it/wiki/Value_overflow_incident

[41] Solana Foundation. *Alpenglow* (live on mainnet from epoch 1064, 21 October 2026; Votor "tolerates 20% of adversarial stake plus 20% of offline stake"). https://solana.com/upgrades/alpenglow

[42] David, B., Gaži, P., Kiayias, A. and Russell, A. (2018). Ouroboros Praos: an adaptively-secure, semi-synchronous proof-of-stake blockchain. *EUROCRYPT 2018*, LNCS 10821, 66–98.

[43] Badertscher, C., Gaži, P., Kiayias, A., Russell, A. and Zikas, V. (2018). Ouroboros Genesis: composable proof-of-stake blockchains with dynamic availability. *Proceedings of ACM CCS 2018*, 913–930.

[44] Stewart, A. and Kokoris-Kogias, E. (2020). GRANDPA: a Byzantine finality gadget. arXiv:2007.01560.

[45] Everstake (2026). Solana slashing: what validators and delegators need to know (updated October 2026). https://everstake.com/resources/blog/solana-slashing-validators-delegators

---

*Agreement and Its Price, v0.2 draft, 8 December 2026. v0.2 applies the cold read and reference audit: Solana updated for Alpenglow (20% threshold, $5.3bn); the partition gap in Ethereum's slashing bond added from Budish, Lewis-Pye and Roughgarden; the family table corrected for Algorand, Cardano, Avalanche and DAG chains; Eyal–Sirer's threshold stated with γ; Dolev–Strong restated for broadcast; F4 restated. Corrections will be made in place and logged in the series errata.*
