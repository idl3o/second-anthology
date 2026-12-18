---
title: "Contagion in Composable Finance"
subtitle: "How a failure travels through lending, liquidations, oracles and loops: seven cases from 2020 to 2026, a liquidation-spiral threshold, the trade between market and pegged oracles, and a dependency graph of the paths a failure can take"
series: "The Second Anthology"
part: "II. Money and markets"
number: 12
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (liquidation-spiral model with a derived threshold, a looping identity, and a stylised dependency graph), with a case catalogue and literature synthesis"
---

# Contagion in Composable Finance

*How a failure travels through lending, liquidations, oracles and loops: seven cases from 2020 to 2026, a liquidation-spiral threshold, the trade between market and pegged oracles, and a dependency graph of the paths a failure can take*

The Second Anthology · Paper 12 · v0.2 draft · 8 December 2026

---

## Abstract

Decentralised finance is built from parts that call each other: a token issued by one protocol is lent on a second, priced by a third and traded on a fourth. This "composability" is its main technical advantage and its main channel of contagion. This paper asks how a failure travels through such a system, and what stops it. It assembles seven cases from 2020 to 2026, from MakerDAO's "Black Thursday" in March 2020 to the collapse of Stream Finance's xUSD in November 2025 and the Resolv exploit in March 2026, and classifies the channel each failure used. Three mechanisms account for most of them, with code dependency a fourth channel: liquidations that sell collateral into thin markets, oracles that report a price the market cannot realise, and loops in which a token is borrowed against to buy more of itself. A model of each gives three results. First, a liquidation spiral runs away when the depth of the market liquidators sell into falls below about twice the collateral that liquidations sell per unit fall in log price; in the simulation, a 20 per cent shock was amplified 1.16 times when the pool held twice the collateral and 3.4 times when it held one and a half times, either side of the derived threshold of 1.8 (Proposition 1). Second, an oracle pegged at par trades the spiral for insolvency: it prevents liquidations, as Aave's pegging of USDe to USDT did when USDe fell to about 65 cents on one exchange during the crash of 10 October 2025 (a day on which Aave processed about $180 million of liquidations with about half a million dollars of bad debt); but if the token's true value falls, lenders hold the loss at default, as the lenders to xUSD did when it fell to 26 cents. A market oracle avoids that loss when the fall is real, gradual and liquidity deep, matches it in a sudden jump, and in a thin market turns it into a fire sale borne by borrowers. The peg is right only while redemption works (Proposition 2). Third, looping multiplies exposure per unit of equity by 1/(1−l) at loan-to-value l, ten times at 90 per cent, so a token that is mostly re-lent to itself can show liabilities several times its backing, as Stream's did (Proposition 3). A stylised dependency graph, with illustrative exposures and buffers, shows two shapes of contagion: wide and shallow, through shared inputs such as the major stablecoins, staked ether and price oracles, which reach almost every protocol in one step; and narrow and deep, through loops among small issuers and curated vaults, which fail in chains but lose little in total. The isolation of lending markets, which spread through DeFi after 2022, has worked against the second shape, confining Stream's losses to the vaults and issuers that chose to lend to it, and does nothing against the first.

## Plain-language summary

In decentralised finance, programs on a blockchain lend, trade and issue tokens, and they are built to plug into each other. A token issued by one program can be used as collateral to borrow from another, its price can come from a third, and it can be traded on a fourth. This makes new products easy to build, and it means a failure in one place can spread. This paper looks at seven times that happened, between 2020 and 2026, and finds three ways it spreads. The first is the "liquidation spiral": when prices fall, loans are closed automatically by selling the collateral, and if the market is thin, those sales push prices down further, which closes more loans. The paper works out when this runs away: roughly, when the market is less than twice as deep as the amount of collateral that gets sold for each step down in price. The second is the price feed. A lending program needs to know what collateral is worth. If it reads the market price, it can be caught in a spiral; if it simply assumes a token is worth one dollar, it avoids the spiral but is stuck with the loss if the token really is worth less. Neither choice is safer in every case; which loses less depends on how the price falls. The third is "looping": borrowing against a token to buy more of the same token, again and again. At a high enough borrowing limit this multiplies a small amount of real money into a large tower of claims, which collapses all at once. The paper ends with a map of how DeFi's main parts depend on each other. A failure of one of the big shared parts, such as a major stablecoin or price feed, would reach almost everything; a failure of a small, looped token tends to knock over a chain of small vaults but does little damage overall.

## 1. The question

How does a failure travel through composable finance, and what stops it?

Paper 6 of this series asked what the new stablecoin laws prevent; paper 13 catalogued the failures of oracles, the programs that bring outside prices onto a chain. This paper asks what happens next: when one part fails, which others fail with it, by what channel, and what designs limit the spread. Regulators have asked the same question. The Financial Stability Board concluded in 2023 that DeFi has the same vulnerabilities as traditional finance (operational fragility, liquidity and maturity mismatch, leverage and interconnectedness) but that they "play out differently" because of its features [7]. The aim here is to say precisely how.

The first anthology of this project met the core of the oracle problem in another setting. Its paper *Earmark and Tier* found that a tariff between positions "bounds prices and never sets one": par is always consistent with the tariff, but whether a position trades away from par depends on what holders think it is worth, which the tariff does not know. A redemption promise is such a bound. An oracle that reports a token at par because it is redeemable at par mistakes the bound for the price, and §4.3 shows what that costs when redemption stops.

## 2. Background

### 2.1 How DeFi lending works

A DeFi lending market accepts deposits of tokens and lends them against collateral. Each collateral token has a *loan-to-value* limit (how much can be borrowed per dollar of collateral) and a *liquidation threshold*, slightly higher. A position's *health factor* is collateral value times threshold divided by debt; when it falls below one, anyone may *liquidate* it by repaying part of the debt and taking collateral worth that amount plus a *bonus*, typically 5 to 10 per cent. Liquidators then usually sell the collateral. If collateral is exhausted before the debt is covered, the remainder is *bad debt*, borne by depositors or a reserve. Collateral is valued by an *oracle*: a feed of market prices, an exchange rate read from a contract, or a fixed value.

Since 2022 lending has moved towards *isolated markets*: each pair of collateral and loan token is a separate market, and *curators* run vaults that choose which markets to lend into (Morpho and Euler are the main examples). A curator's choices determine its depositors' exposure.

### 2.2 How tokens depend on each other

Many DeFi tokens are claims on other tokens. Staked ether (stETH, wstETH) is a claim on ether staked through Lido; USDe is a synthetic dollar backed by crypto collateral hedged with short futures, plus stablecoins; Pendle's principal tokens (PT) split a yield-bearing token into a fixed-rate claim and its yield. Each layer adds a dependency: a PT on staked USDe depends on Pendle, on Ethena, on the exchanges where Ethena hedges, and on the stablecoins Ethena holds.

### 2.3 Terms used below

- *Depth D*: the reserve of the collateral asset in the pool liquidators sell into, before the shock, relative to total collateral.
- *Liquidation curve s(p)*: collateral that liquidations sell (in the first round, after the close factor and including the bonus) per unit fall in the log price, at price p.
- *Hard peg*: an oracle that reports a token at a fixed value (usually par).
- *Loop*: depositing a token, borrowing against it, buying more of it and depositing again.
- *Shared input*: an asset or service on which many protocols depend directly.

## 3. State of the art

### 3.1 Research

Gudgeon, Perez, Harz, Livshits and Gervais showed in 2020 that a flash-loan governance attack could have taken control of MakerDAO, then holding about $0.5 billion of collateral, and that with enough illiquidity a lending protocol with $400 million of debt could become undercollateralised within 19 days [8]. Qin, Zhou, Gamito, Jovanovic and Gervais measured liquidations on the four largest Ethereum lending protocols and found that their designs reward liquidators well but sell excessive discounted collateral at borrowers' expense [13]. Kitzler, Victor, Saggese and Haslhofer mapped the interactions of 23 DeFi protocols and found that exchanges and lending protocols are the most central, that interactions occur mainly within one strongly connected component, and that standard community-detection methods cannot separate protocols [11]. Heimbach and Huang, at the BIS, measured wallet-level leverage at about 1.4 to 1.9 and found that higher leverage raises the share of debt close to liquidation [9]. Chiu, Ozdenoren, Yuan and Zhang modelled DeFi lending with rigid contracts and found a price–liquidity feedback that yields multiple self-fulfilling equilibria [3].

### 3.2 Seven cases

| Case | Date | What failed | Channel | Outcome |
|---|---|---|---|---|
| MakerDAO, "Black Thursday" | 12–13 Mar 2020 | ETH price crash, network congestion, delayed oracles, keepers absent | liquidation (auctions cleared at zero) | 1,462 of 3,994 liquidations at a 100% discount; $8.325m lost to zero bids [4] |
| Terra (UST) | May 2022 | algorithmic stablecoin | backing, reflexive | collapse; covered in paper 6 [12] |
| Curve (Vyper bug) | Jul 2023 | pool contracts compiled with faulty Vyper versions | code dependency, then collateral | over $61m taken; CRV fell to $0.086 on some DEXs; ~$100m of founder loans backed by 47% of circulating CRV on Aave and Frax; averted by OTC sales [5] |
| Crash of 10–11 October | Oct 2025 | market-wide fall; USDe to about $0.65 on Binance only | liquidation (mostly centralised venues) | over $19bn liquidated in 24 hours, ~75% on Hyperliquid and Bybit [6]; Aave pegged USDe to USDT [6]; Aave ~$180m of on-chain liquidations, ~$0.5m bad debt [2] |
| Stream Finance (xUSD) | Nov 2025 | fund manager loss of $93m | loop, backing, pegged oracle | xUSD to $0.26; ~$285m of debt across curators; Elixir's deUSD, ~65% of whose backing was lent to Stream, shut down [14][15] |
| Balancer V2 | Nov 2025 | flaw in pool contracts | code dependency (forks) | ~$128m across six chains; forks inherited the flaw; Berachain halted and hard-forked [1] |
| Resolv (USR) | Mar 2026 | a minting role with no on-chain limit | backing, collateral | ~80m USR minted against $100–200k; USR to ~2.5 cents on Curve; Gauntlet's Morpho vault had ~$4.95m allocated to a wstUSR market; Aave reported no exposure; several lenders paused markets [10] |

Two patterns are visible. The losses that travelled furthest went through *collateral* (a failed token held as collateral elsewhere) and *backing* (a failed token held in another token's reserve). And the large, diversified lenders mostly held: Aave lost about half a million dollars on 10 October 2025 against $180 million of liquidations [2], and reported no exposure to Resolv [10]; the accounts of Stream's creditors list curators and Elixir, not Aave [14][15]. The losses fell on small issuers and curated vaults that had chosen the failing collateral.

### 3.3 The gap

Each mechanism has been described; what is missing is a statement of when each one runs away, in terms that a protocol could monitor, and a comparison of the designs that stop one channel at the cost of opening another. That is §4.

## 4. Investigation

The script `code/12-contagion/contagion.py` (Python, NumPy) has three parts, reported in `output.txt`: (A) a liquidation spiral with market and pegged oracles, (B) the looping identity, and (C) a stylised dependency graph.

### 4.1 The liquidation spiral

*Model.* One lending market holds one unit of a collateral asset, priced at 1, spread over 4,000 borrowers whose health factors are all at least 1.05 (1.05 plus a lognormal excess with median 0.55). The liquidation threshold is 0.8, the bonus 5 per cent, and the close factor 50 per cent (100 per cent below a health factor of 0.95), as on Aave. An outside seller pushes the price down by a shock. Liquidators repay debt, seize collateral, and sell it at once into a constant-product pool whose reserve of the asset is D times the total collateral; each round of sales moves the price, which can make more positions liquidatable. Bad debt is counted when a position's collateral is exhausted before its debt is repaid.

**Proposition 1 (the spiral threshold).** Selling q units into a constant-product pool with asset reserve x lowers the log price by about 2q/x. If s(p) is the collateral that liquidations sell per unit fall in log price at price p, and x(p) is the pool's asset reserve at that price, one round of liquidation returns a further fall of 2s(p)/x(p) times the first. The spiral runs away when 2s(p)/x(p) > 1. For a constant-product pool pushed to price p by an outside sale, x(p) = D/√p, so in terms of the pre-shock depth the condition is D < 2s(p)√p.

*Argument.* The price impact of the constant-product pool follows from xy = k: the log price falls by 2·ln(1 + q/x) ≈ 2q/x. A fall of δ in log price causes s(p)·δ of collateral to be sold, which moves the price by a further 2s(p)δ/x(p). The loop is a geometric series with ratio 2s(p)/x(p) [derived, first order; ignores the discreteness of liquidation rounds].

In the simulation, the static liquidation curve gives s = 1.01 at a price of 0.80, so the predicted critical pre-shock depth for a 20 per cent shock is 2 × 1.01 × √0.8 = 1.8 (output §A). For deeper shocks it is larger, 2.2 at a price of 0.75 and 3.6 at 0.70, because more positions cluster there. The simulated amplification of a 20 per cent shock was 1.04 at D = 5, 1.16 at D = 2, 3.36 at D = 1.5 and 3.86 at D = 1 [measured, simulation]. The runaway appears between D = 2 and D = 1.5, either side of the predicted 1.8. Once it runs, it does not stop at a modest level: at D = 1, a 20 per cent shock ended in a 77 per cent fall with 3.9 per cent of debt unrecovered, and at D = 0.25 in a 96 per cent fall with 35 per cent unrecovered. A 10 per cent shock liquidated nobody, because the lowest starting health factor was 1.13, so no position was liquidatable above a price of about 0.885.

Two features matter for practice. First, the threshold depends on the *shape* of the liquidation curve, not just on total collateral: s(p) is large where many positions cluster near their thresholds, and Heimbach and Huang found that higher leverage raises the share of debt close to liquidation [9]. Second, D is the depth that liquidators actually reach. On 10 October 2025 about three-quarters of liquidations happened on two perpetual-futures venues, Hyperliquid and Bybit [6], and on-chain liquidators can sell into centralised order books; for ether and bitcoin, D is large. For a long-tail token whose liquidity sits in one on-chain pool, it can be small. Aave's bad debt that day arose from the mirror image of the model: positions that had *borrowed* thinly traded tokens, CRV and ENS, whose prices moved against borrowers faster than liquidators could act, including one position left with about $2 of ether collateral against $88,000 of ENS debt [2]. Thin liquidity hurts on the debt side too.

Black Thursday was a spiral of a different kind: D fell not because markets were thin but because liquidators could not reach them. Network congestion delayed oracles and drove off bidders, and auctions cleared at zero [4]. In the model's terms, the effective depth went to nothing.

### 4.2 The oracle choice

A lending market can value collateral at its market price, or at a value it believes is fundamental: par for a redeemable stablecoin, an exchange rate for a staking token. Aave valued USDe at the price of USDT during the October 2025 crash, so the fall of USDe to $0.65 on Binance did not trigger liquidations on Aave [6].

**Proposition 2 (where the loss lands).** With a market-price oracle, a fall in a collateral token's price triggers liquidations, which may spiral (Proposition 1) and recover value only as far as market depth allows. With a hard peg, no liquidations occur, the spiral is impossible, and if the token's true value falls to v, the lender's loss at default is the sum over positions of max(0, debt − v × collateral). Neither design is safer in every case once the true value has fallen; each chooses the loss's timing and who bears it, and which loses less depends on the path of the fall. A hard peg is better when the price fall is temporary and the token is in fact redeemable at par; a market oracle is better when the fall is real and gradual and liquidity is deep; in a sudden jump the two lose about the same.

*Argument and evidence.* The model's hard-peg runs show no liquidations and no bad debt until the true value falls below about 0.71 (0.8 divided by the lowest health factor, 1.13); at a true value of 0.5, 7.2 per cent of debt is lost, and at 0.26, 47.2 per cent, whatever the path. With a market oracle and deep liquidity (D = 10), losses valued at the same true values depend on the path: if the fall is a single jump, 9.8 and 49.7 per cent, about the same as the peg; if it comes in twenty steps, nothing, because liquidations close positions on the way down (output §A) [measured, simulation]. In a thin market (D = 1), a gradual fall to a true value of 0.75 sets off a spiral that drives the pool price to 0.21, leaves lenders 3.6 per cent short and costs liquidated borrowers far more, since they are sold out at a fraction of the token's value. When the fall is temporary or confined to one venue, the peg avoids all of this. The October 2025 crash was the first kind: USDe's fall was confined to one venue, and Ethena kept minting and redeeming throughout [6], so the peg was right. Stream's xUSD was the second kind: it was valued from contract prices that, in one account, "kept pretending everything was fine" after its backing was gone [15]; when it traded at 26 cents, lenders whose oracles had not let them liquidate held the loss [judgement on the mechanism; the source does not give per-market oracle settings]. In *Earmark and Tier*'s terms, the redemption promise bounded the price; the oracle treated the bound as the price; when withdrawals froze, the bound no longer held.

Between the two pure designs lie hybrids, and each fails in its own way. An oracle can read an exchange rate from the issuing contract (a staking token's rate of conversion into ether, say) and cap how fast that rate may grow, so that a manipulated contract cannot inflate collateral values overnight. The cap is a parameter, and parameters can be wrong. In March 2026 a misconfiguration of such a capped rate on Aave valued wstETH 2.85 per cent below its live rate; about 10,938 wstETH, some $27 million, was liquidated, no bad debt resulted, and Aave recovered part of the liquidators' excess, including through refunds from BuilderNet, to compensate users [17]. Here the oracle's error created the losses, which fell on borrowers rather than lenders. A third hybrid uses the market price but pauses liquidations, or switches to the peg, when the market departs from the redemption value by more than a set amount. That design is only as good as its knowledge of whether redemption is open, which is the one thing a chain cannot observe directly: Stream froze withdrawals off-chain [14].

The general point is that every oracle design embeds a belief about the relation between a token's market price and its value, and every design loses when that belief is wrong. A market oracle believes the price; a peg believes the promise; a capped rate believes the issuer's contract within a band. The choice is of which error to be exposed to. Diversified lenders that use different designs for different collateral, and accept each token only up to a limit, spread that exposure; a curated vault that holds one exotic collateral at a high loan-to-value concentrates it.

Paper 13 found that most oracle failures are failures of the market an oracle reads, not of the oracle itself. Proposition 2 adds that an oracle which ignores the market is not safer, only differently exposed: it is safe exactly as long as redemption is open.

### 4.3 Loops

**Proposition 3 (the looping identity).** A holder with equity E who deposits a token, borrows at loan-to-value l, buys more of the token and repeats without limit holds E/(1−l) of the token and owes lE/(1−l). The position's equity is wiped out by a fall of 1−l in the token's value, and a lender's loss per unit of loans, if the token falls to v and the position is not liquidated, is max(0, 1 − v/l) [derived, an identity].

At l = 0.9, exposure is ten times equity, equity disappears at a 10 per cent fall, and a fall to 75 cents costs the lender 16.7 per cent of its loan; at l = 0.93, fourteen times, 7 per cent, and 19.4 per cent (output §B). Loops of this kind built Ethena's footprint on Aave: about $6.4–6.6 billion of Ethena-related positions in August 2025 (the components sum to $6.6 billion), of which $4.2 billion was Pendle principal tokens on staked USDe, supported by the trade of borrowing against those tokens to buy more [16]. Chaos Labs warned that the loop "can become reflexive" if funding rates reversed [16].

Stream was a loop of loops. In one reconstruction, USDC was turned into Elixir's deUSD, deUSD was used as collateral to borrow stablecoins, those were swapped back into USDC, and the USDC minted more of Stream's xUSD, against which Elixir in turn lent [15]. A community estimate put Stream's backing at about $170 million against $530 million of liabilities [15], a backing ratio of 0.32 (the source calls the ratio 4.1 times; the figures give 3.1). xUSD's lowest price, 26 cents, sat below that ratio, as it would if recoveries were expected to be costly or slow [measured, second-hand; recovery estimates of 10 to 30 cents were reported [15]].

### 4.4 The dependency graph

The script builds a stylised graph of fifteen nodes: the two main dollar stablecoins, USDe, staked ether, a Chainlink ether price feed, Aave, Morpho and Euler curated vaults, Sky's USDS, Pendle principal tokens, Curve pools, xUSD, deUSD, a curator, and Binance's margin system. Edges carry an exposure in billions of dollars and a kind: collateral, backing, underlying, oracle or liquidity. Each kind has an assumed loss given failure (25, 60, 60, 10 and 10 per cent), and each node a buffer it can absorb before it fails. Some exposures are anchored to published figures (Ethena's $1.3 billion of USDe, $1.1 billion of sUSDe and $4.2 billion of PTs on Aave [16]; Stream's $124 million to its largest curator and $68 million to Elixir [14]); the rest, and every buffer, are illustrative. The graph is a device for seeing shapes, not an estimate of losses [judgement].

Single-node failures fall into two groups (output §C). *Wide and shallow*: the failure of USDT, USDC, USDe or staked ether causes losses of $1.5 to 4.4 billion in the stylised graph, reaching Aave and several others in one or two steps. The failure of the ether price feed reaches every market that uses it at once. These are shared inputs; no amount of market isolation separates protocols from them. Two quirks of the cascade count should be kept in mind: losses to a node that has already failed are not counted again, and losses are summed across layers, which is why USDT, whose failure runs partly through USDe, scores higher than USDe; and with every buffer halved, USDC's figure nearly doubles, to $6.1 billion. The ranking is sensitive to the invented buffers. *Narrow and deep*: the failure of xUSD causes losses of about $0.1 billion but brings down a curator and deUSD (and, with halved buffers, Euler's exposed vaults), a chain of small failures with little total loss. This matches Stream: about $285 million of debt across curators [14], Euler's own DAO markets with "zero exposure" [15], and no lending protocol's core markets among the listed creditors [14][15].

### 4.5 What a protocol could monitor

The propositions translate into quantities a lending protocol, a curator or a supervisor could track from chain data.

- *Spiral margin.* For each collateral asset, the ratio D/2s(p) at prices 10, 20 and 30 per cent below the current price, where D is the depth reachable by liquidators within one block and s(p) is read from the distribution of positions' health factors. A ratio below one at any of these prices marks an asset that can spiral. The same measure applied to borrowed assets, which can spike in price, would have flagged the CRV and ENS debt that left Aave with bad debt in October 2025 [2].
- *Oracle mode and its assumption.* For each collateral, whether it is priced by market, peg or capped rate, and for pegs, the share of the token's supply that can be redeemed within a day. A peg on a token whose redemption is slow or discretionary carries Stream's risk.
- *Loop share.* The share of a token's supply that is deposited as collateral by addresses that have borrowed to acquire it, and the average loan-to-value of those positions. Proposition 3 converts this into the fall at which loopers' equity is exhausted; Ethena's $4.2 billion of PTs on Aave in August 2025 [16] is the kind of position this measures.
- *Shared-input exposure.* For each protocol, the share of its collateral or reserves in each of the major stablecoins, staked ether and each oracle provider. This is the wide-and-shallow channel, and no protocol can measure it alone, because the exposure of its counterparties matters as much as its own.

None of these is novel in isolation; risk firms already publish versions of several. What the propositions add is a threshold for each: a depth below which liquidation feeds on itself, a redemption condition under which a peg is safe, and a loan-to-value at which a loop's equity is gone after a given fall.

**Proposition 4 (two shapes of contagion).** Failures of shared inputs spread wide and shallow; failures of looped, thinly backed tokens spread narrow and deep. Isolated markets and curated vaults limit the second, by confining exposure to those who chose it, and do nothing against the first [judgement, from the cases and the stylised graph].

## 5. The four lenses

### 5.1 Technical

Composability is a technical choice with a security consequence: any contract can call any other, so any dependency can be added without permission. The Curve and Balancer cases show a channel distinct from the three modelled here, *code dependency*: a flaw in a compiler or a widely forked contract becomes a flaw in every protocol that used it at once. Balancer's flaw was inherited by forks on several chains, and one chain, Berachain, halted and hard-forked to recover [1]. Oracles are the other technical choke point; Proposition 2 is a statement about oracle design, and paper 13 treats oracle failures in detail.

### 5.2 Economic

The economics of contagion here are those of leverage and fire sales, familiar from banking, with two differences. Liquidation is automatic and public, so there is no lender of last resort and no time to arrange one; the Curve case was resolved only by its founder selling 39 million CRV over the counter at a discount [5]. And leverage can be built without any lender's judgement, by loops that the protocol permits up to its loan-to-value limit. Chiu and co-authors' model suggests the absence of a backstop makes DeFi lending prone to self-fulfilling swings [3]; the evidence they cite, a coefficient of variation of Aave v2 deposits of 65 in 2021 against 10.4 for US demand deposits, is consistent with that [3].

### 5.3 Institutional

Curators are a new institution: risk managers who choose markets for depositors, are paid a share of yield, and are not regulated as fund managers. Stream's losses fell on depositors of curated vaults who may not have known the collateral their vault had chosen [14][15]. Isolation therefore moves the question of who checks collateral from the protocol's governance to curators, whose incentives favour yield. The large protocols' governance processes, slow and public, have in these cases been more cautious than curators; Aave reported no exposure to Resolv [10], and Stream's listed creditors were curators and issuers [14]. Market isolation also has a governance cost that the cases show only partly. A protocol that lists any market anyone creates cannot be blamed for a market's failure, but it cannot prevent one either; responsibility is pushed to curators and, through them, to depositors who chose a vault for its yield. Whether curators will develop the habits of conservative fund managers, or be displaced by them, is open. The FSB's concern with interconnectedness [7] applies here less to links between DeFi and banks, which remain limited, than to links among DeFi's own parts.

### 5.4 Human and ecological

The people who lose in contagion are rarely those who took the risk. Liquidated borrowers lose the bonus on top of their price loss [13]; depositors in curated vaults bear bad debt they did not choose; holders of tokens like deUSD, which fell over 97 per cent in 24 hours after Elixir shut it down [15], lose most. The ecological footprint of DeFi contagion is negligible beside these costs; the computation involved is ordinary transaction processing.

## 6. Synthesis

A failure in composable finance travels by three mechanisms, each with a condition for running away. A liquidation spiral runs away when market depth is less than about twice the collateral that becomes liquidatable per step down in log price. A pegged oracle prevents the spiral but leaves the lender holding any real loss at default; a market oracle does the reverse. A loop multiplies exposure by 1/(1−l) and turns a modest fall into a total loss of equity. The cases from 2020 to 2026 fit these mechanisms, with code dependency as a fourth channel. The dependency structure gives contagion two shapes: wide and shallow through shared inputs, narrow and deep through loops. The DeFi of 2026 has learned to contain the second, with isolated markets and curators, at the cost of moving risk decisions to curators. It has not contained the first and probably cannot, since a lending market that does not depend on the main stablecoins, staked ether and a few oracles has little to lend.

## 7. The strongest case against

*DeFi contagion has been small.* The largest cases since 2023 cost tens or low hundreds of millions of dollars, and the largest lender lost half a million on the most violent day in crypto's history. On this view the system works. The answer is that the system has worked against narrow-and-deep contagion, which is what it has faced; it has not faced the failure of a shared input. The stylised graph suggests that such a failure would be different in kind.

*The models are too simple.* The spiral model has one asset and one pool; real liquidators sell across venues, and some hold rather than sell. The threshold is a condition on effective depth, which is hard to measure. The graph's buffers are invented. The claims are about mechanisms and shapes, not magnitudes.

*Hard pegs are just correct pricing.* A redeemable stablecoin is worth par while redemption works, so pegging it is correct, not a risk choice. Proposition 2 agrees; the risk is precisely that the peg is correct only while redemption works, and the oracle has no way to know when that stops.

## 8. What would change the conclusion

- A failure of a major stablecoin, staked ether or a major oracle that stayed contained would contradict the wide-and-shallow claim of Proposition 4.
- A measured liquidation spiral that ran away at depths well above 2s(p), or failed to run away well below it, would count against Proposition 1.
- Evidence that curated vaults systematically avoided failing collateral, or that their depositors understood their exposures, would weaken §5.3.

## 9. What is declined

- *Live measurement.* This environment cannot reach chain data, so the graph is stylised and the spiral model is simulated. The script can be adapted to real positions (health factors per market, pool reserves) to estimate s(p) and D for any collateral.
- *Exploits as such.* The catalogue includes exploits only where losses travelled beyond the exploited protocol.
- *Cross-chain bridges* as a channel of contagion are treated in paper 17.
- *Links between DeFi and banks* are treated only through stablecoin reserves (paper 6).

## Related papers in this series

Paper 6 (*Stablecoins After the Rules*) on runs and reserves; paper 10 (*The Order of Things*) on liquidation MEV; paper 13 (*The Problem of Outside Truth*) on oracles; paper 17 (*Borrowed Security*) on bridges and restaking.

## Appendix A. Computation

`code/12-contagion/contagion.py` writes `output.txt`. Section A: spiral by depth and shock; the static liquidation curve s(p); hard-peg and market-oracle losses by true value. Section B: the looping identity. Section C: the stylised graph, single-node cascades, and a sensitivity run with halved buffers. Seeds are fixed.

| Quantity | Value | Source |
|---|---|---|
| s(p) at p = 0.80; predicted critical pre-shock depth | 1.01; 1.8 | output §A |
| Amplification of a 20% shock at D = 5, 2, 1.5, 1 | 1.04, 1.16, 3.36, 3.86 | output §A |
| Final fall and bad debt, 20% shock, D = 1 | 77%, 3.9% | output §A |
| Hard peg, true value 0.5 and 0.26: bad debt | 7.2%, 47.2% | output §A |
| Market oracle, D = 10, same falls: jump / gradual | 9.8%, 49.7% / 0%, 0% | output §A |
| Exposure at l = 0.9 and 0.93 | 10×, 14.3× | output §B |
| Stream backing ratio (community estimate) | 0.32 | output §B, [15] |
| Stylised losses: USDT, USDe, USDC, stETH, xUSD | 4.42, 3.37, 3.30, 1.50, 0.11 ($bn) | output §C |

## Claim status summary

| Claim | Status |
|---|---|
| DeFi has traditional finance's vulnerabilities, playing out differently | established [7] |
| Seven-case catalogue | measured, from cited reports [1][2][4][5][6][10][14][15] |
| Proposition 1: spiral threshold D < 2s(p)√p (pre-shock depth) | derived (first order); simulation agrees |
| Proposition 2: market vs pegged oracle chooses where loss lands | argued; simulated for jumps and gradual falls; consistent with Oct 2025 and Stream |
| Proposition 3: looping identity | derived (identity) |
| Ethena footprint on Aave ~$6.4bn (Aug 2025) | measured [16] |
| Stream backing ratio ~0.32 | measured, second-hand community estimate [15] |
| Proposition 4: two shapes of contagion; isolation limits only one | judgement from cases and stylised graph |

## References

[1] AMBCrypto (2025). $128M Balancer hack drains six blockchains, forces Berachain network fork. 3 November 2025. https://ambcrypto.com/128m-balancer-hack-drains-six-blockchains-forces-berachain-network-fork/

[2] Chaos Labs (2025). Chaos Labs risk report: insights from recent market events, 10/11/25. Aave governance forum, 11 October 2025. https://governance.aave.com/t/chaos-labs-risk-report-insights-from-recent-market-events-10-11-25/23248

[3] Chiu, J., Ozdenoren, E., Yuan, K. and Zhang, S. (2023). On the fragility of DeFi lending. Bank of Canada Staff Working Paper 2023-14. https://www.bankofcanada.ca/wp-content/uploads/2023/02/swp2023-14.pdf

[4] CoinDesk (2020). For DeFi's sake, Maker should take blame for Black Thursday losses (on the auctions of 12–13 March 2020). https://www.coindesk.com/for-defis-sake-maker-should-take-blame-for-black-thursday-losses

[5] Cointelegraph (2023). Curve Vyper exploit: the whole story so far. 4 August 2023. https://cointelegraph.com/news/curve-vyper-exploit-whole-story-so-far

[6] Galaxy Research (2025). Crypto's most violent flash crash yet. 15 October 2025. https://www.galaxy.com/insights/research/cryptos-flash-crash-liquidation-binance-adl-auto-deleveraging

[7] Financial Stability Board (2023). The financial stability risks of decentralised finance. 16 February 2023. https://www.fsb.org/2023/02/fsb-assesses-financial-stability-risks-of-decentralised-finance/

[8] Gudgeon, L., Perez, D., Harz, D., Livshits, B. and Gervais, A. (2020). The decentralized financial crisis. *Crypto Valley Conference on Blockchain Technology (CVCBT) 2020*. arXiv:2002.08099. https://arxiv.org/abs/2002.08099

[9] Heimbach, L. and Huang, W. (2024). DeFi leverage. BIS Working Paper 1171, 13 March 2024. https://www.bis.org/publ/work1171.pdf

[10] DeFi Prime (2026). The Resolv USR exploit: $80M minted from thin air, and what it tells us about DeFi's trust problem. 22 March 2026. https://defiprime.com/resolv-usr-exploit

[11] Kitzler, S., Victor, F., Saggese, P. and Haslhofer, B. (2023). Disentangling decentralized finance (DeFi) compositions. *ACM Transactions on the Web*. arXiv:2111.11933. https://arxiv.org/abs/2111.11933

[12] Liu, J., Makarov, I. and Schoar, A. (2023). *Anatomy of a Run: The Terra Luna Crash.* NBER Working Paper 31160. https://www.nber.org/papers/w31160

[13] Qin, K., Zhou, L., Gamito, P., Jovanovic, P. and Gervais, A. (2021). An empirical study of DeFi liquidations: incentives, risks, and instabilities. *ACM Internet Measurement Conference (IMC) 2021*. doi:10.1145/3487552.3487811. arXiv:2106.06389. https://arxiv.org/abs/2106.06389

[14] The Block (2025). Analysts map $285M in potential exposure across DeFi after Stream Finance's $93M loss. 4 November 2025. https://www.theblock.co/news/defi/2025-11-04-analysts-map-285m-in-potential-exposure-across-defi-after-stream-finances-93m-loss-377491

[15] Rekt (2025). The loop contagion. 18 November 2025. https://rekt.news/loop-contagion

[16] The Block (2025). Chaos Labs debates USDe risks as Pendle looping trade swells Ethena's Aave footprint to $6.6 billion. 18 August 2025. https://www.theblock.co/post/367265/chaos-labs-debates-usde-risks-as-pendle-looping-trade-swells-ethenas-aave-footprint-to-6-6-billion

[17] Cointelegraph (2026). Aave oracle glitch triggers $27M in liquidations. 11 March 2026. https://cointelegraph.com/news/aave-capo-oracle-glitch-27m-liquidations

---

*v0.2 draft, 8 December 2026. Inputs as of March 2020 to March 2026. Changes from v0.1 after a cold read and reference audit: Proposition 1's threshold corrected for the pool's reserve after the shock (D < 2s(p)√p, 1.8 rather than 2.0 for a 20 per cent shock) and s(p) defined as collateral sold, as the code measures it; Proposition 2 rerun with losses valued at true value for both oracle designs and with gradual as well as sudden falls, and restated (a market oracle avoids the loss in a gradual fall with deep liquidity, matches the peg in a jump, and in a thin market turns it into a fire sale); Aave's October 2025 bad debt correctly attributed to borrowed CRV and ENS; unsupported statements about Aave and Stream removed; the Chiu et al. comparison corrected (10.4 for demand deposits); October 2025 venues described as perpetual-futures venues; the hard-peg onset and the 10 per cent shock explained from the lowest starting health factor; the graph's quirks and illustrative status stated where its numbers are used; code dependency named in the abstract.*

*Corrected in place, 18 December 2026: Proposition 2 and the summary no longer say that neither oracle design reduces the loss, which §4.2's own simulation contradicts. See the errata.*
