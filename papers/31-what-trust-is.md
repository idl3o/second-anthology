---
title: "What Trust Is"
subtitle: "The philosophy and sociology of trust set against 'trustless' systems: where the word is accurate, and where trust has only moved"
series: "Second Anthology, Part VI: The Wider Field"
paper: 31
version: "v0.2"
date: 2026-12-09
status: "draft, reviewed"
license: "CC BY 4.0"
---

# What Trust Is

*Second Anthology, Paper 31 · v0.2 · 9 December 2026*

## Abstract

Bitcoin's white paper proposed "a system for electronic transactions without relying on trust," and "trustless" became the field's word for what blockchains offer. This paper asks what trust is, drawing on the main accounts in philosophy and social science: Niklas Luhmann's trust as a reduction of complexity, Annette Baier's trust as accepted vulnerability to another's goodwill, Russell Hardin's trust as "encapsulated interest," Anthony Giddens's trust in abstract systems, Elinor Ostrom's trust built by monitoring and graduated sanctions in commons, and Onora O'Neill's distinction between trust and trustworthiness. It then sets these against the systems the series has studied and asks where "trustless" is accurate. It reaches four results. First, the word is accurate in one precise sense, Baier's: a user of a well-designed public chain need not rely on any identifiable party's goodwill for the validity of the transactions it checks itself. Validity becomes a matter of verification, not trust. Second, everywhere else, trust moves rather than disappears, and it moves towards a small number of parties. In the month to 8 December 2026, the two largest Bitcoin mining pools found about 46 per cent of blocks, which puts the pair above the selfish-mining threshold whatever the network's tie-breaking; the largest alone, at 24 per cent (30 per cent at the end of 2025), is above it only if more than about half of honest miners would build on its block in a tie. Two Ethereum staking entities held about 33.6 per cent of stake in late November 2026, marginally above the one-third needed to stall finality if they acted together. In Hardin's terms the system relies on these parties' interests being encapsulated in the users'; in Giddens's, on "access points" where abstract systems meet people. The encapsulation is thin: on illustrative margins, the largest pool operator's franchise, the income it would lose by an open deviation, is about $50–380 million, 0.04 per cent or less of bitcoin's market value, and wherever selfish mining pays at all, its present value exceeds that franchise several times over. Third, an inventory of whom a user must trust shows that systems differ less in how many parties they ask users to trust than in how those parties are held to account. A bank deposit and a fiat-backed stablecoin rely mostly on parties with legal accountability; a self-custodied bitcoin relies mostly on parties with economic or reputational accountability and on the user's own key-keeping. Fourth, experimental economics shows that people trust far beyond what incentives alone justify: in some 160 replications of the investment game, senders typically entrusted about half their stake to an anonymous stranger. Trust is not a defect that systems should eliminate but a resource that systems economise. Blockchains economise it at one point, validity, and spend it at others. A system is trustless only about what its users verify; about everything else it asks for trust, and the useful question is in whom, and what holds them to account.

## Plain-language summary

People often say blockchains are "trustless": you don't have to trust a bank or a government. This paper asks what trust actually is and whether that claim holds up. Philosophers and sociologists have studied trust for decades. One view says trust is accepting that someone could hurt you but believing they won't. Another says you trust someone when their interests line up with yours. Another says trust lets us get on with life without checking everything ourselves. Using these ideas, the paper finds that blockchains really do remove the need to trust anyone for one thing: whether a transaction follows the rules, because your own computer can check that. But for almost everything else, such as which transactions get included, whether the software is correct, whether a stablecoin's dollars exist, whether you keep your own key safe, you are still trusting someone. Often it is a small number of mining pools, staking companies, developers or issuers. The difference from a bank is not that there is no one to trust, but that the people you trust are held to account in different ways: by markets and reputation rather than by courts and regulators. The paper also notes that people trust strangers far more than economics predicts, and that this is a strength societies rely on, not a weakness to engineer away.

---

## 1. The question

The Bitcoin white paper's first line of argument was that commerce on the internet "relies almost exclusively on financial institutions serving as trusted third parties," and that what was needed was "an electronic payment system based on cryptographic proof instead of trust" [1]. Seven years earlier Nick Szabo had written that "trusted third parties are security holes" [2]. From these came the word "trustless," now used for everything from blockchains to bridges to lending protocols.

The word makes a strong claim, and it invites a question this series has not yet asked directly: what is trust? If trust is something a system can do without, we should be able to say what it is, where it was, and where it went. Paper 30 found that every lasting ledger before Bitcoin trusted an identifiable, accountable keeper. Papers 15, 17, 18 and 21 found keys, committees and councils at the heart of many "decentralised" systems. Is "trustless" accurate, a useful approximation, or a misdescription?

This paper is a synthesis of the philosophy and sociology of trust, read against the systems the series has studied. It is also a small investigation: it locates where consensus systems place trust, using published data on mining and staking concentration, and it inventories whom users of six kinds of system must trust and how those parties are held to account.

The first anthology's *Requisite Richness* applied Ashby's law of requisite variety to mechanism design and found that "the floor is set by the adversary rather than by the substrate": a mechanism must be at least as rich as what it must control, and "some substrates are simply too poor for some adversaries" [17]. Luhmann's sociology of trust makes the complementary point about people: no one can control or check everything, and trust is how we act despite the variety we cannot absorb. A system that verifies more needs less trust, but no system verifies everything.

## 2. Background: accounts of trust

### 2.1 Luhmann: trust reduces complexity

The German sociologist Niklas Luhmann argued in 1968 that trust is a mechanism for reducing social complexity [3]. The world offers more possibilities than anyone can consider. To act at all, a person must treat some possibilities as excluded: that the bank will not vanish, that the stranger will not attack. Trust is that exclusion, made in advance of evidence sufficient to justify it. In the book he set trust apart from *familiarity*, the taken-for-granted world, and distinguished personal trust from *system trust*, trust in money, law or science as functioning systems rather than in particular people. Twenty years later he added a further distinction: *trust*, which involves a choice and a risk the truster accepts, against *confidence*, the background expectation that things will go on as usual, held without much thought [21].

### 2.2 Baier: accepted vulnerability

The philosopher Annette Baier, in "Trust and Antitrust" (1986), proposed as a first approximation that trust is "accepted vulnerability to another's possible but not expected ill will (or lack of good will) toward one" [4, p. 235]. To trust is to let another have power over something one cares about, relying on their goodwill not to use it against one. This is narrower than reliance. I rely on my alarm clock, but I do not trust it, because it has no will, good or ill. Betrayal is possible only where there was trust.

### 2.3 Hardin: encapsulated interest

The political scientist Russell Hardin offered a more economic account: I trust you when I believe your interests "encapsulate" mine, so that you have reason to act in my interest because doing so serves your own [5]. The reasons may be an ongoing relationship you value, a reputation you wish to keep, or sanctions you wish to avoid. On this view trust is a belief about another's incentives, and trustworthiness is having incentives that make one reliable.

### 2.4 Giddens: abstract systems and access points

The sociologist Anthony Giddens argued that modernity "disembeds" social relations from local contexts and re-embeds them in *abstract systems*: symbolic tokens such as money and *expert systems* such as engineering, medicine and law [6]. People must trust these systems without understanding them. Trust in abstract systems is sustained at *access points*, where lay people meet the system's representatives: the bank teller, the doctor, the pilot's voice on the intercom. When access points fail, trust in the whole system can fail.

### 2.5 Ostrom: trust built by institutions

Elinor Ostrom studied communities that managed shared resources such as fisheries, forests and irrigation systems for generations without either privatisation or state control [7]. She found common design principles: clear boundaries, rules matched to local conditions, participation in rule-making, *monitoring* by people accountable to the users, *graduated sanctions* for violators, cheap conflict resolution, recognition by outside authorities, and, for larger systems, nested layers of such institutions. Trust in these communities was not a given but a product of institutions that made cooperation the reasonable expectation. Paper 23 drew on Ostrom for public goods.

### 2.6 O'Neill: trust and trustworthiness

The philosopher Onora O'Neill, in her 2002 Reith Lectures, argued that the aim is not more trust but well-placed trust, and that what matters is *trustworthiness* and the evidence for it [8]. Demands for transparency and audit, she warned, can undermine trust if they replace judgement with box-ticking. Intelligent trust requires that people be able to check, where it matters, whether those they rely on are reliable.

### 2.7 Trust in experiments

Economists have measured trust in the laboratory with the *investment game* of Berg, Dickhaut and McCabe (1995) [9]. A sender receives money and may send any part of it to an anonymous receiver; what is sent is tripled; the receiver may return any part. Narrow self-interest predicts that receivers return nothing and so senders send nothing. In the original experiment most senders sent money, and many receivers returned some. A meta-analysis of 162 replications with more than 23,000 participants confirmed the pattern across settings, with senders typically sending about half their endowment and receivers returning somewhat over a third of what they hold, though less is sent in some regions than others [10]. People trust strangers well beyond what incentives alone would justify.

### 2.8 The field's own account

The legal scholar Kevin Werbach argued in 2018 that blockchains do not remove trust but create a new architecture of it [11]. He distinguished four: *peer-to-peer* trust, based on morals and reputation; *Leviathan* trust, in a state that enforces contracts; *intermediary* trust, in a firm such as a card network; and *distributed* trust, in a system none of whose components need be trusted individually. Blockchains, on his account, offer distributed trust, but they need law and governance to work.

Vitalik Buterin's essay "Trust Models" (2020) gives builders a working vocabulary [20]. It defines trust as "the use of any assumptions about the behavior of other people" and classifies systems by how many of the actors involved must behave as expected: *1 of 1*, the centralised model; *N of N*, where every actor must behave; *N/2 of N*, an honest majority, as in blockchain consensus; *few of N*; *1 of N*, where any single honest actor suffices, as in fraud-proof systems; and *0 of N*, where no outside actor is needed, as when a user validates a block personally. The essay says applications are never fully trustless, only closer to it or further from it, and distinguishes *liveness* failures, being temporarily unable to act, from *safety* failures, something the system was meant to prevent happening.

The taxonomy is useful and it fits the philosophers' accounts at a precise point. A *0 of N* property is one where Baier's accepted vulnerability is absent: the user depends on no one's goodwill. Every other category names how many people's goodwill or interests one depends on, which is Hardin's question. What the count leaves out is the question Ostrom and O'Neill ask: *who* the N are, how one would know whether they are behaving, and what happens to them if they do not. A 4-of-7 multisig and a 4-of-7 board of a regulated trust company have the same count and very different accountability. Table 2 below adds that column.

### 2.9 Trust across societies

Trust also varies between societies, and the variation is large. In a Pew Research Center survey of 25 countries fielded between January and April 2025, the share saying "most people can be trusted" ranged from 83 per cent in Sweden to 14 per cent in Turkey; the median was 59 per cent across 16 high-income countries and 27 per cent across nine middle-income ones; in the United States it was 55 per cent [15]. Robert Putnam's *Bowling Alone* argued that such generalised trust is a form of *social capital*, built by dense networks of voluntary association, and that its decline in the United States from the 1960s onward made collective action harder [16]. On this view trust is not only a disposition of individuals but a shared resource, built slowly and spent quickly.

That matters for a technology that offers to substitute verification for trust. In a high-trust society, the costs a blockchain saves are small, because people already rely on banks, courts and each other at low cost. In a low-trust society, the savings could be larger, but the same low trust extends to the exchanges, wallet providers and issuers through which most people would meet the technology. Paper 29 found that the clearest uses of crypto are in places where trust in the national currency has failed, which is a narrower thing than generalised social trust: people there trust dollar-linked stablecoins issued abroad more than they trust their own central bank.

## 3. State of the art: where "trustless" is claimed

The claim appears in three forms.

**Validity without trust.** A full node checks every transaction against the protocol's rules and rejects invalid ones, whoever produced them. A user running one need not trust any miner, validator or exchange about whether a transaction is valid. This is the white paper's claim [1].

**Ordering, inclusion and history.** Which valid transactions are included, in what order, and whether history can be rewritten depend on whoever produces blocks. Proof of work and proof of stake make rewriting costly and spread block production among many parties (papers 2 and 3).

**Everything beyond the chain.** Software is written by developers; keys are kept by users or custodians; assets off the chain are held by issuers; bridges are secured by committees; upgrades are made by key holders (papers 6, 15, 17, 18, 20, 26).

The series has examined the second and third at length. This paper asks what the theories of trust say about each.

The record of losses shows where trust sat when it failed. Chainalysis counted more than $3.4 billion stolen in 2025, to early December [18]. The largest single theft, about $1.5 billion from the exchange Bybit in February 2025, was a failure at an access point in Giddens's sense: a centralised service whose users had trusted it with their keys. Centralised services suffered fewer but much larger losses than individuals. Individuals suffered more incidents: Chainalysis counted 158,000 compromises of personal wallets in 2025, nearly three times the 54,000 of 2022, affecting at least 80,000 unique victims and costing $713 million, about 20 per cent of all value stolen [18]. Neither kind of loss was a failure of validity. Every stolen transaction was valid by the chain's rules; what failed was trust in a custodian, or the user's trust in their own key-keeping, device or judgement.

## 4. Investigation

### 4.1 Method

The investigation has three parts, in a numpy script (`code/31-trust/trust.py`, Appendix A). First, it locates where consensus systems place trust: the smallest coalitions of named entities above each safety threshold, from published data on mining-pool and staking concentration (Table 1). Second, it compares the largest mining pools' shares with the selfish-mining threshold of Eyal and Sirer (Proposition 1), and sets the gain from selfish mining against the largest operator's franchise (Proposition 2). Third, it inventories whom a user must trust in six kinds of system, for what, and how each party is held to account (Table 2). Concentration figures come from published dashboards, not from chain data processed here; the inventory is the author's coding.

### 4.2 Where consensus places trust

**Table 1. Smallest coalitions of named entities above each threshold.**

| System | Threshold | Entities needed | Combined share |
|---|---|---|---|
| Bitcoin mining pools, blocks in month to 8 Dec 2026 [22] | 25% (selfish mining, γ = ½) | 2 (Foundry USA, AntPool) | 45.6% |
| | 33% (selfish mining, γ = 0) | 2 | 45.6% |
| | 50% (majority) | 3 (adding F2Pool) | 62.2% |
| | 67% | 4 (adding ViaBTC) | 70.8% |
| Bitcoin mining pools, 31 Dec 2025 [12] | 25% | 1 (Foundry USA) | 30.1% |
| | 33% | 2 (adding AntPool) | 48.4% |
| | 50% | 3 (adding ViaBTC) | 61.4% |
| Ethereum staking entities (Lido 30 Nov, Bitmine 22 Nov 2026; Coinbase, Binance mid-2026) [13][23] | 33% (stall finality) | 2 (Lido, Bitmine) | 33.6% |
| | 50% | 4 (adding Coinbase, Binance) | 52.4% |
| | 67% | not reached by the listed entities | 52.4% |

The Ethereum pair is only marginally above one third, and the margin depends on matching dates: at 30 June 2026 Lido held 21.18 per cent [13], which with Bitmine's mid-2026 share gives 32.7 per cent, just below. Two qualifications matter. A mining pool coordinates hash power it does not own; miners can and do switch pools, so a pool that misbehaved openly would lose hash power. Lido is a protocol over about 30 node operators governed by a DAO, not one company. These are reasons why the entities' interests are encapsulated in the users': in Hardin's terms they are why trusting them is reasonable. They are not reasons why no trust is involved.

Selfish mining is a strategy in which a miner withholds blocks to waste others' work and earn more than its share. Eyal and Sirer showed in 2014 that it is profitable for a miner with share α when α > (1 − γ)/(3 − 2γ), where γ is the share of honest miners who build on the selfish miner's block when two compete [14].

**Proposition 1 (honesty at the top is a choice).** The two largest Bitcoin pools together, at 45.6 per cent of blocks in the month to 8 December 2026, exceed the selfish-mining threshold at every γ, since the threshold never exceeds one third. The largest alone, at 24.2 per cent, exceeds it only if more than about 53 per cent of honest miners would build on its block in a tie (γ > 0.531); at the end of 2025, at 30.1 per cent, the figure was about a quarter (γ > 0.244). The protocol's honest behaviour at that point rests not on the rules but on the operators' decisions not to deviate or collude, and on their miners' ability to leave.

That is trust in exactly Baier's sense: accepted vulnerability to a party's possible but not expected ill will. Its holders are few and identifiable. The largest is a subsidiary of a US company, subject to US law (others are based elsewhere, under other laws) and to its customers' choice, which is an access point in Giddens's sense: the place where an abstract system meets people who can be held to account.

### 4.3 Whom users trust, and how they are held to account

**Table 2. Trust inventory: whom a user must trust, for what, and how each is held to account.**

Accountability codes: L legal (courts, regulators); "partly L" where some parties or jurisdictions are legally accountable and others not (Coinbase and Bitmine, but not Lido's DAO; a US pool, but not every pool); E economic (stake that can be lost, slashing), R reputational, X exit (users or miners can leave), N none.

| System | Party | Trusted for | Accountability |
|---|---|---|---|
| Bitcoin, self-custody | Pool operators (top two ~46%) | Ordering, censorship resistance | R, X, partly L |
| | Miners collectively | No majority rewrite | E |
| | Developers and reviewers | Correct software | R |
| | The user's own key-keeping | Custody | N |
| Ethereum, self-custody | Largest staking entities (top two ~34%) | Liveness, finality | E, partly L |
| | Client teams | Correct software | R |
| | Relays and builders | Ordering, censorship resistance | R, X |
| Stage-0 rollup (paper 15) | Sequencer operator | Ordering, liveness | L, R |
| | Upgrade key holders | Not changing rules or seizing funds | L, R |
| | Ethereum (as above) | Data and settlement | E |
| Fiat-backed stablecoin (paper 6) | Issuer | Reserves exist; redemption at par | L |
| | Custodian banks | Holding reserves | L |
| | Auditor or attestor | Reserve reports true | L, R |
| | Issuer's freeze key | Not freezing arbitrarily | L |
| Multisig bridge (paper 18) | Signers, k of n | Not colluding or being compromised | R, partly L |
| | Relayers or oracles | Reporting the source chain truly | R |
| | Upgrade admin | Not changing the contract | R |
| Bank deposit | Bank | Repaying on demand | L |
| | Deposit insurer | Covering up to the limit | L |
| | Supervisor | Monitoring the bank | L |

**Observation 1.** Every system asks users to trust three or four kinds of party. The systems differ less in *how many* parties they ask users to trust than in *how* those parties are held to account. The bank deposit and the fiat-backed stablecoin rely on legal accountability throughout. Self-custodied bitcoin relies on economic, reputational and exit accountability, and on one party with no outside accountability at all: the user, who bears the whole loss of a lost or stolen key. Bridges and early-stage rollups rely heavily on reputation, which paper 18 found to be the weakest guarantee when large sums are at stake.

**Observation 2.** "Trustless" is accurate for validity and nothing else. A user who runs a full node trusts no one about whether a transaction is valid; Baier's accepted vulnerability is absent, because the user checks. For ordering, liveness, software, custody, off-chain assets and upgrades, users accept vulnerability to identifiable parties' possible ill will, which is trust in the full philosophical sense.

### 4.4 How deep the encapsulation goes

Hardin's account says the pool operator is trustworthy to the extent that its interests encapsulate the users'. The natural measure of that encapsulation is the operator's *franchise*: the present value of the margin it earns on the hash power it coordinates, which it would lose if an open deviation drove its miners away. If the operator earns margin m on the revenue R its pool coordinates each year, and discounts at rate r, the franchise is F = m·R/r. The operator has reason to stay honest against any one-off temptation smaller than F, provided deviation is detected and miners leave.

**Proposition 2 (where selfish mining pays, the franchise does not hold it back).** At a bitcoin price of about $47,300 (9 December 2026 [19]), miners earn about $7.9 billion a year, of which a pool with 24.2 per cent coordinates about $1.9 billion. With margins of 0.5 to 2 per cent and discount rates of 10 to 20 per cent, the operator's franchise is about $50 million to $380 million, or 0.04 per cent or less of bitcoin's market value of about $952 billion. Selfish mining loses money for that pool at γ = ½ (about −$27 million a year in the long run), but at γ = ¾ it gains about $190 million a year, worth $1.0–1.9 billion at the same discount rates: three to forty times the franchise. For the end-2025 share of 30.1 per cent at γ = ½, the gain is about $220 million a year, worth $1.1–2.2 billion. For the top two pools acting together (45.6 per cent), it is about $2 billion a year at any γ, against a combined franchise of $90–720 million.

Three caveats apply. The gains are Eyal and Sirer's long-run revenue shares, reached only after the difficulty adjusts; before that, selfish mining loses money. They accrue to the pool's miners, not the operator, which keeps them only if it does not pass them on. And the margins and discount rates are assumptions; pool fees are published but operators' net margins are not.

The comparison with market value is not a claim that a pool could steal it: a pool of a quarter or a third of hash power cannot rewrite settled history or create invalid coins. It shows the size of the incentive that keeps a pool honest about the things it *can* do, chiefly ordering, censorship and block withholding, set against the value of the system whose ordering it shares in. The franchise is not the whole of the encapsulation, and Proposition 2 shows it cannot be the main part: when deviation pays, it pays more than the franchise. The operator's parent company has other businesses and reputations at stake, its staff are subject to law, and a visible attack could lower the price of the asset in which the pool's revenue is paid. Each of these widens the encapsulation, and each is a form of the accountability Table 2 codes as legal, reputational or exit: none is the protocol's. What keeps the largest pools honest is chiefly that deviation would be seen, and that being seen would cost them more than their pool income.

### 4.5 Findings

1. In Baier's sense, a user who verifies need not trust anyone for transaction validity; "trustless" is accurate there (Observation 2; conceptual).
2. Consensus trust concentrates: the two largest Bitcoin pools found about 46 per cent of blocks in the month to 8 December 2026, and the largest alone 24 per cent (30 per cent at the end of 2025); two Ethereum staking entities held about a third of stake (Table 1; reported [12][13][22][23]).
3. The top two Bitcoin pools together exceed the selfish-mining threshold at any tie-breaking; the largest alone exceeds it if more than about half of honest miners would build on its block in a tie (a quarter at its end-2025 share). Honest behaviour at the top is a choice the protocol does not enforce (Proposition 1; derived from [14]).
4. Users of every system studied trust three or four kinds of party; the systems differ mainly in accountability, legal for banks and stablecoins, economic and reputational for public chains (Table 2; coded).
5. Laboratory evidence shows people trust anonymous strangers far beyond what incentives alone justify (reported [9][10]).
6. The largest pool operator's franchise is plausibly $50–380 million, 0.04 per cent or less of bitcoin's market value; where selfish mining pays, its present value is several times that (Proposition 2; illustrative).
7. In 2025 neither of the main kinds of theft broke validity: about $1.5 billion was lost at one centralised access point, and $713 million across 158,000 personal-wallet compromises (reported [18]).

### 4.6 Sensitivity

Pool shares move by several points within a year: the largest pool fell from 30.1 to 24.2 per cent between the end of 2025 and December 2026, and Table 1 shows both. The conclusion that one to four entities sit above each threshold holds in both. Proposition 1 depends on γ, which is hard to measure and depends on network topology; at γ = 0 the largest pool is below the threshold in both periods, and the top two are above it. The inventory in Table 2 is a judgement; reasonable coders might add parties (wallet software, internet providers) to every row. Adding them would raise the counts for all systems and leave Observation 1's contrast in accountability unchanged. Proposition 2 scales linearly with price, margin and the inverse of the discount rate: at twice the price the franchise doubles, and so does the selfish-mining gain, so their ratio is unchanged. The ratio does depend on the share: below the threshold for a given γ the gain is negative and the comparison does not arise.

## 5. The four lenses

### 5.1 Technical

The technical lens shows that blockchains turn trust into verification for one property, validity, and that this is a real achievement. Before Bitcoin, a person who wanted to know whether a payment was valid had to ask the keeper. Now anyone can check. Proofs extend the reach: paper 16 showed that zero-knowledge proofs let a verifier check computations it did not perform, which moves more properties from trust to verification. Every property moved that way is one for which "trustless" becomes accurate.

But verification has limits that the theories predict. Luhmann's point is that complexity outruns checking; a user who verifies the chain still trusts the software that does the verifying, written by people the user does not know, compiled by tools the user did not audit. Paper 20 found that code bugs remain a frequent source of loss. *Requisite Richness*'s point, that a mechanism must match its adversary's variety, implies the same: the residual that verification cannot cover is where trust goes.

### 5.2 Economic

Hardin's encapsulated-interest account is closest to how the field designs. Proof of stake makes validators trustworthy by giving them stake to lose; proof of work by making honest mining more profitable than attack; bridges by bonding relayers. These designs make trust *reasonable*, in Hardin's sense, by aligning interests. They do not make it unnecessary. Proposition 1 shows where alignment runs out: above a threshold, a large miner's interest may diverge from the protocol's, and only reputation, legal exposure and its customers' ability to leave keep it in line.

The investment-game evidence adds a caution. People extend trust beyond incentives, and societies with high generalised trust tend to grow faster and invest more, partly because trust lowers the cost of every transaction [24]. A design philosophy that treats trust as a defect to be engineered away misreads what trust does. The economic question is not how to eliminate trust but where it is cheapest to place it: in verification where checking is cheap, in incentives where interests can be aligned, in institutions where accountability is needed.

### 5.3 Institutional

Ostrom's design principles fit public chains better than the "trustless" rhetoric suggests. Clear boundaries (who may validate), monitoring (full nodes, block explorers, researchers), graduated sanctions (slashing for provable misbehaviour, social pressure, forks as the ultimate sanction), participation in rule-making (improvement proposals, governance votes) and conflict resolution (forum debate, and in the end, forks). These are institutions that make cooperation the reasonable expectation. Paper 21 found that on-chain governance often lacks the accountability Ostrom's principles require: votes carry no penalty, and the cost of capture can be low.

O'Neill's distinction between trust and trustworthiness clarifies what good systems offer. A blockchain cannot make anyone trust it; it can make some of its parties' trustworthiness checkable. Proof of reserves, open-source code, public validator sets and on-chain governance records are evidence for trustworthiness, which is what O'Neill argued should replace blind trust. Where evidence is unavailable, as for an issuer's off-chain reserves or a multisig's key security, trust is as blind as it ever was.

### 5.4 Human and ecological

Giddens's access points describe how ordinary users meet crypto: through exchanges, wallet apps, and, increasingly, regulated issuers and funds (papers 6 and 26). For most users these are the system. When they fail, as FTX failed in 2022, users' trust in the whole field falls, whatever the underlying protocols' properties. Self-custody removes the exchange as an access point and puts the user in its place, which makes the user responsible for the hardest part of security. Paper 4 and paper 29 found that this burden falls hardest on the least experienced users. The theft data bear this out in numbers if not in value: 158,000 personal-wallet compromises in 2025 against a handful of large service breaches [18]. In Baier's terms, self-custody does not remove accepted vulnerability; it moves the vulnerability from a custodian's goodwill to the user's own competence, and the user has no one to hold to account but themselves.

Trust also has a human value the "trustless" framing leaves out. Baier and O'Neill both treat trust as a relationship that people value for itself and that makes cooperation possible on terms no contract could specify. Putnam's social capital is built by trusting and being trusted [16]. A system that lets strangers transact without trusting each other is useful; a culture that treats all trust as a vulnerability to be designed out would be poorer.

The ecological lens notes a trade the theories make visible. Proof of work replaces trust in a keeper with energy (paper 25); proof of stake replaces it with capital at risk. Trust, where it can be well placed, is cheaper than either.

## 6. Synthesis

The theories agree on what trust is, despite their differences in emphasis: trust is accepting vulnerability to others whose behaviour one cannot fully check or control, on the basis of beliefs about their goodwill, interests or embedding in systems that hold them to account. No society functions without it, because no one can check everything; trust is how people act despite complexity they cannot absorb.

Against that account, "trustless" is accurate in one place and misleading elsewhere. It is accurate for validity: a user who runs a full node accepts no vulnerability to anyone about whether a transaction follows the rules. That is a genuine and historic achievement, and every property moved from trust to verification extends it. Elsewhere, for ordering, liveness, software, custody, assets off the chain and upgrades, trust is not removed but moved, usually towards a small number of identifiable parties (Table 1), and held to account by economic stake, reputation and users' ability to leave rather than by courts (Table 2).

The useful reframing is that blockchains economise on trust rather than eliminate it. They spend verification where verification is cheap, incentives where interests can be aligned, and leave the rest to the same trust in people and institutions that every system needs. A system is trustless only about what its users verify. About everything else it asks for trust, and the useful questions are the ones the theories suggest: in whom, for what, on what evidence, and what holds them to account.

## 7. The strongest case against

**"This is semantics: 'trustless' means 'trust-minimised', and everyone knows it."** Many builders use it that way. But the word shapes users' expectations, and the gap between "trust-minimised" and "trustless" is where users lose money: in bridges described as trustless that rested on a few keys (paper 18), and in exchanges whose users believed crypto meant they need trust no one. Precision matters because the claim is made to people who cannot check it.

**"Economic accountability is stronger than legal accountability."** Sometimes it is: slashing is automatic and fast, while courts are slow. But economic accountability covers only what the protocol can observe and punish, and it is bounded by the stake at risk (paper 17). Legal accountability reaches what protocols cannot see, such as fraud at the boundary (paper 30). Each covers different failures.

**"Pool concentration doesn't matter because miners can switch."** Exit is a real check, and it is why pools behave. It operates after the fact; a pool that selfish-mined quietly might not be detected quickly, and a pool coerced by a state might not be able to signal it. Exit makes trust reasonable; it does not make it unnecessary.

**"Proposition 2 understates the incentive: a pool that attacked would destroy the asset it is paid in."** That is a real part of the encapsulation, and Proposition 2 implies it must be the larger part, and it is why large miners have rarely deviated openly. It depends on the attack being visible and on the price response falling on the attacker; a quiet deviation, or one paid for in another asset by a briber who profits from the fall, escapes it. It is also an argument from shared interest, which is Hardin's trust, not its absence.

**"Laboratory trust games say nothing about financial systems."** They show that trust is a human disposition that does not wait for incentives, which matters for how systems should treat it. They do not measure trust in any particular system.

## 8. What would change the conclusion

- A protocol that verified ordering, liveness and software correctness as fully as validity, for example through proofs that a block builder followed a fair ordering rule, would extend the domain where "trustless" is accurate.
- A sustained fall in mining and staking concentration, so that no coalition of fewer than ten entities exceeded any safety threshold, would weaken Finding 2.
- Evidence that users of self-custody suffer fewer losses per user than users of accountable custodians would change the human-lens assessment.
- A large selfish-mining or censorship episode by a leading pool would confirm Proposition 1's concern in practice.
- Published net margins for the largest pools far above 2 per cent would weaken Proposition 2; evidence that a pool's parent faces losses on deviation many times its franchise would confirm its reading that the franchise is not what keeps pools honest.

## 9. What is declined

The paper does not survey all theories of trust; it omits, among others, Gambetta's probabilistic account, Fukuyama's cultural account, and the psychology of interpersonal trust. It does not measure trust in any crypto system by survey. Its concentration figures are from published dashboards, not measured directly, and its inventory is a judgement. It does not compare generalised social trust across countries with crypto adoption: consistent per-capita adoption data were not available, and size-weighted indices such as Chainalysis's are dominated by population and economic size.

## Related papers in this series

Paper 1 (*What a Blockchain Is For*) asks when shared agreement needs a blockchain. Papers 2 and 3 price consensus. Paper 15 (*Rollups and the Data Question*) and paper 18 (*Crossing Between Chains*) trace trust in upgrade keys and committees. Paper 21 (*Ruling a Protocol*) treats governance. Paper 23 (*Funding What Nobody Owns*) draws on Ostrom. Paper 30 (*The Ledger Before the Blockchain*) traces the accountable keeper through history.

## Appendix A. Computation

`code/31-trust/trust.py`, output in `output.txt`:

1. Table 1: smallest coalition of named entities above thresholds of 25, 33.3, 50 and 66.7 per cent, from published shares.
2. Proposition 1: Eyal–Sirer threshold (1 − γ)/(3 − 2γ) for γ ∈ {0, 0.25, 0.5, 0.75, 1}; γ at which pools of 24.2 and 30.1 per cent cross it, γ = (1 − 3α)/(1 − 2α).
3. Table 2: coded inventory and counts of parties with legal accountability.
4. Proposition 2: franchise F = m·αR/r for m ∈ {0.5, 1, 2}%, r ∈ {10, 20}%, and the Eyal–Sirer long-run revenue share at γ ∈ {0.25, 0.5, 0.75} for α ∈ {0.242, 0.301, 0.456}, with present values at the same discount rates. Supply 20.12 million BTC.

## Claim status summary

| Claim | Status |
|---|---|
| White paper: "cryptographic proof instead of trust" | reported [1] |
| Buterin's 0-of-N to 1-of-1 taxonomy; never fully trustless | reported [20] |
| Luhmann, Baier, Hardin, Giddens, Ostrom, O'Neill accounts | reported [3]–[8] |
| Investment game: ~half sent; 162 replications, >23,000 participants | reported [9][10] |
| Bitcoin pools, month to 8 Dec 2026: 24.2, 21.4, 16.6, 8.6%; end-2025 largest 30.1%, top two 48.4% | reported [22][12] |
| Lido 21.9% (30 Nov 2026), Bitmine 11.7% (22 Nov 2026); Coinbase 10.9%, Binance 7.9% (mid-2026) | reported [13][23] |
| Top two pools above selfish-mining threshold at any γ; largest alone if γ > 0.531 (0.244 at end-2025 share) | derived (Prop. 1) [14] |
| Every system studied asks users to trust 3–4 kinds of party; they differ in accountability | coded (Table 2) |
| Largest pool's franchise $50–380m, ≤0.04% of market value; where selfish mining pays, PV several times the franchise | illustrative (Prop. 2) |
| Social trust 83% Sweden, 14% Turkey, 55% US; medians 59% / 27% by income (2025) | reported [15] |
| 2025 thefts (to early Dec) >$3.4bn; Bybit ~$1.5bn; 158,000 personal-wallet compromises, $713m | reported [18] |
| "Trustless" accurate for validity only | judgement |

## References

[1] Nakamoto, S. (2008). Bitcoin: a peer-to-peer electronic cash system. https://bitcoin.org/bitcoin.pdf

[2] Szabo, N. (2001). Trusted third parties are security holes. https://nakamotoinstitute.org/library/trusted-third-parties/

[3] Luhmann, N. (1979). *Trust and Power*. Wiley. (German original *Vertrauen*, 1968.)

[4] Baier, A. (1986). Trust and antitrust. *Ethics* 96(2), 231–260. https://www.journals.uchicago.edu/doi/10.1086/292745

[5] Hardin, R. (2002). *Trust and Trustworthiness*. Russell Sage Foundation.

[6] Giddens, A. (1990). *The Consequences of Modernity*. Stanford University Press.

[7] Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.

[8] O'Neill, O. (2002). *A Question of Trust*. BBC Reith Lectures. Cambridge University Press.

[9] Berg, J., Dickhaut, J. and McCabe, K. (1995). Trust, reciprocity, and social history. *Games and Economic Behavior* 10(1), 122–142.

[10] Johnson, N. D. and Mislin, A. A. (2011). Trust games: a meta-analysis. *Journal of Economic Psychology* 32(5), 865–889. https://ideas.repec.org/a/eee/joepsy/v32y2011i5p865-889.html

[11] Werbach, K. (2018). *The Blockchain and the New Architecture of Trust*. MIT Press. Reviewed by D. Boscovic in *Issues in Science and Technology* (Spring 2019), https://issues.org/who-can-you-trust/

[12] Hashrate Index (2025). Top 10 Bitcoin mining pools of 2026 (shares as of 31 December 2025). https://hashrateindex.com/blog/top-10-bitcoin-mining-pools-of-2026/

[13] Crypto Briefing (2026). Lido staked ether share drops to lowest since 2022. December 2026. https://cryptobriefing.com/lido-staked-ether-share-drops-lowest-since-2022/

[14] Eyal, I. and Sirer, E. G. (2014). Majority is not enough: Bitcoin mining is vulnerable. *Financial Cryptography and Data Security 2014*, LNCS 8437, 436–454. Springer.

[15] Pew Research Center (2025). Social trust in 25 countries (survey fielded January–April 2025). https://www.pewresearch.org/?p=281479

[16] Putnam, R. D. (2000). *Bowling Alone: The Collapse and Revival of American Community*. Simon & Schuster.

[17] *Requisite Richness* (2026). First anthology (Derivation of Value). `dov-papers/requisite-richness.md`.

[18] Chainalysis (2025). 2025 crypto theft reaches $3.4 billion. 18 December 2025. https://www.chainalysis.com/blog/crypto-hacking-stolen-funds-2026/

[19] Sunday Guardian (2026). Bitcoin price today, December 9, 2026. https://sundayguardianlive.com/business/bitcoin-price-today-december-9-2026-btc-trades-at-47422-4396-lakh-is-bitcoin-preparing-for-its-next-big-move-check-market-trends-price-snapshot-more-333784/ (intraday $46,860–47,692). Cross-check: Fortune, price of bitcoin 7 December 2026 ($46,478), https://fortune.com/article/price-of-bitcoin-12-07-2026/

[20] Buterin, V. (2020). Trust models. 20 August 2020. https://vitalik.eth.limo/general/2020/08/20/trust.html

[21] Luhmann, N. (1988). Familiarity, confidence, trust: problems and alternatives. In D. Gambetta (ed.), *Trust: Making and Breaking Cooperative Relations*, Blackwell, 94–107.

[22] mempool.space (2026). Mining pools, blocks found in the past month (retrieved 8 December 2026). https://mempool.space/graphs/mining/pools

[23] The Cryptonomist (2026). Bitmine crypto holdings (5,227,037 ETH staked, 22 November 2026). https://en.cryptonomist.ch/2026/11/23/bitmine-crypto-holdings/

[24] Knack, S. and Keefer, P. (1997). Does social capital have an economic payoff? A cross-country investigation. *Quarterly Journal of Economics* 112(4), 1251–1288.

---

*What Trust Is, v0.2, 9 December 2026. Changes from v0.1 after a fresh-reviewer cold read: Bitcoin pool shares updated to the month to 8 December 2026 (largest pool 24.2%, below the γ = ½ threshold), with end-2025 figures kept for comparison; γ paraphrase corrected (share of honest miners building on the pool's block, not share of races won); Proposition 2 compares present values with present values and now shows the franchise cannot be the main check; Ethereum coalition put on matched late-November dates (33.6%, marginal); Luhmann's trust/confidence distinction attributed to his 1988 essay; Baier quoted as a first approximation, p. 235; Ostrom's eighth principle added; trust–growth claim re-cited to Knack and Keefer; BTC supply 20.12m; Table 2 "partly L" coding for pools, staking entities and bridge signers.*

*Corrected in place, 18 December 2026: Szabo's essay dated seven years, not a decade, before the white paper. See the errata.*
