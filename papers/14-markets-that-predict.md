---
title: "Markets That Predict"
subtitle: "Prediction markets: what a price is, how well they forecast, how to count the evidence, and what their regulated growth has changed"
series: "Second Anthology, Part III: Markets and Mechanisms"
paper: 14
version: "v0.2"
date: 2026-12-09
status: "draft"
license: "CC BY 4.0"
---

# Markets That Predict

*Second Anthology, Paper 14 · v0.2 · 9 December 2026*

## Abstract

Prediction markets went from a niche to a mass market between 2024 and 2026. In November 2026 traders put $147.7 billion through them, $121.3 billion on Kalshi and $21.4 billion on Polymarket. The case for them rests on one claim: that a price is a probability, and a good one. This paper examines that claim from first principles and against the published evidence. It reaches four results. First, a price is not in general anyone's belief. In Manski's model, in which traders are risk-neutral with equal budgets, the price is a quantile of the distribution of beliefs, not its mean. For skewed belief distributions of the kind a longshot might draw, the price in our examples sits 6 to 8 points above the average belief (0.27 against 0.20). Second, the evidence on calibration is good but must be counted correctly. The large studies show prices that track outcomes closely: Kalshi reports Brier scores near 0.02 at close across 2.3 million markets. They also show a favourite-longshot bias on both platforms, with a Polymarket recalibration slope of about 1.11. But markets are grouped into events, and dollars are concentrated in a few events. The right unit of evidence is the independent event, weighted by how much each actually counts, not the market or the trade. A simulation calibrated to the 2026 Polymarket evidence reproduces the width of its pooled-dollar interval: a longshot return that is clearly negative when each market is weighted equally becomes statistically indistinguishable from zero when dollars are pooled, from concentration alone. Pooled dollar returns from about 99,000 events can have the statistical weight of a few hundred to a few thousand. Third, detecting a slope of 1.11 with 80 per cent power needs about 3,200 independent events, and detecting a slope of 1.05 needs about 14,000. The headline samples are large enough only if their dependence is modest. Fourth, the markets' growth has changed what they are. In 2026 the volume is mostly sports. A quarter of Polymarket's historical volume was estimated to be wash trading. The first insider-trading case, brought in April 2026, involves a soldier who allegedly staked about $34,000 on classified knowledge and made over $400,000 in profit. Federal appeals courts have split on whether sports contracts are swaps or bets, and three petitions are before the Supreme Court. Markets that predict well are real. They are a smaller part of the volume than the headlines suggest.

## Plain-language summary

A prediction market lets people bet on whether something will happen, and the price of a "yes" share, between 0 and 1 dollar, is read as the chance it happens. This paper asks whether that reading is right. In theory, the price is not simply the average of what traders believe; it depends on how much money each has and how they bet, and it can be well off the average when opinions are lopsided. In practice, the big platforms' prices line up well with what actually happens, but cheap long shots are slightly too expensive and strong favourites slightly too cheap. The paper shows that many published accuracy figures count the evidence too generously, because many markets are tied to the same event and a few events attract most of the money. It then describes what the markets have become: mostly sports betting, with some fake trading and at least one alleged case of a soldier betting on a secret military operation, and with US courts disagreeing about whether they are financial markets or gambling.

---

## 1. The question

Hayek argued in 1945 that the economic problem is how to use knowledge that "never exists in concentrated or integrated form but solely as the dispersed bits of incomplete and frequently contradictory knowledge which all the separate individuals possess", and that prices do this [1]. A prediction market applies the idea literally. It lists a contract that pays one dollar if an event happens, lets anyone trade it, and reads the price as the crowd's probability. Wolfers and Zitzewitz's 2004 survey gave the field its modern form: such markets had forecast elections, box-office takings and corporate events at least as well as polls and experts [2]. Arrow and twenty-one co-authors argued in *Science* in 2008 that regulators should make room for them [3].

They now have room. Kalshi, regulated by the US Commodity Futures Trading Commission (CFTC), and Polymarket, which runs on a public blockchain and in 2025 bought a CFTC-licensed exchange to return to the United States [4][5], together handled $142.7 billion of the $147.7 billion traded on all prediction markets in November 2026 [6]. Blockchains are part of this story in two ways. Polymarket settles trades on the Polygon chain, so its whole history is public, which is why most of the academic evidence in §3 is about Polymarket. And its outcomes are resolved by an oracle, UMA, whose failures paper 13 of this series catalogued.

This paper asks: **is a prediction-market price a probability, how well do these markets forecast, how should their record be counted, and what has their growth into a mass market changed?**

## 2. Background

### 2.1 The contract

A binary contract pays $1 if an event occurs and nothing otherwise. Its price p lies between 0 and 1. If traders are risk-neutral and agree on probability π, arbitrage sets p = π. A market with n mutually exclusive outcomes lists n contracts whose prices should sum to 1. Polymarket groups such contracts into an *event* (for example, "Who will win the election?") with one *market* per outcome; most published Polymarket datasets record both levels.

### 2.2 Two ways to trade

An *order book* matches buyers with sellers at prices they post. Kalshi and Polymarket both use order books. A *market maker* quotes prices algorithmically. Hanson's logarithmic market scoring rule (LMSR) is the standard design: the market maker's cost function is C(q) = b·ln Σ exp(q_i/b), the price of outcome i is the softmax of quantities, and the market maker's worst-case loss is b·ln n [7][8]. The parameter b sets liquidity: a larger b means prices move less per dollar traded, and costs the sponsor more.

### 2.3 Measuring a forecast

*Calibration* asks whether events priced at p happen a fraction p of the time. A *reliability diagram* plots outcome frequency against price bins. The *Brier score* is the mean squared difference between price and outcome (0 is perfect; 0.25 is a coin toss at 50 per cent). A *recalibration slope* b fits logit(true probability) = a + b·logit(price): b = 1 is calibrated, b > 1 means prices are compressed towards 0.5 (longshots too expensive, favourites too cheap), b < 1 means overconfidence. The *favourite-longshot bias* is the classic finding from racetracks that low-probability outcomes are overpriced and high-probability ones underpriced [9].

## 3. State of the art

### 3.0 A short history

The modern record begins with the Iowa Electronic Markets, run by the University of Iowa since 1988 as a small, real-money teaching and research market, later operating under CFTC no-action letters. Berg, Nelson and Rietz compared its prices with 964 national polls across five US presidential elections from 1988 to 2004 and found the market closer to the eventual result 74 per cent of the time, and significantly better than the polls in every election when forecasting more than 100 days ahead [21]. That study set the template for the claim that markets beat polls: compare a price with a poll at the same date, and score both against the outcome.

Hanson pushed the idea further in two directions. Technically, his market scoring rules made it possible to run a market with few traders by having an automated market maker absorb the other side [7][8]. Politically, his proposal of *futarchy*, in which voters choose the measure of welfare and betting markets choose the policies expected to raise it, turned prediction markets from a forecasting tool into a decision mechanism [22]. Both ideas reached blockchains: Augur, launched on Ethereum in 2018, built a decentralised market with token-holder resolution (paper 13), and several decentralised organisations have since experimented with decision markets. The volume, however, went elsewhere. The two platforms that dominate 2026 are an order-book exchange regulated as a derivatives market (Kalshi) and an order-book exchange on a public chain with an oracle (Polymarket). Neither uses a market scoring rule for its main markets, and neither is a decision market.

The history matters for reading the 2026 evidence. The early studies measured markets whose volume was small, whose traders were mostly interested in the outcome, and whose events were mostly elections. The 2026 markets are large, their traders are mostly interested in the bet, and their events are mostly games. Whether the early finding carries over is an empirical question that the studies of §3.2 address, but it should not be assumed.

### 3.1 Theory: what a price means

The claim that a price is a probability needs assumptions. Manski showed in 2006 that if risk-neutral traders with heterogeneous beliefs each bet their whole budget, the equilibrium price is a quantile of the belief distribution, not its mean; given a price p, the mean belief can lie anywhere in the interval (p², 2p − p²) [10]. Ali had linked the same condition to the favourite-longshot bias at racetracks in 1977 [23]. Wolfers and Zitzewitz replied that with log utility the price equals the wealth-weighted mean belief, that in plausible cases it is close to the mean, and that low risk aversion pushes prices towards one half and can itself produce a favourite-longshot pattern [11]. The two results bracket the truth: price is a summary of beliefs that depends on risk attitudes and on who has the money.

The favourite-longshot bias has two leading explanations. Snowberg and Wolfers tested them on racetrack data and found that misperception of probabilities (bettors overweighting small chances) fits better than a taste for risk [9]. Either way, it is a property of who trades, not a failure of the mechanism.

### 3.2 Evidence: calibration at scale

Four large studies of 2026 dominate the evidence.

**Kalshi.** Kalshi's own research analysed 2,324,833 resolved markets from 2021 to mid-2026. Its reliability diagrams track the diagonal closely in nearly every category; the Brier score is about 0.08 to 0.09 three months before resolution and about 0.02 at close; and a naive accuracy measure rises from 88.2 per cent at three months to 97.2 per cent at close [12]. It is an operator's study, and it does not report a favourite-longshot test on its summary page. An independent study by Bürgi, Deng and Whelan found a strong favourite-longshot bias on Kalshi, with buyers of contracts under 10 cents losing over 60 per cent of their stake [24].

**Polymarket calibration.** Walker's Princeton thesis (April 2026) analysed 188,509 resolved binary Polymarket markets with 1.88 million daily prices from November 2022 to December 2025. It found an overall Brier skill score of 0.398, from 0.264 in sports to 0.565 in politics; a recalibration slope of 1.112, meaning prices compressed towards 0.5; and a favourite-longshot bias in every domain, worse at longer horizons. Clustered bootstrapping widened the confidence intervals enough that two horizon bands lost significance, but the core miscalibration held [13].

**Polymarket returns.** Cardozo and Rivero-Wildemauwe (September 2026) studied 561 million purchases worth $22.49 billion. Weighting each market equally, contracts bought below 10 cents returned −6.30 per cent per dollar held to resolution and contracts above 90 cents returned +0.28 per cent: the classic bias. But the result depended on how the evidence was counted. Pooling dollars, the longshot return was −19.35 per cent with a confidence interval from −47 to +8 per cent; weighting each parent event equally, it was +4.09 per cent. The authors attribute the reversal to events with many child markets and to spending concentrated in a few events [14].

**Who makes the price.** Gómez-Cram, Guo, Jensen and Kung (London Business School and Yale) studied 1.72 million Polymarket accounts over 98,906 events and 210,322 markets ($13.76 billion). About 3 per cent of accounts were skilled, beating 10,000 random reshufflings of their own trades; skilled traders and market makers together, under 3.5 per cent of accounts, captured over 30 per cent of gains; 44 per cent of those skilled in one half of their events were skilled in the other; and skilled traders moved prices towards the eventual outcome [15]. The wisdom of the crowd, on this evidence, is the wisdom of a few.

### 3.3 Evidence: what the volume is

Two findings qualify the headline volumes. Kanoria, Ma, Sethi and Sirolly at Columbia estimated in November 2025 that about 25 per cent of Polymarket's volume over three years was wash trading, peaking near 60 per cent in December 2024, with about 45 per cent of sports volume and 17 per cent of election volume flagged [16]. And the November 2026 volume figures are driven by sports, with multi-leg "combo" contracts inflating headline notional volume [6].

### 3.4 The gap

The independent studies agree on direction: prices are informative, compressed towards 0.5, and made by a skilled minority. They disagree, or appear to, on magnitudes, and the disagreement tracks how each counts its evidence: per market, per event, or per dollar. No study has asked, as a general question, what the effective sample size of prediction-market evidence is, given that markets cluster into events and dollars concentrate in a few. That is the gap this paper fills, along with a first-principles treatment of what a price is.

## 4. Investigation

### 4.1 Method

All calculations are in `code/14-prediction-markets/predict.py`, with output in `output.txt`. The script uses numpy with fixed seeds. It has five parts: what a price is (§4.2), counting the evidence (§4.3), the aggregation puzzle reproduced (§4.4), statistical power (§4.5), and the arithmetic of insiders and market makers (§4.6). The proxy this work runs behind blocks blockchain indexers and market APIs, so the investigation uses simulation calibrated, where stated, to the published figures in §3 rather than raw trades.

### 4.2 What a price is

The script draws 100,000 traders' beliefs and clears a market under two rules: Manski's (risk-neutral, each bets an equal budget on the side they favour) and log utility, where the price is the wealth-weighted mean belief.

| Beliefs | Mean | Median | Risk-neutral price | Log-utility price |
|---|---|---|---|---|
| Symmetric, Beta(8,8) | 0.501 | 0.501 | 0.501 | 0.501 |
| Skewed, Beta(2,8) | 0.200 | 0.179 | 0.265 | 0.200 |
| Skewed, Beta(1.2,6) | 0.166 | 0.135 | 0.241 | 0.166 |
| Bimodal, half Beta(2,20), half Beta(20,2) | 0.500 | 0.504 | 0.500 | 0.500 |
| Beta(2,8), wealth rising with belief | 0.200 | — | 0.330 | 0.274 |

*Table 1. Equilibrium price under two trading rules (output §1).*

**Proposition 1 (Manski 2006, restated).** *With equal budgets and risk-neutral traders who bet all-or-nothing, market clearing requires P(q > p)·(1 − p) = P(q < p)·p, so p = P(q > p): the price is the point where the share of traders more optimistic than the price equals the price [10]. For the right-skewed Beta distributions of Table 1, p exceeds the mean belief; this is not true of every right-skewed distribution.*

The proof is one line. Each optimist buys 1/p contracts per dollar and each pessimist 1/(1 − p); setting the two sides equal gives the condition. For beliefs averaging 0.20 but skewed, the price is 0.265, so the market overstates the crowd's average belief by about a third. For symmetric beliefs the rules agree. When wealth and optimism go together, both rules move away from the mean belief.

The proposition gives a mechanism for the favourite-longshot bias that needs neither misperception nor risk-love, one that Ali [23] and Wolfers and Zitzewitz [11] identified before: when beliefs about a longshot are bounded below at zero and skewed up, as in these examples, risk-neutral budget-constrained trading can put the price above the mean belief. Turning that into compression relative to *outcomes* needs one more assumption, that the mean belief equals the true probability. The point here is that "the price is the probability" is a modelling assumption, and that compression towards 0.5 is consistent with one of the standard models, as it is with misperception.

### 4.3 Counting the evidence

A calibration study counts outcomes. Its precision depends on how many independent outcomes it has, and two features of prediction markets cut that number.

**Clustering.** Markets belong to events. The Yale study's 210,322 markets sit in 98,906 events, 2.13 markets per event [15]. Markets within an event are not independent: in a multi-outcome event exactly one market resolves yes, and in a sports slate or an election night many events share a common shock. The standard correction is the design effect, 1 + (m − 1)ρ for m markets per cluster and within-cluster correlation ρ. At 2.13 markets per event and ρ = 0.3 the design effect is 1.34 and 210,322 markets carry the information of about 157,000 independent ones; at 20 markets per event it is 6.7, leaving about 31,000 (output §2).

**Concentration.** A dollar-weighted statistic, such as the pooled return Cardozo and Rivero-Wildemauwe report, weights each event by its share of spending. Its effective number of independent events is 1/HHI, where HHI is the sum of squared spending shares. If spending per event is lognormal with dispersion σ = 2.0, which puts about 37 per cent of all dollars in the top 1 per cent of events, then 98,906 events have the statistical weight of about 2,300 (median of 50 draws; 1,300–3,200); at σ = 2.5, with over half the dollars in the top 1 per cent, about 500 (170–910) (output §2). The quantity 1/HHI is Kish's effective sample size for weighted data [25].

**Proposition 2 (derived).** *The effective sample of a calibration or return statistic is not the number of markets or trades. For equal weighting of markets it is the number of markets divided by the design effect; for dollar weighting it is the reciprocal of the dollar HHI across independent events. Under plausible spending concentration, a dollar-weighted statistic over 100,000 events can carry the weight of a few hundred to a few thousand.*

The first anthology's paper *The Census of Errors* reached the same principle by a different road: a mechanism that pays witnesses must count independence classes of error rather than copies, because a copy adds no information. Here, markets within an event and dollars piled into one event are copies in that sense. (Within an event of mutually exclusive outcomes the correlation between markets is negative, so the design effect there can fall below 1; the concentration effect does not depend on its sign.)

### 4.4 The aggregation puzzle, reproduced

Cardozo and Rivero-Wildemauwe's pooled longshot interval is thirteen times wider than their equal-weighted one. The script tests whether concentration alone can produce that. It simulates 20,000 events, each with a Poisson number of longshot markets (mean 2.13) priced between 1 and 10 cents. Every contract is overpriced so that its true expected return is −6.3 per cent, the published equal-weighted estimate. The markets within an event are mutually exclusive outcomes of it: one draw per event decides which, if any, wins. Spending per event is lognormal, with σ chosen so that the pooled interval's width matches the published one.

| Seed | Equal per market | Equal per event | Pooled dollars |
|---|---|---|---|
| 1 | −6.0% | −4.8% | −19.4% |
| 2 | −9.0% | −10.6% | −16.2% |
| 3 | −9.3% | −10.1% | −22.6% |
| 4 | −1.7% | −0.4% | +13.8% |
| 5 | −8.4% | −9.0% | −22.8% |
| 6 | −4.2% | −4.6% | −15.8% |
| 7 | −5.9% | −5.8% | −12.6% |
| 8 | −8.3% | −8.8% | −23.1% |
| s.d. across 40 seeds | 2.6 pts | 3.2 pts | 14.0 pts |

*Table 2. Estimated longshot return under three weightings, spending σ = 2.0; true value −6.3% for every contract (output §3). At σ = 1.5 the pooled s.d. is 7.1 points; at σ = 2.5, 27.3.*

The equal-weighted estimates centre on the truth. The pooled-dollar estimate has a standard deviation more than five times larger; its implied 95 per cent interval is 54.9 points wide against the published 55.3 [14]; it is positive in a quarter of the runs, and below the published −19.35 per cent in about a fifth, although every contract in the simulation is overpriced by the same amount. (The simulated equal-weighted interval, about 10 points, is wider than the published 4.2 because the simulation has fewer purchases.) The simulation does not reproduce the authors' equal-per-parent reversal to +4.09 per cent, which in this model would need longshots in many-child events to be priced differently from those in small events, as the authors' own explanation suggests [14]. What it shows is that the pooled interval's width needs no special explanation: dollar concentration of a plausible degree produces it.

Why does concentration matter so much more than clustering? Because the two act on different weights. Clustering reduces the effective sample by a factor of the design effect, which is modest when events have few markets. Concentration reduces it to 1/HHI, which depends on the whole distribution of spending, and spending on prediction markets is extremely uneven: a presidential election or a championship final can draw more money than thousands of small markets combined. A pooled statistic is, in effect, a weighted average of a few large events' outcomes, and a few outcomes are noisy whatever the number of trades behind them. The Polymarket pooled confidence interval is 55 percentage points wide and the equal-weighted one about 4 points [14]: the ratio of their widths, about thirteen, implies that the pooled statistic has roughly one-hundred-and-seventieth of the effective sample of the equal-weighted one.

The lesson for readers of the evidence is direct. Dollar-weighted returns answer the question "how did the money do?", which is a question about a few large events. Calibration, which is a question about the mechanism, should be measured per independent event, with clustered errors, as Walker's thesis did [13].

### 4.5 How much evidence is enough

How many independent events does it take to detect the miscalibration the literature reports? The script draws prices from a U-shaped distribution (most markets near 0 or 1, as on real platforms), generates outcomes from a true recalibration slope, fits the slope by logistic regression, and counts how often it rejects b = 1 at the 5 per cent level, over 200 runs (output §4).

| True slope | 500 events | 2,000 | 8,000 | 32,000 |
|---|---|---|---|---|
| 1.112 (Walker's estimate) | 16% | 69% | 100% | 100% |
| 1.05 | 7% | 16% | 55% | 99.5% |

*Table 3. Power to detect miscalibration, by number of independent events. Scaling the standard errors, 80 per cent power needs about 3,200 events at a slope of 1.112 and about 14,000 at 1.05 (output §4).*

**Proposition 3 (modelled).** *Detecting a recalibration slope of 1.11 with 80 per cent power needs about 3,200 independent events; a slope of 1.05 needs about 14,000. The 188,509 markets in Walker's study, or the 2.3 million in Kalshi's, are ample if the design effect is small and marginal if it is large and the effect is weak.*

The headline studies are therefore large enough to detect the bias they report, but a category-level or horizon-level breakdown can easily fall below the threshold. Walker's own finding that two horizon bands lost significance under clustering is consistent with that [13].

### 4.6 Insiders and market makers

The CFTC's complaint of April 2026 alleges that a serving US Army soldier, using classified knowledge of the operation to capture Nicolás Maduro, bought over 436,000 shares in a Polymarket contract on Maduro's removal between December 2025 and January 2026 and made more than $404,000 [17]; a parallel criminal case survived a motion to dismiss on 26 October 2026, and the CFTC's civil case was stayed in August [26]. The allegations are unproven. The arithmetic is still instructive. If the whole profit came from that contract, $404,000 on 436,000 shares that each paid $1 implies an average cost of about 7.3 cents a share and a stake of about $32,000, a profit of about 12.6 times the stake (output §5); law-firm summaries of the complaint put the total wagered across several Maduro markets at about $34,000 [27].

**Proposition 4 (derived).** *An insider who knows an outcome and buys k shares at average price p̄ gains k(1 − p̄), and that gain is exactly the loss of the counterparties who sold. In an order-book market those are other traders. In an LMSR market the automated market maker is the counterparty; its sponsor's total loss from the opening prices is bounded by b·ln N for N outcomes, and any gain beyond that comes from the traders who moved the price away from the opening level.*

In an LMSR market with a $100,000 subsidy on a binary question (b ≈ 144,000), an insider who moves the price from 7 cents to 99 cents pays about $654,000 for about 1.04 million shares and, when the outcome is revealed, profits by about $382,000 (output §5). The sponsor's share of that loss is capped at its $100,000 subsidy; the rest falls on the traders who had pushed the price down to 7 cents. This is the classic case for prediction markets, stated from the other side: the market pays for information, and it pays most to whoever knows first. Whether that is desirable depends on how the information was obtained. The Yale study found insider trading "sporadic and small" in aggregate [15]; the Maduro case shows its size in a single market.

### 4.7 What the volume measures

The headline figure for prediction markets is volume: $147.7 billion in November 2026 [6]. The analysis above suggests three reasons to discount it as a measure of the information the markets produce.

First, much of it is not trading between independent parties. The Columbia estimate that about a quarter of Polymarket's historical volume was wash trading, and nearly half of its sports volume [16], means a large share of recorded volume carried no change of view at all. Wash trading on a platform with token incentives or volume-based rewards is a familiar pattern from decentralised exchanges, and it inflates exactly the statistic that platforms advertise.

Second, much of it is notional. Multi-leg combo contracts, which pay only if several outcomes all occur, are recorded at their notional value [6]. A combo of five sports outcomes adds to volume roughly five times what its stake would suggest, and the information it carries about any one outcome is small.

Third, most of it is on events whose outcome is revealed within hours and which nobody needs forecast. The value of a forecast lies in decisions taken before the outcome is known: whether to hedge, invest, prepare or vote. A price on a basketball game an hour before tip-off informs almost no decision outside the bet itself. The share of volume that carries forecasts people use, on elections, policy, macroeconomic releases and corporate events, is not published, but the reports of November 2026 identify sports as the largest recurring driver [6], and Kalshi, with 82 per cent of the total, is the platform on which most of that sports volume trades.

None of this makes the markets less accurate where they are used for forecasting; §3.2's evidence stands. It makes the volume figures a measure of the betting industry the markets have become, not of the information they supply.

### 4.8 Findings

1. A price is a probability only under assumptions; with risk-neutral, budget-constrained traders it is a quantile of beliefs, above the mean for the skewed belief distributions tried (Manski's result; modelled examples).
2. Independent studies find prices informative and compressed towards 0.5 (slope about 1.11 on Polymarket; a strong longshot bias on Kalshi) (reported).
3. The effective sample of a dollar-weighted statistic is 1/HHI across events; 99,000 events can count as a few hundred to a few thousand (derived; modelled).
4. Dollar concentration alone, at σ = 2.0, reproduces the width of Polymarket's pooled longshot interval, with sign flips in a quarter of runs (modelled).
5. Detecting a slope of 1.11 with 80 per cent power needs about 3,200 independent events; 1.05 needs about 14,000 (modelled).
6. An insider's profit is the counterparty's loss; the alleged Maduro trade bought at about 7 cents if all its profit came from one contract (derived from reported figures).

## 5. The four lenses

### 5.1 Technical

On-chain settlement gives Polymarket two things a regulated exchange does not: a public record, which made the research in §3 possible, and a dependency on an oracle to resolve outcomes. Paper 13 showed that UMA's token-holder vote resolved a $7 million Polymarket market before the underlying event had happened. Kalshi resolves outcomes itself, under CFTC rules. The technical trade-off is transparency of trading against centralisation of truth: the chain records every trade but cannot know what happened in the world.

Transparency has a second edge. The public record that let Columbia find wash trading [16], Yale identify skilled traders [15] and the CFTC trace an alleged insider [17] also exposes every trader's positions to anyone who can link an address to a person (paper 24). A regulated exchange keeps that record private and shares it with the regulator. On-chain markets give researchers and enforcement better evidence and give traders less privacy; the 2026 cases show both effects at once. A further technical point concerns liquidity. Order books, which both large platforms use, need someone to post the other side; in thin longshot markets that someone is often a single market maker, and Cardozo and Rivero-Wildemauwe found that longshot returns differ between posted and accepted orders [14]. An automated market maker such as the LMSR always quotes, at a cost to its sponsor bounded by b·ln n, which makes it better suited to the many small markets where order books are empty.

### 5.2 Economic

The classic economic argument for prediction markets is that they pay for information that would otherwise not be revealed. A trader who knows something has an incentive to trade on it, and the trade moves the price. The argument has a sharp corollary that the 2026 evidence confirms: the payment for information is a transfer from those without it. Prediction markets are zero-sum before fees. Every dollar a skilled trader wins, someone loses, and the Yale study's split (under 3.5 per cent of accounts capturing over 30 per cent of gains [15]) means the information in the price is bought from the many by the few. That is not a defect: it is the price of information, paid by those who trade for entertainment. Its consequence is that the markets' accuracy depends on there being enough of those traders, which is why sports, the largest entertainment category, now dominates the volume [6]. Wash trading inflates volume without adding information [16], and combo contracts inflate notional volume [6]; volume is a poor measure of information.

### 5.3 Institutional

Prediction markets sit between three institutions with different views of what they are. Financial regulation sees a derivative that transfers risk and discovers prices. Gaming regulation sees a wager that must be licensed, taxed and protected against problem gambling. Election and national-security law sees a channel through which public events can be manipulated or secrets monetised. Each view is correct about part of the volume.

The institutional status of the markets is unsettled. The Third Circuit held 2–1 in April 2026 that Kalshi's sports contracts are likely swaps within the CFTC's exclusive jurisdiction, shielding them from New Jersey's gambling law [18]; the Ninth Circuit held in August 2026 that they are likely not swaps, so Nevada may apply its gaming law [19], and the Sixth (September) and Fourth (November, 2–1) Circuits also sided with the states [28]. Three petitions, New Jersey's (No. 26-299) and two from the Ninth Circuit cases (Nos. 26-338 and 26-344), were pending before the Supreme Court in early December [29]. On 4 December 2026 the CFTC adopted a final rule, amending Regulation 40.11 and adding Appendix F to Part 40, that sets out how it will decide whether event contracts involving terrorism, assassination, war, gaming or unlawful activity are contrary to the public interest; it takes effect 60 days after publication [20]. The CFTC brought its first insider-trading case on a prediction market in April 2026 [17][26]. The markets are thus simultaneously regulated as derivatives, contested as gambling, and policed for the first time for the misuse of non-public information. Which of these frames wins will decide which contracts can be listed.

### 5.4 Human and ecological

The human question is who loses. On Polymarket, all five experience quintiles lost money on longshots [14], and the losses are paid to a skilled few [15]. Prediction markets on sports are, for most participants, betting by another name, without the consumer protections that state gaming regulation requires; that is part of what the court cases are about. On the other side, markets that forecast well are a public good: their prices are now cited by news organisations. That creates its own risk. A price that is widely reported becomes a target: a trader who wants to shape a story can move a thin market cheaply, and Proposition 4's arithmetic runs in reverse, since the cost of pushing a price is set by the liquidity on the other side. The forecasting value and the manipulation risk both grow with public attention, and the platforms' incentives favour the attention. Ecologically, the markets' footprint is negligible: Polygon is a proof-of-stake chain (paper 25).

## 6. Synthesis

It is worth separating the mechanism from the industry. The mechanism, a contract whose price summarises dispersed beliefs about a future event, works. Its prices are informative, they improve as information arrives, and they are made by traders who demonstrably know more than chance. Its known biases are modest, consistent across platforms, and predicted by theory. The industry built on the mechanism is something else: a betting market of unprecedented size, mostly on sports, with inflated volumes, concentrated profits, and a contested legal status. The two share infrastructure and evidence, and their confusion runs both ways. Advocates cite the mechanism's accuracy to defend the industry's volume; critics cite the industry's problems to dismiss the mechanism.

Prediction markets do what their advocates claimed: prices aggregate information, track outcomes closely, and improve as events approach. The evidence for this is now enormous. But three qualifications follow from first principles and from counting the evidence properly.

The first is that a price is a summary of beliefs under a trading rule, not the crowd's probability. The compression towards 0.5 that the independent studies find is consistent with the simplest such rule for skewed beliefs (Proposition 1), and also with misperception.

The second is that the evidence must be counted in independent events, not markets or dollars. Dollar-weighted statistics can carry the information of a few hundred events, and can change sign for no reason other than where the money went (Propositions 2–3; Table 2).

The third is that the market has changed. The 2026 volume is mostly sports and partly fake, the price is made by a few percent of traders, and the first insider case shows the market paying for classified information. The prediction market that forecasts elections well is a small part of a large betting industry, and its regulation will be decided by courts arguing about the large part.

## 7. The strongest case against

**"Proposition 1 is a toy."** Real traders do not bet all-or-nothing, and many are market makers with balanced books. Correct: the proposition is one end of a bracket whose other end, log utility, gives the wealth-weighted mean [11]. The real market lies between, and compression alone cannot say where, since misperception under log utility also produces it.

**"The simulation assumes the aggregation puzzle."** The simulation chooses lognormal spending, mutually exclusive children within events, and a spending dispersion tuned to match the published interval. Less concentrated spending narrows the pooled interval (σ = 1.5 halves it). But the qualitative result, that dollar concentration shrinks the effective sample, follows from the HHI formula and needs no simulation.

**"Kalshi's evidence shows no bias."** Kalshi's summary reports close tracking of the diagonal [12]. It is an operator's study of its own markets, it does not publish a recalibration slope on its summary page, and its 2.3 million markets include many short-dated contracts priced near 0 or 1, where calibration is easiest. A slope comparable to Walker's would require the same method, and the independent study of Kalshi [24] finds a strong longshot bias.

**"The effective-sample argument proves too much."** If dollar-weighted statistics are so noisy, perhaps all market statistics are. They are not: equal-weighted calibration across several thousand independent events is precise enough to detect the reported bias, as Table 3 shows. The argument is specific to statistics that weight by money, and to breakdowns into small categories.

**"Wash trading does not affect prices."** A wash trade between one's own accounts moves no money, but it can set a last-traded price. The Columbia study does not measure price effects [16]. The point here is about volume as a measure of information, not about calibration.

## 8. What would change the conclusion

- A large study reporting calibration per independent event, with clustered errors, and finding a slope indistinguishable from 1 would weaken §4.2's reading.
- Evidence that spending across events is far less concentrated than §4.3 assumes would raise the effective sample of dollar-weighted statistics.
- A Supreme Court ruling on the pending petitions [29] that sports contracts are swaps would settle the institutional frame for the large part of the volume; a ruling that they are bets would push it back to state gaming law.
- A run of insider cases would show that the markets' information comes partly from leaks, which would change the public-interest case for them.

## 9. What is declined

This paper does not analyse raw trades: the proxy blocks indexers and market APIs, so all evidence is from published studies, and the investigation is simulation calibrated to them. It does not evaluate combinatorial markets, futarchy, or decision markets, or rank platforms. It does not evaluate the legal merits of the court cases. Oracle failures are treated in paper 13.

## Related papers in this series

Paper 13 (*The Problem of Outside Truth*) catalogues oracle failures, including Polymarket's. Paper 10 (*The Order of Things*) covers ordering and front-running on chains. Paper 21 (*Ruling a Protocol*) covers token voting, the mechanism behind UMA's resolutions. Paper 22 (*Code, Law and Jurisdiction*) covers how law reaches on-chain activity. Paper 23 (*Funding What Nobody Owns*) discusses prediction markets as a funding tool.

## Appendix A. Computation

`code/14-prediction-markets/predict.py`:

1. Equilibrium price for 100,000 beliefs under equal-budget risk-neutral trading (bisection on market clearing) and log utility (wealth-weighted mean).
2. Design effects for markets per event and within-event correlation; 1/HHI for lognormal spending across 98,906 events, 50 draws per σ, with its population value n·exp(−σ²).
3. Aggregation simulation: 20,000 events; children ~ 1 + Poisson(1.13); prices U(0.01, 0.10); true probability p(1 − 0.063); children mutually exclusive (one uniform per event, at most one winner); spending lognormal(0, σ) with σ ∈ {1.5, 2.0, 2.5}; 40 seeds.
4. Power: prices Beta(0.6, 0.6) clipped to [0.01, 0.99]; outcomes from logit⁻¹(b·logit p); logistic regression by Newton's method; 200 runs per cell; n for 80 per cent power from the standard errors.
5. Insider arithmetic; LMSR b = B/ln N, the cost b·ln((1 − p₀)/(1 − p₁)) of moving a binary price and the shares b·(logit p₁ − logit p₀) it buys.

## Claim status summary

| Claim | Status |
|---|---|
| Price is a quantile under risk-neutral equal budgets (Prop. 1) | established (Manski 2006) |
| 0.265 price for mean belief 0.200 | modelled |
| Kalshi Brier ~0.02 at close; Walker slope 1.112 | reported |
| Effective sample = markets / design effect, or 1/HHI (Prop. 2) | derived |
| ~2,300 (σ = 2.0) or ~500 (σ = 2.5) effective events | modelled |
| Concentration at σ = 2.0 reproduces the pooled-dollar interval width and sign flips | modelled |
| Power thresholds (Prop. 3) | modelled |
| Insider bought at ~7.3¢ (if all profit from one contract) | derived from reported figures |
| November 2026 volume $147.7bn; Kalshi $121.3bn; Polymarket $21.4bn | reported |
| Wash trading ~25% of Polymarket volume | reported (estimate, not peer-reviewed) |
| Circuit split on sports contracts; three Supreme Court petitions pending | reported |
| A small part of the volume is forecasting in the classic sense | judgement |

## References

[1] Hayek, F. A. (1945). The use of knowledge in society. *American Economic Review* 35(4), 519–530.

[2] Wolfers, J. and Zitzewitz, E. (2004). Prediction markets. *Journal of Economic Perspectives* 18(2), 107–126.

[3] Arrow, K. J. et al. (2008). The promise of prediction markets. *Science* 320(5878), 877–878.

[4] Axios (2025). Polymarket to return to U.S. after acquisition, 21 July 2025. https://axios.com/2025/07/21/prediction-market-polymarket-us

[5] Covers (2026). Polymarket removes waitlist, launches for US iOS users, 12 May 2026. https://covers.com/industry/polymarket-removes-waitlist-launches-for-american-ios-users-may-12-2026

[6] Coin Alert News (2026). Prediction markets hit third straight monthly volume record at $147.7B (Artemis data), 1 December 2026. https://coinalertnews.com/news/2026/12/01/prediction-markets-november-volume-record

[7] Hanson, R. (2003). Combinatorial information market design. *Information Systems Frontiers* 5(1), 107–119.

[8] Hanson, R. (2007). Logarithmic market scoring rules for modular combinatorial information aggregation. *Journal of Prediction Markets* 1(1), 3–15.

[9] Snowberg, E. and Wolfers, J. (2010). Explaining the favorite–long shot bias: is it risk-love or misperceptions? *Journal of Political Economy* 118(4), 723–746.

[10] Manski, C. F. (2006). Interpreting the predictions of prediction markets. *Economics Letters* 91(3), 425–429.

[11] Wolfers, J. and Zitzewitz, E. (2006). Interpreting prediction market prices as probabilities. NBER Working Paper 12200; Federal Reserve Bank of San Francisco Working Paper 2006-11.

[12] Kalshi Research (2026). Calibration and accuracy of Kalshi markets (2,324,833 resolved markets; published August 2026, updated October 2026). https://kalshi.com/research/publications/calibration

[13] Walker, A. (2026). *The Price is (Almost) Right: A Calibration Analysis of Polymarket Pricing Data.* Senior thesis, Princeton University, 9 April 2026. https://theses-dissertations.princeton.edu/entities/publication/d5708372-5ea3-4252-b669-7f9cee07387c

[14] Cardozo, M. and Rivero-Wildemauwe, J. I. (2026). The favorite–longshot bias in prediction markets: evidence from Polymarket. arXiv:2609.12878. https://arxiv.org/pdf/2609.12878

[15] Gómez-Cram, R., Guo, Y., Jensen, T. I. and Kung, H. (2026). Prediction market accuracy: crowd wisdom or informed minority? Working paper; summarised in Yale Insights, 10 June 2026. https://insights.som.yale.edu/insights/wisdom-of-the-few-prediction-markets-are-driven-by-small-number-of-skilled-traders

[16] Kanoria, Y., Ma, H., Sethi, R. and Sirolly, A. (2025). Study of wash trading on Polymarket (SSRN); reported by Bloomberg via Fortune, 7 November 2025. https://fortune.com/2025/11/07/polymarket-wash-trading-inflated-prediction-markets-columbia-research/

[17] Investment Executive (2026). CFTC alleges insider trading on prediction market (CFTC v. Van Dyke, S.D.N.Y.), 24 April 2026. https://www.investmentexecutive.com/from-the-regulators/cftc-alleges-insider-trading-on-prediction-market/

[18] Holland & Knight (2026). Federal appeals court rules CFTC has jurisdiction over sports event contracts (KalshiEX LLC v. Flaherty, 3d Cir., 6 April 2026), 7 April 2026. https://www.hklaw.com/en/insights/publications/2026/04/federal-appeals-court-cftc-jurisdiction-over-sports-event-contracts

[19] Proskauer (2026). Hedge or bet? Ninth Circuit says states have jurisdiction over a fast-growing segment of the sports betting market (KalshiEX, LLC v. Assad, 9th Cir., 28 August 2026), 2 September 2026. https://www.proskauer.com/alert/hedge-or-bet-ninth-circuit-says-states-have-jurisdiction-over-a-fast-growing-segment-of-the-sports-betting-market

[20] Commodity Futures Trading Commission (2026). Press release 9334-26: CFTC approves final rule on event contracts, 4 December 2026. https://www.cftc.gov/pressroom/pressreleases/9334-26

[21] Berg, J., Nelson, F. and Rietz, T. (2008). Prediction market accuracy in the long run. *International Journal of Forecasting* 24(2), 285–300.

[22] Hanson, R. (2013). Shall we vote on values, but bet on beliefs? *Journal of Political Philosophy* 21(2), 151–178.

[23] Ali, M. M. (1977). Probability and utility estimates for racetrack bettors. *Journal of Political Economy* 85(4), 803–815.

[24] Bürgi, C., Deng, W. and Whelan, K. (2025). Makers and takers: the economics of the Kalshi prediction market. UCD Centre for Economic Research Working Paper WP2025/19. https://www.ucd.ie/economics/t4media/WP2025_19.pdf

[25] Kish, L. (1965). *Survey Sampling.* New York: Wiley.

[26] Holland & Knight (2026). Court allows first prediction market insider trading prosecution, November 2026. https://www.hklaw.com/en/insights/publications/2026/11/court-allows-first-prediction-market-insider-trading-prosecution ; Cointelegraph, on the stay of the CFTC civil case. https://cointelegraph.com/news/cftc-us-solider-insider-trading-polymarket-nicolas-maduro

[27] Skadden (2026). SDNY and CFTC announce parallel enforcement actions, April 2026. https://www.skadden.com/insights/publications/2026/04/sdny-cftc-announce-parallel-enforcement-actions

[28] Recording Law (2026). The Kalshi circuit split: bet or swap? https://www.recordinglaw.com/data-stories/kalshi-circuit-split-bet-or-swap/

[29] Prediction Market Laws. Supreme Court docket tracker (Nos. 26-299, 26-338, 26-344). https://predictionmarketlaws.com/supreme-court

---

*Markets That Predict, v0.2 draft, 9 December 2026. v0.2 applies the cold read and reference audit: the aggregation simulation recalibrated to the published equal-weighted return (−6.3%) with mutually exclusive outcomes within events, and its spending dispersion tuned to the published pooled interval; effective-sample figures reported as medians over draws; power thresholds stated at 80 per cent; Proposition 1 credited to Manski, with Ali and Wolfers–Zitzewitz, and its skewness claim restricted; insider and LMSR arithmetic corrected; the US legal status updated to three pending Supreme Court petitions and the CFTC's 4 December rule; an independent Kalshi study added. Corrections will be made in place and logged in the series errata.*
