---
title: "The Physical Footprint"
subtitle: "What blockchains consume in electricity, hardware, water and grid capacity, measured per unit of the security they buy rather than per transaction, and what sets that amount"
series: "The Second Anthology"
part: "V. Society, environment and law"
number: 25
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (equilibrium energy, energy per unit of security, thermodynamic floor, hardware turnover), with a literature synthesis"
---

# The Physical Footprint

*What blockchains consume in electricity, hardware, water and grid capacity, measured per unit of the security they buy rather than per transaction, and what sets that amount*

The Second Anthology · Paper 25 · v0.2 draft · 8 December 2026

---

## Abstract

Bitcoin consumed electricity at an annualised rate of about 138 TWh in mid-2024 and about 190 TWh in December 2025, according to the Cambridge Centre for Alternative Finance's surveys of miners; by the same surveys, 52 and then 59 per cent of that electricity came from renewable and nuclear sources. Ethereum, after it replaced mining with staking in September 2022, consumes about 7.9 GWh a year, roughly 0.9 MW of continuous power; Solana consumes about 13.5 GWh. This paper asks what sets these quantities, and measures them against the security each chain buys rather than against its transactions, which the literature agrees is a misleading denominator. It shows, first, that a proof-of-work chain's electricity in equilibrium equals the share of miner revenue that competition spends on power, divided by the price of power (Proposition 1). Hardware efficiency enters only through that share: at a given share, better chips raise the hash rate, not the energy. Second, it shows that each dollar of the hourly cost an attacker must bear against proof of work is backed by roughly φ/p kilowatt-hours of honest electricity, about 13 to 22 kWh at the median price miners report, whatever the chain is worth (Proposition 2). Bitcoin spends 142 to 196 Wh of electricity a year per dollar of value it secures, on survey energy figures from 2024 and 2025 set against December 2026 values; Ethereum spends 0.026 Wh, a ratio of 5,500 to 7,600. Third, it estimates the thermodynamic floor. At about 3×10⁵ irreversible bit operations per double SHA-256 hash, Landauer's bound is about 9×10⁻⁴ J per terahash, some 11,000 times below the best mining machine shipped in 2026 (9.5 J/TH): run at that floor, the whole Bitcoin network would draw about as much power as Ethereum does today. But the floor does not bound miners' spending, because competition drives spending towards revenue at any efficiency; approaching the floor would move spending from electricity to chips, not remove it (Proposition 3). Fourth, it shows that two published e-waste estimates that differ thirteen-fold (30.7 kt a year for 2021, 2.3 kt for 2024) rest on different conventions about hardware life and about whether recycled machines count, and that on a single fleet the conventions alone differ by a factor of about 50. Grid flexibility is real but small: miners in the Cambridge survey curtailed 888 GWh in 2023, about 1.3 per cent of their implied use, and the flexible load is now being converted to artificial-intelligence data centres, a load this paper judges less flexible. The conclusion is that a proof-of-work footprint is a monetary quantity before it is a physical one: its size is governed by the security budget, and it changes when the budget changes. A proof-of-stake footprint is set by the number of nodes and is unrelated to security.

## Plain-language summary

Bitcoin uses about as much electricity as a mid-sized country, and Ethereum, since 2022, uses about as much as a thousand homes. People often compare these numbers per transaction, but a blockchain's electricity does not depend on how many transactions it processes, so this paper compares them per unit of protection against attack instead. The main finding is that Bitcoin's electricity use is set by money, not by machines. Miners compete until they spend most of what they earn, and most of what they spend goes on electricity, so the network's power use is roughly its miners' income divided by the price of power. Better machines do not reduce it; they only let miners do more hashing with the same power. When the miners' income halves, which the protocol schedules every four years, power use tends to fall with it unless the price of bitcoin rises. The laws of physics allow mining to be about ten thousand times more efficient than it is, but even perfect machines would not shrink the footprint, because miners would still spend their income: on chips rather than on power. Proof-of-stake chains such as Ethereum work differently. Their protection comes from money that attackers would lose, not from electricity, so their power use is tiny and has nothing to do with how secure they are. The paper also looks at waste hardware, water, and the claim that miners help power grids by switching off when demand peaks. That claim is true but the amounts are small, and many miners are now turning their sites into data centres for artificial intelligence, which do not switch off.

## 1. The question

What do blockchains consume in physical resources, what sets that amount, and how should it be measured?

Paper 3 of this series (*Who Pays for Security*) traced where each chain's security payment goes. On Bitcoin, about $8 billion a year at December 2026 prices passes from holders, through dilution, to miners, and in a competitive market most of it is consumed. That paper left open what it is consumed on. This paper follows the money into the physical world: electricity, hardware, cooling water, land, and the grid connections that carry the power.

The question matters for three reasons. The first is scale: Bitcoin's electricity use is about half a per cent of the world's [7], and how that use is measured shapes public policy, including the European Union's disclosure rules for crypto-assets [22]. The second is that the most common measure, energy per transaction, is known to be misleading [26, 29], and no replacement measure has been widely adopted. The third is that the physical footprint is where the design choice between proof of work and proof of stake becomes most visible to people who never use either. This paper treats the footprint as a consequence of a mechanism and asks what in the mechanism determines it.

The paper proceeds as follows. Section 2 gives the background and terms. Section 3 surveys the state of measurement. Section 4 is the investigation: three estimates of Bitcoin's electricity and a proposition explaining why they agree; energy per unit of security across three chains; the thermodynamic floor; a reconciliation of e-waste estimates; and the evidence on grid flexibility. Sections 5 to 9 give the four lenses, the synthesis, the strongest case against, what would change the conclusion, and what is declined.

## 2. Background

### 2.1 Why proof of work consumes energy

In proof of work, the right to add the next block goes to whoever first finds a number that, hashed together with the block, gives a result below a target [28]. No method is known that is faster than trying candidates one by one, so the chance of winning is proportional to the number of hashes tried. Each hash costs energy in the circuit that computes it. The network adjusts the target every 2,016 blocks so that, however many hashes the miners try, a block is found about every ten minutes. Adding machines therefore does not make blocks faster; it makes each block harder.

The energy is not incidental. An attacker who wants to rewrite recent history must out-hash the honest miners, and so must spend at least as much on hashing for as long as the attack lasts. The cost of the honest miners' hashing is the barrier [5]. Papers 2 and 3 of this series put that barrier at roughly $0.91 million for each hour of majority hash rate at December 2026 prices, a floor rather than a market price because no rental market for a majority of Bitcoin's hash exists.

### 2.2 Why proof of stake does not

In proof of stake, the right to add blocks goes to holders who lock up the chain's own token as a deposit, in proportion to the size of the deposit [30]. An attacker must acquire a large share of the deposits, and on Ethereum a validator who signs two conflicting histories loses its deposit. The barrier is capital at risk rather than energy spent. Running a validator requires a computer that stays online, and nothing more physical: the protocol does not reward computing more.

### 2.3 Terms used below

- **Hash rate.** Hashes tried per second across the network. Bitcoin's was about 1,033 EH/s (1.033 × 10²¹ hashes a second) as a seven-day average on 23 November 2026 [23].
- **J/TH.** Joules per terahash, the efficiency of mining hardware: the energy needed for 10¹² hashes. Lower is better.
- **PUE.** Power usage effectiveness: total site power divided by the power drawn by the computing equipment. The Cambridge index assumes 1.10 in its central estimate [8].
- **Hashprice.** Miner revenue per unit of hash rate per day, usually in dollars per PH/s per day.
- **φ (phi).** In this paper, the share of miners' revenue spent on electricity.
- **Landauer's bound.** The minimum heat dissipated when one bit of information is erased: kT ln 2, where k is Boltzmann's constant and T the temperature [25].
- **Value secured.** As in paper 3: the market value of the native coin plus stablecoins issued on the chain.

## 3. State of the art

### 3.1 How Bitcoin's electricity is measured

There are three families of method, and they answer slightly different questions.

**Bottom-up from hardware.** The Cambridge Bitcoin Electricity Consumption Index (CBECI) multiplies the network's hash rate by the efficiency of the hardware that is profitable at an assumed electricity price of $0.05 per kWh [8]. It publishes a lower bound (all miners use the most efficient machine, PUE 1.01), an upper bound (all use the least efficient machine still profitable, PUE 1.20) and a best guess (a weighted mix, PUE 1.10). The method depends on knowing what hardware is running, which nobody observes directly.

**Surveys of miners.** The Cambridge Centre for Alternative Finance (CCAF) surveyed mining companies representing about 48 per cent of global mining activity for its *Digital Mining Industry Report*, published in April 2025 [6, 7]. It estimated 138 TWh a year, about 0.5 per cent of world electricity, as of mid-2024, with 52.4 per cent from sustainable sources (42.6 per cent renewables, 9.8 per cent nuclear), 38.2 per cent from natural gas and 8.9 per cent from coal, and emissions of 39.8 MtCO₂e by the survey method. Coal's share had fallen from 36.6 per cent in CCAF's 2022 estimate. Preliminary results presented in July 2026 put the annualised rate at about 190 TWh in December 2025, with 59.4 per cent sustainable, hydropower overtaking gas as the largest single source, and emissions of about 48 MtCO₂e [16]. These are survey results from a little over half the hash rate and are labelled preliminary.

**Top-down from revenue.** Economists starting from Budish argue that in a competitive mining market the cost of mining approaches its revenue [5]. If the share of cost that is electricity and the price of electricity are known, the energy follows. This method is less often used for estimation, but it explains why the other two agree, and it is the basis of Proposition 1 below.

### 3.2 Ethereum and the Merge

Before September 2022 Ethereum also used proof of work. The Crypto Carbon Ratings Institute, in a study commissioned by ConsenSys, estimated its consumption at about 23 TWh a year before the switch and about 2,600 MWh after it, a reduction of about 99.99 per cent [20]. In 2026 CCAF published *Ethereum After the Merge – A Change in Power*, the first independent measurement with node-level precision [9, 13]. It found about 8,522 discoverable nodes, a network-weighted average of about 105 W per node (18 W median for home set-ups, 152 W for workstation-class machines), total consumption of about 7.87 GWh a year (0.90 MW continuous), emissions of about 2.37 ktCO₂e, and a power draw more than 99.9 per cent below the roughly 2.4 GW of pre-Merge mining. About 64 per cent of nodes run in cloud or enterprise data centres, and the United States, Germany, Finland and France host about 62 per cent of them.

### 3.3 Other proof-of-stake chains

CCAF's 2026 study compared about eight proof-of-stake networks on a market-adjusted basis. As reported, Ethereum used about 33 kWh per $1 million of market value, second-lowest after BNB Chain, while Solana used about 283 kWh per $1 million and the most energy in total, about 13.48 GWh a year [12]. The Solana Foundation's own dashboard, maintained by the Crypto Carbon Ratings Institute, projected about 8,755 MWh for 2024 and 0.00412 Wh per transaction [31]. The two Solana estimates differ by about half, and the sources found do not explain the difference.

### 3.4 Hardware, water and land

De Vries and Stoll estimated Bitcoin's electronic waste at 30.7 kilotonnes a year as of May 2021, about the small IT and telecommunications waste of the Netherlands, rising to 64.4 kt at early-2021 peak prices [19]. Their estimate rests on an assumed short economic life of mining machines. CCAF's 2025 report estimated mining-related e-waste at about 2.3 kt for 2024 and reported that 86.9 per cent of decommissioned units were resold, repurposed or recycled [6]. De Vries estimated Bitcoin's water footprint at over 1,600 gigalitres in 2021, and projected 2,300 GL for 2023 [18]. Chamanara, Ghaffarizadeh and Madani, for the United Nations University, estimated that in 2020–2021 Bitcoin mining used 173 TWh, emitted 86 MtCO₂, used 1.65 km³ of water and occupied 1,870 km² of land, with 67 per cent of its electricity from fossil fuels [10]. Both water and land estimates depend on where mining happened, and the geography has since moved from China and Kazakhstan towards the United States, which CCAF found hosted 75.4 per cent of surveyed activity [7].

### 3.5 Methodology critiques

Lei, Masanet and Koomey reviewed the literature on blockchain energy use and identified methodological lapses that distort it, recommending clear system boundaries and transparent hardware assumptions [26]. Sai and Vranken's systematic review of 128 studies found that 79 per cent did not assess the reliability of the external data they used, that about 43 per cent did not share their data, and that common flaws included single-hardware assumptions, extrapolation from partial location data and unsupported lifespan and electricity-price assumptions [29]. Both reviews note that Bitcoin's electricity is consumed per block rather than per transaction, so that dividing energy by transactions produces a number that does not respond to transactions.

### 3.6 The gap

The literature measures the footprint well and explains it less well. Per-transaction figures are known to mislead; per-value figures, such as CCAF's kWh per $1 million of market value, are a step forward but compare unlike things, because the market value of a proof-of-work coin does not determine its energy and the market value of a proof-of-stake coin does not determine its security. No widely used measure ties energy to the quantity the energy buys. This paper proposes one, derives what sets it, and estimates the physical floor beneath it.

## 4. Investigation

All figures in this section come from the script `code/25-physical-footprint/footprint.py`, whose output is reproduced in Appendix A. Prices are those of paper 3 (7 December 2026: bitcoin $48,284); hash rate and hashprice are those of 23 November 2026 [23], when bitcoin traded at about $61,600. The fall between the two dates matters for section 4.1 and is discussed there.

### 4.1 Three estimates of Bitcoin's electricity, and why they agree

**Survey.** CCAF's two estimates are 138 TWh (mid-2024) and 190 TWh (December 2025 rate). Hash rate in December 2025 was a little above 1,000 EH/s [15], close to November 2026's, so the second implies a fleet average of about 21 J/TH including cooling overhead, consistent with a fleet mixing 2023–2026 machines with older ones.

**Bottom-up.** If the whole network ran Bitmain's S21, the common machine of 2024 (200 TH/s at 3,500 W, 17.5 J/TH [4]), at PUE 1.10, it would draw 19.9 GW, or 174 TWh a year. If it ran only the S23 Hydro shipped in May 2026 (9.5 J/TH [21]), 95 TWh. At a fleet average of 25 J/TH, 249 TWh.

**Top-down.** Miners' revenue at 7 December prices is about $7.99 billion a year (paper 3). CCAF's survey gives a median electricity price of $45 per MWh, or $55.5 per MWh all-in [6].

**Proposition 1 (equilibrium energy).** *If mining is competitive and in steady state, a proof-of-work network's annual electricity is E = φR/p, where R is miners' annual revenue, p the price of electricity paid by the marginal miner, and φ the share of revenue spent on electricity. Hardware efficiency enters only through φ: at a given φ, efficiency gains raise the hash rate, not the energy.*

*Argument.* With free entry, miners add machines until the last machine earns only its costs, so total cost approaches R. Electricity is a share φ of that cost, so pE = φR. An improvement in J/TH lowers the electricity each hash needs, which makes mining profitable for more machines, which raises the hash rate until the difficulty adjustment restores the ten-minute block and profits return to zero. The electricity spent per block is again φR/p per year; the hashes per block are higher. *Status: derived, from the zero-profit condition used by Budish [5]. It is the mining case of the rebound effect Jevons described for coal [24]: efficiency in using a resource need not lower consumption of it. Here the protocol pays a fixed total reward whatever the hash rate, so demand for hashes is unit-elastic: total spending on hashing is fixed by the reward, and cheaper hashes are simply bought in greater number.*

With φ between 0.6 and 1.0 and p at the median $45 per MWh, Proposition 1 gives 107 to 178 TWh at 7 December revenue. The survey estimates and the all-S21 bottom-up estimate fall in or near that band; the bottom-up bounds for an all-new or an old fleet (95 and 249 TWh) bracket it. The proposition also says something the others cannot. The 190 TWh rate was measured in December 2025, when bitcoin traded near $90,000; at 7 December 2026 revenue it would cost $8.55 billion a year at the median price, 107 per cent of revenue. This is a comparison across dates, not a measurement of present use, but it says that the December 2025 rate cannot be sustained at today's price. The hashprice data agree. At November's hashprice of $29.36 per PH/s per day, an S21 at $45 per MWh spent 71 per cent of its revenue on electricity and a 25 J/TH machine 101 per cent; at December's lower bitcoin price the same machines spend roughly 90 and 130 per cent. Older machines must switch off, and Proposition 1 predicts that the network's electricity falls until φ returns below one. The record supports the direction: difficulty fell 19.9 per cent from its November 2025 peak to July 2026 as the bitcoin price fell about 47 per cent over twelve months [15].

*Corollary (halvings).* The block subsidy halves in 2028. At December 2026's price and fees, gross revenue falls from $7.99 billion to $4.02 billion (paper 3), and Proposition 1 gives 54 to 89 TWh. Bitcoin's electricity therefore follows its price and its issuance schedule, not its technology. *Status: derived; conditional on price and on φ and p staying in their present ranges.*

Two cautions apply. First, φ is not a constant. It is the share of a miner's costs that is electricity rather than hardware, sites, labour and return on capital, and it depends on the price of chips relative to the price of power. Section 4.3 shows why this matters. Second, the market is rarely in steady state: miners run machines at a loss for months when they expect prices to recover, and CCAF's surveys capture the stock of machines rather than the marginal one. Proposition 1 describes where the footprint tends, not where it is on a given day.

### 4.2 Energy per unit of security

Energy per transaction is the wrong denominator because a proof-of-work chain's electricity does not respond to its transactions, and a proof-of-stake chain's electricity does not respond to anything much. The right denominator is the thing the electricity buys. Two measures follow.

**Per dollar of value secured.** Table 1 divides each chain's annual electricity by the value it secures (coin plus stablecoins, from paper 3).

*Table 1. Annual electricity per dollar of value secured.*

| | Energy per year | Value secured | Wh per $ secured per year |
|---|---|---|---|
| Bitcoin (CCAF, Dec 2025 rate) | 190 TWh | $971bn | 196 |
| Bitcoin (CCAF, mid-2024) | 138 TWh | $971bn | 142 |
| Ethereum | 7.87 GWh | $308bn | 0.026 |
| Solana | 13.48 GWh | $52bn | 0.26 |

Per dollar secured, Bitcoin spends 5,500 to 7,600 times as much electricity as Ethereum, and Solana ten times as much as Ethereum. *Status: measured from cited inputs.* The ratio is not a law. Bitcoin's figure falls as its price rises (the denominator grows and, until revenue grows, the numerator does not), and Ethereum's falls with price too, because its node count does not depend on price.

**Per dollar of attack cost.** The better measure ties electricity to the cost an attacker must bear.

**Proposition 2 (the exchange rate of proof of work).** *On a proof-of-work chain in equilibrium, each dollar of the hourly cost an attacker must bear to hold a majority of the hash rate is backed by about φ/p of honest electricity, independent of the value the chain secures, and of hardware efficiency except through φ.*

*Argument.* Paper 2 and Budish [5] put the attack cost per hour at no less than roughly the honest miners' revenue per hour, R/8,760. By Proposition 1, the honest miners' electricity per hour is φR/(8,760p). The ratio is φ/p. Proposition 2 is Proposition 1 restated per unit of attack cost (E/R = φ/p), and holds as far as Proposition 1 does. *Status: derived.* At p = $45 per MWh and φ between 0.6 and 1.0, φ/p is 13 to 22 kWh per dollar. Setting CCAF's 138 and 190 TWh against the $0.91 million an hour of paper 3 gives 17 and 24 kWh per dollar; this mixes energy measured in 2024 and 2025 with revenue at December 2026 prices, and the 190 TWh figure lies above the equilibrium band for the reason given in section 4.1.

Proposition 2 says that proof of work converts dollars of security into kilowatt-hours at a fixed rate set by the price of power. To double the cost of an hour of attack, one must double the honest miners' revenue, and the electricity doubles with it. No technical change alters the rate; only cheaper power, which makes it worse per dollar, or a lower φ, which moves the cost elsewhere (section 4.3).

Proof of stake has no corresponding rate. Ethereum spends about 0.37 Wh of electricity a year per dollar of the stake that would be destroyed by a conflicting finalisation (a third of the stake, $21.6 billion, paper 3). Solana spends about 2.5 Wh per dollar of the stake an attacker would need under its 20 per cent threshold, which is not slashable. These figures fall as the token price rises and as nodes become more efficient, and would not rise if the chain secured ten times as much. *Status: measured from cited inputs.* The electricity of a proof-of-stake chain is a cost of running a distributed database; it is not what buys the security. What buys the security is the opportunity cost of locked capital, which paper 3 showed is largely a transfer among holders rather than a consumption of resources.

**Emissions.** On the same basis, Bitcoin emits about 41 ktCO₂e a year per $1 billion secured (CCAF's 39.8 Mt survey figure) and Ethereum about 0.008 kt. *Status: measured.* CCAF also gives a location-based figure for Bitcoin of 69.6 Mt, which would raise Bitcoin's figure by three-quarters [6, 16].

### 4.3 The thermodynamic floor

How far could hardware improve? The relevant physical limit is Landauer's: erasing a bit of information in an environment at temperature T dissipates at least kT ln 2 of heat [25]. The bound was confirmed experimentally on a single-bit memory by Bérut and colleagues in 2012 [3]. At 300 K it is 2.87 × 10⁻²¹ J.

A double SHA-256 evaluation, the work of one Bitcoin hash, involves about 1,800 32-bit additions and about 18,000 nonlinear Boolean operations, according to a 2026 gate-level costing for quantum circuits [17]. In conventional irreversible logic each 32-bit addition is on the order of 150 gate operations, so a hash involves on the order of 3 × 10⁵ irreversible bit operations. Taking 10⁵ to 10⁶ as the range:

*Table 2. The Landauer floor for Bitcoin mining at 300 K.*

| Bit operations per hash | Floor (J/TH) | Gap to S23 Hydro (9.5 J/TH) | Gap to S21 (17.5 J/TH) | Whole network at the floor |
|---|---|---|---|---|
| 1 × 10⁵ | 2.9 × 10⁻⁴ | 33,000× | 61,000× | 0.30 MW |
| 3 × 10⁵ (central) | 8.6 × 10⁻⁴ | 11,000× | 20,000× | 0.89 MW |
| 1 × 10⁶ | 2.9 × 10⁻³ | 3,300× | 6,100× | 3.0 MW |

*Status: derived; the bit-operation count is an order-of-magnitude estimate.* About 13 doublings of efficiency separate the best 2026 machine from the floor. At the central estimate, Bitcoin's entire hash rate, run at the Landauer bound, would draw about 0.89 MW, the same as the whole of Ethereum today (0.90 MW). The coincidence is not meaningful, but it is a useful picture of the gap between engineering and physics.

Landauer's bound applies to erasure, not to computation as such. Bennett showed in 1973 that any computation can in principle be made logically reversible, so that no information is erased and no minimum heat is required [2]. A hash function's final comparison against the target discards information, but the internal work need not. So even the floor in Table 2 is not absolute.

None of this bounds the footprint.

**Proposition 3 (the floor does not bind).** *Improvements in hardware efficiency, up to and beyond the Landauer bound, do not reduce miners' total spending in equilibrium. They lower φ, and so the electricity, and move the spending from electricity to hardware. How much of the hardware spending is physical consumption, rather than design, margin and labour, is not known.*

*Argument.* By Proposition 1, spending on all mining costs approaches R whatever the efficiency. If machines became ten thousand times more efficient, each would hash ten thousand times more for the same power, the difficulty would rise to match, and miners would keep adding machines until spending again reached R. With electricity per hash near zero, almost all of R would be spent on chips, so φ would fall towards zero and E = φR/p would fall with it. But the chips would be bought, fabricated, powered in their manufacture and discarded at a rate set by R. *Status: derived for spending; the physical share of chip spending is unknown (section 9).* The thermodynamic floor therefore governs the composition of miners' spending (energy at the mine against chips, whose price includes energy and materials in the fab and the landfill as well as design and margin), not its total, which is set by the security budget.

The first anthology reached part of this conclusion from the other direction. Its paper *What the Burn Buys* argued that Bitcoin's heat is the certificate of its cost rather than a tax on it, that heat proportional to security is a design choice rather than a law, and that because Landauer prices erasure rather than computation, a sufficiently reversible miner would decouple hashes from joules while leaving security, which rests on cost, intact. Proposition 3 adds the economic half: decoupling hashes from joules would not decouple miners' spending from the budget.

### 4.4 Hardware: two estimates of e-waste and what each counts

The two published e-waste estimates differ by a factor of 13: 30.7 kt a year for 2021 [19] and 2.3 kt for 2024 [6]. They are not two measurements of one quantity. They rest on different conventions, and the conventions alone produce a larger gap than the one published.

De Vries and Stoll assume that a mining machine's economic life is under 1.29 years, and count every retired machine as waste, whether or not it is later recycled [19]. CCAF's 2025 report projects that 61.8 EH/s, 11.1 per cent of the network's hash rate, would be phased out by the end of 2024, that 86.9 per cent of it would be repurposed or recycled, and counts only the remaining 13.1 per cent, about 2.3 kt, as actual e-waste [6]. A phase-out of 11.1 per cent a year corresponds to a life of about nine years.

The effect of the conventions can be seen by applying both to one fleet. If November 2026's 1,033 EH/s were all S21-equivalent machines of 200 TH/s and 15.4 kg each [4], the fleet would be about 5.2 million units weighing about 80 kt.

*Table 3. Annual e-waste from one S21-equivalent fleet (79.5 kt) under each source's convention.*

| Convention | Retired per year | Counted as waste |
|---|---|---|
| De Vries and Stoll: life 1.29 years, all retirements counted | 62 kt | 62 kt |
| CCAF: 11.1% of hash rate retired a year, 13.1% counted | 8.8 kt | 1.2 kt |
| Intermediate: life 4 years, 13.1% counted | 20 kt | 2.6 kt |

*Status: derived; the fleet is a simplification, and older machines weigh more per terahash.* On one fleet, the two conventions differ by a factor of about 53: a factor of 7 from the assumed life and 7.6 from whether recycled machines count. The published gap of 13 is smaller because the fleets differ: the 2021 fleet was smaller, and the machines CCAF expected to retire in 2024 were older and heavier per terahash than an S21. The question that matters is therefore not which number is right but which convention describes reality: how long machines actually run before leaving the network, and what "repurposed or recycled" means in practice. CCAF's reuse share is reported by miners about their own disposals and has not been independently verified. *Status: the conventions are measured from the sources; which is closer to reality is open.*

The structural point survives the uncertainty. Mining machines do one thing. When they stop being profitable at the best power price their owner can find, they are worth their scrap value unless someone with cheaper power buys them. Resale extends their life in time and moves them in space, usually to places with cheaper and often dirtier power, but the hash rate's mass still turns over at a rate set by the pace of efficiency gains and by the bitcoin price. Faster efficiency gains shorten machine lives and raise the material share of the footprint.

### 4.5 Grid flexibility

The strongest environmental argument for mining is that it is a uniquely flexible electricity load. A mine can switch off in seconds, lose nothing but the revenue of the hours it is off, and switch on again. It can therefore absorb power that would otherwise be curtailed (wind at night, solar at noon, stranded gas at remote wells) and release power to the grid at peaks.

The evidence for this is real and specific. In August 2023, during a record heat wave in Texas, the miner Riot Platforms received $31.7 million in credits from the grid operator ERCOT, $24.2 million for power sold back and $7.4 million for demand response, against 333 bitcoin mined, worth about $8.9 million [11]. The credits were 3.6 times its mining revenue that month. An econometric study of large crypto-mining loads in ERCOT in 2022 found consumption negatively correlated with day-ahead prices at peak hours (−0.29 outside summer, −0.42 in summer) and evidence of load reduction in the summer peak intervals that set transmission charges [27]. In North Dakota and neighbouring states, Crusoe Energy was by 2021 running mining data centres on gas that would otherwise have been flared, reporting reductions of up to 63 per cent in CO₂-equivalent emissions relative to continued flaring [1].

The evidence for scale is weaker. CCAF's surveyed miners curtailed 888 GWh in 2023 [6], about 0.6 per cent of the network's 138 TWh. Against the respondents' own implied use (48 per cent of activity), it is about 1.3 per cent. Flexibility is worth most in the few hours of greatest stress, so a small energy share can carry a larger value, but the claim that mining is primarily a grid service is not supported by these figures. *Status: measured.*

Two institutional developments now cut in opposite directions. Texas's Senate Bill 6, signed in June 2025, requires new loads of 75 MW or more to install equipment allowing them to be disconnected during firm load shedding and creates a competitively procured demand-response service for large loads [32]. Flexibility that was voluntary and paid becomes, for new loads, partly mandatory. Meanwhile miners are converting their sites to data centres for artificial intelligence and high-performance computing. A cohort of public miners cut their realised hash rate by 13.4 per cent between the fourth quarter of 2025 and the second quarter of 2026, and in that quarter Core Scientific earned $136.7 million from colocation against $27.5 million from mining [14]. About 10 per cent of CCAF's surveyed miners had moved power to such uses, and more than 40 per cent of the rest were exploring it [16]. *Status: measured.* A data centre serving or training models earns far more per hour than a mine and is unlikely to switch off for a price spike, so the grid connections that mining built are being inherited by a load that is probably less flexible. *Status: judgement.*

## 5. The four lenses

### 5.1 Technical

Mining hardware is about four orders of magnitude above the Landauer floor, and its efficiency has improved by roughly a factor of two every few years (the S21 of 2023–2024 at 17.5 J/TH, the S23 Hydro of 2026 at 9.5 J/TH [4, 21]). By Proposition 1 these improvements do not reduce electricity use except by lowering φ; mainly they raise the hash rate. Proof-of-stake nodes are general-purpose computers, and their total power is set by their number and by the hardware operators choose: Ethereum's network-weighted average of 105 W per node is six times the 18 W median of home set-ups, because two-thirds of nodes run in data centres [9, 13]. A technically minded reader should take two things from this. Hardware efficiency is the wrong lever for proof of work's footprint. And for proof of stake, the footprint is small enough that its environmental relevance lies in where nodes are hosted (concentration among a few cloud providers is a resilience question: if more than a third of validators go offline at once, Ethereum stops finalising [12]) rather than in how much they draw.

### 5.2 Economic

The economics are carried by Propositions 1 and 2. A proof-of-work chain's footprint is its security budget divided by the price of power, times the electricity share. It therefore follows the coin's price, the fees users pay, and the issuance schedule; it falls at each halving unless the price rises to compensate; and it is pushed towards the cheapest power on earth, which makes the energy mix a matter of where cheap power is rather than of miners' preferences. CCAF's shift in mix from 37.6 to 52.4 and then 59.4 per cent sustainable [7, 16] is consistent with that pressure: hydropower that has no other buyer is the cheapest power there is. The Jevons-style rebound is complete because the protocol's demand for hashes is unit-elastic: it pays the same total reward for any hash rate. A proof-of-stake chain has no such rebound, because it pays for capital at risk, and capital at risk is not consumed.

### 5.3 Institutional

Measurement is institutional before it is technical. The European Union's Markets in Crypto-Assets regulation now requires sustainability indicators for the consensus mechanisms of crypto-assets, under regulatory technical standards in force since April 2025 [22]; the required indicators shape which numbers get produced, and by whom. Most published numbers come from a small number of academic centres (CCAF above all), a few commercial raters, and the chains' own foundations, whose dashboards are maintained by those raters [31]. The reviews of the field found weak data practices across much of the literature [26, 29]. Grid institutions matter as much as disclosure ones: ERCOT's market design made Riot's August 2023 credits possible, and Texas's Senate Bill 6 now redraws the bargain for all large loads [11, 32]. Whether mining is a good or bad neighbour to a grid depends less on mining than on whether the grid has markets that pay for flexibility.

### 5.4 Human and ecological

The footprint lands on places. A mine's power comes from a particular river, gas field or grid; its water is evaporated at a particular plant; its noise is heard by particular neighbours; its retired machines are sold to particular countries with cheaper power. Chamanara and colleagues' 2020–2021 estimates of 1.65 km³ of water and 1,870 km² of land [10] and de Vries's 1,600 GL of water [18] measured a geography dominated by China and Kazakhstan that no longer exists. The geography of 2026, three-quarters American in CCAF's sample with growing shares in Ethiopia and other hydropower regions [7, 16], has its own local footprint that has not yet been measured. Ecologically, a proof-of-work chain's footprint is best understood as a standing order: a fixed share of a monetary flow that will be spent on physical resources somewhere, with the location chosen by price. Proof of stake does not place such an order.

## 6. Synthesis

The investigation supports five conclusions.

1. **A proof-of-work footprint is a monetary quantity.** In equilibrium the electricity is φR/p (Proposition 1), the security it buys costs an attacker about one dollar per φ/p kilowatt-hours (Proposition 2), and the physical floor changes only the split of spending between power and hardware (Proposition 3). The footprint's size is governed by the security budget. It moves with the coin's price, the fees and the issuance schedule, not with transactions or technology. *Status: derived.*
2. **The right measure is energy per unit of security, and the two designs differ in kind on it.** Bitcoin spends 142 to 196 Wh a year per dollar secured and about 13 to 22 kWh of honest electricity per dollar of hourly attack cost in equilibrium (17 to 24 kWh on the survey figures). Ethereum spends 0.026 Wh per dollar secured, and its electricity has no relation to its security. *Status: measured and derived.*
3. **Physics is not the constraint.** Mining hardware is about 10⁴ times above the Landauer floor, which itself can be circumvented by reversible logic, and reaching it would not shrink the footprint. *Status: derived.*
4. **Hardware turnover is the least measured part.** The e-waste estimates differ thirteen-fold because they rest on different assumed lives and different rules on whether recycled machines count; on one fleet those conventions differ fifty-fold. The share that is reused is reported by miners but not independently verified. *Status: derived; which convention fits reality is open.*
5. **Grid flexibility is real, small and eroding.** Surveyed miners curtailed about 1.3 per cent of their energy in 2023, can earn more from curtailment than from mining in extreme hours, and are now handing their connections to a less flexible load. *Status: measured.*

The holistic reading is this. Proof of work turns a stream of money into a stream of physical consumption by design, and the size of that stream is a monetary policy decision made in 2009: the issuance schedule. Proof of stake turns the same kind of money into a transfer among holders, with a negligible physical residue. Neither design's footprint is set by engineering. Arguments for or against proof of work that rest on efficiency, on per-transaction energy, or on future hardware miss the variable that matters.

## 7. The strongest case against

**Energy per unit of security undervalues what proof of work buys.** The first anthology's *What the Burn Buys*, and a long tradition before it, holds that proof of work's cost is honest in a way stake is not: the cost is paid to the physical world, so security does not depend on the market for the very token it secures, and a new chain can bootstrap without a prior distribution of stake. Saleh's analysis of proof of stake answers part of this, showing that stakers' interest in the token's value can sustain consensus [30], but the bootstrap and circularity objections are not settled. On this view, comparing kilowatt-hours per dollar across the two designs compares a purchase with a promise. *Reply:* the measure does not claim the two designs buy the same thing; it states the price of what proof of work buys, in the unit its critics care about. Paper 2 compares what each design's security is worth.

**The marginal footprint is near zero.** If miners use power that would otherwise be curtailed or flared, the electricity has no alternative use, and its emissions or its costs to others are close to zero; the 59.4 per cent sustainable share and the move to stranded hydropower support this. *Reply:* the claim is strongest for the marginal miner at the best site, not for the fleet. Gas still supplied 38 per cent of surveyed miners' power in the 2025 report, and AI data centres are now competing for the same cheap, stranded power, which gives it an alternative use. The location-based emissions figure (69.6 Mt) is three-quarters higher than the survey figure [16].

**Equilibrium is the wrong frame.** Miners operate at a loss for long periods, bring capital from outside, and hold their coins; their spending need not track revenue. *Reply:* Proposition 1 describes a tendency, and section 4.1 says so. The difficulty record of 2025–2026, falling 19.9 per cent as the price fell 47 per cent, is evidence that the tendency operates within months.

**The numbers are too uncertain to support the ratios.** Survey coverage is about half the hash rate; the Landauer calculation is an order of magnitude; the fleet composition is a simplification. *Reply:* the conclusions are ratios of three to four orders of magnitude, robust to errors of a factor of two in any input.

## 8. What would change the conclusion

- **A sustained rise in φ above one, or a fall below about 0.4,** measured from public miners' cost reports, would show that Proposition 1's equilibrium does not describe the industry, and the footprint would have to be explained by capital flows rather than by revenue.
- **Hash rate that does not fall** after the December 2026 price decline, over the next several difficulty adjustments, would weaken the claim that the 190 TWh rate is unsustainable at current prices.
- **A large rise in transaction fees** would raise R and so the footprint, without any change in issuance; the corollary on halvings would then be wrong in sign for some periods.
- **Independent verification that most retired hardware is reused for years** would favour CCAF's convention in Table 3 over de Vries and Stoll's, and lower the material footprint accordingly.
- **A proof-of-stake design that rewards computing** (for example by tying rewards to verifiable computation) would break the conclusion that stake's footprint is unrelated to security.
- **Evidence that AI loads do curtail at scale,** under Senate Bill 6 or otherwise, would weaken the claim that the flexibility is eroding.

## 9. What is declined

- **Live measurement.** This environment cannot reach public blockchain nodes or market-data interfaces, so no hash rate, price or node count was measured directly. All inputs are published figures with dates; the script recomputes every number from them and can be re-run with new values.
- **A life-cycle assessment of mining chips.** The embodied energy and materials of fabrication are needed to complete Proposition 3's accounting, and no public life-cycle assessment of a current mining machine was found.
- **Marginal emissions modelling.** Whether a given mine's demand displaces clean or dirty generation depends on the grid at each hour; this paper uses CCAF's average figures and notes the location-based alternative.
- **Recomputed water and land footprints.** The published estimates [10, 18] describe a 2020–2021 geography; recomputing them for 2026 needs site data not available here.
- **A verdict on whether the footprint is worth it.** The paper gives the exchange rate between security and energy. Whether a given amount of security is worth a given amount of energy is a judgement about the value of what is secured, which this paper leaves to the reader and to paper 1's account of what blockchains are for.

## Related papers in this series

Paper 1 (*What a Blockchain Is For*) asks what the security is for. Paper 2 (*Agreement and Its Price*) derives the attack costs used in section 4.2. Paper 3 (*Who Pays for Security*) gives the payments and values secured. Paper 8 (*Monetary Policy by Code*) models the issuance schedule that, by Proposition 1, sets the footprint's trajectory. Paper 19 (*The Quantum Migration*) examines a different physical threat to the same machinery. Paper 27 (*Physical Networks on Ledgers*) looks at blockchains that coordinate physical infrastructure rather than consume it.

## Appendix A. Computation

Script: `second-anthology/code/25-physical-footprint/footprint.py`. Output (`output.txt`), abridged:

```
1. THREE ESTIMATES OF BITCOIN'S ELECTRICITY
  survey   CCAF 2025 report (mid-2024)   138.0 TWh = 15.8 GW; implied fleet J/TH at 1,033 EH/s: 15.3
  survey   CCAF prelim. (Dec 2025 rate)  190.0 TWh = 21.7 GW; implied fleet J/TH at 1,033 EH/s: 21.0
  bottom-up all S23-class (9.5 J/TH)      94.6 TWh (10.8 GW, PUE 1.10)
  bottom-up all S21-class (17.5 J/TH)    174.2 TWh (19.9 GW, PUE 1.10)
  bottom-up fleet mean 25 J/TH           248.8 TWh (28.4 GW, PUE 1.10)
  top-down E = phi*R/p, R = $7.99bn: phi 0.6 -> 106.5 TWh; phi 1.0 -> 177.6 TWh (p = $45/MWh)
  the 190 TWh rate would cost $8.55bn a year at $45/MWh, 107% of 7 Dec revenue
  after the 2028 halving (same price, fees): phi=0.6: 53.6 TWh, phi=1.0: 89.3 TWh
2. ENERGY PER UNIT OF SECURITY
  Wh per $ secured per yr: Bitcoin(190) 195.58; Bitcoin(138) 142.05; Ethereum 0.0256; Solana 0.2571
  ratio Bitcoin/Ethereum per $ secured: 7,645x (190 TWh); 5,553x (138 TWh); Solana/Ethereum 10.0x
  Bitcoin: 17.3 (138 TWh) and 23.8 (190 TWh) kWh per $ of hourly attack cost; phi/p = 13.3 to 22.2
  Ethereum: 0.365 Wh per $ of slashable stake per year; Solana: 2.529 Wh per $ of threshold stake
  Ethereum pre-Merge 23.0 TWh -> post 7.87 GWh: reduction 99.9658%
  emissions per $bn secured per yr: BTC 41.0 ktCO2e; ETH 0.0077 ktCO2e
3. THE LANDAUER FLOOR AGAINST REAL HARDWARE
  kT ln 2 at 300 K = 2.871e-21 J per erased bit
  3e+05 bit-ops/hash -> floor 8.61e-04 J/TH; S23 gap 11030x; S21 gap 20318x; network at floor 0.89 MW
  Ethereum, all of it: 0.90 MW; doublings of efficiency left to the floor (central): 13.4
4. HARDWARE MASS AND TURNOVER
  installed fleet if S21-equivalent: 5.17m units, 79.5 kt
  de Vries convention (1.29 yr, all counted): 61.7 kt/yr; CCAF convention (11.1%/yr, 13.1% counted): 1.16 kt/yr
  ratio of conventions on one fleet: 53x (life 7.0x, counting 7.6x); published ratio 13.3x
5. FLEXIBILITY
  CCAF: 888 GWh curtailed in 2023 = 0.64% of 138 TWh (network); 1.34% of respondents' implied use
  Riot Aug 2023 credits 3.6x mining revenue
6. HASHPRICE CHECK ($29.36 per PH/s per day, 23 Nov 2026)
  S21 at $45/MWh: electricity 71% of revenue; 25 J/TH: 101% (at 7 Dec price: 90% and 129%)
  hashprice x hashrate annualised: $11.07bn at 23 Nov price; $8.68bn scaled to 7 Dec price (paper 3: $7.99bn)
```

Bit operations per hash: about 1,800 32-bit additions per double SHA-256 [17] at roughly 150 irreversible gate operations each (a ripple-carry adder of about five gates per bit), plus about 18,000 nonlinear Boolean operations and the linear mixing functions, gives about 3 × 10⁵; the range 10⁵ to 10⁶ allows for adder designs, pipelining and clocking overhead. Hashprice shares at December's price scale the November shares by 61,606/48,284 ≈ 1.28. Hashprice times hash rate, scaled to December's price, gives $8.68 billion a year, 9 per cent above paper 3's $7.99 billion; the difference reflects hash rate and fees moving between the two dates and does not affect any conclusion.

## Claim status summary

| Claim | Status |
|---|---|
| Bitcoin used about 138 TWh (mid-2024) and about 190 TWh (Dec 2025 rate); 52.4% then 59.4% sustainable | Measured (survey, cited) |
| Ethereum uses about 7.87 GWh a year (0.90 MW); Solana about 13.48 GWh | Measured (cited) |
| Proposition 1: equilibrium energy E = φR/p; efficiency enters only through φ | Derived |
| The December 2025 rate of 190 TWh would cost 107% of revenue at 7 Dec 2026 prices | Derived from cited inputs (cross-date) |
| After the 2028 halving, at constant price and fees, 54–89 TWh | Derived, conditional |
| Bitcoin spends 5,500–7,600 times Ethereum's electricity per dollar secured (energy dated 2024–2025, values December 2026) | Measured from cited inputs |
| Proposition 2: 13–22 kWh of honest electricity per dollar of hourly attack cost (measured 17–24) | Derived and measured |
| Proof-of-stake electricity is unrelated to its security | Derived |
| Landauer floor ≈ 9 × 10⁻⁴ J/TH, about 11,000 times below the best 2026 machine | Derived (order of magnitude) |
| Proposition 3: efficiency gains move miners' spending from electricity to hardware without shrinking it | Derived (the physical share of hardware spending is unknown) |
| The two e-waste estimates rest on different conventions (life 1.29 years and all retirements, against 11.1% a year and only non-recycled units); on one fleet the conventions differ about 53-fold | Measured (conventions) and derived |
| Surveyed miners curtailed about 1.3% of their implied use in 2023 (0.6% of network use) | Measured |
| Mining sites are converting to AI data centres | Measured |
| The converted load is less flexible | Judgement |
| A proof-of-work footprint is a monetary quantity set by the security budget | Judgement resting on Propositions 1–3 |

## References

[1] Argus Media (2021). Bitcoin miners help US oil producers cut flaring. https://www.argusmedia.com/en/news/2261931-bitcoin-miners-help-us-oil-producers-cut-flaring

[2] Bennett, C. H. (1973). Logical reversibility of computation. *IBM Journal of Research and Development*, 17(6), 525–532.

[3] Bérut, A., Arakelyan, A., Petrosyan, A., Ciliberto, S., Dillenschneider, R. and Lutz, E. (2012). Experimental verification of Landauer's principle linking information and thermodynamics. *Nature*, 483(7388), 187–189. doi:10.1038/nature10872

[4] Bitmain. S21 Specification. Bitmain support centre. https://support.bitmain.com/hc/en-us/articles/23794895251609-S21-Specification

[5] Budish, E. (2025). Trust at scale: the economic limits of cryptocurrencies and blockchains. *Quarterly Journal of Economics*, 140(1), 1–62. Earlier version: NBER Working Paper 24717 (2018).

[6] Cambridge Centre for Alternative Finance (2025): Neumueller, A., Pieters, G., Mohaddes, K., Rousseau, V. and Zhang, B. *Cambridge Digital Mining Industry Report: Global Operations, Sentiment, and Energy Use.* Cambridge Centre for Alternative Finance, April 2025. https://www.jbs.cam.ac.uk/faculty-research/centres/alternative-finance/publications/cambridge-digital-mining-industry-report/

[7] Cambridge Judge Business School (2025). Cambridge study: sustainable energy rising in bitcoin mining. 28 April 2025. https://www.jbs.cam.ac.uk/2025/cambridge-study-sustainable-energy-rising-in-bitcoin-mining/

[8] Cambridge Centre for Alternative Finance. Cambridge Bitcoin Electricity Consumption Index: methodology. https://ccaf.io/cbnsi/cbeci/methodology

[9] Cambridge Centre for Alternative Finance (2026). *Ethereum After the Merge – A Change in Power: Evaluating the Post-Merge Environmental Footprint.* https://www.jbs.cam.ac.uk/faculty-research/centres/alternative-finance/publications/ethereum-after-the-merge-a-change-in-power/

[10] Chamanara, S., Ghaffarizadeh, S. A. and Madani, K. (2023). The environmental footprint of bitcoin mining across the globe: call for urgent action. *Earth's Future*, 11(10). doi:10.1029/2023EF003871

[11] CNBC (2023). Texas paid bitcoin miner Riot $31.7 million to shut down during heat wave in August. 6 September 2023. https://www.cnbc.com/2023/09/06/texas-paid-bitcoin-miner-riot-31point7-million-to-shut-down-in-august.html

[12] CoinMarketCap Academy (2026). Cambridge puts Ethereum 2nd-lowest in PoS energy intensity, flags node concentration risk. https://coinmarketcap.com/academy/article/cambridge-ethereum-energy-intensity-node-concentration

[13] Coney, P. (2026). New report maps Ethereum's climate footprint with new precision. Cambridge Judge Business School, 10 July 2026. https://www.jbs.cam.ac.uk/2026/new-report-maps-ethereums-climate-footprint-with-new-precision/

[14] Cointelegraph (2026). Public Bitcoin miners cut hashrate 13.4% as AI infrastructure revenue grows. 13 August 2026. https://cointelegraph.com/news/bitcoin-miners-hashrate-ai-data-centers-hpc

[15] crypto.news (2026). Bitcoin mining difficulty falls 19% amid AI pivot. 1 August 2026. https://crypto.news/bitcoin-mining-difficulty-falls-19-percent-ai-pivot/

[16] crypto.news (2026). Hydropower overtakes gas as bitcoin mining power use jumps 38%. By O. Stephanie, 26 July 2026 (reporting preliminary CCAF results presented by A. Neumueller). https://crypto.news/hydropower-overtakes-gas-as-bitcoin-mining-power-use-jumps-38/

[17] Dallaire-Demers, P.-L. (2026). Kardashev scale quantum computing for Bitcoin mining. arXiv:2603.25519. https://arxiv.org/abs/2603.25519

[18] de Vries, A. (2023). Bitcoin's growing water footprint. *Cell Reports Sustainability*, 1(1), 100004. doi:10.1016/j.crsus.2023.100004

[19] de Vries, A. and Stoll, C. (2021). Bitcoin's growing e-waste problem. *Resources, Conservation and Recycling*, 175, 105901. doi:10.1016/j.resconrec.2021.105901

[20] Decrypt (2022). Ethereum energy usage, carbon footprint down 99.99% after Merge: report. 15 September 2022 (reporting the Crypto Carbon Ratings Institute's study for ConsenSys). https://decrypt.co/109848/ethereum-energy-carbon-footprint-down-99-percent-merge

[21] DEXTools News (2026). Bitmain Antminer S23 Hydro 3U ships: 1.16 PH/s at 9.5 J/TH. May 2026. https://www.dextools.io/news/bitmain-antminer-s23-hydro-3u-may-2026-shipping-news

[22] European Commission (2024). Commission Delegated Regulation (EU) 2025/422 of 17 December 2024 supplementing Regulation (EU) 2023/1114 with regard to regulatory technical standards specifying the content, methodologies and presentation of information in respect of sustainability indicators in relation to climate and other environment-related adverse impacts. In force 20 April 2025. https://eur-lex.europa.eu/eli/reg_del/2025/422/oj/eng

[23] Hashrate Index (2026). Hashrate Index Roundup (November 23, 2026). https://hashrateindex.com/blog/hashrate-index-roundup-november-23-2026/

[24] Jevons, W. S. (1865). *The Coal Question.* London: Macmillan.

[25] Landauer, R. (1961). Irreversibility and heat generation in the computing process. *IBM Journal of Research and Development*, 5(3), 183–191.

[26] Lei, N., Masanet, E. and Koomey, J. (2021). Best practices for analyzing the direct energy use of blockchain technology systems: review and policy recommendations. *Energy Policy*, 156, 112422. doi:10.1016/j.enpol.2021.112422

[27] Majumder, S., Xie, L. and Aravena, I. (2024). An econometric analysis of large flexible cryptocurrency-mining consumers in electricity markets. arXiv:2408.12014. https://arxiv.org/abs/2408.12014

[28] Nakamoto, S. (2008). *Bitcoin: A Peer-to-Peer Electronic Cash System.* https://bitcoin.org/bitcoin.pdf

[29] Sai, A. R. and Vranken, H. (2024). Promoting rigour in blockchain's energy and environmental footprint research: a systematic literature review. *Blockchain: Research and Applications* (preprint arXiv:2210.11664, 2022). https://arxiv.org/abs/2210.11664

[30] Saleh, F. (2021). Blockchain without waste: proof-of-stake. *Review of Financial Studies*, 34(3), 1156–1190.

[31] Solana Foundation (2024). Energy use report: September 2024. 11 September 2024. https://solana.com/news/energy-use-report-september-2024

[32] Utility Dive (2025). Texas law gives grid operator power to disconnect data centers during crisis. 25 June 2025. https://www.utilitydive.com/news/texas-law-gives-grid-operator-power-to-disconnect-data-centers-during-crisis/751587/

---

*v0.2 draft, 8 December 2026. Inputs as of 23 November to 7 December 2026. Changes from v0.1 after a cold read and reference audit: the e-waste section rebuilt on each source's own conventions (de Vries and Stoll's 1.29-year life; CCAF's 11.1 per cent phase-out and 13.1 per cent counted); Propositions 1–3 made consistent on how efficiency enters (through φ only) and Proposition 3 limited to spending; "perfectly elastic" corrected to unit-elastic; cross-date comparisons labelled; curtailment share given against respondents' use (1.3 per cent); an unsourced claim about AI loads marked as judgement; Ethereum's household comparison and the Solana discrepancy corrected; Sai and Vranken cited in its journal version.*

*Corrected in place, 18 December 2026: the abstract's statement on AI data centres brought into line with the body and claim table, which mark it as judgement. See the errata.*
