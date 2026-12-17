---
title: "Ruling a Protocol"
subtitle: "How token governance concentrates, why a vote is cheap to buy when nothing is at stake after it, and what the commons literature says a ruling body needs"
series: "The Second Anthology"
part: "V. Governance, institutions and people"
number: 21
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (a capture-cost condition for token votes applied to a documented case, a measurement note on concentration statistics, and a Sybil analysis of quadratic voting), with a synthesis of six published governance studies"
---

# Ruling a Protocol

*How token governance concentrates, why a vote is cheap to buy when nothing is at stake after it, and what the commons literature says a ruling body needs*

The Second Anthology · Paper 21 · v0.2 draft · 8 December 2026

---

## Abstract

Many blockchain applications are governed by votes weighted by a token: whoever holds more of the token has more say over the protocol's parameters, upgrades and treasury. This paper asks how concentrated that power is, what it costs to capture, and what a governing body needs to last. It draws together six published studies, from ETH Zurich's analyses of Compound, Uniswap and ENS in 2022 to a European Central Bank working paper and a 54-DAO study in 2026, and adds four results. First, the studies agree that power is highly concentrated by every robust measure: in 17 of 21 DAOs studied in 2023 fewer than ten participants held a majority, and across 54 DAOs in October 2026 the median Nakamoto coefficient, the number of delegates needed for a majority, was 2, with the largest delegate's votes alone enough, arithmetically, to meet quorum in 24 of 38. The Gini coefficient that many studies report is a poor guide, since adding wallets with negligible balances drives it towards 1 without changing who decides (Proposition 1). Second, a token vote differs from a stake in one decisive way: nothing is slashed after it. An attacker who buys votes and resells them loses only the round-trip price impact on what it buys and the fall the attack causes on what it holds, so for an attacker starting with no tokens a raid on a treasury X pays whenever X exceeds the value of the opposing votes times that loss rate (Proposition 2). At the median turnout of 4.3 per cent of supply, assuming a 20 per cent combined loss and that all turnout opposes, a treasury worth more than about 1 per cent of the token's market value is, in this static sense, worth raiding. Compound's Proposal 289 in July 2024, which moved $24 million of tokens into a vehicle controlled by its proposers over an opposition whose votes were worth about $30 million, illustrates the economics, though its proposers held rather than bought their votes, so it does not test them. Third, what actually defends token governance is mobilisation, delay and the social layer: turnout on Proposal 289 was 13.2 per cent of supply against a 7.7 per cent average, and the proposal was withdrawn days after it passed under a negotiated settlement (Proposition 3). Fourth, quadratic voting, the best-known remedy for concentration, compresses power sharply when identities are real, raising the Nakamoto coefficient in a simulated population from 6 to 137, but if extra identities can be bought at a cost c it becomes linear again for every holder much larger than c (Proposition 4). Token governance works as a forum for proposals and a signal of support; as a security mechanism it is weak, and Ostrom's design principles for long-lived commons identify what it lacks: graduated sanctions and a means of resolving conflict short of exit.

## Plain-language summary

Many crypto projects let the holders of a token vote on how the project is run: what fees to charge, what code to install, how to spend shared funds. One token is one vote, so those with more tokens have more say. Researchers have measured how this works in practice, and they agree that power sits with very few people. In a 2026 study of 54 such organisations, the typical one could be controlled by just two voters acting together, and in most of them the single largest voter could meet the minimum turnout on their own.

This paper adds a simple point about cost. In a staking system, someone who cheats loses their deposit. In token voting, nothing happens to your tokens after you vote: you can buy them, vote and sell them again. So the real cost of buying a vote is only how much the price moves while you do it. When few people vote, that cost can be far smaller than the funds the vote controls. In 2024 a group pushed through a vote to move about $24 million of one project's funds into a vehicle it controlled, against opposition whose tokens were worth about $30 million. It was stopped not by the vote but by negotiation afterwards. A popular alternative, quadratic voting, gives large holders proportionally less say, but it only works if each person can be counted once; if extra identities can be bought, large holders split themselves up and the advantage disappears.

## 1. The question

Who rules a protocol governed by token votes, what does it cost to take that rule, and what would a governing body need to last?

The question follows from the series' first principles. A ledger's rules can be changed by whoever controls its software (paper 1), and for applications built on a ledger that control is often given to a vote. The vote is then part of the system's security: a protocol whose code is safe but whose governance can be bought is not safe. It is also part of the system's legitimacy, since a vote is meant to express the will of a community. Both roles depend on who actually votes and on what it costs to outvote them.

The paper's answer, in brief: power is concentrated by every measure that tracks who decides; votes are cheap to acquire because they carry no penalty; the defences that work are outside the vote; and the remedies proposed in theory depend on identity, which token systems lack.

## 2. Background

### 2.1 How token governance works

A typical on-chain governance system has a token, a proposal process and an executor. A holder, or a delegate to whom holders have assigned their votes, submits a proposal once it holds a threshold of tokens. Votes are counted at a snapshot of balances taken at a fixed block. A proposal passes if it wins a majority of votes cast and total votes for it meet a quorum, often a few per cent of supply. A timelock then delays execution, typically by two days, after which the executor runs the proposal's code, which can move treasury funds, change parameters or upgrade contracts. Many DAOs also use off-chain polls (on Snapshot) for signalling, with on-chain execution reserved for binding actions.

### 2.2 Delegation

Because most holders do not vote, protocols let them delegate their votes to others without transferring tokens. Delegation was meant to create a class of informed representatives. In practice, as section 3 shows, the largest delegates often represent a single holder, and delegation can hide concentration rather than reduce it [3], [5].

### 2.3 Terms used below

- **Nakamoto coefficient**: the smallest number of voters (or delegates) whose combined votes exceed half of the total.
- **Gini coefficient**: a measure of inequality between 0 (equal) and 1 (one holder has everything).
- **Turnout**: votes cast as a share of total token supply.
- **Quorum**: the minimum number of votes for (or in total) a proposal needs to pass.
- **Treasury raid**: a proposal that transfers treasury assets to parties controlled by its proposers.

### 2.4 Commons

Elinor Ostrom's *Governing the Commons* (1990) studied communities that managed shared resources, such as fisheries, forests and irrigation systems, over long periods without either privatisation or central control [12]. She found eight design principles characteristic of the long-lived ones: clearly defined boundaries; rules suited to local conditions; collective-choice arrangements in which those affected can take part in changing the rules; monitoring; graduated sanctions; accessible conflict-resolution mechanisms; minimal recognition by outside authorities of the right to organise; and, for larger systems, nested enterprises. A review of 91 studies by Cox, Arnold and Villamayor Tomás (2010) found the principles well supported empirically, though to be read as tendencies rather than laws [13]. A DAO treasury is a commons in Ostrom's sense: a shared pool from which each participant could draw more than is sustainable.

### 2.5 Governing less

One answer to the problems of governance is to have less of it. A contract deployed without an upgrade path cannot be changed by anyone, so there is nothing to capture; its rules are as fixed as the ledger's. Several protocols have chosen this deliberately: Liquity's original borrowing protocol, discussed in paper 5, was deployed with no governance over its core parameters, and many automated market makers have immutable core contracts with a narrow set of governed switches, such as whether a protocol fee is charged. The cost of governing less is that mistakes cannot be fixed and conditions cannot be adapted to, so immutable protocols tend to be replaced rather than upgraded, by deploying a new version and asking users to move. The choice between governance and immutability is therefore a choice between two failure modes: capture, and inability to adapt. This paper studies the first; most protocols that hold large treasuries or control upgradeable contracts have accepted it in order to avoid the second. A useful measure of a protocol's governance risk is what a single passed proposal can change, the X of section 4.2, and governing less is the strategy of making X small.

## 3. State of the art

### 3.1 Measured concentration

Six studies give a consistent picture (output §1).

- **Fritsch, Müller and Wattenhofer (2022)** analysed Compound, Uniswap and ENS to March 2022 [1]. The delegate Nakamoto coefficients were 8, 11 and 18; delegate Gini coefficients 0.987, 0.995 and 0.908. Community delegates held about 60 per cent of voting rights in ENS but under 10 per cent in Compound and Uniswap. On average less than 10 per cent of tokens voted, and large and small delegates disagreed on only 6 of 84 Compound proposals.
- **Feichtinger, Fritsch, Vonlanthen and Wattenhofer (2023)** extended this to 21 Ethereum DAOs to January 2023 [2]. In 17 of 21, fewer than ten participants controlled a majority of voting power; half had a delegate Nakamoto coefficient of 3 or less. They also found a share of governance transactions to be pointless (votes from accounts without voting power, redundant delegations, zero-value transfers), though small overall, and that governance transactions cost some DAOs millions of dollars.
- **Sun, Stasinakis and Sermpinis (2022)** studied 638 MakerDAO polls between 2019 and 2021 and found that the largest voter's share of votes in a poll averaged 52.7 per cent (median 48.4) [4].
- **Falk, Pathan, Rigas and Tsoukalas (2024)** studied Aave, Compound, Lido and Uniswap and found that the top three or four holders could decide almost every vote on all four [6]. Turnout averaged 3.2 per cent of supply on Aave and 7.7 per cent on Compound. They estimated the cost of buying enough tokens to swing a vote at hundreds of millions of dollars for most proposals, a figure that values votes at their purchase price; section 4.2 asks what happens when they can be resold.
- **Born, Gati, Lambert, Naeem and Pellicani (ECB Working Paper 3208, 2026)** studied Aave, MakerDAO, Ampleforth and Uniswap with holder snapshots from 2022 and 2023 [5]. The top 100 holders held 82 to 94 per cent of each token and the top five 36 to 59 per cent. Protocol-linked addresses held up to 43 per cent (Uniswap) and exchanges, centralised and decentralised, up to 22 per cent (Aave). Top voters were mostly delegates, and many could not be identified. The authors concluded that, on public data, it is unclear who holds decision-making power and who could be held accountable, which matters for regulators looking for "anchor points" [5], [7].
- **Madhwal, Lebedev, Karanyuk and Yanovich (2026)**, with data from 5 October 2026, studied 54 DAOs indexed by Tally, with delegate-level data for 52 [3]. The median largest delegate controlled 41.6 per cent of delegated voting power and the ten largest a median 97.8 per cent; the median Nakamoto coefficient was 2. In 24 of 38 DAOs where it could be computed, the largest delegate's votes alone would meet quorum, which the authors stress is arithmetic sufficiency, not evidence that one delegate passes proposals alone. Median turnout was 4.3 per cent of supply. Concentration showed no robust association with the token's market scale or returns.

The samples differ, so the numbers cannot be read as a trend: the 2022 study covered three large DAOs, the 2026 one a broad sample including small ones. What they share is the conclusion that a handful of voters decide.

### 3.2 Attacks

Two incidents bracket the threat. On 17 April 2022 an attacker borrowed over $1 billion in flash loans, a loan repaid within the same transaction, to gain at least two thirds of Beanstalk's voting power and passed a malicious proposal through an emergency function in one transaction, draining about $181 million of the protocol's assets and leaving with about $77 million of non-Bean assets [9]. The attack worked because deposits made in the same transaction counted as voting power at once, and because the emergency path let a supermajority execute without delay [9]; a snapshot of balances taken before the proposal would have closed the first gap.

In July 2024 a group led by a large holder known as Humpy, calling itself the Golden Boys, passed Compound's Proposal 289, which moved 499,000 COMP, about $24 million and 5 per cent of the treasury, into a yield vehicle controlled by the group's multisig. The vote was 682,191 for and 633,636 against [8]. Community members called it a governance attack; COMP fell nearly 7 per cent in the following day. Within two days, Compound's team announced that the proposal would be withdrawn, and offered instead a staking product that would pay 30 per cent of newly generated reserves to staked COMP holders, which Humpy and other delegates endorsed [10].

### 3.3 Proposed remedies

Buterin's 2021 post "Moving beyond coin voting governance" set out the structural problem: a governance token is "a bundle of two rights merged into one asset", economic interest and voting power, and the two are easy to separate by borrowing, so that an attacker can hold votes without exposure and a lender can hold exposure without votes [11]. He proposed limiting what governance controls, adding delays, moving to account-based mechanisms such as proof of personhood, and making voters individually accountable for the outcomes of their votes. Lalley and Weyl (2018) proposed quadratic voting, in which casting v votes costs v² credits, so that votes grow with the square root of what one spends; they showed it is efficient when voters' willingness to pay reflects how much they care about the outcome [14]. Messias and Ide (2025) argue that ranking-based delegation interfaces such as Tally's, which surface the most visible delegates, worsen concentration, and propose matching holders to delegates by shared interests instead [15].

### 3.4 Second chambers

Two large systems have added a second body with power to stop the token vote. Lido, the largest liquid staking protocol, enabled "dual governance" by a vote that closed on 30 June 2025 [17]. Holders of stETH, the staked ether that Lido issues, who are affected by its decisions but do not vote with its governance token, can deposit stETH into an escrow contract. If deposits reach 1 per cent of Lido's total staked ether, a pending proposal is delayed, initially by five days and longer as deposits grow; if they reach 10 per cent, the protocol enters a "rage quit" state in which governance is blocked until the escrowed stakers have withdrawn. The DAO can cancel a contested proposal only during the earlier signalling phase. Buterin's comment was that dual governance "isn't perfect, but it solves important problems" [17].

Optimism's governance has two houses: a Token House voting by token weight, and a Citizens' House voting one member, one vote. For its eighth season, from mid-2025, the Citizens' House was split into end users, who must show sustained activity and hold a proof-of-personhood credential, up to 1,000 of them; applications, selected by gas usage; and chains, selected by revenue contributed. Any of the stakeholder groups may veto certain proposals, such as budgets and protocol upgrades, that unfairly disadvantage it, with thresholds that fall as consensus rises and an appeals process [18]. The design made identity a condition of one chamber and used a veto rather than a second majority. It did not last: on 3 June 2026, at the end of Season 9, the Optimism Foundation paused the Citizens' House "for the indefinite future", ended seasons, and dropped separate voting power for chains, applications and users [19].

### 3.5 The gap

The studies measure concentration well, but concentration alone does not say how secure governance is. What is missing is the cost side: what it takes to outvote the voters who actually turn out, what an attacker keeps afterwards, and how that compares to what governance controls. And the remedies need the same test: what quadratic voting does when identities are not real.

## 4. Investigation

The script `code/21-ruling-a-protocol/govern.py` compiles the published figures and implements the models below; its output is in `output.txt` (Appendix A). The environment's proxy blocks Snapshot, Tally and The Graph, so no live governance data is read; the functions take lists of holdings and can be run on an export (section 9).

### 4.1 What to measure

Many studies report Gini coefficients close to 1. The script shows why that tells little (output §2). Take 200 holders with Pareto-distributed balances: the Gini is 0.53 and the Nakamoto coefficient 24. Add 1,000 wallets holding between 0.001 and 0.01 tokens each, a negligible amount: the Gini rises to 0.92. With 100,000 such wallets it reaches 0.999. The Nakamoto coefficient stays at 24 throughout.

**Proposition 1 (measurement).** Adding holders with negligible balances drives the Gini coefficient towards 1 without changing the Nakamoto coefficient or any outcome, provided their total balance is negligible against the majority threshold. Concentration of decision-making should be measured by the Nakamoto coefficient, the largest voter's share, or whether a single voter meets quorum, computed over votes actually cast or delegated.

This is not a criticism of the studies, most of which report Nakamoto coefficients as well. It is a reason to read their Gini figures as describing the token's spread across wallets, including empty and dormant ones, rather than the structure of power.

### 4.2 The price of a majority

A stake is a deposit that is lost if its owner misbehaves (papers 2 and 17). A governance token is not: a voter who supports a harmful proposal keeps the tokens afterwards. That changes the arithmetic of capture.

**Proposition 2 (the cost of a vote that carries no penalty).** Let the opposition cast V_opp votes, the token trade at price P, and the attacker start with H tokens and acquire enough to hold just over V_opp. Let ι be the round-trip price impact (buying and later selling) as a fraction of the value bought, and δ the fall the attack causes once known, borne on every token the attacker holds. The attacker's cost is about (V_opp − H) · P · ι + max(V_opp, H) · P · δ. For an attacker starting with no tokens, a raid that extracts treasury assets worth X is profitable if

X > V_opp · P · (ι + δ).

If the attacker borrows the tokens instead, and the snapshot is taken after the borrow, the cost is the borrowing fee alone.

*Derivation.* The attacker's position after voting and reselling is the extracted X minus the round-trip loss on the tokens. The round trip costs the price impact ι on the tokens bought, plus the fall δ caused by the attack itself, which the attacker bears on every token held when the attack becomes known; since on-chain votes are public, that is all of them. Tokens held beforehand reduce the purchase, and so the impact cost, but not the exposure to δ; an attacker who already holds more than V_opp bears only H · P · δ. With borrowed tokens the attacker has no price exposure, so only the fee remains. ∎

The case of Compound's Proposal 289 illustrates it (output §3). The implied COMP price was $48.10 (the $24 million value of 499,000 COMP). The opposition's 633,636 votes were worth about $30.5 million. A naive reading, that capture would cost more than the amount moved, is wrong: an attacker would not need to spend $30 million, only to hold that much and bear its round-trip loss. If buying and the attack together cost 7 per cent of the tokens' value, about the fall COMP showed that day, the cost would be about $2.1 million against $24 million moved; at 15 per cent, $4.6 million; even at 30 per cent, $9.1 million. Two cautions limit what the case shows. The 499,000 COMP went into a one-year yield vehicle controlled by the group's multisig [8], not to the group outright, so the value it could actually take was below $24 million. And the group held its tokens rather than buying them for the vote, so the case illustrates the economics; it does not test them. The condition holds for any combined loss below about 79 per cent, which is why the case cannot discriminate.

The same condition gives a threshold on the ratio of extractable treasury to market capitalisation. If the opposition typically casts a fraction t of supply, a raid is profitable when X/M > t(ι + δ). At the median turnout of 4.3 per cent and a combined loss of 20 per cent, any extractable treasury above 0.86 per cent of the token's market value qualifies; at 8 per cent turnout and 40 per cent loss, above 3.2 per cent (output §3). Many DAO treasuries hold more than that, though the extractable part is smaller than the headline: a treasury held mostly in the DAO's own token loses value as it is sold, and assets locked in vesting or contracts may not be movable by one proposal.

Two qualifications matter. The condition is static: it assumes the opposition does not respond. And it ignores the attacker's reputation and legal exposure, which section 5.3 takes up. Both point to the same conclusion, that the vote alone is not what protects the treasury.

### 4.3 What actually defends governance

If the vote is cheap to buy, why are treasury raids rare? The answer from the cases is that three defences outside the vote do most of the work.

*Mobilisation.* An attacker holding a share a of supply wins unless defenders cast more than a. With typical turnout t₀, the defence needs to raise turnout by the multiple a/t₀ (output §4). Against an attacker with 5 per cent of supply, a DAO at 4.3 per cent turnout needs 1.2 times its usual participation, all on one side; against 10 per cent, 2.3 times. On Proposal 289 total turnout was 13.2 per cent of supply, against Compound's average of 7.7 per cent, and the opposition alone cast 6.3 per cent: mobilisation worked, and still lost. Salience raises turnout without any threat as well: Uniswap's "UNIfication" proposal of December 2025, which switched on protocol fees and burned 100 million UNI, drew more than 125 million UNI in favour and 742 against [16], about 12.5 per cent of the 1 billion supply at the time of the vote, before the 100 million burn.

*Delay.* A timelock between passing and execution turns an on-chain loss into an off-chain negotiation. Beanstalk's attack used a path with effectively no delay; Compound's proposal, with a timelock, was stopped before execution.

*The social layer.* Compound's resolution was a settlement: the proposal withdrawn, a staking product offered that gave holders a share of reserves, endorsed by the attacker [10]. The defence was not a better vote but a negotiation backed by the threat of reputational and legal cost and by the attacker's own exposure to the token's price.

**Proposition 3 (defence lies outside the vote).** In token governance with low turnout, the vote sets the agenda and records support; protection against capture comes from mobilisation in response to a visible threat, from delays that allow it, and from off-chain bargaining. A system without delay, as Beanstalk showed, has none of these.

### 4.4 Quadratic voting and identities

Quadratic voting is the standard theoretical answer to concentration: casting v votes costs v², so a holder with x credits casts √x votes. Applied to the same simulated population of 500 holders (output §5), linear voting gives a Nakamoto coefficient of 6 and quadratic voting with one identity per holder gives 137.

The result depends entirely on identity. A holder who splits x credits across k identities casts k · √(x/k) = √(kx) votes. With free identities and one credit per identity, this is x: quadratic voting with free identities is linear voting.

**Proposition 4 (quadratic voting with purchasable identities).** If each holder has one identity and extra identities cost c credits, a holder with x credits maximises √(k(x − (k − 1)c)) by choosing about k* = (x + c)/(2c) identities, and casts about x/(2√c) votes when x is much larger than c. For holders much larger than the identity price, voting power is linear in holdings.

*Derivation.* Differentiating k(x − (k − 1)c) in k gives x + c − 2kc = 0, so k* = (x + c)/(2c), and the maximised product is (x + c)²/(4c), whose square root is (x + c)/(2√c), close to x/(2√c) when x ≫ c. ∎

The simulation confirms the collapse: with an identity cost of 10,000 credits the Nakamoto coefficient is 131; at 1,000 it is 84; at 100 it is 11; at 10 it is 7; at 1 or below it is 6, the same as linear voting (output §5). Quadratic voting protects against concentration only to the extent that identities cost more than the largest holders' stakes. That requires proof of personhood or another identity system, which is what Buterin's 2021 post proposed [11] and what token systems by design do not have.

### 4.5 What second chambers change

Dual governance can be read through Propositions 2 and 3. It does not change the cost of buying a token majority. It changes what the defence must do. Under plain token voting, defenders must cast more votes than the attacker holds, a mobilisation multiple of a/t₀ over normal turnout (output §4). Under Lido's design, those affected need only escrow 1 per cent of staked ether to impose a delay and 10 per cent to freeze execution, regardless of how many governance tokens the attacker holds. The threshold to defend is fixed and set in a different asset, one whose holders bear the cost of a bad decision directly. In Ostrom's terms, it gives those who use the resource, not only those who hold the token, a role in collective choice, and it builds in a graduated response: a small objection delays, a large one halts.

Its limits follow from the same reading. Escrowing stETH is not free: holders forgo liquidity while it is locked, and a rage quit means exiting the protocol, which is the outcome that dual governance exists to make credible, not one any holder wants. And the design protects stakers against governance; it does not protect the governance token's holders against each other, so a treasury raid that harms token holders but not stakers is not what it is built to stop.

Optimism's Citizens' House answered Proposition 4 directly. One member, one vote works only with identity, and Optimism tied end-user citizenship to proof of personhood and capped it at 1,000, while admitting applications and chains as members by activity and revenue rather than by person [18]. Its veto, like Lido's escrow, was a defence that did not require outvoting the token majority. But it was paused after about a year, before any test [19], which is itself evidence of the cost of a second chamber: identity-based membership had to be maintained season by season, and the Foundation judged the separation of voting powers no longer useful. Lido's escrow remains the live example of moving defence from the vote, where it is expensive, to a second body with a lower and differently priced threshold, and it has not yet been tested by a determined attack.

### 4.6 Three failures, walked through

*A treasury raid at low turnout.* A DAO's treasury holds $50 million of stablecoins; its token's market value is $1 billion, so X/M is 5 per cent. Typical opposition turnout is 3 per cent of supply. Buying 3.1 per cent of supply and reselling after the attack costs, at a combined 25 per cent loss, about $7.75 million. The raid is profitable by $42 million unless defenders mobilise beyond the attacker's holding, or a timelock gives time to respond.

*A flash-loan vote.* A DAO counts votes at the time of voting. An attacker borrows a majority within one transaction, votes and repays. Cost: the flash-loan fee. The fix is a snapshot at a block before the proposal, which forces the attacker to hold tokens across blocks and so bear price exposure, together with a delay.

*Quiet capture by delegation.* No attack occurs; instead, a few delegates accumulate delegated votes and, as in 24 of 38 DAOs in the 2026 sample, the largest delegate's votes alone suffice for quorum [3]. Proposals pass with the support of one or two parties. Nothing illegitimate happens, but the governance is in substance a small committee, and the costs of capture fall to the price of persuading that committee.

### 4.7 What it would take to do better

The investigation suggests four levers, each with a cost. Raising turnout raises the cost of capture linearly, but voters bear costs to participate and most rationally abstain. Lengthening timelocks buys time for mobilisation, at the cost of slower responses to genuine emergencies, a trade the security councils of paper 15 make explicitly. Making votes costly afterwards, through vote-escrow locks or accountability for outcomes, brings governance closer to staking, at the cost of excluding those who will not lock. Limiting what governance controls, so that no single vote can move a large share of the treasury, reduces X directly: a cap on per-proposal transfers bounds the prize. And giving a second body, defined by exposure or by identity rather than by token holdings, a delaying or vetoing power lowers the cost of defence without raising the cost of participation, at the price of a slower and more complex system in which the second body can itself become a point of capture.

## 5. The four lenses

### 5.1 Technical

The technical lessons from the incidents are specific and mostly learned: snapshot voting power before the proposal, delay execution, and avoid emergency paths that bypass both. Beanstalk's failure would be hard to repeat on a well-built governor today. The harder technical problem is identity, without which quadratic voting and other one-person-one-vote schemes fall back to token weighting (Proposition 4).

### 5.2 Economic

Proposition 2 is the economic core: votes are uncollateralised, so their price is the round-trip loss rather than the purchase price. Falk and co-authors' estimate of hundreds of millions to swing a vote [6] is a purchase price; the economic cost is a fraction of it. The same reasoning explains why borrowing markets for governance tokens are a structural risk, and why Buterin's separation of economic interest and voting power [11] is the right diagnosis. On the other side, concentration did not track worse market outcomes in the 2026 sample [3], which suggests that markets do not price governance risk, or that concentrated governance is not, on average, worse run.

### 5.3 Institutional

Ostrom's principles give a checklist (judgement, applied to a typical token DAO):

| Principle | Typical token DAO |
|---|---|
| Clearly defined boundaries | Weak: membership is anyone who buys the token, at any time, including attackers |
| Rules suited to local conditions | Mixed: parameters are set by those affected, but often by a few |
| Collective-choice arrangements | Formally strong, in practice exercised by few (section 3.1) |
| Monitoring | Strong: everything is on-chain and public |
| Graduated sanctions | Absent: no penalty short of social exclusion or a fork |
| Conflict-resolution mechanisms | Weak: forum debate and, as in Compound, ad hoc negotiation |
| Recognition of the right to organise | Uncertain: the legal status of DAOs is unsettled (paper 22) |
| Nested enterprises | Emerging: sub-DAOs, councils and delegates |

Two gaps stand out. DAOs have nothing between full membership and exit, so a member who harms the commons cannot be sanctioned proportionately; and they have no settled forum for disputes, so conflict is resolved by mobilisation or negotiation under pressure. The ECB paper's finding that it is unclear who could be held accountable [5] is the regulator's view of the same gap: without accountable actors there is nothing for sanctions or legal recognition to attach to.

### 5.4 Human and ecological

Governance asks attention of its participants, and most do not give it: median turnout of 4.3 per cent is a choice by most holders that voting is not worth the effort, which is individually rational when one's vote rarely matters. Delegation turns that apathy into concentration. The human cost of governance failures falls on the holders who were not watching. In energy terms governance is negligible, a few transactions per proposal, though Feichtinger and co-authors found that governance transaction fees have cost some DAOs millions of dollars [2].

## 6. Synthesis

Token governance concentrates power in a few hands by every measure that tracks decisions, and a governance token is a vote with nothing at stake after it, so the cost of capture is the round-trip loss on the votes rather than their price. At typical turnout, and assuming a 20 per cent round-trip loss with all turnout opposed, treasuries above about 1 per cent of market value are worth raiding in the static model. What has kept raids rare is not the vote but mobilisation, delay and negotiation outside it. Quadratic voting would compress power if identities were real, and does not if they can be bought. Ostrom's principles name what is missing: proportionate sanctions and a place to settle disputes. Token voting is a good forum for proposals and a fair signal of support; it should not be treated as a security mechanism.

## 7. The strongest case against

*Concentrated governance is efficient.* Most holders are uninformed; delegation to a few informed parties is how representative systems work, and concentration showed no association with worse outcomes [3]. Reply: the paper does not claim concentrated governance is badly run. It claims that its security against capture is weak, which is a different property; a well-run committee can still be bought.

*The capture condition ignores reputation and law.* Attackers face legal action and reputational loss, which raise the effective cost far above ι + δ. Reply: agreed, and Proposition 3 counts those as defences outside the vote. The condition shows how little the vote itself contributes.

*Proposal 289 was not an attack.* The Golden Boys argued it was a legitimate proposal that passed by the rules. Reply: the paper uses the case for its numbers, not its moral character. Whether or not it was an attack, it shows that a transfer of 5 per cent of a treasury could pass against opposition holding more value than the transfer, and that it was reversed off-chain.

*Turnout under threat is higher, so static turnout is the wrong benchmark.* Reply: correct, which is why section 4.3 measures mobilisation. But mobilisation requires a visible threat and time, which a quiet or fast attack denies.

*Quadratic voting with identity is achievable.* Proof-of-personhood systems exist and grow. Reply: Proposition 4 says exactly how much identity must cost to matter, and the answer is more than the largest holders' stakes. Where such identity exists, quadratic voting works as advertised.

## 8. What would change the conclusion

- Evidence that treasury raids satisfying Proposition 2's condition are attempted and fail on the vote alone, without mobilisation or negotiation.
- Data showing typical turnout rising substantially, say to 20 per cent of supply, which would raise the threshold of section 4.2 fivefold.
- A governance design that attaches a penalty to votes, such as vote-escrow or outcome-based accountability, adopted widely and shown to deter capture.
- A proof-of-personhood system that prices extra identities above the largest holders' stakes and is used for binding votes.

## 9. What is declined

- **A fresh measurement of live DAOs.** The proxy blocks Snapshot, Tally and The Graph. The paper compiles published figures instead; `govern.py`'s `gini` and `nakamoto` functions run on any holdings or votes export, and the procedure is to export delegated votes and votes cast per proposal for each DAO and compute the Nakamoto coefficient, the largest voter's share and single-voter quorum sufficiency.
- **Treasury composition.** Proposition 2 needs extractable treasury, not headline treasury; separating own-token holdings, locked assets and movable stablecoins needs per-DAO data not gathered here.
- **Law.** Who is liable for a DAO's decisions, and what legal wrappers change, are the subject of paper 22.
- **Off-chain governance of base layers.** Bitcoin's and Ethereum's governance by rough consensus among developers, node operators and users is a different system, treated in paper 1.

## Related papers in this series

Paper 1 (What a Blockchain Is For) for who controls a ledger's rules; paper 13 (The Problem of Outside Truth) for proof of personhood as an attestation problem; paper 2 (Agreement and Its Price) and paper 17 (Borrowed Security) for stake as a penalty-bearing deposit, the contrast at the heart of Proposition 2; paper 15 (Rollups and the Data Question) for security councils and upgrade delays; paper 22 (Code, Law and Jurisdiction) for liability; paper 23 (Funding What Nobody Owns) for quadratic funding.

## Appendix A. Computation

`code/21-ruling-a-protocol/govern.py`, Python 3 and NumPy; output in `output.txt`, under a second.

- **§1** compiles the six studies' figures as reported.
- **§2** draws 200 holders from Pareto(1.2) × 1,000 and adds 0 to 100,000 wallets of 0.001–0.01 tokens; reports Gini and Nakamoto.
- **§3** applies Proposition 2 to Compound Proposal 289 (price implied by $24m for 499,000 COMP) and tabulates the X/M threshold t(ι + δ).
- **§4** tabulates the mobilisation multiple a/t₀.
- **§5** draws 500 holders from Pareto(1.2) × 100 and compares linear voting, quadratic voting with one identity, and quadratic voting with purchasable identities at cost c, each holder choosing k* = (x + c)/(2c) rounded down and capped at x.

## Claim status summary

| Claim | Status |
|---|---|
| Concentration figures from six studies | established (as reported) [1]–[6] |
| Proposition 1: Gini driven by negligible balances; Nakamoto unaffected | derived; illustrated in simulation |
| Proposition 2: cost ≈ (V_opp − H)Pι + max(V_opp, H)Pδ; raid profitable if X exceeds it; borrowed votes cost the fee | derived |
| Proposal 289: 682,191 for, 633,636 against, 499,000 COMP (~$24m) into a group-controlled vehicle; illustrates, does not test, Prop 2 | reported [8] |
| X/M threshold ≈ 0.86% at median turnout and 20% loss | derived; applied to reported turnout [3] |
| Proposition 3: defence lies outside the vote | judgement, supported by two cases [8]–[10] |
| Turnout on 289 13.2% vs 7.7% average | derived from reported figures [6], [8] |
| Proposition 4: QV with identity price c is linear for x ≫ c | derived; illustrated in simulation |
| Beanstalk: >$1bn flash loans, ~$181m drained, ~$77m taken | reported [9] |
| Lido dual governance: 1% escrow delays, 10% freezes (enabled June 2025) | reported [17] |
| Optimism Season 8: one member one vote, proof of personhood, stakeholder vetoes; Citizens' House paused June 2026 | reported [18], [19] |
| Second chambers lower the cost of defence without changing the cost of capture | derived (from Props 2–3); untested in practice |
| Ostrom's principles applied to token DAOs | judgement [12], [13] |
| Token voting should not be treated as a security mechanism | judgement |

## References

[1] Fritsch, R., Müller, M. and Wattenhofer, R. (2022). Analyzing Voting Power in Decentralized Governance: Who controls DAOs? arXiv:2204.01176. https://arxiv.org/abs/2204.01176

[2] Feichtinger, R., Fritsch, R., Vonlanthen, Y. and Wattenhofer, R. (2023). The Hidden Shortcomings of (D)AOs: An Empirical Study of On-Chain Governance. arXiv:2302.12125. https://arxiv.org/abs/2302.12125

[3] Madhwal, Y., Lebedev, V., Karanyuk, A. and Yanovich, Y. (2026). Systematizing DAO Governance: Design, Effective Decentralization, Resilience, and Economic Outcomes. arXiv:2611.40997. https://arxiv.org/abs/2611.40997

[4] Sun, X., Stasinakis, C. and Sermpinis, G. (2022). Decentralization illusion in Decentralized Finance: Evidence from tokenized voting in MakerDAO polls. arXiv:2203.16612; published in *Journal of Financial Stability* 73 (2024). https://arxiv.org/abs/2203.16612

[5] Born, A., Gati, Z., Lambert, C., Naeem, M. and Pellicani, A. (2026). Who to regulate? Identifying actors within DeFi's governance. ECB Working Paper Series No. 3208. https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp3208~051a880042.en.pdf

[6] Falk, B., Pathan, T., Rigas, A. and Tsoukalas, G. (2024). Blockchain Governance: An Empirical Analysis of User Engagement on DAOs. arXiv:2407.10945. https://arxiv.org/abs/2407.10945

[7] The Block (2026). ECB paper finds DeFi governance concentrated, warns results could affect 'regulatory anchor points'. 27 March 2026. https://www.theblock.co/post/395492/ecb-paper-defi-governance-concentrated-results-affect-regulatory-anchor-points

[8] The Block (2024). $24 million Compound Finance proposal passed by whale over DAO objections. 28 July 2024. https://www.theblock.co/post/307943/24-million-compound-finance-proposal-passed-by-whale-over-dao-objections

[9] Immunefi (2022). Hack Analysis: Beanstalk Governance Attack, April 2022. https://immunefi.com/blog/bug-fix-reviews/hack-analysis-beanstalk-governance-attack-april-2022/

[10] The Block (2024). Compound reaches truce with crypto whale Humpy after controversial vote to move $24 million in tokens. 30 July 2024. https://www.theblock.co/post/308215/compound-reaches-truce-with-crypto-whale-humpy-after-controversial-vote-to-move-24-million-in-tokens

[11] Buterin, V. (2021). Moving beyond coin voting governance. Blog post, 16 August 2021 (vitalik.ca); as reported by ForkLog, 18 August 2021. https://forklog.com/en/buterin-proposes-scrapping-token-based-governance-for-defi-projects/

[12] Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.

[13] Cox, M., Arnold, G. and Villamayor Tomás, S. (2010). A Review of Design Principles for Community-based Natural Resource Management. *Ecology and Society* 15(4): 38.

[14] Lalley, S. P. and Weyl, E. G. (2018). Quadratic Voting: How Mechanism Design Can Radicalize Democracy. *AEA Papers and Proceedings* 108: 33–37. https://doi.org/10.1257/pandp.20181002

[15] Messias, J. and Ide, A. (2025). Fairness in Token Delegation: Mitigating Voting Power Concentration in DAOs. arXiv:2510.05830 (revised 2026). https://arxiv.org/abs/2510.05830

[16] The Block (2025). Uniswap governance passes major 'UNIfication' proposal; 100 million token burn imminent. 25 December 2025. https://www.theblock.co/post/383742/uniswap-passes-unification-proposal

[17] The Block (2025). Lido DAO votes to enable dual governance, giving stakers veto power. 28 June 2025. https://www.theblock.co/post/360212/lido-dao-votes-to-enable-dual-governance-giving-stakers-veto-power

[18] Optimism (2025). Governance in Season 8: the next phase. Blog post, 12 June 2025. https://www.optimism.io/blog/governance-in-season-8-the-next-phase

[19] Optimism Foundation (2026). Governance Update #12. Optimism governance forum, 3 June 2026. https://gov.optimism.io/t/governance-update-12/10697

---

*v0.2 draft, 8 December 2026. Changes from v0.1 after a cold read and reference audit: Optimism's Citizens' House reported as paused indefinitely since 3 June 2026, and the second-chamber analysis revised so that Lido's escrow is the live example; Proposition 2's cost split into round-trip impact on tokens bought and the attack's fall on all tokens held, with the original condition kept as the case of an attacker starting with none; Proposal 289 described as an illustration rather than a test (the tokens went to a group-controlled vehicle, not outright, and the group held rather than bought), with the 79 per cent non-discrimination point added; the 1 per cent threshold stated with its assumptions in the abstract and synthesis; Lido's rage-quit state, Feichtinger and co-authors' "pointless" transactions, Madhwal and co-authors' quorum sufficiency and sample, Beanstalk's mechanism and the UNI supply corrected or qualified; Proposition 1's negligible-balance condition added; Sun and co-authors' journal version cited.*
