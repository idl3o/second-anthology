---
title: "Who Pays for Security"
subtitle: "An accounting of what blockchains spend on staying honest, who bears it, and what it buys"
series: "The Second Anthology"
part: "I. Foundations"
number: 3
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation, with a literature synthesis"
---

# Who Pays for Security

*An accounting of what blockchains spend on staying honest, who bears it, and what it buys*

The Second Anthology · Paper 3 · v0.2 draft · 8 December 2026

---

## Abstract

Every guarantee a blockchain gives is paid for by someone: by holders through new issuance, by users through fees, by validators through locked capital, by miners through electricity, or by people outside the protocol through law, audit and insurance. This paper builds an accounting of those payments for Bitcoin, Ethereum and Solana as of late 2026, and separates who *receives* a payment from who *bears* it. Three findings follow. First, users pay little for consensus: fees are under 1 per cent of Bitcoin's security payment, about 8 per cent of Ethereum's and about 10 per cent of Solana's; the rest comes from issuance. Second, issuance means different things in different designs. Bitcoin's $8.0 billion a year is consumed as energy and hardware. Of Ethereum's $1.7 billion a year, about $1.0 billion is a transfer from holders who do not stake to those who do, and a third is stakers paying themselves. Of Solana's $1.5 billion, most is stakers paying themselves, because two-thirds of SOL is staked, and only about $0.4 billion is a transfer. Third, what the payment buys differs by orders of magnitude. Bitcoin's creates nothing that can be confiscated. Ethereum's supports a $21.6 billion deposit that a double-signing attack forfeits, about thirteen times the annual payment. Solana's supports $5.3 billion of stake that an attacker must hold but would keep. Above the consensus layer, where in 2025 attackers stole $3.41 billion, mostly through compromised keys at exchanges and in wallets, security is paid by firms, users and courts, not by protocols. The system spends its published security budget on a risk that has not materialised on these chains, and leaves the losses that do occur to be paid privately.

## Plain-language summary

Blockchains have to pay people to keep them honest. This paper asks who actually pays, and what they get. On all three of the largest blockchains, the people sending transactions pay only a small part; most of the money comes from new coins, which dilute everyone who holds the coin. On Bitcoin that money is spent on electricity and machines. On Ethereum it mostly moves from holders who do not lock up their coins to holders who do. On Solana, where most coins are locked up, it mostly goes back to the same people who bear the dilution. The protection bought varies enormously: an attacker who cheated Ethereum by signing two contradictory histories would lose about $21.6 billion, while Bitcoin has no deposit to take at all. Meanwhile, most actual theft happens elsewhere, through stolen keys at exchanges and in personal wallets, where the protocols spend nothing.

---

## 1. The question

Who pays for the security of a blockchain, how much, and what does the payment buy?

The question is old in form. Every system of trust has a budget: courts are paid by taxes, auditors by the firms they audit, banks' safety by depositors' fees and shareholders' capital. What is new about blockchains is that part of the budget is written into the protocol, so it can be measured exactly, and part is not, so it is usually left out. This paper measures the first part on three chains and estimates the size of the second.

The answer matters in three ways. For holders, it says what they are being charged. For designers, it says whether the payment is buying the protection it is credited with. For policy, it says whether the security of a system worth hundreds of billions of dollars can be sustained as its issuance schedules wind down.

## 2. Background

### 2.1 What "security" means here

A blockchain's **consensus security** is the difficulty of making honest participants accept a false or conflicting history: reversing a confirmed payment, or finalising two contradictory records. It is the security the protocol itself pays for.

**Security above consensus** is everything else that can go wrong while consensus works perfectly: a private key stolen from an exchange, a bug in a smart contract, a bridge between chains whose operators are compromised, a user tricked into signing a transaction. The protocol does not pay for any of this.

### 2.2 Ways to pay

- **Issuance** (also called the block subsidy, block reward or inflation): new coins created by the protocol and given to those who produce or validate blocks. It is paid by every holder, because each existing coin becomes a smaller share of the total. This is called **dilution**.
- **Fees**: payments by users to have their transactions included. Some protocols **burn** part of each fee, destroying the coins, which offsets issuance: a burned fee is paid by the user and benefits every holder.
- **Maximal extractable value (MEV)**: profit that block producers can make by choosing the order of transactions, for example by trading ahead of a large order. It is paid by the traders whose orders are reordered. Paper 10 of this series examines it in detail.
- **Stake**: in proof of stake, validators lock coins as a deposit. They are rewarded from issuance and fees, and lose part or all of the deposit (**slashing**) if they provably break the rules.
- **Liquid staking**: services that stake on a holder's behalf and give them a tradable token in return. Holders of such tokens receive staking rewards, so they count as stakers here.
- **Real economic value (REV)**: an industry measure of what users pay a chain in fees and tips, as distinct from issuance.
- **Work**: in proof of work, miners spend electricity and buy specialised machines to compete for the right to produce blocks, and are paid from issuance and fees.

### 2.3 Gross payment, transfer and consumption

Two quantities are easily confused.

- The **gross security payment** is the value the protocol pays to block producers in a year: issuance plus fees plus MEV.
- The **resource cost** is the value of real resources consumed to earn it: electricity, hardware, bandwidth, labour.

In a competitive proof-of-work market, the two are close, because miners enter until their costs approach their revenue [5, 6]. In proof of stake they can be far apart. The main input, locked coins, is not consumed. Its cost to the staker is an **opportunity cost**: the liquidity and other uses given up. That cost is real for the staker, but it is not a resource used up by society in the way electricity is [24]. Where stakers are paid by issuance, the payment divides three ways. Every holder is diluted in proportion to their holding, and stakers receive all the new coins. So the share of issuance equal to the staked share of supply is **stakers paying themselves**: it changes nobody's relative position among stakers. The rest is a **transfer** from holders who do not stake to holders who do. Only the transfer, plus fees, is a net payment by someone other than the recipients.

## 3. State of the art

### 3.1 The design intent

Nakamoto's white paper describes the block reward as the incentive that brings coins into circulation, and anticipates that "once a predetermined number of coins have entered circulation, the incentive can transition entirely to transaction fees" [21]. Bitcoin's issuance halves roughly every four years. In April 2024 the subsidy fell to 3.125 BTC per block, and it will fall to 1.5625 BTC around 2028.

### 3.2 The economics of proof-of-work security

Kroll, Davey and Felten observed in 2013 that Bitcoin's security depends on the continuing participation of miners, whose incentive depends on the coin's value, and described a "Goldfinger" attacker who wants to destroy the system rather than profit within it [16]. Bonneau showed that an attacker need not buy hardware: it may be cheaper to rent hash power or bribe miners [3]. Budish made the cost precise: for the system to be secure against an attacker who could gain V from an attack, the recurring payment to miners must be large relative to V, so the flow cost of security scales with the value at risk. If blockchains secured a large share of the financial system on this model, the annual cost would be very large. Security improves only if the attacker's own capital also loses value, which requires either the system's collapse or the rule of law [5, 6].

On fees, Huberman, Leshno and Moallemi showed that Bitcoin's fees arise from congestion: users pay to be included sooner when blocks are full, so fee revenue depends on demand pressing against a fixed capacity, and no single party sets the price [13]. Easley, O'Hara and Basu traced the rise of fees as mining rewards fell [9]. Carlsten, Kalodner, Weinberg and Narayanan showed that a fee-only Bitcoin is unstable: because fee income per block varies with the time since the last block, miners gain from forking "wealthy" blocks and from leaving fees for the next miner ("undercutting"), and the chain becomes, in the authors' summary, "much less secure because of the mining power wasted" [7].

### 3.3 The economics of proof-of-stake security

Saleh showed that proof of stake can reach consensus without the resource consumption of proof of work, because validators with large holdings bear the cost of any fork through the fall in the coin's value [24]. Budish, Lewis-Pye and Roughgarden showed that proof of stake with slashing can make attacks "expensive in the absence of collapse" under synchronous conditions, something proof of work cannot do, and that no protocol can do so under partial synchrony against an attacker with a third of the stake [4]. Ethereum's issuance is set by a formula that grows with the square root of the amount staked, a design choice intended to let an equilibrium level of staking emerge [8]. Roughgarden analysed Ethereum's EIP-1559 fee rule, under which a base fee set by protocol is burned and only a tip goes to the block producer [23].

### 3.4 Alternatives to falling issuance

Monero adopted a permanent "tail emission" of 0.6 XMR per block at the end of May 2022, so that miners keep an incentive to mine and the fee market can work with a flexible block size [20]. Solana's issuance follows a schedule that began at 8 per cent a year and falls by 15 per cent of itself each year towards a floor of 1.5 per cent [12]. In August 2026 Solana's validators voted, by 67.001 per cent against a two-thirds threshold, to double the rate of decline to 30 per cent a year; as of early December 2026 the change was still awaiting activation [10, 11].

### 3.5 The gap

The literature treats each chain's security budget separately, and almost entirely at the consensus layer. It rarely asks who bears the payment as distinct from who receives it, and it rarely sets the consensus budget beside the losses that occur above it. The investigation does both.

## 4. Investigation

### 4.1 Method

For each chain the accounting uses the most recent cited figures, converted at prices of 7 December 2026: bitcoin $48,284, ether $1,466, SOL $61.41 [22]. Where a source gives a figure in dollars at an earlier price, it is converted back to coins and revalued at the December price. All inputs and computations are in `second-anthology/code/03-who-pays-for-security/budget.py`, and its output is reproduced in Appendix A. Value secured is approximated as the chain's native coin market value plus the dollar stablecoins issued on it. This leaves out other tokens and assets held in applications, so it understates the value at stake on Ethereum and Solana; it is used to compare orders of magnitude.

**Inputs.** Bitcoin: subsidy 3.125 BTC; fees averaged 0.0229 BTC per block in mid-November 2026 [26]; supply about 20.12 million BTC, derived from the issuance schedule. Ethereum: issuance about 1.09 million ETH a year, annualised from the 30 days to 24 November 2026; priority fees and MEV about 5 per cent of issuance; 3,298 ETH burned in the same 30 days; supply 122,247,062 ETH [25]; staked 44,190,774 ETH on 9 November [28], which is 36.15 per cent of that supply (the staking source, on its own supply basis, gives 35.38 per cent); stablecoins issued on Ethereum $128.43 billion [19]. Solana: 434.15 million SOL staked, 68.14 per cent of supply [2]; inflation 3.82 per cent on 1 June 2026 [12], projected to December on the schedule in force; Q3 2026 real economic value (fees and tips) $75.7 million, converted to SOL at the Q3 price implied by the same report ($52.6 billion of stake for a record 441 million SOL, about $119 a coin) [18]; stablecoins issued on Solana $13.31 billion [19].

### 4.2 The payments, and who bears them

| | Bitcoin | Ethereum | Solana |
|---|---|---|---|
| Issuance per year | $7.93bn (0.82% of supply) | $1.60bn (0.89% of supply) | $1.38bn (≈3.5% of supply) |
| Fees and MEV to producers per year | $0.06bn | ≈$0.08bn | ≈$0.16bn |
| Fees burned per year | none | ≈$0.06bn | negligible |
| **Gross security payment (received by producers)** | **$7.99bn** | **$1.68bn** | **≈$1.53bn** |
| Borne by users (fees, MEV, burn) | $0.06bn (0.7%) | $0.14bn (8%) | $0.16bn (10%) |
| Borne by holders who do not stake (net transfer) | n/a | $0.98bn (59%) | $0.44bn (29%) |
| Borne by stakers themselves (self-payment) | n/a | $0.56bn (33%) | $0.94bn (61%) |
| Borne by all holders through dilution | $7.93bn (99.3%) | | |
| Value secured (coin + stablecoins) | $971bn | $308bn | $52bn |
| Gross payment / value secured | 0.82% | 0.55% | 2.9% |

*Status: measured from cited inputs. Ethereum's issuance is checked against the protocol formula: at full participation the maximum is 166.3 × √(staked ETH) ≈ 1.105 million ETH [8]. Solana's issuance is checked against Q3 2026 staker revenue, which annualises to $1.94 billion at Q3 prices; at December prices the two agree in order of magnitude. Solana's fee figure is annualised from one quarter and is the least certain number in the table. On Bitcoin there is no staking, so all holders bear the dilution; miners hold a negligible share.*

### 4.3 What the incidence shows

**Bitcoin.** Every holder bears dilution of 0.82 per cent a year, and miners receive it. Users pay 0.7 per cent of the total in fees. The payment leaves the holders and goes, through miners, to electricity suppliers and hardware makers. In a competitive market most of it is consumed [5, 6].

**Ethereum.** Net of the burn, issuance dilutes holders by 0.86 per cent a year. Stakers hold 36 per cent of ether and receive all of the issuance, so about a third of the gross payment is stakers paying themselves, and about **$0.98 billion a year**, 59 per cent, is a net transfer from those who do not stake. Users pay 8 per cent through fees, MEV and the burn. The resource cost of running validators is small by comparison. The rest of the stakers' cost is the opportunity cost of locked capital, which they bear voluntarily and which is not consumed.

**Solana.** Two-thirds of SOL is staked, so most of the issuance returns to the people it dilutes: about **$0.94 billion a year**, 61 per cent, is stakers paying themselves. The net transfer from non-stakers is about **$0.44 billion**, 29 per cent, and users pay about 10 per cent. A high staked share makes issuance largely circular: it redistributes little and consumes little, while its main real effect is to penalise the third of holders who do not stake.

*Status: derived from §4.2 and the definitions in §2.3.*

### 4.4 What the payment buys

Paper 2 of this series measured what an attacker must commit to break each chain's safety. The essentials are restated here so this paper stands alone.

- **Bitcoin.** Because mining is competitive, the cost of producing hash is close to the revenue it earns. On Budish's model, an attacker who could obtain a majority of the hash rate pays at least roughly the honest miners' revenue for each hour of attack: about **$0.91 million an hour**, which is simply the annual payment spread over the hours of a year [5]. It is a floor, not a market price: no rental market for a majority of Bitcoin's hash exists. A conflicting history is not signed by anyone, so nothing can be confiscated.
- **Ethereum.** A conflicting finalisation by double-signing requires at least a third of the stake to sign both histories, and Ethereum's correlation penalty, whose multiplier of 3 was retained in the 2025 Electra upgrade, then destroys all of it: about **$21.6 billion**, or 7.0 per cent of the value secured [4, 8]. A long network partition can produce conflicting histories without double-signing, and that route is not covered by the deposit [4].
- **Solana.** Since 21 October 2026 Solana's Alpenglow consensus, which replaced its earlier voting protocol, tolerates up to 20 per cent of stake acting maliciously [17]. A fifth of the stake is worth about **$5.3 billion**, 10.2 per cent of value secured, but slashing was not live in any source found, so an attacker keeps it [1].

Set against the payments:

| | Annual payment | What it buys |
|---|---|---|
| Bitcoin | $7.99bn | no forfeitable stock; an attack-cost floor of ≈$0.91m an hour |
| Ethereum | $1.68bn | a $21.6bn deposit forfeited on double-signing, ≈13 × the annual payment |
| Solana | ≈$1.53bn | $5.3bn of stake an attacker must hold but keeps, ≈3.5 × the annual payment |

*Status: derived from §4.2 and the attack prices.*

### 4.5 Above consensus

From January to early December 2025, attackers stole about **$3.41 billion** from crypto services and users, according to Chainalysis. One theft, from the exchange Bybit, took about $1.5 billion. North Korean groups took at least $2.02 billion of the total. In the first quarter, private-key breaches accounted for 88 per cent of the value stolen from centralised services. Some 158,000 thefts from individuals' wallets affected at least 80,000 victims [14].

None of these losses involved breaking consensus. Each chain did exactly what its protocol said: it recorded validly signed transactions. The failures were in who held the keys, how they were stored, and what users were tricked into signing. The cost of preventing them is paid by exchanges, custodians, wallet makers and users, and the cost of failure by the same parties, by insurers where they exist, and by law enforcement. Within days of the theft, Bybit said it had closed the shortfall in its reserves through loans and purchases [15]: the loss was absorbed by the exchange and its lenders, not by any protocol.

For scale only: the 2025 losses, across all chains and at 2025 prices, equal about 30 per cent of the three chains' combined consensus payment of $11.2 billion a year at December 2026 prices. Because coin prices were higher in 2025, the same consensus budget measured at 2025 prices would be larger and the share smaller. The comparison sets a loss beside a cost, which are not the same kind of number; it is meant only to show that the two are of a similar order.

*Status: the losses are established [14]; the comparison is measured, with the scope and date differences stated.*

### 4.6 Findings

**F1. Users pay little for consensus.** Fees, MEV and burns are 0.7 per cent of Bitcoin's security payment, about 8 per cent of Ethereum's and about 10 per cent of Solana's. The rest is issuance. Consensus security is therefore financed like a public good, by dilution of holders, rather than like a service, by those who use it. *Status: measured.*

This matters because the two groups are different people with different interests. A user who sends one payment and leaves benefits from security but pays almost nothing for it. A long-term holder who never transacts, and on proof-of-stake chains does not stake, pays the most. The design works while holders value security enough to accept the dilution, which they do as long as they believe the coin's value depends on it.

**F2. Issuance is consumption in one design, transfer in another, and largely circular in a third.** Bitcoin's $8.0 billion a year is spent on real resources. Ethereum's issuance is mainly a transfer: about $1.0 billion a year from non-stakers to stakers. Solana's is mainly stakers paying themselves, with a transfer of about $0.4 billion. Calling all three "the cost of security" hides the difference. The social cost of proof-of-stake security is far smaller than its gross payment; the social cost of proof-of-work security is close to it. *Status: derived, following [5, 24]; proof-of-stake operating costs are not measured here.*

**F3. What a payment buys depends on whether it creates something forfeitable.** Bitcoin's payment creates no stock that can be confiscated; its deterrent is a flow that must be matched hour by hour. Ethereum's supports a deposit thirteen times the annual payment that is destroyed on a double-signing attack. Solana's supports a stake three and a half times the annual payment that is not destroyed. Per dollar paid, a forfeitable deposit buys far more deterrence than a flow, which is the economic content of Budish, Lewis-Pye and Roughgarden's result [4]. *Status: derived.*

**F4. Bitcoin's budget is scheduled to halve, and nothing scheduled replaces it.** At constant price and fees, the 2028 halving cuts Bitcoin's gross payment from $8.0 billion to about $4.0 billion, from 0.82 to 0.41 per cent of value secured. To restore it at constant price, fees would have to rise about seventyfold; alternatively the price must double, or the issuance schedule must change, as Monero's did [20]. Carlsten and colleagues' result suggests that the fee route has its own instability [7]. *Status: measured for the arithmetic; the options are established; which will occur is not predicted.*

**F5. The published security budget is not where the losses are.** Consensus has not been broken on any of the three chains. Meanwhile $3.41 billion was stolen in 2025 at layers the protocols do not pay for. The consensus budget is a precondition for everything above it, since nothing is safe on a chain that can be rewritten. But the marginal dollar of consensus security buys protection against an attack that is not occurring, while the losses that are occurring are paid for privately and unevenly. *Status: established losses; the claim about the marginal dollar is a judgement.*

### 4.7 A borrowed layer underneath

One more layer is paid for by no one in the accounting: the cryptography. Every signature, every hash and every proof on these chains rests on mathematical problems believed to be hard. Nobody on the chain pays for that belief. It is supplied by decades of public research and by standards bodies, a public good the systems borrow without charge. The bill is deferred, not cancelled: a large enough quantum computer would break the signature schemes all three chains use, and the migration to new schemes, which paper 19 examines, will be paid for by the chains, their developers and their users at a time not of their choosing.

The first anthology of this project began from exactly this distinction. Its founding rule was to ask of every security property whether its staked quantity was *derived* from the system or *borrowed* from outside it, and one of its later papers, *Borrowed Hardness*, applied the rule to cryptography and found that the quantum adversary "reveals which of the program's hardnesses were borrowed" [29]. The accounting here applies the same question to money: the consensus payment is derived from the system's own issuance, while the cryptography and the protection above consensus are borrowed from outside it.

## 5. The four lenses

### 5.1 Technical

The technical facts that drive the accounting are few. Bitcoin's issuance is fixed by schedule and its block size is limited, so fees depend on congestion [13]. Ethereum's issuance grows with the square root of stake, so it adjusts to participation, and its base fee is burned [8, 23]. Solana's issuance falls on a schedule that governance has now voted to steepen [10, 12]. The protocols say who receives payments with precision. They say nothing about losses above consensus, which are determined by how keys are held and what contracts and interfaces do.

### 5.2 Economic

Three economic patterns stand out. Consensus security is financed by a tax on holders, which makes it a public good with a free-rider problem: users benefit without paying [27]. Proof-of-stake payments redistribute among holders and reward those who stake, which over time increases the share held by stakers and by the large services that stake on behalf of others. And the cheapest place to buy more total security is probably not consensus but key management and contract review, where a dollar may prevent far more loss; that is a judgement this accounting supports but does not prove.

### 5.3 Institutional

Above consensus, security is institutional. Exchanges are regulated, audited and sued; custodians hold licences; thefts by state-backed groups are pursued, when they are, by governments. The 2025 figures show that institutions and private firms carry most of the actual security burden of the system, while the protocols' own budgets address a risk that has not materialised on these chains. Changes to issuance, which reallocate billions of dollars a year among holders, are themselves governance decisions. Solana's 2026 vote passed by a third of a percentage point [10]. Bitcoin has no formal process for such a change and has never made one.

### 5.4 Human and ecological

Bitcoin's payment is consumed largely as electricity, about $8 billion a year of miner revenue, much of which pays for energy. Paper 25 measures that footprint. Proof of stake replaces that consumption with a transfer among holders, which removes most of the ecological cost but concentrates rewards with those who can afford to lock capital. The people who bear most of the actual losses, victims of wallet theft and exchange failures, are mostly small holders who are not part of either budget.

## 6. Synthesis

Blockchains publish one part of their security budget and hide the rest. The published part, the consensus payment, is about $11 billion a year across Bitcoin, Ethereum and Solana, and users pay only a small share of it. On Bitcoin it is consumed as electricity and hardware and creates nothing an attacker could lose. On Ethereum it is mainly a transfer from non-stakers to stakers and supports a $21.6 billion deposit forfeited on double-signing. On Solana it is mainly stakers paying themselves and supports $5.3 billion of stake that the protocol does not confiscate. The unpublished part, the cost of protecting keys, contracts and users, is borne by firms, individuals, lenders and courts, and the losses there were about $3.4 billion in 2025.

The accounting supports four conclusions with confidence: users pay little of the consensus budget; issuance is consumption under proof of work and largely transfer or self-payment under proof of stake; forfeitable deposits buy far more deterrence per dollar than flows; and Bitcoin's scheduled budget halves in 2028 with nothing scheduled to replace it. It supports with moderate confidence the conclusion that the marginal security dollar would buy more above consensus than within it. It does not support any prediction of how Bitcoin's fee transition will resolve.

## 7. The strongest case against

**The argument.** This accounting misreads the purpose of the consensus budget. Consensus security is a deterrent; its success is measured by attacks that do not happen, and the absence of consensus attacks on these chains is the budget working, not evidence that it is wasted. Moreover, Bitcoin's payment is not a "tax" on holders in any meaningful sense, because the issuance schedule was public from the start and is priced in; holders bought knowing it. And treating proof-of-stake rewards as transfers ignores that stakers bear real risks, including slashing, illiquidity and the operational risk of running validators, which the rewards compensate. Finally, comparing the 2025 theft total with consensus payments compares a loss with a cost, which are not the same kind of number.

**The answer.** The first point is right, and F5 is worded to respect it: the consensus budget is a precondition, and the claim about the marginal dollar is labelled a judgement. What the accounting shows is not that the budget is wasted but that it addresses one risk among several, and that the others are unbudgeted. The second point is conceded in part: an anticipated tax is still a tax in incidence, since holders bear the dilution, but it is not a surprise, and its effect on price may already be reflected. The third point is consistent with F2: stakers' risks are real costs to them, and the rewards compensate them; the point is that society does not consume resources to provide those risks in the way it consumes electricity to provide hash. The fourth point is correct, and the comparison in §4.5 is presented only for scale.

**What is conceded.** "Value secured" is a rough measure. Ethereum and Solana secure many assets not counted here, so their ratios of payment to value secured are overstated, and their deposit-to-value ratios are understated.

## 8. What would change the conclusion

- **A sustained rise in fees to a large share of any chain's payment.** That would weaken F1 for that chain.
- **A fall in Solana's staked share**, which would turn more of its issuance from self-payment into transfer and change F2.
- **A consensus attack on any of the three chains.** That would show the consensus budget to be too small, and would weaken F5.
- **Evidence that proof-of-stake operating costs are a large share of rewards.** That would weaken F2.
- **A change to Bitcoin's issuance schedule**, which would alter F4.
- **Live slashing on Solana**, which would move Solana's row in §4.4 from recoverable to forfeited.

## 9. What is declined

- **That consensus security spending is wasted.** It is a precondition for everything else.
- **That the numbers are precise.** They are annualised from short windows and converted at one day's prices.
- **That holders are treated unfairly.** The dilution is disclosed. The paper describes who pays, not whether they should.
- **That the 2025 theft figure is complete.** It is Chainalysis's count of identified thefts. Fraud and scams, which are larger, are a different category and are not counted here.
- **Any forecast of prices or fees.**

---

## Related papers in this series

Paper 2 (*Agreement and Its Price*) derives the attack prices in §4.4. Paper 8 (*Monetary Policy by Code*) models F4 forward. Paper 10 (*The Order of Things*) examines MEV. Paper 17 (*Borrowed Security*) applies the accounting to restaking. Paper 19 (*The Quantum Migration*) prices the borrowed cryptographic layer of §4.7. Paper 20 (*When Code Is the Contract*) and paper 18 (*Crossing Between Chains*) examine the layers above consensus. Paper 25 (*The Physical Footprint*) measures the energy side.

## Appendix A. Computation

Script: `second-anthology/code/03-who-pays-for-security/budget.py`. Output (`output.txt`):

```
BITCOIN
  issuance $7.93bn/yr (0.82% of supply); fees $0.06bn/yr; gross $7.99bn
  paid by holders (dilution) 99.27%, by users (fees) 0.73%
  value secured (market value) $971.47bn; gross / value = 0.82%
  after 2028 halving, same price & fees: gross $4.02bn = 0.41% of value; fees needed to restore gross: x69
ETHEREUM
  issuance $1.60bn/yr (0.89% of supply); check 166.3*sqrt(S) = 1.105m ETH
  priority fees + MEV ~$0.08bn/yr; base-fee burn ~$0.06bn/yr; gross to stakers $1.68bn
  staked share 36.15%; net issuance 0.86% of supply
  NET INCIDENCE of gross $1.68bn: users (fees+MEV+burn) $0.14bn (8.27%); non-stakers $0.98bn (58.57%); stakers' self-payment $0.56bn (33.16%)
  value secured: market value $179.21bn + stablecoins $128.43bn = $307.64bn; gross / value = 0.55%
  slashable at 1/3 of stake: $21.59bn = 7.02% of value secured
SOLANA
  supply ~637m SOL; inflation ~3.52% (Dec 2026, old schedule); issuance at Dec price $1.38bn/yr
  cross-check: Q3 2026 staker revenue x 98% issuance, annualised at Q3 prices = $1.94bn/yr
  implied Q3 SOL price $119.27; fees + tips (REV) in SOL annualised, at Dec price: $0.16bn/yr
  NET INCIDENCE of gross $1.53bn: users $0.16bn (10.16%); non-stakers $0.44bn (28.62%); stakers' self-payment $0.94bn (61.21%)
  value secured: market value $39.13bn + stablecoins $13.31bn = $52.44bn; gross / value = 2.93%
  stake at threshold / gross payment: ETH 12.9x, SOL 3.5x
  20% of stake (Alpenglow threshold): $5.33bn = 10.17% of value secured; not slashable
TOTAL
  gross consensus security payments, three chains: $11.20bn/yr; of which Bitcoin 71.33%
  funds stolen in 2025 (Chainalysis, all chains, above consensus): $3.41bn = 30.45% of the three chains' consensus spend
```

Derived inputs: Bitcoin supply ≈ 19.69 million at the April 2024 halving plus 450 BTC a day for about 961 days. Solana supply = staked / 0.6814. Solana's December inflation = 3.82% × 0.85^0.5, half a year of the old schedule's 15 per cent annual decline. Net incidence: non-stakers bear (issuance − burn) × (1 − staked share); stakers bear (issuance − burn) × staked share; users bear fees, MEV and burn. Solana's fees are converted from Q3 dollars to SOL at the implied Q3 price ($52.6bn ÷ 441m SOL) and revalued at the December price.

## Claim status summary

| Claim | Status |
|---|---|
| Payments, incidence shares and ratios in §4.2 | measured from cited inputs |
| Net incidence: self-payment versus transfer (§4.3) | derived |
| What the payment buys (§4.4) | derived from attack prices; underlying results established [4, 5] |
| 2025 losses above consensus | established [14] |
| F1: users pay little | measured |
| F2: consumption, transfer, self-payment | derived, following [5, 24] |
| F3: forfeitable deposits buy more deterrence per dollar | derived |
| F4: Bitcoin's budget halves in 2028 | measured arithmetic; options established |
| F5: spending is not where the losses are | established losses; comparison measured; marginal claim a judgement |

## References

[1] Anza (2024–2025). SIMD-0204 and SIMD-0212: the first steps to slashing on Solana. https://www.anza.xyz/blog/simd-0204-the-first-step-to-slashing-on-solana ; https://anza.xyz/blog/simd-0212-slashing-on-solana

[2] Bitcoinist (2026). Solana staking holds near 69% even as SOL price crashes, 15 November 2026 (434.15 million SOL staked, 68.14% of supply, 8 November 2026). https://bitcoinist.com/solana-staking-holds-near-69-even-as-sol-price-crashes-to-67-on-breakpoint-day

[3] Bonneau, J. (2016). Why buy when you can rent? Bribery attacks on Bitcoin-style consensus. *Financial Cryptography 2016 Workshops*, LNCS 9604, 19–26.

[4] Budish, E., Lewis-Pye, A. and Roughgarden, T. (2024). The economic limits of permissionless consensus. arXiv:2405.09173.

[5] Budish, E. (2025). Trust at scale: the economic limits of cryptocurrencies and blockchains. *Quarterly Journal of Economics* 140(1), 1–62.

[6] Budish, E. (2018). *The Economic Limits of Bitcoin and the Blockchain.* NBER Working Paper 24717.

[7] Carlsten, M., Kalodner, H., Weinberg, S. M. and Narayanan, A. (2016). On the instability of Bitcoin without the block reward. *Proceedings of ACM CCS 2016*, 154–167. Quoted from the authors' summary: https://blog.citp.princeton.edu/2016/10/21/bitcoin-is-unstable-without-the-block-reward/

[8] Edgington, B. *Upgrading Ethereum*, Part 2: Issuance (max annual issuance 940.8659 × √N for N validators). https://eth2book.info/latest/part2/incentives/issuance/ ; Ethereum consensus specifications, `process_slashings` (Bellatrix and Electra; proportional slashing multiplier 3). https://github.com/ethereum/consensus-specs

[9] Easley, D., O'Hara, M. and Basu, S. (2019). From mining to markets: the evolution of bitcoin transaction fees. *Journal of Financial Economics* 134(1), 91–109.

[10] Devrels (2026). SGP-0002: vote passed, SIMD-0550 still to activate (vote closed 28 August 2026, 67.001% in favour). https://devrels.xyz/articles/solana-double-disinflation-simd-0550

[11] Coindoo (2026). Solana has 9 new features waiting to be switched on, 7 December 2026 (SIMD-0550 pending activation). https://coindoo.com/solana-has-9-new-features-waiting-to-be-switched-on/

[12] Helius (2026). SIMD-550: Solana disinflation (inflation 3.82% at 1 June 2026; schedule 8% initial, −15% a year, 1.5% terminal), 16 June 2026. https://helius.dev/blog/simd-550-solana-disinflation

[13] Huberman, G., Leshno, J. D. and Moallemi, C. (2021). Monopoly without a monopolist: an economic analysis of the Bitcoin payment system. *Review of Economic Studies* 88(6), 3011–3040.

[14] The Block (2025). Crypto hacks hit $3.4 billion in 2025, attacks on individual wallets rise: Chainalysis, 18 December 2025. https://www.theblock.co/news/regulation/2025-12-18-crypto-hack-2025-chainalysis-382477

[15] The Block (2025). Bybit CEO says exchange has closed shortfall in ETH reserves, plans to release audited proof-of-reserves report, 24 February 2025. https://www.theblock.co/news/markets/2025-02-24-bybit-ceo-says-exchange-has-closed-shortfall-in-eth-reserves-plans-to-release-audited-por-report-342896

[16] Kroll, J. A., Davey, I. C. and Felten, E. W. (2013). The economics of Bitcoin mining, or Bitcoin in the presence of adversaries. *Workshop on the Economics of Information Security (WEIS) 2013*.

[17] Solana Foundation. *Alpenglow* (live on mainnet from epoch 1064, 21 October 2026). https://solana.com/upgrades/alpenglow

[18] Blockworks Research (2026). *Solana Token Holder Report, Q3 2026* (REV $75.7m; staker revenue $495.0m; issuance ≈98% of staker revenue). https://blockworks.com/api/investor-report/solana-token-holder-report-q3-2026/summary

[19] Castle Labs (2026). Stablecoin chains compared (DefiLlama data, updated 8 December 2026: Ethereum $128.43bn, Solana $13.31bn). https://castlelabs.io/research/stablecoin-chains

[20] Monero Project. *Moneropedia: tail emission* (0.6 XMR per block from the end of May 2022). https://getmonero.org/resources/moneropedia/tail-emission.html

[21] Nakamoto, S. (2008). *Bitcoin: A Peer-to-Peer Electronic Cash System*, §6. https://bitcoin.org/bitcoin.pdf

[22] Cryptoticker (2026). Crypto market December 7, 2026 (CoinGecko prices). https://cryptoticker.io/en/crypto-market-december-7-2026/

[23] Roughgarden, T. (2021). Transaction fee mechanism design for the Ethereum blockchain: an economic analysis of EIP-1559. arXiv:2012.00854.

[24] Saleh, F. (2021). Blockchain without waste: proof-of-stake. *Review of Financial Studies* 34(3), 1156–1190.

[25] stake.fish (2026). ETH real yield 2026: staking rewards vs supply growth, 24 November 2026. https://blog.stake.fish/eth-real-yield-supply-growth/

[26] CryptoSlate (2026). Bitcoin miners face a new profitability cliff as difficulty heads for an 8.5% jump (Luxor fee data, 16 November 2026). https://cryptoslate.com/bitcoin-miners-face-shrinking-revenue-and-tighter-electricity-margins-as-a-projected-difficulty-increase-threatens-less-efficient-machines/

[27] Samuelson, P. A. (1954). The pure theory of public expenditure. *Review of Economics and Statistics* 36(4), 387–389.

[28] TokenPost (2026). Staking weekly: ether staked reaches 44.19 million ETH, 16 November 2026. https://www.tokenpost.com/news/investing/58350

[29] *Borrowed Hardness* (2026). Derivation of Value anthology (the first anthology of this project; held in the project's files, not published). `anthology-2/dov-papers/borrowed-hardness.md`.

---

*Who Pays for Security, v0.2 draft, 8 December 2026. v0.2 applies the cold read and reference audit: incidence restated net of stakers' self-payment and of the burn, which reverses the reading for Solana; Solana's fees revalued at December prices; the Bitcoin hourly figure described as a floor rather than a rental price; the scope and date differences in the theft comparison stated. Corrections will be made in place and logged in the series errata.*
