---
title: "The Unit of Account and Its Failure"
subtitle: "When a market of exchange rates has one price level, why a hub supplies it, and how it breaks"
series: "The Second Anthology"
part: "II. Money and value"
number: 7
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (derived results and a simulation), with a literature synthesis"
---

# The Unit of Account and Its Failure

*When a market of exchange rates has one price level, why a hub supplies it, and how it breaks*

The Second Anthology · Paper 7 · v0.2 draft · 8 December 2026

---

## Abstract

A unit of account is usually described as a function of money. This paper treats it instead as a property of a market: a set of exchange rates has a unit of account exactly when every round trip through the market returns what it started with, so that one number per asset, a price, reproduces every rate. The condition is old (it is the absence of cyclic arbitrage) and has a precise form: the logarithms of the rates, placed on the edges of the graph of traded pairs, must be a gradient. The Hodge decomposition splits any set of rates into a gradient (the best single unit), a curl (inconsistency visible on some triangle of trading pairs) and a harmonic part (inconsistency round a loop that no local check can see). The paper adds three results to this known frame, each with a short proof. First, if one asset trades against every other, the harmonic part is always zero: every inconsistency then shows up on a triangle through that asset, and its quotes give the prices directly. This is a topological reason for the vehicle currency that economists explain by transaction costs, and a mechanical reason why the US dollar, which is on one side of 89 per cent of foreign-exchange trades, and the dollar stablecoins, which play the same role in crypto markets, end up as the unit. Second, fees turn the condition into a band: a loop can stay inconsistent by up to the sum of its fees without offering any profit, so long loops tolerate more error than short ones. Third, with fees and a hub, arbitrage on triangles alone bounds the error on every loop by the loop's own fees plus twice the fees on the hub's pools to it, so the hub's fee sets the resolution of the unit. A simulation of seven market shapes shows the pattern: with a hub, everything left after triangle-only arbitrage is curl, which the hub's fees bound; without one, most of it is harmonic and hidden. The unit of account fails in two ways that follow from this: loops too long or too costly to close (capital controls, bridges, sparse pools), and failure of the hub itself, as when USDC fell to 86 cents in March 2023 and the on-chain dollar split into several.

## Plain-language summary

If you can swap A for B, B for C, and C back for A, and you end up with more A than you started with, the market's prices do not add up. When every such round trip comes out even, the market has a single price scale, a unit of account, and you can quote everything in it. When some do not, there is no single scale, only a tangle of rates. This paper explains when markets have a single scale, why they usually get one from a single dominant currency that trades against everything, and what happens when that currency stumbles. The key observation is simple. If one currency trades against every other, any inconsistency in the market can be spotted by checking three-way trades through that currency. Without such a hub, inconsistencies can hide in long loops that no three-way check reveals. Fees blur the picture: a loop can be slightly off without anyone being able to profit, and longer loops can be further off. The dominant currency's own fees end up setting how sharp the price scale is. Crypto markets rebuild this structure around dollar stablecoins, so their unit of account is the dollar for the same reason the world's foreign-exchange market's is. And when a stablecoin that serves as the hub loses its peg, the single scale breaks.

## 1. The question

When is a set of exchange rates consistent with one price level, and what makes a market have one?

The question matters to builders because many crypto systems assume a unit of account they do not supply. A lending protocol needs to compare collateral and debt in one unit. A decentralised exchange aggregator needs to know the value of a route. A treasury needs to report what it holds. Each quietly picks a numéraire, usually a dollar stablecoin, and reads every other price off it. Paper 5 of this series found, as a matter of record, that the unit of account in crypto markets remains the state's: 99.4 per cent of the value of fiat-backed stablecoins is pegged to the US dollar, and native coins are quoted in dollars. That paper explained the finding with theories of money. This paper asks what the finding requires of the market itself, and gives a mechanical account of why the unit settles where it does and how it fails.

The paper proceeds as follows. Section 2 sets out the background: rates as a field on a graph, and the condition for a unit. Section 3 surveys what is known in mathematics, foreign-exchange economics and the study of decentralised exchanges. Section 4 is the investigation: three derived results, a simulation, and a procedure for measuring a real market. Section 5 reads the results through the series' four lenses. Sections 6 to 9 give the synthesis, the strongest case against it, what would change it, and what is declined.

## 2. Background

### 2.1 From many rates to one price

With n goods and no money, every pair needs its own rate of exchange. Jevons counted them in 1875: "Between one hundred articles there must exist no less than 4950 possible ratios of exchange" [14, ch. I]. With a common measure, the same information is carried by 99 prices. The saving is n(n − 1)/2 rates against n − 1 prices, and it is the classic argument that a unit of account economises on information.

The saving is only available if the rates are consistent. If one unit of A buys 2 of B and one unit of B buys 3 of C, then a unit of A must buy 6 of C, or else someone can go round the triangle and gain. When every rate equals the ratio of two prices, the rates are consistent, and conversely. The question of whether a market has a unit of account is therefore the question of whether its rates are ratios of prices.

### 2.2 Rates on a graph

Represent the market as a graph G. Its vertices are assets, and its edges are the pairs that actually trade (a pool, an order book, a dealer's quote). Write r_ij for the number of units of j that one unit of i buys, with r_ji = 1/r_ij, and take logarithms: ω_ij = log r_ij. Then ω is antisymmetric (ω_ji = −ω_ij) and assigns a number to each oriented edge. In the language of algebraic topology it is a 1-cochain.

A unit of account is an assignment of a log-price φ_i to each vertex such that every rate is the ratio of prices:

ω_ij = φ_j − φ_i for every traded pair.

In that language, ω is the gradient (the coboundary) of φ. If such a φ exists and the graph is connected, it is unique up to adding a constant, which is the choice of numéraire: pricing in dollars or in cents changes every φ by the same amount.

The test is a loop condition. Going round any closed loop of trades i₀ → i₁ → … → i₀, the log-rates add up to the log of what one unit becomes. If ω is a gradient, this sum telescopes to zero. Conversely, if every loop sums to zero, fix one vertex, define each φ as the sum along any path from it, and the loop condition makes the answer independent of the path. So:

**A market has a unit of account exactly when every closed loop of trades returns what it started with.**

This is a statement of no cyclic arbitrage. It is established; Ellerman gave it a graph-theoretic treatment for economists in 1984 [10], and it is the starting point of the first anthology's *Tensor Money* §4.2, which found that "a consistent unit of account exists if and only if ω is exact" [25].

### 2.3 Local and global

Checking every loop is expensive; a graph can have exponentially many. The natural cheap check is local: verify every triangle of pairs that all trade. Triangular consistency is weaker than full consistency. If four assets trade only round a square (A–B, B–C, C–D, D–A) there are no triangles at all, every triangle check passes vacuously, and the loop A → B → C → D → A can still return more than it started with. The inconsistency is real and invisible to every local test.

Whether local checks suffice depends on the shape of the graph. Fill in every triangle whose three pairs all trade, to get a two-dimensional object called the clique complex K of G. The number of independent "holes" in K that are not filled by triangles is its first Betti number, β₁. If β₁ = 0, local consistency implies global consistency [15, Thm 5.2]; if β₁ > 0, a non-zero harmonic field is consistent on every triangle but not round some loop. A square has β₁ = 1; a complete graph, where every pair trades, has β₁ = 0.

### 2.4 The Hodge decomposition

Any observed set of log-rates, consistent or not, splits uniquely into three orthogonal parts (once a weighting of the edges is chosen; this paper uses equal weights):

ω = gradient + curl + harmonic.

- The **gradient** is the best single unit of account, in the least-squares sense: the φ that best reproduces the observed rates.
- The **curl** is inconsistency that shows up on triangles: it is made of circulations round filled triangles.
- The **harmonic** part is inconsistency that circulates round the holes of K. It sums to zero on every triangle and is non-zero round some longer loop. Its dimension is β₁.

This decomposition goes back to Eckmann's work on harmonic forms on complexes in 1944 [9]. Jiang, Lim, Yao and Ye made it a tool for ranking from pairwise comparisons in 2011 ("HodgeRank"), and noted that in finance their Theorem 5.2 "translates into the well-known result that 'triangular arbitrage-free implies arbitrage-free'" when β₁ = 0 [15, §5.2]. Lim's survey gives an elementary account [19].

### 2.5 Terms used below

- **Hub.** An asset that trades directly against every other asset in the market.
- **Vehicle currency.** An asset used as an intermediate step in exchanging two others, as the dollar is used to swap Mexican pesos for Korean won.
- **Fee band.** The range within which a rate can sit without offering a profitable trade, once fees are paid.
- **Log cost.** For a pool that charges a fee f, passing on a fraction 1 − f of what goes through it, c = −log(1 − f). For small fees c ≈ f; 0.30 per cent is about 30 basis points.
- **Basis point (bp).** One hundredth of one per cent. Differences of log-rates are reported in basis points, which for small differences are close to percentage differences.

## 3. State of the art

### 3.1 Mathematics

The equivalence between consistent rates and the existence of prices is folklore in economics and explicit in Ellerman [10]. The Hodge decomposition on graphs and simplicial complexes is standard: Eckmann [9] for the origin, Lim [19] for a modern survey, Hatcher [13] for the topology used here (that a cone is contractible and so has no holes). Jiang and colleagues [15] supply the decomposition into gradient, curl and harmonic parts and the local-to-global theorem, and they test it on a small set of currency rates. On a complete graph of currencies, the curl of their log-rates was zero "up to machine precision", and because the graph was complete, there was no harmonic part [15, §8.2]. Detecting a profitable loop in a graph of rates is the negative-cycle problem, solved by the Bellman–Ford algorithm on weights −log r [5].

The first anthology developed this frame for its own purposes. *Tensor Money* [25] defined a measure ρ of how far a market is from scalar money, the share of non-gradient energy in the rates. *Earmark and Tier* [26] corrected its conditions and added a band result: under a tariff, where conversions lose value, a price is not determined but confined to a band whose width is the round-trip cost, so that "a tariff therefore bounds prices and never sets one." That result is used in §4.3 below, restated for exchange pools. The first anthology's synthesis [27] applied the same algebra to its own structure and found that a loop of four with no triangles hid a cyclic inconsistency invisible to every local check. None of these results is needed below: each is restated and proved here.

### 3.2 Foreign exchange

The foreign-exchange market is the largest natural experiment in rates on a graph. Two facts dominate it. First, it is hub-shaped: in the Bank for International Settlements' 2025 survey, the US dollar "was on one side of 89% of all FX trades", out of $9.6 trillion a day [4]. Most currency pairs do not trade directly in size; they trade through the dollar. Second, it is very nearly consistent. Akram, Rime and Sarno, using tick data, found that arbitrage violations (of covered interest parity, in their case) do occur but are short-lived, often too brief for lower-frequency studies to see [1]. Foucault, Kozhan and Tham studied triangular arbitrage opportunities directly and found that they arise mainly when quotes are stale, and that fast arbitrageurs who exploit them impose costs on dealers, which shows up as wider spreads and lower liquidity [11]. Consistency is maintained, but not for free.

Why a hub? Krugman's account of vehicle currencies is that the cost of exchanging two minor currencies directly is high because the market between them is thin, and that it is cheaper to go through a currency with deep markets against both [17]. The effect is self-reinforcing: the more trade goes through the vehicle, the cheaper it becomes. Gopinath and co-authors' "dominant currency paradigm" adds that the same currency tends to be the invoicing currency for trade, so prices are set in it [12]. Doepke and Schneider give an economic reason for a single unit of account: when contracts are stated in a common unit, the parties are less exposed to mismatches between what they owe and what they earn [7].

Consistency can fail where conversion is barred or costly. Lamont and Thaler documented that in some technology carve-outs in 1998–2000 the market priced a parent below the value of the subsidiary shares it was due to distribute, because short-sale constraints stopped arbitrageurs closing the loop [18]. In crypto markets, Makarov and Schoar found recurring large price gaps between exchanges, much larger across countries than within them, and tied them to capital controls [20]. In this paper's language, capital controls are costly or barred edges between two clusters of the graph.

### 3.3 Decentralised exchanges

An automated market maker (AMM) is a pool that quotes a price as a function of its reserves. Angeris and colleagues showed that, under common conditions, a constant-product pool's price must closely track an outside reference price, and gave the no-arbitrage condition with fees explicitly: if a pool passes on a fraction γ of each trade (fee 1 − γ), its price m_u and the reference price m_p satisfy γ m_p ≤ m_u ≤ γ⁻¹ m_p [3, §2.1, eq. 3]. Angeris and Chitra extended the analysis to the wider family of constant-function market makers [2]. Uniswap, the largest such exchange on Ethereum, charges a flat 0.30 per cent on its version 2 pools; its version 3 pools come in standard tiers of 0.05, 0.30 and 1 per cent; and its version 4 lets a pool's creator set any fee [23].

Arbitrage between pools is large and measured. Wang, Chen, Deng and Wattenhofer counted 292,606 cyclic arbitrages on Uniswap version 2 over eleven months, with revenue of more than $138 million, and found that the most profitable unexploited loop at any time was persistently worth more than 1 ether [24]. McLaughlin, Kruegel and Vigna, over 28 months of Ethereum data, identified 3.8 million arbitrages with $321 million in profit, and detected 4 billion opportunities [21]. Daian and colleagues showed how such arbitrage turns into competition for transaction ordering [6]. Milionis, Moallemi, Roughgarden and Zhang measured the cost to liquidity providers: "loss-versus-rebalancing", the value that arbitrageurs extract from pools as prices move, which must be covered by fees [22].

In centralised crypto markets, the dollar stablecoins play the role the dollar plays in foreign exchange. Kaiko reported in March 2025 that stablecoins are on one side of over 80 per cent of transactions on global crypto exchanges, that most altcoins trade mainly against stablecoins, and that bitcoin and ether trade almost evenly against fiat currencies and stablecoins [16].

### 3.4 The gap

The pieces are known separately: the topology says when local checks suffice, the economics says why markets form hubs, and the market-microstructure work says that consistency is enforced by paid arbitrage within fee bands. What is missing is the joining argument. That a hub makes the topology trivial, that fees and a hub together bound how far the unit can be wrong, and that the unit fails in exactly the ways the topology predicts. Section 4 supplies it.

## 4. Investigation

### 4.1 Result 1: a hub removes every hidden loop

**Proposition 1.** Suppose some asset h trades directly against every other asset. Then the clique complex has β₁ = 0, so every set of rates has zero harmonic part. Every inconsistency is visible on some triangle through h, and the prices read off the hub's own pools, φ_j = ω_hj, are the unit of account whenever one exists.

*Proof.* Take any closed loop of trades v₀ → v₁ → … → v_k = v₀. For each step v_m → v_{m+1} not through h, the triangle h, v_m, v_{m+1} is filled, because all three pairs trade. Write S(t) for the log-rate sum round triangle t. Then

S(loop) = Σ_m S(h, v_m, v_{m+1}),

because each hub edge h–v_m appears twice in the sum with opposite signs and cancels, leaving exactly the loop's own edges. (For steps into or out of h, the triangle is omitted; the loop's hub edge is then supplied by the neighbouring triangle's uncancelled hub edge.) So if every triangle through h sums to zero, every loop does. In topological terms, the clique complex is a cone with apex h, and a cone is contractible [13], so it has no holes. ∎

The proposition is a direct consequence of Jiang and colleagues' Theorem 5.2 [15], since a cone has β₁ = 0. What it adds is the reading. A complete graph is the extreme case (every vertex is a hub); the proposition says that one hub is enough. And it says something specific about who supplies the unit: the hub's own quotes, read directly, are the prices. Checking whether any other pool is consistent amounts to comparing it with the cross-rate implied through the hub, which is how foreign-exchange dealers already quote crosses.

This gives a second explanation of the vehicle currency, alongside Krugman's. Krugman explains why trade goes through a hub: it is cheaper [17]. Proposition 1 explains what the market gains from the hub's existence beyond cheaper trades: a unit of account that can be checked locally. A market organised round a hub cannot hide an inconsistency in a long loop.

### 4.2 Result 2: fees turn the condition into a band

**Proposition 2.** Let each pool e charge a log cost c_e. A closed loop C offers no profitable round trip, in either direction, exactly when

|S(C)| ≤ Σ_{e∈C} c_e.

*Proof.* Going round the loop in the direction in which the rates multiply to e^{S}, one unit becomes e^{S − Σc} after fees; in the other direction it becomes e^{−S − Σc}. Neither exceeds 1 exactly when |S| ≤ Σc. ∎

For a single pool against an outside price, this is the band of Angeris and colleagues [3]. Proposition 2 is its form for a loop, and the same band as *Earmark and Tier*'s Proposition 2, applied to a loop instead of a single conversion [26]. Two consequences follow.

First, **long loops tolerate more error**. A triangle of 0.30 per cent pools can be off by up to 90 basis points without any profitable trade. A loop of twelve such pools can be off by 361 basis points, about 3.7 per cent, with no profit for anyone. Inconsistency hidden in a long loop is not only invisible to local checks: it is also protected by the sum of the fees on its edges.

Second, **a market with fees has a range of units, not one**. Once loops can be inconsistent within their bands, there is no exact φ, only a set of approximately consistent ones. The width of that set is a property of the fees and the graph. This is the sense in which a tariff "bounds prices and never sets one" [26].

### 4.3 Result 3: with a hub, the hub's fee is the unit's resolution

Proposition 1 says that a hub makes triangle checks sufficient when there are no fees. With fees, the right question is how much error triangle checks leave.

**Proposition 3.** Let h be a hub, and suppose every triangle through h is within its fee band (Proposition 2). Then every loop C satisfies

|S(C)| ≤ Σ_{e∈C} c_e + 2 Σ_{v∈C, v≠h} c_{hv}.

*Proof.* By the decomposition in the proof of Proposition 1, S(C) is the sum of S over the triangles (h, v_m, v_{m+1}). Each satisfies |S| ≤ c_{h v_m} + c_{v_m v_{m+1}} + c_{h v_{m+1}}. Summing, each loop edge appears once and each hub edge to a vertex of the loop appears twice. ∎

The excess over the loop's own band is at most twice the sum of the hub's fees to the loop's vertices. This excess is the margin, in log-rate, that an arbitrageur who searches only triangles leaves on the table for one who searches loops. If the hub's pools are cheap, as the deepest pools usually are, the excess is small; if they are expensive, it is large. In that precise sense **the hub's fee sets the resolution of the unit of account**. A market whose hub trades at 0.05 per cent supports a unit that triangle-checking alone keeps sharp to within about 10 basis points per step beyond the loop's own fees; one whose hub trades at 1 per cent does not.

There is a related observation about which asset should serve as the numéraire. Reading the price of j through the hub crosses one pool and so carries one band. Reading it through an asset that does not trade directly against j crosses at least two pools, and so at least two bands. When a hub exists, it is the only asset that reads every price through a single pool, and so with a single fee band; when fees are comparable, that band is the narrowest. (Two cheap pools can give a narrower band than one expensive hub pool, so this is a statement about comparable fees.)

### 4.4 Simulation

The three results are exact, but they say nothing about how large the hidden part is in a market of realistic shape. A simulation gives a sense of scale. The script is in `code/07-unit-of-account/hodge_rates.py` and its output in `output.txt`.

**Set-up.** Twelve tokens with random log-prices. Each traded pair gets independent quote noise of 2 per cent (a standard deviation of 200 basis points of log-rate), and a fee drawn from 0.05, 0.30 and 1 per cent with probabilities 0.4, 0.4 and 0.2. Seven shapes, 50 random draws each (all shapes are redrawn until connected):

- *complete*: every pair trades;
- *one hub*: token 0 trades against all, and other pairs trade with probability 0.15;
- *two hubs*: tokens 0 and 1 trade against all, others with probability 0.10;
- *ring*: each token trades only with its two neighbours, a loop of twelve;
- *sparse, no hub*: pairs trade with probability 0.25, conditioned on the graph being connected and no token trading against all;
- *two clusters*: two groups of six, each with its own hub and other internal pairs trading with probability 0.3, joined only by two pairs of non-hub tokens (as two chains joined by bridged assets);
- *hub failed*: the one-hub shape with its hub removed, leaving eleven tokens.

Arbitrageurs then trade until no profitable loop of the kind they search remains. Each trade closes a loop exactly to the edge of its fee band, spreading the adjustment equally over the loop's pools. Two kinds of arbitrageur are compared: one who checks only triangles, and one who also finds any profitable loop, using Bellman–Ford. After arbitrage, the remaining rates are decomposed, and the root-mean-square size of the non-gradient part (the error of the best single unit) is reported, split into curl and harmonic.

**Results.**

Table 1. Residual inconsistency after arbitrage, mean of 50 draws (basis points of log-rate)

| Shape | β₁ (mean) | Triangle-only: curl | Triangle-only: harmonic | Triangle-only: profitable loop left | Full search: residual |
|---|---|---|---|---|---|
| complete | 0 | 26.5 | 0.0 | 100% | 25.3 |
| one hub | 0 | 39.9 | 0.0 | 98% | 28.4 |
| two hubs | 0 | 38.1 | 0.0 | 100% | 29.1 |
| ring | 1 | 0.0 | 43.4 | 48% | 26.6 |
| sparse, no hub | 3.2 | 24.7 | 75.4 | 96% | 27.9 |
| two clusters | 1 | 33.6 | 32.4 | 100% | 30.1 |
| hub failed | 0.96 | 14.2 | 33.8 | 66% | 19.8 |

In the full-search column, the harmonic part was 0 for the three hub shapes and 26.6, 20.6, 12.2 and 12.0 basis points for the ring, sparse, two-cluster and hub-failed shapes. In every draw of every shape with token 0 as a hub, the profitable loop Bellman–Ford found after triangle-only arbitrage satisfied the bound of Proposition 3, and 500 further random graphs with a hub all had β₁ = 0.

**Reading the table.** Four observations.

1. *With a hub, nothing is hidden in holes, but triangle checks still leave profitable loops.* The harmonic part is exactly zero in the three hub shapes, as Proposition 1 requires. What remains is curl, which a triangle check can see. Profitable loops do remain after triangle-only arbitrage (in 98–100 per cent of draws), because with fees the triangles can each be within their bands while a longer loop is not; Proposition 3 bounds how much.

2. *Without a hub, most of what remains is hidden.* In the sparse shape the harmonic part (75 basis points) is three times the curl (25), and the profitable loop that Bellman–Ford finds after triangle-only arbitrage exceeds its fees by about 415 basis points averaged over all draws (counting zero where none is found), against 107 in the one-hub shape (see `output.txt`; this is the excess on the loop the algorithm happens to find, not the largest one). In the ring there are no triangles at all, so triangle-checking arbitrage leaves the noise untouched in every draw; in 48 per cent of draws the loop is outside its band and a profitable loop remains.

3. *Once someone searches loops, shape matters little for size.* With full search, the residual is about 20–30 basis points in every shape. That is the size of the fee bands, not of the topology. What topology changes is who can enforce the unit: in a hub market a triangle checker keeps the error within the bound of Proposition 3, and in a hubless one nothing local bounds it, so only a loop searcher can enforce the unit, with the capital to route through every pool in the loop.

4. *Losing the hub brings back the holes.* Removing the hub from the one-hub shape leaves a graph with β₁ ≈ 1 on average (up to 4), and triangle-only arbitrage then leaves most of its residual harmonic (34 against 14 basis points of curl).

The simulation is a model, not a measurement. Its noise is independent across pools, where real quote errors are correlated (a price move hits every pool of a token at once); its arbitrage spreads each correction equally round a loop, where a real trade moves each pool according to its depth; and twelve tokens is far smaller than a real exchange. The exact propositions do not depend on these choices; the sizes in Table 1 do.

### 4.5 Measuring a real market

The plan for this paper was to compute the decomposition on a real decentralised-exchange rate graph at one block. That was not possible from the environment in which the paper was written, which could not reach an Ethereum node or a market-data service. The script therefore includes a procedure, `analyse_snapshot`, for anyone with node access. It takes a list of pools with their marginal prices and fees at one block, merges parallel pools on the same pair by keeping the cheapest, builds the graph, reports β₁, the curl and harmonic sizes, and searches for a profitable loop after fees. A four-token example with invented prices is given in `example_snapshot.json` to show the output format (β₁ = 1, harmonic part 49.5 basis points); its loop of four 0.30 per cent pools is about 198 basis points off, above its 120-basis-point band, and the procedure finds the loop. The results of a real measurement would test §4.4's pattern against real correlated errors, and §8 states what would count against it.

### 4.6 How the unit fails

The results give a short list of the ways a market can lose its unit of account.

**Holes.** A market with no hub and sparse trading has β₁ > 0. Inconsistency can hide in its loops and be protected by their combined fees. New tokens that trade only against one another, or long-tail assets on several exchanges, are in this position.

**Barred or costly edges.** When a conversion is expensive or impossible, its band widens or loses an end. *Earmark and Tier* tabulated the cases: a barred conversion removes one end of the band [26]. Capital controls are such edges, and Makarov and Schoar's cross-country gaps are what the band predicts: small within a country, large across a controlled border [20]. Bridges between blockchains are the crypto version. A loop that runs through a bridge cannot be closed in one atomic transaction, carries the bridge's fees and delay, and so has a wide band.

**Failure of the hub.** The deepest failure is of the hub itself. The hub's quotes are the prices, by Proposition 1; if the hub's own value moves against the outside unit it is meant to represent, every price read off it moves too. The record of March 2023 shows this. After Circle disclosed that part of USDC's reserves was held at the failed Silicon Valley Bank, USDC traded as low as 86 cents; Dai, whose design allowed one-to-one swaps with USDC, "also lost [its] peg", while Tether's USDT rose above par in a flight to unaffected stablecoins [8]. For a weekend, the on-chain dollar was three units with spreads between them. In the terms of this paper, the hub-to-dollar edge, redemption, was barred because banks were closed, so the band below USDC lost its floor; the near-free swap edge between USDC and Dai carried USDC's fall to Dai; and the USDT pools became a second hub priced against the first. The market had several candidate units and no rule for choosing between them. It recovered when the redemption edge reopened.

## 5. The four lenses

### 5.1 Technical

On a technical reading, the unit of account in a crypto market is computed, not declared. Every aggregator and router that finds the best path for a swap is solving a shortest-path problem on the log-rate graph; every searcher looking for cyclic arbitrage is running a negative-cycle search. These programs are the market's enforcement of consistency. Atomic transactions, in which a whole loop of swaps either succeeds or fails together, make loop-closing riskless within one chain, which is why the arbitrage studies find so many closed loops [24, 21]. Across chains, no such atomicity exists, and loops through bridges stay open longer. The design question for builders is which assets to make hubs and how cheap to make their pools, because Proposition 3 makes the hub's fee the resolution of every price read through it.

### 5.2 Economic

Consistency is paid for. Arbitrageurs close loops for profit, and the profit comes from someone: from liquidity providers, as loss-versus-rebalancing [22], from traders whose orders created the inconsistency, and, in foreign exchange, from dealers whose quotes were stale [11]. The measured totals, $138 million over eleven months on one exchange [24] and $321 million over 28 months on Ethereum [21], are a lower bound on the cost of keeping a decentralised market's unit of account in place. The fee band is the trade-off: higher fees earn liquidity providers more per trade and widen the band within which prices can be wrong; lower fees tighten the unit and earn less. Hubs resolve the trade-off the way Krugman's vehicle currency does: volume concentrates on the hub's pools, which can then charge low fees and still earn, and the whole market's prices become sharper [17].

### 5.3 Institutional

If the hub is the unit, whoever controls the hub controls the unit. In foreign exchange that is the issuer of the dollar, and the dominant currency paradigm describes how widely its influence reaches through pricing [12]. In crypto markets it is, increasingly, the issuers of dollar stablecoins, and through them the banks and authorities that stand behind those issuers' reserves. The March 2023 episode showed the chain: a bank failure, an issuer's exposure, a hub's de-peg, a split unit, and recovery through a decision by the US authorities to protect the bank's depositors [8]. Regulating stablecoins is, from this angle, regulating the on-chain unit of account. Paper 6 takes up how the new rules do it.

### 5.4 Human

People think in one unit. Wallets, exchanges and portfolio tools show balances in dollars because users cannot hold 4,950 ratios in their heads, which was Jevons's point [14]. The display unit is chosen by reading prices through the hub, so the hub's stability is what users experience as the stability of their holdings. When the hub stumbles, the failure reaches users first as a confusing display: balances "in dollars" that differ depending on which dollar the tool reads. There is also a fairness point. Inconsistencies are closed by the fastest searchers, and the losses fall on slower participants and on liquidity providers [11, 22]. A unit maintained by arbitrage is a unit whose upkeep is paid by those least able to see it.

## 6. Synthesis

A market has a unit of account when every loop of trades returns what it started with. With fees, that becomes a band, and long loops tolerate more error than short ones. A hub, an asset that trades against all others, guarantees that no inconsistency can hide in a loop, that every price can be read off the hub's pools, and that local checks bound the global error by the hub's fees. These are three short propositions, and the simulation shows the pattern they predict.

Together they give a mechanical account of a fact recorded in paper 5: the unit of account in crypto markets is still the dollar. Volume concentrates on the cheapest route, which is through a hub, as Krugman's vehicle-currency argument predicts. Once a hub exists, the topology makes it the only asset that reads every price through one pool, and, when its pools are as cheap as the others, the asset through which prices are most tightly known, and so the natural unit. Crypto markets chose dollar stablecoins as their hubs, and so inherited the dollar as their unit. A native token could become the unit only by becoming the hub, with deeper and cheaper pools against everything than the stablecoins have.

The same account says how the unit fails. It fails where the graph has holes and nobody searches the loops; where edges are barred or costly, as at borders and bridges; and above all where the hub itself departs from the unit it stands for. The third failure is the one with a record: USDC in March 2023.

Confidence in Propositions 1 to 3 is high: they are short and checked by the simulation. Confidence in the simulation's sizes is low to moderate: they depend on modelling choices. Confidence in the account of why the dollar remains the unit is moderate: it is a mechanism consistent with the evidence, not a test that excludes alternatives.

## 7. The strongest case against

**The argument.** The topology is beside the point. In practice, searchers already run full loop searches on every block; McLaughlin and colleagues found 4 billion detected opportunities [21], and aggregators route through whatever path is cheapest. The simulation itself shows that once loops are searched, the residual is the same size in every shape. So whether a market has a hub does not determine whether it has a unit of account; fees do. Moreover, the unit of account is a social and legal fact, about what contracts, wages and taxes are stated in [7], and no amount of price-graph topology explains why a builder quotes in dollars rather than ether. The dollar is the unit because it is the state's unit and the world's, which paper 5 already said.

**The answer.** The first point is largely right about size, and §4.4 says so. The claim of this paper is about something else: who can enforce the unit and what failure looks like. In a hub market, local checks bound the error by the hub's fees, and anyone who checks triangles can enforce that bound; in a hubless market it needs global search and the capital to route through every pool of a long loop at once, which is available within one chain's atomic transactions but not across chains. The second point is also right, and the paper does not deny it. Proposition 1 explains why the hub serves as the unit once there is a hub; it does not explain which asset becomes the hub. That is Krugman's question, and a state's role is part of its answer. The two accounts are complements: the state and contracts select the dollar; the topology makes whatever is selected the asset through which every price is read, and makes its failure everyone's failure.

**What is conceded.** For markets with active loop search inside one chain, fees matter more than shape for the size of the error. The claim about hubs is strongest where loops cannot be closed atomically, and that is where the evidence is weakest.

## 8. What would change the conclusion

- **A real measurement with a large harmonic share in a hub-shaped market.** If a snapshot of a decentralised exchange, with wrapped ether and dollar stablecoins trading against most tokens, showed most of its residual as harmonic, Proposition 1 would still hold, but the claim that real markets are close enough to hub-shaped for it to matter would fail.
- **A hubless market that stays tight without loop searchers.** That would show the hub is not needed for a sharp unit, weakening §6.
- **A non-dollar hub with a dollar unit**, or the reverse: a market whose deepest hub is, say, ether, but whose participants persistently price in dollars without routing through dollar assets. That would separate the hub from the unit and refute the mechanism of §6.
- **A hub de-peg in which prices read through the hub did not move.** That would refute the account of failure in §4.6.

## 9. What is declined

- **A measurement of a real market.** The planned single-block measurement could not be made from this environment. The procedure is provided, and the results are stated as derived or simulated, not measured.
- **Which asset should be the unit.** The paper says what a unit requires and why it tends to be the hub; it does not recommend a hub.
- **Weights.** The Hodge decomposition depends on a weighting of the edges. Equal weights are used throughout; liquidity-weighted decompositions would change the sizes, though not Propositions 1 to 3.
- **Dynamics.** Latency, block times, and the ordering of trades within a block are treated only as quote noise. The study of who closes loops and when belongs to paper 10.
- **Price prediction**, and any claim about the future of the dollar's role.

---

## Related papers in this series

Paper 5 (*What Money Is, for Builders*) records the fact this paper explains: the unit of account remains the state's. Paper 6 (*Stablecoins After the Rules*) examines the issuers who now control the hub. Paper 10 (*The Order of Things*) studies the arbitrage that enforces the unit. Paper 2 (*Agreement and Its Price*) explains the atomic settlement that makes loop-closing riskless within one chain.

## Appendix A. Proofs and procedures

**A.1 Loop condition.** If ω_ij = φ_j − φ_i on every edge, the sum round any closed walk telescopes to zero. Conversely, if every closed walk sums to zero and G is connected, fix a vertex o, set φ_o = 0, and set φ_v to the sum of ω along any path from o to v. Two paths differ by a closed walk, so φ is well defined, and ω_ij = φ_j − φ_i by construction.

**A.2 Proposition 1.** Given in §4.1. The cancellation uses only that every vertex is adjacent to h, so the triangles (h, v_m, v_{m+1}) are all filled. If the loop passes through h, the steps into and out of h are exactly the uncancelled hub edges of the adjacent triangles; the identity holds with those triangles omitted.

**A.3 Proposition 2.** Given in §4.2. It assumes fees are proportional to the amount traded and the same in both directions. A pool whose fee differs by direction gives an asymmetric band; a fixed fee per trade makes the band depend on the size of the trade.

**A.4 Proposition 3.** Given in §4.3. For a loop that avoids h and has no chords, the bound is attained when every triangle (h, v_m, v_{m+1}) sits at the same end of its band, so that the errors add. For loops through h, or with chords that create further triangles, it is valid but not tight.

**A.5 Simulation.** Edges are oriented from lower to higher index; a log-rate on edge (i, j) is read as φ_j − φ_i when consistent. Gradient and curl are computed as least-squares projections onto the images of the transposed vertex–edge incidence matrix and the edge–triangle incidence matrix; the harmonic part is the remainder. β₁ is the number of edges minus the ranks of those two matrices. The triangle arbitrageur sweeps all triangles repeatedly until none is outside its band. The full arbitrageur first does the same, then repeatedly finds a profitable loop by Bellman–Ford on weights c_e minus the log-rate in the direction of travel, and closes it, until none remains (tolerance 10⁻⁹). Random seed 7.

**A.6 Snapshot procedure.** Run `python3 hodge_rates.py --snapshot pools.json`, where each pool gives the two tokens, the number of units of the second token that one unit of the first buys at the pool's marginal price, and the fee. For concentrated-liquidity pools the marginal price is the current tick's price; pools with negligible liquidity should be dropped first, since their quotes are not tradable in size.

## Claim status summary

| Claim | Status |
|---|---|
| A unit of account exists exactly when every loop sums to zero (§2.2) | established [10, 15, 25] |
| Local consistency implies global when β₁ = 0 (§2.3) | established [15, Thm 5.2] |
| Proposition 1: a hub gives β₁ = 0 and its quotes are the prices | derived (a corollary of [15]) |
| Proposition 2: fee band on a loop | derived; the case of one pool against a frictionless reference price is established [3] |
| Proposition 3: with a hub, triangle checks bound loop error by the hub's fees | derived |
| The hub is where every price is known most tightly (§4.3) | derived, for comparable fees |
| Table 1 and its reading | measured in simulation; sizes depend on the model |
| FX is hub-shaped and nearly consistent (§3.2) | established [4, 1, 11, 15] |
| Crypto markets are hub-shaped round dollar stablecoins (§3.3) | established for centralised exchanges [16]; judgement for decentralised ones |
| The dollar remains the unit because the dollar is the hub (§6) | judgement, consistent with the evidence |
| The March 2023 episode as hub failure (§4.6) | established facts [8]; derived reading |

## References

[1] Akram, Q. F., Rime, D. and Sarno, L. (2008). Arbitrage in the foreign exchange market: turning on the microscope. *Journal of International Economics*, 76(2), 237–253. https://econpapers.repec.org/RePEc:eee:inecon:v:76:y:2008:i:2:p:237-253

[2] Angeris, G. and Chitra, T. (2020). Improved price oracles: constant function market makers. *Proceedings of the 2nd ACM Conference on Advances in Financial Technologies (AFT '20)*. doi:10.1145/3419614.3423251. https://arxiv.org/abs/2003.10001

[3] Angeris, G., Kao, H.-T., Chiang, R., Noyes, C. and Chitra, T. (2019). An analysis of Uniswap markets. arXiv:1911.03380. https://arxiv.org/abs/1911.03380

[4] Bank for International Settlements (2025). Global FX trading hits $9.6 trillion per day in April 2025 and OTC interest rate derivatives surge 79%. Press release, 30 September 2025 (Triennial Central Bank Survey). https://www.bis.org/press/p250930.htm

[5] Cormen, T. H., Leiserson, C. E., Rivest, R. L. and Stein, C. (2022). *Introduction to Algorithms*, 4th edition. MIT Press. (Bellman–Ford and negative-weight cycles.)

[6] Daian, P., Goldfeder, S., Kell, T., Li, Y., Zhao, X., Bentov, I., Breidenbach, L. and Juels, A. (2020). Flash Boys 2.0: frontrunning in decentralized exchanges, miner extractable value, and consensus instability. *2020 IEEE Symposium on Security and Privacy*. https://arxiv.org/abs/1904.05234

[7] Doepke, M. and Schneider, M. (2017). Money as a unit of account. *Econometrica*, 85(5), 1537–1574. doi:10.3982/ECTA11963

[8] Du, C., Sonawane, R. and Watsky, C. (2025). In the shadow of bank runs: lessons from the Silicon Valley Bank failure and its impact on stablecoins. *FEDS Notes*, Board of Governors of the Federal Reserve System, 17 December 2025. https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html

[9] Eckmann, B. (1944/45). Harmonische Funktionen und Randwertaufgaben in einem Komplex. *Commentarii Mathematici Helvetici*, 17, 240–255. https://eudml.org/doc/138857

[10] Ellerman, D. P. (1984). Arbitrage theory: a mathematical introduction. *SIAM Review*, 26(2), 241–261. doi:10.1137/1026035

[11] Foucault, T., Kozhan, R. and Tham, W. W. (2017). Toxic arbitrage. *Review of Financial Studies*, 30(4), 1053–1094. doi:10.1093/rfs/hhw103

[12] Gopinath, G., Boz, E., Casas, C., Díez, F. J., Gourinchas, P.-O. and Plagborg-Møller, M. (2020). Dominant currency paradigm. *American Economic Review*, 110(3), 677–719. doi:10.1257/aer.20171201

[13] Hatcher, A. (2002). *Algebraic Topology*. Cambridge University Press. (Chapter 0: cones are contractible.)

[14] Jevons, W. S. (1875). *Money and the Mechanism of Exchange*. London: Henry S. King. Chapter I, "Barter". https://www.econlib.org/library/YPDBooks/Jevons/jvnMME1.html

[15] Jiang, X., Lim, L.-H., Yao, Y. and Ye, Y. (2011). Statistical ranking and combinatorial Hodge theory. *Mathematical Programming*, 127(1), 203–244. doi:10.1007/s10107-010-0419-x. https://arxiv.org/abs/0811.1067

[16] Kaiko Research (2025). Stablecoin adoption amid new rules. 10 March 2025. https://www.kaiko.com/resources/stablecoin-adoption-amid-new-rules

[17] Krugman, P. (1980). Vehicle currencies and the structure of international exchange. *Journal of Money, Credit and Banking*, 12(3), 513–526. https://econpapers.repec.org/RePEc:mcb:jmoncb:v:12:y:1980:i:3:p:513-26

[18] Lamont, O. A. and Thaler, R. H. (2003). Can the market add and subtract? Mispricing in tech stock carve-outs. *Journal of Political Economy*, 111(2), 227–268. https://econpapers.repec.org/RePEc:ucp:jpolec:v:111:y:2003:i:2:p:227-268

[19] Lim, L.-H. (2020). Hodge Laplacians on graphs. *SIAM Review*, 62(3), 685–715. doi:10.1137/18M1223101. https://arxiv.org/abs/1507.05379

[20] Makarov, I. and Schoar, A. (2020). Trading and arbitrage in cryptocurrency markets. *Journal of Financial Economics*, 135(2), 293–319. doi:10.1016/j.jfineco.2019.07.001

[21] McLaughlin, R., Kruegel, C. and Vigna, G. (2023). A large scale study of the Ethereum arbitrage ecosystem. *32nd USENIX Security Symposium*. https://www.usenix.org/conference/usenixsecurity23/presentation/mclaughlin

[22] Milionis, J., Moallemi, C. C., Roughgarden, T. and Zhang, A. L. (2022). Automated market making and loss-versus-rebalancing. arXiv:2208.06046. https://arxiv.org/abs/2208.06046

[23] Uniswap Labs. Fees. Developer documentation (accessed 8 December 2026). https://developers.uniswap.org/docs/get-started/concepts/fees

[24] Wang, Y., Chen, Y., Deng, S. and Wattenhofer, R. (2022). Cyclic arbitrage in decentralized exchanges. *Companion Proceedings of the Web Conference 2022*, 12–19. doi:10.1145/3487553.3524201. https://arxiv.org/abs/2105.02784

[25] *Tensor Money* (2026). Tensor-money track of the first anthology, §4.2. `anthology-2/tm-papers/tensor-money.md`.

[26] *Earmark and Tier* (2026). Tensor-money track of the first anthology, Propositions 1 and 2, §4. `anthology-2/tm-papers/earmark-and-tier.md`.

[27] *The Loop and the Key* (2026). Synthesis of the first anthology, S1–S2. `anthology-2/synthesis/the-loop-and-the-key.md`.

---

*The Unit of Account and Its Failure, v0.2 draft, 8 December 2026. v0.2 applies the cold read and reference audit: the fee parameter of [3] restated; the local-to-global theorem stated in its one-directional form; the proofs of Propositions 1 and 3 corrected for loops through the hub, and the bound's tightness limited to chordless loops avoiding it; the claim that the hub gives the tightest prices limited to comparable fees; the simulation's reading corrected (triangle checks bound but do not remove loop error in a hub market; the excess statistic averages over all draws); the Ellerman citation completed. Corrections will be made in place and logged in the series errata.*
