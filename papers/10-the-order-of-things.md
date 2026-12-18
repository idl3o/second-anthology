---
title: "The Order of Things"
subtitle: "MEV: what it is, how much there is, who gets it, and why block building tips towards a few hands; a feedback model of exclusive order flow, checked against published data, and what enshrined PBS, inclusion lists, shared building and encryption each change"
series: "The Second Anthology"
part: "II. Money and markets"
number: 10
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (builder-auction model with order flow that follows wins; a stability threshold derived and simulated), with a literature synthesis"
---

# The Order of Things

*MEV: what it is, how much there is, who gets it, and why block building tips towards a few hands; a feedback model of exclusive order flow, checked against published data, and what enshrined PBS, inclusion lists, shared building and encryption each change*

The Second Anthology · Paper 10 · v0.2 draft · 8 December 2026

---

## Abstract

Whoever chooses the order of transactions in a block can profit from the choice. The profit is called maximal extractable value, or MEV: arbitrage between exchanges, liquidations, and the "sandwich" in which a trader's order is bracketed by the extractor's own. On Ethereum since 2022 the choice has been sold. Validators who propose blocks auction the right to build them to specialised builders, who compete for order flow from wallets, trading bots and private channels. This paper asks who ends up with the value and why building has concentrated: about 80 per cent of blocks came from three builders in the six months to March 2024, and more than 90 per cent by late 2024, with one builder producing about half. It builds a model in which each builder's bid is a public value common to all, plus its share of exclusive order flow, plus noise from search skill; the proposer is paid roughly the second-highest bid; and exclusive flow moves towards builders who win often, because its senders want fast inclusion. Three results follow. First, with no exclusive flow the proposer receives nearly all of the block's value, and the builder keeps a margin set by the spread of builders' skill, a few per cent, which matches the margins measured for the leading builders (Proposition 1). Second, the even split between builders is stable only while the feedback gain α·c_N·(N/(N−1))·X/s stays below one, where X is the value of exclusive flow, s the spread of skill, α the strength with which flow follows wins, N the number of builders, and c_N a constant that falls as builders are added (0.154 for ten builders, so that the threshold in α·X/s is about 5.9). Above it, the market tips to one builder, and the proposer's share of the block's value falls from about 94 to about 60–70 per cent in the simulation, and once tipped it stays tipped at gains well below the threshold; below it, the gain amplifies any lasting skill advantage by roughly 1/(1−G) (Proposition 2). Third, the remedies divide cleanly. Pooling exclusive flow among builders scales the gain by the unpooled share; in the simulation, pooling 80 per cent of it brought a tipped market back to the split of an unpooled market with one-fifth the exclusive value, while pooling half did not. Enshrined proposer–builder separation, now on Ethereum's test networks, changes whom proposers must trust but leaves X, s and α where they were; inclusion lists protect the inclusion of transactions, not their order; and encryption removes the value of seeing others' orders but not of arbitrage against outside prices, which is most of what is left (Proposition 3). The finding that ties these together is uncomfortable: users who protect themselves from sandwiches by sending orders privately, as about 37 per cent of those sandwiched on Ethereum did within 60 days, enlarge X, the very quantity that tips building towards one hand.

## Plain-language summary

A blockchain processes transactions in batches called blocks, and someone has to decide the order inside each batch. Order matters. If you can see that someone is about to buy a large amount of a token, you can buy first and sell to them at a higher price; if a loan is about to become unsafe, you can be first to collect the reward for closing it; if a price on one exchange is out of line with another, you can be first to correct it and pocket the difference. The money to be made this way is called MEV. On Ethereum, the people who propose blocks now sell the job of ordering to specialist "builders", who pay for it. This paper builds a simple model of that market and finds that it has a tipping point. Builders win blocks partly by skill and partly because some traders send their orders only to them. Traders prefer builders who win often, because their orders get in faster. So a builder that wins gets more private orders, which helps it win more. If private orders are worth enough compared with the differences in skill between builders, this loop runs away and one builder takes nearly every block; at that point the people proposing blocks get much less of the value. That is roughly what has happened: three builders make almost every Ethereum block, and one makes about half. The fixes on offer do different things. Making builders share private orders breaks the loop if enough is shared. Ethereum's coming change to build the auction into the protocol removes some middlemen but does not break the loop. Lists of transactions that must be included stop builders from censoring, but they do not stop builders choosing the order. Encrypting orders until they are placed stops sandwiches but not the much larger business of correcting prices. And the most natural thing for a user to do, sending orders privately to avoid being sandwiched, feeds the loop.

## 1. The question

Who gets the value of choosing the order of transactions, and why has the market for that choice concentrated?

Paper 2 of this series treated a blockchain's consensus as agreement on an order; paper 3 asked who pays for the security of that agreement, and found that on Ethereum fees and MEV together came to about 5 per cent of what validators are paid in new issuance. This paper turns from the price of agreeing on an order to the price of *choosing* one. The two are distinct: a protocol can make every honest node agree on the same order without saying anything about who picks it, and in that gap a market has grown. The question has three parts. How large is the value, and where does it come from? Who receives it: the user, the searcher who finds the opportunity, the builder who assembles the block, or the validator who proposes it? And why have three firms come to build nearly every Ethereum block, when the design was meant to keep building competitive?

The first anthology of this project met the same structure in another setting. Its paper *No Route Beats the Quote* tested a currency engine and found that, where a sequence of conversions paid more than the single conversion the engine quoted, "a counterparty that computes routes takes the difference". MEV is the same fact at the scale of a block: whenever the result of applying transactions depends on their order, whoever chooses the order takes the difference between the orders. That paper's remedy, prices that do not depend on the route, has a counterpart here only in limited cases (§6).

## 2. Background

### 2.1 Where the value comes from

A blockchain's state changes one transaction at a time. When two transactions touch the same thing (the same pool of tokens on a decentralised exchange, the same loan), the outcome depends on which comes first. Daian and co-authors named the resulting value "miner extractable value" in 2020 and documented bots bidding against each other in fee auctions for priority [3]; the term later became "maximal extractable value" once validators replaced miners. Three kinds dominate.

*Arbitrage* restores prices. When the price in an automated market maker drifts from the price on a centralised exchange, the first to trade against the pool collects the gap. Milionis, Moallemi, Roughgarden and Zhang showed that this cost to liquidity providers, which they call loss-versus-rebalancing (LVR), grows with the square of volatility: for a constant-product pool it is σ²/8 of the pool's value per unit time, about 4.5 per cent a year at 60 per cent annual volatility [11]. This is the largest and least avoidable source, because it is created by prices moving elsewhere, not by anyone's mistake.

*Liquidation* closes unsafe loans. Lending protocols pay a bonus to whoever repays a loan that has fallen below its collateral requirement; the first to do so collects it.

*Sandwiching* exploits a visible order. A searcher who sees a large swap waiting to be included buys just before it and sells just after, so the victim trades at a worse price and the searcher takes the difference. Unlike the other two, this transfers value from a particular user and requires seeing that user's order before it executes.

### 2.2 How the choice is sold

On Ethereum the right to order a block belongs to the validator chosen to propose it. Since the move to proof of stake in September 2022, most proposers have sold that right through MEV-Boost, an off-protocol auction. Specialised *builders* assemble complete blocks from public transactions, private bundles from *searchers*, and private order flow from wallets and trading firms, and bid for the proposer's signature. *Relays*, trusted intermediaries, hold the block's contents until the proposer commits, so that neither side can cheat the other. This arrangement is called proposer–builder separation (PBS). Its aim was to keep the profits of sophistication with builders, who can be many and specialised, and away from proposers, who should be many and simple [8].

### 2.3 Terms used below

- *Public value P*: the value of a block built from transactions every builder can see.
- *Exclusive value X*: the extra value from order flow sent to only some builders.
- *Skill spread s*: the standard deviation of builders' values for the same slot from differences in search and timing.
- *Flow response α*: how strongly exclusive flow moves towards builders who win more often.
- *Proposer share*: the fraction of the winning builder's value paid to the proposer.
- *Builder margin*: the fraction the winning builder keeps.
- *Order flow*: the stream of users' transactions; *exclusive* or *private* flow reaches only some builders.

## 3. State of the art

### 3.1 How much

Estimates of MEV depend on what is counted and are fragile, because most arbitrage against centralised exchanges cannot be identified from chain data alone. Two sets of measurements bracket the picture. For the extraction that is visible on-chain, sandwiching on Ethereum fell from nearly $10 million a month in late 2024 to about $2.5 million by October 2025, according to data from the analytics firm EigenPhi, with 60,000 to 90,000 attacks a month, roughly 70 per cent of them by one bot, and an average profit of just over $3 an attack [2]. For the value that reaches builders, Öz, Sui, Thiery and Matthes found that exclusive transactions and bundles supplied 66.69 per cent of all block value while using 19.6 per cent of block gas, over 1.19 million blocks from October 2023 to March 2024 [12]. Pahari and Canidio, studying losing as well as winning blocks in an eight-minute window on 3 December 2024 (15,097 proposed blocks, 38 of which won), found that transactions classified as exclusive paid 84 per cent of the fees in winning blocks (12.27 of 14.67 ETH; between 77.2 and 87 per cent under other classifications) [13]. Zhang and co-authors, over September 2023 to August 2025, attribute 71 per cent of builders' trading-related revenue to exclusive order flows and 23 per cent to non-atomic MEV, chiefly arbitrage against centralised exchanges [17].

### 3.2 Who builds

Öz and co-authors found that three builders, beaverbuild, rsync and Titan, produced about 80 per cent of blocks in their window, with shares of 34.9, 23.0 and 22.7 per cent [12]. Pahari and Canidio note that by late 2024 the top builder (Titan) produced about half of all blocks and the top three more than 90 per cent; in their own relay data Titan submitted 46.5 per cent of blocks [13]. In May 2025 beaverbuild retired its own builder and moved its users to BuilderNet (§3.4) [19]. Heimbach, Kiffer, Ferreira Torres and Wattenhofer had documented the same centralisation in 2023, together with evidence that PBS made censorship easier and that relays did not always behave as trusted [8].

Öz and co-authors also measured what builders keep. They define a builder's margin as profit over the block's true value, and report 5.4 per cent for beaverbuild, 3.25 per cent for rsync and 1.02 per cent for Titan in the blocks where each builder was the fee recipient. The same table gives beaverbuild's totals as 7,342 ETH of profit against 49,872 ETH paid to validators, which would be 12.8 per cent in aggregate if relay payments are small; the difference suggests that the 5.4 per cent is an average over blocks, with profit concentrated in a few high-value ones, but this paper has not confirmed which measure the table uses [12].

### 3.3 Why it concentrates

Three explanations are in the literature. Gupta, Pai and Resnick model two builders, one better at arbitrage against centralised exchanges, and show that letting order flow be sold privately before the block auction magnifies that advantage: the better builder wins the private flow, which helps it win the block, and a small edge yields a large jump in win probability; they call this complementarity "a strong centralizing force" [18]. Öz and co-authors describe a "chicken-and-egg" problem: builders need exclusive flow to profit but receive it mostly once they have market share [12]. Zhang and co-authors argue that centralisation is an emergent property of PBS itself, and add a fact of history that matters below: incumbents gained their lead with exclusive flow and then kept it through network effects as their dependence on that flow fell [17].

### 3.4 What is being done

Four responses are live or near. *Shared building*: BuilderNet, launched in November 2024 by Flashbots, beaverbuild and Nethermind, runs building inside trusted execution environments operated by several parties and shares order flow among them [14]; in May 2025 beaverbuild, then one of the three largest builders, retired its own builder to operate and develop BuilderNet [19]. *Enshrined PBS* (EIP-7732): the auction moves into Ethereum's protocol; the builder commits to a payload and a payment, a committee attests whether the payload arrived on time, and the proposer is paid even if it did not, provided the beacon block received timely attestations from at least 60 per cent of the slot's stake, removing the need for relays [4]. It is the headline of the Glamsterdam upgrade, live on the Sepolia test network, scheduled for the Hoodi test network on 15 December 2026, with no mainnet date set [6][16]. *Inclusion lists* (FOCIL, EIP-7805): a committee of 16 validators each slot publishes lists of public transactions that the block must include if there is room; the proposal is a draft and the leading candidate for the following upgrade, Hegotá, though developers have debated scaling it back [5][16]. *Encryption*: transactions stay encrypted until their order is fixed. Shutter's threshold-encrypted mempool has run on Gnosis Chain since July 2024, with a set of key-holders ("keypers") who must cooperate to decrypt [7]; Kelkar, Zhang, Goldfeder and Juels earlier defined "order-fairness", under which transactions received first by enough nodes must be ordered first [9].

On Solana the arrangement differs but the economics rhyme. Jito's modified client, which runs an off-protocol auction for bundles, carries the large majority of stake (over 90 per cent on one recent account [1]); in March 2024 Jito shut down the mempool it had offered, after weeks of sandwich attacks on users [15].

### 3.5 The gap

The mechanisms of concentration are described, but not the threshold at which they take over. Gupta, Pai and Resnick show that private flow magnifies an advantage in a single slot; Öz and co-authors and Zhang and co-authors describe a loop over time. What is missing is a statement of when the loop runs away, in terms of measurable quantities, and of which remedies change those quantities. That is what §4 supplies.

## 4. Investigation

### 4.1 The model

There are N builders. In each slot builder i values the block at

  v_i = P + q_i + e_i·X + ε_i,

where P is the public value, q_i a lasting skill advantage (zero unless stated), e_i builder i's effective share of exclusive value X, and ε_i a draw of skill noise with standard deviation s, independent across builders and slots. Builders bid competitively, so the proposer receives the second-highest value and the winner keeps the difference. Exclusive flow is reallocated after each round of slots: its senders move it towards builders who won more often, with target shares proportional to w_i^α, where w_i is builder i's win rate, and adjust with inertia (70 per cent of last round's allocation is kept). A fraction σ of exclusive flow can be pooled, so that every builder sees it: e_i = σ/N + (1 − σ)f_i, where f_i is builder i's share of unpooled flow. The script `code/10-order-of-things/builders.py` runs 80 rounds of 4,000 slots with N = 10 and P = 1, and its output is in `output.txt` in the same folder; the threshold sweep (output §7) uses 60 rounds of 2,000 slots to save time.

The model is deliberately spare. It ignores bid shading, timing games, relays and the searcher layer; it treats exclusive value as a single pot rather than many deals; and α is a stand-in for many reasons flow follows wins: lower latency to inclusion, revert protection, reputation and refunds. What it keeps is the loop.

### 4.2 Who gets the value without exclusive flow

**Proposition 1 (the split without exclusivity).** If no flow is exclusive (X = 0) and builders differ only by noise, the proposer receives the expected second-highest value and the builder keeps the expected gap between the highest and second-highest, which, as a fraction of the block's value, depends only on s/P and N.

This is the standard result for competitive auctions [derived]. For ten builders, X = 0 and s = 0.15 of public value, the simulation gives the proposer 93.4 per cent of the winning value and the builder 6.6 per cent (output §2). In runs with a small exclusive pot below the threshold (X/P = 0.3, α = 0.8, output §5), the builder keeps 2.5 per cent at s = 0.05 and 10.9 per cent at s = 0.30. These margins are of the same order as those Öz and co-authors measured for the leading builders, 1 to 5.4 per cent [12] [measured: same order; the model's s is not separately estimated]. In this regime, PBS does what it was designed to do: almost all of the value of ordering passes to proposers, and through them to stakers.

### 4.3 The tipping threshold

**Proposition 2 (the stability threshold).** With exclusive flow that follows wins, the even split between identical builders is stable when the feedback gain

  G = α · c_N · (N/(N−1)) · X / s

is below one and unstable above it, where c_N is the sensitivity of one builder's win probability to a shift in its value, measured in units of s, at the symmetric point. For ten builders c_N = 0.154; for five, 0.233; for twenty, 0.093; the threshold in α·X/s is therefore 5.85, 3.44 and 10.17. Below the threshold, a small lasting advantage q in one builder's value is amplified, to first order, by 1/(1−G).

*Argument.* Perturb builder i's flow share by δ, taken equally from the other N−1 builders. Its value rises by X·δ and each rival's falls by X·δ/(N−1), so its win rate rises by c_N·(N/(N−1))·X·δ/s. Senders reallocate towards w^α, which, at the symmetric point, moves the target share by α times the change in win rate. One full reallocation therefore multiplies the perturbation by G = α·c_N·(N/(N−1))·X/s; if G < 1 it decays, and if G > 1 it grows. With inertia, each round multiplies it by 0.7 + 0.3G, which crosses one at the same point. A lasting advantage q adds c_N·q/s to the win rate each round, and the loop returns G of every increment, giving the geometric sum 1/(1−G) [derived, first order]. The constant is c_N = (N−1)∫φ(z)²Φ(z)^(N−2)dz, with φ and Φ the standard normal density and distribution, computed numerically in the script.

Three features of the result are worth stating plainly.

*It is a threshold in a ratio.* What matters is not the size of exclusive flow but its size relative to the noise in builders' skill. A market where builders are nearly equally good at finding public value (small s) tips at a smaller X. This is counter-intuitive: as public-value search becomes commoditised, which is what open-source building software and shared infrastructure tend to do, exclusive flow becomes decisive at lower levels.

*It is sharp, and it holds.* In the simulation, for α between 0.8 and 3, the market tipped (top builder above 50 per cent) when α·X/s reached 5 to 6, against a predicted 5.85 (output §7) [measured, simulation]. The simulated values scatter around the prediction, slightly below it at high α, because finite samples of slots make win rates noisy and noise can push the system off the even split just before the linear gain reaches one. Below the threshold, at X/s = 2, the split stayed even for every α tested (output §1); at α = 1.5 and X/s = 6.7, the market went to a single builder (output §2). Once tipped, the proposer's share fell from about 94 per cent to between 61 and 68 per cent and the winning builder kept 32 to 39 per cent [measured, simulation].

*More builders raise the threshold.* c_N falls as N grows, because a given shift in one builder's value moves its win rate less when there are more rivals. The threshold α·X/s rises from 3.4 with five builders to 10.2 with twenty [derived]. Entry protects the even split; but entry is itself discouraged by the loop, since a new builder starts with no flow.

*It persists.* A market that has tipped does not untip when the gain falls back below one. Started from a state in which one of ten identical builders holds 91 per cent of exclusive flow, at α = 1.5, the market stayed tipped at X/s = 3 (top builder 89 per cent), remained far from even at X/s = 2 (39 per cent after 80 rounds), and returned to an even split only at X/s = 1; from an even start, the same market tipped only at X/s = 3.75 (output §§7, 9) [measured, simulation]. The loop has two stable states over a range of gains, and which one the market occupies depends on its history.

### 4.4 The loop amplifies lasting advantages

Real builders are not identical. Give three of the ten builders lasting advantages of 0.06, 0.04 and 0.02 (in units of public value), and set s = 0.15. With no flow feedback (α = 0), the best builder wins 17.3 per cent of slots and the top three 40.8 per cent. With feedback at α = 1 and X/s = 2 (G = 0.34), the best wins 24.4 per cent and the top three 48.9 per cent (output §4). The first-order amplification 1/(1−G) = 1.52 predicts that the leader's excess over an equal share, 7.3 points, grows to 11.1 points, giving 21.1 per cent; the simulation gives 24.4, so the loop's effect is somewhat stronger than first order already at this gain [measured, simulation].

Closer to the threshold the effect is dramatic. With α = 1.5 and the same advantages, the top builder's share was 22 per cent at X/s = 1, 73 per cent at X/s = 2, 94 per cent at X/s = 3 and essentially 100 per cent at X/s = 4 and above (output §8). The published pattern, one builder near 50 per cent and three near 90 per cent [13], sits in the range the model produces near the threshold with modest lasting advantages; the model does not pin the parameters down, since this paper has no independent estimate of s or α [conjectured: consistent, not calibrated]. There is one clear tension. In the model, a builder with a large share keeps a large margin: 11.5 per cent at a 73 per cent share and over 30 per cent once fully tipped. Öz and co-authors measured margins of 1 to 5.4 per cent for builders with shares of 23 to 35 per cent [12]; in their window the margin rose with share, as the model predicts, but no builder kept anything near the model's tipped-state margin. Titan's 1.02 per cent was measured while it was third; no margin is reported for the later period in which it built about half of all blocks. The real market looks like one near the threshold rather than past it, or one in which the leader's margin is held down by something the model leaves out, such as the threat of entry or bidding for the leader's flow.

### 4.5 Remedies

**Proposition 3 (what each remedy changes).** (a) Pooling a fraction σ of exclusive flow multiplies the feedback gain by 1 − σ. (b) Enshrined PBS changes none of α, X, s or N directly. (c) Inclusion lists constrain which public transactions are included, not their order, so they change neither X nor the value of ordering. (d) Encryption until ordering removes the part of X that comes from seeing others' orders, but not the value of arbitrage against outside prices.

*(a)* follows from the model: pooled flow raises every builder's value equally, and only the unpooled share responds to wins [derived]. In the simulation, a market at X/s = 5 with lasting advantages, started from a tipped state (top builder 100 per cent with no pooling), stayed concentrated with half the flow pooled (86.6 per cent) and fell to 22.4 per cent with 80 per cent pooled, which is exactly the share of an unpooled market at X/s = 1, since pooling 80 per cent leaves one-fifth of the exclusive value responsive to wins; with no feedback at all the leader's share is 17.3 per cent (output §§4, 8, 9) [measured, simulation]. Because the concentrated state persists once reached (§4.3), a remedy must lower G well below one, not just to it; this matches Zhang and co-authors' observation that incumbents kept their share as their reliance on exclusive flow fell [17]. BuilderNet is pooling of this kind. Its share of blocks matters less than the share of exclusive flow that passes through it.

*(b)* follows from EIP-7732's design: the bid, the payment and the committee's attestation move into the protocol; who has exclusive flow, how good builders are and how flow chooses among them do not change [4]. Enshrined PBS removes the relay as a trusted party and guarantees the proposer's payment, and it widens the time available to propagate the block [6]. These are real gains in trust and robustness. They are not a remedy for concentration [judgement, from the mechanism].

*(c)* follows from EIP-7805's text: the inclusion list is "unopinionated about the placement" of its transactions within the block [5]. FOCIL makes it much harder for a dominant builder to keep a public transaction out, which addresses the censorship that Heimbach and co-authors found [8]. It does nothing to the value of choosing the order.

*(d)* is a matter of what encryption hides. A sandwich needs to see the victim's order; an encrypted order cannot be sandwiched. Arbitrage against a centralised exchange needs only the pool's state and the outside price, both public. Since Zhang and co-authors attribute only a minority of builder revenue to non-atomic MEV, and the remainder mostly to exclusive flow, the effect of encryption on concentration depends on why flow is exclusive. If flow is sent privately chiefly to avoid being sandwiched, universal encryption would remove that reason and shrink X; if it is exclusive because a trading firm owns or pays a builder, encryption changes nothing [judgement]. Encryption also moves trust: Shutter's design relies on a threshold of keypers not colluding to decrypt early [7].

### 4.6 The protection paradox

Mancino and Rezzoli followed Ethereum users after they were sandwiched. About 37 per cent moved to private channels within 60 days of their first sandwich, rising to over 54 per cent by the seventh; the share of transactions sent privately rose from about 32 per cent in November 2024 to 50 per cent in February 2025 [10]. Over the same period, visible sandwich extraction fell by three-quarters [2].

In the model, private routing does two things. It removes the user's order from public view, which protects the user. And unless the private channel shares the order with every builder, it moves value from P to X, which raises the feedback gain. Users acting sensibly, each for themselves, push building towards the threshold [derived from the model; magnitude conjectured]. The remedy implied is not to stop private routing but to make it non-exclusive: channels that share protected orders with all builders, or with a pooled builder, protect the user without feeding the loop.

## 5. The four lenses

### 5.1 Technical

The technical core is that a state machine's transitions do not commute: the result of two transactions on one pool depends on their order. Every remedy is a way of deciding the order without rewarding whoever decides. Auctions pay for the right; fair-ordering protocols tie order to arrival time [9]; encryption hides the content until the order is fixed [7]; batch auctions, as some exchanges and the CoW Protocol use, clear many orders at one price so that order within the batch does not matter. Each moves the problem. Arrival time can be gamed by latency; encryption needs key-holders and delays execution; batch auctions need solvers who compete, and that competition has the same structure as the builder market studied here. No design found removes the value of ordering. The designs that look strongest are those that make it not matter, by uniform prices within batches, which is the counterpart of the route-independent prices the first anthology sought.

### 5.2 Economic

Proposition 1 makes PBS look like a good design: competition passes value to proposers, and margins are small. Proposition 2 shows why the design is fragile: a positive feedback from winning to inputs tips the market, and tipping moves 26 to 32 points of block value from proposers to one builder in the simulation. This is the economics of networks, not of auctions. The usual consequences follow. The leader can price above cost; entry is deterred because entrants start without flow; and the outcome can persist after its cause weakens. Paper 3 found that fees and MEV are a small part of what Ethereum's validators earn, so the effect on security budgets is modest today; it would matter more if issuance were cut and validators relied on fees and MEV, as paper 3 discussed.

### 5.3 Institutional

A dominant builder is a single point at which transactions can be excluded. Heimbach and co-authors found that PBS made censorship of sanctioned addresses easier, since a few builders and relays complying with sanctions could exclude transactions from most blocks [8]. FOCIL is the protocol's answer to that risk, and enshrined PBS is the answer to relays; neither answers concentration itself. Governance is also concentrated outside the protocol: on Solana, one firm's client carries most stake and that firm's decision to close its mempool changed the market for every user [1][15]. That decision protected users, but it was a private decision about public infrastructure.

### 5.4 Human and ecological

The human costs are uneven. A sandwiched trader loses on average a few dollars [2], small for each person and concentrated on those least able to route privately. Liquidity providers in automated market makers bear LVR, which is larger and less visible [11]. The behavioural evidence shows that people learn, and the learning has a social cost (§4.6). The ecological cost is mainly the computation and network traffic spent searching for opportunities and spamming for priority; on Solana, failed and spam transactions have at times been a large part of traffic. No reliable estimate of this energy use was found, and this paper makes none.

## 6. Synthesis

The value of choosing an order exists wherever transitions do not commute, and it cannot be designed away; it can be sold, hidden, shared or made irrelevant. Ethereum chose to sell it. The sale works as intended when no bidder has privileged inputs: the proposer receives nearly all of the value and builders keep a few per cent. It fails when privileged inputs (exclusive flow) follow success, because the market then has a tipping point, at a feedback gain G = α·c_N·(N/(N−1))·X/s of one. The measured market, with three builders making more than 90 per cent of blocks and exclusive flow paying most of builders' revenue, is consistent with a market near that point; the model's fully tipped state, in which the winner keeps 30 per cent or more of block value, is not what is observed (§4.4).

The remedies sort by which variable they touch. Pooling lowers the effective X and works if enough flow is pooled; entry raises the threshold through c_N but is discouraged by the loop; encryption lowers X only where privacy was the reason for exclusivity; enshrined PBS and inclusion lists change trust and censorship, not concentration. The most effective single change suggested by the model is to make protection non-exclusive, so that users who route privately to avoid sandwiches do not, as a side effect, hand value to one builder.

## 7. The strongest case against

*Concentration is efficient.* Building is a skill with economies of scale: low latency to exchanges, capital for inventory, engineering. Perhaps a few builders are best, and the model's tipping is simply the market finding them. The answer is partly yes: lasting advantages (q) produce concentration even without feedback (§4.4). But the feedback amplifies them by a factor that can be large, and the tipped state persists after the advantage fades [17], which is the mark of a network effect, not of efficiency.

*Proposers are still paid well.* Even in the tipped simulation, proposers receive 60 to 70 per cent of block value. Why care? Because the missing third is a transfer to one firm, which can use it to entrench itself; and because the same firm becomes a point of control over inclusion.

*The model is too simple to calibrate.* It is. It has no independent estimates of s or α, and a richer model (bid shading, timing games, many separate flow deals) might have no sharp threshold. The claim is qualitative: a loop from wins to inputs creates a threshold, the threshold depends on X relative to s, and remedies act through identifiable variables. The numbers illustrate rather than estimate. And the model's own tipped state does not match the data on one count: it gives the leading builder a margin of 11.5 per cent or more, where the leader in Öz and co-authors' window, beaverbuild, kept 5.4 per cent [12]. Either the market sits near the threshold rather than past it, or something outside the model disciplines the leader's margin.

*Exclusive flow is not about winning.* Pahari and Canidio found that stable sender–builder relationships explain only about 7 per cent of the value of exclusive transactions [13], which suggests exclusivity is often opportunistic rather than loyal. If flow does not follow wins (α near zero), the loop is absent. The evidence of Öz and co-authors and of Zhang and co-authors points the other way, but the strength of α remains unmeasured.

## 8. What would change the conclusion

- A measurement of α, for instance from how order-flow providers reallocate after a builder's win rate changes, showing it is near zero, would remove the loop and leave concentration to lasting skill.
- Evidence that builder concentration fell substantially after BuilderNet began pooling flow, including the flow beaverbuild moved into it in May 2025, would support Proposition 3(a); evidence that it did not, with substantial pooled flow, would count against it.
- A demonstration that enshrined PBS, once on mainnet, changes builder concentration would contradict Proposition 3(b).
- Universal encryption on a major chain, followed by a large fall in exclusive flow, would show that privacy, not ownership, was the main reason for exclusivity.

## 9. What is declined

- *Live measurement.* This environment cannot reach Ethereum nodes or relay data APIs, so builder shares and margins are taken from published studies and the model is a simulation. The script can be pointed at real per-slot data (builder, bid, value) to estimate s from the spread of losing bids and to test for a relation between past win rates and later exclusive flow.
- *Cross-chain MEV and rollup sequencers.* Rollups with a single sequencer have a different ordering problem, treated in paper 15.
- *Legal status of MEV.* Whether sandwiching is market manipulation under securities or commodities law is left aside.
- *Estimating total MEV.* Published totals differ by method and are not comparable; no total is given.

## Related papers in this series

Paper 2 (*Agreement and Its Price*) on consensus as agreement on order; paper 3 (*Who Pays for Security*) on fees and MEV in validators' income; paper 11 (*Pricing Blockspace*) on fee mechanisms; paper 12 (*Contagion in Composable Finance*) on liquidations; paper 15 (*Rollups and the Data Question*) on sequencers.

## Appendix A. Computation

The script `code/10-order-of-things/builders.py` (Python, NumPy) implements §4.1 and writes `output.txt`. Sections: (1) α sweep at X/s = 2; (2) X sweep at α = 0.8 and 1.5; (3) pooling at α = 1.5, X/s = 2, below the threshold, where nothing tips; (4) lasting skill advantages; (5) sensitivity to s and seed; (6) published figures; (7) the tipping threshold by α and the analytic c_N; (8) near-threshold runs with skill advantages and pooling; (9) runs started from a tipped state. Seeds are fixed; results vary by about one percentage point across seeds (output §5).

| Quantity | Value | Source |
|---|---|---|
| Proposer share / builder margin, X = 0, s = 0.15 | 93.4% / 6.6% | output §2 |
| Builder margin, X/P = 0.3, s = 0.05 / 0.15 / 0.30 | 2.5% / 6.5% / 10.9% | output §5 |
| c_N for N = 5, 10, 20 | 0.233, 0.154, 0.093 | output §7 |
| Predicted threshold α·X/s, N = 5, 10, 20 | 3.44, 5.85, 10.17 | output §7 |
| Simulated threshold α·X/s, N = 10 | 5.0–6.0 | output §7 |
| Proposer share once tipped | 61–68% | output §§2, 8 |
| Top-1 share, skill gaps, α = 1.5, X/s = 1, 2, 3 | 22%, 73%, 94% | output §8 |
| Pooling at X/s = 5: σ = 0.5, 0.8 (even or tipped start) | 86.6%, 22.4% | output §§8, 9 |
| Tipped start, α = 1.5, X/s = 1, 2, 3 | 10.8%, 38.8%, 89.2% | output §9 |

## Claim status summary

| Claim | Status |
|---|---|
| MEV exists wherever transaction effects do not commute | judgement (definitional); documented in practice [3] |
| LVR = σ²/8 of pool value per unit time for a constant-product pool | established [11] |
| Top three builders ~80% (Oct 2023–Mar 2024); >90%, top ~50% (late 2024) | measured [12][13] |
| Exclusive transactions pay most block value / fees | measured [12][13][17] |
| Proposition 1: proposer gets second-highest value; margin set by s and N | derived |
| Model margins match measured margins in order of magnitude | measured (same order) |
| Proposition 2: threshold G = α·c_N·(N/(N−1))·X/s = 1 | derived (first order) |
| Simulated threshold 5–6 against predicted 5.85 | measured (simulation) |
| A tipped market stays tipped below the threshold (hysteresis) | measured (simulation) |
| Model's tipped-state margins exceed measured margins | measured (tension acknowledged) |
| Amplification of lasting advantages by ~1/(1−G) | derived (first order); simulation somewhat stronger |
| Published concentration consistent with near-threshold model | conjectured |
| Proposition 3(a): pooling scales G by 1−σ | derived; simulation |
| Proposition 3(b)–(d): ePBS, FOCIL, encryption | judgement from mechanisms [4][5][7] |
| Private routing raises X (protection paradox) | derived from model; magnitude conjectured [10] |

## References

[1] Blockworks (undated, retrieved December 2026). Inside Solana's expanding client stack. https://blockworks.co/news/inside-solanas-expanding-client-stack

[2] Cointelegraph (2025). Exclusive data from EigenPhi reveals that sandwich attacks on Ethereum have waned. 4 December 2025. https://cointelegraph.com/news/exclusive-data-from-eigenphi-reveals-that-sandwich-attacks-on-ethereum-have-waned

[3] Daian, P., Goldfeder, S., Kell, T., Li, Y., Zhao, X., Bentov, I., Breidenbach, L. and Juels, A. (2020). Flash Boys 2.0: frontrunning in decentralized exchanges, miner extractable value, and consensus instability. *IEEE Symposium on Security and Privacy 2020*, 910–927.

[4] D'Amato, F., Flaig, N., Monnot, B., Neuder, M., Potuz, Traglia, J. and Tsao, T. (2024). EIP-7732: Enshrined proposer-builder separation. Ethereum Improvement Proposals, created 28 June 2024, status Last Call. https://eips.ethereum.org/EIPS/eip-7732

[5] Thiery, T., D'Amato, F., Ma, J., Monnot, B., Tsao, T., Song, J. and Kaufmann, J. (2024). EIP-7805: Fork-choice enforced inclusion lists (FOCIL). Ethereum Improvement Proposals, created 1 November 2024, status Draft. https://eips.ethereum.org/EIPS/eip-7805

[6] ethereum.org (2026). Glamsterdam. https://ethereum.org/roadmap/glamsterdam/

[7] The Block (2024). Gnosis Chain integrates Shutter's embedded encryption to tackle MEV. 12 July 2024. https://www.theblock.co/news/ecosystems/2024-07-12-gnosis-shutter-mev-305028

[8] Heimbach, L., Kiffer, L., Ferreira Torres, C. and Wattenhofer, R. (2023). Ethereum's proposer-builder separation: promises and realities. *ACM Internet Measurement Conference 2023*. arXiv:2305.19037. https://arxiv.org/abs/2305.19037

[9] Kelkar, M., Zhang, F., Goldfeder, S. and Juels, A. (2020). Order-fairness for Byzantine consensus. *CRYPTO 2020*. IACR ePrint 2020/269. https://eprint.iacr.org/2020/269

[10] Mancino, D. and Rezzoli, D. (2025). Sandwiched and silent: behavioral adaptation and private channel exploitation in Ethereum MEV. arXiv:2512.17602, 19 December 2025. https://arxiv.org/abs/2512.17602

[11] Milionis, J., Moallemi, C. C., Roughgarden, T. and Zhang, A. L. (2022). Automated market making and loss-versus-rebalancing. arXiv:2208.06046. https://arxiv.org/abs/2208.06046

[12] Öz, B., Sui, D., Thiery, T. and Matthes, F. (2024). Who wins Ethereum block building auctions and why? *6th Conference on Advances in Financial Technologies (AFT 2024)*, LIPIcs 316, 22:1–22:25. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.AFT.2024.22

[13] Pahari, V. and Canidio, A. (2025). How exclusive are Ethereum transactions? Evidence from non-winning blocks. arXiv:2509.16052 (v3, 17 November 2025). https://arxiv.org/abs/2509.16052

[14] The Block (2024). Flashbots unveils BuilderNet to combat centralization in Ethereum's block building. 27 November 2024. https://www.theblock.co/news/ecosystems/2024-11-27-flashbots-unveils-buildernet-to-combat-centralization-in-ethereums-block-building-328457

[15] The Block (2024). Solana client Jito Labs axes mempool function following increase in MEV attacks. 9 March 2024. https://www.theblock.co/news/ecosystems/2024-03-09-solana-client-jito-labs-axes-mempool-function-following-increase-in-mev-attacks-281504

[16] The Block (2026). Ethereum devs schedule Glamsterdam upgrade for Hoodi testnet on Dec. 15. 27 November 2026. https://theblock.co/news/ecosystems/2026-11-27-ethereum-devs-schedule-glamsterdam-upgrade-hoodi-447051

[17] Zhang, A., Liu, Y., Zhang, R., Shan, Y. and Wu, Y. (2026). Order flow exclusivity and value extraction mechanisms: an analysis of Ethereum builder centralization. arXiv:2605.04471, 6 May 2026. https://arxiv.org/abs/2605.04471

[18] Gupta, T., Pai, M. M. and Resnick, M. (2023). The centralizing effects of private order flow on proposer-builder separation. arXiv:2305.19150 (v2, October 2023). https://arxiv.org/abs/2305.19150

[19] Flashbots Collective forum (2025). [Announcement] Beaverbuild -> BuilderNet. 6 May 2025. https://collective.flashbots.net/t/announcement-beaverbuild-buildernet/4924

---

*v0.2 draft, 8 December 2026. Inputs as of 3 December 2024 to 27 November 2026. Changes from v0.1 after a cold read and reference audit: the feedback gain corrected by a factor N/(N−1), because a builder's gain in flow is its rivals' loss (threshold α·X/s 5.85, not 6.5, for ten builders); hysteresis tested with runs started from a tipped state and reported; pooling results restated against those runs and the unpooled X/s = 1 benchmark; the tension between the model's tipped-state margins and the measured margins stated in §§4.4, 6 and 7; Pahari–Canidio's window, figures and attribution corrected; a quotation from Zhang et al. replaced by a paraphrase; beaverbuild's move into BuilderNet (May 2025) added; EIP-7732's 60 per cent attestation condition added; Proposition 1's outputs and parameters cited correctly; arithmetic corrected; the script's labels corrected.*

*Corrected in place, 18 December 2026: §6's gain now carries the factor N/(N−1); §4.4 and §7 corrected on builder margins in Öz et al.'s data. See the errata.*
