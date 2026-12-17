---
title: "Keeping Records for a Century"
subtitle: "Permanent storage, endowments and replication: what it takes for a record to survive fifty to a hundred years, and what a chain's death means for its history"
series: "Second Anthology, Part VI: The Wider Field"
paper: 38
version: "v0.2"
date: 2026-12-09
status: "draft, reviewed"
license: "CC BY 4.0"
---

# Keeping Records for a Century

*Second Anthology, Paper 38 · v0.2 · 9 December 2026*

## Abstract

Blockchains are often described as permanent: once written, a record stays forever. Permanence is not a property of a data structure, though. It is a property of whoever keeps paying to store and serve the data. This paper asks what it takes for a digital record to survive fifty to a hundred years. It examines two ways of paying. In the *prepaid* model, used by Arweave, a single upfront fee goes into an endowment meant to pay for storage indefinitely. In the *renewed* model, used by Filecoin and by ordinary cloud and archive contracts, storage is paid for period by period. The paper also asks what a chain's death, or its decision to forget, means for its record. It reaches three results. First, Arweave prices storage as two hundred years of today's cost under an assumed 0.5 per cent annual fall in cost, which comes to about 127 years of today's cost. That buys perpetual storage if the real cost of storage falls, or the endowment earns a real return, by a combined 0.79 per cent a year or more. Backblaze's hard-drive cost per gigabyte fell about 14 per cent a year between its 2009 and 2022 endpoints, so the cost assumption is conservative. Second, the binding risk is not storage cost but the unit the endowment is held in. Arweave's endowment is held in its own token, AR, which traded at $1.90 in December 2026 against an all-time high of $89.24. A cohort of data paid for at the peak holds, in nominal terms, 2 per cent of the endowment it was priced for, enough for about two years of storage at any plausible cost decline. In a simulation where the token has no expected gain and annual volatility of 40 per cent, the chance that a single cohort's endowment lasts a century is 2–88 per cent depending on the cost decline. At 80 per cent volatility it is 1 per cent or less. If the token's median price holds steady instead, the chances rise to 42–99 per cent at 40 per cent volatility and 32–80 per cent at 80 per cent. The endowment's survival is a bet on the token's price path. Third, a record survives a century only if at least one custodian keeps it, and custodians fail together when they share a funding source. If failed copies are re-made from survivors, three independent custodians that each fail with a 2 per cent annual probability keep a record for a century with probability 0.999; without repair, even twenty keep it only with probability 0.94. But a 1 per cent annual chance of a shock that ends their shared funding caps survival at 0.37 regardless of the number of copies or how quickly they are repaired. The record supports the point. In July 2025 Ethereum's clients began letting nodes drop history from before the Merge of September 2022, relying on institutions and torrents to keep it. MySpace lost more than 50 million songs in a server migration. The Internet Archive, funded by donations, reached a trillion archived web pages in October 2025, after losing a book-lending case and settling a record-label suit reported at over $600 million. A blockchain makes copying easy and tampering evident. It does not make anyone keep the copies.

## Plain-language summary

People say that whatever is put on a blockchain lasts forever. That is only true while someone keeps storing it, and storage costs money every year. This paper asks how a record can last a century, and looks at two ways of paying: paying once, up front, into a fund meant to cover storage forever, or paying as you go.

Paying once can work, and the arithmetic behind one well-known service is reasonable about storage costs: disks keep getting cheaper. The weak point is what the fund is held in. That service keeps its fund in its own cryptocurrency, whose price has fallen by about 98 per cent from its peak. A fund that shrinks by that much can pay for only a few years.

The other lesson is that copies only help if their keepers fail independently. Twenty archives are safe if they fail for different reasons, but not if they all depend on the same money. Even the large blockchains have started to let ordinary computers forget old history and rely on a few archives to keep it.

---

## 1. The question

The Domesday Book of 1086 can still be read in London. Clay tablets from Mesopotamia have survived for more than four thousand years. Digital records, by contrast, can vanish within a decade: when a format becomes unreadable, when a company shuts a service, when a server migration goes wrong. In 2015 Vint Cerf, one of the designers of the internet's protocols, warned: "We are nonchalantly throwing all of our data into what could become an information black hole without realizing it" [12].

Blockchains have been offered as an answer. Their records are copied by many independent computers and protected against tampering by cryptography. Some projects go further and sell storage that is meant to be permanent. Arweave charges a single upfront fee for data to be kept "forever." Filecoin runs a market for storage contracts of fixed length.

This paper asks three questions. What does it cost to keep a record for fifty to a hundred years, and can a single upfront payment cover it? What determines whether such a payment lasts? And what happens to a chain's record when the chain dies or chooses to forget? It is an investigation. It derives the condition under which a prepaid endowment is perpetual, simulates the endowment under token price risk, and models the survival of replicated copies over a century.

The first anthology's *The Wound Clock* asked how a perpetual mechanism can be paid for. It sorted the ways into "amortization classes": paid once at genesis, paid from a constant floor, and paid again every epoch ("wound"). It redefined perpetuity as "cost with no half-life rather than no cost" [14]. Arweave is a genesis-paid design, and Filecoin a wound one. The question here is whether genesis payment can actually reach the perpetuity that the classification describes.

## 2. Background

### 2.1 What makes records survive

Archivists distinguish three threats to a record. It can be destroyed, through media decay, disaster or deletion. It can become unreadable, through format or hardware obsolescence. Or its custodian can stop paying for it. For digital records the third threat dominates. The digital-preservation community summarised its main defence in the name of a Stanford project: LOCKSS, "lots of copies keep stuff safe," started at Stanford University Libraries in 1999 [17]. David Rosenthal, one of LOCKSS's designers, has argued for more than a decade that long-term preservation is chiefly an economic problem: whoever holds the copies must be paid for as long as they hold them [4][5].

### 2.2 The cost of storage over time

Storage has become dramatically cheaper. Backblaze, which publishes the costs of the drives in its own data centres, reported an average of $0.114 per gigabyte in 2009 and about $0.0144 in November 2022, a fall of about 87 per cent [3]. That is about 14 per cent a year between the endpoints, although the company also gave a figure of about 0.5 per cent a month (about 6 per cent a year); the two are not reconciled in the source, and the 2011–13 Thai floods disturbed the early data. From 2017 to 2022 the average cost fell 56 per cent, which Backblaze described as "over 9% per year on average." Backblaze's analyst wrote that "the hard drive pricing curve has flattened out" [3]. Rosenthal documented a slowdown in the *Kryder rate*, the rate at which storage density rises: drive capacity grew about 41 per cent a year for years, then slowed markedly after about 2010. He called the assumption that rates would return to their earlier pace "implausible" [4].

### 2.3 Endowments

An endowment pays for a perpetual service from an upfront sum. A university chair is funded by a sum whose returns pay the salary. The same logic applies to storage. If storage cost falls at a rate d a year and the endowment earns a real return r, a perpetual endowment needs about c₀(1 + r)/(r + d), where c₀ is today's annual cost. With no return and no cost decline, no finite sum suffices.

## 3. State of the art

### 3.1 Arweave: paying once

Arweave stores data in a blockchain-like structure. Miners are rewarded for proving they can access randomly chosen pieces of stored data (blocks in the original design, chunks of data in later versions), so they have an incentive to keep it. Its yellow paper describes most of each transaction fee as "contributed towards a storage endowment." The endowment is drawn on only when the mining rewards from new issuance and fees fall short of the cost of storage [1]. Arweave's own documentation explains the pricing as the cost of "the first 200 years of storage," assuming storage costs decline "by just 0.5% per year." It says the data is "replicated hundreds or thousands of times" [2]. The endowment and the fees are denominated in Arweave's token, AR. AR traded at about $1.90 in December 2026, against an all-time high of $89.24 on 4 November 2021, for a market capitalisation of about $125 million [7].

### 3.2 Filecoin: paying again

Filecoin, launched in 2020, runs a market where storage providers commit disk capacity and sign deals to store clients' data for fixed terms. Providers are rewarded with new tokens for proving capacity and storage. In the third quarter of 2025, the latest quarter for which a report was found, Messari reported total capacity of 3.0 exbibytes, active storage of about 1,110 pebibytes, and utilisation of 36 per cent. Network fees were about $793,000 for the quarter, 99.5 per cent of them penalties rather than payments for storage [8]. In the paper's terms, Filecoin is a wound design: data stays only as long as deals are renewed, and much of the network's storage is paid for by token issuance rather than by clients.

### 3.3 Chains that forget

The large chains themselves have begun to forget. On 8 July 2025 all of Ethereum's execution clients began supporting partial *history expiry*. Node operators could drop block data from before the Merge of September 2022, saving 300–500 GB, so that a node fits on a 2 TB disk. The history remains available from institutional providers, through torrents, and from peers that choose to keep it [6]. Paper 15 of this series noted that Ethereum's data "blobs", the main way rollups publish data, are pruned after about eighteen days by design. Ethereum's consensus guarantees that its history is *verifiable*: anyone holding a copy can prove it genuine. It no longer guarantees that every participant *holds* it.

### 3.4 Archives and platforms

The record of conventional digital custodians is mixed. In March 2019 it emerged that MySpace had told users a server migration had lost music, photos and videos uploaded in roughly its first twelve years, more than 50 million tracks from 14 million artists [9]. The Internet Archive, a nonprofit funded mainly by donations, has saved web pages since 1996. It passed one trillion archived pages in October 2025 [10]. It also survived two lawsuits that threatened its existence. Publishers won a case over its book lending, which ended without Supreme Court review in December 2024 [15]. Record labels sued over its project digitising 78 rpm records, in a suit reported at $621 million, which was settled confidentially in September 2025 [11].

New media keep appearing. In February 2026 Microsoft reported in *Nature* that its Project Silica could store 4.8 TB in a 120 mm square glass plate, with accelerated ageing tests indicating at least 10,000 years of life. Microsoft said the research phase was complete but announced no product [13].

## 4. Investigation

The computations are in `code/38-century-records/endow.py` (Appendix A).

### 4.1 When does paying once suffice?

Let today's annual cost of keeping a unit of data, with the intended number of replicas, be c₀. Let the cost fall at a constant rate d a year, and let the endowment earn a real return r. An endowment E covers payments c₀, c₀(1 − d), c₀(1 − d)², and so on.

**Proposition 1 (perpetuity condition).** The endowment lasts forever if and only if E ≥ c₀(1 + r)/(r + d). Otherwise it lasts a finite number of years, which with r = 0 is the T that solves c₀(1 − (1 − d)^T)/d = E.

Arweave's price, 200 years of cost under a 0.5 per cent annual decline, equals E = c₀(1 − 0.995²⁰⁰)/0.005 ≈ 126.6c₀, or about 127 years of today's cost. With r = 0 it is perpetual if d is at least about 0.79 per cent a year. With no cost decline it lasts 126 years. At the assumed 0.5 per cent it lasts 200, as designed.

Against the historical record, this pricing is conservative. Hard-drive costs fell about 14 per cent a year from 2009 to 2022 and more than 9 per cent a year in its last five years [3]. Even a fall to one-tenth of the 2017–2022 rate would still meet the condition. Rosenthal's warning about slowing Kryder rates matters for endowments priced on optimistic rates, which Arweave's is not. If storage costs stopped falling altogether and the endowment earned nothing, Arweave's price would still buy more than a century. Storage cost is not where Arweave's permanence is fragile.

### 4.2 The unit the endowment is held in

Proposition 1 assumes the endowment keeps its real value. Arweave's endowment is held in AR. If the token's real price falls to a fraction X of its value when the data was paid for, the endowment's real value becomes X·E.

**Proposition 2 (token-denominated endowment).** A cohort of data whose endowment is held in a token is perpetual if and only if X ≥ (1 + r)/(E(r + d)), with X the token's real price relative to the price at payment. With r = 0 and E = 126.6c₀, it needs X ≥ 0.263 at a 3 per cent annual cost decline, X ≥ 0.132 at 6 per cent and X ≥ 0.088 at 9 per cent. (Table 1's row at X = 0.13 sits just below the 6 per cent threshold, which is why it lasts 70 years rather than forever.)

At AR's December 2026 price, X is 0.021 for data paid for at the November 2021 peak. That cohort's endowment equals about 2.7 years of its storage cost at 2021 prices, enough for about two years at any cost decline considered. Data paid for at lower prices holds more tokens and is correspondingly safer. The protocol pools all cohorts into one endowment and draws on it only when mining rewards fall short [1], so no individual cohort is cut off. But the pool as a whole is subject to the same arithmetic. Its real value moves with the token's price, not with the cost of disks.

**Table 1. Lifetime of a token-held endowment at E = 126.6c₀ (years; r = 0)**

| Token value ratio X | d = 0% | d = 3% | d = 6% | d = 9% |
|---|---|---|---|---|
| 1.00 | 126 | perpetual | perpetual | perpetual |
| 0.50 | 63 | perpetual | perpetual | perpetual |
| 0.13 | 16 | 22 | 70 | perpetual |
| 0.021 (AR, peak to Dec 2026) | 2 | 2 | 2 | 2 |

A fixed ratio X describes a single shock. In practice the endowment sells tokens each year to pay costs, at whatever price prevails. The script simulates a single cohort over 100 years. The token price follows a random walk with annual volatility σ, and the endowment sells tokens each year to pay that year's cost. Two price assumptions are compared. In the first, the token has zero expected return, so its price is a martingale. In the second, its median price is constant, which implies a positive expected return. Table 2 reports the probability that the endowment lasts a century over 20,000 paths.

**Table 2. Probability a single cohort's endowment lasts 100 years**

| Volatility σ | Price assumption | d = 0% | d = 3% | d = 6% | d = 9% | d = 13.8% |
|---|---|---|---|---|---|---|
| 0 | — | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 0.2 | zero expected return | 0.20 | 0.69 | 0.96 | 1.00 | 1.00 |
| 0.4 | zero expected return | 0.02 | 0.10 | 0.28 | 0.53 | 0.88 |
| 0.6 | zero expected return | 0.00 | 0.01 | 0.02 | 0.06 | 0.22 |
| 0.8 | zero expected return | 0.00 | 0.00 | 0.00 | 0.00 | 0.01 |
| 0.4 | constant median | 0.42 | — | 0.85 | — | 0.99 |
| 0.8 | constant median | 0.32 | — | 0.55 | — | 0.80 |

The table is sensitive to the price assumption, and the paper does not claim to know which holds for AR. Under zero expected return, high volatility makes the typical path collapse, because the median of a volatile martingale falls over time. An endowment that must sell on every path runs dry on most of them. Under a constant median, the endowment survives more often, but at 80 per cent volatility it still fails on a fifth to two-thirds of paths. The paper does not estimate AR's volatility, but a token that fell 98 per cent from its peak in five years [7] is not a low-volatility asset. The robust finding is the comparison between rows. Once volatility is material, the token's path matters more than the rate at which storage gets cheaper. An endowment held in a stable unit faces only the first row of the table.

### 4.3 Copies and who keeps them

A record survives as long as at least one custodian keeps a readable copy. Let each of k custodians fail independently with annual probability h. Then a record survives a century with probability 1 − (1 − (1 − h)¹⁰⁰)^k.

**Proposition 3 (replication with common mode).** If, in addition to independent failures, a shock that ends every custodian's funding arrives with annual probability b, the survival probability is at most (1 − b)¹⁰⁰, however many custodians there are.

**Table 3. Century survival of a record**

| Annual custodian failure h | k = 1 | k = 3 | k = 5 | k = 10 | k = 20 |
|---|---|---|---|---|---|
| 1% | 0.37 | 0.75 | 0.90 | 0.99 | 1.00 |
| 2% | 0.13 | 0.35 | 0.51 | 0.76 | 0.94 |
| 5% | 0.01 | 0.02 | 0.03 | 0.06 | 0.11 |

Table 3 assumes that a lost copy is never replaced. Real preservation systems repair: when one copy fails, the survivors make a new one. With yearly repair, a record is lost only if every copy fails in the same year, which has probability h^k, so century survival is (1 − h^k)¹⁰⁰. Two custodians at 2 per cent a year then keep a record for a century with probability 0.96, three with 0.999, and five with near certainty. Even at 10 per cent annual failure, five repaired copies survive with probability 0.999. Independent copies with repair are an extremely strong defence.

Common-mode failure is what defeats them. With twenty unrepaired custodians at 2 per cent each, common-mode shocks at annual rates of 0.5, 1 and 2 per cent reduce century survival from 0.94 to 0.57, 0.34 and 0.12. With repair the same caps apply: five repaired custodians at 5 per cent survive a century with probability 0.61, 0.37 and 0.13 under the three shock rates, essentially the cap itself. Lots of copies keep stuff safe only when the copies fail for different reasons.

This is the relevant risk for a chain's record. The copies of a chain's history are held by nodes and archives whose incentive to keep them comes, directly or indirectly, from the chain's continued value. A chain that loses its users loses its nodes. Its history then survives only where someone has a reason outside the chain to keep it, such as an archive, a researcher, or a court. Ethereum's history expiry makes the dependence explicit for a living chain: ordinary nodes may now drop pre-Merge history (one client does so by default for new nodes), and its survival rests increasingly on institutional providers and volunteers [6]. Paper 18 of this series made the same point about bridge security: the effective number of independent parties is what matters, not the count.

### 4.4 What the record shows

The cases fit the model. MySpace's lost music had one custodian, and that custodian failed [9]. The Internet Archive survived a record-label suit reported at over $600 million, settled confidentially, and lost a book-lending case to publishers [11][15]. Had they gone the other way, they would have been a common-mode shock to the many collections it holds. Ethereum's pre-Merge history remains verifiable by anyone but need no longer be held by every node [6]. Filecoin's data stays only while deals are renewed and, in practice, while issuance subsidises providers [8].

### 4.5 What a century plan costs

The propositions suggest a plain design: a few independent custodians, repaired promptly, paid from an endowment held in a stable unit. Its cost can be estimated with Proposition 1. Suppose keeping one terabyte costs a custodian c per year, including hardware, power, staff and checking. With five copies, a 3 per cent annual cost decline and no real return, the perpetual endowment is 5c/0.03, about 167 years of one copy's cost. At an illustrative $12 per terabyte-year per copy, that is $2,000 per terabyte. At a 1 per cent real return it is about $1,500, and with no cost decline but a 2 per cent real return it is about $3,100. Across $5 to $25 per terabyte-year per copy, three to five copies and the three return-and-decline cases, the script finds $379 to $6,375 per terabyte.

For comparison, ArDrive quoted Arweave storage at about $0.007 per megabyte, or about $7,000 per terabyte, in an undated article apparently from around 2021 [2]. The article's latest dated reference is to 2021, so the quote probably predates AR's fall; Arweave prices uploads in fiat terms and converts to AR, so a current quote may differ. Through Arweave's own formula the old quote implies a first-year cost of about $55 per terabyte for all its replicas together. The comparison is rough, since the per-copy costs above are illustrative and the quote is undated. But it suggests that a stable-unit endowment for five independent, repaired copies costs the same order of money as Arweave's price, without the token risk of Proposition 2. Where Arweave's design adds value is in recruiting custodians who need no contract, so that no one has to organise the five.

Data written into a blockchain itself, such as inscriptions on Bitcoin, follows a third model. The writer pays a one-time fee to the miner, and every full node then stores the data at its own expense indefinitely, with no endowment at all. It lasts as long as node operators keep full history. Bitcoin's reference software has allowed nodes to prune old blocks since 2015, and Ethereum's clients now allow it for pre-Merge history [6]. That model's permanence rests entirely on Proposition 3: someone, somewhere, must keep choosing to hold the full record.

## 5. The four lenses

### 5.1 Technical

Blockchains solve two parts of the preservation problem well. Their records are tamper-evident: any copy can be checked against a hash that many parties hold. And their data is easy to copy. They do not solve the third part, keeping copies in existence. Arweave adds an incentive for miners to keep old data by making them prove access to randomly chosen stored data [1], a real technical advance. But it pays for that incentive from issuance and an endowment whose value is set by the token's price.

Format obsolescence is outside a ledger's reach. A file stored on Arweave for a century will be readable only if software to interpret its format still exists. New media such as glass may outlast any company, but they need readers too [13].

### 5.2 Economic

Proposition 1 shows that, measured in real terms, prepaid perpetual storage is affordable: about 127 years of today's cost buys forever if storage keeps getting cheaper at even a small fraction of its historical rate. Proposition 2 shows that the unit of account decides the outcome. An endowment held in a volatile token turns a storage promise into a bet on the token. Conventional endowments diversify across assets and spend a fixed share. A storage endowment held in one asset and obliged to sell it to pay costs is exposed to the sequence of prices, not just their average.

Renewal-based storage avoids that bet but makes survival depend on someone renewing. Filecoin's fee data suggests that clients pay little for storage directly; most of the capacity is subsidised by issuance [8]. That subsidy is itself a token-price bet, paid each period.

### 5.3 Institutional

Records have survived centuries when institutions with long horizons held them: national archives, libraries, churches, universities. Their survival came from legal mandates, endowments in diversified assets and public funding, not from cheap media. The Internet Archive's experience shows the other side. An institution without a statutory mandate can be threatened by litigation, and the copies it holds are only as safe as the institution [10][11]. A protocol can spread copies across many holders, but copyright, privacy and data-protection law still apply to each holder. A record that a court orders removed can survive only where that order does not reach.

### 5.4 Human and ecological

What should be kept for a century is a human question, and permanence is not always a virtue. People change, and the right to have personal data erased, set out in Article 17 of the EU's General Data Protection Regulation [18], conflicts directly with storage designed never to forget. Paper 24 of this series treats privacy. Paper 33 notes that social protocols can delete posts from views but not from every copy. The ecological cost of storage is modest per gigabyte and falling. Replicating "hundreds or thousands of times" [2] multiplies it, and for most data a handful of independent copies achieves the survival in Table 3.

## 6. Synthesis

A record survives a century when someone keeps a readable copy for a century. Blockchains make copies easy to make and easy to check. They do not ensure anyone keeps them. Arweave's upfront price is sound in real terms: Proposition 1 shows that about 127 years of today's cost buys perpetuity unless storage stops getting cheaper. But its endowment is held in a token whose price has fallen 98 per cent from its peak, and Proposition 2 shows that the token's path, not the cost of disks, decides whether the endowment lasts. Replication protects a record only when copies fail independently. A shared funding source, or a shared dependence on a chain's value, caps survival however many copies exist (Proposition 3). Even Ethereum now relies on archives and volunteers to hold its oldest history.

The design that follows is old: diversified endowments in stable units, custodians with independent funding and mandates, open formats, and verification by hash. A chain can supply the last of these well. The rest are institutional.

## 7. The strongest case against

**"Arweave's endowment draws only when mining rewards fall short, so price drops do not matter yet."** That period is ending. AR has a fixed maximum supply of 66 million tokens, 11 million of them for mining rewards, and about 65.65 million were in circulation by June 2026 [16], so almost all mining issuance has been paid out. Miners now depend increasingly on fees and on tokens released by the endowment. The endowment's real value, set by the token's price, is becoming the operative constraint now, not in some distant future.

**"Uploads are priced in fiat terms, so new uploads at low token prices add more tokens and the pool self-corrects."** They add tokens in proportion to new demand. If demand grows, the pool can be replenished, much as a pay-as-you-go pension is by new contributors. That makes the permanence of old data depend on the growth of new data, which is a renewal design in disguise.

**"Token volatility will fall as the network matures."** It may. Table 2 shows that at 20 per cent volatility and a 6 per cent cost decline, survival is 96 per cent under zero expected return. A mature, low-volatility token would make the design work. The question is whether the token reaches that state before the endowment is needed.

**"Bitcoin's and Ethereum's histories are held by thousands of nodes; they will never be lost."** While those chains have value, they almost certainly will not. Proposition 3 is about what happens when the shared reason to hold the copies weakens. Ethereum's history expiry shows that even a thriving chain will shed history its participants do not need [6].

**"Even a dead token leaves the data in place."** It leaves data on whatever disks still run. Arweave's custodians are miners paid in AR. If the token is worth too little to cover their costs, miners leave whatever the endowment holds in tokens, and they leave together. That is Proposition 3's common-mode failure applied to Arweave directly: many copies, one funding source.

**"A stable-unit endowment has its own single point of failure."** It does. Someone must hold it and organise the custodians: a foundation, a library, a contract. That organiser is a common-mode risk, and stable units carry inflation and counterparty risk. The $2,000-per-terabyte figure in §4.5 leaves out governance costs. The paper's claim is comparative: a diversified endowment held by an accountable institution removes the token-price bet, and institutions with legal mandates have the longest record of keeping documents.

**"Repair makes Table 3 too pessimistic, so replication solves the problem."** Repair does make independent failures almost harmless, and §4.3 now says so. That strengthens the paper's point. Once independent failures are handled, the only failures left are common-mode ones: a shared funding source, a shared legal jurisdiction, a shared dependence on one token's value. A protocol whose custodians are all paid in the same token has one funding source, however many custodians it has.

**"Institutions fail too: MySpace was a company."** Yes. That is why the paper's recommendation is independent custodians, not any one kind. The Internet Archive's survival shows that a well-supported nonprofit can outlast threats that end companies, and its near misses show that no single institution is enough.

## 8. What would change the conclusion

- A sustained period of storage cost stagnation, with hard-drive and tape cost per gigabyte flat for a decade, would make Proposition 1 bind and put prepaid designs at risk even in stable units.
- An Arweave-type endowment converted to a diversified or stable-value holding would remove the risk in Proposition 2.
- Evidence that the copies of an abandoned chain's history survived for decades without an institutional keeper would weaken Proposition 3's reading.
- Commercial availability of media lasting millennia at low cost would shift the problem from paying for storage to keeping readers and formats alive.

## 9. What is declined

The paper does not measure Arweave's actual endowment balance or the replication of specific data, because chain data could not be reached from the writing environment. It uses published parameters and prices. The simulations treat a single cohort with a fixed cost path. They do not model new uploads, issuance or miner behaviour, which would require assumptions about future demand. The paper does not treat format obsolescence in depth, legal deposit regimes, or the energy cost of storage media.

## Related papers in this series

Paper 1 (*What a Blockchain Is For*) treats what ledgers do well. Paper 15 (*Rollups and the Data Question*) treats data availability and pruned blobs. Paper 18 (*Crossing Between Chains*) treats effective independence of custodians. Paper 24 (*Privacy on a Public Ledger*) treats the right to be forgotten. Paper 30 (*The Ledger Before the Blockchain*) treats how earlier ledgers survived. Paper 32 (*Owning the Digital*) found that NFT metadata survival depends on where it is hosted.

## Appendix A. Computation

`code/38-century-records/endow.py`, output in `output.txt`:

1. Proposition 1: E = (1 − 0.995²⁰⁰)/0.005 = 126.6 years of first-year cost; lifetime at r = 0 for d ∈ {0, 0.5, 1, 3, 6, 9}%; Backblaze endpoint decline (0.0144/0.114)^(1/13.9).
2. Proposition 2: lifetimes at token value ratios X ∈ {1, 0.5, 0.13, 0.021}; Monte Carlo of 20,000 paths over 100 years, lognormal token price with σ ∈ {0, 0.2, 0.4, 0.6, 0.8}, drift −σ²/2 (zero expected return) or 0 (constant median), cost declines d ∈ {0, 3, 6, 9, 13.8}%; tokens sold each year to pay cost.
3. Proposition 3: survival without repair 1 − (1 − (1 − h)¹⁰⁰)^k for h ∈ {1, 2, 5}%, k ∈ {1, 3, 5, 10, 20}; with yearly repair (1 − h^k)¹⁰⁰ for h ∈ {2, 5, 10}%; common-mode cap (1 − b)¹⁰⁰.
4. Century plan: perpetual endowment c·k·(1 + r)/(r + d) for c ∈ {$5, $12, $25} per TB-year per copy (illustrative), k ∈ {3, 5}; implied Arweave cost $7,000/TB ÷ 126.6.

## Claim status summary

| Claim | Status |
|---|---|
| Arweave: fee mostly to endowment; endowment drawn only when rewards short | reported [1] |
| Arweave prices 200 years at 0.5%/yr decline; "hundreds or thousands" of replicas | reported [2] |
| HDD $0.114/GB (2009) → $0.0144 (Nov 2022); >9%/yr 2017–22; curve "flattened" | reported [3] |
| Kryder rate slowdown; return to pre-2010 rates "implausible" | reported [4] |
| Ethereum partial history expiry supported from 8 Jul 2025 (opt-in, default in one client); 300–500 GB | reported [6] |
| AR $1.90 (Dec 2026) vs $89.24 (4 Nov 2021) | reported [7] |
| Filecoin Q3 2025: 3.0 EiB, 1,110 PiB active, 36%, fees ~$793k (99.5% penalties) | reported [8] |
| MySpace lost >50m tracks from 14m artists (2019) | reported [9] |
| Internet Archive one trillion pages (Oct 2025); Great 78 settled Sep 2025; Hachette ended Dec 2024 | reported [10][11][15] |
| Project Silica: 4.8 TB per plate, ≥10,000 years (Feb 2026), no product | reported [13] |
| Arweave price ≈ 126.6 years of cost; perpetual iff d + r ≳ 0.79%/yr | derived (Prop. 1) |
| Token-held endowment perpetual iff X ≥ (1 + r)/(E(r + d)); AR peak cohort ~2 years | derived (Prop. 2) |
| Century survival under volatility: strongly path- and drift-dependent | simulated (Table 2) |
| Common-mode shock caps survival at (1 − b)¹⁰⁰; with repair, independent failures nearly harmless | derived (Prop. 3) |
| Stable-unit endowment for 3–5 repaired copies ~$380–6,400/TB vs Arweave ~$7,000/TB (c. 2021 quote) | computed, illustrative costs |
| AR supply ~65.65m of 66m max (Jun 2026); mining issuance nearly exhausted | reported [16] |

## References

[1] S. Williams et al. (2019). Arweave: a protocol for economic sustainability of information permanence (yellow paper). https://arweave.org/yellow-paper.pdf

[2] ArDrive. Can data really be stored forever? Accessed 9 December 2026. https://ardrive.io/articles/can-data-really-be-stored-forever/

[3] A. Klein (2022). Hard drive cost per gigabyte. Backblaze, 29 November 2022. https://www.backblaze.com/blog/hard-drive-cost-per-gigabyte/

[4] D. S. H. Rosenthal (2019). Economic models of long-term storage. DSHR's Blog, 26 February 2019. https://blog.dshr.org/2019/02/economic-models-of-long-term-storage.html

[5] D. S. H. Rosenthal et al. (2012). The economics of long-term digital storage. UNESCO Memory of the World in the Digital Age conference, Vancouver. https://www.crss.ucsc.edu/papers/rosenthal-unesco12.pdf

[6] Ethereum Foundation (2025). Partial history expiry announcement. 8 July 2025. https://blog.ethereum.org/2025/07/08/partial-history-exp

[7] The Block. Arweave (AR) USD price. Accessed 9 December 2026. https://www.theblock.co/price/arweave

[8] KuCoin News summarising Messari (2025). Messari Q3 Filecoin report: network utilization hits 36%, capacity drops to 3.0 EiB. 17 November 2025. https://www.kucoin.com/news/flash/messari-q3-filecoin-report-network-utilization-hits-36-capacity-drops-to-3-0-eib

[9] NPR (2019). Myspace says it lost years of user-uploaded music. 18 March 2019. https://www.npr.org/2019/03/18/704458168/myspace-says-it-lost-years-of-user-uploaded-music

[10] Internet Archive (2025). One trillion web pages archived. 31 October 2025. https://blog.archive.org/2025/10/31/one-trillion-web-pages-archived-internet-archive-celebrates-a-civilization-scale-milestone/

[11] Digital Music News (2025). Great 78 Project lawsuit settlement. 16 September 2025. https://www.digitalmusicnews.com/2025/09/16/great-78-project-lawsuit-settlement/

[12] NPR (2015). Internet pioneer warns our era could become the "digital dark ages." 13 February 2015. https://www.npr.org/sections/thetwo-way/2015/02/13/386000092/internet-pioneer-warns-our-era-could-become-the-digital-dark-ages

[13] Network World (2026). Data stored in glass could last over 10,000 years, Microsoft says. 19 February 2026 (Nature, doi:10.1038/s41586-025-10042-w). https://www.networkworld.com/article/4134547/data-stored-in-glass-could-last-over-10000-years-microsoft-says.html

[14] The Wound Clock: amortization classes and the perpetuity limit of a measuring mechanism. First anthology (Derivation of Value), 2026. `anthology-2/dov-papers/the-wound-clock.md`

[15] Publishers Weekly (2024). Internet Archive copyright case ends without Supreme Court review. 9 December 2024. https://www.publishersweekly.com/pw/print/20241209/96657-internet-archive-copyright-case-ends-without-supreme-court-review.html

[16] Blockworks. Arweave token transparency disclosure (circulating supply ~65.65m AR as of 4 June 2026; maximum 66m). https://app.blockworks.com/projects/arweave/disclosures

[17] LOCKSS Program, Stanford University Libraries. About LOCKSS. https://www.lockss.org/

[18] Regulation (EU) 2016/679 (General Data Protection Regulation), Article 17: right to erasure. https://eur-lex.europa.eu/eli/reg/2016/679/oj

*v0.2 (9 December 2026), after a fresh-reviewer cold read and reference audit: Ethereum history expiry restated as supported, opt-in (default in one client), pre-Merge (Sept 2022); Internet Archive lawsuits restated (label suit reported >$600m settled; book case lost); §7 updated with AR's near-exhausted mining issuance; ArDrive quote dated c. 2021; MySpace wording; Proposition 2 thresholds given exactly; Monte Carlo ranges split by volatility; nominal ratio; Backblaze rates reconciled; Arweave proofs described as random stored data; century-plan script now prints repaired survival; objections on miner flight and on the stable-unit organiser added; LOCKSS and GDPR sourced.*
