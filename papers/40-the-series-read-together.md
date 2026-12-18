---
title: "The Series Read Together"
subtitle: "What thirty-nine papers on ledgers, money, mechanisms, security, institutions and their wider field found when read as one body of work, and where they disagree"
series: "Second Anthology, Part VII: Synthesis"
paper: 40
version: "v0.2"
date: 2026-12-09
status: "draft, reviewed"
license: "CC BY 4.0"
---

# The Series Read Together

## Abstract

This series set out to examine blockchains and the systems built on them from first principles, in thirty-nine self-contained papers, each asking one question, investigating it with data, models or a structured reading of the literature, and stating the status of every claim. This closing paper reads the thirty-nine as one body of work. It is the only paper allowed to cite the others, and it restates the evidence for each claim it draws from them, so it can be read without them. It does three things. First, it codes where each paper's headline result binds: inside the protocol (consensus, contract code or an on-chain mechanism), at the boundary between the ledger and the world (custodians, issuers, oracles, bridges, keys, attestations), or outside it (law, demand, institutions, people, physics). On the author's codes, 8 of 39 headline results bind inside the protocol, 15 at the boundary and 16 outside. Twenty-one of the codes are judgement calls. Across all 2,097,152 ways of moving each of them to its stated alternative, the inside count ranges from 2 to 18 and never reaches half. Second, it finds six results that recur across papers that were written separately: (S1) ledgers keep their entries and lose money at their edges; (S2) independence, not the number of parties, sets the risk of any arrangement that spreads trust; (S3) what protects is a bound on exposure of the form flow times time to react, set outside the thing being protected; (S4) a guarantee paid in the system's own token is a bet on the system's growth, and the stable unit is borrowed from outside; (S5) security becomes a bond only where a violation leaves evidence that someone can punish; and (S6) the systems delivered what code can enforce among willing participants, while hubs and institutions returned wherever coordination was needed. Third, it audits the series itself: of 532 rows in the thirty-nine claim tables, about half rest on outside work, a quarter are derived and an eighth are measured; every paper needed corrections after its cold read, most often because a claim was stated more widely than its evidence; and five figures shared between papers agree to within 2 per cent. It names five places where papers pull against each other, and the one gap in the series' foundations that later papers exposed: the first paper's list of what a blockchain guarantees left out atomic settlement of several claims at once, which lets real-time gross settlement run on about as much liquidity as netting (paper 26) and which papers 12 and 26 together show is both a large benefit and a channel of contagion.

## Plain-language summary

Over thirty-nine papers this series looked at what blockchains are for, how they agree, who pays for their security, what money on them is, how their markets work, how they fail, how law treats them, and what they have done for games, art, science, identity and archives. Read one at a time, each paper answers its own question. Read together, they say something none says alone.

The clearest pattern is about where things go wrong. The core of a well-run public blockchain, the part that orders transactions and checks that each one follows the rules, has held up. The money has been lost where the chain meets the rest of the world: at the custodians who hold keys, the committees that run bridges, the price feeds that tell a lending protocol what collateral is worth, the companies that host the picture an NFT points to, the registries that certify a carbon credit. A chain can keep a perfect record of a claim and still have no idea whether the claim is true.

The second pattern is about what protects people. Spreading trust across many parties helps only when those parties are truly independent, and in practice they often are not: five of nine bridge keys held by one firm, two mining pools finding nearly half of Bitcoin's blocks. What reliably limits harm is a cap on how much can leave in a given time, enforced by something the attacker does not control.

The third is about value. Systems that pay for their own guarantees in their own token, from games to storage endowments to networks of hotspots, work while the token rises and fail when it falls. Almost everything on chain still measures value in US dollars.

The series also checked itself. Every paper was read cold by a fresh reviewer, and every one needed corrections, most often because it claimed more than its evidence showed. That is a reason to trust the corrected papers more, and a reason to expect that errors remain.

## 1. The question

What did the series find, taken as a whole? A collection of papers can be read as a reference work, consulted one topic at a time. This paper asks whether the thirty-nine also support conclusions that cross topics: results that recur in papers written separately, about systems that have little to do with one another, and that would not be visible from any one paper. It also asks where the papers disagree, what the series' own record of claims and corrections shows about how far its conclusions can be trusted, and what it has left open.

The plan for the series [23, §4] described this paper as "written last, the only paper allowed to cite the series, and still written so that every claim it makes is restated with its evidence." That rule shapes what follows. Where a result comes from an earlier paper, this paper states the result, the figure behind it and how it was obtained, and names the paper so a reader can check the details. It does not treat an earlier paper's conclusion as evidence on its own.

## 2. Background: what the series was built to do

The series was organised around seven first principles, each stated as a question to put to any system [23, §2]:

- **P1. A ledger is an agreement among parties who do not trust each other.** Who must agree, on what, and what does disagreement cost? [1, 2, 3, 18]
- **P2. Every guarantee is paid for by someone.** What secures this, who pays, and what happens when the payer stops? [4, 5]
- **P3. A finite record can witness a violation, never an absence.** Which claims are observable, and which are declared? [6]
- **P4. Behaviour follows incentives at equilibrium, not designers' intentions.** Who can deviate profitably, and what stops them? [7, 8]
- **P5. Identity is cheap and uniqueness is expensive.** What does this assume about one person, one key, one vote? [9]
- **P6. Information arrives in order, and order is power.** Who sees what, when, and who decides the order? [10]
- **P7. Every system sits inside law, energy, institutions and people.** Who outside the protocol is affected, and what outside the protocol does it depend on? [11, 12, 13]

Each paper was read through four lenses: technical, economic, institutional, and human and ecological. Each had to stand alone, cite at least fifteen verified outside sources, carry a table giving every substantive claim one of five statuses (established from outside work, derived in the paper, measured from stated data by a stated method, conjectured on a stated hypothesis, or the author's judgement), and pass a cold read and reference audit by a reviewer who had not seen it before. The corrections from those reads are collected in the series errata.

The series followed an earlier anthology by the same project. That anthology attacked one rule from many angles and built its support mostly from its own papers. This series was designed the other way round: seven questions, each tested against outside work, with the earlier anthology named where natural but never used as support. P2 is the earlier anthology's central rule, kept here as one question among seven. As Section 4.3 shows, it ended up carrying more headline results than any other principle, which is some outside confirmation of the earlier work's emphasis, though not of its internal arguments, which this series did not test.

## 3. State of the art: syntheses of the field

Broad syntheses of blockchain research exist, and the series' conclusions should be set against them. Bonneau and colleagues' 2015 systematisation of Bitcoin research [14] separated the consensus protocol, which it found remarkably robust in practice despite the lack of a full theory, from the many layers around it, and flagged incentive questions (mining pools, selfish mining, fees once the subsidy ends) as the open problems. Werner and colleagues' systematisation of decentralised finance [15] distinguished technical security from economic security and found the latter, including oracle manipulation and governance attacks, less well understood. Budish [4] argued that proof-of-work security is a flow that must be paid continuously and is bounded by the value at stake, and Catalini and Gans [5] that blockchains lower two costs, verification and networking, without removing the need for outside institutions where verification of off-chain facts is concerned. The Bank for International Settlements' 2025 Annual Economic Report [16] judged stablecoins weak on three tests it set for sound money (singleness, elasticity and integrity) and argued that tokenisation's value lies in a unified ledger operated by public and regulated institutions. De Filippi and Wright [13] and Lessig [12] framed the legal question as one of code and law regulating each other rather than one replacing the other.

The series agrees with much of this and was written to test it rather than to repeat it. What a series of thirty-nine separate investigations can add is breadth with a consistent method: the same questions asked of payments and art, oracles and archives, and the same claim discipline applied to each. Whether the patterns that emerge are real or an artefact of the author's framing is the main threat to this paper, and Sections 4 and 7 address it.

## 4. Investigation: reading the series as data

### 4.1 Method

Each paper's headline result was taken from its abstract and synthesis section and coded on two questions.

*Where does it bind?* A result is coded **I** (inside) if the constraint or failure it identifies lies in the protocol itself: consensus, contract code, or a mechanism that runs on chain. It is coded **B** (boundary) if it lies where the ledger meets the world: a custodian, an issuer, an oracle, a bridge's verifiers, a key holder, an attestation, a pointer to off-chain data. It is coded **O** (outside) if it lies beyond the ledger altogether: law, demand, institutions, human behaviour or physics.

*Which principle carries it?* Each result is assigned the one principle among P1 to P7 whose question it most directly answers.

Both codes are the author's judgement. Where a result could reasonably be coded either of two ways on location, the code is marked borderline and its alternative recorded. A script enumerates every combination of borderline codes (Appendix A). Table 1 gives every code.

**Table 1. Each paper's headline result, where it binds, and the principle that carries it.** Alternatives for borderline codes in brackets. Symbols are those of the source papers: γ is restakers' attack-cost margin (an attack costs at least 1 + γ times its gain); c·τ and D·τ are an outflow cap per unit time times the time to respond; e·λ·w is e times deposit rate times mean waiting time; f/(s−ρ) is a fixed fee over the fee share allowed less the proportional fee; l is loan-to-value; the security ratio is the annual security payment over the value secured.

| # | Paper | Headline result (restated) | Binds | P |
|---|---|---|---|---|
| 1 | What a Blockchain Is For | Only open admission with rule enforcement among unadmitted parties cannot be had more cheaply; in ten systems, permissioned projects' fates were set by coordination, regulation or data quality | O | P1 |
| 2 | Agreement and Its Price | The decisive design choice is whether a safety violation leaves punishable evidence; Ethereum's bond about $21.6bn, Bitcoin's flow about $0.91m an hour | I | P2 |
| 3 | Who Pays for Security | Users pay under 1% (Bitcoin) to 10% (Solana) of consensus security; $3.41bn stolen in 2025 above consensus, paid privately | B | P2 |
| 4 | One Person, One Key? | Uniqueness trades attacker cost against honest exclusion; biometric false flags grow about N times the per-comparison rate | B | P5 |
| 5 | What Money Is, for Builders | Native coins are accepted by convention on a public memory; stablecoins are credit money; 99.4% of fiat-backed stablecoin value is pegged to the dollar | O | P7 |
| 6 | Stablecoins After the Rules | Rules nearly remove reserve-quality runs only with a small buffer they do not require; bank-deposit reserves and closed redemption remain | B | P2 |
| 7 | Unit of Account and Its Failure | A hub that trades with every asset makes all inconsistency visible on triangles; the hub's fee sets the unit's resolution | I [B] | P4 |
| 8 | Monetary Policy by Code | Holding Bitcoin's security ratio after 2028 needs about 71 times today's fees; no coded change raised gross issuance against holders' expectations | I [O] | P2 |
| 9 | Public Money on Public Ledgers | No central-bank liability sits on a public chain; liquidity cost depends on where backing sits, 95 cents per euro for CBDC and deposit-backed stablecoin alike | O | P7 |
| 10 | The Order of Things | Builder markets tip to one builder when the gain from exclusive flow passes one; remedies must change flow, skill spread or feedback | I [B] | P6 |
| 11 | Pricing Blockspace | Below target the blob price is the reserve, not a market price; demand growth of about 2.3 times would hit a price cliff | I [O] | P4 |
| 12 | Contagion in Composable Finance | Liquidation spirals run away below a depth threshold; an oracle's choice moves where loss lands; looping multiplies exposure by 1/(1−l) | I [B] | P4 |
| 13 | The Problem of Outside Truth | Most oracle losses came from taking a manipulable number for the truth (about $240m net in seven cases); only a cap against depth protects | B | P3 |
| 14 | Markets That Predict | A price is a quantile of beliefs, not their mean; dependence shrinks the effective sample; volume is mostly sports | O [I] | P4 |
| 15 | Rollups and the Data Question | For all six largest rollups the binding trust is an instant upgrade path held by 5 to 11 signers; data availability is solved | B | P2 |
| 16 | Proofs Without Disclosure | Proving is cheap; the worst-case block and conjectured code bounds set the real limits; ceremonies plateau | I | P3 |
| 17 | Borrowed Security | A uniform shock causes no further loss below γ/(1+γ) and a jump above it; actual losses came via leveraged liquid tokens | I [B] | P2 |
| 18 | Crossing Between Chains | Single-party trust behind about 62% of $1.8bn net bridge losses; nominal thresholds mislead when custody is correlated | B | P2 |
| 19 | The Quantum Migration | Migration takes years of block space; absent owners force a freeze-or-steal decision that doing nothing also makes | O [I] | P7 |
| 20 | When Code Is the Contract | Losses moved from code to keys (code about 5% of 2026 losses); generic properties would catch most code bugs; containment bounds loss at c·τ | B [I] | P3 |
| 21 | Ruling a Protocol | Votes carry no penalty, so treasuries above about 1% of token value are worth raiding at median turnout; mobilisation and delay defend | O [I] | P4 |
| 22 | Code, Law and Jurisdiction | No liability for writing code alone; liability where service or profit met control or knowledge | O | P7 |
| 23 | Funding What Nobody Owns | Capped quadratic funding is a popularity rule; Sybils and collusion pushed rounds back to curated institutions | O [I] | P5 |
| 24 | Privacy on a Public Ledger | A mixer's effective set is about e·λ·w, set by traffic and patience; the question moved to who screens | O [I] | P6 |
| 25 | The Physical Footprint | Proof-of-work energy equals the share of revenue spent on power over its price; efficiency does not cut it | O [I] | P7 |
| 26 | Tokens for Things | The legal path from token to asset, not the chain, sets most risk; the off-chain register wins disagreements | B | P7 |
| 27 | Physical Networks on Ledgers | A reward for a physical claim is safe only below the cost of faking it plus penalty; self-dealing pays when rewards exceed the unreturned share | B | P3 |
| 28 | Machines That Pay | An agent reading untrusted text cannot be made safe by model defences; only external caps bound loss at D·τ | B [O] | P4 |
| 29 | Who Crypto Serves | The chain leg is about 0.4% of a 6.36% remittance cost; service largest where monetary regimes fail; harms fall on others | O [B] | P7 |
| 30 | The Ledger Before the Blockchain | Ten of thirteen historic ledger failures were at the boundary; the three inside ones were all on blockchains | B | P3 |
| 31 | What Trust Is | Only validity is trustless; trust moves to a few parties, such as two pools finding about 46% of blocks | B [I] | P2 |
| 32 | Owning the Digital | A token is only the first of four layers; royalties are bounded by rate times volume; permanence fails at the weakest layer | B | P7 |
| 33 | Social Networks Without Owners | Cheap layers decentralise and expensive ones (view, moderation) concentrate; exit possible but rare | O [B] | P2 |
| 34 | Credentials You Carry | Disclosure protects only when it leaves a crowd; plain formats link presentations; zero-knowledge removes both linkages | B [O] | P5 |
| 35 | Play, Ownership and Virtual Economies | With open exit and no outside money, players recover less than they pay in; wages need exponential growth | O | P2 |
| 36 | Paying Creators by the Minute | The rail sets the credit needed (f/(s−ρ)), not price granularity; bundling captures far more value than metering | O [I] | P4 |
| 37 | Science and Commons on Chain | Pools with redeemer's choice drag to the floor; per-artifact rewards attract spam; a record cannot add truth | B [I] | P3 |
| 38 | Keeping Records for a Century | A prepaid endowment is a bet on the unit it is held in; common-mode funding loss caps survival regardless of copies | O [B] | P2 |
| 39 | The Ideas Behind Web3 | Code-achievable ideas scored 0.71, institution-dependent ones 0.29; institutions took the code, not the politics | O | P7 |

### 4.2 Where the results bind

As coded, 8 of the 39 headline results bind inside the protocol (21 per cent), 15 at the boundary (38 per cent) and 16 outside (41 per cent). Twenty-one codes are borderline. Moving every combination of them to its stated alternative gives 2²¹ = 2,097,152 recodings. Across them the number binding inside ranges from 2 to 18, with a median of 10. In no recoding does it reach half; boundary and outside together hold between 54 and 95 per cent. The boundary count alone ranges from 10 to 22 (measured; Appendix A).

The inside results cluster in Parts I to IV, the papers on foundations, money, markets and scale, which were chosen because they study mechanisms. Part V (governance, institutions and people) and Part VI (the wider field) have no inside results at all. This is partly a consequence of topic choice, and Section 7 takes up whether it is only that.

Even among the inside results, several have an outside face. Paper 8's constraint is a ratio inside the protocol, but meeting it depends on fee demand. Paper 11's price is set by the protocol's controller, but the cliff it predicts depends on rollups' demand. Paper 7's hub is a property of the market graph, but the hub that matters in practice, the dollar stablecoin, is an issuer's liability. That is why each carries a borderline code.

### 4.3 Which principles carried the results

As coded, P2 (every guarantee is paid for by someone) carries 11 headline results, P7 (systems sit inside law, energy, institutions and people) 9, P4 (incentives at equilibrium) 7, P3 (a record witnesses violations, never absences) 6, P5 (uniqueness is expensive) 3, P6 (order is power) 2 and P1 (agreement among strangers) 1 (judgement; Table 1).

The most striking figure is the last. The principle that defines what a ledger is carried only one headline result, paper 1's. The others treat agreement as achieved and ask what it costs, what it relies on, or what it leaves undone. This fits the location result: the series found consensus to be the part of the system that works, and found its problems elsewhere. It also fits Bonneau and colleagues' 2015 assessment that Bitcoin's consensus worked better in practice than theory could then explain [14].

The assignment of one principle per paper is coarse. Most papers use several; paper 13, for example, rests on P3 (an oracle's report can be checked only for signatures, not truth) and P4 (manipulation pays when the borrowing power gained exceeds its cost). The count should be read as a rough indication of emphasis, not a measurement.

### 4.4 The series' own record

Two kinds of data about the series were produced by the series itself: its claim tables and its errata. A script parses both (Appendix A).

*Claim statuses.* The thirty-nine claim tables have 532 rows. Classifying each by the first status it names gives 264 established (49.6 per cent), 143 derived (26.9 per cent), 71 measured (13.3 per cent), 2 conjectured (0.4 per cent) and 43 judgement (8.1 per cent), with 9 rows (1.7 per cent) using other labels such as "calibrated", "identity" or "interpretation"; 21 rows name more than one status (measured). The mix changes across the series. In Part II (money) 45 per cent of claims are derived; in Part VI (the wider field) 72 per cent are established and 11 per cent derived, which reflects the Part VI papers' brief to synthesise literature.

Two features of this record matter. First, the "conjectured" status, which the plan provided for claims that would follow if a stated hypothesis held, was almost never used. Many results that depend on stated assumptions were labelled derived, with the assumption written into the claim ("derived, under identical costs"). That is defensible, since a derivation from stated assumptions is a derivation, but it means the table understates how much of the series is conditional. Second, judgement claims are a small share, about one in twelve. Most of the series' weight rests on outside sources and on its own algebra.

*Corrections.* Every one of the thirty-nine papers has an errata entry: the cold read and reference audit found something to correct in each (measured). A keyword screen of the entries, which is rough because one correction can match several families and a family can be missed, finds that 30 of 39 entries include a claim narrowed, made conditional or restated to fit its evidence; 28 include a correction to a proposition, bound, threshold or simulation; 19 include a fact that was stale or superseded by events; 18 include a corrected attribution or quotation; and 9 include a confusion of measures, such as gross with net or cumulative with annual. The commonest error was not a wrong number. It was a right number asked to carry more than it could.

By P3, this record witnesses errors that were found. It cannot show that none remain. A single cold reader per paper, working under a search cap, will miss some, and the papers' own figures are dated to late 2026 and will go stale.

### 4.5 Do the papers agree with each other?

Several figures appear in more than one paper, written at different times and from different sources. Five were checked. Bitcoin's security flow of about $0.91 million an hour (paper 2) times 8,760 hours is $7.97 billion a year, against paper 3's $8.0 billion (0.4 per cent apart). A third of Ethereum's 44.19 million staked ether at $1,466 is $21.59 billion, against the $21.6 billion used in papers 2, 3 and 25. Bitcoin's market value of about $970 billion on 7 December (paper 2) over about 20.12 million coins is $48,200 a coin, against $47,300 two days later (paper 31), a difference of 1.9 per cent that is within two days' price movement. The Kelp bridge loss of about $292 million is the same in papers 18 and 20, and USDC's March 2023 low of about 86 cents is the same in papers 5, 6 and 7; these two are read from the papers, not recomputed (the first three are measured). One shared figure disagrees: paper 2 implies an ether supply of about 124.9 million from a staking ratio, while paper 3 cites 122.25 million for the same week, about 2 per cent apart.

One cross-reference has gone stale. Paper 3, written on 8 December, said that $3.41 billion was stolen in 2025 at layers above consensus and that consensus had not been broken. Paper 20, written a day later, reported a theft of about $6.3 billion from Binance on 29 October 2026, attributed to attackers linked to North Korea, which it described as the largest theft on record. The later fact strengthens paper 3's point that the losses lie outside consensus, and a 2026 accounting would put it at the centre of that paper's comparison.

## 5. The four lenses read across the series

### 5.1 Technical

The technical record is better than the field's reputation. Consensus on the major chains has not been broken by a safety attack in the period studied (papers 2, 3, 31). Data availability for rollups, once their central open problem, is now secured by sampling on Ethereum for all six of the largest (paper 15). Proofs of whole blocks can be produced in seconds on one consumer graphics card (paper 16). The technical weak points the series found are of three kinds: the boundary components that connect a chain to anything else (bridges, oracles, upgrade keys; papers 13, 15, 18), the code of applications (paper 20), and assumptions that are conjectured rather than proven, such as the coding-theory conjecture behind most deployed hash-based proofs, whose strongest form was disproved in 2025 (paper 16), and the security of elliptic-curve signatures against a future quantum computer (paper 19).

### 5.2 Economic

The economic record is dominated by two quantities: who pays for a guarantee, and what is at risk if it fails. Users pay little of the consensus budget; holders pay most of it through issuance, and on proof-of-stake chains much of that is stakers paying themselves (paper 3). Security that rests on a token's price shrinks with the price (papers 8, 27, 38). Concentration recurs wherever there are economies of scale or feedback: in block building (paper 10), mining pools (paper 31), governance delegates (paper 21), social-protocol infrastructure (paper 33), and the dollar's role as unit (papers 5, 7). The mechanisms with the strongest theory, quadratic funding and token voting, ran into the cost of identity (papers 21, 23).

### 5.3 Institutional

Law did not go away. It narrowed its targets in the United States and widened them in the European Union over 2025 and 2026 (paper 22). It has not imposed liability for writing code alone, and has found it where a service or profit met control of the code or knowledge of illicit use (paper 22). Stablecoin rules in the EU, the US and the UK require (in the US, from 18 January 2027, will require) full backing, redemption at par and disclosure, and forbid interest (paper 6); issuers on public chains can freeze balances (paper 9). The largest institutional users of blockchain technology took the code and left the politics: banks issue tokens on public chains, central banks build on permissioned ledgers, and governments run credential wallets (papers 9, 26, 34, 39). Where a protocol's own governance had to make a decision, as in Compound's Proposal 289 (a 2024 vote that moved $24 million of tokens to a vehicle controlled by its proposers, withdrawn days later under a negotiated settlement), the social layer and its delays mattered more than the vote (paper 21).

### 5.4 Human and ecological

Who is served depends on what the local monetary and legal regime fails to provide: in Argentina in September 2023 the parallel exchange rate paid 129 per cent more than the official one, a gap that dwarfs any fee (paper 29). Harms fall on different people: in 2025 people aged 60 and over bore 39 per cent of the crypto-related losses reported to the FBI (paper 29), and about 93 per cent of blockchain game projects had effectively died after up to $15 billion of investment (paper 35). Bitcoin's electricity use rose from about 138 TWh to about 190 TWh a year between mid-2024 and December 2025 on the Cambridge surveys, while Ethereum's fell to under 10 GWh a year after the move to staking (paper 25). Privacy, where it matters most to people, is decided by traffic and law rather than cryptography (papers 24, 34).

## 6. Synthesis

Six results recur across papers that were written separately, on different systems, with different methods. Each is stated with the evidence the series found for it.

### S1. Ledgers keep their entries and lose money at their edges

In a convenience sample of thirteen well-documented ledger failures from a fourteenth-century Irish treasurer to FTX, ten occurred at the boundary between the record and the world: the record was internally consistent but claimed assets that did not exist (paper 30). The three failures inside the record were all on public blockchains, which secure their entries well but not perfectly. Tamper evidence itself is old; hash-chained timestamping was published in 1991 [19], and what blockchains added was tamper evidence with no trusted keeper. The modern record agrees. Of sixteen oracle failures, the ones behind most losses were not reporters lying about the world but protocols taking a manipulable or unrepresentative number for the truth (paper 13). Of twelve major bridge losses, $1.7 billion net, about 67 per cent came from cases in which a single party could authorise a withdrawal (paper 18). Contract code was about half of 2026's hack incidents but about 5 per cent of losses, which were dominated by stolen keys and compromised infrastructure (paper 20). Tokenised assets carry the risk of their legal path, not their chain, and in mirrored designs the off-chain register wins any disagreement (paper 26). A carbon token preserves its credit's claim faithfully, including the fact that, in a 2023 study of forest projects, only about 6 per cent of potential credits were linked to additional reductions (paper 37). An NFT's token survives while the pointer, licence and service around it fail (paper 32). Location spoofing and self-dealing broke reward schemes for physical networks where verification was weak (paper 27).

The location count in Section 4.2 is this result in summary form: in no recoding does more than 46 per cent of the series' headline results bind inside the protocol. The mechanism is P3. A ledger can verify signatures and its own state. It can witness that an entry was made, never that what the entry asserts is true, and every system that relies on what an entry asserts inherits the weakness of whoever made it.

### S2. Independence, not number

Spreading trust across many parties is the field's main defence, and the series repeatedly found that the count of parties misleads. Ronin required five of nine signatures, but one firm controlled five, so its effective threshold was one (paper 18). Breach risk is a common-mode term plus a binomial tail over independent custodians, so once custody is correlated, raising the nominal threshold buys almost nothing (paper 18). A trusted-setup ceremony's risk stops falling after a few dozen participants, because what remains is a flaw common to every contribution, as in Zcash's 2018 counterfeiting bug (paper 16). A record kept by many custodians who share a funding source is capped by the chance of a shock to that source: a 1 per cent annual chance caps century survival at 0.37 however many copies exist (paper 38). A shock that cuts every restaker's stake by the same fraction causes no further loss below a threshold and a jump to large losses above it, because correlation turns a multiplier into a cliff (paper 17, in the model of Durvasula and Roughgarden [20]). Across 54 DAOs in October 2026 the median number of delegates needed for a majority was 2 (paper 21). The two largest Bitcoin pools found about 46 per cent of blocks in the month to 8 December 2026, and two Ethereum staking entities held about 33.6 per cent of stake (paper 31). Bluesky's 4,283 independent data servers held about 98,000 accounts that had posted, a quarter of 1 per cent of its 41.4 million registered accounts (paper 33). Combining identity schemes by requiring all of them sums their costs and multiplies their exclusions; accepting any one prices a fake at the cheapest (paper 4).

The common structure is that the security of a k-of-n arrangement is set by the number of independent failure sources among the n, which is often one.

### S3. What protects is a bound on exposure, set outside the thing protected

A bound of the form flow times time appears in four papers on different subjects (20, 28, 18, 36), and three more (13, 6, 12) find a related protection: a limit set against something outside the component, such as market depth or a reserve buffer. A smart contract with an outflow cap of c per hour and a response time of τ hours loses at most c·τ (paper 20). An agent wallet with a rolling daily cap D enforced by the wallet and detection within τ days loses at most D·τ, and the best cap is a newsvendor quantile of legitimate spending (paper 28). An intent-based bridge exposes only value in flight, which by Little's law [17] is flow times settlement time: about $2 million for Across at a two-hour settlement, against $292 million drained from one lock-and-mint adapter in one message (paper 18). A lending protocol cannot be made safe against price manipulation by any oracle design, because manipulation cost grows like the square root of the price move while borrowing power grows linearly; only a cap on borrowing against an asset, set against the depth of the market that prices it, protects (paper 13). A stablecoin run leaves those who wait with less than par only if reserves fall short of par plus the cost of a fire sale, a buffer of a fraction of 1 per cent that the new laws do not require (paper 6, in the tradition of Diamond and Dybvig [21]). A liquidation spiral runs away when market depth falls below about twice the collateral sold per unit fall in log price (paper 12). A payment priced per second is settled only after f/(s−ρ) has accrued, so the rail sets how much credit the arrangement needs (paper 36). In each case the protection is enforced by something the attacker or the failure cannot reach: a wallet rule outside the agent, a rate limit outside the contract's logic, a market depth outside the protocol.

For the first four, the general form is: loss ≤ min(stock at risk, flow × time to react). The series' recurring advice, in papers that never refer to one another, is to shrink the second term when the first cannot be made safe.

### S4. A guarantee paid in the system's own token is a bet on growth, and the unit is borrowed

Wherever a system paid for its guarantees in its own token, the guarantee depended on the token's price path. A game economy with open cash exit and no money from outside the player group lets players as a group recover at most what new entrants pay in, minus the operator's take; paying a Manila minimum wage to teams for 90 days needed the paying base to grow about 2.1 per cent a day (paper 35). Arweave's endowment is held in AR, which traded at $1.90 in December 2026 against a high of $89.24, so a cohort of data paid for at the peak holds about 2 per cent of the endowment it was priced for, enough for about two years (paper 38). A DePIN network's ratio of paid service to issuance can approach balance because the token's price has collapsed (paper 27). Holding Bitcoin's security ratio after the 2028 halving needs about 71 times today's fees per block (paper 8), and a fee-only Ethereum would hold between one-twentieth and one-sixth of today's stake (paper 8). A related but distinct point: income tied to activity rather than to a guarantee shrinks with activity, as NFT royalties, bounded by rate times volume, did when volume fell 15 to 30 times from 2022 averages (paper 32).

Meanwhile the unit in which all of this is measured comes from outside. Of fiat-backed stablecoin value, 99.4 per cent is pegged to the dollar (paper 5). A hub that trades against every asset makes every inconsistency visible on a triangle through it, which is a topological reason for a vehicle currency; when the hub failed, as USDC did at about 86 cents in March 2023, the on-chain dollar split into several (paper 7). Native coins are accepted by convention resting on a public memory, not by the scarcity their supply rules describe (paper 5). The systems that last, in games and elsewhere, either forbid cash exit or fund it from outside revenue (paper 35).

### S5. Security is a bond only where a violation leaves evidence someone can punish

Paper 2 found that the decisive design choice in consensus is not the protocol family but whether a safety violation leaves evidence that can be punished: an attacker who causes conflicting finality on Ethereum by double-signing loses at least a third of staked ether, about $21.6 billion, while on Bitcoin an hour of majority hashing costs about $0.91 million and leaves nothing to confiscate. Paper 3 found that Bitcoin's $8.0 billion a year buys nothing that can be confiscated, while Ethereum's $1.7 billion supports a deposit about thirteen times larger. The same structure governs other layers. A token vote, unlike a stake, is not slashed after it is cast, so an attacker who buys votes and resells them loses only the round-trip price impact on what it buys and the fall the attack causes on what it holds (paper 21). Liability in law has attached where there was a service, profit, control or evidenced knowledge, which are forms of evidence that can be punished, and not to code alone (paper 22). Systems differ less in how many parties users must trust than in how those parties are held to account: legally for a bank or regulated stablecoin, economically or reputationally for the parties behind a self-custodied coin (paper 31). And the absence of evidence limits the bond: some safety attacks under network partition leave no evidence of double-signing, a gap located in Ethereum's design (paper 2), and the largest pool operator's franchise, about $50 to $380 million on illustrative margins, is several times smaller than the present value of selfish mining wherever selfish mining pays at all (paper 31).

### S6. Code delivers what it can enforce among willing participants; hubs and institutions return where coordination is needed

Paper 39 coded fourteen founding ideas of web3. Those achievable by code among willing participants averaged 0.71 on a scale from dropped (0) to carried out (1); those requiring states, courts or banks to change averaged 0.29, and the gap stayed positive in 97.8 per cent of 177,147 recodings, though paper 39 notes that recodings pushing every borderline case against the pattern reverse it and that part of the gap is close to definitional. The same divide appears across the series. Open admission and rules enforced by every participant are what a blockchain gives that nothing cheaper does (paper 1, which replaced published decision flowcharts such as Wüst and Gervais's [22] with one question: who would be excluded or overruled without it?). Hubs keep returning where coordination pays: nineteenth-century clearing houses cut New York's daily exchange round from six to eight hours to about ten minutes (paper 30); builders tip to one (paper 10); the dollar becomes the unit (paper 7). Institutions return where measurement or identity is needed: public-goods funding retreated to curated domains and juries (paper 23), and token governance is defended by mobilisation and delay (paper 21). Central banks and regulated firms adopted the technology on their own terms: no central-bank liability sits on a public chain, and every retail arrangement on such a chain is privately issued and freezable (paper 9); tokenised Treasuries are mostly fund shares on registers their transfer agents control (paper 26); credential wallets are issued by governments (paper 34). Users, given the choice, mostly preferred convenient intermediaries, so that a quarter of 1 per cent of Bluesky's posting accounts sit on independent servers and exit, though possible, is rare (paper 33).

### 6.7 Where the papers disagree

Five tensions run between papers.

*D1. Is consensus security proven or merely untested?* Paper 3 concluded that the consensus budget pays for a risk that has not materialised on the three chains studied, while losses occur elsewhere. Paper 31 found the two largest Bitcoin pools above the selfish-mining threshold whatever the network's tie-breaking, and paper 8 found the security ratio halving every four years unless fees rise many times over. Both are right, and P3 reconciles them: the absence of a consensus attack is not evidence that one would fail. The series can say that consensus attacks have not been observed and that the incentives against them are thinner than the budget suggests. It cannot say they are improbable.

*D2. Is code a large or small source of loss?* Paper 20 put contract code at about 5 per cent of 2026's losses; paper 18 put code bugs behind about 33 per cent of net bridge losses from 2021 to 2026. The difference is one of window and scope: bridge verification code is boundary code, and 2026's denominator is dominated by a single theft of about $6.3 billion gross from Binance (about $3 billion frozen), whose method paper 20 reports as unconfirmed; Binance said no private key leaked. The two figures measure different things, and neither contradicts the other, but quoting either without its scope misleads.

*D3. What does a blockchain add to tokenised assets?* Paper 1 proposed one test: who would be excluded or overruled without the chain? Paper 26 found a benefit that test does not capture. If cash and securities sit on the same ledger and incoming cash can be reused at once, real-time gross settlement needs only about as much liquidity as netting already leaves, rather than about 66 times the netted obligations; a quarter-day lag between ledgers multiplies the need about fivefold. That benefit comes from atomic settlement of several claims on one ledger, which a permissioned or central-bank ledger can give, so it does not contradict paper 1's conclusion that permissioned projects did not need a public chain. But it exposes a gap in paper 1's list of guarantees, which named tamper evidence, open admission and self-enforced rules and omitted atomicity. Paper 12 shows the other face of the same property: composability, the ability of one protocol's token to be used at once by others, is decentralised finance's main technical advantage and its main channel of contagion.

*D4. Are hubs good or bad?* Paper 7 found that a hub makes the unit of account consistent and its fee sets the unit's resolution. Paper 10 found that feedback concentrates block building in one builder, and paper 31 that trust concentrates in a few pools. The same structure, a hub, serves the unit and threatens the order. The papers disagree only if read as verdicts on hubs in general.

*D5. Is privacy dropped or adopted?* Paper 39 found privacy the exception among code-achievable ideas, largely dropped where it collided with law, and paper 22 recorded the EU's ban on anonymous accounts and privacy coins from 10 July 2027. Paper 34 found zero-knowledge presentations now open-sourced for age checks in government credential systems. The difference is who is hidden from whom. Privacy survives where the state is the issuer and wants verifiers to learn less (paper 34), and is restricted where it hides flows from the state (papers 22, 24).

*A tension in time.* Paper 2's $21.6 billion bond is a present-tense figure. Paper 8 shows that, if issuance were cut or ended, stake would fall until the yield recovered, and paper 17 shows that part of today's stake is pledged again elsewhere. The bond is real, but neither fixed nor exclusive.

### 6.8 What the series leaves open

Four questions recur without an answer. First, the boundary: every paper that met it found its weakness and none found a general cure beyond caps and redundancy, and paper 13's "deep problem of outside truth" remains. Second, the long-run security budget of proof-of-work and proof-of-stake chains once issuance falls, on which papers 3 and 8 give conditional answers that depend on fee demand nobody can forecast. Third, identity: quadratic voting, quadratic funding, fair distribution and personhood all depend on it (papers 4, 21, 23), and every scheme trades cost to attackers against exclusion of honest people. Fourth, measurement: the series repeatedly found that the figures available (gross losses, reported volumes, nominal thresholds, registered accounts) differ from the quantities that matter (net losses, organic volume, effective thresholds, active users), and a standard set of net measures for the field would change several of its debates.

## 7. The strongest case against

*The pattern is the author's framing, not the world's.* The codes in Table 1 are one person's judgement, applied after the papers were written, by the same author who wrote them. The location result could reflect how the papers were framed rather than what the systems do. The recoding test addresses disagreement about borderline cases but not a bias that runs through every code. Against this, S1 to S6 do not depend on the codes: each rests on figures stated in its section, many from outside sources, and the boundary result in particular is supported by paper 30's historical sample and by outside loss data that the author did not code. But the summary percentages are judgement, and are labelled as such.

*The topics selected the result.* A series that devoted Part V to institutions and Part VI to the wider field will find more results outside the protocol, because that is what those papers were about. Parts I to IV alone, the papers on foundations, money, markets and scale, give 8 inside results out of 20 on the author's codes, 40 per cent. Even there, boundary and outside results are the majority. The claim that most of the series' results bind outside the protocol is partly a fact about the plan.

*Boundary is defined to catch failures.* Almost any failure can be described as a failure at some interface. If "boundary" includes keys, upgrade councils, oracles and legal registers, little is left inside. The definition used here is narrower than that: a result is coded inside if the constraint lies in consensus, contract code or an on-chain mechanism, and that covers block building, fee controllers, liquidation mechanics, restaking and proof systems. Eight results passed that test, and the recoding test allows up to eighteen. Block building (paper 10) is coded inside because the order it sets is the chain's own, though its auctions run off chain; it is marked borderline for that reason.

*Consensus has worked because it has been tested less than the boundary.* A defender of the protocol-first view could say that the series has the causation backwards: attackers go to the boundary because it is cheaper, and if the boundary were secured, consensus would be attacked next. This is consistent with D1 and with P3, and the series cannot rule it out. It strengthens rather than weakens S3: if the cheapest layer is always the one attacked, bounding exposure everywhere matters more than strengthening any one layer.

*A single reviewer per paper.* The cold reads found errors in every paper, which suggests that errors remain. The series has no second independent review against which to estimate how many.

*Everything is dated.* The series was written between 8 and 9 December 2026 and is dated throughout. Several of its live facts changed within weeks of the sources it cites (paper 2's Solana threshold, paper 16's proving rate, paper 21's paused second chamber). Its conclusions are meant to outlast its figures; its figures are not.

## 8. What would change the conclusion

S1 would be weakened by a successful safety attack on the consensus of a major chain, by a large loss from a failure inside the protocol rather than at its edges, or by a recoding of Table 1 by an independent reader that put half or more of the headline results inside.

S2 would be weakened by evidence that nominal thresholds have protected against correlated failure in practice, for example a bridge or custody arrangement whose independent signers resisted a compromise that shared infrastructure would have allowed.

S3 would be weakened by a large loss from a system that enforced an exposure cap from outside the component that failed, showing that such caps can be circumvented at scale.

S4 would be weakened by a token-funded guarantee (a storage endowment, a reward scheme, a game economy) that survived a fall of 90 per cent or more in its token without outside revenue, or by a significant on-chain economy priced in a unit other than state money.

S5 would be weakened by evidence that accountability without punishable evidence, such as reputation alone, has deterred attacks of a size comparable to slashable bonds.

S6 would be weakened by an institution-dependent founding idea, such as escape from jurisdiction or democratic member control, being carried out at scale.

## 9. What is declined

This paper does not re-examine the evidence in each paper; it restates it. It does not re-run the earlier papers' simulations or update their live figures beyond what later papers reported. It does not score the systems or recommend investments. It does not test the first anthology's internal arguments. It does not code the papers' secondary results, which would give a fuller picture but at the cost of multiplying judgement calls. The location and principle codes are the author's and have not been checked by a second coder; Appendix A gives the script so that anyone can substitute their own codes.

## Related papers in this series

All thirty-nine. The six cross-paper results draw most heavily on papers 2, 3, 13, 18, 20 and 30 (S1, S5), 16, 17, 18, 21, 31, 33 and 38 (S2), 12, 13, 18, 20, 28 and 36 (S3), 5, 7, 8, 23, 27, 35 and 38 (S4), and 1, 9, 10, 21, 23, 26, 30, 33, 34 and 39 (S6).

## Appendix A. Computation

The script `code/40-series/series.py` holds the codes of Table 1 as a dictionary and enumerates all 2²¹ recodings of the borderline codes. It prints the location counts, their ranges, the principle counts and the shared-figure checks. The script `code/40-series/statuses.py` parses the claim-status table of each paper in `papers/`, classifies each row by the first of the five statuses it names (with a short list of aliases, such as "coded" for measured), tallies by part, and screens the errata file by keyword. Both write to `code/40-series/output.txt`. To substitute other codes, edit the dictionary `C` in `series.py`.

## Claim status summary

| Claim | Status |
|---|---|
| Location codes and principle codes (Table 1) | judgement |
| 8 of 39 headline results bind inside; range 2–18 across 2,097,152 recodings; never half | measured on the author's codes |
| P2 carries 11 headline results, P1 one | judgement |
| 532 claim rows: 49.6% established, 26.9% derived, 13.3% measured, 0.4% conjectured, 8.1% judgement | measured (Appendix A) |
| Every paper has an errata entry; commonest correction is a claim narrowed to its evidence (30 of 39) | measured; keyword screen is rough |
| Five shared figures agree within 2% | measured |
| Paper 3's loss comparison, based on 2025, is outdated by the October 2026 Binance theft reported in paper 20 | established from paper 20's sources |
| S1: losses at the boundary | supported across papers 13, 18, 20, 26, 27, 30, 32, 37; judgement in synthesis |
| S2: independence, not number | derived (papers 16, 17, 18, 38) and measured (papers 21, 31, 33) |
| S3: loss ≤ min(stock, flow × time to react) in four papers; related outside limits in three more | derived in papers 18, 20, 28, 36 (and 6, 12, 13); synthesis is judgement |
| S4: own-token guarantees bet on growth; unit borrowed | derived (papers 8, 35, 38) and established (paper 5's 99.4%) |
| S5: bond only with punishable evidence | derived (papers 2, 21), established (paper 22) |
| S6: code delivers, institutions return | measured on paper 39's codes; supported by papers 9, 23, 26, 30, 33, 34 |
| D3: paper 1 omitted atomicity | judgement, from papers 12 and 26 |
| Consensus attacks are unobserved, not shown improbable | derived from P3 |

## References

Papers of this series are cited by number in the text ("paper 13") and are in `papers/`. The plan is `PLAN.md` and the corrections `errata.md` in the series folder.

[1] L. Lamport, R. Shostak and M. Pease, "The Byzantine Generals Problem," *ACM Transactions on Programming Languages and Systems* 4(3), 382–401, 1982. https://doi.org/10.1145/357172.357176

[2] M. J. Fischer, N. A. Lynch and M. S. Paterson, "Impossibility of Distributed Consensus with One Faulty Process," *Journal of the ACM* 32(2), 374–382, 1985. https://doi.org/10.1145/3149.214121

[3] S. Nakamoto, "Bitcoin: A Peer-to-Peer Electronic Cash System," 2008. https://bitcoin.org/bitcoin.pdf

[4] E. Budish, "The Economic Limits of Bitcoin and the Blockchain," NBER Working Paper 24717, 2018. https://www.nber.org/papers/w24717

[5] C. Catalini and J. S. Gans, "Some Simple Economics of the Blockchain," NBER Working Paper 22952, 2016. https://www.nber.org/papers/w22952

[6] B. Alpern and F. B. Schneider, "Defining Liveness," *Information Processing Letters* 21(4), 181–185, 1985. https://doi.org/10.1016/0020-0190(85)90056-0

[7] R. B. Myerson, "Optimal Auction Design," *Mathematics of Operations Research* 6(1), 58–73, 1981. https://doi.org/10.1287/moor.6.1.58

[8] T. Roughgarden, "Transaction Fee Mechanism Design," *Proceedings of the 22nd ACM Conference on Economics and Computation*, 2021. https://arxiv.org/abs/2012.00854

[9] J. R. Douceur, "The Sybil Attack," *Peer-to-Peer Systems (IPTPS 2002)*, LNCS 2429, 251–260, 2002. https://doi.org/10.1007/3-540-45748-8_24

[10] P. Daian et al., "Flash Boys 2.0: Frontrunning in Decentralized Exchanges, Miner Extractable Value, and Consensus Instability," *IEEE Symposium on Security and Privacy*, 2020. https://doi.org/10.1109/SP40000.2020.00040

[11] E. Ostrom, *Governing the Commons: The Evolution of Institutions for Collective Action*, Cambridge University Press, 1990.

[12] L. Lessig, *Code and Other Laws of Cyberspace*, Basic Books, 1999.

[13] P. De Filippi and A. Wright, *Blockchain and the Law: The Rule of Code*, Harvard University Press, 2018.

[14] J. Bonneau, A. Miller, J. Clark, A. Narayanan, J. A. Kroll and E. W. Felten, "SoK: Research Perspectives and Challenges for Bitcoin and Cryptocurrencies," *IEEE Symposium on Security and Privacy*, 2015. https://doi.org/10.1109/SP.2015.14

[15] S. Werner, D. Perez, L. Gudgeon, A. Klages-Mundt, D. Harz and W. Knottenbelt, "SoK: Decentralized Finance (DeFi)," *Proceedings of the 4th ACM Conference on Advances in Financial Technologies*, 2022. https://arxiv.org/abs/2101.08778

[16] Bank for International Settlements, *Annual Economic Report 2025*, Chapter III, "The next-generation monetary and financial system," June 2025. https://www.bis.org/publ/arpdf/ar2025e3.htm

[17] J. D. C. Little, "A Proof for the Queuing Formula: L = λW," *Operations Research* 9(3), 383–387, 1961. https://doi.org/10.1287/opre.9.3.383

[18] J. A. Garay, A. Kiayias and N. Leonardos, "The Bitcoin Backbone Protocol: Analysis and Applications," *EUROCRYPT 2015*, LNCS 9057, 281–310. https://eprint.iacr.org/2014/765

[19] S. Haber and W. S. Stornetta, "How to Time-Stamp a Digital Document," *Journal of Cryptology* 3(2), 99–111, 1991. https://doi.org/10.1007/BF00196791

[20] N. Durvasula and T. Roughgarden, "Robust Restaking Networks," *16th Innovations in Theoretical Computer Science Conference (ITCS 2025)*, LIPIcs 325, 48, 2025. https://doi.org/10.4230/LIPIcs.ITCS.2025.48

[21] D. W. Diamond and P. H. Dybvig, "Bank Runs, Deposit Insurance, and Liquidity," *Journal of Political Economy* 91(3), 401–419, 1983.

[22] K. Wüst and A. Gervais, "Do You Need a Blockchain?," *Crypto Valley Conference on Blockchain Technology*, 45–54, 2018. https://doi.org/10.1109/CVCBT.2018.00011

[23] Second Anthology, *Plan* v1.1, 8 December 2026, `PLAN.md` in the series folder (internal planning document).

*v0.2 (9 December 2026), after a fresh-reviewer cold read and reference audit: D2 corrected (the Binance theft's method is unconfirmed and about $3bn was frozen, not a known key compromise); S3 narrowed to four flow-times-time bounds plus three related outside limits; S4 no longer counts quadratic funding or royalties as own-token guarantees; §5.3's stablecoin rules restated (no freeze requirement; GENIUS from January 2027) and the quantum example dropped; papers 10, 23 and 37 marked borderline, so 21 borderline codes and 2,097,152 recodings (inside 2–18, never half); paper 39's caveats added to S6; S5 and Table 1 row 8 restated to match their sources; symbols in Table 1 defined; Durvasula and Roughgarden cited as published (ITCS 2025); plan given a reference.*

*Corrected in place, 18 December 2026: bridge figures follow paper 18's correction; §4.5's shared-figure check restated, with one disagreement recorded. See the errata.*
