---
title: "Code, Law and Jurisdiction"
subtitle: "Where liability lands when software runs without an owner: nine cases from 2023 to 2026 coded by what the defendant did, and what they say about developers, operators, governors, validators and users"
series: "The Second Anthology"
part: "V. Governance, institutions and people"
number: 22
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (a coded liability map of nine cases in three jurisdictions, read against EU law, with a test of which rules fit), with a synthesis of the law in force in the US, EU, Netherlands and UK as of December 2026"
---

# Code, Law and Jurisdiction

*Where liability lands when software runs without an owner: nine cases from 2023 to 2026 coded by what the defendant did, and what they say about developers, operators, governors, validators and users*

The Second Anthology · Paper 22 · v0.2 draft · 8 December 2026

---

## Abstract

"Code is law" began as a warning, that software architecture regulates behaviour as surely as statutes do, and became a boast, that a program running on a blockchain answers to no one. Law has spent the decade since testing the boast. This paper asks where legal liability has actually landed when software runs without an owner, and what decides it. It codes nine cases from 2023 to 2026 in three legal systems (US sanctions, criminal, commodities, securities and civil law, Dutch criminal law and English civil law), read against EU law, on five factors: whether the defendant could change the code, operated an off-chain service, took fees or profit, had evidenced knowledge of illicit use, or held a governance role. Three findings follow. First, no case in the set imposed liability for writing code alone: the Fifth Circuit held in November 2024 that Tornado Cash's immutable contracts were not property that could be sanctioned, and a New York court held in March 2026 that it "defies logic" to make the drafter of smart-contract code liable for a third party's misuse (Proposition 1). Second, every case in which liability was found or admitted combined a service or profit with knowledge of illicit use, control of the code, or a governance role: the Samourai Wallet founders, sentenced to five and four years in November 2025, ran a mixing coordinator and took fees with evidence of knowing; Alexey Pertsev was sentenced to 64 months in the Netherlands in 2024; and Ooki DAO was held to be a "person" liable under US commodities law. Lido, where governing investors were held plausibly to be general partners at the pleading stage, points the same way (Proposition 2). With the paper's codes six simple rules fit all nine cases; the shared structure depends on some contestable codes, but two rules survive every recoding tested: a service or profit, together with control of the code or knowledge of illicit use. Third, the law in force has moved in two directions at once: the United States stepped back from "regulation by prosecution" in April 2025 and dropped its Tornado Cash sanctions and its inquiry into Uniswap Labs, while the European Union's MiCA transitional period ended on 1 July 2026 and its anti-money-laundering regulation will bar providers from handling anonymous accounts and privacy coins from 10 July 2027. Roman Storm's case shows both: convicted in August 2025 on one count of conspiracy to run an unlicensed money transmitter, with the jury hung on laundering and sanctions, and facing a retrial in April 2027, with his acquittal motion still undecided. The practical map is that liability follows what people do around code, not the code: operating, profiting, knowing and governing. Legal wrappers such as Wyoming's DUNA, adopted by Uniswap's governance in September 2025, aim to cap the last of these.

## Plain-language summary

People sometimes say that computer code running on a blockchain is beyond the reach of the law, because no one owns or controls it. Courts and governments have been testing that idea. This paper looks at nine cases from the past four years in the United States, the Netherlands and England, and asks who ended up responsible and why.

The pattern is fairly clear. Writing software and publishing it has not, in these cases, made anyone legally liable on its own. A US appeals court said that a privacy tool's unchangeable code could not be put under sanctions because no one owns it, and another court said it made no sense to blame the authors of an exchange's code for scams other people ran on it. What has made people liable is what they did around the code: running a website or a server that people used, charging fees, knowing that criminals were using the service, or holding voting power over the project. The founders of one privacy wallet went to prison after messages showed they knew what their service was used for. A developer in the Netherlands was sentenced to more than five years. A US regulator won a case against a DAO, the group that governed a trading protocol, treating it as a legal person. And a California court said that investors who governed another protocol might be treated as business partners, personally responsible for its debts.

The rules are also changing. In 2025 the US government said it would stop prosecuting software makers for what their users do unless they broke the law on purpose, and it lifted sanctions on the privacy tool. Europe went the other way, with a full licensing regime for crypto services from July 2026 and a ban on anonymous accounts at crypto providers from 2027. Some projects have responded by forming legal entities designed to protect their voters from personal liability.

## 1. The question

When software runs on a public ledger without an owner, where does legal liability land, and what decides whether it lands on a developer, an operator, a governor, a validator or a user?

The question follows from the series' first principles. A ledger replaces some trusted parties with rules that anyone can check (paper 1), but law addresses persons, not rules. Every public blockchain therefore raises the question of which persons answer for what the rules do. The answer matters for builders, who need to know what they can safely publish; for users, who need to know what protection they have; and for the systems themselves, since liability shapes who is willing to run the services that make a protocol usable.

The paper's answer, in brief: in the cases to date, liability has followed conduct around code (operating services, taking fees, knowing of illicit use, and governing) rather than authorship; the law in force differs sharply between the United States and the European Union and is still moving; and legal wrappers are an attempt to contain the liability of governance.

## 2. Background

### 2.1 "Code is law"

Lawrence Lessig's *Code and Other Laws of Cyberspace* (1999) argued that software architecture is a form of regulation: what a system makes possible or impossible constrains behaviour as law does, and often more effectively [18]. The phrase "code is law" summarised that argument. In blockchain circles it was taken further, to mean that the outcome of a smart contract is legitimate because the code allowed it, an idea tested in 2016 when Ethereum's community chose to reverse the effects of the attack on The DAO by changing the chain. The episode is instructive in both directions. The attacker had used the contract exactly as written, and some argued that the funds were therefore lawfully theirs; most of Ethereum's community disagreed and coordinated a hard fork that returned the funds, while a minority continued the unaltered chain as Ethereum Classic. The lesson drawn by many was that "code is law" holds only as long as the people who run the software accept the outcome, which places the final authority not in the code but in the community that chooses which code to run. That is the community whose members the law can reach. De Filippi and Wright (2018) described the resulting tension as a contest between "lex cryptographica", rules enforced by code, and the law of states, and predicted that states would regulate the intermediaries around blockchains where they could not regulate the code [19].

### 2.2 Who is involved

A public protocol involves several kinds of actor:

- **Developers** write and publish code. Some deploy it in a form no one can change (immutable); others retain keys or governance powers that can upgrade it.
- **Operators** run services around the code: websites and interfaces, relayers that submit transactions for users, coordinator servers, indexers.
- **Governors** hold tokens that vote on upgrades, parameters and treasuries (paper 21).
- **Validators and block producers** include transactions in blocks.
- **Users** send transactions.

### 2.3 The legal hooks

Each legal regime looks for a person and a hook. US sanctions law (IEEPA) lets the President, through the Treasury's Office of Foreign Assets Control, block "property" in which a foreign country or national has an interest. US money transmission law (18 U.S.C. § 1960) criminalises running an unlicensed money transmitting business, which includes failing to register or obtain a state licence and, separately, transmitting funds known to be criminal proceeds. Money laundering law in the US and the Netherlands punishes handling criminal proceeds with knowledge, which Dutch law extends to conscious acceptance of the risk. US commodities and securities law requires registration of certain trading venues and offerings. Partnership law makes the partners of an unincorporated business jointly liable for its debts. And English law asks whether one party owes another a fiduciary duty, a duty to act in their interest. MiCA, the EU's Markets in Crypto-Assets Regulation, licenses crypto-asset service providers (CASPs), and its anti-money-laundering regulation (AMLR) sets customer-due-diligence duties.

### 2.4 Terms used below

- **Immutable contract**: a smart contract with no mechanism by which anyone can change its code.
- **Non-custodial**: a service that never takes control of users' funds.
- **Mixer**: a service that pools users' funds to break the link between sender and recipient.
- **Legal wrapper**: a legal entity formed to represent a DAO in the off-chain world.

## 3. State of the art

### 3.1 Sanctions and immutable code

On 8 August 2022 the US Treasury sanctioned Tornado Cash, a mixer on Ethereum, including the addresses of its smart contracts. In *Van Loon v. Department of the Treasury* the Fifth Circuit held on 26 November 2024 that the Treasury had exceeded its authority: Tornado Cash's immutable contracts could not be owned, controlled or altered by anyone, and so were not "property" under IEEPA [1]. The holding was limited to immutable contracts; mutable ones, controlled by people, were outside it. The Treasury removed the sanctions on 21 March 2025, while saying it would continue to monitor transactions that might involve North Korean hackers [2].

### 3.2 Criminal cases against developers and operators

*Netherlands.* Alexey Pertsev, a Tornado Cash developer, was convicted by a Dutch court on 14 May 2024 of facilitating money laundering, involving about $1.2 billion in crypto between 2019 and 2022, and sentenced to 64 months [4]. He has appealed, and in February 2025 was released from pretrial detention under electronic monitoring to work on the appeal [4].

*United States, Tornado Cash.* Roman Storm, a co-founder, was tried in New York in 2025. In August 2025 the jury convicted him on a count of conspiracy to operate an unlicensed money transmitting business and did not reach a verdict on the charges of money laundering and sanctions evasion, which together could carry up to 40 years [3]. His motion for acquittal, filed in September 2025 and argued in April 2026, was undecided in August 2026, when the court set a retrial on the unresolved counts for 26 April 2027 [3], and we found no ruling on it by early December 2026. The same judge, Katherine Polk Failla, presides over Storm's case and *Risley* (below).

*United States, Samourai Wallet.* Keonne Rodriguez and William Lonergan Hill, founders of a Bitcoin wallet with a mixing service called Whirlpool, were sentenced on 6 and 19 November 2025 to five and four years in prison for a conspiracy to operate a money transmitting business that knowingly transmitted over $237 million of criminal proceeds; the prosecution cited messages in which Rodriguez called mixing "money laundering for bitcoin" [5].

### 3.3 Civil and regulatory cases

*Ooki DAO.* The Commodity Futures Trading Commission sued Ooki DAO, which governed a leveraged trading protocol, for offering illegal off-exchange trading. On 8 June 2023 a federal court entered a default judgment holding that the DAO was a "person" under the Commodity Exchange Act, imposing a penalty of $643,542 and ordering its website shut down [6]. The CFTC's enforcement director called it "a wake-up call to anyone who believes they can circumvent the law by adopting a DAO structure" [6].

*Lido DAO.* In *Samuels v. Lido DAO*, a token buyer sued the DAO and investors who participated in its governance. On 18 November 2024 a California federal court, denying a motion to dismiss, held that the plaintiff had plausibly alleged the DAO was a general partnership and that three venture investors, Paradigm, Andreessen Horowitz and Dragonfly, could be general partners because of their roles in governance, observing that "Lido's alleged actions are not those of an autonomous software program — they are the actions of an entity run by people" [7].

*Uniswap.* In *Risley v. Uniswap Labs*, buyers of scam tokens traded through the Uniswap protocol sued its developer. The federal securities claims were dismissed in 2023 and the dismissal affirmed on appeal; the remaining state-law claims were dismissed with prejudice on 2 March 2026, the judge reiterating her earlier reasoning that it "defies logic" to hold the drafter of smart-contract code liable for a third party's misuse of a decentralised platform [9]. Separately, the Securities and Exchange Commission closed its investigation of Uniswap Labs without action in February 2025, having sent a Wells notice in April 2024 alleging the protocol operated as an unregistered exchange and broker-dealer [10].

*Bitcoin developers.* In *Tulip Trading v. Van der Laan*, a company claiming to own bitcoin whose keys were lost argued that the developers who control Bitcoin's main software repositories owed it a fiduciary duty to write code recovering the coins. On 3 February 2023 the English Court of Appeal held that there was a serious issue to be tried, reversing a decision that the claim had no real prospect [8]. The Court of Appeal decided only that the question deserved trial. Tulip discontinued the claim in April 2024, shortly after the High Court found in a separate case that its owner, Craig Wright, was not Bitcoin's creator [22], so no court has decided the question.

### 3.4 Policy shifts

*United States.* On 7 April 2025 Deputy Attorney General Todd Blanche issued a memorandum, "Ending Regulation by Prosecution", directing prosecutors not to target exchanges, mixing and tumbling services or offline wallets "for the acts of their end users or unwitting violations of regulations", not to charge regulatory violations such as unlicensed money transmission without evidence that the defendant acted willfully, and disbanding the department's National Cryptocurrency Enforcement Team [11]. The Samourai and Storm cases continued under the memo, both resting on evidence or allegations of willful conduct. On 21 August 2025, after Storm's verdict, the acting head of the Criminal Division said that where "software is truly decentralized and solely automates peer-to-peer transactions" and no third party has custody of user assets, new unlicensed-money-transmitting charges against a third party would not be approved, while other charges could apply where there is criminal intent [23]. Congress passed a stablecoin law, the GENIUS Act, in July 2025 (paper 6). The market-structure bill known as the CLARITY Act passed the House in July 2025, but a Senate cloture vote on proceeding to it failed on 15 September 2026, and it may need to be reintroduced in the new Congress in January 2027 [12].

*European Union.* MiCA applied in full from 30 December 2024, with a transitional period for existing providers that ended on 1 July 2026, after which unauthorised CASPs had to stop onboarding EU clients and wind down [13]. MiCA's recital 22 states that crypto-asset services "provided in a fully decentralised manner without any intermediary" should not fall within its scope, but no operative article defines decentralisation [14], [15]. Commentators read the recital narrowly: if any part of a service is performed by an identifiable intermediary, or if its code can be modified by individuals, MiCA likely applies [14]. The AMLR, adopted in 2024, will bar crypto-asset service providers from maintaining anonymous accounts and handling privacy-enhancing coins from 10 July 2027, when it applies (Regulation (EU) 2024/1624) [17].

### 3.5 Legal wrappers

Wyoming enacted the Decentralized Unincorporated Nonprofit Association (DUNA) Act on 7 March 2024, giving DAOs a legal form that can contract, hold bank accounts, sue and be sued and pay taxes; Andreessen Horowitz's crypto general counsel, who advised on the bill, called it a "major breakthrough" [16]. Uniswap's governance adopted the form in September 2025, voting 53 million to none to establish "DUNI", a Wyoming DUNA intended to handle off-chain obligations such as contracts and taxes and to protect governance participants from personal exposure to legal or tax liabilities arising from collective governance actions [20], [21].

### 3.6 The gap

The cases are usually discussed one at a time, by regime. What is missing is a view across them that asks what the defendants who were held liable had in common with each other and not with those who were not. That is the investigation.

## 4. Investigation

The script `code/22-code-law/liability.py` codes each case and tests candidate rules; its output is in `output.txt` (Appendix A). The coding is a judgement by the author from the sources cited, and the script prints every code so a reader can dispute it.

### 4.1 Coding

Each case is coded on five factors, each 1 if present for the defendant:

- **U** the defendant could change the code at issue (an upgrade key, admin role or governance control);
- **O** the defendant operated an off-chain service used by the protocol's users;
- **F** the defendant took fees or profit from the service or protocol;
- **K** knowledge of specific illicit use, or of the harm, was alleged with evidence;
- **G** the case relied on the defendant's role in the protocol's governance (votes, governance tokens or DAO membership); founding or owning the company that runs a service is not counted.

Outcomes are coded 1 where liability was found or admitted, 0 where it was rejected or the matter closed without action, and 0.5 where the result is partial, pending or only plausible at the pleading stage.

| Case | Regime, date | U | O | F | K | G | Outcome |
|---|---|---|---|---|---|---|---|
| Van Loon v. Treasury | US sanctions, Nov 2024 | 0 | 0 | 0 | 0 | 0 | 0 |
| US v. Storm | US criminal, Aug 2025 | 0 | 1 | 1 | 1 | 1 | 0.5 |
| Netherlands v. Pertsev | Dutch criminal, May 2024 | 0 | 1 | 1 | 1 | 1 | 1 |
| US v. Rodriguez and Hill (Samourai) | US criminal, Nov 2025 | 1 | 1 | 1 | 1 | 0 | 1 |
| CFTC v. Ooki DAO | US commodities, Jun 2023 | 1 | 1 | 1 | 0 | 1 | 1 |
| Samuels v. Lido DAO | US civil, Nov 2024 | 1 | 0 | 1 | 0 | 1 | 0.5 |
| Tulip Trading v. Van der Laan | English civil, Feb 2023 (discontinued Apr 2024) | 1 | 0 | 0 | 0 | 0 | 0 |
| Risley v. Uniswap Labs | US civil, Mar 2026 | 0 | 1 | 1 | 0 | 0 | 0 |
| SEC inquiry into Uniswap Labs | US securities, Feb 2025 | 0 | 1 | 1 | 0 | 0 | 0 |

Some codes deserve comment. Tornado Cash's core contracts were made immutable in 2020, so Storm and Pertsev are coded U = 0; both are coded O = 1 for the website and the relayer arrangements around the contracts, F = 1 for their interest in the project's token, K = 1 for the prosecutions' evidence that they knew of laundering through the service, and G = 1 for their roles in its governance. Uniswap Labs operated the main interface and is a for-profit company holding UNI, and for part of the period (from October 2023 to December 2025) charged an interface fee, so it is coded O = 1 and F = 1; neither Uniswap matter relied on a governance role, so G = 0. Samourai had no protocol governance, so its founders are coded G = 0 under the narrowed definition. Tulip is coded 0 because the claim was abandoned after the arguable-issue ruling. Lido's investors are coded U = 1 because governance controlled upgrades. Tulip's defendants are coded U = 1 for their alleged control of Bitcoin's code repositories.

### 4.2 What the cases share

**Proposition 1 (code alone has not sufficed).** In none of the nine cases was liability found for authoring or publishing code without more. The one case in which the code itself was the target, *Van Loon*, held that immutable code cannot be owned and so cannot be sanctioned [1]; the case in which a developer was sued for third parties' use of its code, *Risley*, was dismissed [9]; and the one case resting on control of code alone, *Tulip*, established only that the question was arguable before the claim was abandoned [8], [22].

**Proposition 2 (liability pairs a service or profit with knowledge, control or governance).** In every case where liability was found or admitted, the defendant both operated a service or took profit (O or F) and had either knowledge of illicit use, control of the code, or a governance role (K, U or G). The cases where liability was rejected or abandoned lacked the second element.

The script tests this by enumerating 55 simple rules over the five factors, of the forms "A", "A and B", "A and B and C" and "A and (B or C)", and asking which agree with every settled outcome, treating a 0.5 as consistent with either prediction (output §4). Six fit: O and (U or K), O and (U or G), O and (K or G), F and (U or K), F and (U or G), and F and (K or G). No single factor fits, and every rule that fits pairs O or F with U, K or G.

The structure is sensitive to some codes, and the script tests five contestable recodings (output §5). If G is read broadly enough to count Samourai's founders as owners (G = 1), G alone fits, and 16 rules fit. If Pertsev is coded U = 1, on the ground that summaries of the Dutch judgment stress the founders' design choices and retained voting rights, 15 rules fit, though U alone still does not, because Tulip's defendants had control and no liability resulted. If the Uniswap defendants are coded G = 1 for the team's UNI holdings, only two rules fit. Recoding Storm U = 1 or Risley F = 0 changes nothing. Two rules fit under the paper's codes and under every recoding: O and (U or K), and F and (U or K). The robust finding is therefore narrower than the six-rule structure: in every coding tested, liability went with a service or profit together with control of the code or knowledge of illicit use. The role of governance (G) rests on Ooki and, at the pleading stage, Lido, and on how G is defined.

Two cautions limit what this shows. Nine hand-coded cases cannot single out a rule; the finding is what survives across codings, not any one rule. And the cases differ in regime: criminal cases turn on knowledge (K), civil and regulatory cases on control and governance (U and G). A reader who disputes a code can change it in the script and see which rules survive.

### 4.3 The map by actor

Combining the coded cases with the rules in force gives a liability map (output §3).

| Actor | Exposure in December 2026 | Basis |
|---|---|---|
| Author of immutable code, no service | Low | *Van Loon*; *Risley*; Blanche memo; MiCA recital 22 |
| Operator of an interface or relayer, taking fees | Medium | Storm's money-transmitting conviction; Pertsev; low where no knowledge (*Risley*, SEC closure) |
| Operator with evidence of knowing illicit use | High | Samourai (pleaded); Pertsev; criminal in the US and EU |
| Holder of upgrade or admin keys | Medium | Control is what *Van Loon* found absent; *Tulip* makes fiduciary duties arguable; MiCA likely applies |
| Governance voter with a large stake | Medium | *Lido* (partnership plausible); *Ooki* (DAO a "person"); wrappers aim to cap it |
| Validator or block producer | Low so far | No case found; sanctions screening is a voluntary practice (paper 10) |
| User | Regime-dependent | EU AMLR bars providers from anonymous accounts and privacy coins from 2027 |

Two cells deserve emphasis. The user row is the one most changed by 2027: a user who wants privacy will find that regulated providers in the EU cannot serve anonymous accounts or privacy coins, so privacy moves to self-custody and unregulated services, which is where the sanctions risk sits. And the validator row is empty of cases rather than of risk; it rests on the fact that no regime has yet tested whether including a transaction is a service.

The map has a clear gradient. Exposure rises with each step away from pure publication: from writing immutable code, to operating a service, to taking profit from it, to knowing what it is used for, to controlling or governing it. Each step adds a hook that some regime can grasp.

### 4.4 Two jurisdictions, two directions

**Proposition 3 (divergence).** Between 2024 and 2026 the United States narrowed the conduct it treats as criminal around non-custodial software, while the European Union widened the perimeter of licensed activity around crypto-assets.

In the United States the Blanche memo removed unwitting regulatory violations and end users' acts as bases for prosecution [11]; the Treasury lifted the Tornado Cash sanctions [2]; the SEC dropped its inquiry into Uniswap Labs [10]; and a court held a code author not liable for misuse [9]. But the cases already charged continued where willfulness was alleged, producing a conviction in Storm's case and prison sentences in Samourai's, and the market-structure law that would have defined the perimeter stalled [12]. In the European Union MiCA's transitional period ended on 1 July 2026 [13], its exemption for fully decentralised services is confined to a recital without an operative definition [15], and the AMLR will close anonymous accounts and privacy coins at regulated providers from 2027 [17]. The Netherlands convicted a developer under general laundering law [4].

The divergence creates a practical asymmetry. A non-custodial interface operated from the United States faces lower criminal exposure than in 2023, absent knowledge; the same interface serving EU users needs a MiCA licence unless it can show it is "fully decentralised", a status that no operative article defines and that commentators read narrowly [14].

### 4.5 Wrappers and what they contain

Legal wrappers are a response to Proposition 2's G element. If governance participation can make a token holder a general partner, as *Lido* found plausible, then a legal form that holds the DAO's off-chain obligations and limits members' liability addresses that exposure directly. Wyoming's DUNA does so for DAOs that adopt it [16], and Uniswap's DUNI is the largest adoption [21]. A wrapper does not change the O, F or K elements: an operator of a service who knows of illicit use is not shielded by the governance entity, and a wrapper may concentrate attention on the entity as a defendant, as Ooki showed a DAO can be one [6]. Wrappers also bear on MiCA: commentators read a DAO with a legal entity, or with concentrated voting power, as not fully decentralised [14], and paper 21 found the median DAO's Nakamoto coefficient to be 2.

That last point connects two papers. Furnari (2026) argues that a legal definition of decentralisation should require at least three independent decision-making centres, since "three is the smallest number at which a majority can form", and that binary legal classification cannot rely on statistical measures such as Gini or Nakamoto coefficients [15]. By the concentration measured in paper 21, most token-governed protocols would not meet a three-centre test, and so would sit inside MiCA's perimeter by either reading.

### 4.6 What the map implies for design

If liability follows the five factors, each factor corresponds to a design or organisational choice, and builders have in practice been making those choices with the cases in view.

*Control (U).* A protocol can deploy its core contracts without upgrade keys, or hand upgrade power to a governance process with a long delay. The first removes the hook that *Van Loon* found absent; the second moves it from developers to governors. Neither removes it from the services around the core.

*Operation (O).* The people who write a protocol's code need not be the people who run its interface. A protocol can publish its code and let independent parties operate interfaces, relayers and indexers. This does not remove the O element from the system; it moves it to whoever operates, who then bears it.

*Profit (F).* A developer entity that takes no fee from the protocol, funded instead by grants or token holdings, has less exposure on the cases than one that charges at the interface. The incentive is to place fee-taking activities in separate entities, and in jurisdictions with favourable rules.

*Knowledge (K).* An operator cannot avoid knowing that some users are criminals; public chain analytics make that general knowledge universal. What the criminal cases turned on was specific knowledge, shown by messages or by continued service after notice. Interfaces have responded by screening addresses against sanctions lists and blocking flagged ones, which limits specific knowledge at the cost of the censorship-resistance the protocol was built for.

*Governance (G).* Wrappers such as the DUNA limit members' personal liability for governance decisions. Delegation to identified professional delegates moves governance exposure to them. And governing less, as paper 21 discussed, removes decisions that could create liability at all.

The overall effect is a layered architecture: an immutable, unowned core with no fees, surrounded by operated, fee-taking, screened and wrapped services that carry the legal exposure. The law has not stopped decentralised protocols; it has sorted them into a part that is beyond its reach and a part that is fully within it. Whether the unowned core is useful without the services depends on whether users can reach it directly, which most cannot.

### 4.7 Three cases, walked through

*A developer publishes an immutable lending contract and no interface.* On the cases, exposure is low: no service, no fees, no control. If a third party builds an interface and runs it for profit, the exposure attaches to that third party.

*A team operates the main interface to its protocol, charges a fee and learns that a sanctioned group is using it.* The O and F elements are present; knowledge is now present too. Under the Blanche memo, US prosecution requires willfulness; continuing to serve a known sanctioned group would supply evidence of it. In the EU the interface is a service by an identifiable intermediary and needs authorisation.

*A venture fund holds a large share of a DAO's governance tokens and votes on its treasury.* Under *Lido* the fund may plausibly be a general partner, jointly liable for the DAO's debts, unless the DAO has a wrapper that limits members' liability. The fund's exposure turns on G and F, not on any line of code it wrote.

## 5. The four lenses

### 5.1 Technical

The cases reward a specific technical choice: immutability. *Van Loon* turned on the fact that no one could change Tornado Cash's contracts, and commentators on MiCA read modifiable code as a sign that a service is not decentralised [1], [14]. Immutability is also a cost, since immutable code cannot be fixed (paper 21, section 2.5). The law thus pushes builders towards the design that is hardest to govern, and towards separating the immutable core from the mutable services around it, which are where liability lands.

### 5.2 Economic

Liability follows profit. A developer who takes no fee from a protocol has, on the cases, little exposure; one who runs the interface and takes a fee has more. That creates an incentive to separate the people who write code from those who monetise it, and to place the monetising entities in favourable jurisdictions. It also makes interfaces, relayers and other operators the natural points of control, much as De Filippi and Wright predicted [19], so the economic rents of a protocol and its legal risk concentrate in the same places.

### 5.3 Institutional

Law has not answered the question "who is the protocol?" so much as replaced it with a set of narrower questions about persons: who ran the website, who took the fee, who knew, who voted. Each regime asks a different one. The result is coherent in outline, as Proposition 2 shows, but unpredictable at the edges, because the boundaries (what counts as knowledge, how much governance makes a partner, what is "fully decentralised") are set case by case. The CLARITY Act's failure to advance leaves the United States without a statutory perimeter [12]; MiCA's reliance on a recital leaves the EU's perimeter undefined at the point that matters most for DeFi [15].

### 5.4 Human and ecological

The human stakes are concrete: prison sentences of five and four years for the Samourai founders, 64 months for Pertsev pending appeal, and a retrial for Storm with up to 40 years at stake on the unresolved counts [3]–[5]. On the other side are the victims of the laundering those services carried, including the proceeds of North Korean hacks that the Treasury cited when it delisted Tornado Cash [2]. Privacy is itself a human interest that the law weighs against these: the AMLR's ban on anonymous accounts protects against laundering at the cost of financial privacy for every user of a regulated provider. No ecological dimension is specific to the question.

## 6. Synthesis

Across nine cases in three legal systems, read against EU law, liability has not attached to writing code. It has attached to what people do around code: operating services, taking profit, knowing what the service was used for, and controlling or governing it. Every finding of liability paired a service or profit with knowledge, control or governance; across every recoding tested, a service or profit together with control or knowledge is the part of that pattern that holds. The United States has narrowed criminal exposure for non-custodial software while leaving its civil perimeter undefined; the European Union has drawn a broad licensing perimeter whose exemption for decentralised services is undefined. Legal wrappers contain the liability of governance but not of operation or knowledge. "Code is law" holds in the narrow sense that immutable code has so far been beyond the law's reach; it fails in the sense that matters to people, because the law reaches everyone who touches the code for profit or power.

## 7. The strongest case against

*Nine cases are too few, and the coding is subjective.* Reply: agreed, and the paper says so: six rules fit, and the codes are printed for dispute. The six-rule structure is sensitive to the Samourai G, Pertsev U and Uniswap G codes; the narrower claim, a service or profit together with control or knowledge, survives every recoding the script tests (output §5), and a reader can test others.

*Pertsev shows that code alone can suffice.* The Dutch court convicted a developer of an immutable protocol. Reply: the conviction rested, as reported, on a finding that he consciously accepted that the funds passing through the service were criminal proceeds, together with his role in operating, governing and profiting from it, which is why he is coded O, F, K and G. Summaries of the judgment also stress the founders' design choices and their refusal to shelter behind the contracts' "autonomous functioning"; that is Proposition 1's weak point, since a court could treat design choices as conduct enough. If the appeal recasts the conviction as resting on design alone, Proposition 1 would fail.

*The US retreat is political and temporary.* Reply: possibly. The Blanche memo is policy, not law, and a later administration could reverse it. The court decisions (*Van Loon*, *Risley*) are law and would survive a change of policy; the memo would not.

*Wrappers make DAOs easier to sue.* A DAO with a legal entity has an address for service and assets to seize. Reply: yes, which is why section 4.5 says wrappers contain the liability of members, not of the DAO, and may concentrate it on the entity.

*Knowledge is universal, so K cannot discriminate.* Every operator of a popular service knows that some users are criminals. Reply: the criminal cases turned on specific knowledge, evidenced by messages or by continued service after notice, not on general awareness. If courts came to treat general awareness as sufficient, K would become near-universal for operators and Proposition 2 would reduce to "operators who profit are liable".

*Validators are omitted.* Reply: no case in the set addresses validators. Their exposure is real in principle, since they include transactions from sanctioned addresses, but untested; section 8 names what would change that.

## 8. What would change the conclusion

- A court imposing liability for publishing code with no service, profit, knowledge or control, for example a successful appeal outcome in Pertsev's case resting on authorship.
- A case against validators or block producers for including transactions from sanctioned or criminal addresses.
- An operative definition of decentralisation in EU or US law, which would replace the case-by-case boundary with a test.
- The CLARITY Act or a successor enacted with protections for non-custodial developers, which would turn the Blanche memo's policy into law.
- An acquittal in Storm's retrial, or a decision on his acquittal motion that rejects the money-transmitting theory for non-custodial software.

## 9. What is declined

- **Legal advice.** The map describes cases and rules; it is not advice for any person or project.
- **Tax.** The tax treatment of DAOs, tokens and wrappers varies widely and is left out.
- **Jurisdictions beyond four.** Singapore, Switzerland, the UAE, the UK's forthcoming crypto regime and others are omitted for length; the script's coding scheme extends to them.
- **Securities status of tokens.** Whether a given token is a security is left to paper 26 (tokens for things) and the regimes cited, since the Blanche memo removed it from criminal charging in the US.
- **Full texts of judgments.** The paper relies on court releases, law-firm summaries and press reports where judgments were not directly accessible, and cites them as such.

## Related papers in this series

Paper 1 (What a Blockchain Is For) for the replacement of trusted parties by rules; paper 6 (Stablecoins After the Rules) for the GENIUS Act and MiCA's stablecoin rules; paper 10 (The Order of Things) for builders' and relays' sanctions screening; paper 21 (Ruling a Protocol) for governance concentration and wrappers' role; paper 24 (Privacy on a Public Ledger) for mixers, privacy pools and the travel rule.

## Appendix A. Computation

`code/22-code-law/liability.py`, Python 3; output in `output.txt`.

- **§1** prints the nine coded cases with notes.
- **§2** tests six candidate rules and reports agreement (a 0.5 outcome is consistent with either prediction; "exact" counts agreement on the seven settled cases).
- **§3** prints the liability map by actor.
- **§4** enumerates all 55 rules of the forms A, A∧B, A∧B∧C and A∧(B∨C) over the five factors and lists those consistent with every case.
- **§5** reruns the enumeration under five contestable recodings and lists the rules that fit each.

## Claim status summary

| Claim | Status |
|---|---|
| Van Loon: immutable contracts not property; sanctions lifted 21 March 2025 | established [1], [2] |
| Storm convicted on § 1960 conspiracy, jury hung on others; retrial 26 April 2027 | reported [3] |
| Pertsev: 64 months (May 2024), on appeal | reported [4] |
| Samourai founders: five and four years (Nov 2025) | established (DOJ release) [5] |
| Ooki DAO a "person"; $643,542 | established (CFTC release) [6] |
| Lido investors plausibly general partners (pleading stage) | reported [7] |
| Tulip: serious issue to be tried on developers' fiduciary duties; claim discontinued April 2024 | established [8]; reported [22] |
| Risley dismissed; "defies logic" | reported [9] |
| Blanche memo directives | reported [11] |
| CLARITY Act cloture failed 15 September 2026 | reported [12] |
| MiCA transitional period ended 1 July 2026; recital 22 | established [13], [14], [15] |
| AMLR: anonymous accounts and privacy coins barred at providers from 2027 | reported [17] |
| DUNA Act (March 2024); Uniswap DUNI adopted (Sept 2025) | reported [16], [21] |
| Case codes | judgement (printed for dispute) |
| Proposition 1: code alone has not sufficed | derived from the coded cases |
| Proposition 2: liability pairs O or F with K, U or G (six rules fit); O or F with U or K survives all recodings tested | derived from the coded cases; sensitive to codes; not unique |
| Galeotti statement on § 1960 and decentralised software (21 Aug 2025) | reported [23] |
| Proposition 3: US narrowing, EU widening | judgement on reported facts |

## References

[1] Mayer Brown (2024). Federal appeals court tosses OFAC sanctions on Tornado Cash and limits federal government's ability to police crypto transactions. December 2024 (on *Van Loon v. Department of the Treasury*, 5th Cir., 26 November 2024). https://www.mayerbrown.com/en/pdf/insights/publications/2024/12/federal-appeals-court-tosses-ofac-sanctions-on-tornado-cash-and-limits-federal-governments-ability-to-police-crypto-transactions

[2] Willkie Farr & Gallagher (2025). United States removes economic sanctions against Tornado Cash. 25 March 2025. https://complianceconcourse.willkie.com/articles/united-states-removes-economic-sanctions-against-tornado-cash/

[3] The Block (2026). Tornado Cash developer Roman Storm's retrial pushed back to April 2027. 26 August 2026. https://theblock.co/news/regulation/2026-08-26-tornado-cash-roman-storm-retrial-april-2027-412761

[4] The Block (2025). Tornado Cash developer Alexey Pertsev gets nod for conditional release from prison to work on appeal. 7 February 2025. https://www.theblock.co/news/regulation/2025-02-07-tornado-cash-developer-alexey-pertsev-gets-nod-for-conditional-release-from-prison-to-work-on-appeal-339401

[5] US Attorney's Office, Southern District of New York (2025). Founders of Samourai Wallet cryptocurrency mixing service sentenced to five and four years in prison. November 2025. https://www.justice.gov/usao-sdny/pr/founders-samourai-wallet-cryptocurrency-mixing-service-sentenced-five-and-four-years

[6] Commodity Futures Trading Commission (2023). Release 8715-23: Statement on Ooki DAO default judgment. 9 June 2023. https://www.cftc.gov/PressRoom/PressReleases/8715-23

[7] Goldman, E. (2024). Decentralized Autonomous Organization (DAO) treated as general partnership for liability purposes: Samuels v. Lido DAO. Technology & Marketing Law Blog, 21 November 2024. https://blog.ericgoldman.org/archives/2024/11/decentralized-autonomous-organization-dao-treated-as-general-partnership-for-liability-purposes-samuels-v-lido-dao.htm

[8] Court of Appeal of England and Wales (2023). *Tulip Trading Ltd v Van der Laan and others* [2023] EWCA Civ 83, 3 February 2023. https://www.judiciary.uk/wp-content/uploads/2023/02/Tulip-v-Van-Der-Laan-judgment-030223.pdf

[9] The Block (2026). Uniswap wins full dismissal in long-running scam token class action. 2 March 2026. https://www.theblock.co/news/regulation/2026-03-02-uniswap-wins-dismissal-scam-token-class-action-391858

[10] The Block (2025). SEC drops Uniswap Labs investigation as agency continues crypto-friendly push. 25 February 2025. https://theblock.co/post/343353/sec-drops-uniswap-labs-investigation-as-agency-continues-crypto-friendly-push-wsj

[11] Steptoe (2025). Deputy Attorney General memorandum: Ending regulation by prosecution. April 2025 (on the memorandum of 7 April 2025). https://www.steptoe.com/en/news-publications/blockchain-blog/deputy-attorney-general-memorandum-ending-regulation-by-prosecution.html

[12] DLA Piper (2026). Senate fails to advance the CLARITY Act. 22 September 2026. https://www.dlapiper.com/en/insights/publications/2026/09/senate-fails-to-advance-the-clarity-act

[13] European Securities and Markets Authority (2026). Public statement: MiCA transitional period ends. ESMA75-113276571-1710, 23 June 2026. https://www.esma.europa.eu/sites/default/files/2026-06/ESMA75-113276571-1710_Public_Statement_MiCA_transitional_period_ends.pdf

[14] CMS (2023). Performing services in a decentralised manner under MiCAR. 26 May 2023. https://cms.law/en/gbr/blogs/law-now-blog/performing-services-in-a-decentralised-manner-under-micar

[15] Furnari, S. L. (2026). Decentralization in search of a legal definition. Oxford Business Law Blog, 27 August 2026. https://blogs.law.ox.ac.uk/oblb/blog-post/2026/08/decentralization-search-legal-definition

[16] The Block (2024). Wyoming governor signs into law a bill to give DAOs legal standing in the state. 8 March 2024. https://www.theblock.co/news/regulation/2024-03-08-wyoming-governor-signs-into-law-a-bill-to-give-daos-legal-standing-in-the-state-281414

[17] Cointelegraph (2025). EU to ban anonymous crypto accounts and privacy coins by 2027. 2 May 2025. https://cointelegraph.com/news/eu-crypto-ban-anonymous-privacy-tokens-2027

[18] Lessig, L. (1999). *Code and Other Laws of Cyberspace*. Basic Books.

[19] De Filippi, P. and Wright, A. (2018). *Blockchain and the Law: The Rule of Code*. Harvard University Press.

[20] The Block (2025). Uniswap community votes on Wyoming legal entity to support offchain operations. 4 September 2025. https://www.theblock.co/post/369433/uniswap-votes-legal-entity

[21] Uniswap Foundation (2025). Ecosystem update: September 2025. 30 September 2025. https://uniswapfoundation.org/blog/ecosystem-update-sept-2025

[22] No Bullshit Bitcoin (2024). Craig Wright discontinues Tulip Trading case in major win for Bitcoin developers. 18 April 2024. https://www.nobsbitcoin.com/craig-wright-down-bad/

[23] The Block (2025). 'Writing code without ill intent is not a crime,' says US DOJ official following Tornado Cash verdict. 21 August 2025. https://theblock.co/post/367858/writing-code-without-ill-intent-is-not-a-crime-says-us-doj-official-following-tornado-cash-verdict

---

*v0.2 draft, 8 December 2026. Changes from v0.1 after a cold read and reference audit: the governance factor narrowed to roles in protocol governance relied on by the case (company ownership not counted) and the coding of Samourai and Uniswap explained; Tulip recoded as abandoned (claim discontinued April 2024); a sensitivity test added (five contestable recodings), which showed the six-rule structure to be sensitive to single codes, so Proposition 2 now states the narrower pattern that survives every recoding (a service or profit together with control or knowledge); Lido moved out of the list of findings of liability; Pertsev's conviction described as resting on conscious acceptance, with the design-choice reasoning noted as Proposition 1's weak point; Storm's acquittal motion noted as still undecided in December 2026; § 1960's knowing-transmission limb, IEEPA's wording and the DOJ's August 2025 statement on decentralised software added; MiCA's 1 July 2026 date described as the end of the transitional period; the AMLR date given as 10 July 2027; the case count corrected to three legal systems; Risley's "defies logic" described as reiterated.*

*Corrected in place, 18 December 2026: the front matter corrected to three jurisdictions, read against EU law. See the errata.*
