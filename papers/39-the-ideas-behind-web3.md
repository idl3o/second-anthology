---
title: "The Ideas Behind Web3"
subtitle: "Cypherpunks, crypto-anarchy, cyber-libertarianism, cooperatives, the commons and their critics: which ideas the systems carried out and which they dropped"
series: "Second Anthology, Part VI: The Wider Field"
paper: 39
version: "v0.2"
date: 2026-12-09
status: "draft, reviewed"
license: "CC BY 4.0"
---

# The Ideas Behind Web3

*Second Anthology, Paper 39 · v0.2 · 9 December 2026*

## Abstract

The systems called "web3" grew out of several older bodies of ideas. These include the cryptographers who designed anonymous digital cash in the 1980s; the cypherpunks and crypto-anarchists of the early 1990s; the cyber-libertarian claim that the internet lay beyond the reach of states; Bitcoin's design for payments without a trusted third party; the "Web 3.0" vision of applications without central servers; and, less often acknowledged, the cooperative movement and the study of commons. Critics have argued from the start that these ideas were naive, dangerous or politically extreme. This paper asks which of the founding ideas the systems actually carried out by late 2026 and which they dropped. It codes fourteen ideas drawn from the founding texts against published evidence, as carried out, partly carried out, or dropped, and classifies each by whether it could be achieved by code among willing participants alone or needed people outside the system, such as states, courts and banks, to change their behaviour. Ideas achievable in code scored 0.71 on average on a scale from 0 (dropped) to 1 (carried out). Ideas that needed institutions to change scored 0.29. Validity that anyone can check, a fixed supply, programmable contracts and permissionless participation were carried out. Escape from state jurisdiction, anonymous commerce beyond taxation and democratic member control were dropped. Payments without intermediaries, many independent operators, credible neutrality and user ownership of data were carried out only in part. Eleven of the fourteen codes are judgement calls. Across all 177,147 ways of moving each of them one step up or down, the gap between the two groups stayed positive in 97.8 per cent, though recodings that push every borderline case against the pattern reverse it. Part of the gap is close to definitional: escape from jurisdiction counts as needing states to change, and is coded dropped because they did not. The paper says so and tests it. The exception is privacy: it can be built in code, and was, but it was largely dropped where it collided with law. The pattern is that the systems delivered what software can enforce among willing participants and gave up what requires changing the behaviour of those outside the system: states, courts and banks. Most users, given the choice, preferred convenient intermediaries, so even code-achievable ideas were often used by a minority. The critics were right that the political programme would fail, and wrong that nothing durable would remain.

## Plain-language summary

Cryptocurrencies and the wider "web3" movement came from a mix of ideas: privacy activists who wanted digital cash as anonymous as banknotes, libertarians who thought the internet would escape governments, Bitcoin's goal of payments without banks, and older ideas about cooperatives and shared resources. Critics said much of this was naive or harmful.

This paper lists fourteen of the founding ideas and checks each against what actually happened by 2026. Ideas that software can carry out on its own mostly came true: anyone can check the records, Bitcoin's supply really is capped, and programs can hold and move money. Ideas that needed governments, banks or most ordinary users to change their behaviour mostly did not. Cryptocurrency did not escape the law. Anonymous trading did not undermine taxes. Token voting did not become democracy.

Privacy is the interesting exception: the tools exist and work, but where they clashed with the law, they were pushed to the margins. The lesson is that code can change what willing people do together, but not what everyone else does.

---

## 1. The question

Every technology carries ideas from the people who built it. Some ideas get built in; others are dropped along the way. Web3 is unusually rich in founding texts. Its founders wrote manifestos, mailing-list posts and white papers that stated what the systems were for. That makes it possible to ask directly how much of the programme was carried out.

This paper asks three questions. What were the main bodies of ideas behind the systems? Which of their specific claims were realised by late 2026, and which were abandoned? And what distinguishes the two groups? It is a synthesis with one coded investigation. It draws fourteen ideas from founding texts, codes each against published evidence, and tests whether the coding supports a pattern.

The first anthology was built around one rule tested from every angle. Its summary paper, *Where We Stand*, sorted its own claims into those that stood and those that were "deflated": "refuted, struck, or reduced, with the instrument that did it" [20]. This paper does the same for the movement's founding claims, using outside evidence rather than internal proof.

## 2. Background: the traditions

### 2.1 Anonymous digital cash

In 1985 the cryptographer David Chaum published "Security without identification: transaction systems to make Big Brother obsolete" in *Communications of the ACM* [1]. He proposed payment and credential systems in which individuals could prove what they needed to, such as having paid or being entitled, without revealing who they were. His company DigiCash built such a system in the 1990s; it did not survive the decade. Chaum's idea, privacy protected by cryptography rather than by law, runs through everything that followed.

### 2.2 Cypherpunks and crypto-anarchy

Timothy May wrote "The Crypto Anarchist Manifesto" in 1988 and posted it to the new cypherpunks mailing list in November 1992 [2]. It predicted that cryptography would let people "conduct business" without knowing each other's "True Name, or legal identity." The state's power over economic life would weaken as a result, and cryptography would be the "wire clippers which dismantle the barbed wire around intellectual property." Eric Hughes's "A Cypherpunk's Manifesto" of 9 March 1993 was more modest and more practical: "Privacy is necessary for an open society in the electronic age," and "Cypherpunks write code" [3]. The cypherpunks were not mainly theorists. They built remailers, encryption tools and, eventually, the components Bitcoin assembled.

### 2.3 Cyber-libertarianism

John Perry Barlow's "A Declaration of the Independence of Cyberspace," written in Davos on 8 February 1996, opened: "Governments of the Industrial World, you weary giants of flesh and steel, I come from Cyberspace, the new home of Mind" [4]. It claimed that states had no sovereignty over the internet and no means to enforce it. The idea that networks would escape jurisdiction was widely shared in the 1990s and is the clearest falsifiable claim of the period.

### 2.4 Bitcoin

Satoshi Nakamoto's 2008 white paper began: "A purely peer-to-peer version of electronic cash would allow online payments to be sent directly from one party to another without going through a financial institution." It identified the problem as commerce's reliance on financial institutions "serving as trusted third parties" [5]. Bitcoin's contribution was a way for strangers to agree on a ledger without one. Its programme is narrower than May's. It promises payments without intermediaries and a fixed supply, not the end of the state.

### 2.5 Web3 and Ethereum

Gavin Wood, a co-founder of Ethereum, gave "Web 3.0" its blockchain meaning in a 2014 essay describing applications whose logic and data would live on decentralised networks rather than on companies' servers [6]. Vitalik Buterin later framed a design ethic around *credible neutrality*: "a mechanism is credibly neutral if just by looking at the mechanism's design, it is easy to see" that it does not favour particular people [7]. In 2022 Weyl, Ohlhaver and Buterin's "Decentralized Society: Finding Web3's Soul" proposed non-transferable tokens recording people's affiliations and credentials as a basis for a richer social layer [8].

### 2.6 Cooperatives and the commons

Two older traditions are often invoked and rarely cited. The cooperative movement, codified by the International Co-operative Alliance's 1995 Statement on the Co-operative Identity, holds seven principles. They include "democratic member control" (one member, one vote) and "member economic participation" [9]. Elinor Ostrom's study of commons showed that users can govern shared resources well with clear boundaries, monitoring, graduated sanctions and rules they help make [10]. DAOs and protocol "communities" borrow both vocabularies.

### 2.7 The critics

Critics answered every wave. David Golumbia's *The Politics of Bitcoin: Software as Right-Wing Extremism* (2016) argued that Bitcoin's ideology descended from far-right theories of money and government [11]. Andrew Odlyzko argued in 2003 that micropayments, a cypherpunk favourite, would fail for reasons of economics and psychology rather than technology [12]. Later critics documented fraud and failure at scale. Chainalysis estimated that illicit addresses received more than $150 billion in 2025, much of it a sanctioned rouble stablecoin used to evade sanctions [13].

## 3. State of the art: what the record shows

Earlier papers of this series examined most of the founding ideas in detail. This section gathers the external evidence they relied on, idea by idea, so that the coding in §4 can be checked.

**Validity anyone can check.** Any participant running full-node software can verify every transaction and block against the rules, with no trust in miners or validators. This is the property that took no one's permission to achieve. By December 2026, two Bitcoin mining pools together produced 45.6 per cent of blocks [14]. They could reorder or censor transactions, but they could not make an invalid block accepted by nodes that check.

**Fixed supply.** Bitcoin's issuance schedule has held since 2009, with a little over 20 million of a capped 21 million coins issued by December 2026.

**Programmable contracts.** Nick Szabo's 1990s idea of smart contracts is realised on Ethereum and other chains. Tens of billions of dollars sit in lending, exchange and stablecoin contracts. So do the failure modes: crypto thefts, mostly from centralised services rather than contracts, reached about $3.4 billion in 2025 [15].

**Permissionless participation.** Anyone can deploy a contract or run a node. Running a validator requires capital, and staking is concentrated in a few providers. Lido's share of staked ether had fallen to its lowest since 2022 by December 2026 [16].

**Payments without intermediaries.** Peer-to-peer payment works. Most users, however, reach cryptocurrencies through exchanges and custodians, and the most used digital dollars are stablecoins whose issuers can freeze balances. The GENIUS Act of 2025 requires payment-stablecoin issuers to have the technical ability to comply with lawful orders to freeze or seize tokens [30].

**Censorship-resistant inclusion.** In August 2022 the US Treasury sanctioned the Tornado Cash mixer [18]. Within months, about 63 per cent of Ethereum blocks were built to exclude sanctioned transactions, a share that later fell [31]. The sanctions were lifted in 2025 after litigation [19]. Inclusion was delayed for some transactions but not prevented.

**Privacy by default.** Public ledgers are transparent by design. Privacy tools exist and work, in Zcash's shielded pools, Monero and mixers. But mixers were sanctioned [18], major exchanges delisted privacy coins, and the EU's anti-money-laundering regulation will bar regulated providers from handling anonymity-enhancing coins [32]. Privacy was left to a small minority of users. Most activity is public.

**Many independent operators.** Bitcoin mining and Ethereum staking are concentrated in a few pools and providers [14][16]. Most of the value on Ethereum's rollups sits in systems whose rules can still be changed by a security council or operator, at "Stage 0" or "Stage 1" on ETHBEAT's maturity scale. On 8 December 2026 about $22 billion was in Stage 1 rollups and about $88,000 in Stage 2, the stage at which no council can override the proof system outside narrow bug cases [21]. The councils are typically eleven to thirteen people. That is far more decentralised than a single company, and far less than the founding texts imagined.

**User ownership of data and identity.** Bluesky's AT Protocol lets users move their accounts between servers. Bluesky reported 41.41 million accounts at the end of 2025 [23]. About 98,000 accounts that had ever posted were hosted on some 4,300 independent servers, under 1 per cent [22]. The protocol makes leaving possible; almost no one has used it.

**Democratic control.** DAO governance uses token-weighted voting, not one member, one vote. Studies of major DAOs found voting power highly concentrated, with a few holders able to decide most votes [24]. A study of MakerDAO's polls described the result as a "decentralization illusion" [25].

**Commons governance.** Tokenised carbon credits and token rewards for open-source packages were attempts to govern commons on chain. Both drifted to the lowest quality their rules admitted (paper 37).

**Escape from jurisdiction and taxation.** Exchanges and stablecoin issuers are licensed and subject to identity checks. The European Union's anti-money-laundering regulation applies from 10 July 2027 [32], and the United States legislated for stablecoins in 2025 [17][30]. Under the EU's DAC8 directive, in force from January 2026, crypto service providers report users' transactions to tax authorities [33]. Developers have been prosecuted as well as firms: the case against the Tornado Cash developer Roman Storm continued after the sanctions were lifted (paper 22). The systems operate inside the law of the states where their users live.

## 4. Investigation: coding the programme

### 4.1 Method

The script `code/39-ideas/ideas.py` (Appendix A) codes fourteen ideas, two or more from each tradition in §2, against the evidence in §3. Each idea is coded *carried out* (1.0), *partly* (0.5) or *dropped* (0.0). Each is also classified by *kind*: whether it can be achieved by code among willing participants ("code"), or whether it needs people outside the system, such as states, courts and banks, to change their behaviour ("institution"). The test is one question, asked before looking at outcomes: could the idea be achieved among those who choose to use the system if everyone else ignored it? Eleven codes are marked as borderline judgement calls.

**Table 1. Coding of fourteen founding ideas**

| Idea | Tradition | Kind | Code | Borderline |
|---|---|---|---|---|
| Payments without a financial intermediary | Bitcoin | code | partly | yes |
| Anyone can verify validity | Bitcoin | code | carried out | |
| Fixed, rule-bound supply | Bitcoin | code | carried out | |
| Programmable contracts | Cypherpunk / Szabo | code | carried out | |
| Open, permissionless participation | Web3 | code | carried out | yes |
| Censorship-resistant inclusion | Cypherpunk | code | partly | yes |
| Privacy by default | Cypherpunk | code | dropped | yes |
| Many independent operators | Bitcoin / Web3 | institution | partly | yes |
| Credibly neutral rules | Ethereum | institution | partly | yes |
| Users own data and identity | Web3 / DeSoc | institution | partly | yes |
| Democratic member control | Cooperative | institution | dropped | yes |
| Commons governed by users | Commons | institution | partly | yes |
| Anonymous commerce beyond taxation | Crypto-anarchy | institution | dropped | yes |
| Escape from state jurisdiction | Cyber-libertarian | institution | dropped | yes |

### 4.2 The codes, one by one

Each code is a judgement, so each is stated with its reason.

1. **Payments without a financial intermediary (partly; borderline).** Peer-to-peer transfers work for anyone who holds their own keys [5]. But most users hold coins at exchanges, and the most used dollar tokens are issued by firms that can freeze them [17]. The idea is available rather than typical, hence partly.
2. **Anyone can verify validity (carried out).** Full-node software checks every rule. Even the pools that make 45.6 per cent of Bitcoin's blocks cannot get an invalid block accepted by checking nodes [14].
3. **Fixed, rule-bound supply (carried out).** Bitcoin's schedule has held for seventeen years. No governance change has altered its cap.
4. **Programmable contracts (carried out).** Contracts hold and move tens of billions of dollars. Their exploits [15] are failures of particular code, not of the idea.
5. **Open, permissionless participation (carried out; borderline).** Anyone can deploy a contract or run a node. Validating and building blocks need capital and are concentrated [16], which is why the code is borderline.
6. **Censorship-resistant inclusion (partly; borderline).** After the 2022 sanctions [18], a majority of Ethereum blocks for a time excluded sanctioned transactions, which were delayed but still included by other builders [31]. Inclusion held at the protocol level and weakened at the operator level.
7. **Privacy by default (dropped; borderline).** The tools exist, but the default is transparency, and the privacy tools were sanctioned or delisted where regulators objected (§4.4).
8. **Many independent operators (partly; borderline).** Thousands of nodes verify, but a handful of pools, staking providers and security councils hold the power to order transactions or change rules [14][16][21].
9. **Credibly neutral rules (partly; borderline).** Base-layer rules are applied to everyone alike, which is the property Buterin's definition asks for [7]. It is classified as institution-kind because neutrality above the base layer depends on how councils, issuers and regulators behave. Rollup councils, stablecoin freezes and sanctions screening introduce discretion above the base layer.
10. **Users own data and identity (partly; borderline).** Protocols such as Bluesky's make it possible to leave, and under 1 per cent of accounts use that freedom [22][23].
11. **Democratic member control (dropped; borderline).** Token voting gives weight by holdings, not membership, and studies find control concentrated [24][25]. No large DAO uses one member, one vote.
12. **Commons governed by users (partly; borderline).** Some curated groups, such as funding collectives for core developers, work as designed. Uncurated commons schemes drifted to the bottom of their quality range (paper 37). The code is partly rather than dropped because the curated cases exist and work.
13. **Anonymous commerce beyond taxation (dropped; borderline).** Exchanges collect identity, report to tax authorities and screen against sanctions [32][33]. Lawbreakers do trade anonymously at scale [13], which is why the code is borderline.
14. **Escape from state jurisdiction (dropped; borderline).** Courts, regulators and legislatures have asserted jurisdiction over every layer from exchanges to developers (paper 22). Sanctioned states and criminal groups do use the systems to evade particular laws [13], and residents of countries with capital controls use stablecoins to get round them. The founding idea was a lawful sphere beyond states, which did not arrive. Evasion by those willing to break the law is borderline evidence the other way.

### 4.3 Result

Ideas of the code kind scored 0.71 on average: four carried out, two partly and one dropped. Ideas of the institution kind scored 0.29: none carried out, four partly and three dropped. The difference is 0.43.

**Robustness.** Coding is judgement, and a pattern that depends on a few calls is fragile. Following the practice of paper 22, the script recodes every borderline idea one step up, one step down, or leaves it, for all 3¹¹ = 177,147 combinations. The gap between the groups stayed positive in 97.8 per cent of them (96.1 per cent of the 23,328 distinct outcomes, since moving a carried-out code up leaves it unchanged). It was zero in 2,798 and negative in 1,112. The median gap was 0.36 and the fifth percentile 0.07. The most adversarial recoding, moving every borderline code-kind idea down and every borderline institution-kind idea up, reverses it to −0.29. The pattern survives honest disagreement over individual codes. It does not survive a reader determined to see the opposite in every case.

**What carries the gap.** The gap does not rest equally on all codes. Among the four borderline code-kind ideas the mean is 0.50, and among the seven borderline institution-kind ideas it is 0.29. Much of the headline difference comes from the three unflagged code-kind ideas carried out (validity, supply, programmability). Two institution-kind ideas, escape from jurisdiction and anonymous commerce beyond taxation, come close to circular: they count as needing states to change and are coded dropped because states did not. Recoding both as partly, on the grounds that lawbreakers achieve them, narrows the gap from 0.43 to 0.29 but does not close it.

A second caveat concerns the classification by kind, itself a judgement. A reader could argue that "many independent operators" is achievable in code, or that "permissionless participation" depends on institutions. The paper's test is the question in §4.1: could the idea be achieved among willing participants if everyone else ignored it? A ledger anyone can verify can be. Escaping a state's jurisdiction cannot. If, instead, the mass of users who prefer intermediaries were counted as outsiders, payments without intermediaries and privacy would move to the institution kind and the gap would widen to 0.62. The paper uses the narrower test, which is less favourable to its own conclusion.

### 4.4 The exception: privacy

Privacy by default is the one code-kind idea coded as dropped, and it shows the mechanism behind the pattern. Privacy can be built in code. Chaum showed how in 1985 [1], and Zcash, Monero and mixers implement it. It was dropped not because the code failed, but because privacy collided with law. Mixers were sanctioned [18], privacy coins were delisted by major exchanges and will be barred from regulated EU providers [32], and the transparency of public ledgers became the default that exchanges and regulators could work with. An idea achievable in code still fails where its use requires the cooperation of institutions that refuse it, here exchanges and the regulators behind them.

### 4.5 What the critics got right and wrong

The critics' central claim about the political programme was right. Barlow's independence did not happen [4]. May's prediction that anonymous commerce would erode the state's power to tax has not come true [2]. Odlyzko's scepticism about micropayments holds (paper 36). Golumbia's charge that the ideology was politically extreme [11] is a claim about ideology and discourse, which this paper does not code. But the programmes most associated with that ideology, escape from states and from taxation, are the ones that failed most clearly.

The critics were wrong where they predicted that nothing durable would come of the technology. Validity anyone can check, a supply rule that has held for seventeen years, programmable contracts and permissionless deployment are real and in use. Chainalysis's crime estimates [13] measure the size of the misuse. They do not show that the technology lacks legitimate uses, which other papers of this series document.

### 4.6 Who uses the systems now

A second test of the pattern is to ask who uses the parts that were carried out. If the systems had realised the political programme, their main users would be people and organisations outside the existing financial order. Instead, by late 2026 the most rapidly growing uses were by regulated institutions.

**Table 2. Institutional uses of public-chain infrastructure (examples, 2025–26)**

| Use | Example | Source |
|---|---|---|
| Bank deposit tokens on public chains | JPMorgan's JPM Coin on Base (November 2025) and Ethereum (October 2026) | [26] |
| Bank-issued stablecoins | SoFi's SoFiUSD to all its banking customers (May 2026); Banking Circle's EURI | [27][28] |
| Tokenised real-world assets | Market of about $46.3 billion (October 2026) | [29] |

Each of these uses takes the parts of the programme that software enforces, such as a verifiable shared ledger, programmable settlement and permissionless deployment, and combines them with the parts the founders hoped to escape, now written into law such as the GENIUS Act [30]: licensed issuers, identity checks, the ability to freeze and comply with courts. The founders' code turned out to be useful to the institutions their politics opposed. That is consistent with the pattern in §4.3, and it is the strongest evidence that the technical programme stands on its own.

## 5. The four lenses

### 5.1 Technical

The technical programme was carried out more fully than any other. Cryptography and consensus did what the cypherpunks and Nakamoto claimed: they let strangers agree on a ledger and verify it without trusting each other. Where the technology fell short, as in operator concentration or privacy, the cause was usually economic or institutional rather than a failure of the code.

The technical programme also grew beyond what the founders described. Zero-knowledge proofs, which let one party prove a statement without revealing the data behind it, moved from theory to production. Rollups separated execution from settlement. Neither appears in the founding texts, though both serve their aims: Chaum's selective disclosure in the first case, and Nakamoto's verification without trust in the second. In technology, the programme was not only carried out but extended.

### 5.2 Economic

Economic forces reshaped the ideas that survived. Economies of scale concentrated mining and staking (§3). Convenience moved most users to custodians. Bundling and flat rates beat micropayments. Fixed supply produced an asset held mostly for its expected price, not a currency used for everyday payment. The economics favoured intermediaries again, now operating on new rails.

The cooperative principle of member economic participation fared no better than democratic control. Token distributions rewarded early holders and insiders, and the return on many tokens depended on new buyers, a structure paper 35 traced in play-to-earn games. The cooperatives that last pay members from the surplus of a real service. Few token systems were designed that way, and those that came closest, such as fee-sharing protocols, look more like conventional firms with tradable shares.

### 5.3 Institutional

The institutional programme failed most clearly. States did not lose jurisdiction; they extended it to exchanges, stablecoin issuers and, in some cases, developers (paper 22). Token voting did not reproduce cooperative democracy (paper 21). Commons projects needed the curation of outside institutions to work (paper 37). The systems found their place inside existing institutions rather than replacing them: as infrastructure for regulated stablecoins, tokenised assets and payments (Table 2).

The institutional story is not only one of defeat. Some institutions changed in response. Regulators wrote rules for stablecoins, tokenised securities and custody that did not exist in 2015. Banks learned to issue on public chains. Courts developed doctrine on code, liability and developers' responsibility. The founders hoped to escape institutions. What they did instead was give institutions a new tool and a reason to adapt.

### 5.4 Human and ecological

The human side of the programme was a hope that individuals would hold their own keys, their own data and their own money. Most did not want to. They preferred custodians who could recover a lost password, platforms that moderate, and wallets that hide complexity. Bluesky's under-1-per-cent independent hosting [22] is typical. That is not a failure of individuals; it reflects the real costs of self-custody and self-hosting. The ecological cost of proof-of-work, which none of the founding texts anticipated, is the subject of paper 25.

## 6. Synthesis

The ideas behind web3 split cleanly along one line. Ideas that software can enforce among willing participants were mostly carried out: anyone can verify the ledger, the supply rule holds, contracts run as written, and anyone can deploy. Ideas that needed people outside the system to change were mostly dropped or softened: states keep jurisdiction, commerce stays taxable, token voting is not democracy, and most users choose intermediaries. Privacy, achievable in code but resisted by institutions, sits at the boundary and shows the mechanism.

This is a smaller result than the founders promised and a larger one than the critics allowed. The systems did not dissolve the state or the bank. They did create a kind of shared record and programmable money that no single party controls, now used largely by the institutions they were meant to replace. The first anthology's own summary records a similar shape for its internal programme. Among the claims it deflated was that its internal structure could supply forgery resistance by itself; the security gap, it concluded, "is bought by anchors" from outside [20]. Here too, what the system could enforce internally stood, and what had to come from outside was bought or given up.

## 7. The strongest case against

**"Eighteen years since Bitcoin is too short; political change takes generations."** Perhaps. The coding is a snapshot at 2026, and §8 lists what would change it. But Barlow and May wrote thirty or more years ago and predicted change within years, and the direction of travel since then has been toward more regulation, not less.

**"The coding is subjective."** It is, which is why the borderline codes are flagged and every combination tested. The pattern survives 97.8 per cent of recodings, and the paper reports which codes carry it. A reader who disagrees with a specific code can change it in the script and rerun.

**"The 'code versus institution' classification smuggles in the conclusion."** The classification asks a question that can be answered before looking at outcomes: could the idea be achieved if everyone outside the system ignored it? Privacy is classified as code and coded as dropped, against the pattern, which shows the classification is not tuned to outcomes. But two institution-kind ideas are close to circular, as §4.3 admits, and recoding them narrows the gap to 0.29.

**"Institutional adoption is co-option, and shows the movement failed."** Whether it counts as failure depends on which programme one holds the systems to. Measured against Barlow and May, it is failure. Measured against Nakamoto's narrower aim, a ledger strangers can verify without a trusted party, institutional use is a kind of success: banks now use a ledger they do not control alone. The paper's coding records both readings, as institution-kind ideas dropped and code-kind ideas carried out.

**"Escape from jurisdiction did happen: ask sanctioned states and hackers."** Chainalysis's estimates show sanctions evasion and theft at scale [13], and people in countries with capital controls use stablecoins to move money abroad. That is real escape for those willing to break, or work around, particular laws. It is not the lawful sphere beyond states that Barlow declared, and states have responded with sanctions, prosecutions and licensing. The paper codes the idea as dropped but borderline, and the sensitivity test includes the alternative.

**"Cooperatives and commons were never the founders' ideas."** True of Bitcoin's founders, less so of later DAO and public-goods advocates who borrowed the vocabulary. Including them tests whether web3 delivered what it later claimed, not only what it first promised.

**"The critics were right about everything that matters."** The harm is real: illicit flows estimated at over $150 billion in 2025 alone [13] and losses to ordinary users. But the claim that the technology has no durable use is contradicted by its adoption inside the institutions the critics trust, such as banks issuing stablecoins and settlement systems tokenising securities.

## 8. What would change the conclusion

- A major jurisdiction losing practical control over taxation or payments because of cryptocurrencies would move "escape from jurisdiction" and "anonymous commerce" toward carried out.
- Privacy-preserving payments becoming the default on a widely used regulated rail would move privacy to carried out and weaken the institutional explanation.
- A large DAO adopting one-member-one-vote governance with broad participation would move democratic control.
- A failure of the validity property on a major chain, such as nodes accepting invalid blocks at scale, would undo the technical result.

## 9. What is declined

The paper does not attempt a full intellectual history, a survey of every manifesto or a biography of the founders. It does not code ideology or discourse, including Golumbia's thesis. It codes outcomes. It does not measure each idea quantitatively; the codes are judgements on cited evidence, tested for sensitivity. It omits several traditions, including Austrian monetary economics, the free-software movement and the hacker ethic, each of which deserves a paper of its own.

## Related papers in this series

Paper 1 (*What a Blockchain Is For*) treats what ledgers do. Paper 21 (*Ruling a Protocol*) treats token governance. Paper 22 (*Code, Law and Jurisdiction*) treats how law applies. Paper 24 (*Privacy on a Public Ledger*) treats privacy. Paper 31 (*What Trust Is*) treats validity as the property that needs no trust. Paper 33 (*Social Networks Without Owners*) treats data ownership. Paper 40 (*The Series Read Together*) gathers the series.

## Appendix A. Computation

`code/39-ideas/ideas.py`, output in `output.txt`: fourteen ideas coded C/P/D (1/0.5/0) and classified by kind; mean by kind; all 3¹¹ = 177,147 one-step recodings of the eleven borderline ideas; gap distribution; adversarial recoding.

## Claim status summary

| Claim | Status |
|---|---|
| Chaum (1985) anonymous credentials and cash | reported [1] |
| May manifesto (1988, posted Nov 1992); "True Name"; "wire clippers" | reported [2] |
| Hughes (9 Mar 1993): "Privacy is necessary…"; "Cypherpunks write code" | reported [3] |
| Barlow (8 Feb 1996, Davos) declaration | reported [4] |
| Nakamoto (2008): payments "without going through a financial institution" | reported [5] |
| Wood (2014) Web 3.0; Buterin credible neutrality; Weyl et al. (2022) DeSoc | reported [6][7][8] |
| ICA seven principles (1995); Ostrom (1990) | reported [9][10] |
| Golumbia (2016); Odlyzko (2003) | reported [11][12] |
| Illicit receipts >$150bn (2025); theft ~$3.4bn, mostly centralised services (2025) | reported [13][15] |
| Top two Bitcoin pools 45.6% (Dec 2026) | reported [14] |
| GENIUS Act freeze/seize capability; Tornado sanctions 2022, lifted 2025; OFAC-compliant blocks ~63% (2022) | reported [30][18][19][31] |
| EU AMLR from 10 Jul 2027, bars anonymity-enhancing coins; DAC8 from Jan 2026 | reported [32][33] |
| Rollup value mostly at Stage 0/1; Bluesky <1% independent hosting; DAO voting concentrated | reported [21][22][23][24] |
| Code-kind ideas 0.71, institution-kind 0.29; gap > 0 in 97.8% of 177,147 recodings; 0.29 if jurisdiction/taxation recoded partly | coded (Table 1), sensitivity-tested |
| ~$22bn in Stage 1 rollups vs ~$88k Stage 2 (8 Dec 2026) | reported [21] |
| Bluesky 41.41m accounts; ~98k ever-posting on independent servers | reported [22][23] |
| JPM Coin on Base/Ethereum; SoFiUSD; EURI; tokenised RWAs ~$46.3bn | reported [26][27][28][29] |
| Privacy dropped where it collided with law | interpretation (§4.4) |

## References

[1] D. Chaum (1985). Security without identification: transaction systems to make Big Brother obsolete. *Communications of the ACM* 28(10), 1030–1044. https://nakamotoinstitute.org/library/security-without-identification/

[2] T. C. May (1988/1992). The crypto anarchist manifesto. https://www.activism.net/cypherpunk/crypto-anarchy.html

[3] E. Hughes (1993). A cypherpunk's manifesto. 9 March 1993. https://www.activism.net/cypherpunk/manifesto.html

[4] J. P. Barlow (1996). A declaration of the independence of cyberspace. Davos, 8 February 1996. https://www.eff.org/cyberspace-independence

[5] S. Nakamoto (2008). Bitcoin: a peer-to-peer electronic cash system. https://bitcoin.org/bitcoin.pdf

[6] G. Wood (2014). ĐApps: what Web 3.0 looks like. https://gavwood.com/dappsweb3.html

[7] V. Buterin (2020). Credible neutrality as a guiding principle. https://nakamoto.com/credible-neutrality

[8] E. G. Weyl, P. Ohlhaver and V. Buterin (2022). Decentralized society: finding Web3's soul. SSRN 4105763. https://papers.ssrn.com/abstract=4105763

[9] International Co-operative Alliance (1995). Statement on the Co-operative Identity. https://ica.coop/en/cooperatives/cooperative-identity

[10] E. Ostrom (1990). *Governing the Commons: The Evolution of Institutions for Collective Action.* Cambridge University Press.

[11] D. Golumbia (2016). *The Politics of Bitcoin: Software as Right-Wing Extremism.* University of Minnesota Press. https://muse.jhu.edu/book/93895

[12] A. Odlyzko (2003). The case against micropayments. https://www-users.cse.umn.edu/~odlyzko/doc/case.against.micropayments.txt

[13] The Block (2026). Crypto crime topped $150 billion in 2025 as state-backed actors scaled onchain: Chainalysis. January 2026. https://www.theblock.co/post/384753

[14] mempool.space (2026). Mining pools, blocks found in the past month (retrieved 8 December 2026). https://mempool.space/graphs/mining/pools

[15] Chainalysis (2025). 2025 crypto theft reaches $3.4 billion. 18 December 2025. https://www.chainalysis.com/blog/crypto-hacking-stolen-funds-2026/

[16] Crypto Briefing (2026). Lido staked ether share drops to lowest since 2022 (21.9%). 30 November 2026. https://cryptobriefing.com/lido-staked-ether-share-drops-lowest-since-2022/

[17] Fenwick (2025). Congress enacts comprehensive stablecoin legislation: key provisions and implications of the GENIUS Act. July 2025. https://www.fenwick.com/insights/publications/congress-enacts-comprehensive-stablecoin-legislation-key-provisions-and-implications-of-the-genius-act

[18] US Department of the Treasury (2022). U.S. Treasury sanctions notorious virtual currency mixer Tornado Cash. 8 August 2022. https://home.treasury.gov/news/press-releases/jy0916

[19] Venable LLP (2025). A legal whirlwind settles: Treasury lifts sanctions on Tornado Cash. April 2025. https://www.venable.com/insights/publications/2025/04/a-legal-whirlwind-settles-treasury-lifts-sanctions

[20] Where We Stand (dated 6–7 November 2026). First anthology (Derivation of Value) summary of orders 1–34. `anthology-2/dov-papers/where-we-stand.md`

[21] ETHBEAT (formerly L2BEAT) (2026). Stages; Scaling summary: rollups by value secured. Retrieved 8 December 2026. https://ethbeat.org/stages ; https://ethbeat.org/scaling/summary

[22] Kuba Suder. Bluesky handle directory: PDS list (retrieved 9 December 2026). https://blue.mackuba.eu/directory/pdses

[23] Bluesky (2026). Bluesky 2025 transparency report. 29 January 2026. https://bsky.social/about/blog/01-29-2026-transparency-report-2025

[24] R. Fritsch, M. Müller and R. Wattenhofer (2022). Analyzing voting power in decentralized governance: who controls DAOs? arXiv:2204.01176. https://arxiv.org/abs/2204.01176

[25] X. Sun, C. Stasinakis and G. Sermpinis (2022). Decentralization illusion in decentralized finance: evidence from tokenized voting in MakerDAO polls. arXiv:2203.16612; *Journal of Financial Stability* 73 (2024). https://arxiv.org/abs/2203.16612

[26] The Block (2025, 2026). JPMorgan officially rolls out "JPM Coin" deposit token on Base, 12 November 2025; JPMorgan expands "JPM Coin" deposit token to Ethereum for institutional clients, 19 October 2026. https://www.theblock.co/

[27] American Banker (2026). SoFi launches native stablecoin to all its banking customers. 28 May 2026. https://www.americanbanker.com/news/sofi-launches-native-stablecoin-to-all-its-banking-customers

[28] Ledger Insights. Banking Circle launches MiCAR-compliant stablecoin (EURI). https://www.ledgerinsights.com/banking-circle-launches-micar-compliant-stablecoin/

[29] Crypto Briefing (2026). Tokenized real-world asset market hits $46.3B as Treasuries lose their majority. 26 October 2026. https://cryptobriefing.com/tokenized-rwa-market-hits-46-billion/

[30] Guiding and Establishing National Innovation for U.S. Stablecoins (GENIUS) Act, Public Law 119-27 (2025). https://www.congress.gov/119/plaws/publ27/PLAW-119publ27.htm

[31] The Block (2022). 63% of Ethereum transaction blocks are now OFAC-compliant. October 2022. https://www.theblock.co/post/180158 ; later decline: https://www.theblock.co/post/230179

[32] Regulation (EU) 2024/1624 on the prevention of the use of the financial system for money laundering or terrorist financing (AMLR), applying from 10 July 2027. https://eur-lex.europa.eu/eli/reg/2024/1624/oj

[33] Council Directive (EU) 2023/2226 (DAC8) on administrative cooperation in taxation, crypto-asset reporting from 1 January 2026. https://eur-lex.europa.eu/eli/dir/2023/2226/oj

*v0.2 (9 December 2026), after a fresh-reviewer cold read and reference audit: robustness restated (gap negative in some recodings, not only the adversarial one; now 11 borderline codes, 177,147 recodings, 97.8% positive); circularity of jurisdiction/taxation codes admitted and tested (gap 0.29); one definition of "kind" used, with the wider definition reported (gap 0.62); GENIUS freeze claim sourced to the statute; censorship sourced (63% OFAC-compliant blocks); crime and theft figures characterised correctly; privacy delistings and AMLR, DAC8 sourced; Storm prosecution noted; Wood "gave" Web 3.0 its blockchain meaning; time spans fixed; jurisdiction-evasion objection added; Golumbia's thesis described as ideology and discourse.*

*Corrected in place, 18 December 2026: Appendix A's recoding count corrected to 3¹¹ = 177,147. See the errata.*
