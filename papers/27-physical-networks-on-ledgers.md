---
title: "Physical Networks on Ledgers"
subtitle: "What token rewards buy when the thing to be built is a radio network, a disk farm or a GPU pool, how a ledger can know it was built, and what the payments show"
series: "The Second Anthology"
part: "V. Society, environment and law"
number: 27
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (incentive against paid service, verification and self-dealing bounds), with a literature synthesis"
---

# Physical Networks on Ledgers

*What token rewards buy when the thing to be built is a radio network, a disk farm or a GPU pool, how a ledger can know it was built, and what the payments show*

The Second Anthology · Paper 27 · v0.2 draft · 8 December 2026

---

## Abstract

Decentralised physical infrastructure networks, or DePIN, use newly issued tokens to pay strangers to install and run physical equipment (wireless hotspots, hard disks, GPS base stations, graphics cards), on the promise that paying customers will follow. This paper asks what such rewards buy, how a ledger can know that what it pays for exists, and what the payment record of the largest networks shows in late 2026. It compares issuance with paid service. In the third quarter of 2026 Helium issued 2.6 million HNT to network participants, worth about $0.4 to $0.65 million, against $718,000 of paid data, and a further 11.0 million HNT, most of it to an operations vault; payments for data fell 79 per cent from the second quarter while active access points rose 33 per cent. Filecoin's block rewards, about 21 million FIL a year, are worth about $18 million at December prices, 132 times the $138,000 annual run rate of payments on its new on-chain payment rail; its raw capacity fell from 3.0 EiB in late 2025 to about 1.3 EiB. The sector as a whole earned about $72 million of on-chain revenue in 2025 against a market value near $10 billion. Three results follow. First, the ratio of paid service to issuance, often read as a sign of health, is a function of the token price, and can approach balance because the price has collapsed (Proposition 1). Second, a reward for a physical claim is safe only when it is smaller than the cost of faking the claim plus the expected penalty; the history of location spoofing on Helium and of the reward multiplier on Filecoin shows the bound failing when rewards were set in tokens and verification was weak (Proposition 2). Third, the strongest verification available is a payment by an independent customer, but rewarding paid usage creates a new attack: when a dollar of payment earns more in rewards than the part of that dollar the payer does not get back, paying oneself is profitable (Proposition 3). Burn designs resist this, because the whole dollar is destroyed; designs that pass payment to the supplier do not. Helium's rewards per paid gigabyte stayed below the burn threshold for a carrier, though the margin narrowed from about 3.5 times to under 2 times between the two quarters, and its defence against deployers who are also subscribers is the carrier's metering. Filecoin's new service rewards, introduced in October 2026, pass payment to the provider and raise the service share in permanent steps when quarterly volume passes fixed targets; at December prices each early step is worth tens of dollars a quarter per dollar of target volume, so the design relies on a governance body to detect circular payments. The networks are converging on one design: tie rewards to paid demand. That is a retreat from the founding claim that tokens could pay for infrastructure ahead of demand, and it turns each network into an ordinary service business with a token rebate attached.

## Plain-language summary

Some blockchain projects try to build real-world infrastructure, such as mobile coverage or file storage, by paying the people who supply the equipment in a new cryptocurrency instead of in money. The idea is that the coins pay for the build-out and customers arrive later. This paper checks what happened. In the networks it examines, the coins paid out are worth much more than what customers pay, in one case more than a hundred times more. Where the two look closer, it is often because the coin's price has fallen, not because customers arrived. The paper also asks how a blockchain can know that a hotspot or a hard disk really exists and does useful work. Early networks were cheated by people who faked locations or stored useless data, because the reward for faking was larger than the cost. The most reliable proof that equipment does useful work is that someone independent pays for it. So the networks are now moving to pay rewards only for paid use. But that creates a new risk: if the reward for paying is larger than what the payer actually loses by paying, people can pay themselves and pocket the difference. Networks that destroy the payment are protected; networks that pass it on to the supplier have to rely on someone checking who is paying whom. The paper measures this for two networks: one is protected for now, and the other depends on such checks.

## 1. The question

What does a token reward buy when the thing to be built is physical, how can a ledger know that it was built, and what does the payment record show?

Earlier papers in this series looked at blockchains as records. Paper 13 (*The Problem of Outside Truth*) examined how a ledger learns facts about the world through oracles, and found that most losses came from attackers who moved the fact being reported rather than from dishonest reporters. Paper 25 (*The Physical Footprint*) examined what blockchains consume. This paper examines blockchains that try to build things: networks that pay tokens to people who install radios, disks, satellite-positioning receivers or graphics processors, and that sell the resulting service to customers.

The idea has a simple appeal. Infrastructure has high fixed costs and pays back slowly. A telecommunications company raises capital, builds towers, and recovers the cost from subscribers over decades. A DePIN instead issues tokens to whoever builds, so that the builders, not a company, bear the capital cost, and are compensated by tokens whose value is supposed to rise as customers pay for service. If it works, the network is built faster and owned more widely. If it does not, holders have paid, through dilution, for equipment that nobody uses, or for equipment that does not exist.

The paper proceeds as follows. Section 2 gives the mechanism and terms. Section 3 surveys the state of the art. Section 4 is the investigation: paid service against issuance for Helium and Filecoin, a proposition on what the ratio measures, a bound on when faking pays, a bound on when paying oneself pays, and the capacity record. Sections 5 to 9 give the four lenses, the synthesis, the strongest case against, what would change the conclusion, and what is declined.

## 2. Background

### 2.1 The mechanism

A DePIN has five parts [2]. There is a **supply side**: people who install and operate equipment. There is a **demand side**: customers who pay for the service the equipment provides. There is a **token** issued on a schedule to the supply side as rewards. There is a **verification** process that decides which suppliers have earned rewards, usually by checking a proof that the equipment exists, is where it claims to be, and works. And there is a **payment rail** through which customers pay, often by buying and destroying tokens (a "burn"), so that demand creates buying pressure that offsets issuance.

The last element has a common form, the burn-and-mint design. Customers pay a fixed price in dollars by burning the dollar-equivalent of tokens at the market price, and suppliers are paid from a separate issuance schedule. Helium's data credits work this way: data credits are created by burning HNT and are spent on data at a fixed dollar price. Render's network adopted the same model in its proposal RNP-001, under which "$5 worth of RNDR" is burned "to produce 5 Render Credits" [25]. The appeal is that if burns exceed issuance, the supply of tokens shrinks.

### 2.2 Why tokens rather than money

Cong, Li and Wang model a platform whose token is both its means of payment and an asset whose price reflects expected future adoption [8]. Early adopters accept tokens because they expect the price to rise as the network grows, and so the token lets a platform pay for growth with claims on its own future. In a DePIN, the token pays suppliers before customers arrive, and its price is the market's estimate of whether they will. The model makes two predictions that this paper tests: the token subsidy should be large relative to revenue early on, and should shrink as revenue grows.

### 2.3 Terms used below

- **Issuance.** New tokens created and distributed in a period.
- **Paid service.** What customers pay for the network's service, measured in dollars. On Helium, data credits settled; on Filecoin, payments through the Filecoin Pay rail; on Render, tokens burned for rendering credits.
- **Coverage ratio.** In this paper, paid service divided by the dollar value of issuance in the same period. A ratio of one means customers pay as much as suppliers are paid in new tokens.
- **Proof of coverage.** Helium's original method of checking that a hotspot is where it claims to be, by having other hotspots report ("witness") its radio transmissions.
- **Proof of replication (PoRep).** A cryptographic proof that a storage provider holds a unique, retrievable copy of particular data [16].
- **Self-dealing.** Paying for one's own service in order to collect rewards tied to payment.

## 3. State of the art

### 3.1 Helium

Helium launched as a long-range, low-power radio network for Internet-of-Things devices, with hotspots rewarded in HNT for providing coverage, verified by proof of coverage. A measurement study presented at the Internet Measurement Conference in 2021 found the network deployed mainly in the United States, Europe and China, owned mostly by people with one or two hotspots, with more than half of connected hotspots relayed because they sat behind firewalls; an indoor test with a device in the same room as a hotspot delivered only 73 per cent of packets, and a simple 300-metre coverage model did not match measured coverage [26].

Rewards for coverage invited faked coverage. In March 2022 RAKwireless, a hotspot maker, reported that “almost all gaming revolves around the practice of spoofing”, chiefly false location assertions (for example, several hotspots in one room asserting different locations), and quoted Helium's chief executive on the use of attenuator and resistor networks; it described gaming as costing legitimate hosts thousands of HNT a month [24]. Because rewards per period were fixed, every reward to a fake was taken from an honest host. In January 2022, after a community vote, Helium Inc. (later Nova Labs) began maintaining a denylist of hotspots that challengers would ignore [24]; the published list is signed by a multisignature group, and its detection method may be kept private so as not to teach evasion [18].

Helium has since moved its weight to mobile data. Helium Mobile, launched in 2023, offloads subscribers' traffic onto community-run Wi-Fi and cellular access points, and in June 2026 it was acquired by Noble Mobile [5]. Helium reports more than 55,000 active access points, about 3.4 million daily active users in the first quarter of 2026 and about 128 TB of data a day in May 2026 [17]; the tokenholder report gives lower third-quarter figures, 2.26 million average daily users and about 76 TB a day of rewarded data [3]. An independent tokenholder report for the third quarter of 2026, prepared by Blockworks Advisory and funded by Nova Labs, gives the figures used in section 4: data credits settled, HNT issued and burned, rewarded data, access points, and rewards per rewardable gigabyte [3]. The last of these matters: Helium now pays deployers per gigabyte of data that a paying carrier routes through their access points.

### 3.2 Filecoin

Filecoin, described in Protocol Labs' 2017 white paper [23], pays storage providers in FIL for committing disk capacity, and verifies storage with proofs of replication and of continued storage over time [16]. Fisch's analysis of PoReps notes that they prove a unique copy is held but cannot by themselves guarantee redundant storage [16].

Committed capacity alone earned little demand, so Filecoin introduced Filecoin Plus, which gave a tenfold reward multiplier to storage of "verified" client data, with verification by human allocators granting a quota called DataCap. By August 2023 Fil+ storage had grown from under 1 per cent to about 90 per cent of raw-byte power, and CryptoEconLab, Filecoin's economics research group, acknowledged that it "has led to some abuse," including failures to store redundant copies and to support retrieval [19]. Network capacity peaked and then shrank: Messari's report for the third quarter of 2025 gave 3.0 EiB of capacity and 36 per cent utilisation [22]. In October 2026 Blockworks Intel, in a report commissioned by Filecoin, gave raw capacity of about 1.3 EiB [4].

Two changes took effect in October 2026. On 15 October, the vesting of tokens to Protocol Labs and the Filecoin Foundation ended, removing about 66.7 million FIL a year from the issuance schedule and leaving block rewards of about 21 million FIL a year [4, 20]. On 19 October, an upgrade called Solstice (FIP-0118) deprecated Fil+, gave every new sector the tenfold multiplier without allocator approval, and split block rewards into a consensus share, beginning at 95 per cent, and a service share, beginning at 5 per cent, paid to registered "service orchestrators" according to verified payment volume on Filecoin Pay [14, 15]. The service share can rise in steps of 5 percentage points, to a maximum of 50 per cent, only when quarterly payment volume meets dollar targets, and any unearned share is burned [4, 10, 14]. Coverage of the change described Fil+ as prone to governance problems and exploitation, and the new design as replacing allocator sign-off with on-chain payment volume [10]. Filecoin Pay's annualised run rate rose from $663 in January 2026 to about $59,000 at the end of August, across 119 payers [20], and to about $138,000 by 17 October, across 149 payers [4].

### 3.3 Render, GEODNET and the sector

Render pays GPU operators to render images and, increasingly, to run machine-learning work. Its burn-and-mint revenue, the dollar value of tokens burned by customers, was about $2.65 million over the trailing year as recorded by DefiLlama [13]; reporting in June 2026 described about 5,600 active nodes and burns up 279 per cent year on year [11]. GEODNET pays operators of satellite-positioning reference stations used for centimetre-level positioning; it reported more than 22,000 stations in 174 countries and $2.8 million of revenue in the third quarter of 2026, with about 80 per cent reportedly used to buy and burn its token [9]. Messari's *State of DePIN 2025*, as reported by Decrypt, estimated the sector's 2025 on-chain revenue at about $72 million against a circulating market value of about $10 billion, with tokens launched between 2018 and 2022 trading 94 to 99 per cent below their peaks and leading revenue-generating networks valued at 10 to 25 times revenue [12].

### 3.4 Academic work

Ballandies and colleagues proposed a taxonomy of DePIN along three dimensions, distributed ledger, cryptoeconomic design and physical infrastructure network, and mapped how token mechanisms depend on hardware and verification choices [2]. Lin and colleagues surveyed the sector's growth from 2023 to 2024 and its challenges of scalability, interoperability and regulation [21]. The economics of tokens as adoption subsidies is developed by Cong, Li and Wang [8]. The cryptography of storage proofs is well developed [16]; the verification of location, coverage and physical delivery is not, and most of what is known about it comes from the networks' own incident histories [18, 24].

### 3.5 The gap

The literature describes DePIN designs and reports their revenue, but rarely sets revenue against issuance in a common unit, rarely asks what that ratio measures, and has no general account of when a physical reward can be faked or self-dealt. This paper supplies all three.

## 4. Investigation

All figures come from `code/27-physical-networks/depin.py`; its output is in Appendix A. Token prices: HNT about $0.19 in early December 2026, with an all-time low of $0.167 on 14 August 2026 [7]; FIL about $0.87 [6]. Both price pages are undated snapshots taken in the first week of December 2026. Where a quarterly average price is needed for Helium, it is derived from the report itself: data credits settled in dollars divided by HNT burned to create them, which gives about $0.77 for the second quarter and $0.24 for the third [3]. *Status: derived; data credits settled in a quarter need not equal those created by that quarter's burns, so the implied price is approximate.*

### 4.1 Paid service against issuance

*Table 1. Helium, second and third quarters of 2026 [3].*

| | Q2 2026 | Q3 2026 | Change |
|---|---|---|---|
| Data credits settled (paid service) | $3.35m | $0.718m | −79% |
| HNT issued to network participants | 2.02m | 2.60m | +29% |
| HNT issued in total (incl. vault and community seats) | 2.02m | 13.58m | |
| Rewarded mobile data | 8,780 TB | 6,977 TB | −21% |
| Access points at active sites (end of quarter) | ≈40,100 | ≈53,300 | +33% |
| Deployer reward per rewardable GB | 0.143 HNT | 0.255 HNT | +78% |
| Implied average HNT price | $0.77 | $0.24 | −68% |
| Participant issuance at implied price | $1.55m | $0.63m | |
| **Coverage ratio (paid service ÷ participant issuance)** | **2.2** | **1.1** | |
| Coverage ratio including the operations vault | 2.2 | 0.22 | |

*Status: measured from the cited report; the implied prices are derived.* Because the implied price is data credits divided by HNT burned, the coverage ratio at that price reduces to HNT burned divided by HNT issued to participants (4.38/2.02 and 2.98/2.60). It is a ratio of token flows, and says nothing about dollars until a price is chosen; section 4.2 shows why that matters. On these figures, more HNT was burned than issued to participants in both quarters. But the third quarter's figures move in the wrong directions for a network approaching self-sufficiency: paid service fell by four-fifths, rewarded data by a fifth, while access points grew by a third and the reward per gigabyte nearly doubled in HNT. Paid service per rewarded gigabyte fell from about $0.38 to about $0.10. The report notes that Helium Mobile's rewarded traffic moved under the main carrier's payer account during the period and that carrier reward multipliers are set commercially [3], which may account for part of the change; it gives no reconciliation. Of the 10.98 million HNT issued beyond participant rewards in the third quarter, 10.84 million went to an operations and growth vault and about 137,000 to community seats [3]. The vault issuance in the third quarter accompanied a change that raised the token's effective maximum supply from about 206 million to about 347 million [3].

*Table 2. Filecoin, annualised, at December 2026 prices [4, 6, 20].*

| | Value |
|---|---|
| Block rewards (≈21m FIL a year) | ≈$18.3m |
| Vesting to Protocol Labs and the Foundation, until 15 Oct 2026 (66.7m FIL a year) | ≈$58.0m |
| Filecoin Pay run rate, 17 Oct 2026 | $138,000 |
| **Coverage ratio, block rewards only** | **≈1/132** |
| Coverage ratio including vesting (before 15 Oct) | ≈1/553 |
| Raw capacity | ≈1.3 EiB (Messari gave 3.0 EiB of capacity in Q3 2025, not labelled raw) |
| Block rewards per TiB-month of raw capacity | ≈$1.12 |
| Price of Filecoin's warm storage product | $2.50 per TiB-month |
| Amazon S3 Standard; S3 Glacier Deep Archive | ≈$23.55; ≈$1.01 per TiB-month [1] |

*Status: measured from cited inputs.* Filecoin Pay is a new rail, and storage paid off-chain or through older deal mechanisms is not in it, so the on-chain figure is a lower bound on paid service. Even so, the gap is two orders of magnitude. *Status: derived from cited inputs.* Measured another way: if every byte of raw capacity were sold at Filecoin's own warm-storage price, revenue would be about $41 million a year; the Filecoin Pay run rate corresponds to about a third of one per cent of that. And at December prices the block reward alone pays about $1.12 per TiB-month of capacity, close to the price at which Amazon sells its coldest archival storage. At those prices, token issuance pays for disk capacity at roughly the market price of the cheapest storage there is, without the customers.

Render's trailing-year burns of $2.65 million [13] and GEODNET's $2.8 million quarter [9] are the clearest revenue in the sector after Helium, but the sources found give no comparable figure for those networks' issuance, so no coverage ratio is computed for them. The sector's 2025 on-chain revenue of $72 million against a $10 billion market value [12] is a price-to-revenue multiple of about 140.

### 4.2 What the coverage ratio measures

**Proposition 1 (the price clears the ratio).** *If issuance is fixed in tokens and paid service is priced in dollars, the coverage ratio D/(I·p) falls as the token price p rises and rises as it falls. A network can approach or pass a coverage ratio of one because its token price has fallen, with no growth in paid service.*

*Argument.* Paid service D is set in dollars by customers. Issuance I is set in tokens by the schedule. The dollar cost of issuance is I·p. *Status: derived; it is an identity once issuance and prices are fixed in different units.*

The proposition is elementary but changes how the record should be read. Helium's coverage ratio was 2.2 in the second quarter and 1.1 in the third on implied prices, but at the second quarter's price the third quarter's ratio would have been 0.36: the decline in the token price did more to hold the ratio near one than paid service did. *Status: derived; the attribution is a judgement.* A DePIN whose ratio rises while its price falls is not becoming self-sustaining; its suppliers are being paid less in real terms. Whether they keep supplying depends on whether the reduced real reward still covers their costs. Filecoin's capacity, which fell from 3.0 EiB in late 2025 to about 1.3 EiB of raw capacity in October 2026 as the value of its rewards fell [4, 22] (the two sources may not measure capacity the same way), is what the other outcome looks like: suppliers leave.

Cong, Li and Wang's model predicts that the token subsidy shrinks relative to revenue as a platform matures [8]. In the two networks measured here, the subsidy relative to revenue has shrunk, but through falling token prices and, on Filecoin, through the end of vesting, rather than through growing revenue. *Status: measured direction; judgement on its interpretation.*

### 4.3 The verification bound

A DePIN pays for claims about the physical world: that this hotspot is at this location and provides coverage; that this provider stores this data; that this GPU rendered this frame. Each claim must be checked by a process the ledger can run or trust. Paper 13 showed that an oracle whose reports control more value than it costs to corrupt them will be corrupted. The same holds here, with the supplier as its own oracle.

**Proposition 2 (the verification bound).** *Let a verified unit of supply earn a reward r. Let c_f be the cost of fabricating the evidence for one unit, q the probability that a fabricated unit is detected in a period, and P the penalty on detection (forfeited stake plus lost future rewards). Fabrication is unprofitable for a rational supplier if and only if r ≤ c_f + q·P. When r is paid in tokens, r in dollars rises with the token price, so a verification process that is adequate at one price can fail at a higher one.*

*Argument.* A supplier who fabricates a unit gains r and expects to lose c_f + q·P. *Status: derived; it is the standard deterrence condition applied per unit.* Two features of DePIN make the bound easy to violate. First, rewards in early networks are paid from a fixed pool, so a fabricator's gain is also every honest supplier's loss, and the network cannot raise P above what a fabricator has at stake, which on Helium's early design was little more than the price of a hotspot. Second, the price that sets r is set by the market for the token, not by the network's verification capacity, so a rising price can open the bound without any change in the network.

The record fits. Helium's proof of coverage asked hotspots to witness each other's radio transmissions. Faking a witness requires only a radio and some ingenuity; attenuators and resistor networks were among the tools reported [24]. The fix was not a stronger proof but a list of suspects maintained by a trusted group, with a partly private method and an appeal process [18, 24]: an institutional oracle where the cryptographic one had failed. Filecoin's verification of storage itself is strong [16], but the multiplier for "verified" data depended on human allocators judging whether data was useful, and that judgement was gamed [10, 19]. In both cases, the part of the claim that could be checked by mathematics held; the part that needed a judgement about the world did not.

The first anthology arrived at the same wall from the other side. Its volume *What Cannot Be Helped* found that each physical substrate its programme proposed met the same obstacle, which was never the substrate itself but the attestation of it, and proposed that only traces an action cannot help leaving are honest evidence. Proposition 2 gives the economic form of the same observation: a claim about the physical world is as good as the cost of faking its evidence.

### 4.4 The self-dealing bound

The networks' answer has been to stop rewarding claims about equipment and start rewarding payments by customers. Helium now pays deployers per gigabyte that a carrier pays to route through them [3]. Filecoin's Solstice pays a service share according to verified payment volume [4, 14]. Render's burn-and-mint design, adopted in 2022–2023, ties demand to purchases [25]. A payment by an independent customer is the best evidence available that a service was useful: it is costly, it is made by someone with no interest in the supplier's reward, and it is recorded on the ledger.

The weakness is the word "independent". A supplier can pay for its own service, or a customer can supply.

**Proposition 3 (the self-dealing bound).** *Suppose a network pays a reward worth r dollars for each dollar of qualifying payment. Let k be the fraction of each payment that does not return to a party who is both payer and supplier, and f any other cost of making the payment. Self-dealing (paying for one's own service to collect the reward) is profitable exactly when r > k + f, unless the network can tell self-dealt payments from independent ones. Under a pure burn, k = 1; where payment passes to the supplier and the network keeps only a fee, k is that fee.*

*Argument.* A self-dealer pays one dollar plus f, receives back 1 − k as the supplier, and collects r. *Status: derived.* The burn is what makes burn-and-mint designs resistant to wash usage: with k = 1, rewards per dollar burned must exceed one before paying oneself pays. Where payments pass through to the supplier, almost any reward per dollar invites wash payments, and the defence must come from identifying who is paying whom.

**Helium.** Data credits for mobile traffic are burned by the carrier's payer account, not by deployers [3]. Two attackers are possible. A carrier that also ran access points would burn a dollar (k = 1) to earn the deployer reward on its own traffic; at the implied prices, that reward was about 0.29 of a dollar in the second quarter and about 0.61 in the third, so this would lose money. The HNT price at which it would break even fell from about $2.65 to about $0.39, against an implied third-quarter average of $0.24 [3] and a spot price of about $0.19 in December [7]: the margin narrowed from about 3.5 times to between 1.6 and 2 times. *Status: derived from measured inputs.* The second attacker matters more. A deployer who is also a subscriber on a flat-rate plan can route its own traffic through its own access point at almost no marginal cost, since the carrier pays for the data, and collect the deployer reward (k ≈ 0). The defence is not the burn but the carrier's metering and fair-use rules, an institutional check. The report notes that Helium Mobile's rewarded traffic was moved under the main carrier's payer account and that reward multipliers for carriers are set commercially [3], which places this check with the carrier.

**Filecoin.** Filecoin Pay streams a customer's payment to the storage provider block by block; the contract keeps a fee in stablecoins, which anyone may buy with FIL that is then burned [4]. So k is the fee rate, which is small. The service share is paid to orchestrators in proportion to the settled volume each brings in, with one orchestrator registered at launch [4, 14]. With a single orchestrator, extra volume does not change its share of a fixed pool, so the sharper incentive is the gates. The service share rises by 5 percentage points each time quarterly volume passes a target fixed in the code: $3.5 thousand at the first gate, rising by a factor of 2.7 at each of eight gates to $3.66 million, the last unlocking the 50 per cent terminal share [4]. A step, once taken, cannot be reversed [14]. Each step is worth about $0.23 million a quarter at December prices, indefinitely.

*Table 2a. Filecoin's Solstice gates against the reward each unlocks, at December 2026 prices [4, 6].*

| Gate | Target per quarter | Reward of the step per quarter, per dollar of target |
|---|---|---|
| 1 | $3.5k | 65 |
| 2 | $9.4k | 24 |
| 3 | $25.5k | 9.0 |
| 4 | $68.9k | 3.3 |
| 5 | $186k | 1.2 |
| 6 | $502k | 0.45 |
| 7 | $1.36m | 0.17 |
| 8 | $3.66m | 0.06 (cumulative share at 50%: ≈0.62) |

*Status: derived from the cited schedule; the intermediate targets are computed from the 2.7 factor.* Under pass-through, the cost of passing a gate by wash payment is the fee on one quarter's target, while the reward is a permanent step in the service share. Wash payment would therefore pay at every gate, by a wide margin at the early ones, unless circular payments are detected. Filecoin's design counts only volume between registered payer–provider pairs, lets anyone recompute volumes from public settlement events during a seven-day window, and lets a governance body correct posted figures [4, 14]. The commissioned report itself lists undetected circular payments, and the binding of an inflated figure during the verification window, among the ways its thesis could fail [4]. The defence is institutional: a governance body that can tell an independent customer from a related one. The current run rate of about $34,500 a quarter already exceeds the first three targets, so the first measured gate check, around late April 2027 [4], is a natural test.

### 4.5 What can be verified, and how well

*Table 3. Kinds of physical claim, their verification, and the record.*

| Claim | Verification | Who can fake it, and how | Record |
|---|---|---|---|
| Data is stored (unique, retrievable copy) | Cryptographic: proof of replication and of continued storage [16] | Hard to fake; can store useless data | Strong proof; the gaming was in deciding which data was useful [19] |
| A radio is at a location and provides coverage | Peer witnessing of radio signals | Suppliers, by spoofing location and staging witnesses | Widespread spoofing; managed by a denylist [18, 24] |
| A GPS reference station is at a fixed location | Station data checked against satellite geometry (physics constrains the solution) | Hard to fake a consistent position solution; can misstate quality | No public incident found; verification method not described in sources [9] |
| Computation was performed (rendering) | The customer receives and checks the output | Suppliers can return poor output; customers can dispute | Customer acceptance is the check [11, 25] |
| A customer paid for service | Payment recorded on the ledger | Suppliers, by paying themselves; customers who also supply | Bound of Proposition 3; holds under burn, needs payer identification under pass-through (Helium: carrier metering; Filecoin: governance review) |

*Status: judgement, organised from the cited sources.* The table shows a ranking. The strongest verification is cryptographic, and covers only the narrow fact it proves. The weakest is peer attestation about location. Customer acceptance and customer payment are strong exactly to the extent that the customer is independent of the supplier.

## 5. The four lenses

### 5.1 Technical

The technical question is how much of a physical claim can be reduced to a proof. Storage reduces well: a proof of replication binds a provider to a unique encoding of data that it cannot fake without storing it [16]. Positioning reduces partly, because a reference station's raw satellite observations must be consistent with physics, though the sources found do not describe how GEODNET checks them. Coverage reduces poorly, because radio signals can be attenuated, relayed and staged, and because whether coverage is useful depends on where people are, which no proof captures [24, 26]. The measurement study's finding that a 300-metre coverage model did not match reality, and that a device in the same room as a hotspot received under three-quarters of its packets [26], is a reminder that even honest equipment may not provide the service the ledger pays for.

### 5.2 Economic

The economics are carried by the coverage ratio and its dependence on price (Proposition 1). DePIN tokens are a supply subsidy financed by dilution of holders, much as paper 3 found proof-of-stake issuance to be a transfer from holders who do not stake. On Filecoin, the subsidy has paid for capacity at roughly the market price of cold storage while selling about a third of a per cent of it; on Helium, the subsidy has fallen to near the level of paid service, mostly because the token price fell. The sector's multiple of about 140 times revenue [12] says the market still values these tokens mainly for future demand. The two networks with the most paid service are moving to tie rewards to it, which, if it works, will make issuance track revenue and the token behave more like a rebate on service than like equity in an infrastructure build.

### 5.3 Institutional

Every verification failure in the record was resolved by an institution rather than a proof: a denylist kept by a trusted group on Helium [18], human allocators and then a protocol upgrade to abolish them on Filecoin [10, 15], a governance body empowered to correct payment volumes under Solstice [4], and an independent carrier whose payments anchor Helium's rewards [3]. The transfer of Helium Mobile to a conventional mobile virtual network operator, Noble Mobile, whose plan runs on T-Mobile's network, in June 2026 [5] continues the pattern: the customer-facing business is run by a company. The tokenholder reports that supply the figures in this paper are prepared by research firms paid by the projects [3, 4], a disclosure worth noting because DePIN, unlike a listed infrastructure company, has no required audited reporting.

### 5.4 Human and ecological

The people who bought hotspots and disks bore the capital risk the model assigns them. The IMC study found Helium's early network owned mostly by people with one or two hotspots [26], a broad distribution that was part of the model's appeal; the same people received rewards diluted by spoofers [24] and, later, by a falling token price. Ecologically, a DePIN's footprint is its equipment, and paper 25's analysis applies with one difference: the equipment does useful work only when there is demand for it. Filecoin's capacity decline from 3.0 to about 1.3 EiB [4, 22] represents disks bought for rewards and withdrawn when the rewards fell; given the size of paid demand (section 4.1), few of them can have stored paid data. *Status: judgement.* Helium's growth in access points while paid data fell [3] is the same pattern at an earlier stage.

## 6. Synthesis

1. **Issuance has far exceeded paid service, except where the token price has collapsed.** Filecoin's block rewards are about 132 times its on-chain paid service; the sector's market value is about 140 times its revenue. Helium's coverage ratio is near or above one, in large part because HNT fell. *Status: derived from cited inputs; the attribution for Helium is a judgement.*
2. **The coverage ratio is a function of the token price** (Proposition 1). It should not be read as a sign of self-sufficiency without the price beside it. *Status: derived.*
3. **Rewards for physical claims fail when the reward exceeds the cost of faking plus the expected penalty** (Proposition 2). The record shows failure where verification required a judgement about the world and success where it reduced to cryptography. *Status: derived and measured.*
4. **The best verification is an independent payment, and it brings its own bound** (Proposition 3). Burning the payment protects against self-dealing; passing it to the supplier does not. Helium's rewards per burned dollar were 0.29 and 0.61 in the two quarters, below the threshold for a carrier but approaching it, and it relies on carrier metering against deployers who are also subscribers. Filecoin's gates pay a permanent step for one quarter's volume, worth far more than the fees on that volume at every early gate, and rely on governance to exclude circular payments. *Status: derived.*
5. **The designs are converging on paying for paid demand.** Helium (per paid gigabyte), Filecoin (Solstice, October 2026) and Render (burn-and-mint, since 2022–2023) all now tie rewards to customer payments. *Status: the designs are measured; calling it convergence is a judgement.*

The holistic reading is this. The founding claim of DePIN was that a token could pay for physical infrastructure ahead of demand, with the ledger verifying that the infrastructure existed. The record supports half of it: tokens did pay for large amounts of equipment, quickly and with broad ownership. It does not support the other half: the ledger could verify what was cryptographically provable, but not whether the equipment was where it claimed or useful to anyone, and the gap was filled by institutions and, increasingly, by customers' money. A network that rewards only paid demand is a sound design, but it is a service business with a token rebate, and the token's claim to finance infrastructure before demand has been quietly withdrawn.

## 7. The strongest case against

**Every network is subsidised at first.** Ride-hailing companies, mobile operators and cloud providers all ran at a loss for years, paid for by investors. A coverage ratio of 1/132 is what an early-stage infrastructure business looks like, and the relevant question is whether demand is growing, which on Filecoin Pay it is: from $663 to $138,000 a year in ten months [4, 20]. *Reply:* the growth is real and is stated. But a conventional subsidy is paid by investors who chose the risk, while a token subsidy is paid by all holders through dilution, many of whom bought the token as a claim on revenue that has not appeared. And conventional infrastructure does not usually see capacity fall by half while it waits for demand.

**On-chain revenue undercounts.** Much paid usage is invoiced off-chain, through partners, or in fiat. Helium's carrier relationships and Filecoin's enterprise deals may carry revenue the ledger does not see. *Reply:* this is right, and the paper treats on-chain revenue as a lower bound. But the networks' commissioned reports give the same on-chain figures and no larger off-chain ones [3, 4]; until audited accounts exist, the lower bound is the best available.

**The verification failures are historical.** Helium's spoofing was in its IoT network in 2021–2022; Filecoin's Fil+ has been abolished. *Reply:* the specific failures are historical; the bound in Proposition 2 is not, and Proposition 3's bound applies to the designs that replaced them.

**Proposition 3 ignores identity.** Networks can identify payers and exclude related parties. *Reply:* yes, and Helium's reliance on carriers and Filecoin's registered pairs and review window are such defences. But identification is an institutional, not a cryptographic, check, and its strength is unmeasured.

## 8. What would change the conclusion

- **Paid service growing faster than issuance at a stable or rising token price** for several quarters, on any major network, would show the subsidy model working as Cong, Li and Wang describe, and weaken conclusion 1.
- **Filecoin's gates being passed by volume that survives public recomputation and governance review,** with payers shown to be independent of providers, would show the institutional defence in section 4.4 working.
- **A rise in HNT above about $0.39** with Helium's rewards per gigabyte unchanged in HNT, and no corresponding rise in rewarded traffic from deployer-subscribers, would suggest that carrier metering is an adequate defence.
- **An independent field measurement of coverage or storage retrieval** showing that rewarded supply matches delivered service would strengthen the case for DePIN verification beyond cryptographic proofs.
- **Audited financial reporting by a DePIN** including off-chain revenue would correct the lower bounds used here.

## 9. What is declined

- **Live chain data.** This environment cannot reach blockchain nodes or market-data interfaces. All figures come from published reports and price pages, which are dated where the sources date them. The script recomputes every derived figure and can be re-run with new inputs.
- **Issuance for Render and GEODNET.** The sources found give revenue but not comparable issuance figures, so no coverage ratio is computed for them.
- **Field measurement.** The paper does not measure coverage, retrieval or positioning quality on the ground; it relies on the 2021 measurement study [26] and on the networks' reports.
- **The extent of past gaming.** The share of rewards paid to spoofed hotspots or to low-value Fil+ data is not known from public sources and is not estimated here.
- **Investment judgement.** Nothing here is a view on the value of any token.

## Related papers in this series

Paper 3 (*Who Pays for Security*) gives the accounting of issuance as a transfer from holders. Paper 13 (*The Problem of Outside Truth*) analyses oracles, of which a DePIN's verification is a special case. Paper 25 (*The Physical Footprint*) measures what blockchains consume physically. Paper 26 (*Tokens for Things*) examines tokenised claims on real-world assets, the financial counterpart of the physical networks here. Paper 28 (*Machines That Pay*) examines machines as payers, the demand side these networks hope to serve.

## Appendix A. Computation

Script: `second-anthology/code/27-physical-networks/depin.py`. Output (`output.txt`), abridged:

```
1. HELIUM: ISSUANCE AGAINST PAID SERVICE (per quarter)
  Q2 2026: data credits $3.350m (mobile $3.327m); rewarded data 8,780 TB -> paid $0.379 per rewarded GB
    implied average HNT price (DC settled / HNT burned): $0.765
    HNT $0.765: participant issuance $ 1.55m (0.46x DC); deployer reward $0.109/GB = 0.29 of paid price
    self-dealing threshold price p* = paid price / reward per GB = $2.65 per HNT
  Q3 2026: data credits $0.718m (mobile $0.700m); rewarded data 6,977 TB -> paid $0.100 per rewarded GB
    implied average HNT price (DC settled / HNT burned): $0.241
    HNT $0.241: participant issuance $ 0.63m (0.87x DC); total issuance $ 3.27m (4.56x DC); deployer reward $0.061/GB = 0.61 of paid price
    self-dealing threshold price p* = paid price / reward per GB = $0.39 per HNT
  change Q2->Q3: DC -79%; rewarded data -21%; reward per GB (HNT) +78%
2. FILECOIN: ISSUANCE AGAINST PAID SERVICE (per year)
  block rewards 21m FIL = $18.3m/yr at $0.87; vesting (to 15 Oct) $58.0m/yr
  block rewards / on-chain paid service: 132x;  incl. vesting: 553x
  raw capacity 1.3 EiB = 1.36m TiB; block reward per TiB-month $1.12
  prices per TiB-month: Filecoin Warm $2.50; S3 Standard $23.55; Deep Archive $1.01
  revenue if all raw capacity sold at Warm price: $40.9m/yr; share implied by Pay run rate: 0.3375%
  block rewards per quarter $4.57m; each 5pp service step = $0.228m per quarter
  Filecoin Pay run rate per quarter $34.5k
  gate 1: target $3.5k/q, step 65.25 per $ of target; met by current run rate
  gate 3: target $25.5k/q, step 8.95 per $; met by current run rate
  gate 5: target $186.0k/q, step 1.23 per $; not yet met
  gate 8: target $3661.1k/q, step 0.06 per $; cumulative share 50% = 0.62 per $
3. OTHERS AND THE SECTOR
  Render BME revenue $2.65m/yr; GEODNET Q3 $2.8m (annualised $11.2m)
  sector: on-chain revenue 2025 $72m vs market cap $10bn: 139x
```

Coverage ratios in Table 1 are the reciprocals of the issuance-to-data-credit multiples above (1/0.46 ≈ 2.2; 1/0.87 ≈ 1.1; 1/4.56 ≈ 0.22). The Q3 ratio at the Q2 price is $0.718m ÷ (2.60m × $0.765) ≈ 0.36. The script's section 4 evaluates Proposition 2 for illustrative values of c_f, q and P.

## Claim status summary

| Claim | Status |
|---|---|
| Helium Q3 2026: $718k paid data, 2.60m HNT to participants, 13.58m HNT in total, data −21%, access points +33% | Measured (cited) |
| Helium coverage ratio ≈2.2 (Q2) and ≈1.1 (Q3) at implied prices (equal to HNT burned ÷ HNT issued); 0.36 for Q3 at the Q2 price | Derived |
| Filecoin block rewards ≈132 times on-chain paid service; capacity 3.0 EiB (Q3 2025) → ≈1.3 EiB raw (Oct 2026) | Derived from cited inputs |
| Filecoin block rewards ≈$1.12 per TiB-month, close to S3 Deep Archive's price | Derived |
| Sector market value ≈140 times 2025 on-chain revenue | Derived from cited inputs |
| Proposition 1: the coverage ratio falls as the token price rises | Derived (identity) |
| Proposition 2: faking pays when r > c_f + q·P | Derived |
| Verification held where cryptographic and failed where it needed judgement about the world | Judgement from cited cases |
| Proposition 3: self-dealing pays when reward per dollar exceeds the unreturned share k plus costs (k = 1 under burn, ≈ fee under pass-through) | Derived |
| Helium's reward per burned dollar 0.29 (Q2) and 0.61 (Q3); carrier break-even HNT price $2.65 → $0.39; deployer-subscribers checked only by carrier metering | Derived from cited inputs |
| Filecoin's Solstice gates pay a permanent step worth 65 (gate 1) to 0.06 (gate 8) per quarter per dollar of target volume; wash payment pays at every gate unless detected | Derived from the cited schedule |
| The designs are converging on rewards for paid demand | Judgement on measured designs |
| DePIN's founding claim (finance infrastructure ahead of demand) has been withdrawn in practice | Judgement |

## References

[1] Upstash (2026). AWS S3 pricing explained (2026): storage, requests and data transfer costs. 9 October 2026. https://upstash.com/blog/aws-s3-pricing-explained-2026

[2] Ballandies, M. C., Wang, H., Law, A. C. C., Yang, J. C., Gösken, C. and Andrew, M. (2023). A taxonomy for blockchain-based decentralized physical infrastructure networks (DePIN). arXiv:2309.16707. https://arxiv.org/abs/2309.16707

[3] Blockworks Advisory (2026). Helium Token Holder Report, Q3 2026. 13 November 2026 (funded by Nova Labs, Inc.). https://blockworks.com/api/investor-report/helium-token-holder-report-q3-2026/pdf

[4] Carpinito, N. (2026). Filecoin: Solstice and the shift to a demand-driven service economy. Blockworks Intel, 19 October 2026 (commissioned by Filecoin). https://app.blockworks.com/report/filecoin-solstice-and-the-shift-to-a-demand-driven-service-economy

[5] Business Wire (2026). Andrew Yang's Noble Mobile acquires Helium Mobile to bring affordable connectivity to all Americans. 2 June 2026. https://www.businesswire.com/news/home/20260602019298/en/

[6] CoinGecko. Filecoin (FIL) price page. Accessed early December 2026. https://www.coingecko.com/coins/filecoin

[7] CoinMarketCap. Helium (HNT) price page. Accessed early December 2026. https://coinmarketcap.com/currencies/helium/

[8] Cong, L. W., Li, Y. and Wang, N. (2021). Tokenomics: dynamic adoption and valuation. *Review of Financial Studies*, 34(3), 1105–1155.

[9] Crypto Briefing (2026). GEODNET builds a positioning layer for physical AI with 22,000 base stations. 2 October 2026. https://cryptobriefing.com/geodnet-positioning-layer-physical-ai-base-stations/

[10] Crypto Briefing (2026). Filecoin plans to shift block rewards toward paid storage. 16 October 2026. https://cryptobriefing.com/filecoin-fip-0118-block-rewards-paid-storage/

[11] Crypto Briefing (2026). Render Network faces negative GPU supply for first time since 2018. 25 June 2026. https://cryptobriefing.com/render-network-negative-gpu-supply-2026/

[12] Quinn, C. (2026). DePIN tokens lag, revenues rise as sector is "forced into fundamentals". Decrypt, 29 January 2026 (reporting Messari, *State of DePIN 2025*). https://decrypt.co/356349/depin-tokens-lag-but-revenues-rise-as-sector-shifts-to-fundamentals

[13] DefiLlama. Render Network BME: fees and revenue. Accessed December 2026. https://defillama.com/protocol/render-network-bme

[14] Filecoin (2026). Solstice: towards a Filecoin service economy. 17 July 2026. https://filecoin.io/blog/Solstice-Towards-a-Filecoin-Service-Economy

[15] Filecoin (2026). Solstice: a new reward mechanism for the Filecoin network. 19 October 2026. https://filecoin.io/blog/Solstice-A-New-Reward-Mechanism-for-the-Filecoin-Network

[16] Fisch, B. (2018). PoReps: proofs of space on useful data. Cryptology ePrint Archive 2018/678. https://eprint.iacr.org/2018/678

[17] Helium. Network snapshot. Accessed December 2026. https://www.helium.com/snapshot

[18] Helium. Hotspot denylist (GitHub repository helium/denylist). https://github.com/helium/denylist

[19] Karra, K. (2023). Is Filecoin Plus essential for Filecoin? CryptoEconLab, 11 September 2023. https://medium.com/cryptoeconlab/is-filecoin-plus-essential-for-filecoin-45c193c9c46a

[20] KuCoin (2026). FIL issuance drops 75% in October 2026 as Filecoin paid onchain demand grows. 15 September 2026. https://www.kucoin.com/blog/ae-fil-issuance-drops-75-percent-in-october-2026-as-filecoin-paid-onchain-demand-grows

[21] Lin, Z., Wang, T., Shi, L., Zhang, S. and Cao, B. (2024). Decentralized physical infrastructure network (DePIN): challenges and opportunities. arXiv:2406.02239. https://arxiv.org/abs/2406.02239

[22] ChainCatcher (2025). Messari releases Filecoin Q3 report: utilization rises to 36%, capacity shrinks to 3.0 EiB. 17 November 2025. https://www.chaincatcher.com/en/article/2220842

[23] Protocol Labs (2017). *Filecoin: A Decentralized Storage Network.* White paper. https://filecoin.io/filecoin.pdf

[24] RAKwireless (2022). What is Helium network gaming? 8 March 2022. https://news.rakwireless.com/what-is-helium-network-gaming/

[25] Render Network. RNP-001: Burn-and-Mint Equilibrium (proposal, 2022). https://raw.githubusercontent.com/rendernetwork/RNPs/main/RNP-001.md

[26] Jagtap, D., Yen, A., Wu, H., Schulman, A. and Pannuto, P. (2021). Federated infrastructure: usage, patterns, and insights from "the people's network". *Proceedings of the ACM Internet Measurement Conference (IMC '21)*. doi:10.1145/3487552.3487846

---

*v0.2 draft, 8 December 2026. Inputs as of October to early December 2026. Changes from v0.1 after a cold read and reference audit: Proposition 3 restated with the unreturned share k (one under burn, the fee under pass-through) and re-applied: to Helium for two attackers (a carrier, and a deployer who is also a subscriber), and to Filecoin through its published gate schedule rather than an assumed pro-rata rule; the coverage ratio at implied prices shown to equal HNT burned over HNT issued; the vault issuance split (10.84m vault, 137k seats); Helium Mobile's launch dated 2023; stale snapshot figures replaced; RAKwireless and denylist claims attributed precisely; Filecoin Pay figures split between sources; status labels corrected; unsupported claims softened.*
