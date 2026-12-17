---
title: "The Problem of Outside Truth"
subtitle: "How a ledger learns about the world, and which assumption breaks when it learns wrong"
series: "The Second Anthology"
part: "III. Markets and mechanisms"
number: 13
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (a catalogue of failures and a cost model), with a literature synthesis"
---

# The Problem of Outside Truth

*How a ledger learns about the world, and which assumption breaks when it learns wrong*

The Second Anthology · Paper 13 · v0.2 draft · 8 December 2026

---

## Abstract

A blockchain can check its own state and the signatures on what it is told. It cannot check whether what it is told is true. Every fact from outside, whether a price, a sports result, an election or a temperature, enters through an oracle: some party or mechanism whose word the ledger accepts. This paper sets out what ledgers can and cannot verify, surveys the main oracle designs (signed committees, pull feeds, prices read from on-chain markets, optimistic oracles with disputes and token-holder votes, trusted hardware and cryptographic proofs of web provenance), and then catalogues sixteen oracle failures from 2019 to 2026. Each failure is coded by the assumption that broke. The catalogue finds that the failures behind most of the money lost were not failures of attestation in the deep sense, where a reporter lied about the world. They were failures of taking a manipulable or unrepresentative number for the truth: either an attacker moved a market price or an on-chain value that a protocol read as its price (seven cases, about $240 million taken net of returns and reversals), or a single venue stood in for the whole market and diverged from it (two cases, including Binance's $283 million of compensation after 10 October 2025). Four more were failures of code and configuration. Only one case, a $7 million prediction market resolved by a token-holder vote, came from reporters deciding a fact wrongly, and one demonstrated break of trusted hardware has caused no recorded loss. A cost model explains why market-price failures dominate. Moving a constant-product pool's price by a factor k and holding it costs, for large moves, roughly in proportion to the square root of k, and if the attacker can unwind within one transaction it costs only fees; the borrowing power gained grows in proportion to k. So no oracle design can make an uncapped exposure safe. What protects a protocol is a cap on what can be borrowed against an asset, set against the depth of the market that prices it. The deep problem of outside truth remains, and is visible in the record, but most of the money has been lost on a shallower one.

## Plain-language summary

Smart contracts often need to know things about the world, such as the price of a token, who won a match, or whether a deal was signed. A blockchain cannot look outside itself, so it relies on "oracles": services or mechanisms that report outside facts. If an oracle is wrong, the contract acts on a falsehood, and money moves. This paper looks at sixteen cases where that happened and asks, in each, what went wrong. The answer is usually not that someone lied about the world. More often, a protocol read the price of a token from a small market that an attacker could push around cheaply, borrowed money was taken against the inflated price, and the attacker walked away. Sometimes a single exchange's price was taken as everyone's price when that exchange had briefly gone haywire. Sometimes the code reading the price had a bug. Only rarely did the people reporting a fact get it wrong on purpose. The paper shows with simple arithmetic why pushing a thin market is so profitable: the cost of moving a price grows much more slowly than the amount you can borrow against the moved price. The practical lesson is that protocols should limit how much can be borrowed against any asset, in line with how much real trading stands behind its price. No oracle, however well designed, can make an unlimited loan against a thin market safe.

## 1. The question

How does a ledger learn about the world, and when it learns wrong, which assumption has failed?

Paper 1 of this series argued that a public blockchain's distinctive guarantee is open admission: anyone can submit and verify. That guarantee covers what happens on the ledger. It says nothing about what happens off it. A lending protocol needs a price; a prediction market needs an outcome; an insurance contract needs a weather reading; a tokenised bond needs to know that a coupon was paid in the real world. Each of these facts arrives from outside and is accepted on someone's word. The series' third first principle states the limit plainly: a finite record can witness a violation but never an absence, and claims about the world are, for the ledger, declared rather than observed. This paper asks what that limit costs in practice.

The paper proceeds as follows. Section 2 states what a ledger can and cannot verify and defines terms. Section 3 surveys the literature and the main designs. Section 4 is the investigation: a catalogue of sixteen failures coded by assumption, and a cost model for the most common kind. Section 5 reads the results through the four lenses, and sections 6 to 9 give the synthesis, the strongest case against it, what would change it, and what is declined.

## 2. Background

### 2.1 What a ledger can verify

A blockchain can verify three kinds of thing for itself. It can verify its own state: balances, contract code, the history of transactions. It can verify computations on that state: that a transfer was authorised, that a sum was computed correctly. And it can verify signatures: that a message was signed by the holder of a given key. Everything a ledger knows about the outside world reaches it as a signed message, or as a transaction from some account, and so reduces to the third kind. The ledger can establish who said something and when. It cannot establish whether it was true.

Buterin put the point in 2014, in proposing a voting scheme for data feeds: "There is no inherent way cryptography can tell you whether the correct answer is 11′C, 17′C or 2725′C" [4]. Caldarelli's review calls this the oracle problem, quoting Curran's definition: "the security, authenticity, and trust conflict between third-party oracles and the trustless execution of smart contracts" [5]. However decentralised the ledger, a fact from outside is exactly as reliable as the party or process that supplied it.

The first anthology arrived at the same wall from a different direction. Its fifth volume, *What Cannot Be Helped*, found that each of the substrates it had proposed as a basis for value (agreement among models, thermodynamic order, dimensional integrity, capacity to act) failed at the same point: something had to vouch for the substrate, "a meter, an inspector, a certificate, a form; and every one of those is a place where the mechanism stops measuring and starts trusting" [31]. That volume located the wall at the attestation; this paper calls it the attestation wall, and asks how often failures actually happen at the wall, as against before it.

### 2.2 The parts of an oracle

Eskandari, Salehi, Gu and Clark break an oracle into a sequence of modules: a ground truth in the world; data sources that observe it (people, sensors, websites and application interfaces, or other smart contracts); data feeders that relay what sources say; a way of selecting feeders; aggregation of their reports (by median, mode, or a time-weighted average); and a dispute phase in which a report can be challenged [12]. Each module carries an assumption, and each assumption can fail. Their decomposition is the frame used for the catalogue in §4.

### 2.3 Terms used below

- **Oracle.** Any mechanism by which a fact from outside a ledger is accepted on it.
- **Source.** Where the fact is observed: an exchange's order book, a website, a sensor, a person.
- **Reporter.** The party that puts the observation on the ledger, often after signing it.
- **Aggregation.** Combining several reports into one, usually by taking the median.
- **Push and pull.** In a push oracle, reporters write updates to the ledger on a schedule or when the price moves enough. In a pull oracle, the application fetches a signed update and submits it with its own transaction.
- **Optimistic oracle.** An oracle that accepts a proposed answer unless someone disputes it within a set period, and settles disputes by a separate process.
- **Time-weighted average price (TWAP).** The average of a market's price over a window, used to make brief manipulation more expensive.
- **Depth.** The value that must be traded to move a market's price by a given amount. A thin market has little depth.
- **Loan-to-value (LTV).** The fraction of collateral's value that a lending protocol lets a borrower take out.

## 3. State of the art

### 3.1 Framings

Three framings recur in the literature. The first treats the oracle problem as one of **trust**: since the ledger cannot see the world, the question is whose word to accept, and the designer's task is to spread that trust across many independent parties [5, 12]. The second treats it as one of **incentives**: reporters should be paid for agreeing with each other, so that truth becomes a focal point. Buterin's SchellingCoin rewarded reporters whose answers fell between the 25th and 75th percentile, and conceded that an entity controlling more than half of the votes could set the answer to anything [4]. Augur extended the idea to a prediction-market platform whose token holders report outcomes and are penalised for disagreeing with the consensus [15]. Williams and Peterson gave conditions under which such mechanisms are incentive compatible for facts that are common knowledge after the event [30]. The third framing treats the problem as one of **provenance**: if the source is a website, cryptography can prove that the data came from that website without trusting a relay. Town Crier did so with trusted hardware [28]; DECO, without it, using zero-knowledge proofs over the web's transport security protocol, TLS [29].

All three framings agree that the ledger cannot escape the source. Spreading trust, paying for agreement and proving provenance each move the weak point; none removes it. A website proved to have said something has still only said it.

### 3.2 Designs in use

**Signed committees (push).** Chainlink's price feeds aggregate in three layers: data aggregators combine exchange prices, each node operator takes the median across several aggregators, and the network takes the median of node reports once enough have responded [7]. The assumption is that most reporters are honest and that their sources reflect the market.

**Pull feeds.** Pyth's model has the application fetch a signed update and submit it with its transaction, where it is verified on the spot [16]. The reporter's signature is checked by the ledger; the freshness and choice of update are the application's responsibility.

**Prices read from on-chain markets.** A protocol can read the price of a token directly from a decentralised exchange pool, either at the moment of use (spot) or as a time-weighted average. This needs no outside reporter at all, which is its appeal, but it makes the oracle exactly as strong as the pool. Mackinga, Nadahalli and Wattenhofer showed that time-weighted averages are cheaper to manipulate than was assumed, especially by an attacker who can produce two blocks in a row, which makes manipulation "orders of magnitude cheaper than previously known attacks" [14].

**Optimistic oracles.** UMA's oracle accepts a proposed answer, backed by a bond, unless someone disputes it within a challenge period. A dispute goes to a vote of UMA token stakers, who commit and reveal votes over about 48 hours; an outcome needs 65 per cent of staked tokens, and voters in the minority or who abstain are penalised. UMA's argument for security is that corrupting the vote would require so much stake that the token's subsequent fall would make the attack a loss [27].

**Delays.** MakerDAO's Oracle Security Module delays prices by one hour, so "that there is time to detect and react to an Oracle attack" [17]. A delay does not make a price true; it buys time for people to object.

**Trusted hardware.** A trusted execution environment (TEE) such as Intel's SGX runs code in an enclave whose memory the host cannot read, and can attest to what code it ran. Town Crier used SGX to fetch website data [28]. The assumption is the vendor's threat model. In September 2025, researchers at KU Leuven and the University of Birmingham showed that a memory interposer costing under $50 allows arbitrary reads of SGX enclave plaintext; the vendors responded that physical attacks are outside their products' threat models [11].

### 3.3 What is measured

Chainalysis counted 41 oracle-manipulation attacks in 2022, taking $386.2 million from decentralised-finance protocols [6]. TRM Labs counted 32 price-manipulation attacks in 2026 by the end of August, more than in any previous year, and estimated that price manipulation accounts for about one in eight hacks, against one in seventeen in 2022 [26]. Eskandari and colleagues' taxonomy lists the attacks by module [12]. What these sources do not do is classify failures by which assumption broke, in a way that separates manipulated markets, unrepresentative sources, faulty code, and dishonest reporting. That is the gap §4 addresses.

## 4. Investigation

### 4.1 Method

The catalogue includes sixteen cases from 2019 to 2026, chosen to cover each module of §2.2 and every major design of §3.2, and to include the largest cases reported by name. It is not a random sample. Cases are listed by date, with the one research demonstration last. Each case is coded by the first assumption in the chain from world to contract that failed:

- **A. The source reflects the world.** Either a source reported wrongly (A, source error), or an honest source reported a price that was true on that venue but not representative of the market (A, one venue for the market).
- **B. The source cannot be cheaply moved.** An attacker moved a market that the protocol read as its price.
- **C. The pipeline is correct.** The oracle's or the protocol's code or configuration processed a correct input wrongly, or accepted an unauthenticated one.
- **D. Reporters are honest.** The parties reporting a fact chose a false answer.
- **E. The hardware is sound.** The trusted hardware behind an attestation can be subverted.

Amounts are as reported by the cited sources, in nominal US dollars. They are not all the same kind of number: some are amounts taken net of returns, some are liquidations, some are compensation paid, and one is the size of a market. The script `code/13-outside-truth/oracles.py` holds the catalogue and totals amounts only within the same measure.

### 4.2 The catalogue

Table 1. Sixteen oracle failures, coded by the assumption that broke

| # | Date | Case | What happened | Amount | Assumption |
|---|---|---|---|---|---|
| I1 | Jun 2019 | Synthetix sKRW | One of the commercial price interfaces "began to intermittently report a price 1000x higher than the current rate for Korean Won"; because of an earlier outage only two sources were live, so their average was wrong. A trading bot made "over $1b in profit in less than an hour" and reversed the trades for a bug bounty [18]. | reversed | A (source error) |
| I2 | Feb 2020 | bZx (second attack) | A flash loan bought sUSD on Kyber and Uniswap, pushing its price above $2; the inflated sUSD was posted as collateral; about 2,388 ETH (about $645,000) taken [19]. | $0.65m | B |
| I3 | Oct 2020 | Harvest Finance | Repeated flash-loan manipulation of the Curve Y pool's prices let the attacker drain $33.8 million, of which $2.5 million was returned [20]. | $31.3m net | B |
| I4 | Nov 2020 | Compound DAI | DAI rose about 30 per cent on Coinbase Pro, the source of Compound's oracle, and $88.4 million of positions were liquidated [21]. | $88.4m liquidated | A (one venue) |
| I5 | Oct 2021 | Cream Finance | The attacker doubled the yUSD vault's price per share by sending its underlying tokens directly to the vault, then borrowed against the inflated yUSD; about $130 million taken [10]. | $130m | B |
| I6 | Apr 2022 | Inverse Finance | Trades in a thin SushiSwap pool, funded from 901 ETH withdrawn from Tornado Cash, pushed the time-weighted INV price to $20,926; a bug in one averaging window contributed; $15.6 million borrowed against it [13]. | $15.6m | B |
| I7 | May 2022 | Venus (LUNA) | The LUNA feed held at its minimum price of about $0.10 while LUNA traded at about $0.01; about $11 million borrowed against LUNA valued at the floor [25]. | $11m | C |
| I8 | Oct 2022 | Mango Markets | MNGO spiked about 300 per cent in ten minutes on thin venues that the protocol referenced; $112.2 million borrowed against the inflated position [3]; the community voted to let the attacker keep about $47 million and return $67 million [32]. Criminal convictions were vacated in May 2025 and the government has appealed [23, 35]. | ~$47m net ($112.2m borrowed) | B |
| I9 | Mar 2025 | Polymarket / UMA | A $7 million market on whether Ukraine would agree to a minerals deal resolved "yes" by token-holder vote before any agreement; Polymarket declined refunds because it "wasn't a market failure" [22]. | $7m market | D |
| I10 | Apr 2025 | KiloEx | The price could reportedly be set by anyone through a trusted forwarder that did not check the original caller; $7.5 million taken [8], all returned four days later for a 10 per cent bounty [33]. | $7.5m returned | C |
| I11 | Oct 2025 | Binance (USDe, wBETH, BNSOL) | Collateral priced on Binance's own markets; USDe fell below $0.66 on Binance, and Ethena's chief executive said that "a single venue was out of line"; Binance paid about $283 million in compensation and said it would add redemption prices to its index [2]. | $283m compensated | A (one venue) |
| I12 | Feb 2026 | Moonwell (cbETH) | A configuration read cbETH's value from the cbETH/ETH exchange rate without multiplying by the ether price, so cbETH was valued at about $1.12 instead of about $2,200; $1.78 million of bad debt [24]. | $1.78m bad debt | C |
| I13 | Jul 2026 | Bonzo Lend (Supra) | The oracle's verifier "accepted a manipulated SAUCE price carrying a zeroed signature"; about $9 million borrowed [9]. | $9m | C |
| I14 | Aug 2026 | Moonwell (MAMO) | An attacker "inflated the price of a thinly traded collateral token and borrowed against it"; about $8.7 million [34, 26]. | $8.7m | B |
| I15 | Aug 2026 | Tectonic | The thinly traded TONIC token (about $18,000 of trading the day before) was pushed about 100-fold in twenty minutes and borrowed against; about $75 million, of which about $68.7 million was reversed when the Cronos chain was halted and rolled back [26]. | ~$6.3m net ($75m gross) | B |
| I16 | Sep 2025 | Battering RAM (research) | A $50 memory interposer gives arbitrary reads of SGX enclave plaintext; no oracle loss recorded [11]. | none | E |

### 4.3 Findings

**F1. Most of the money was lost by taking a manipulable or unrepresentative number for the truth.** Ten of the sixteen cases (A and B) involve a price the protocol took from a market or from on-chain state. In seven (B), an attacker moved that price: in six by trading in a market, mostly thin ones, and in one (I5, Cream) by sending tokens to a vault so that its share price doubled. In two (I4, I11), a single venue's price, honestly reported, diverged from the wider market; in one (I1), a source simply erred. Among the cases measured as amounts taken (net of returns and reversals), the seven B cases account for $239.5 million of $259.5 million, about 92 per cent. The figure is sensitive to one case: Cream alone is $130 million, and the six market cases are $109.5 million. The two single-venue cases add $88.4 million of liquidations and $283 million of compensation. The two single-venue cases add $88.4 million of liquidations and $283 million of compensation. In none of these did a reporter lie about the world. The sources reported what had happened on them. What failed was the assumption that what happened on them was the price.

**F2. Code and configuration are the second source.** Four cases (C) failed in the pipeline: a floor that held a price far above the market (I7), a missing multiplication (I12), a price setter anyone could call (I10), and a verifier that accepted an unsigned price (I13). In two of these the data was right and the protocol read it wrong; in the other two, the oracle accepted input it should have rejected. They total about $20 million taken, plus $7.5 million returned and $1.78 million of bad debt.

**F3. The attestation wall appears, but rarely in the losses.** One case (I9) is a failure at the wall in the full sense: the mechanism worked as designed and produced a false answer, because the reporters were the source and they chose the answer. Its cost, measured as the market's size, was $7 million. One case (I16) shows that hardware attestation rests on a threat model that excludes a $50 attack; it has caused no recorded loss. The deep problem of outside truth is real and visible in the record, but in this catalogue it accounts for a small share of the money.

**F4. The final oracle is institutional.** In seven cases, the outcome was decided off the ledger, and in the others the loss simply stood. The Synthetix trades were reversed by agreement with the bot's owner [18]. KiloEx's funds and part of Harvest's were returned, in KiloEx's case for a bounty [33, 20]; most of Mango's was returned under a community vote that let the attacker keep about $47 million [32]. Binance compensated users from its own funds [2]. The Cronos chain halted and rolled back most of the Tectonic loss [26]. Mango's case went to a federal court, where the convictions were vacated in May 2025, the judge finding that prosecutors had not proved proper venue for two counts and acquitting on a third, wire-fraud, count [23]; prosecutors have appealed [35]. Polymarket declined to reverse its market [22]. When an oracle fails, the dispute phase of Eskandari's modules turns out, in practice, to be a company's discretion, a validator set's willingness to roll back, or a court.

**F5. The record shows failures, never safety.** The catalogue lists what went wrong. It cannot show that any other oracle is sound, because, by the series' third first principle, a finite record witnesses violations and never absences. It has no denominator: the many feeds that did not fail are not in it. §7 takes this up.

### 4.4 Why markets fail as oracles: a cost model

F1 needs explaining. Why do market prices fail so often and so expensively? A short model shows that the problem is structural.

Consider a token priced from a constant-product pool holding y dollars of a quote asset and an equal value of the token. Buying the token until its price is k times higher costs y(√k − 1) and yields tokens worth y(1 − 1/√k) at the original price. What the attack costs depends on whether the attacker can unwind before anyone else trades.

*Atomic attacks.* If the protocol reads the pool's spot price and the attacker can push the price, borrow, and sell back into the same pool within one transaction, the purchase is recovered on the way out and the cost is only the pool's fees, about 2f·y(√k − 1) for a fee f, plus any flash-loan fee. This is the bZx and Harvest pattern [19, 20], and it is why reading a spot price is now widely regarded as indefensible.

*Held attacks.* If the price must stay moved until a later block, because the protocol reads an average or because arbitrageurs restore the price before the attacker can sell, the attacker sells back at about the original price, and the round trip loses

cost(k) = y (√k + 1/√k − 2).

For a doubling (k = 2) that is 12 cents per dollar of depth; for a tenfold move, $1.48; for a hundredfold, $8.10 (`output.txt`, Part 2). The constant-product pricing formula behind these figures is the one analysed by Angeris and colleagues [1].

Now suppose a lending protocol reads the token's price from that pool, and lets borrowers take out a fraction λ (the loan-to-value) of collateral's value. An attacker posts collateral worth V at the fair price, pushes the price up by k, borrows λkV, and walks away from the collateral. The profit is λkV − V − cost(k).

**Proposition 1.** If the protocol does not cap the amount that can be borrowed against the token, and has enough lendable funds, then for any pool depth y, any loan-to-value λ > 0 and any collateral V > 0, a large enough manipulation is profitable, whether atomic or held.

*Proof.* The borrowing gained grows in proportion to k, while the held cost grows asymptotically in proportion to √k and the atomic cost exactly so. So λkV − V − y(√k + 1/√k − 2) is positive for all sufficiently large k. ∎

For held attacks the threshold can be small. With a loan-to-value of 0.75 and collateral equal to the pool's depth, a 1.4-fold move is enough; with collateral of a tenth of the depth and a loan-to-value of 0.5, about a 324-fold move is needed, which is extreme, but Tectonic's TONIC was moved about 100-fold [26]. The conclusion does not depend on the oracle's design: a time-weighted average raises the cost by requiring the price to be held, but the cost still grows more slowly than the borrowing gained, and Mackinga and colleagues show that holding it can be cheaper than assumed [14].

**What does protect a protocol is a cap.** If at most B dollars can be borrowed against the token, the attacker's profit is at most B − V − cost(k), and the attacker must choose k large enough that λkV reaches B. Maximising over k, the script finds the largest cap at which no held manipulation is profitable, as a multiple of the pool's quote-side depth (Table 2). For atomic attacks on a 0.30 per cent pool, the safe cap is about 1 per cent of depth or less (0.012 of depth at a loan-to-value of 0.5, 0.005 at 0.9), which is to say that a spot price read within one transaction cannot safely support meaningful lending at all.

Table 2. Largest safe borrow cap against a token priced from a single constant-product pool, for held attacks. The last column gives the price multiple the best attack uses when the cap is set 5 per cent above the safe level.

| Loan-to-value | Safe cap (multiple of quote-side depth) | Best attack at a cap 5% above (price multiple) |
|---|---|---|
| 0.50 | 0.93 | 3.2 |
| 0.65 | 0.52 | 2.1 |
| 0.75 | 0.33 | 1.7 |
| 0.90 | 0.11 | 1.2 |

Two features matter. The safe cap falls steeply with the loan-to-value: generous lending against a token is affordable only if its market is deep. And the safe cap is a property of the market's depth and the protocol's terms, not of the oracle. The oracle reports the pool's price faithfully in every case; the failure is in lending more against that price than the pool's depth can defend.

The model is conservative in one direction and generous in another. It ignores the fact that the tokens bought while pushing the price could themselves be posted as collateral, which makes attacks cheaper; and it ignores arbitrageurs who push the price back, and other pools that trade the same token, which make attacks dearer. It omits fees and the time over which an average is taken. It is meant to show the shape of the problem, not to set caps for a real protocol.

The model applies, with changes, to the single-venue cases. In I4 and I11 no attacker was needed: a venue whose depth was small relative to the value it priced moved for its own reasons, and the protocols that read it acted on the move. The remedy Binance announced, adding redemption prices to its index, is a way of adding a second, deeper source [2].

### 4.5 Reading the catalogue by design

Set against the designs of §3.2, the catalogue says something about each:

- **On-chain market oracles** (spot or time-weighted), and prices computed from other on-chain state such as a vault's share price, carry the B failures directly. They need no reporter, so they cannot fail by reporter dishonesty; they fail instead by the cost of moving the market.
- **Single-source and exchange-internal oracles** carry the A failures. An honest source is not enough if it is unrepresentative.
- **Signed committees** appear in the catalogue through configuration (I7, I12) rather than reporter dishonesty. In I7 the floor was a deliberate design choice whose effect at the extreme was to stop reporting the market. In I12 the feeds were correct; the protocol combined them wrongly.
- **Pull oracles** move verification to the application, and I13 shows what follows when the verifier is wrong.
- **Optimistic oracles with token votes** carry the D failure. The mechanism worked as designed; the voters were the source.
- **Trusted hardware** carries the E risk, which has been demonstrated but not, in this catalogue, exploited.

## 5. The four lenses

### 5.1 Technical

On a technical reading, every oracle design relocates the trust it cannot remove. Committees move it to the majority of reporters and their sources; pull feeds to the application's verifier; market oracles to the market's depth; optimistic oracles to the token holders who vote on disputes; trusted hardware to the chip vendor; cryptographic provenance to the website that served the data. The catalogue suggests that the relocation most often fails at the least visible step: the protocol's own reading of the oracle, its configuration, and the market it chose as its source. Defences that work in the record are unglamorous: several sources rather than two (I1), sanity bounds on how far a price can move between updates, refusing collateral whose market is thin, and caps (§4.4). Delays such as Maker's one-hour module do not make a price true, but convert the impossibility of verifying it into a window in which people can object [17].

### 5.2 Economic

The economic reading is the cost model. An oracle's security is a comparison between the cost of corrupting it and the profit from doing so; UMA states its own security in exactly these terms [27]. For an oracle that reads a market, the cost of corruption is the cost of moving the market, which is bounded by the market's depth; the profit from corruption is what the protocol lets the attacker take, which the protocol controls. Proposition 1 says that if the protocol does not bound the profit, no depth is enough. The B failures in the catalogue are, in these terms, protocols that let the profit from corruption grow past the cost. The pattern matches paper 3 of this series, which found that the security a blockchain buys must be compared with the value it secures: here the security is bought by liquidity providers, often without knowing that they are providing it.

### 5.3 Institutional

The institutional reading is F4. When an oracle fails, the remedy, where there was one, has been off-chain: negotiation, bounties, corporate compensation, a validator-coordinated rollback, a criminal prosecution. Each is a party outside the protocol acting as the final judge of what was true and what is owed. The Mango prosecution shows how unsettled that judgement is. The jury convicted; the judge vacated the convictions, on venue for two counts and, for the wire-fraud count, finding the conduct outside the statute's reach since the platform had no rules against borrowing [23]. Whether manipulating an oracle is theft, fraud or a permitted trade remains unresolved in US law: the government's appeal of the May 2025 ruling was pending in January 2026 [35]. The Polymarket case shows the reverse: a resolution widely regarded as false that no institution reversed [22]. A protocol that relies on an oracle is relying, at the last step, on whoever will intervene when the oracle is wrong, and should say who that is.

### 5.4 Human

The human reading is about questions. Prices are the easy case: they are numbers, observed continuously, and many parties see them. Most facts people want on a ledger are not like that. "Has Ukraine agreed to the deal?" required a judgement about what counts as agreement, and the voters made one that many participants disputed [22]. Insurance, supply-chain and credential applications all depend on facts reported by people or by sensors that people install and maintain. Williams and Peterson's conditions hold for facts that are common knowledge after the event [30]; most of the world's facts are neither common nor known by everyone. Here the attestation wall is the whole problem, and no catalogue of price exploits measures it.

## 6. Synthesis

A ledger can verify who said something, never whether it is true. Every oracle design moves that limit to a different party; none removes it. Among sixteen catalogued failures, the deep form of the problem (a reporter deciding a fact falsely) appears in one case, a $7 million market, and a demonstrated break of trusted hardware has caused none. Most of the money was lost on a shallower problem: protocols that treated a market price or a manipulable on-chain value as the truth, and lent against it more than the market's depth could defend. A simple model shows why this is structural. Moving a price costs in proportion to the square root of the move, and the borrowing gained grows in proportion to the move, so without a cap any exposure is attackable. Code and configuration errors are the second source of loss. And when an oracle fails, the final judgement has been made off the ledger, by companies, validators and courts.

For builders the advice follows. Choose sources whose depth exceeds what you secure with them, not merely sources that are decentralised. Cap what can be borrowed against any asset in line with the depth of its market. Read several deep sources rather than one, and bound how far a price can move between updates. Test the configuration that combines feeds, because the feeds may be right and the combination wrong. And say who decides when the oracle is wrong, because someone will.

Confidence in Proposition 1 is high: it is a comparison of growth rates. Confidence in the catalogue's facts is moderate to high: each case rests on one or two reports, mostly from the crypto press and the projects themselves. Confidence in F1 as a general statement is moderate: the catalogue is not a random sample, and its largest single-venue case dominates one of the measures.

## 7. The strongest case against

**The argument.** The catalogue is a collection of failures with no denominator. Decentralised price feeds serve thousands of protocols and settle very large values every day without incident; a list of sixteen failures says nothing about how often oracles fail. Worse, most of the B cases are not oracle failures at all: the oracle reported the market price correctly, and the protocol made a bad lending decision. Calling them oracle failures inflates the problem and then claims to have found that it is shallow. Meanwhile, the deep problem is underrepresented by construction, since a false fact that nobody contests never appears in any record: a manipulated sensor reading or a bribed reporter that is never caught produces no incident report.

**The answer.** The first point is correct, and F5 says so. The catalogue claims nothing about frequency, only about which assumption broke in the failures that are known. The second point is largely accepted, and is the paper's thesis restated. The B cases are oracle failures in the sense that matters to a builder, since a protocol acted on a false belief about the value of its collateral, but the falsehood came from the protocol's choice of source and its lending terms, not from the reporter. That is the distinction F1 draws. The third point is the strongest. A failure of attestation that goes undetected leaves no trace, so the catalogue undercounts D and E by an unknown amount. That is the series' third principle again: the record witnesses only what is caught.

**What is conceded.** The catalogue cannot show that attestation failures are rare, only that they are rare among the failures that were detected and reported. The shallow problem is where the reported money went; the deep problem may be where the unreported money goes.

## 8. What would change the conclusion

- **A large loss from reporter dishonesty in a committee or vote**, comparable in size to the market-manipulation cases. That would weaken F1 and F3.
- **A real-world asset failure**: a tokenised bond, commodity or property claim whose off-chain fact (a payment, a delivery, a title) was misreported on chain at scale. That would move the deep problem into the losses.
- **An exploited break of trusted hardware** in a live oracle.
- **A protocol that lends without caps against a thin market and suffers no manipulation** over a long period, under adversarial attention. That would count against Proposition 1's practical force, though not against the proposition.
- **A settled legal rule** that oracle manipulation is or is not fraud, which would change F4's institutional picture.

## 9. What is declined

- **A frequency estimate.** The catalogue has no denominator and claims none.
- **A ranking of oracle providers.** Designs are discussed; providers are not compared.
- **Precise caps for any protocol.** Table 2 comes from a single-pool, single-block model and shows a shape, not a parameter.
- **A legal view** on whether any catalogued attack was a crime.
- **A complete list.** Many smaller incidents, and many oracles that never failed, are omitted.

---

## Related papers in this series

Paper 1 (*What a Blockchain Is For*) sets out what a ledger can guarantee. Paper 3 (*Who Pays for Security*) compares security bought with value secured, the comparison §5.2 applies to oracles. Paper 7 (*The Unit of Account and Its Failure*) studies the consistency of prices that oracles report. Paper 12 (*Contagion in Composable Finance*) follows how an oracle failure travels through dependent protocols. Paper 14 (*Markets That Predict*) examines the prediction markets whose resolution depends on oracles such as UMA's. Paper 31 (*What Trust Is*) treats the general question of whose word to accept.

## Appendix A. Coding rules

- A case is coded by the first assumption, in the order world → source → market depth → pipeline → reporters → hardware, whose failure was necessary for the loss.
- **A (source error)** if a source reported a value that was false on its own terms.
- **A (one venue)** if a source reported a value that was true on its venue, without an identified attacker, and the venue diverged from the wider market.
- **B** if an identified attacker moved a market whose price the protocol used, directly or through an average, or moved on-chain state from which the protocol computed a price, such as a vault's share price (I5). Where a code defect contributed (I6), the case is coded B if the manipulation was necessary in any case.
- **C** if the oracle's or protocol's code or configuration turned correct inputs into a wrong value, or accepted an input it should have rejected.
- **D** if the reporters chose an answer contrary to the fact as most observers understood it.
- **E** if the integrity of trusted hardware was broken.
- Amounts are taken as reported, net of returned funds where the source gives them, and labelled by measure. Cases with mixed causes (I1: a source error that two-source aggregation failed to catch) are coded by the first failure.

## Appendix B. The cost model

For a pool with reserves x of the token and y of the quote asset, price p = y/x and invariant xy = K. Raising the price to kp requires reserves x/√k and y√k, so the attacker pays y(√k − 1) and receives x(1 − 1/√k) tokens, worth y(1 − 1/√k) at the original price. The difference, y(√k + 1/√k − 2), is the cost of the move if the tokens are later sold at the original price. With a borrow cap B, collateral V and loan-to-value λ, the attacker sets V = B/(λk), and the profit B − B/(λk) − y(√k + 1/√k − 2) is maximised over k on a grid; the safe cap is found by bisection. Fees, other pools, arbitrage and the reuse of purchased tokens as collateral are omitted in the held case. In the atomic case, the cost is taken as 2f·y(√k − 1), fees paid on about y(√k − 1) of value each way.

## Claim status summary

| Claim | Status |
|---|---|
| A ledger verifies signatures, not truth (§2.1) | established [4, 5, 12] |
| The designs and their assumptions (§3.2) | established from documentation [7, 11, 14, 16, 17, 27, 28, 29] |
| The sixteen cases (Table 1) | established from reports, one or two sources each |
| The coding of each case | judgement under Appendix A |
| F1: most money lost by taking a manipulable or unrepresentative number as truth | measured in the catalogue; sensitive to one case; not a frequency claim |
| F2: code and configuration second | measured in the catalogue |
| F3: attestation failures rare among reported losses | measured in the catalogue; undercounted by construction (§7) |
| F4: the final oracle is institutional | established for the cases; general claim a judgement |
| Proposition 1: uncapped exposure is always attackable | derived |
| Table 2 and the atomic safe caps | derived from a stated model |

## References

[1] Angeris, G., Kao, H.-T., Chiang, R., Noyes, C. and Chitra, T. (2019). An analysis of Uniswap markets. arXiv:1911.03380. https://arxiv.org/abs/1911.03380

[2] The Block (2025). Binance pays $283 million in compensation following Friday's depegs, covering user losses. 12 October 2025. https://www.theblock.co/news/markets/2025-10-12-binance-pays-283-million-in-compensation-following-fridays-depegs-covering-user-losses-374295

[3] Blockworks (2022). Mango Markets mangled by oracle manipulation for $112M. October 2022. https://blockworks.co/news/mango-markets-mangled-by-oracle-manipulation-for-112m

[4] Buterin, V. (2014). SchellingCoin: a minimal-trust universal data feed. *Ethereum Foundation Blog*, 28 March 2014. https://blog.ethereum.org/2014/03/28/schellingcoin-a-minimal-trust-universal-data-feed

[5] Caldarelli, G. (2020). Understanding the blockchain oracle problem: a call for action. *Information*, 11(11), 509. doi:10.3390/info11110509

[6] The Daily Hodl (2023). Crypto hackers stole $386,200,000 from DeFi protocols via oracle manipulation attacks in 2022: Chainalysis. 10 March 2023. https://dailyhodl.com/2023/03/10/crypto-hackers-stole-386200000-from-defi-protocols-via-oracle-manipulation-attacks-in-2022-chainalysis/

[7] Chainlink. The 3 levels of data aggregation in Chainlink price feeds. Chainlink blog. https://chain.link/blog/levels-of-data-aggregation-in-chainlink-price-feeds

[8] Cointelegraph (2025). KiloEx exploited: attacker used price oracle in $7.5 million hack. 15 April 2025. https://cointelegraph.com/news/kiloex-exploited-attacker-used-price-oracle-7-5-million

[9] Cointelegraph (2026). Bonzo Lend reports $9M oracle exploit on Hedera. 11 July 2026. https://cointelegraph.com/news/bonzo-lend-9m-oracle-exploit-hedera

[10] C.R.E.A.M. Finance (2021). Post-mortem: exploit Oct 27. https://medium.com/cream-finance/post-mortem-exploit-oct-27-507b12bb6f8e

[11] The Hacker News (2025). $50 Battering RAM attack breaks Intel and AMD cloud security protections. 30 September 2025 (research by J. De Meulemeester, D. Oswald, I. Verbauwhede and J. Van Bulck). https://thehackernews.com/2025/10/50-battering-ram-attack-breaks-intel.html

[12] Eskandari, S., Salehi, M., Gu, W. C. and Clark, J. (2021). SoK: oracles from the ground truth to market manipulation. *Proceedings of the 3rd ACM Conference on Advances in Financial Technologies (AFT '21)*. https://arxiv.org/abs/2106.00667

[13] Inverse Finance (2022). INV price manipulation incident. https://inverse.finance/blog/posts/en-US/inv-price-manipulation-incident

[14] Mackinga, T., Nadahalli, T. and Wattenhofer, R. (2022). TWAP oracle attacks: easier done than said? *IEEE International Conference on Blockchain and Cryptocurrency (ICBC 2022)*. https://eprint.iacr.org/2022/445

[15] Peterson, J., Krug, J., Zoltu, M., Williams, A. K. and Alexander, S. (2015, revised 2020). Augur: a decentralized oracle and prediction market platform. arXiv:1501.01042. https://arxiv.org/abs/1501.01042

[16] Pyth Network. Why update prices. Developer documentation (accessed 8 December 2026). https://docs.pyth.network/price-feeds/core/why-update-prices

[17] Sky (formerly MakerDAO). OSM (Oracle Security Module). Developer documentation (accessed 8 December 2026). https://developers.skyeco.com/protocol/core/osm

[18] Synthetix (2019). Response to oracle incident. Synthetix blog, June 2019. https://blog.synthetix.io/response-to-oracle-incident/

[19] The Block (2020). bZx attacked again, $645K in ETH estimated to be lost. 18 February 2020. https://www.theblock.co/post/56207/bzx-exploit-flash-loan

[20] The Block (2020). DeFi protocol Harvest Finance exploited, attacker drained $33.8M and then returned $2.5M. 26 October 2020. https://www.theblock.co/post/82292/defi-protocol-harvest-finance-exploited

[21] The Block (2020). DAI price increase led to a massive $88 million worth of liquidations at DeFi protocol Compound. 26 November 2020. https://www.theblock.co/news/defi/2020-11-26-dai-compound-dydx-liquidations-defi-85850

[22] The Block (2025). Polymarket says governance attack by UMA whale to hijack a bet's resolution is "unprecedented". 26 March 2025. https://www.theblock.co/post/348171

[23] The Block (2025). U.S. judge overturns fraud convictions of Mango Markets exploiter Eisenberg, determining improper venue. 24 May 2025. https://www.theblock.co/post/355666

[24] The Block (2026). DeFi lending protocol Moonwell hit with $1.8 million bad debt after oracle misconfiguration. 18 February 2026. https://www.theblock.co/post/390302/defi-lending-protocol-moonwell-hit-with-1-8-million-bad-debt-after-oracle-misconfiguration

[25] The Record (2022). Collapse of Luna cryptocurrency leads to $11 million exploit on Venus Protocol. May 2022. https://therecord.media/collapse-of-luna-cryptocurrency-leads-to-11-million-exploit-on-venus-protocol/

[26] TRM Labs (2026). Number of price-manipulation attacks hits all-time high as USD 75 million is stolen from Tectonic. 31 August 2026. https://www.trmlabs.com/resources/blog/number-of-price-manipulation-attacks-hits-all-time-high-as-usd-75-million-is-stolen-from-tectonic

[27] UMA. How does UMA's oracle work? Documentation (accessed 8 December 2026). https://docs.uma.xyz/protocol-overview/how-does-umas-oracle-work

[28] Zhang, F., Cecchetti, E., Croman, K., Juels, A. and Shi, E. (2016). Town Crier: an authenticated data feed for smart contracts. *Proceedings of the 2016 ACM SIGSAC Conference on Computer and Communications Security (CCS '16)*. https://eprint.iacr.org/2016/168

[29] Zhang, F., Maram, D., Malvai, H., Goldfeder, S. and Juels, A. (2020). DECO: liberating web data using decentralized oracles for TLS. *Proceedings of the 2020 ACM SIGSAC Conference on Computer and Communications Security (CCS '20)*. https://arxiv.org/abs/1909.00938

[30] Williams, A. K. and Peterson, J. (2019). Decentralized common knowledge oracles. *Ledger*, 4. doi:10.5195/ledger.2019.166

[31] *What Cannot Be Helped* (2026). Derivation of Value, Volume V, first anthology. `anthology-2/dov-papers/what-cannot-be-helped.md`.

[32] The Block (2022). Mango Markets exploiter comes clean, claims all actions were legal. 15 October 2022. https://www.theblock.co/news/regulation/2022-10-15-mango-markets-exploiter-comes-clean-claims-all-actions-were-legal-177424

[33] CryptoSlate (2025). KiloEx recovers $7.5M after promising attacker 10% bounty. 18 April 2025. https://cryptoslate.com/kiloex-recovers-7-5m-after-promising-attacker-10-bounty/

[34] The Defiant (2026). Moonwell loses $8.7 million to MAMO price manipulation on Base. 27 August 2026. https://thedefiant.io/news/hacks/moonwell-loses-8-7-million-to-mamo-price-manipulation-on-base

[35] DL News (2026). Prosecutors appeal acquittal of Mango Markets exploiter Avraham Eisenberg. 7 January 2026. https://dlnews.com/articles/defi/prosecutors-appeal-acquittal-of-mango-markets-exploiter

---

*The Problem of Outside Truth, v0.2 draft, 8 December 2026. v0.2 applies the cold read and reference audit: Mango and Tectonic counted net of returns and reversals, so the B total falls from $373m to $240m (92 per cent of amounts taken) and its sensitivity to Cream is stated; Cream's share-price manipulation brought explicitly within B; the cost model split into atomic attacks (fees only) and held attacks; F4 counted (seven cases); sources added for the Mango return, the KiloEx recovery, the Moonwell MAMO mechanism and the pending Mango appeal; the Inverse funding detail and the first anthology's substrates corrected. Corrections will be made in place and logged in the series errata.*
