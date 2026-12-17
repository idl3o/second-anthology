---
title: "The Ledger Before the Blockchain"
subtitle: "Clay tokens, tally sticks, double entry, stone money, land registries and clearing houses: what each shared record trusted, how each failed, and what blockchains inherit or discard"
series: "Second Anthology, Part VI: The Wider Field"
paper: 30
version: "v0.2"
date: 2026-12-09
status: "draft"
license: "CC BY 4.0"
---

# The Ledger Before the Blockchain

*Second Anthology, Paper 30 · v0.2 · 9 December 2026*

## Abstract

People kept shared records of who owes what for more than nine thousand years before Bitcoin. This paper reads that history as a set of answers to one question: how can parties who do not fully trust one another agree on a record? It surveys clay tokens sealed in envelopes, Mesopotamian tablets, English Exchequer tally sticks, double-entry bookkeeping, notaries, the stone money of Yap, the Bank of Amsterdam's ledger, clearing houses, land registries, central securities depositories and hash-chained timestamping, and asks of each what it trusted, how it made tampering evident, and how it failed. It reaches four results. First, tamper evidence is old and was solved many times with cheap means: a sealed envelope impressed with its contents, a stick split so that the two halves must match, every entry written twice, a hash printed weekly in a newspaper. Blockchains add tamper evidence that needs no trusted keeper, which is new, but tamper evidence itself is not. Second, the economics of shared records have long favoured hubs. With n parties, bilateral reconciliation needs n(n−1)/2 relationships and a hub needs n; New York's 52 banks cut their daily exchange round from six to eight hours to about ten minutes when they formed a clearing house in 1853. Netting through hubs left about 4–5 per cent of gross value to be settled in nineteenth-century London and New York, and about 1.5 per cent at the US equity clearing house in 2024, which a simple random-payments model translates into a rise in effective transactions per member, from hundreds to thousands. A replicated ledger deliberately pays the cost of every party keeping, checking and relaying every entry, plus the cost of trusting its own consensus, which is rational only when that is cheaper for each party than trusting a hub. Third, in a convenience sample of thirteen well-documented ledger failures from a fourteenth-century Irish treasurer to FTX, ten occurred at the boundary between the ledger and the world: the record was internally consistent but claimed assets, deposits or loans that did not exist or were hidden. The three failures inside the record, where history itself was rewritten or broken, were all on public blockchains. Traditional ledgers failed mostly at their attestations; blockchains secure their entries well but not perfectly, and leave the attestations where they were. Fourth, blockchains inherit three old ideas (tamper evidence, publication as a witness, and common knowledge of ownership, which Yap's islanders practised with stones too heavy to move) and discard one: the identifiable keeper who can be held to account and who can correct an error. That keeper was the mechanism by which every earlier system handled the boundary. A ledger can only record. Whether its records are true of the world has always been a question for someone outside it.

## Plain-language summary

Long before computers, people needed to keep track of who owned what and who owed whom. Ancient Mesopotamians sealed small clay tokens inside clay balls so nobody could change the count. Medieval England's treasury cut notches in a stick and split it in two, so the payer and the treasury each kept a half that had to match. Merchants in Renaissance Italy wrote every transaction twice so errors would show up. On the Pacific island of Yap, people owned huge stone discs that never moved; everyone simply remembered who owned which stone, even one that had sunk to the bottom of the sea. Banks formed clearing houses so they could settle with one another in one room instead of sending messengers all over town. This paper looks at these systems and asks what problem each solved and how each broke. The surprising finding is that most famous accounting frauds, from an eighteenth-century Dutch bank to Wirecard in 2020, did not involve changing the records. They involved records that described money or assets that did not exist. Blockchains are very good at stopping records from being changed. They do not, on their own, make records true. That part has always needed people and institutions outside the record.

---

## 1. The question

A blockchain is a ledger: a record of who holds what and who owes whom. Paper 1 of this series asked what a blockchain is for, and answered that it is for agreement among parties who do not trust a common keeper. That answer invites a historical question. People have kept shared ledgers for millennia, among parties who did not fully trust one another. How did they do it? What did each system trust, how did it make cheating evident, and how did it fail? And which of those answers does a blockchain keep, improve or throw away?

This paper is a synthesis of economic and accounting history, read with one question in mind. It is also an investigation in a modest sense: it codes the systems it surveys by what they trusted and how they made tampering evident, compiles the historical data on netting that clearing houses published, fits a simple model to them, and codes a sample of famous ledger failures by where the failure occurred.

The first anthology's *What Cannot Be Helped* drew "the line between what an action asserts and what it cannot help but leave," and found that in every system it studied, "the wall was never the substrate — it was the attestation" [26]. The history of ledgers is a long illustration. The substrates changed, from clay to wood to paper to silicon, and each made its records harder to alter. The failures kept happening at the same place: where a record asserted something about the world.

## 2. Background: what a ledger must do

A shared ledger has four jobs. It must *record*: say who holds what. It must make records *durable*: they must survive. It must make tampering *evident*: an altered record must be detectable. And it must make records *true of the world*: what the ledger says is held must actually be held. The first three are properties of the record itself. The fourth is a relation between the record and something outside it. Call the place where that relation is asserted the ledger's *boundary*.

Every ledger also has a trust model: whom must the parties trust, and for what? The keeper (a temple, a treasury, a bank, a registrar, a miner) may be trusted to record faithfully, to keep the record safe, to reveal it, and to vouch for its truth. Systems differ in how many of these they place in one keeper, and in what holds the keeper to account.

## 3. A survey of shared records

### 3.1 Tokens in envelopes

The oldest known accounting devices are small clay tokens of standard shapes, used in the Near East from about 7500 BC to count goods: a cone for a measure of grain, a cylinder for an animal [1]. As cities grew, administrators needed to record obligations to be settled later. By about 3300 BC they sealed sets of tokens inside hollow clay balls, *envelopes*, and pressed the tokens on the outside before sealing, so that the contents could be read without breaking the seal [1]. The envelope was tamper-evident: a party who doubted the outside could break the ball and count. Within a century or two, accountants realised that the impressions alone carried the information, flattened the envelopes into tablets, and by about 3100 BC wrote economic accounts on them in signs [1]. On Denise Schmandt-Besserat's account, writing itself grew out of bookkeeping.

The envelope solved tamper evidence with redundancy: the same record inside and out. It trusted the administrator who made and kept it, and the seal impressed on it.

### 3.2 Tally sticks

From about the twelfth century, the English Exchequer recorded payments by notching a hazel stick with cuts whose size encoded amounts, then splitting it lengthwise through the notches. The payer kept the larger part, the *stock*; the Exchequer kept the *foil* [3][4]. To prove payment, the two halves were brought together: the grain of the wood and the notches had to match. No one could alter one half without the mismatch showing, and no one could make a matching half without the original stick. The tally was a physical hash with two copies, one held by each party. Tallies were used for centuries and outlived their function: an Act of 1783 ended their use once the last of the old chamberlains died, which happened in 1826, leaving about two cartloads of old tallies, and their burning in 1834 in the furnaces of the Palace of Westminster started the fire that destroyed the old Houses of Parliament [3][29].

The Exchequer also published its reckoning. The *Dialogue of the Exchequer*, written by Richard FitzNeal around 1179, describes sheriffs' accounts being reckoned twice a year with counters on a chequered cloth, the board that gave the Exchequer its name, in public before the king's barons [23]. Settlement in front of witnesses was publication as a witness, six centuries before newspapers. Neither device made the keeper honest. Alexander Bicknor, treasurer of Ireland from 1307 to 1314, made payments without tallies and on forged authorisations; an audit in 1325 found him about £1,200 short [30].

The tally solved tamper evidence with bilateral copies. It trusted the Exchequer to honour its foils, and it gave the payer a token that could be passed on, which made tallies a kind of negotiable claim on the Crown.

### 3.3 Double entry

Double-entry bookkeeping records every transaction twice, as a debit to one account and a credit to another, so that the books must balance. It dates at least to about 1300, in the Florentine Farolfi company's ledger of 1299–1300, and clearly to the Genoese treasury's books of 1340, and was codified by Luca Pacioli in his *Summa de Arithmetica* of 1494 [7][8]. Its genius is internal consistency: an error or a one-sided alteration shows up as an imbalance. Jacob Soll's history argues that the states and merchants that kept honest double-entry books, and opened them to audit, prospered, while those that neglected accounting declined [22].

Double entry makes a single keeper's books checkable for internal consistency. It does nothing about the boundary. A set of books can balance perfectly and record assets that do not exist, as long as both sides of the fiction are entered.

### 3.4 Notaries and registries

In the civil-law tradition, a notary is a public official who drafts and authenticates legal acts and keeps them in a protocol book. A notarised deed carries a presumption of authenticity because a trusted, accountable person witnessed it and keeps the original. Land registries go further. Under deed recording, a buyer must trace an unbroken chain of deeds back to a good root, and lost deeds, inaccurate plans and fraud made that hazardous. In 1858 South Australia adopted Robert Torrens's system of *title by registration*: registration itself conferred title, a new certificate was issued on each transfer, and the state took on responsibility for the validity of what it registered [11]. The registry became not a record of evidence about title but the title itself.

Hernando de Soto argued that such formal, registered title is what turns assets into usable capital, and that its absence keeps much of the world's property "dead" [24]. The registry is a hub: one keeper, accountable to the state, which stands behind its records.

### 3.5 Stone money

The islanders of Yap, in the western Pacific, used as money large discs of limestone, *rai* or *fei*, quarried on Palau hundreds of kilometres away and carried home by canoe. Many were too heavy to move. When one changed hands, it stayed where it was; ownership passed by common knowledge. The American anthropologist William Furness, who visited around 1903, reported a family whose wealth was a great stone lost at sea in a storm during the voyage home; since everyone agreed it had existed and who owned it, it remained good money, though no one alive had seen it [5][6]. Milton Friedman retold the story in 1991 and compared it with the Bank of France in 1932–33, which counted gold held at the Federal Reserve in New York as its own when the Fed earmarked it in its vaults, though the gold never moved [5].

Yap's ledger was replicated in the memories of everyone who mattered, maintained by public transfer, and made the stone's location irrelevant. It is the closest historical analogue to a blockchain's replicated ledger: ownership as common knowledge, independent of where the asset is. It also shows the boundary: the sunken stone was money because the community agreed it existed. The ledger did not check.

### 3.6 The Bank of Amsterdam

The Bank of Amsterdam, founded in 1609 under city guarantee, kept accounts in which merchants' deposits of coin became balances transferable by entry in the bank's ledger. Bank money traded at a premium, the *agio*, over the debased coin circulating outside, because a ledger entry was more reliable than a bag of coins of uncertain weight. Stephen Quinn and William Roberds have called this the transformation of a ledger into a central bank [10]. But the bank's charter forbade lending, and it lent anyway, routinely and secretly, to the Dutch East India Company; its financial condition was a closely guarded secret [9]. When the Company's troubles grew in the 1780s, confidence fell. The agio fell below zero by November 1790, a run in early 1791 forced the bank to abandon its withdrawal facility, and by January 1795, when the French army reached Amsterdam, bank money traded about 25 per cent below coin [9].

The Bank of Amsterdam's ledger was well kept. Its entries were not forged. What failed was the bank's hidden balance sheet: Quinn and Roberds treat bank money by then as a kind of fiat money, redeemable only through receipts, and find the bank insolvent in policy terms by 1784 [9]. The ledger's balances stayed exactly as recorded while the assets behind the institution, unseen by its depositors, went bad.

### 3.7 Clearing houses

Banks that accept one another's notes and cheques must settle. Without a central meeting place, each bank's messenger had to visit every other bank. In London, bankers' clerks began meeting in a room to settle mutual claims, and by the 1770s a common centre in Lombard Street was agreed; one contemporary account gives 1775 [2]. The New York Clearing House was founded on 11 October 1853 with 52 banks [2]. At its desks, messengers exchanged items with every other bank in about ten minutes, a round that, the account estimated, would otherwise have taken six to eight hours [2]. Only net balances were paid in money. The 1810 Bullion Report found that 46 London bankers cleared an average of £4.7 million a day using only £220,000 in bank notes; in 1880 New York's average daily exchanges were about $121 million and balances paid in money about $4.9 million [2], mostly paid in clearing-house certificates rather than coin. The gold actually paid in New York that year weighed 598 tons, against an estimated 74,000 tons had every payment been made in gold [2].

The clearing house is a hub, governed by its members, that turns n(n−1)/2 bilateral relationships into n relationships with one centre and turns gross obligations into net. It trusted its members to pay their balances and, in time, examined their books.

### 3.8 Central depositories

By the 1960s, US securities still changed hands as paper certificates, which passed through as many as a hundred pairs of hands per transaction. As daily volume on the New York Stock Exchange quadrupled from about 3 million shares in 1960 to 12 million in 1970, back offices drowned. In 1968 the exchange closed on Wednesdays, shortened trading days and lengthened settlement from four to five days to catch up [12]. The answer was to immobilise certificates in a vault and transfer ownership by book entry. The Central Certificate Service began in June 1968; the Depository Trust Company took over on 11 May 1973 [12]. Paper 26 described what followed: by 2024 the US equity clearing house netted about $2.2 trillion of daily trading to about $33.5 billion of settlement obligations [21].

### 3.9 Hash chains in the newspaper

In 1991 Stuart Haber and W. Scott Stornetta showed how to timestamp digital documents so that no one, including the timestamping service, could backdate them: link each document's hash to the previous one, forming a chain, and publish the chain's latest value widely [13]. Their company, Surety, has published a weekly hash in the classified section of the *New York Times* since 1995 [14]. The newspaper is a witness: thousands of copies in libraries make it impossible to change what was printed. Bitcoin's 2008 white paper cited eight works, three of them by Haber and Stornetta [14][15].

### 3.10 Triple entry

In 1986 the accountant Yuji Ijiri proposed "triple-entry bookkeeping," adding a third dimension, the rate of change of income, to double entry [18]. In 2005 Ian Grigg used the same name for a different idea: a transaction recorded as a receipt signed by payer, payee and a third party, so that all three hold the same cryptographically signed record [17]. Later work classifies Bitcoin as a triple-entry *bookkeeping* system without an accounting layer [16]. Grigg's idea makes the bilateral copies of the tally stick cryptographic and adds a witness.

### 3.11 Ledgers across borders: bills of exchange and hawala

Every system above had a keeper within one jurisdiction. Trade across jurisdictions needed records that no single authority stood behind. Medieval and early-modern merchants used the *bill of exchange*: an order, written in one city, for a correspondent in another to pay a sum in local currency. Bills were settled at periodic fairs, where merchants' claims on one another were set off in a great multilateral clearing, the *scontro* of the Lyon fairs being the best known, and only residual balances were paid in coin [27]. The trust model was a network of correspondents bound by repeated dealing, family ties and the protest procedures of merchant law. No sovereign stood behind the whole.

*Hawala*, an informal value-transfer system centuries old and still widely used across South Asia, the Middle East and East Africa, works on the same principle. A customer pays a broker in one city; a broker in another pays the recipient; the brokers settle among themselves later, often through trade invoices or periodic cash movements, and sometimes years later. Records are minimal, and the system rests on brokers' reputations within close communities [28]. Its strengths are speed, cost and reach where formal banking is absent; its weakness, from a regulator's view, is that the record is private and the boundary invisible.

Both are answers to the case Proposition 2 below identifies as hard for hubs: no common authority. Their answer was not replication but reputation, enforced by exclusion from a network whose members needed one another. Blockchains offer a third answer to the same problem.

## 4. Investigation

### 4.1 Method

The investigation has three parts, in a numpy script (`code/30-ledger-history/ledgers.py`, Appendix A). First, it compiles the published ratios of settled to gross value for clearing systems from 1810 to 2024 and fits a random-payments model (Proposition 1). Second, it counts relationships and messages under bilateral, hub and replicated designs as the number of parties grows, and states when replication beats a hub (Proposition 2). Third, it codes the record systems of §3 by trust and tamper evidence (Table 2) and a sample of well-documented ledger failures by where they occurred (Table 3).

### 4.2 Netting through history

If a member of a clearing system makes n payments of equal size, each equally likely to be in or out and independent of the others, its expected net position is about √(2n/π) times one payment, so the ratio of net to gross is √(2/(πn)). A simulation confirms the formula to within 1 per cent at n = 100 and to three decimal places at n = 1,000. Inverting it gives the *effective* number of independent payments per member that a published netting ratio implies.

**Table 1. Settled value as a share of gross, and the implied effective number of independent payments per member.**

| System | Settled / gross | Implied effective payments |
|---|---|---|
| London clearing, 1810 [2] | 4.7% | ~290 |
| New York Clearing House, 1880 [2] | 4.1% | ~390 |
| US clearing houses, cumulative period to 1881 (Bailey) [2] | 6.8% | ~140 |
| US equity clearing (NSCC), 2024 [21] | 1.5% | ~2,700 |

**Proposition 1 (netting improves with the square root of activity).** If members' payments are roughly independent, the share of gross value a hub leaves to settle falls as one over the square root of payments per member. Inverting the formula translates nineteenth-century clearing ratios of 4–7 per cent into a few hundred effective payments per member per period, and the 2024 US equity ratio of 1.5 per cent into a few thousand.

The model is crude, and the inversion cannot test it: any ratio maps to some n, and nothing independent measures payments per member. Real payments are neither equal nor independent; much of NSCC's netting comes from the same broker buying and selling the same security, which is market-making rather than independent payments; the 1880 and 2024 figures measure different things (cheques among banks, trades among brokers); and the 2024 figure is per security as well as per member. The comparison is an illustration, not evidence. The point is the shape. A hub's advantage grows with activity, which is why every market that grew large enough built one, and why the shift from paper to book entry in 1968–1973 came when volume had quadrupled.

### 4.3 Hub, bilateral or replicated

**Table 2a. Relationships and messages as parties grow.**

| Parties n | Bilateral relationships n(n−1)/2 | Hub relationships | Copies of a replicated ledger | Messages to broadcast one entry, n(n−1) |
|---|---|---|---|---|
| 10 | 45 | 10 | 10 | 90 |
| 52 (New York, 1853) | 1,326 | 52 | 52 | 2,652 |
| 1,000 | 499,500 | 1,000 | 1,000 | 999,000 |
| 10,000 | ~50 million | 10,000 | 10,000 | ~100 million |

A hub turns quadratic bilateral costs into linear ones. That is what the clearing house, the depository and the registry did. A replicated ledger keeps the linear number of relationships, each party with the network, but makes every party store and check every entry, and broadcast costs grow with the number of parties.

**Proposition 2 (when replication beats a hub).** Let each party's cost of keeping and validating every entry be c·E for E entries, and its cost of using a hub be the hub's fee f plus its expected loss from trusting the hub, T. Replication has costs of its own: relaying each entry to peers, which grows with n (Table 2a), and trusting its consensus (a majority of hash power or stake, its developers, the risk of forks), T_rep. Per party, replication is cheaper when c·E + m(n) + T_rep < f + T, where m(n) is the communication cost: when checking everything yourself, relaying it and trusting the consensus costs less than trusting a hub. Historically, f + T was low for hubs that were accountable (a state registry, a clearing house of examined members), so hubs won. Replication wins when the hub's T is high because it is untrustworthy, unaccountable or absent (across jurisdictions, among adversaries, or where the hub could be coerced), or when validation is cheap.

Paper 2 of this series priced the agreement a replicated ledger buys; paper 3 asked who pays for its security. Proposition 2 places that price in history: blockchains chose to pay the replication cost that history had spent centuries avoiding, in order to remove T.

### 4.4 What each system trusted

**Table 2b. Shared record systems: what they trusted and how they made tampering evident.**

| System | Period | Trusted | Tamper evidence |
|---|---|---|---|
| Clay tokens and envelopes | c. 7500–3100 BC | Temple or administrator | Sealed envelope impressed with its contents |
| Cuneiform accounts | c. 3100 BC–AD 75 | Scribe and seal | Seals, witnesses, duplicates |
| Exchequer tallies | c. 1100–1826 | Exchequer | Split stick: stock and foil must match |
| Notarial protocols | c. 1200–now | Notary | Official's protocol book |
| Double entry | c. 1340–now | Bookkeeper, later auditor | Every entry twice; trial balance |
| Bank of Amsterdam ledger | 1609–1820 | City-guaranteed bank | Account entries; city oversight (balance sheet secret) |
| London clearing | 1775–now | Members | Daily settlement of balances |
| New York Clearing House | 1853–now | Member banks | Daily settlement; examinations |
| Torrens registration | 1858–now | State registrar | Title by registration; state guarantee |
| Yap stone money | undated; observed c. 1900 | Community memory | Common knowledge |
| Central depository (DTC) | 1973–now | Depository | Book entry; immobilised certificates |
| Hash-chained timestamping | 1995–now | A widely printed newspaper | Weekly hash in the *New York Times* |
| Bitcoin | 2009–now | Majority of hash power | Proof of work over a hash chain |

Two patterns stand out. First, tamper evidence was achieved early and cheaply, by redundancy (envelope, double entry), by split copies (tally) or by publication (newspaper, common knowledge). Second, nearly every system before Bitcoin trusted an identifiable keeper, and nearly every keeper was accountable to something: a king, a city, members, a state, a court. Yap and Bitcoin are the exceptions: both replace the keeper with common knowledge, Yap's social and Bitcoin's computational.

### 4.5 Where ledgers failed

**Table 3. A convenience sample of well-documented ledger failures, coded by where the failure occurred.**

| Failure | Where |
|---|---|
| Bank of Amsterdam: hidden lending to the Dutch East India Company, exposed 1790s [9] | Boundary |
| Alexander Bicknor, treasurer of Ireland 1307–14: payments without tallies, forged authorisations, found by a 1325 audit [30] | Boundary |
| Wall Street paperwork crisis, 1968–70: brokers' books diverged from the certificates they held [12] | Boundary |
| Enron, 2001: liabilities in off-balance-sheet entities | Boundary |
| Parmalat, 2003: a €3.95 billion bank account that did not exist, "confirmed" by a forged letter [19] | Boundary |
| Lehman Brothers, 2008: Repo 105 transactions removing assets temporarily at quarter-ends | Boundary |
| Madoff, 2008: fictitious trades and statements | Boundary |
| Mt Gox, 2014: exchange ledger balances not matched by bitcoin held | Boundary |
| Wirecard, 2020: €1.9 billion of trust-account cash that did not exist; the banks named said documents were false [20] | Boundary |
| FTX, 2022: customer assets not where the exchange's ledger said | Boundary |
| Bitcoin value-overflow bug, 2010: a transaction created about 184 billion bitcoin, breaking the ledger's own rule; a patched client's chain overtook it [25] | Inside |
| Bitcoin Gold 51% attack, May 2018: history rewritten, at least $18 million double-spent [31] | Inside |
| Ethereum Classic 51% attacks, August 2020: history rewritten, more than $5 million double-spent [32] | Inside |

Ten of the thirteen failures were at the boundary. The ledgers were internally consistent; double entry balanced, statements reconciled. What failed was the ledger's claim about the world: that assets backed balances, that cash sat in a bank, that customer assets were held, that certificates were in the vault. The three inside failures are all on public blockchains: a software bug that broke the ledger's own rules, and two attacks in which a majority of a small chain's hash power rewrote recent history. Traditional ledgers in the sample did not fail that way, because a keeper does not need to win a vote to keep its own books.

**Observation.** The famous ledger failures in the sample were overwhelmingly failures of attestation, not of record-keeping. The sample is chosen for documentation, not at random, and only two of its cases are older than 1968, so the share is illustrative. A broader base rate points the same way with a twist. The Association of Certified Fraud Examiners' 2024 study of 1,921 occupational frauds found that asset misappropriation made up 89 per cent of cases, with a median loss of $120,000, and financial-statement fraud 5 per cent, with a median loss of $766,000; only 3 per cent were detected by external audit, against 43 per cent by tips [33]. Most frauds are small thefts that the books eventually reveal; the rare boundary frauds are the large ones, and audits catch few of either. But the pattern matches what each system's design implies: tamper evidence was cheap and old, while verifying that a record matched the world always needed someone outside the ledger: an auditor who called the bank, a regulator who counted the vault, an examiner who read the books.

### 4.6 Findings

1. Tamper evidence is old and cheap: envelopes, split tallies, double entry and publication achieved it without cryptography (Table 2b; coded).
2. Hubs dominate shared records because they turn quadratic relationships into linear ones and net gross obligations; netting ratios fell from 4–7 per cent in the nineteenth century to 1.5 per cent in 2024, which a square-root model translates into rising effective activity per member (Proposition 1; illustrative, from reported data [2][21]).
3. A replicated ledger beats a hub only when each party's cost of checking and relaying everything, plus trusting the consensus, is below its cost of trusting the hub (Proposition 2; derived).
4. In a convenience sample of thirteen famous ledger failures, ten were at the boundary between record and world; the three inside failures were all on public blockchains (Table 3; coded).
5. Before Bitcoin, nearly every shared ledger trusted an identifiable, accountable keeper; Yap's stone money is the main exception (Table 2b; coded).

## 5. The four lenses

### 5.1 Technical

The technical lens finds that blockchains combine three old ideas. From the hash-chained timestamp, they take tamper evidence by linking each record to the last. From publication in a newspaper, they take the witness: Bitcoin's thousands of copies play the role of the library shelves holding old editions of the *New York Times*. From Yap, they take ownership as common knowledge, independent of where the asset is. What is new is how they decide which records enter the chain without a trusted keeper: proof of work and later proof of stake, which papers 2 and 3 analysed. That is a genuine invention. It answers the question of who gets to write, which earlier systems answered by appointing a keeper.

What blockchains do not add is any new method for the boundary. A token for a house, a stablecoin's reserve, an exchange's customer balances: each asserts something about the world that the chain cannot check. Paper 13 called this the problem of outside truth; paper 26 traced it for tokenised assets. Table 3 shows that it was the main failure mode of ledgers long before computers.

### 5.2 Economic

The economic lens explains why hubs won. A hub's costs grow linearly with participants and its netting improves with activity (Proposition 1), so a hub's advantage grows as a market grows. The clearing house, the depository and the registry each arrived when volume made bilateral or paper systems unworkable. Proposition 2 says what would make replication win: the hub's trust cost T rising above each party's validation cost. That happens where there is no common authority (across borders, among adversaries) or where the hub can be coerced or captured. Bitcoin's founding text, written after the 2008 crisis, made exactly that claim about trusted third parties [15].

The economic lens also explains why boundary failures persist. Verifying a ledger's claims about the world is costly and its benefits are diffuse: every depositor gains from an audit, but each would rather someone else paid for it. That is why audits are mandated and why their failures, as at Wirecard and Parmalat, are scandals [19][20].

### 5.3 Institutional

The institutional lens finds that every lasting ledger before Bitcoin was embedded in an institution that could be held to account and that could correct errors. The Exchequer answered to the Crown, the Bank of Amsterdam to the city, the clearing house to its members, the registry to the state and the courts. Accountability did two jobs. It deterred fraud at the boundary, imperfectly, by making the keeper answerable. And it allowed correction: a court can rectify a land register; a clearing house can unwind a failed member's trades.

Blockchains discard the identifiable keeper, and with it the obvious channel for correction. In practice they reintroduce correction through governance when the stakes are high enough: the DAO fork of 2016, Bitcoin's 2010 replacement of the overflow block by a patched chain [25], and the freezes paper 18 and paper 20 documented. Paper 21 traced who rules a protocol. The history suggests that correction is not a defect to be engineered away but a function every lasting ledger has needed.

### 5.4 Human and ecological

For people, the history shows how much a ledger depends on shared belief. Yap's sunken stone, the Bank of Amsterdam's agio and the Bank of France's earmarked gold all held value because a community agreed on a record [5][9]. When the belief failed, as in Amsterdam in 1790–95, the ledger's balances lost value even though not one entry changed. Blockchains rely on belief in the same way, transferred from a keeper to a protocol and its community. Paper 31 examines what trust is.

The ecological lens notes that the old tamper-evidence methods were nearly free: a stick, a clay ball, a newspaper. Proof of work buys keeper-free agreement at a large energy cost (paper 25). Proof of stake buys it far more cheaply. The trade between keeper and energy is the modern form of Proposition 2.

## 6. Synthesis

The history supports one conclusion. Shared ledgers have always had to do four things: record, endure, make tampering evident and be true of the world. The first three are properties of the record and were solved early, cheaply and many times: by clay envelopes, split sticks, double entry, protocol books and newspapers. The fourth is a relation between the record and the world, and it has never been solved by the record alone. It has been handled, imperfectly, by accountable keepers: auditors, examiners, registrars and courts, who could be blamed when the record lied and who could correct it.

Blockchains make one genuine contribution to this history: they decide who may write without appointing a keeper, which removes the need to trust a keeper with the first three jobs. That is valuable when there is no keeper everyone can trust (Proposition 2). It does nothing for the fourth job, which was where most ledgers failed (Table 3). A blockchain that records claims about the world (a reserve, a title, a custody balance) inherits the oldest failure mode in accounting, and has thrown away the keeper that history used to manage it. Medieval merchants and hawala brokers faced the no-common-authority case too, and solved it with reputation in closed networks (§3.11); blockchains solve it with open replication, at a cost history had avoided. Systems that work on chain either keep everything native to the chain, as Bitcoin does, or bring back an accountable party at the boundary, as tokenised funds and regulated stablecoins do (papers 6 and 26).

A ledger can only record. Whether its records are true of the world has always been a question for someone outside it.

## 7. The strongest case against

**"The failure sample is cherry-picked."** It is chosen for documentation, and the paper says so. Failures inside ledgers may be underreported because they are caught and corrected quietly. But the designs in Table 2b explain the pattern: tamper evidence was cheap, so inside failures were rare, while boundary verification was costly. The claim is about where the hard problem lies, not a measured rate.

**"Blockchains do address the boundary, through proof of reserves and oracles."** Proof of reserves shows that an address holds coins; it cannot show liabilities are complete or that the exchange controls the keys it claims. Oracles report the world; paper 13 found they are the commonest point of attack. These are boundary methods with the same structure as an audit: someone outside the ledger vouches.

**"Yap is a myth retold by economists."** The story comes from one anthropologist's account [6], retold by Friedman [5]. Its details may be embellished. Its logic, ownership by common knowledge independent of the asset's location, is the same as a central bank's earmarked gold, which is well documented [5].

**"The netting model is too simple to say anything."** It is a one-parameter model. It explains why the hub advantage rises with activity, which is the claim; it does not claim to reproduce any one system.

## 8. What would change the conclusion

- A systematic, random sample of ledger failures showing that inside failures are as common as boundary failures would weaken Finding 4.
- A blockchain system that verified claims about the world without any trusted party outside the chain would undercut the synthesis.
- Historical evidence that a large, lasting shared ledger operated without an accountable keeper or correction mechanism, other than Yap, would weaken Finding 5.
- Detailed transaction-level data from historical clearing houses would test Proposition 1 properly.

## 9. What is declined

The paper is a synthesis of secondary sources. It does not use archives directly and does not claim new historical findings. Its coverage is weighted to Europe, the Near East and the United States; Chinese and Indian traditions of record-keeping (Chinese paper money and its registers, Indian *hundi*) are left out, and *hawala* is treated only briefly; they would repay study. Its failure sample is a convenience sample. It does not discuss the history of money as such, which papers 5 and 7 treat.

## Related papers in this series

Paper 1 (*What a Blockchain Is For*) asks the question this paper answers historically. Paper 2 (*Agreement and Its Price*) and paper 3 (*Who Pays for Security*) price keeper-free agreement. Paper 13 (*The Problem of Outside Truth*) treats the boundary. Paper 26 (*Tokens for Things*) traces the boundary for tokenised assets. Paper 31 (*What Trust Is*) examines trust. Paper 38 (*Keeping Records for a Century*) treats durability.

## Appendix A. Computation

`code/30-ledger-history/ledgers.py`, output in `output.txt`:

1. Proposition 1: E|net|/gross = √(2/(πn)) checked by 20,000-path simulations at n = 100 and 1,000; implied n for each published settled-to-gross ratio.
2. Proposition 2: relationships and messages for n ∈ {10, 52, 100, 1,000, 10,000}; replication criterion c·E < f + T.
3. Table 2b and Table 3: coded systems and failures.

## Claim status summary

| Claim | Status |
|---|---|
| Tokens from c. 7500 BC; envelopes c. 3300 BC; writing on tablets c. 3100 BC | reported [1] |
| Tallies ended under a 1783 Act (effective 1826); their burning caused the 1834 Parliament fire | reported [3][29] |
| New York Clearing House 1853, 52 banks, round cut from 6–8 h to ~10 min | reported [2] |
| Settled/gross: London 1810 4.7%, New York 1880 4.1%, NSCC 2024 1.5% | reported [2][21] |
| Netting share falls as 1/√(payments per member) | modelled (Prop. 1) |
| Replication beats a hub iff per-party validation cost < hub fee + trust cost | derived (Prop. 2) |
| Bank of Amsterdam lent secretly to the VOC; agio below zero by Nov 1790, ~−25% by Jan 1795 | reported [9] |
| Paperwork crisis: Wednesday closures 1968; DTC 11 May 1973 | reported [12] |
| Bitcoin white paper cited three Haber–Stornetta papers among eight | reported [14] |
| 10 of 13 documented ledger failures at the boundary; the 3 inside failures on blockchains | coded, convenience sample |
| ACFE 2024: misappropriation 89% of cases; financial-statement fraud 5%; 3% found by external audit | reported [33] |
| Lasting ledgers needed an accountable keeper able to correct | judgement |

## References

[1] Schmandt-Besserat, D. (1992). *Before Writing*. University of Texas Press. See also "From accounting to writing," https://sites.utexas.edu/dsb/tokens/from-accounting-to-writing/

[2] Lloyd, H. D. "Clearing, and clearing houses." In Lalor, J. J., ed. (1881–1884), *Cyclopaedia of Political Science, Political Economy, and the Political History of the United States*. Library of Economics and Liberty. https://www.econlib.org/?p=4168

[3] UK Parliament, Living Heritage. Tally sticks. https://webtest.parliament.uk/about/living-heritage/building/palace/estatehistory/from-the-parliamentary-collections/fire-of-westminster/tallysticks

[4] Science Museum Group. Medieval Exchequer tally sticks. https://collection.sciencemuseumgroup.org.uk/objects/co60506

[5] Friedman, M. (1991). The island of stone money. Hoover Institution working paper, February 1991; reprinted in *Money Mischief* (1992). Harcourt Brace Jovanovich.

[6] Furness, W. H. (1910). *The Island of Stone Money: Uap of the Carolines*. J. B. Lippincott.

[7] American Mathematical Society, Feature Column. The romance of double-entry bookkeeping. https://www.ams.org/publicoutreach/feature-column/book1.html

[8] Pacioli, L. (1494). *Summa de Arithmetica, Geometria, Proportioni et Proportionalita*. Venice.

[9] Quinn, S. and Roberds, W. (2016). Death of a reserve currency. *International Journal of Central Banking* 12(4). https://www.ijcb.org/journal/v12n4/death-reserve-currency

[10] Quinn, S. and Roberds, W. (2023). *How a Ledger Became a Central Bank: A Monetary History of the Bank of Amsterdam*. Cambridge University Press. https://www.cambridge.org/core/books/abs/how-a-ledger-became-a-central-bank/first-steps-16091659/6D5FBDDA72E9490E7BA388CDA854734B

[11] Government of South Australia. History of the Torrens system. https://dti.sa.gov.au/history-of-the-torrens-system

[12] Depository Trust Company (1999). DTC history. SEC Historical Society. https://www.sechistorical.org/collection/papers/1990/1999_0101_DTCHistory.pdf

[13] Haber, S. and Stornetta, W. S. (1991). How to time-stamp a digital document. *Journal of Cryptology* 3(2), 99–111. https://www.doi.org/10.1007/BF00196791

[14] Vice (2022). What was the first blockchain? https://www.vice.com/en/article/what-was-the-first-blockchain/

[15] Nakamoto, S. (2008). Bitcoin: a peer-to-peer electronic cash system. https://bitcoin.org/bitcoin.pdf

[16] Ibañez, J. I., Bayer, C. N., Tasca, P. and Xu, J. (2021). Triple-entry accounting, blockchain and next of kin: towards a standardisation of ledger terminology. arXiv:2101.02632. https://arxiv.org/pdf/2101.02632

[17] Grigg, I. (2005). Triple entry accounting. Systemics Inc.

[18] Ijiri, Y. (1986). A framework for triple-entry bookkeeping. *The Accounting Review* 61(4), 745–759.

[19] US Securities and Exchange Commission. Litigation Release No. 18527: SEC v. Parmalat Finanziaria S.p.A. https://www.sec.gov/enforcement-litigation/litigation-releases/lr-18527

[20] Al Jazeera (2020). What $2.1bn? Wirecard says missing funds most likely do not exist. 22 June 2020. https://www.aljazeera.com/economy/2020/6/22/what-2-1bn-wirecard-says-missing-funds-most-likely-do-not-exist

[21] DTCC (2025). 2024 Annual Report: National Securities Clearing Corporation. https://www.dtcc.com/annuals/2024/value/national-securities-clearing-corporation/

[22] Soll, J. (2014). *The Reckoning: Financial Accountability and the Rise and Fall of Nations*. Basic Books.

[23] Baxter, W. T. (1989). Early accounting: the tally and checkerboard. *Accounting Historians Journal* 16(2), 43–84.

[24] de Soto, H. (2000). *The Mystery of Capital*. Basic Books.

[25] CVE-2010-5139: Bitcoin value overflow incident, 15 August 2010. https://nvd.nist.gov/vuln/detail/CVE-2010-5139

[26] *What Cannot Be Helped* (2026). First anthology (Derivation of Value). `dov-papers/what-cannot-be-helped.md`. It found that the systems it studied met their limit at attestation, not at their substrate.

[27] de Roover, R. (1953). *L'évolution de la lettre de change, XIVe–XVIIIe siècles*. Armand Colin; see also Börner, L. and Hatfield, J. W. (2017), "The design of debt-clearing markets: clearinghouse mechanisms in preindustrial Europe," *Journal of Political Economy* 125(6), 1991–2037.

[28] El Qorchi, M., Maimbo, S. M. and Wilson, J. F. (2003). *Informal Funds Transfer Systems: An Analysis of the Informal Hawala System*. IMF Occasional Paper 222. International Monetary Fund and World Bank.


[29] Receipt of the Exchequer Act 1783 (23 Geo. 3 c. 82); Exchequer of Receipt abolished by 4 & 5 Will. 4 c. 15 (1834). Hansard, Exchequer Receipt Bill, 14 March 1834. https://api.parliament.uk/historic-hansard/commons/1834/mar/14/exchequer-receipt-bill

[30] The National Archives (UK). Revealing the corrupt record in 14th-century Ireland. https://www.nationalarchives.gov.uk/explore-the-collection/stories/revealing-the-corrupt-record-in-14th-century-ireland

[31] Fortune (2018). Bitcoin Gold hit by 51% attack. 29 May 2018. https://fortune.com/2018/05/29/bitcoin-gold-hack

[32] Ethereum Classic suffered three 51% attacks in August 2020, with more than $5 million double-spent; see, e.g., CoinDesk, "Ethereum Classic hit by third 51% attack in a month," August 2020.

[33] Association of Certified Fraud Examiners (2024). *Occupational Fraud 2024: A Report to the Nations*. https://www.ivey.uwo.ca/media/kjljj5cy/2024-report-to-the-nations.pdf

---

*The Ledger Before the Blockchain, v0.2, 9 December 2026. v0.2 changes after a fresh-reviewer cold read and reference audit: Proposition 1 restated as a translation of netting ratios, not a test, with the market-making caveat; Proposition 2 adds relay and consensus-trust costs; failure sample recoded (paperwork crisis to boundary; unsupported forged-foil case replaced by Bicknor's 1325 audit; Bitcoin Gold and Ethereum Classic 51% attacks added: 10 of 13 at the boundary, all inside failures on blockchains); tally dates corrected (1783 Act, effective 1826); Exchequer checkerboard and ACFE base rates added; Bank of Amsterdam failure restated per Quinn and Roberds; Bailey figure labelled cumulative; references [2], [9], [10], [23] corrected.*
