---
title: "Pricing Blockspace"
subtitle: "How blockchains price room in a block, and what happened when Ethereum built more room for rollup data than rollups wanted: the blob market since PeerDAS, reproduced from the protocol's own rules and compared with what its designers predicted"
series: "The Second Anthology"
part: "II. Money and markets"
number: 11
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (exact simulation of the EIP-4844 and EIP-7918 fee controller under a demand model, checked against published block data), with a literature synthesis on transaction fee mechanism design"
---

# Pricing Blockspace

*How blockchains price room in a block, and what happened when Ethereum built more room for rollup data than rollups wanted: the blob market since PeerDAS, reproduced from the protocol's own rules and compared with what its designers predicted*

The Second Anthology · Paper 11 · v0.2 draft · 8 December 2026

---

## Abstract

A block has limited room, and a blockchain must decide who gets it. Bitcoin auctions the room each block; Ethereum since 2021 posts a price that rises when blocks are fuller than a target and falls when they are emptier, and burns it (EIP-1559). Since March 2024 Ethereum has priced a second resource, "blobs" of data posted by rollups, with its own target and price. The Fusaka upgrade of December 2025 introduced sampling of blob data (PeerDAS), which let two later parameter changes raise the target from 6 blobs per block to 14 in January 2026. Rollups did not fill the room. On one day in November 2026 blocks carried 6.16 blobs on average against the target of 14, and rollups paid 0.055 ETH in total for 44,364 blobs. This paper asks what sets the price of blockspace when supply is set ahead of demand, and reproduces the blob market from the rules in the protocol's specifications. Four results follow. First, below the target the price is not a market price at all: without the reserve price added in Fusaka (EIP-7918), the blob fee falls to its minimum of one wei, as it did after the previous capacity increase in May 2025; with it, the fee hovers just under 8,192 times the execution base fee per blob, and blob fees come to 8,192·n/g of the execution burn, where n is blobs and g gas used per block (Proposition 1). The controller also fixes how often the fee sits below the reserve: (1 − n/T)/(1 − n/M) of blocks, for target T and maximum M, which is 79 per cent for the observed blob count; the published count for that day is 79 per cent, which shows the mainnet controller behaving as specified. Second, if rollups' demand is inelastic below some choke price, as the 2025 evidence suggests, price discovery is a cliff: the fee stays near the reserve until rollups' need reaches the target, then jumps by a factor set by that unknown choke price (about nine times the revenue in the central simulation, which places the choke at ten times the reserve) (Proposition 2). Rollups' need would have to grow about 2.3 times to reach today's target. Third, since 2025 the controller raises the fee by at most 8.2 per cent a block and lowers it by at most 14.5 per cent, so a surge in demand is rationed for tens of blocks by full blocks and tips rather than by the posted price (Proposition 3). Fourth, the designers' predictions have held where they concerned mechanics and failed where they concerned demand: the reserve price binds as its authors expected when execution costs dominate, but each increase in capacity has arrived before rollups needed it, so blob fees have funded almost nothing (Proposition 4). In the 30 days to 11 November 2026, rollups paid Ethereum about 1.6 per cent of the fees their users paid them in all their costs on Ethereum, and about 0.16 per cent in blob fees, by one second-hand count. That is a choice, not a malfunction: Ethereum has chosen cheap data for rollups over revenue from them, and the cost of that choice is borne by the security budget that paper 3 of this series examined.

## Plain-language summary

Every blockchain has to decide who gets space in the next block. Bitcoin runs an auction: people bid, and the highest bids get in. Ethereum posts a price instead. If blocks are fuller than a set target, the price goes up a little for the next block; if they are emptier, it goes down. The money paid is destroyed ("burned"), which takes it out of circulation. Since 2024 Ethereum has sold a second kind of space, called blobs, used by "rollups", which are separate networks that bundle up their users' transactions and post the data to Ethereum. Blobs have their own target and their own price. Over the past year Ethereum made room for far more blobs than before, using a technique that lets computers check that the data is there by sampling small pieces of it. But rollups did not use the new room: blocks carry fewer than half the blobs the target allows. This paper rebuilds the blob price from the rules in Ethereum's specifications and finds that when there is more room than demand, the "market" price simply sinks to whatever floor the rules set. Without a floor, it sinks to almost exactly zero. With the floor added last year, it sits at about one-sixteenth of the price of ordinary computation. The paper also finds that this will not change gradually: the price stays at the floor until demand catches up with the target, then jumps. And it shows that because the price can only climb about 8 per cent per block, a sudden rush of demand is rationed for a few minutes by tips rather than by the price. The upshot is that Ethereum earns almost nothing from rollups. That is a deliberate choice: cheap data for rollups, in the hope of more users, at the cost of less income for the network itself.

## 1. The question

What sets the price of space in a block, and what happens to that price when supply is set ahead of demand?

Paper 2 of this series asked what agreement on an order costs; paper 3, who pays for the security that protects it; paper 10, who profits from choosing the order. This paper asks how the room in which transactions are ordered is priced. The question has a design part and an empirical part. The design part is old: how to allocate a fixed resource among users who will not reveal what it is worth to them, when the party allocating it can cheat. The empirical part is new. Ethereum now prices two resources separately, computation ("gas") and data ("blobs"), and in the year since December 2025 it has raised the supply of blob space faster than rollups have wanted to use it. That gives an unusually clean test of a pricing rule: a market with supply known exactly, set by public decision, and a price determined by rules anyone can read and reproduce.

The first anthology of this project worked for months on dimensional currencies, in which a unit carries several attributes and moving between them is priced by a tariff. Its *No Route Beats the Quote* found that such tariffs must be consistent across routes or a counterparty will exploit the difference. Ethereum's two fee markets are a two-dimensional version of the same object, and EIP-7918, examined below, is a one-way tariff between the dimensions: it ties the floor of one price to the level of the other.

## 2. Background

### 2.1 What is being priced

A block on Ethereum has two kinds of room. *Gas* measures computation and storage: every operation in a transaction costs a fixed amount of gas, and a block may use at most a gas limit (60 million since late November 2025 [15]). *Blobs* are packets of 128 kilobytes of data that rollups post so that anyone can reconstruct their state. Blob data is not executed and is kept by nodes for only about 18 days; what the network guarantees is that it was available. Each blob consumes 2^17 = 131,072 units of "blob gas" [1].

Until December 2025 every node had to download every blob. PeerDAS (EIP-7594), part of the Fusaka upgrade activated on 3 December 2025, lets nodes check that blob data is available by sampling erasure-coded pieces of it [7]. Because no node needs the whole of every blob, the network could raise blob capacity without raising each node's bandwidth proportionally. Fusaka also introduced "blob-parameter-only" forks (EIP-7892), which change blob targets by configuration rather than new code [11]. Two followed: on 9 December 2025 the target rose from 6 blobs per block to 10 and the maximum from 9 to 15, and on 7 January 2026 to 14 and 21 [7][16].

### 2.2 How the price is set

Both resources are priced by a controller of the same family. Each block has a target and a maximum. A running quantity, "excess", rises by the amount used above the target and falls by the shortfall below it, and the base fee is an exponential of excess, so that it rises by a fixed proportion after each block that is over target and falls after each block that is under. For blobs the fee per unit of blob gas is e^(excess/F), approximated in integer arithmetic, with a minimum of one wei [1]. F, the update fraction, sets the speed. The base fee is burned; users may add a tip that goes to the block's proposer.

Two later changes matter. EIP-7691 (May 2025) raised the blob target to 6 and maximum to 9 and chose F so that a full block raises the fee by about 8.2 per cent and an empty block lowers it by about 14.5 per cent; its authors note the asymmetry is intended [18]. EIP-7918 (in Fusaka) added a reserve price: when the blob fee falls below 1/16 of the execution base fee per unit of gas (formally, when 8,192 × execution base fee exceeds 131,072 × blob base fee), the controller stops subtracting the target from excess and instead adds a fraction of blob use, so the blob fee is pushed back up [6]. Its authors' rationale was that "when execution costs dominate", the blob fee stops controlling demand and can fall to one wei [6].

### 2.3 Terms used below

- *Target T, maximum M*: blobs per block at which the fee is steady, and the hard cap.
- *Need n*: the blobs per block rollups want at low prices.
- *Reserve r*: the blob price per blob at which EIP-7918 binds, 8,192 times the execution base fee.
- *Choke price*: the price above which rollups begin to economise on blobs (compressing harder, batching less often, or posting elsewhere).
- *Execution burn*: base fee times gas used.

## 3. State of the art

### 3.1 The theory of fee mechanisms

A transaction fee mechanism decides which transactions enter a block and what each pays. Three properties are wanted: users should do best by bidding what a transaction is worth to them (user incentive compatibility); the block producer should do best by following the rules (producer incentive compatibility); and no coalition of producer and users should gain by colluding off the books. Bitcoin's first-price auction fails the first: users must guess what others bid. Roughgarden's analysis of EIP-1559 showed that a posted, burned base fee restores the first property whenever the base fee is not set too low for demand, while keeping the other two, and that it fails, reverting to a first-price auction among tips, when demand spikes faster than the base fee can follow [13]. Chung and Shi proved that no mechanism can have all three properties in every situation when blocks are finite [2]. The posted price is therefore the best available design in calm conditions, and it degrades in surges.

The controller's dynamics have been studied separately. Leonardos and co-authors showed that the EIP-1559 base fee converges for small enough step sizes but can behave chaotically for larger steps, and bounded the range the base fee can take [10]. Diamandis, Evans, Chitra and Angeris argued that resources with separate limits should have separate prices, derived as the dual variables of the network's resource problem, and cited proto-danksharding, the design that became EIP-4844, as an example [5]. Crapis, Moallemi and Wang derived optimal dynamic fees that balance tracking persistent shifts in demand against robustness to noise, with applications to EIP-1559 and EIP-4844 [3].

### 3.2 What happened to blob fees

Blob fees have had three regimes. In 2024, when the target was 3, demand periodically exceeded it and fees rose: blob fees peaked above $2 million (period unstated) in early and late 2024 on Hildobby's Dune dashboard, as reported by CryptoSlate [4]. After EIP-7691 raised the target to 6 in May 2025, rollups bought about 25,600 blobs a day, about two-thirds of the new target, and blob fees fell to almost nothing: the median blob cost about $0.00000000035, and rollups' blob fees totalled under $0.00004 in the first five days [12]. After Fusaka and its parameter forks, use stayed far below target: MigaLabs found the median blob count per slot fell from 6 to 4 after the first parameter fork [9], and one analysis put average use in early 2026 at 20 to 30 per cent of target [14]. In the 24 hours to 13:34 UTC on 12 November 2026, according to one author's count from public block data, blocks carried 6.16 blobs on average, only 680 of 7,200 reached the target of 14, and rollups paid 0.055 ETH for 44,364 blobs, while ordinary gas burned about 30.7 ETH; the blob fee sat below the EIP-7918 reserve in 5,712 of 7,200 blocks [8]. Over the 30 days to 11 November 2026, rollups' users paid about 2,125 ETH in fees, of which about 33.6 ETH (1.6 per cent) went to Ethereum for all of rollups' costs there, and blob fees alone came to about 0.16 per cent of fees, according to the same author's reading of the growthepie dashboard [8].

The execution side has been cheap too. In January 2026 Ethereum processed a record of nearly 2.5 million transactions a day (seven-day average) at an average fee of about $0.15 [15].

### 3.3 The gap

The theory treats the controller near equilibrium with demand at or above target; the empirical work reports utilisation and fees. What is missing is a reproduction of the observed blob market from the protocol's rules, which would show which features follow from the mechanism and which from demand, and a statement of what the mechanism implies for revenue as capacity grows. That is what §4 attempts.

## 4. Investigation

### 4.1 The model

The script `code/11-pricing-blockspace/fees.py` implements the blob fee rules of EIP-4844 and EIP-7918 in integer arithmetic, with the parameter schedules of Cancun (target 3, maximum 6, F = 3,338,477), Prague (6, 9, 5,007,716), and the two parameter forks (10, 15, 8,346,193; 14, 21, 11,684,671) [1][18][17]. Rollups' demand is modelled as a kinked curve: below a choke price, rollups post what they need, n blobs per block on average, regardless of price; above it, their use falls with elasticity one. Blob counts per block are Poisson with that mean and capped at the maximum. The execution base fee is held at 0.15 gwei, the level implied by the November 2026 data (§4.2). The choke price is unknown and is set at 1, 10 and 100 times today's reserve; the results below the target do not depend on it. Each run is 20,000 blocks with the first 2,000 discarded. Output is in `output.txt`.

The kinked curve is a judgement about rollups' behaviour. Rollups post data because their users transact; at prices far below what users pay them, a cheaper blob does not create more rollup transactions, and the evidence of 2025 is that use did not rise to fill a free target [12]. Above some price, rollups compress harder or post less often. The curve captures both.

### 4.2 Below the target, the reserve is the price

**Proposition 1.** If rollups' need n is below the target T and their demand is inelastic below the choke price, then (a) under EIP-4844 alone the blob fee falls to its minimum of one wei per unit of blob gas; (b) under EIP-7918 it settles just below the reserve r = 8,192 × execution base fee per blob; (c) blob fees as a share of the execution burn are then 8,192·n/g, where g is gas used per block; and (d) if need is steady, the share of blocks in which the fee is below the reserve is (1 − n/T)/(1 − n/M).

*Argument.* (a) Below target, excess falls by T − n blob-units each block on average, and with inelastic demand nothing stops it; it reaches zero and the fee its minimum [derived]. (b) Once the fee is below the reserve, excess rises by n(M − T)/M per block instead of falling, so the fee climbs back; above the reserve, it falls. The fee therefore oscillates around a point just below r [derived]. (c) Revenue per block is n·r = 8,192·n × base fee, against g × base fee burned by execution; the base fee cancels [derived, an identity]. (d) Over a period in which excess starts and ends at about the same level, the rises below the reserve, n(M − T)/M per block, must balance the falls above it, T − n per block; solving for the share of blocks below gives (1 − n/T)/(1 − n/M) [derived, a stationarity identity].

The simulation confirms each part (output §§3, 5). Without the reserve, at the BPO2 schedule and n = 6.16, the median blob fee is one wei per unit of blob gas and blob revenue is effectively zero; with it, the median fee is 0.97 of the reserve and revenue 0.053 ETH a day [measured, simulation]. The identity predicts blob fees of 0.168 per cent of the execution burn at 30 million gas used per block; the November 2026 day gives 0.055 ETH against 30.7 ETH, or 0.179 per cent [8]. Working backwards, if blobs paid about the reserve, the execution base fee that day averaged about 0.15 gwei (0.151 at exactly the reserve, 0.156 at the simulated median of 0.97 of it) [derived from published counts].

Part (d) gives 79.2 per cent for n = 6.16 at the BPO2 schedule, and the simulation 79.1 per cent; the published count for the day to 12 November 2026 is 5,712 of 7,200, or 79.3 per cent [8]. This is not an independent test of the demand model, since the share follows from the blob count alone. What it confirms is that the mainnet controller behaved as specified that day and that demand was roughly steady [derived; consistent with one published day]. The same identity gives 65.2 per cent at the BPO1 schedule, against 64.8 per cent simulated (output §§3, 5).

The same arithmetic explains the 2025 collapse. Under the Prague schedule without a reserve, the simulated need of 6.16 blobs, slightly above that schedule's target of 6, still leaves the median fee at about a thousandth of today's reserve, because the cap of 9 blobs trims the upper tail of use (output §5); observed use of about two-thirds of the target sent the fee to its minimum, as part (a) predicts [12].

### 4.3 Price discovery is a cliff

**Proposition 2.** With the kinked demand of §4.1, the blob fee is approximately r for every need below the target, and jumps to the level at which use equals the target, c·r·(n/T)^(1/ε) for choke multiple c and elasticity ε, as soon as need exceeds the target. Revenue is discontinuous at n = T when the choke multiple c is greater than one.

*Argument.* Below target, Proposition 1 applies. Above target, excess grows until the fee reduces use to the target, which requires a fee above the choke price; the controller has no stable point between r and the choke [derived].

In the simulation with the choke at ten times the reserve, raising need from 6.16 to 13.6 blobs (2.2 times today's) lifts the median fee only from 0.97 to 1.09 of the reserve; raising it to 14.8 blobs (2.4 times) lifts it to 10.2 times the reserve, and daily blob revenue from 0.14 to 1.25 ETH, a factor of about nine that mainly reflects the assumed choke (output §4) [measured, simulation; magnitude depends on the unknown choke]. Need must grow by T/n = 14/6.16 = 2.27 before scarcity, rather than the reserve, sets the price [derived].

Two consequences follow. First, the price carries almost no information while capacity exceeds need: it tracks the execution base fee, not the value of data. Rollups and the network learn nothing about what data is worth until the cliff is reached. Second, the cliff is where the 2024 regime lived. At a target of 3, need sometimes exceeded the target and fees rose by orders of magnitude [4]. The same need now sits under a target of 14 (output §5: the identical demand that costs 2.5 × 10^-5 ETH a blob at the Cancun schedule costs 1.2 × 10^-6 at BPO2).

### 4.4 Surges are rationed by tips

**Proposition 3.** Since EIP-7691, a full block raises the blob fee by at most 8.2 per cent and an empty block lowers it by at most 14.5 per cent; under the reserve, a full block raises it by 8.2 per cent and an empty block leaves it unchanged. After a jump in need above the target, the fee needs at least ln(p*/p₀)/ln(1.082) blocks to reach the clearing price p* from p₀, and in the meantime blocks are full and inclusion is allocated by tips.

*Argument.* The per-block changes follow from the exponential rule and the parameters: e^((M−T)·131,072/F) − 1 and 1 − e^(−T·131,072/F), which are the same for the Prague schedule and both parameter forks because F was scaled with the target (output §1) [derived]. Under the reserve, excess rises by n(M − T)/M per block, so a full block (n = M) raises it by the same M − T as above target. The minimum climb time follows from the maximum rate.

In the simulation, a jump in need from 6.16 to 30 blobs with the choke at ten times the reserve took 47 blocks (about nine minutes) to bring the fee to within 10 per cent of its clearing level, against a minimum of 38; with the choke at a hundred times, 69 blocks against 67. During the climb 70 and 91 per cent of blocks were full (output §6) [measured, simulation]. In this window the posted price does not allocate; the auction among tips does, which is the condition under which Roughgarden showed EIP-1559 loses its main advantage [13]. A few minutes of tip auction is not a serious cost. The climb may be longer than in the 2024 surges, if the reserve now sits further below rollups' choke price than the 2024 fee floor did [judgement].

### 4.5 Predictions and outcomes

**Proposition 4.** The mechanism has behaved as its designers predicted; demand has not.

| Prediction | Source | Outcome |
|---|---|---|
| The blob fee controls demand when use is near target, and finds a clearing price | EIP-4844 [1] | Held in 2024 when need exceeded a target of 3 [4] |
| When execution costs dominate, the blob fee loses its role and can fall to one wei | EIP-7918 rationale [6] | Held: fee near one wei after May 2025 [12] |
| The reserve keeps the blob fee near 1/16 of the execution price per gas | EIP-7918 [6] | Held: fee below reserve in about 79 per cent of blocks, hovering under it [8]; reproduced (§4.2) |
| Full blocks raise, empty blocks lower the fee by about 8.2 and 14.5 per cent | EIP-7691 [18] | Holds by construction (§4.4) |
| Higher capacity would be used by rollups | implicit in the parameter schedule (inferred) | Not yet: 6.16 blobs on a target of 14 [8]; median 4 after the first fork [9] |
| Blocks with many blobs would propagate reliably after PeerDAS | Fusaka design [7] | Mixed: missed slots rose from about 0.5 to 0.77–1.79 per cent for blocks with 16 or more blobs in the first 40 days; the rise disappeared by April 2026, which the analyst tentatively traced to one client's database problem [9] |

The mechanism's predictions concern what the controller does given demand; they have held [measured, against published data]. The schedule's implicit prediction, as this paper infers it, concerns demand; it has not held [judgement on the prediction; measured on the outcome]. The second is not a failure of design. Capacity was raised to remove a ceiling on rollups' growth, and to show that PeerDAS works. But it has a consequence for revenue that the design accepted rather than solved: until need reaches the target, data is priced by a rule tied to computation, not by its scarcity.

## 5. The four lenses

### 5.1 Technical

The technical constraint on blob capacity is not storage but propagation: a block and its blob data must reach validators within seconds. PeerDAS replaced full download with sampling, so each node's load grows more slowly than capacity. The MigaLabs measurements show the limit is real but not yet binding: blocks with 16 or more blobs were rare (165 to 259 occurrences each in 750,000 slots), missed slightly more often at first, and then no more often [9]. Behaviour at sustained high load remains untested, because demand has not supplied it [9]. The price controller is the other technical object. Its integer arithmetic, its asymmetric response and its new reserve rule all behave exactly as specified (§4), which is what a protocol should do.

### 5.2 Economic

Three economic facts stand out. The first is that the blob price is, for now, administered: it is a fixed fraction of the execution base fee, set by EIP-7918's constant, and it carries no information about the value of data (§4.3). The second is the incidence of cheap data. Rollups' users paid about 2,125 ETH in fees in the 30 days to 11 November 2026; Ethereum received about 1.6 per cent of that for all of rollups' costs there, and about 0.16 per cent in blob fees [8]; the remainder covers rollups' own costs and margins. Cheap blobs are a transfer of surplus from the base layer to rollups and their users. The third is the security budget. Paper 3 found that Ethereum's validators are paid almost entirely by issuance, with fees and MEV a few per cent. Blob fees at today's level add almost nothing: 0.053 ETH a day is about 19 ETH a year. If the network one day wants rollups to pay for the security they use, it will need either demand above target, a higher reserve constant, or a different price for data. The economic literature does not settle which of these is best; Crapis and co-authors' framework suggests that a controller tuned to persistent demand shifts, rather than a fixed target set ahead of demand, would track value more closely [3].

### 5.3 Institutional

Blob capacity is now set by configuration changes agreed by Ethereum's core developers, without new code [11]. This is a sensible engineering choice and an institutional fact: the supply of the network's main product for rollups is a policy variable, set by a small group in public calls, with revenue a by-product. The decision to scale capacity ahead of demand reflects a strategic view, that rollups are Ethereum's route to growth and should be subsidised, which can be argued either way but is not decided by the mechanism. The reserve price is the only point at which the protocol asserts a minimum value for its data, and it was set relative to computation, not to any estimate of what data is worth.

### 5.4 Human and ecological

For users, cheap data is good news. The average Ethereum transaction cost about $0.15 in January 2026 [15], and rollup transactions far less. The beneficiaries are the people who use rollups for payments and trading, and the rollups themselves. The cost falls on ETH holders as a group, through lower burn and so higher net issuance, and on the network's security if revenue matters for it later. The ecological footprint of blobs is small: blob data is kept for about 18 days and sampled rather than downloaded in full. Galaxy estimated that consensus nodes held about 44.6 gigabytes of unpruned rollup data in May 2025 [12]. Paper 25 of this series discussed the footprint of proof-of-stake networks as a whole.

## 6. Synthesis

Blockspace is priced well when demand presses on supply and poorly when it does not. Ethereum's controllers find a clearing price quickly and predictably when use exceeds target; below target, there is no price to find, and the outcome is whatever floor the rules impose. Since December 2025 the blob market has been firmly in the second regime. The price of rollup data is now 1/16 of the price of computation per unit of gas, by rule; the market will not reveal what data is worth until rollups need 2.3 times as much as they use today; and when that happens, if rollups' need is as inelastic as 2025 suggests, the price will jump rather than climb. The mechanics follow from the specifications and are reproduced from them; the published share of blocks below the reserve matches the specification's own stationarity identity. What did not follow from the specifications was demand, and it is demand, not mechanism, that has left the network earning almost nothing from the rollups it was redesigned to serve. The design of the fee mechanism is close to the best the theory allows. The open question is not how to price blockspace but how much of it to supply, and that is a strategic choice the mechanism cannot make.

## 7. The strongest case against

*Revenue does not matter.* The point of blobs was to make rollups cheap, not to earn money; the base layer is paid by issuance and by execution fees, and blob revenue was never meant to fund security. On this view the 0.16 per cent is a success. The answer is that this is a coherent position, and the paper does not dispute it; the paper's claim is narrower, that revenue from data is now set by a rule tied to computation and will remain so until demand reaches the target.

*Demand will catch up.* Rollup use has grown quickly before; a target of 14 may be reached within a year or two, and then the cliff will be climbed. Possibly. But the history since 2024 is that each capacity increase was followed by use below the new target, and some rollups have moved data to cheaper alternative data-availability layers. The paper takes no position on the future path of demand.

*The kinked demand curve is assumed.* Yes. If rollups' demand were smoothly elastic below the choke price, the fee without a reserve would settle above one wei, and the cliff would be a slope. The 2025 evidence, with fees at one wei and use at two-thirds of target, favours inelastic need; the claim is a judgement on that evidence.

*One day of data.* Several figures rest on a single day reported by one author from public block data [8]. The 79 per cent agreement is expected from the identity of Proposition 1(d) and tests only that the controller ran as specified. The other facts (use far below target, fees near the reserve) are supported by several sources [9][14].

## 8. What would change the conclusion

- Sustained blob use near or above the target of 14, with the fee well above the reserve, would end the regime this paper describes and test Proposition 2's cliff.
- A gradual rise in the blob fee as use approached target, rather than a jump, would show that rollups' demand is elastic below the choke, contrary to §4.1.
- A further increase in capacity followed by use rising to fill it would contradict the pattern of §4.5.
- A change to EIP-7918's constant, or a new pricing rule for data, would change Proposition 1's identity. As of 8 December 2026 none is scheduled: the Glamsterdam upgrade (live on Sepolia, due on the Hoodi test network on 15 December, no mainnet date) leaves blob parameters at 14 and 21, though its separate pricing of state-creation gas (EIP-8037) could move the execution base fee that the reserve tracks.

## 9. What is declined

- *Live measurement.* This environment cannot reach Ethereum nodes or block explorers, so published counts are used. The script can be run against real block headers (blob gas used, excess blob gas and base fees) to reproduce §4.2's statistics for any period.
- *Alternative data-availability layers* (Celestia, EigenDA, Avail) and their pricing are treated in paper 15.
- *Execution gas pricing* beyond what is needed here, including multidimensional gas proposals for computation, storage and calldata, is touched on only through [3] and [5].
- *Bitcoin's fee market after its block subsidy falls* belongs to paper 3's security-budget question.

## Related papers in this series

Paper 3 (*Who Pays for Security*) on issuance and fees in validators' income; paper 10 (*The Order of Things*) on tips and MEV; paper 15 (*Rollups and the Data Question*) on data availability; paper 25 (*The Physical Footprint*).

## Appendix A. Computation

`code/11-pricing-blockspace/fees.py` (Python, NumPy) writes `output.txt`. Sections: (1) per-block fee changes by schedule; (2) reserve prices and the burn identity, checked against the November 2026 day; (3) today's regime with and without the reserve; (4) the lift-off as need grows; (5) the same need under each schedule, with and without the reserve; (6) the step response to a surge. The seed is fixed.

| Quantity | Value | Source |
|---|---|---|
| Max fee change per block, Cancun | +12.5% / −11.1% | output §1 |
| Max fee change per block, Prague, BPO1, BPO2 | +8.2% / −14.5% | output §1 |
| Reserve per blob at 0.15 gwei base fee | 1.23 × 10^-6 ETH | output §2 |
| Blob/execution burn, identity (n = 6.16, g = 30M) | 0.168% | output §2 |
| Same, published day | 0.179% | output §2, [8] |
| Implied execution base fee (at the reserve) | 0.151 gwei | output §2 |
| Median fee / reserve, BPO2, n = 6.16 | 0.97 | output §3 |
| Blocks below reserve: identity / simulated / published | 79.2% / 79.1% / 79.3% | output §3, [8] |
| Median fee without reserve | 1 wei per blob gas | output §3 |
| Median fee / reserve at need × 2.2 and × 2.4 (c = 10) | 1.09, 10.2 | output §4 |
| Surge climb, c = 10 and 100 (blocks; minimum) | 47 (38); 69 (67) | output §6 |

## Claim status summary

| Claim | Status |
|---|---|
| EIP-1559 is incentive compatible for users unless the base fee is too low for demand | established [13] |
| No fee mechanism has all three incentive properties in every situation | established [2] |
| Blob use far below the target since Fusaka; fees near the reserve | measured [8][9][14] |
| Proposition 1 (a), (b), (c) | derived; simulation |
| Share of blocks below reserve = (1 − n/T)/(1 − n/M); matches the published day | derived (stationarity identity); consistent with one published day |
| Proposition 2: price discovery is a cliff; need must grow 2.27× | derived under kinked demand; magnitude depends on unknown choke |
| Kinked (inelastic below choke) demand | judgement from 2025 evidence [12] |
| Proposition 3: +8.2% / −14.5% per block; surges rationed by tips | derived; simulation |
| Proposition 4: mechanism predictions held, demand prediction did not | measured against published data |
| Rollups paid Ethereum ~1.6% of their users' fees in all L1 costs, ~0.16% in blob fees (30 days to 11 Nov 2026) | measured, second-hand [8] |

## References

[1] Buterin, V., Feist, D., Loerakker, D., Kadianakis, G., Garnett, M., Taiwo, M. and Dietrichs, A. (2022). EIP-4844: Shard blob transactions. Ethereum Improvement Proposals, created 25 February 2022, status Final. https://eips.ethereum.org/EIPS/eip-4844

[2] Chung, H. and Shi, E. (2023). Foundations of transaction fee mechanism design. *ACM-SIAM Symposium on Discrete Algorithms (SODA 2023)*. arXiv:2111.03151. https://arxiv.org/abs/2111.03151

[3] Crapis, D., Moallemi, C. C. and Wang, S. (2023). Optimal dynamic fees for blockchain resources. arXiv:2309.12735, 22 September 2023. https://arxiv.org/abs/2309.12735

[4] CryptoSlate (2026). Ethereum's surprising usage drop suggests the network solved the wrong problem with Fusaka upgrade. Undated (data to about March 2026). https://cryptoslate.com/?p=514786

[5] Diamandis, T., Evans, A., Chitra, T. and Angeris, G. (2023). Designing multidimensional blockchain fee markets (arXiv title: Dynamic pricing for non-fungible resources: designing multidimensional blockchain fee markets). *5th Conference on Advances in Financial Technologies (AFT 2023)*, LIPIcs 282, 4. arXiv:2208.07919. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.AFT.2023.4

[6] Elowsson, A., Adams, B. and D'Amato, F. (2025). EIP-7918: Blob base fee bounded by execution cost. Ethereum Improvement Proposals, created 25 March 2025, status Final. https://eips.ethereum.org/EIPS/eip-7918

[7] Ethereum Foundation (2025). Fusaka mainnet announcement. 6 November 2025. https://blog.ethereum.org/2025/11/06/fusaka-mainnet-announcement

[8] Grey, K. M. (2026). Who pays for the cheap layer 2? Substack, 24 November 2026 (block data for 11–12 November 2026). https://katemgrey.substack.com/p/who-pays-for-the-cheap-layer-2

[9] Leobago (MigaLabs) (2026). Blob analysis after Fusaka and BPO updates. Ethereum Research forum, 14 January 2026, with follow-up of 9 April 2026. https://ethresear.ch/t/blob-analysis-after-fusaka-and-bpo-updates/23853

[10] Leonardos, S., Monnot, B., Reijsbergen, D., Skoulakis, S. and Piliouras, G. (2021). Dynamical analysis of the EIP-1559 Ethereum fee market. *3rd ACM Conference on Advances in Financial Technologies (AFT 2021)*. arXiv:2102.10567. https://arxiv.org/abs/2102.10567

[11] Mackey, M. and Kripalani, R. (2025). EIP-7892: Blob parameter only hardforks. Ethereum Improvement Proposals, created 28 February 2025, status Final. https://eips.ethereum.org/EIPS/eip-7892

[12] Pokorny, Z. (2025). The state of Ethereum blobs and blob market post-Pectra. Galaxy Research, 15 May 2025. https://www.galaxy.com/insights/research/ethereum-blob-market-post-pectra/

[13] Roughgarden, T. (2020). Transaction fee mechanism design for the Ethereum blockchain: an economic analysis of EIP-1559. arXiv:2012.00854, 1 December 2020. https://arxiv.org/abs/2012.00854

[14] Spark (2026). The blob glut: why cheap Ethereum data is squeezing L2 profit margins. 18 November 2026. https://www.spark.money/research/ethereum-blob-surplus-l2-profitability-squeeze

[15] The Block (2026). Ethereum daily transactions surge to all-time high as gas fees fall to record lows. 18 January 2026. https://www.theblock.co/news/ecosystems/2026-01-18-ethereum-daily-transactions-surge-to-all-time-high-as-gas-fees-fall-to-record-lows-386079

[16] The Block (2026). Ethereum rolls out final planned Blob Parameters Only fork as final step in Fusaka upgrade. 7 January 2026. https://www.theblock.co/post/384709/ethereum-rolls-out-final-planned-blob-parameters-only-fork-as-final-step-in-fusaka-upgrade

[17] alloy-rs (2026). alloy-eips crate, module eip7892 (mainnet blob schedule: BPO1 target 10, max 15, update fraction 8,346,193; BPO2 target 14, max 21, update fraction 11,684,671). Version 1.7.2. https://docs.rs/alloy-eips/1.7.2/src/alloy_eips/eip7892.rs.html

[18] Jayanthi, P., Wahrstätter, T., Calder-Mason, S., Davis, A. and Dietrichs, A. (2024). EIP-7691: Blob throughput increase. Ethereum Improvement Proposals, created 17 April 2024, status Final. https://eips.ethereum.org/EIPS/eip-7691

---

*v0.2 draft, 8 December 2026. Inputs as of May 2025 to 24 November 2026. Changes from v0.1 after a cold read and reference audit: the agreement between simulated and published shares of blocks below the reserve recast as a stationarity identity of the controller (Proposition 1(d)), which tests that the controller ran as specified, not the demand model; the 1.6 per cent separated into all L1 costs (1.6 per cent) and blob fees (0.16 per cent); the cliff of Proposition 2 and its size made conditional on the kinked-demand assumption and the unknown choke price; MigaLabs' window (40 days) and miss rates corrected; an invented unit removed from the CryptoSlate figure; the Diamandis and Leonardos citations narrowed to what the papers say; the implied base fee given as about 0.15 gwei; an unsupported comparison with 2024 labelled as judgement; Glamsterdam's status noted; the script's burn-in applied to the below-reserve statistic.*
