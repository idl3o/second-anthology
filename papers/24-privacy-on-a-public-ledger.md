---
title: "Privacy on a Public Ledger"
subtitle: "What a public address reveals, why an anonymity set is bought with traffic and time, what privacy pools trade, and how the rules on mixers moved between 2022 and 2026"
series: "The Second Anthology"
part: "V. Governance, institutions and people"
number: 24
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (address clustering, time-zone inference, mixer anonymity under timing analysis, privacy-pool association sets and the joining decision, all on synthetic data), with a literature synthesis on chain analysis, privacy technology and the rules that govern it"
---

# Privacy on a Public Ledger

*What a public address reveals, why an anonymity set is bought with traffic and time, what privacy pools trade, and how the rules on mixers moved between 2022 and 2026*

The Second Anthology · Paper 24 · v0.2 draft · 8 December 2026

---

## Abstract

A public blockchain lets anyone check every payment, and so lets anyone read every payment. The privacy it offers is pseudonymity: addresses are not names. This paper asks how much that protects, what the tools built to strengthen it actually deliver, and what the rules written since 2022 allow. It reviews the chain-analysis literature from Meiklejohn et al. (2013) to Möser and Narayanan (2021), the measured weaknesses of mixers and privacy coins, the privacy-pools proposal of Buterin et al. (2023) and its 2025 deployment, and the legal record from the Tornado Cash sanctions to the Samourai Wallet sentences, the travel rule and the EU's 2027 ban on anonymous accounts. The investigation, on synthetic data, has five results. First, the two standard clustering heuristics, applied to a simulated payment economy, group addresses only partly (a median user's largest cluster holds about a fifth of their addresses), yet 95 per cent of users have an address that touched an exchange (a figure driven by how often the simulated economy routes payments through exchanges), and when 3 per cent of rounds are CoinJoins that go undetected, the 90 per cent of users who took part in one have their clusters merged with strangers': chain analysis is powerful and error-prone at once. Second, an account's timestamps alone give its time zone to within an hour in 92 per cent of cases after ten transactions. Third, for a fixed-denomination mixer the effective anonymity set against an adversary who knows users' typical delay is about e·λ·w, where λ is the deposit rate and w the mean waiting time; it does not depend on the pool's total size, so a pool with thousands of deposits can offer a set of a few dozen. Fourth, a privacy pool's honest anonymity set and its residual illicit share are set by the illicit share of deposits and the screening provider's error rates, not by its cryptography. Fifth, because each user's privacy depends on how many others join, an empty pool is always an equilibrium and a pool fills only once a critical mass joins; in a stylised model that mass is small, so whether real thresholds bind is an empirical question. The paper concludes that privacy on a public ledger is a shared good whose size is set by traffic, patience and the rules, and that the field has moved from the question of whether privacy tools are lawful towards the question of who screens them.

## Plain-language summary

Every payment on a public blockchain is visible to everyone, forever. Your address is not your name, but it does not need to be: once any one of your addresses is linked to you, for example because you used it to buy from an exchange that knows who you are, analysts can often follow the rest. This paper shows, using a simulated economy, how far that following goes and where it fails.

It then looks at the tools people use to hide. A mixer pools many people's coins so that a withdrawal cannot be matched to a deposit. The paper shows that what matters is not how many coins are in the pool but how many arrived while you were waiting, so a mixer protects you roughly in proportion to its traffic times your patience. Privacy pools, a newer design, let users prove their coins did not come from a list of bad sources. The paper shows that how well this works depends on how accurate the list-keeper is, not on the cryptography.

Last, it traces the law. The US sanctioned Tornado Cash in 2022 and lifted the sanctions in 2025 after losing in court, but the founders of another mixer, Samourai Wallet, went to prison in 2025. The EU will bar exchanges from handling privacy coins and anonymous accounts from July 2027. The conclusion is that privacy on a public ledger works like a shared resource: it grows when many people use it, shrinks when few do, and is now shaped mostly by who decides which coins are acceptable.

## 1. The question

A blockchain is a record that anyone can check (paper 1). Checking needs data: to confirm that no coin was spent twice and none created from nothing, a verifier must see which coins were spent and which were created. Bitcoin's design took the simplest route and published everything except names. Nakamoto's paper said so in a short section: privacy could be kept "by keeping public keys anonymous", so that "the public can see that someone is sending an amount to someone else, but without information linking the transaction to anyone" [1]. The rest of the industry largely inherited that choice.

Privacy matters for reasons that are not about crime. A business that pays its suppliers from a public address tells its competitors its costs. A person whose salary arrives on-chain tells anyone who learns their address what they earn and where they spend it. A large visible balance invites theft, sometimes in person. And money that carries its history is less fungible: a coin that once passed through a flagged address may be refused or discounted, which breaks the property that makes money useful, that one unit is as good as another. Privacy also matters for reasons that are about crime: mixers have laundered the proceeds of large thefts, and regulators treat anonymity as a risk to be controlled.

This paper asks three questions. How much does a public address reveal in practice? What do the tools built to restore privacy actually deliver, measured as the number of people a user can hide among? And what does the law, as it stood in December 2026, allow?

The paper's answer, in brief: an address reveals a great deal, but chain analysis is less exact than its confidence suggests; privacy tools deliver anonymity sets set by traffic and time rather than by pool size; and the rules have moved from banning tools towards demanding that someone screen them.

## 2. Background

### 2.1 Terms

*Pseudonymity* is the use of identifiers that are not names. *Anonymity*, in the sense used here, is the inability of an observer to tell which of a set of people performed an action. The *anonymity set* is that set. Its *nominal size* is the number of members; its *effective size* accounts for what the observer knows that makes some members more likely than others. This paper measures effective size as the exponential of the entropy of the observer's beliefs: if the observer believes each of n members equally likely, the effective size is n; if the observer is nearly sure of one, it is close to 1. Some writers report entropy in bits instead; the two are equivalent.

*Chain analysis* is the inference of ownership and flows from public ledger data. Its basic tools are *clustering heuristics*, rules that group addresses likely controlled by one entity, and *tagging*, attaching real-world identities to clusters, usually from exchanges, merchants or leaks.

In the *UTXO model* used by Bitcoin and Zcash, a transaction consumes previous outputs and creates new ones; a payment typically creates an output to the payee and a *change* output back to the payer. In the *account model* used by Ethereum, an address holds a balance and its whole history is attached to it.

A *mixer* pools coins from many users and lets each withdraw to a new address, breaking the visible link between deposit and withdrawal. *CoinJoin* is a cooperative variant in which several users combine their payments into one transaction. *Shielded* or *private* transactions, as in Zcash and Monero, hide senders, receivers or amounts using cryptography. *Zero-knowledge proofs* let one party prove a statement, such as "I own one of the coins in this set, and have not spent it before", without revealing which coin.

### 2.2 First principles

Three questions are central here. Who must be able to verify what? A ledger's validators must verify conservation and uniqueness of spending; they need not learn who paid whom, and zero-knowledge proofs show that verification and disclosure can be separated. Who bears the cost when things go wrong? With a transparent ledger, the cost of surveillance falls on users and the cost of crime detection falls on analysts; with private ledgers the costs shift. What does the system assume about outside information? Every privacy failure in this paper comes from outside the chain: an exchange record, a cookie, a timestamp read against a working day.

## 3. State of the art

### 3.1 Chain analysis

Meiklejohn and colleagues (2013) set the method [2]; the figures below are from the version in USENIX *;login:*. Two heuristics did most of the work: all inputs to one transaction belong to one owner (the *multi-input* or *common-input* heuristic), and an output that is used only once, to receive change, belongs to the sender (the *change* heuristic). By making their own purchases from 26 exchanges, 10 wallet services and 25 vendors, they tagged 832 addresses; propagating tags through clusters identified about 1.9 million public keys, some 16 per cent of those then in use, with real-world services. The heuristics collapsed over 12 million public keys into 3.3 million clusters, with an estimated false-positive rate for the change heuristic of 0.17 per cent after a one-week wait. (The conference version reports slightly different counts: 1,070 hand-tagged addresses, over 1.8 million addresses named and 3,383,904 clusters.)

The method has been refined since. Möser and Narayanan (2021) built a ground-truth set of about 35 million transactions and showed that a trained classifier detects change far better than threshold rules (82 per cent true positives at a 0.06 per cent false-positive rate, more than twice the earlier rate) [3]. They also documented the method's main failure. Naive merging produced a supercluster of about 224 million addresses, because a single wrong link, for example through an undetected CoinJoin, joins two large clusters into one; constraints reduced it to about 14.5 million and blocked over 400,000 merges that would have violated them. Errors in clustering are not local: they compound.

On Ethereum, where addresses are reused by design, clustering takes other forms. Victor (2020) found that the deposit addresses exchanges create for each customer, plus participation in airdrops and token approvals, allow about 17.9 per cent of active externally owned accounts to be clustered, implying over 340,000 entities with several addresses each [4].

Outside data is often decisive. Goldfeder and colleagues (2018) showed that third-party trackers on shopping websites usually see enough about a purchase to find the matching blockchain transaction, tie it to the user's cookie and so to their identity, and that linking two purchases can expose the user's whole cluster even when CoinJoin was used [5]. The attacks are passive and work on past purchases.

### 3.2 Mixers and privacy coins under measurement

Privacy tools have been measured and found weaker than their nominal anonymity. Möser and colleagues (2018) showed that in Monero's early design about 62 per cent of transaction inputs with one or more decoys were traceable by chain-reaction analysis, and that guessing the newest input in a ring identified the real one 80 per cent of the time [6]. Monero later made decoys mandatory and moved to a ring of 16 members. Kappos and colleagues (2018) found that most Zcash activity in its first years did not use the shielded pool at all, and that simple heuristics based on patterns of use shrank the shielded anonymity set considerably [7].

For Ethereum mixers, Wang and colleagues (2023) applied heuristics such as address reuse, unique gas prices and linked transactions, and reduced the anonymity set of the most popular mixers by an average of 27 per cent on Ethereum and 46 per cent on BNB Smart Chain [8]. Béres and colleagues (2020) linked Tornado Cash deposits and withdrawals through the same address, a shared and unusual gas price, or a direct transaction between deposit and withdrawal addresses; these simple rules linked 218, 110, 60 and 7 withdrawals in the 0.1, 1, 10 and 100 ETH pools respectively [9]. The weakness is not in the cryptography of the pool but in the behaviour of its users.

### 3.3 Privacy pools

Buterin, Illum, Nadler, Schär and Soleimani (2023) proposed a design meant to keep a mixer's privacy while letting honest users separate themselves from criminals [10]. A user withdrawing from the pool proves, in zero knowledge, that their deposit belongs to an *association set*: a subset of deposits that meets some criterion, such as "not from any address on a sanctions list". The withdrawal reveals which set the user claims, not which deposit. Honest users can choose sets that exclude known illicit deposits; criminals cannot prove membership of such sets without revealing themselves by their absence.

A company called 0xbow launched Privacy Pools on Ethereum mainnet on 31 March 2025, with Gnosis named as well [11]. In its deployment, an *association set provider* vets deposits and can block flagged funds; a depositor whose deposit is not approved can withdraw publicly to the address they came from, a "ragequit" [12]. A second version went live on 21 October 2026, adding private payments, yield on shielded funds and swaps, on seven networks, with the same model: the provider must approve deposits and can later revoke approval, and there is no identity check or viewing key [12].

### 3.4 Shielded coins in 2025–26

Zcash's shielded supply rose from about 8 per cent of all ZEC at the start of 2025 to about 23 per cent by late December 2025 [13]. In 2026 the protocol met a serious test. In late May a researcher found a flaw in the zero-knowledge circuit of its Orchard shielded pool that could in principle have allowed undetectable counterfeiting; an emergency soft fork disabled Orchard on 2 June and corrected code followed the next day. A new pool, Ironwood, activated on 28 July 2026, with a "turnstile" limiting how much leaves Orchard so that the total supply can be audited; analysts found no evidence the flaw had been exploited [14]. The episode shows a cost particular to shielded pools: when amounts are hidden, an inflation bug is hidden too, and supply can only be checked at the boundary.

Monero's next upgrade, FCMP++, would replace its 16-member rings with proofs over all of the more than 150 million spendable outputs on its chain. As of late October 2026 it had no confirmed activation date, and a non-binding draft targeted early March 2027 [15]; nothing found for this paper showed a date set by early December.

### 3.5 The rules

On 8 August 2022 the US Treasury sanctioned Tornado Cash, saying it had been used to launder "more than $7 billion worth of virtual currency since its creation in 2019", including over $455 million stolen by North Korea's Lazarus Group [16]. In November 2024, in *Van Loon v. Department of the Treasury*, the Fifth Circuit held that Tornado Cash's immutable smart contracts were not "property" that could be sanctioned under the relevant statute, because no one could own, control or exclude others from them. Treasury removed the sanctions on 21 March 2025 and did not appeal [17].

Criminal law took a different line. The founders of Samourai Wallet, whose Whirlpool and Ricochet services had handled more than 80,000 bitcoin, were sentenced in November 2025 to five and four years in prison for conspiracy to operate an unlicensed money transmitting business; the Justice Department attributed over $237 million of criminal proceeds to the service [18]. Tornado Cash's own developer fared differently from its contracts: Roman Storm was convicted in August 2025 on the unlicensed money-transmitting count, with the jury undecided on laundering and sanctions counts; a retrial on those is set for 26 April 2027 and his motion for acquittal was still pending. Paper 22 treats these cases and the broader pattern of developer liability.

For regulated firms, the travel rule requires virtual asset service providers to pass originator and beneficiary information with transfers. The Financial Action Task Force reported in July 2026 that 83 per cent of surveyed jurisdictions had passed travel-rule legislation, up from 73 per cent a year earlier, and that "most identified on-chain illicit activity now involves stablecoins" [19]. The EU's Anti-Money Laundering Regulation, (EU) 2024/1624, applies from 10 July 2027; its Article 79 bars credit institutions, financial institutions and crypto-asset service providers from keeping anonymous accounts or accounts allowing the anonymisation of crypto-assets, including anonymity-enhancing coins, while leaving self-hosted wallets and their software providers outside the ban [20].

### 3.6 Scale

Chainalysis estimated that illicit addresses received about $154 billion in 2025, a lower bound, still below 1 per cent of all on-chain volume, with stablecoins accounting for 84 per cent of illicit volume [21]. The figure depends on Chainalysis's own attribution, which is a product of the clustering methods in section 3.1, and the large 2025 rise reflects sanctioned states' activity. The point for this paper is the composition: most measured illicit value moves in transparent, issuer-controlled stablecoins, not in privacy coins or mixers.

The Ethereum Foundation, for its part, announced in October 2025 a 47-person "Privacy Cluster" and a reference privacy wallet, Kohaku, stating that "privacy deserves to be a first-class property of the Ethereum ecosystem" [22].

## 4. Investigation

The investigation uses synthetic data throughout, for two reasons. The environment in which this paper was written cannot reach public chain data (section 9), and a synthetic economy has ground truth: the analyst can check every inference against who really owned what. The figures are illustrations of mechanisms, not estimates for any real chain. The script is `code/24-privacy/privacy.py`; its output is `output.txt`.

### 4.1 What one address reveals

The script builds a payment economy of 395 users and five exchanges (output §1). Users pay one another and the exchanges 6,000 times; payments draw on the payer's largest coins first, change goes to a fresh address, and payees usually receive at fresh addresses. A share of rounds, set at 3 per cent, are five-party CoinJoins. The analyst applies the common-input heuristic to every transaction, links change when the payment went to a previously used address, and otherwise links change in 55 per cent of cases, a stand-in for the round-number and script-type clues analysts use in practice, with no errors.

The economy produced about 14,000 addresses. The heuristics grouped them into about 6,500 clusters. Three results stand out.

*Clustering is partial.* For the median user, the largest cluster containing their addresses held only 22 per cent of them. A user's history is split across many fragments, because coins received at fresh addresses and spent one at a time leave no common-input link. This matches the later literature's emphasis on better change detection [3]: the common-input heuristic alone does not reunite a careful user's coins.

*Naming spreads anyway.* Ninety-five per cent of users (a share that depends on the simulation's choice that a fifth of rounds involve an exchange) had at least one address that sent to or received from an exchange, so an exchange that knows its customers could name almost everyone at some point in their history. About a third of all user addresses sat in a cluster that touched an exchange and so could be named by propagation. An analyst does not need to cluster a user completely to identify them; one tagged fragment is enough, and the fragments that touch the regulated world are the ones that get tagged.

*Errors spread.* With CoinJoins at 3 per cent of rounds and no CoinJoin detection, about 10 per cent of multi-address clusters contained more than one owner, and 90 per cent of users were caught in at least one false merge. That is because 90 per cent of users took part in at least one CoinJoin themselves: five parties per round over 182 rounds is about 910 participations, so 3 per cent of rounds is not a small exposure per user. None of the 41 users who never joined one was caught (output §1). With no CoinJoins, every cluster was pure. The common-input heuristic is exact for ordinary payments and wrong for cooperative ones; in this small economy the damage stayed with participants, but in a large real graph clusters merge transitively, and a few wrong links can join large clusters into one. This is the "cluster collapse" Möser and Narayanan documented at scale [3]. Commercial tools detect CoinJoins by their equal-value outputs and exclude them, but any undetected cooperative transaction, such as a PayJoin designed to look ordinary, carries the same risk.

The first anthology of this project met a related question in a different setting. Its money track asked what happens when units of money carry a mark, such as a restriction to one purpose, and found that if the mark can be removed for a fee, the market discount on marked units cannot exceed that fee [23]. A taint label from chain analysis is a mark of this kind. Read together, the two suggest that the discount on flagged coins is bounded by the cost of laundering them, and that enforcement against mixers works by raising that cost rather than by making flagged coins worthless.

### 4.2 What timestamps reveal

Even without any link to an identity, an account's activity pattern leaks. The script draws each simulated account's transactions from a daily pattern of local activity, a morning peak and an evening peak, shifted by an unknown time zone, and asks an analyst who knows the typical pattern to estimate the zone by maximum likelihood (output §2). With ten transactions the estimate was within an hour in 92 per cent of accounts; with twenty or more, in every account. The pattern used is stylised, and real users vary more, but the mechanism is general: a public timestamp on every action, read against the human day, narrows a pseudonymous account to a region. Combined with language in token names, the timing of airdrops claimed, or the gas price chosen, such leaks are how analysts move from an address to a person.

### 4.3 Mixers: privacy is bought with traffic and time

A fixed-denomination mixer, such as Tornado Cash's 1 ETH pool, accepts identical deposits and lets anyone with a valid proof withdraw one. The nominal anonymity set of a withdrawal is every deposit made before it and not yet withdrawn. But an observer sees when each deposit and each withdrawal happened. If users tend to withdraw a few hours after depositing, a withdrawal is most likely linked to a deposit from a few hours earlier, and deposits from last year are almost irrelevant.

**Proposition 1 (traffic times patience).** Suppose deposits arrive as a Poisson process at rate λ, a user withdraws after a delay drawn from an exponential distribution with mean w, and the observer knows this distribution. Then, when λw is large, the effective anonymity set of a withdrawal, measured as the exponential of the entropy of the observer's posterior over candidate deposits, is approximately e·λ·w. It does not depend on how many deposits the pool holds in total.

*Derivation.* Given a withdrawal at time t, the posterior weight on a deposit made at time s < t is proportional to the delay density, exp(−(t − s)/w). Approximating deposits as evenly spaced at intervals 1/λ, the weights form a geometric sequence with ratio q = exp(−1/(λw)). The entropy of a geometric distribution with ratio q is [−(1 − q)ln(1 − q) − q ln q]/(1 − q). For λw large, 1 − q ≈ 1/(λw) and the entropy is approximately ln(λw) + 1, so its exponential is e·λw. ∎

The script checks this against random Poisson arrivals (output §3). With one deposit an hour and a mean wait of a day, the nominal set was about 3,000 and the effective set 65.6, against e·λw = 65.2. With five deposits an hour, it was 327 against 326; with a week's wait at one an hour, 457 against 457. The approximation is poor only when λw is small: at one deposit an hour and a one-hour wait the simulated effective set was 3.7 against 2.7, and the observer put 39 per cent of its belief on the true deposit. The proposition also assumes the pool has been running much longer than w.

The proposition changes what one should measure. A pool's total deposits, the figure usually quoted, measures its nominal set, which grows with the pool's age. A user's actual protection grows with the traffic arriving while they wait, multiplied by how long they wait. A thinly used pool protects patient users and exposes impatient ones; a busy pool protects everyone more, but still only in proportion to their patience. A user who waits longer than the observer expects lowers the observer's probability on the true deposit, though not the entropy-based set; one who waits less than expected is worse off. The proposition is the case where the observer's model is right.

Two practical points follow. The sanctions of 2022 cut Tornado Cash's daily deposits by more than 80 per cent [8], and by the proposition that cut each remaining user's effective set by the same proportion for a given wait. And a design that forces delays, as some privacy pools do through review periods before deposits are approved, raises w for everyone, though only the part of the delay between deposit and withdrawal that the observer cannot predict counts.

### 4.4 Behaviour and amounts

The cryptography of a mixer hides the link only if the user does not reveal it some other way. The measured heuristics of section 3.2, address reuse, a distinctive gas price, a transfer between deposit and withdrawal addresses, each link a user outright. If a share x of users leak in one of these ways, their deposits can be removed from every other user's candidate set, which shrinks every remaining set by the share x (output §3). Leaky users harm careful ones.

Pools that accept arbitrary amounts, rather than fixed denominations, face a further leak. If a user deposits 3.1416 tokens and later withdraws 3.1416 less a standard fee, the amounts link the two. The script draws deposit amounts from a heavy-tailed distribution and counts how many are unique (output §4). With amounts recorded to four decimals, 97 per cent of deposits in a pool of 1,000 had unique amounts, and 77 per cent in a pool of 10,000. Rounding to two decimals cut the unique share to 28 per cent and 6 per cent respectively. A pool with arbitrary amounts protects only users who split, round, or withdraw in pieces unrelated to what they deposited; for everyone else, the amount is an identifier.

### 4.5 Privacy pools: the cryptography is not the constraint

In a privacy pool, an honest user withdraws with a proof that their deposit is in an association set that excludes flagged deposits. Their anonymity set is the set of approved deposits; a criminal whose deposit was flagged cannot join it.

**Proposition 2 (screening sets the set).** Let N deposits enter a pool, a share b of them illicit. Suppose the association set provider excludes an illicit deposit with probability d and an honest one with probability f. Then an honest withdrawer's anonymity set has nominal size N[(1 − b)(1 − f) + b(1 − d)], of which a share b(1 − d)/[(1 − b)(1 − f) + b(1 − d)] is illicit, and N(1 − b)f honest users are excluded.

*Derivation.* Approved deposits are honest ones not wrongly excluded, N(1 − b)(1 − f), plus illicit ones not caught, Nb(1 − d). The remaining expressions follow. ∎

The arithmetic is simple; the point is what it leaves out. Nothing in the proposition depends on the zero-knowledge proof, which works perfectly in every case. Everything depends on b, the illicit share of deposits, and on d and f, the provider's detection and error rates (output §5). With 2 per cent illicit deposits, a provider catching 90 per cent of them and wrongly excluding 1 per cent of honest ones leaves an honest set of 97 per cent of deposits, 0.2 per cent of it illicit, and excludes 98 honest users per 10,000. With 10 per cent illicit and a weaker provider (d = 50 per cent, f = 5 per cent), the honest set is 90 per cent of deposits, 5.5 per cent of it illicit, and 450 honest users are excluded. A pool with many illicit deposits and a good provider offers honest users a smaller set; a pool with a poor provider offers a larger set that is less clean. The privacy-compliance trade-off has moved from the protocol into the provider.

Three further features matter. If a user wants to satisfy several providers, for instance one per jurisdiction, they must prove membership of all their sets, and stand in the intersection; four providers each excluding an independent 3 per cent leave about 89 per cent of deposits (output §5). If the provider later revokes approval of some deposits, as the 2026 deployment allows [12], the set of everyone withdrawing afterwards shrinks, and those revoked must leave publicly, revealing their deposit. And the provider becomes a point of control in the sense of paper 22: an entity that decides who may use a protocol is the kind of entity liability attaches to.

### 4.6 The anonymity set is a shared good

Each user's privacy in a pool depends on how many others use it, so privacy is partly a public good among users (paper 23). The script models the joining decision crudely (output §6): users differ in how much they value privacy, v, drawn uniformly between 0 and 1; a user joins if v times the bits of privacy offered, log₂ of the effective set, exceeds a cost c; and the effective set is 2,000 if everyone joins, proportionally less otherwise.

**Proposition 3 (a threshold).** In this model an empty pool is always an equilibrium, because no one gains from a set of one; a pool fills to a high share once a critical mass joins.

The proposition comes from iterating the model, not from a general derivation. A pool starting half full filled to 81 to 91 per cent at costs of 1 to 2 (output §6). But the critical mass is tiny in this model, a handful of users out of 2,000 (output §6), so its "nearly empty" start of two users sits right at the threshold. The model shows that a threshold exists whenever the benefit of joining rises with the number who join; it does not show that the threshold is large. Whether real thresholds bind, once costs include gas, delay, legal exposure and the stigma of using a mixer, is an empirical question. Where they do, defaults are one way past them: a tool used by default by a wallet or a chain starts above any threshold. Zcash's experience is consistent with the pattern but does not test it: shielded use stayed a small share for years [7], then roughly tripled as a share of supply during 2025 [13]; this paper does not establish what drove the rise, though wallets that shield by default are one candidate the model points to. The Ethereum Foundation's stated aim of privacy as a "first-class property" with a reference wallet [22] is, in this light, an attempt to move the default.

The same structure explains why enforcement against mixers works in a way the cryptography does not predict. A sanction that removes 80 per cent of traffic [8] does not just reduce each user's set; if real thresholds are large, it can push a pool below one, after which it empties. The Tornado Cash pools continued to operate after the sanctions, which suggests they stayed above it, but at a much smaller set.

### 4.7 The rule record

The rules on privacy tools from 2022 to 2026 can be read as a sequence:

- **Banning the tool.** The 2022 sanctions treated Tornado Cash's contracts as sanctionable property [16]. The Fifth Circuit rejected that for immutable contracts in November 2024, and Treasury delisted them in March 2025 [17].
- **Prosecuting the operators.** Where a service ran a coordinator, as Samourai did, prosecutors reached the operators under money-transmission law, to which the founders pleaded guilty, with sentences of five and four years in November 2025 [18]. Storm's conviction on the same count, as developer of non-custodial code, shows this limb reaching further than operators; his retrial is pending.
- **Screening at the gateways.** The travel rule, adopted in 83 per cent of surveyed jurisdictions by mid-2026 [19], and the EU's ban on anonymous accounts and anonymity-enhancing coins at regulated firms from July 2027 [20], act on exchanges and custodians, not on protocols or self-hosted wallets.

One reading of the record is a movement from tool to operator to gateway, with Storm's case as the main exception still open. Read with section 4.1, that reading is coherent: the identifying data lives at the gateways, where coins enter and leave the regulated world, and rules that act there use the same fact that chain analysis uses. Read with section 4.5, it creates a role that did not exist in 2022: the screener, who decides which coins may be mixed with which.

### 4.8 Worked examples

*A salaried worker paid in stablecoins.* Their employer pays a fixed amount to one address each month. Anyone who learns the address, for example from one payment to a friend, sees the salary, its regularity, the worker's spending, and, from the timestamps, their time zone (section 4.2). The worker's privacy depends entirely on no one learning the address, which is the condition that cannot hold for long.

*A user of a 1 ETH mixer.* Deposits arrive at about two an hour. If the user withdraws after about an hour, as many do, an observer who knows typical delays faces an effective set of about e × 2 × 1 ≈ 5 by the formula (6.5 in simulation, where the approximation is loose), and puts about 23 per cent of its belief on the true deposit (output §3). If the user waits a week, the set is about e × 2 × 168 ≈ 910, and the observer's belief in the true deposit falls to about 0.2 per cent. The pool's total deposits are irrelevant to both figures.

*A privacy pool in a bad week.* Suppose a large theft is laundered into a pool, so that 30 per cent of recent deposits are illicit. A provider catching 90 per cent of them at a 5 per cent false-positive rate leaves an honest set of 70 per cent of deposits, about 4 per cent of it still illicit, and excludes 5 per cent of honest users (output §5). The honest users' privacy shrinks because of what the thieves did, and some of them are excluded by mistake. The pool's cryptography is untouched.

## 5. The four lenses

### 5.1 Technical

The technical picture is that privacy is possible, and that its failures are mostly not cryptographic. Zero-knowledge proofs let a ledger verify spending without seeing who spent; shielded pools have run for years. But the measured failures of section 3.2 are behavioural: users who reuse addresses, choose unusual fees, withdraw quickly or deposit odd amounts. Proposition 1 adds a structural limit: even perfect cryptography and careful users get an effective set of order λw, which only traffic and patience can enlarge. The Orchard flaw of 2026 [14] is the exception that shows the special technical risk of shielded systems: hidden amounts make inflation bugs invisible, so supply audits move to the pool boundary. Monero's planned move to full-chain proofs [15] attacks the anonymity-set problem directly, by making the set every output on the chain.

### 5.2 Economic

Privacy on a shared ledger has the economics of a club good with a threshold. Each user's privacy rises with the number of other users (Proposition 3), so there are increasing returns, multiple equilibria and a case for defaults. Transparency has its own economics: visible balances and payment flows are information others can trade on, from competitors reading a firm's costs to block builders reading pending trades (paper 10). Fungibility has a price too: if flagged coins trade at a discount, the discount is bounded by the cost of laundering them, as the first anthology's result on removable marks suggests [23], and the enforcement record is in effect an attempt to raise that cost.

### 5.3 Institutional

The institutions governing privacy have converged on gateways. The Fifth Circuit's ruling [17] made it hard to sanction immutable code in the US; criminal prosecution reaches operators who hold funds or run services [18]; and the travel rule and the EU ban act on regulated firms [19], [20]. Privacy pools fit this settlement by creating a new institution, the association set provider, which acts as a private screener at the pool's entrance. Its legal status is unsettled. It is not a custodian, but it decides who may use the pool; paper 22's pattern, in which liability tracks control or knowledge, suggests screeners will be held to standards, and the 2026 deployment's power to revoke approval [12] is the kind of control that pattern notices.

### 5.4 Human and ecological

For people, the stakes are personal. Transparent ledgers expose salaries, donations, medical payments and balances to anyone who links an address to a name, and visible wealth draws theft, including physical coercion. Pseudonymity protects most against casual observers and least against well-resourced ones, which inverts what most users need: protection from neighbours, employers and criminals, rather than from states. Chain analysis's errors (section 4.1) also have human costs: a false merge can attach someone to a flagged cluster they never touched, and the user rarely learns why an exchange froze their account. The ecological footprint of privacy is small: zero-knowledge proofs cost computation, but far less than the consensus mechanisms of paper 25.

## 6. Synthesis

A public ledger publishes everything verifiers need and, by default, much more. Pseudonymity hides names but not structure, and structure is enough: the clustering heuristics of the chain-analysis literature group a user's addresses only partly, yet nearly every user touches a gateway that knows their name, and timestamps narrow pseudonymous accounts to a region. The same heuristics are fragile: undetected cooperative transactions merge their participants' clusters with strangers', and in large graphs such errors chain, so confident attributions should carry error bars they rarely show.

Tools that restore privacy deliver less than their nominal anonymity. For a mixer, the effective set against a well-informed observer is about e·λ·w: traffic times patience, not pool size. Users who leak through behaviour or amounts lose their own privacy and shrink everyone else's. Privacy pools add an honest-user exit from tainted sets, but their protection and their cleanliness are both set by the screening provider's error rates. And because each user's privacy depends on others', privacy tools behave like a shared good with a threshold: below it they empty, above it they fill; so defaults matter where the threshold is high.

The law has moved from banning tools to screening gateways. That settlement leaves self-custody and code largely free, reaches operators who hold funds, and creates a new role in the screener. The field's question has shifted accordingly: from whether privacy tools are lawful to who decides which coins may stand together.

## 7. The strongest case against

*Real chains are not this simulation.* The economy of section 4.1 is small, its heuristics are simplified and its users are uniform. Reply: agreed, and the paper uses it only to show mechanisms, each of which is documented at scale in the literature: partial clustering and better change detection [3], [2], gateway tagging [2], [4], cluster collapse [3]. The quantitative results that the paper leans on, Propositions 1 and 2, are derived, not estimated.

*Proposition 1 assumes the observer knows the delay distribution.* Real observers estimate it, and users vary. Reply: an observer who misestimates delays is less accurate, though not necessarily less certain; the proposition describes the well-informed case, which is the one a careful user should plan against. The scaling with traffic and waiting time does not depend on the exact delay distribution, only its width.

*Privacy pools have not been tested at scale.* Reply: agreed. The paper could not obtain the deployment's deposit, approval or revocation data (section 9). Proposition 2 is a framework for reading those data when they are available.

*Illicit use is too small to justify the rules.* Measured illicit volume is below 1 per cent and mostly in stablecoins [21]. Reply: the share is an output of the same attribution methods this paper questions, and the absolute amounts, including thefts by state actors, are large. The paper takes no position on whether the rules are proportionate; it describes how they work.

*Defaults cannot be imposed in open systems.* Reply: wallets and chains set defaults all the time, from address formats to fee settings. Where a threshold binds, it is a reason for defaults, not proof that they are impossible.

## 8. What would change the conclusion

- Published deposit, approval and revocation data from privacy pools, showing honest anonymity sets and illicit shares far from what Proposition 2 predicts for the provider's stated error rates.
- Measurements of effective anonymity sets in real mixers that diverge from e·λ·w when the delay distribution is estimated from data.
- A clustering method with validated error rates that remains accurate in the presence of undetected cooperative transactions.
- A court ruling that association set providers are, or are not, regulated intermediaries.
- FCMP++ activation on Monero and measurements of its effective anonymity in practice.
- Measurements of how large real adoption thresholds are, for example from pools launched with and without a default wallet integration.

## 9. What is declined

The paper does not analyse real chain data. The environment in which it was written blocks public blockchain endpoints and analytics services, so the investigation uses synthetic data with ground truth instead. A reader with chain access can reproduce the clustering of section 4.1 on Bitcoin data with open tools, and test Proposition 1 on Tornado Cash's pools by fitting the delay distribution from deposit and withdrawal times.

It does not evaluate the cryptographic security of specific systems beyond the reported Orchard incident, and it does not compare privacy coins by price, adoption or exchange listing. It gives no legal advice; paper 22 treats liability. It does not assess network-level privacy (IP addresses, node surveillance), which is a large literature of its own, or the privacy of identity systems used for Sybil resistance, which paper 23 touches.

## Related papers in this series

Paper 1 (What a Blockchain Is For) on verification; paper 10 (The Order of Things) on the trading value of visible transactions; paper 13 (The Problem of Outside Truth) on outside data; paper 22 (Code, Law and Jurisdiction) on liability for developers and operators; paper 23 (Funding What Nobody Owns) on public goods and identity.

## Appendix A. Computation

`code/24-privacy/privacy.py`, Python 3 and NumPy, seed 24; output in `output.txt`.

- **§1** a synthetic UTXO economy: 395 users and 5 exchanges, 6,000 rounds, 3 per cent five-party CoinJoins (set by the COINJOIN environment variable; COINJOIN=0 gives pure clusters); common-input and change heuristics; cluster purity, false merges, and exchange-touch naming.
- **§2** time-zone inference from transaction hours, by maximum likelihood against a two-peak daily template.
- **§3** effective anonymity set for a fixed-denomination mixer under Poisson arrivals and exponential delays, against e·λ·w; arithmetic for behavioural leaks.
- **§4** uniqueness of deposit amounts at two precisions and three pool sizes.
- **§5** privacy-pool association sets: honest set, illicit share and exclusions for five settings; intersections across providers.
- **§6** the joining decision with v uniform on [0, 1], benefit v·log₂(S), cost c, from two starting points.

## Claim status summary

| Claim | Status |
|---|---|
| Ledger verification needs conservation and uniqueness, not identities | established |
| Meiklejohn et al. (*;login:* version): 3.3m clusters, 1.9m keys named, 0.17% change false positives after a week | reported [2] |
| Möser–Narayanan: 82% change detection at 0.06% FPR; 224m supercluster reduced to 14.5m | reported [3] |
| Victor: 17.9% of active EOAs clusterable | reported [4] |
| Monero (2018): 62% traceable; 80% newest-input | reported [6] |
| Mixer anonymity sets reduced 27% (Ethereum), 46% (BSC); sanctions cut deposits >80% | reported [8] |
| Synthetic economy: partial clustering, 95% gateway contact (parameter-driven), false merges confined to the 90% who joined a CoinJoin | measured in simulation (illustrative) |
| Time zone within one hour from 10 transactions in 92% of accounts | measured in simulation (stylised pattern) |
| Proposition 1: effective set ≈ e·λ·w | derived; confirmed in simulation |
| Arbitrary amounts: most deposits unique at four decimals | measured in simulation |
| Proposition 2: honest set and illicit share set by d and f | derived |
| Proposition 3: empty pool always an equilibrium; small critical mass in the model | simulated in a stylised model |
| Zcash shielded share ~8% to ~23% in 2025; Orchard flaw and Ironwood (2026) | reported [13], [14] |
| FCMP++ not activated as of late October 2026 | reported [15] |
| Tornado Cash sanctions, *Van Loon*, delisting; Storm conviction and retrial date | reported [16], [17], [24] |
| Samourai sentences, $237m proceeds | reported [18] |
| Travel rule in 83% of jurisdictions; illicit activity mostly in stablecoins | reported [19], [21] |
| AMLR Article 79, applying from 10 July 2027 | reported [20] |
| The rules moved from tool to operator to gateway | judgement |
| Privacy on a public ledger is a shared good | judgement on Propositions 1 and 3 |

## References

[1] Nakamoto, S. (2008). Bitcoin: A Peer-to-Peer Electronic Cash System. Section 10, Privacy. https://bitcoin.org/bitcoin.pdf

[2] Meiklejohn, S., Pomarole, M., Jordan, G., Levchenko, K., McCoy, D., Voelker, G. M. and Savage, S. (2013). A Fistful of Bitcoins: Characterizing Payments Among Men with No Names. *Proceedings of the Internet Measurement Conference (IMC '13)*; revised version in USENIX *;login:* 38(6), December 2013, from which this paper's figures are taken. https://www.usenix.org/publications/login/december-2013-volume-38-number-6/fistful-bitcoins-characterizing-payments-among

[3] Möser, M. and Narayanan, A. (2021). Resurrecting Address Clustering in Bitcoin. In *Financial Cryptography and Data Security (FC 2022)*, LNCS, Springer. https://doi.org/10.1007/978-3-031-18283-9_19; arXiv:2107.05749

[4] Victor, F. (2020). Address Clustering Heuristics for Ethereum. In *Financial Cryptography and Data Security (FC 2020)*, Lecture Notes in Computer Science, Springer. https://doi.org/10.1007/978-3-030-51280-4_33

[5] Goldfeder, S., Kalodner, H., Reisman, D. and Narayanan, A. (2018). When the cookie meets the blockchain: Privacy risks of web payments via cryptocurrencies. *Proceedings on Privacy Enhancing Technologies* 2018(4). https://petsymposium.org/popets/2018/popets-2018-0038.php

[6] Möser, M., Soska, K., Heilman, E., Lee, K., Heffan, H., Srivastava, S., Hogan, K., Hennessey, J., Miller, A., Narayanan, A. and Christin, N. (2018). An Empirical Analysis of Traceability in the Monero Blockchain. *Proceedings on Privacy Enhancing Technologies* 2018(3). https://petsymposium.org/popets/2018/popets-2018-0025.php

[7] Kappos, G., Yousaf, H., Maller, M. and Meiklejohn, S. (2018). An Empirical Analysis of Anonymity in Zcash. *27th USENIX Security Symposium*. arXiv:1805.03180. https://arxiv.org/abs/1805.03180

[8] Wang, Z., Chaliasos, S., Qin, K., Zhou, L., Gao, L., Berrang, P., Livshits, B. and Gervais, A. (2023). On How Zero-Knowledge Proof Blockchain Mixers Improve, and Worsen User Privacy. *Proceedings of the ACM Web Conference 2023*. arXiv:2201.09035. https://arxiv.org/abs/2201.09035

[9] Béres, F., Seres, I. A., Benczúr, A. A. and Quintyne-Collins, M. (2020). Blockchain is Watching You: Profiling and Deanonymizing Ethereum Users. arXiv:2005.14051; later in *Applied Network Science* (2021). https://arxiv.org/abs/2005.14051

[10] Buterin, V., Illum, J., Nadler, M., Schär, F. and Soleimani, A. (2023). Blockchain privacy and regulatory compliance: Towards a practical equilibrium. *Blockchain: Research and Applications* 5 (2024), article 100176 (online 2023). https://doi.org/10.1016/j.bcra.2023.100176

[11] The Block (2025). 0xbow unveils 'Privacy Pools,' a new blockchain privacy tool drawing from Vitalik Buterin's research. 31 March 2025. https://www.theblock.co/post/348959

[12] Bankless (2026). Privacy Pools v2 goes live with bigger feature suite. 21 October 2026. https://www.bankless.com/read/news/privacy-pools-v2-goes-live-with-bigger-feature-suite

[13] The Block (2025). Zcash's shielded supply holds firm at 23% as privacy adoption proves sticky. 26 December 2025. https://www.theblock.co/post/383546

[14] The Block (2026). Zcash activates Ironwood upgrade, launching new shielded pool after Orchard vulnerability. https://www.theblock.co/post/409934

[15] Coin Alert News (2026). Monero FCMP++ upgrade to expand anonymity set to 150 million outputs, but no date set. 23 October 2026. https://coinalertnews.com/news/2026/10/23/monero-fcmp-upgrade-2026

[16] US Department of the Treasury (2022). U.S. Treasury Sanctions Notorious Virtual Currency Mixer Tornado Cash. Press release jy0916, 8 August 2022. https://home.treasury.gov/news/press-releases/jy0916

[17] Venable LLP (2025). A Legal Whirlwind Settles: Treasury Lifts Sanctions on Tornado Cash. April 2025. https://www.venable.com/insights/publications/2025/04/a-legal-whirlwind-settles-treasury-lifts-sanctions

[18] US Attorney's Office, Southern District of New York (2025). Founders of Samourai Wallet cryptocurrency mixing service sentenced to five and four years in prison. 19 November 2025. https://www.justice.gov/usao-sdny/pr/founders-samourai-wallet-cryptocurrency-mixing-service-sentenced-five-and-four-years

[19] Financial Action Task Force (2026). FATF calls for closing of regulatory gaps as virtual asset illicit finance risks become more complex (Seventh Targeted Update on Implementation of the FATF Standards on Virtual Assets and VASPs). 16 July 2026. https://www.fatf-gafi.org/en/news/targeted-updated-va-vasps-2026.html

[20] Regulation (EU) 2024/1624 on the prevention of the use of the financial system for the purposes of money laundering or terrorist financing, Article 79 (application from 10 July 2027 under Article 90). https://eur-lex.europa.eu/eli/reg/2024/1624/oj ; summarised in Legal 500, EU vs crypto anonymity: what you need to know. https://www.legal500.com/intelligence/european-union/technology/eu-vs-crypto-anonymity-what-you-need-to-know

[21] The Block (2026). Crypto crime topped $150 billion in 2025 as state-backed actors scaled onchain: Chainalysis. January 2026. https://www.theblock.co/post/384753

[22] Ethereum Foundation (2025). The Ethereum Foundation's Commitment to Privacy. 8 October 2025. https://blog.ethereum.org/2025/10/08/privacy-commitment

[23] *Omnium Grounded* (2026). Tensor-money track of the first anthology of this project (held in the project's files, not published), on purpose-coloured units and the removal fee. `anthology-2/tm-papers/omnium-grounded.md`.

[24] Paper 22 of this series, *Code, Law and Jurisdiction* (v0.2, 8 December 2026), §3 and its sources, for the Storm verdict (August 2025), the pending acquittal motion and the 26 April 2027 retrial date.

---

*v0.2 changes (8 December 2026): after a cold read and reference audit, simulation figures in §4.3, §4.5 and §4.8 were brought into line with the final output; the false-merge result is now attributed to CoinJoin participation, not transitive contamination (no non-participant was affected); Proposition 3 restated as a threshold whose size the model does not establish, with the critical mass reported and the "defaults" claim softened; §7's lower-bound reply and §4.3's atypical-delay sentence corrected; Meiklejohn figures attributed to the ;login: version with the one-week condition; Möser–Narayanan false-positive rate corrected to 0.06 per cent and venue (FC 2022) added; Samourai described as a money-transmission case with a coordinator, and Storm's conviction and retrial added, with the tool-operator-gateway sequence offered as one reading; venue and date details added for [9], [10], [20].*

*Corrected in place, 18 December 2026: a cross-reference to a list of seven questions in paper 1, which has no such list, removed with its labels. See the errata.*
