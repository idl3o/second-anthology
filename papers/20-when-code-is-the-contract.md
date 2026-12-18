---
title: "When Code Is the Contract"
subtitle: "Smart-contract failures, audits, formal verification and bug bounties: what each method can catch, and what none of them can"
series: "Second Anthology, Part IV: Scale, Security and Durability"
paper: 20
version: "v0.2"
date: 2026-12-09
status: "draft"
license: "CC BY 4.0"
---

# When Code Is the Contract

*Second Anthology, Paper 20 · v0.2 · 9 December 2026*

## Abstract

A smart contract is a program that holds and moves value according to its code, with no court in the loop. When the code is wrong, the money goes where the code says. This paper asks what kinds of code failure have cost the most, which assurance method would have caught each, and how much assurance the industry's methods actually buy. It reaches five results. First, the losses have moved away from code. Contract bugs were about half of 2026's hack incidents but about 5 per cent of its losses, which were dominated by stolen keys and compromised infrastructure, including a $6.3 billion theft from Binance in October. Contract code is now a frequent, modest source of loss, not the main one. Second, in fifteen major code-level exploits from 2016 to 2026 ($2.5 billion gross, $1.1 billion net of funds taken back from attackers), the cheapest method that would plausibly have caught the bug, given a stated property, was static analysis, a test, fuzzing or formal verification in eleven cases, carrying about two-thirds of net losses. In those eleven, the property needed was generic — solvency, health after every action, conservation of value, access only by the owner — rather than specific to the protocol. Second-order economic attacks, such as oracle and governance manipulation, and a compiler bug account for the remaining third. These lie outside what checking the contract's own code can find. Third, eleven of the fifteen protocols, carrying 93 per cent of net losses, had been audited, in line with a 2026 study that found that 48 per cent of incidents, carrying 55 per cent of losses, hit audited protocols. Audits are narrow, not useless: the code exploited was often outside their scope or changed after them. Fourth, the share of bugs that only one auditor finds implies many that none finds. In audit contests about 54 per cent of the bugs that no tool could detect were reported by a single auditor. Under a simple detection model, that pattern means at least about 30 per cent of comparable bugs are found by no one, and plausibly more than half. Bug bounties are the evidence: 94 per cent of long-running bounty programs eventually paid for a critical bug. Fifth, because no method is complete, containment matters. An outflow cap of c per hour and a response time of τ hours bound the loss at c·τ of value locked. Most large drains took minutes, so containment must be automatic. The fastest-growing risk is machine-speed exploit search by AI agents, which makes the gap between deployment and attack shorter. Code is a contract only to the extent that its properties have been stated and checked, and the useful question about any contract is which properties, checked how, and what bounds the loss when the check is wrong.

## Plain-language summary

Smart contracts are programs that hold money and follow their rules automatically. If the rules have a mistake, someone can take the money, and usually there is no way to reverse it. This paper looks at the biggest such mistakes and asks what would have caught them: a simple test, an automated tool, a mathematical proof, or none of these. Most could have been caught by testing that the contract never owes more than it holds, or that a borrower's account is always safe after any action. Those are general rules that apply to almost any financial contract. Some attacks, though, did not break the code at all: they manipulated the prices the code relied on, or the votes that governed it. The paper also finds that being audited is no guarantee: most of the exploited contracts had been audited, and the pattern of audit findings suggests that many bugs go unfound. Finally, it notes that by 2026 most stolen money was taken through stolen passwords and keys, not code bugs. Because no check is perfect, contracts should also limit how fast money can leave, so that a mistake costs a little rather than everything.

---

## 1. The question

Nick Szabo coined "smart contract" in the 1990s for a protocol that embeds contractual clauses in software and hardware, so that breach is expensive or impossible [1]. Ethereum made the idea general: any program can hold value and move it according to its code [2]. The phrase "code is law" came to stand for the stronger claim that the code's behaviour, not anyone's intention, defines what the contract is. The DAO, in June 2016, tested the claim within a year of Ethereum's launch: an attacker used a reentrancy bug to move about 3.6 million ether, a third of the fund, and the community chose to reverse it by hard fork, splitting off Ethereum Classic, whose community held that the code should stand [3]. Lessig's earlier sense of the phrase — that code regulates behaviour as law does, for good or ill — fits the history better [4].

A program can be wrong in ways that a written contract cannot. A written contract with a mistake goes to a court, which reads it for intent. A smart contract with a mistake executes the mistake. The question for this paper is how such mistakes happen, how they can be caught before they execute, and how much each method of catching them buys.

Three questions are central here. *What fails, and how?* Smart contracts fail through code, through the data they read, through the people who control them, and through the tools that build them. *Who pays?* Usually the depositors, sometimes a backer, and occasionally no one because the funds come back. *What can be known in advance?* A program's behaviour is, in general, undecidable; what can be known is whether it satisfies stated properties.

The first anthology's *A Consistent Fiction* studied mechanisms that check only their own internal coherence, and concluded that "a consistent fiction is consistent": such a mechanism can be perfectly coherent and wrong about the world, and closing that gap costs explicit contact with the world [30]. Formal verification has exactly this shape. It proves that code is consistent with a specification. It cannot prove that the specification describes the world the code will meet. §4.2 finds that the losses that no code-level method could catch are those in which the world — a price, a vote — was what the attacker manipulated.

## 2. Background

### 2.1 How contracts fail

The failures fall into five layers.

- **Code.** The contract's logic is wrong: it lets a caller re-enter before state is updated (reentrancy), skips a check, rounds the wrong way, overflows, or lets anyone call a function meant for its owner.
- **Data.** The contract reads a price or a message from outside and acts on it; the data is manipulated (paper 13).
- **Governance and control.** Someone with power over the contract — an upgrade key, a multisig, a token vote — uses it, or is tricked or coerced into using it (paper 21).
- **Toolchain.** The compiler, a library or a front end is wrong or compromised.
- **Keys and infrastructure.** The private keys that control contracts or wallets are stolen, or the machines that use them are compromised.

This paper is about the first layer and its boundary with the others.

### 2.2 How code is checked

- **Manual audit.** Specialists read the code, usually for a fixed period, and report findings. An audit covers a version of the code and a defined scope.
- **Static analysis.** Tools such as Slither scan code for known patterns: reentrancy, unchecked calls, dangerous delegate calls.
- **Testing and fuzzing.** Unit and integration tests check intended behaviour on chosen inputs. Fuzzers generate many inputs automatically; *invariant* or property-based fuzzing checks that a stated property holds after any sequence of calls.
- **Formal verification.** A tool proves that the code satisfies a stated property for all inputs, or produces a counterexample. It is complete relative to the property and the model of the environment.
- **Bug bounties and contests.** Outside researchers are paid for valid findings, before deployment in contests and after deployment in bounties.
- **Containment.** Pause guardians, rate limits, supply caps and time locks do not prevent bugs but bound what a bug can cost.

### 2.3 The limit

Rice's theorem says that every non-trivial property of what a program computes is undecidable in general [5]. No tool can decide, for every contract, whether it can lose money. Every practical method therefore either checks known patterns (sound only for those patterns), checks chosen inputs (sound only for those inputs), or proves stated properties (sound only for those properties). The question is never "is this contract safe?" but "which properties have been checked, and how?"

## 3. State of the art

### 3.1 The record

The catalogue of failures is long. Atzei, Bartoletti and Cimoli classified attacks on Ethereum contracts in 2017 [6]. Zhou and co-authors systematised DeFi attacks in 2023 [7]. Zhang, Zhang, Xu and Lin studied 516 exploitable bugs in 2023, 462 from 113 Code4rena audit contests and 54 from real exploits. About 80 per cent in both sets were "machine-unauditable": no existing analysis tool could detect them, and the authors confirmed that Slither and Oyente found none of them [8]. Among the machine-unauditable bugs, price-oracle manipulation was the most common real-world type (12 of 35 real exploits, 34 per cent), and erroneous accounting the most common in contests (27 per cent). About 54 per cent of the machine-unauditable contest bugs were reported by only one auditor [8]. Rezaei and co-authors traced $1.09 billion of losses in 50 incidents from 2022 to early 2025 to four tiers of root cause in roughly equal shares (24, 24, 24 and 28 per cent): protocol logic design, lifecycle and governance, external dependencies, and implementation [9].

The landmarks used in this paper are these.

- **The DAO (June 2016).** Reentrancy; about 3.6 million ether moved; reversed by hard fork [3].
- **Parity multisig (November 2017).** A user called an uninitialised library contract's initialiser, became its owner and destroyed it, freezing about 513,774 ether in the wallets that depended on it [10].
- **Poly Network (August 2021, about $611 million).** A crafted cross-chain call replaced the keepers; all funds returned (paper 18).
- **Cream Finance (October 2021, about $130 million).** Manipulation of the price used to value collateral [11].
- **Wormhole (February 2022, about $326 million).** A signature check bypassed (paper 18). Jump Crypto refilled the bridge at once; a year later, under an English High Court order, Jump and Oasis clawed back about $140 million from the exploiter [31].
- **Beanstalk (April 2022, about $182 million).** A flash loan bought enough governance votes to pass a proposal that drained the protocol in one transaction. Omniscia had audited the code, but the governance path exploited was outside the audit's scope [12].
- **Nomad (August 2022, about $190 million).** An upgrade made the zero root valid (paper 18).
- **Mango Markets (October 2022, about $114 million).** The trader pumped the price of the platform's own token used as collateral and borrowed against it; he returned about $67 million under a settlement. A jury convicted him of fraud and manipulation in 2024; in May 2025 the trial judge set the convictions aside, acquitting on the wire-fraud count and vacating the others for improper venue [13].
- **Euler (March 2023, about $197 million).** A function added to fix an earlier bug let a borrower donate collateral without a solvency check; the attacker returned about $177 million [14].
- **Curve pools and Vyper (July 2023, about $70 million).** A bug in some versions of the Vyper compiler broke the reentrancy guard in pools compiled with them [15].
- **KyberSwap Elastic (November 2023, about $48 million).** Precision loss in tick crossing; about $4.7 million was recovered [16][32].
- **Cetus (May 2025, about $223 million).** An overflow check in an open-source math library tested against a 256-bit limit instead of 192 bits; Sui validators froze about $162 million [17].
- **Balancer v2 (November 2025, more than $100 million).** Rounding in the wrong direction, compounded across many small swaps in low-liquidity pools [18].
- **Truebit (January 2026, about $26 million).** An unchecked integer overflow in mint pricing in a five-year-old contract [19].
- **Verus (May 2026, about $11.6 million).** The Ethereum side of the Verus bridge accepted a crafted transfer without checking that it was backed; the exploiter returned 4,052 ether (about $8.5 million) and kept $2.8 million as a bounty [33]. The same flaw was used again in July for about $7.5 million [34].

### 3.2 Where losses come from now

The composition of losses has shifted. Chainalysis counted $3.41 billion stolen in 2025, of which the Bybit theft, about $1.5 billion, was 44 per cent; North Korea's hackers took at least $2.02 billion. Losses from DeFi protocols stayed low even as value locked rebounded [20]. The Bybit theft was not a contract bug: attackers compromised a developer machine at the multisig wallet provider, injected code into the wallet's web interface, and altered a transaction while Bybit's signers approved it [21]. Sherlock's review of the first quarter of 2026 found that smart-contract exploits of DeFi protocols fell about 89 per cent year on year, while social engineering and phishing made up 84 per cent of dollar losses [19]. Drift's $285 million loss in April combined pre-signed transactions obtained by social engineering from a 2-of-5 council with no time lock, and a fake collateral token with a manufactured price history [22]. Kelp's $292 million loss days later came from a forged cross-chain message accepted by a single verifier (paper 18). The largest code-level failure of 2026 was not in a contract: in September an attacker used a range-proof caching flaw in the Liquid Network's node software to peg out about $320 million of unbacked bitcoin, then returned about 85 per cent [35][36]. On 29 October 2026 attackers linked to North Korea took about $6.3 billion from Binance, the largest theft on record; Binance said no private key leaked and about $3 billion was frozen, and blockchain-analytics firms attributed the theft [23]. A December 2026 tally of DeFiLlama data put losses from January to November at about $8.84 billion in 377 incidents, with contract flaws about half of incidents but about 5 per cent of losses [24].

### 3.3 What audits find

Beyer studied 23,818 findings from 22 audit firms and 218 incidents over four years [25]. In his data, 105 incidents (48 per cent), carrying about $4.3 billion of $7.76 billion in losses (55 per cent), hit protocols with at least one public audit. Audit findings concentrate on logic errors and code quality, while losses concentrate on key compromise, phishing and supply-chain attacks, which audits rarely examine. Nine of the twelve largest audited-but-exploited incidents had causes outside audit scope; the other three were contract bugs in code changed after the audit, or in paths it had not reviewed. His conclusion: audits are "narrowly effective but broadly incomplete" [25].

Individual cases show how. Trail of Bits reviewed Balancer v2 three times in 2021 and 2022; it found rounding issues by fuzzing in one review, flagged rounding behaviour as of undetermined severity in another, and the third excluded the math library later exploited [18]. Euler's exploited function had been added to fix a reported bug and was reviewed by a prior auditor [14]. Cetus had been audited and said its sense of security had been "misplaced" [17].

### 3.4 Formal verification, bounties and machines

Formal verification has moved from research to routine for large protocols. Certora, whose prover was open-sourced in February 2025, reported in January 2026 that it had found over 720 vulnerabilities before deployment in 2025; the figures are the company's own [26]. Trail of Bits' recommendation after Balancer is to state rounding invariants and check them by fuzzing and formal verification [18].

Immunefi reported in April 2026, across 593 bounty programs from January 2021 to February 2026, that 93.9 per cent of programs active for five years or more had paid for at least one confirmed critical bug, with $107.3 million paid for criticals, a median payout of $20,000 and a mean of $114,355 [27]. The largest single payout remains Wormhole's $10 million in 2022 for a bug that could have frozen or stolen funds [28].

Machines now audit and attack. Anthropic's red team reported in December 2025 that frontier AI agents, given 405 contracts exploited between 2020 and 2025, produced working exploits for about half; on 20 exploited after the models' training cut-off, one model exploited 13. Scanning 2,849 recently deployed contracts found two new vulnerabilities, at an average cost of $1.22 per agent run [29]. Immunefi said in December 2026 that most active researchers on its platform now use AI, and that it had confirmed 37 critical vulnerabilities in November 2026 against six a year earlier [24].

### 3.5 The gap

The literature catalogues bugs and measures audit coverage. Missing is the mapping from each large exploit to the cheapest method that would have caught it, and whether the property that method needed was generic or protocol-specific. Also missing is an estimate of what audit data imply about bugs that no one found. The investigation addresses both, and states what containment can bound.

## 4. Investigation

### 4.1 Method

The investigation uses published post-mortems and a numpy script (`code/20-smart-contracts/contracts.py`, Appendix A). For each of fifteen major code-level exploits it records gross loss, the amount taken back from the attacker (returned, frozen, seized, clawed back or reversed), the bug class, whether the protocol had been audited, and two judgements. The first is the cheapest method that would plausibly have caught the bug before deployment, given a property someone could reasonably have stated: static analysis (S), a test of intended behaviour (T), invariant fuzzing (F), formal verification (V), an economic or adversarial model of the environment (E), or verification of the compiler (C). The second is whether a *generic* property would have sufficed: solvency (assets cover liabilities), health after every action, conservation of value across a transaction, no mint without a matching deposit, or privileged functions callable only by their owner. Replenishment by a backer, such as Jump refilling Wormhole or Sui compensating Cetus's users, is not counted as recovery, since it moves the loss rather than undoing it. Smart contracts only: the Liquid Network failure, in node software, is excluded and tested in §4.6. These are judgements from the post-mortems, not reproductions, and §4.6 tests their sensitivity.

### 4.2 What would have caught each

**Table 1. Fifteen code-level exploits: class, cheapest catching method, generic property (US$ million).**

| Incident | Year | Gross | Net | Class | Cheapest method | Generic property suffices | Audited |
|---|---|---|---|---|---|---|---|
| The DAO | 2016 | 50 | 0 (fork) | Reentrancy | Static analysis | Yes (conservation) | No |
| Parity multisig | 2017 | 150 (frozen) | 150 | Access / initialisation | Test | Yes (owner-only) | Yes |
| Poly Network | 2021 | 611 | 0 | Access / initialisation | Formal verification | Yes (owner-only) | Yes |
| Cream | 2021 | 130 | 130 | Oracle | Economic model | No | Yes |
| Wormhole | 2022 | 326 | 186 | Verification | Test | Yes (no mint without deposit) | Yes |
| Beanstalk | 2022 | 182 | 182 | Governance | Economic model | No | Yes (out of scope) |
| Nomad | 2022 | 190 | 151 | Access / initialisation | Test | Yes (no mint without deposit) | Yes |
| Mango Markets | 2022 | 114 | 47 | Oracle | Economic model | No | No |
| Euler | 2023 | 197 | 20 | Accounting | Fuzzing | Yes (health after action) | Yes |
| Curve / Vyper | 2023 | 70 | 18 | Compiler | Compiler verification | No | Yes |
| KyberSwap Elastic | 2023 | 48 | 43 | Arithmetic | Fuzzing | Yes (conservation) | Yes |
| Cetus | 2025 | 223 | 61 | Arithmetic | Formal verification | Yes (conservation) | Yes |
| Balancer v2 | 2025 | 128 | 100 | Arithmetic | Fuzzing | Yes (conservation) | Yes |
| Truebit | 2026 | 26 | 26 | Arithmetic | Fuzzing | Yes (no mint without deposit) | No |
| Verus | 2026 | 12 | 3 | Accounting | Fuzzing | Yes (conservation) | No |
| **Total** | | **2,457** | **1,118** | | | | |

**Table 2. Shares of net loss.**

| Cheapest method | Incidents | Net share | | Property | Incidents | Net share |
|---|---|---|---|---|---|---|
| Test | 3 | 44% | | Generic suffices | 11 | 66% |
| Fuzzing | 5 | 17% | | Protocol- or environment-specific | 4 | 34% |
| Formal verification | 2 | 5% | | | | |
| Static analysis | 1 | 0% | | Audited | 11 | 93% |
| Economic model | 3 | 32% | | Not audited | 4 | 7% |
| Compiler verification | 1 | 2% | | | | |

**Observation 1.** Eleven of fifteen exploits, carrying about 66 per cent of net losses, would plausibly have been caught by checking the contract's own code against a property that applies to almost any financial contract. The tests that would have caught the three largest net losses in this group — Wormhole, Nomad and Parity — are of intended behaviour: a forged signature must be rejected, a fresh deployment must reject unproven messages, an uninitialised library must not accept a new owner. None needed advanced tools; each needed someone to write the test for the case that mattered.

**Observation 2.** The remaining 34 per cent came from attacks in which the code did what it was written to do. Cream and Mango read prices that the attacker could move; Beanstalk counted votes that the attacker could borrow. No check of the contract against its specification could find these, because the specification assumed the world: that prices reflect markets, that voters hold their tokens. They are caught, if at all, by modelling the adversary's power over the environment: what it costs to move a price (paper 13), or to borrow a vote (paper 21). This is the boundary *A Consistent Fiction* describes: a consistent specification of a wrong world.

**Observation 3.** Formal verification is the cheapest catching method in only two cases by this coding, but it would have caught every case in which fuzzing or a test would have, given the same property. Its advantage is completeness relative to the property; its cost is that the property must be stated, and the arithmetic cases (Cetus, Balancer, KyberSwap) are where completeness matters most, because the failing inputs are rare and specific. Balancer's loss needed a sequence of small swaps in a low-liquidity pool with particular parameters [18]; Cetus's needed a value between 2¹⁹² and 2²⁵⁶ [17].

**Observation 4.** Eleven of fifteen protocols, carrying 93 per cent of net losses, had been audited, more than Beyer's 48 per cent of incidents and 55 per cent of losses [25] (the sample here is weighted to large incidents, which are more often audited). Beanstalk shows the commonest form of the gap: the code was audited, but the path exploited was out of scope. Being audited is weak evidence of safety against code bugs and almost none against the attacks in Observation 2.

### 4.3 What one finder implies about none

Zhang et al. report that about 54 per cent of the machine-unauditable contest bugs in their data were found by only one auditor [8]. These are the bugs that matter here, since tools catch the rest. If many bugs are found by exactly one searcher, many are probably found by none.

**Proposition 1 (unseen bugs).** Suppose n auditors search independently, and bug i is found by each with probability p_i, where the p_i are drawn from a Beta(a, b) distribution. The number of auditors who find bug i is beta-binomial. Given n and the share s of detected bugs found by exactly one auditor, each shape a determines b and hence the share of bugs found by no one. In the homogeneous limit (all p_i equal, n large), the count is Poisson with mean μ, the singleton share among detected bugs is μe^{−μ}/(1 − e^{−μ}), and the undetected share is e^{−μ}.

*Derivation.* Standard beta-binomial and Poisson-limit algebra; the script solves for b by bisection. ∎

**Table 3. Share of bugs found by no auditor, given that 54 per cent of found bugs were found by one.**

| Auditors n | a = 0.1 | a = 0.3 | a = 1 | a = 3 | a = 30 (near-homogeneous) |
|---|---|---|---|---|---|
| 10 | 88% | 72% | 51% | 38% | 30% |
| 30 | 88% | 73% | 53% | 40% | 32% |
| 100 | 88% | 74% | 54% | 41% | 33% |

The homogeneous limit gives μ ≈ 1.12 and an undetected share of about 33 per cent. Allowing bugs to differ in difficulty — some easy, many hard — raises the undetected share in every case computed, to above half for a ≤ 1. The number of auditors barely matters once it is fixed by the observed singleton share. This is the logic of the Good–Turing estimator for unseen species, applied to bugs.

The model's independence assumption cuts both ways. Auditors who share tools and training find the same bugs, which raises duplicates and makes singletons rarer for a given undetected share; the observed 54 per cent then implies even more unfound. Contest deduplication rules and the incentives to report only high-confidence findings move the numbers in uncertain directions. The robust conclusion is the order of magnitude: a population of audits in which most bugs are found once is a population in which a large fraction are found never.

The bounty record agrees. Fitting Immunefi's shares of programs with a paid critical by age [27] to F(t) = π(1 − e^{−ht}) gives π ≈ 0.93 and a half-life of discovery of about nine months. The figure is indicative only: Immunefi's groups are programs active for at least one, two or more years, so they overlap and the youngest group includes the oldest programs, which makes the fitted half-life too short. Almost every long-running program had a critical bug that its audits missed, and the rate at which they surface is fast at first and slows. Survivorship complicates the reading — programs that end may differ from those that last — but the plateau near 94 per cent is hard to reconcile with audits that find most critical bugs.

### 4.4 What containment can bound

**Proposition 2 (containment bound).** If a contract caps outflows at a fraction c of its value locked per hour, and the time from the first malicious outflow to an effective pause is τ hours, the loss from any exploit is at most min(E, c·τ·V), where E is the exploitable value and V the value locked.

*Derivation.* Outflows at most c·V per hour for τ hours. ∎

**Table 4. Loss bound as a share of value locked.**

| Cap per hour | τ = 15 min | τ = 1 h | τ = 6 h |
|---|---|---|---|
| 2% | 0.5% | 2% | 12% |
| 5% | 1.2% | 5% | 30% |
| 10% | 2.5% | 10% | 60% |

The bound is useful only if τ is short. Reported drains took minutes: Drift's attacker made 31 withdrawals in about 12 minutes [22]; Kelp paused 46 minutes after its drain (paper 18). Human response is too slow; containment must be automatic — a cap enforced by the contract, or a monitor with authority to pause. The cost is to honest users: a cap delays large legitimate withdrawals and, in a crisis, can look like a bank refusing to pay (paper 6). Caps also add their own code and their own controller, who becomes a target. Cetus and Sui show another form of containment: validators froze $162 million by refusing the attacker's transactions [17]. It worked, and it showed that a chain's validators could do it.

### 4.5 Findings

1. In 2026, contract bugs were about half of hack incidents but about 5 per cent of losses; keys, infrastructure and social engineering dominated (reported).
2. In fifteen major code-level exploits, the cheapest method that would plausibly have caught the bug was static analysis, a test, fuzzing or formal verification of a generic property in eleven cases, about 66 per cent of net losses (Observation 1; coded).
3. The other 34 per cent came from oracle and governance manipulation and a compiler bug, which checking the contract against its specification cannot find (Observation 2; coded).
4. Eleven of fifteen, carrying 93 per cent of net losses, were audited; a 2026 study found 48 per cent of incidents and 55 per cent of losses hit audited protocols (Observation 4; coded and reported).
5. A 54 per cent single-finder share implies at least about a third of comparable bugs are found by no one, and over half if difficulty varies (Proposition 1; modelled).
6. About 94 per cent of long-running bounty programs eventually paid for a critical; indicative discovery half-life about nine months, probably an underestimate (fitted to reported data).
7. An outflow cap c and response time τ bound loss at c·τ of value locked; drains take minutes, so containment must be automatic (Proposition 2; derived).

### 4.6 Sensitivity of the coding

The "cheapest method" coding is a judgement, and three alternatives are worth stating. Poly Network could be coded as a test (a cross-chain call must not reach the keeper-management function), moving 0 per cent of net loss since its funds were returned. Wormhole could be coded as static analysis (the exploited call used a deprecated function), which would move about a sixth of net losses from tests to static analysis without changing Observation 1. Euler could be coded as formal verification rather than fuzzing, again without changing it. Moving Mango or Cream into the code-level group, on the argument that a contract should refuse collateral whose market it can see is thin, would raise Observation 1's share to about 70 per cent (Mango alone), 78 per cent (Cream alone) or 82 per cent (both). Adding the Liquid Network failure, a code bug a test of backing would have caught, raises it to 68 per cent. Counting Jump's replenishment of Wormhole as recovery would lower it. Before the Wormhole clawback and KyberSwap recovery were counted, the share was 70 per cent. Under this paper's recovery rule, the two-thirds figure is therefore closer to a lower bound than an upper one.

## 5. The four lenses

### 5.1 Technical

The technical lens says that the hard part is stating properties, not checking them. Every method in §2.2 checks something against something: a pattern, a test case, an invariant. The generic invariants in Table 1 — solvency, health after action, conservation, no mint without deposit, owner-only — are short to state and apply to nearly every financial contract. Writing them down and checking them by fuzzing and, for arithmetic, by formal verification would have addressed most of the code-level losses in the record. That is not hindsight in the usual sense: the properties are the same for every lending market or exchange, and they were knowable before any of these protocols launched.

Two technical trends cut in opposite directions. Machine auditing makes property checking and exploit search cheap: an agent run costs about a dollar [29]. That helps defenders who run it before deployment and attackers who run it after. Anthropic's Claude Mythos Preview, announced in April 2026, prompted wide concern that AI could find and exploit DeFi bugs at machine speed [37]. Formal verification has moved the other way, into the largest protocols: Certora announced in July 2026 that it had formally verified Aave V4's core contracts and math libraries [38]. Old contracts are the exposed flank: Truebit's flaw sat in a five-year-old contract [19], and Verus's was used twice [33][34], and immutable code cannot be patched, only drained or abandoned.

### 5.2 Economic

The economic lens explains why bugs survive. An audit is a fixed-price, fixed-time engagement on a fixed version of the code; its incentive is to find enough to justify the fee, not to find everything, and it carries no liability for what it misses. Contests pay per finding and so reward breadth, which explains the long tail of single finders (Proposition 1). Bounties pay after deployment, when the bug is worth most to an attacker; Immunefi's median critical payout of $20,000 [27] is small next to the value at risk in a large protocol, though the largest payouts, such as Wormhole's $10 million [28], show that some protocols price this correctly. The rational bounty is set against what an attacker could take and keep, net of the risk of being traced; paper 18 found that recovery and freezing have become more common, which lowers the attacker's expected haul and makes a given bounty more competitive.

The shift of losses to keys and infrastructure (§3.2) has an economic logic too. As contract code has become harder to break, attackers have moved to the cheapest remaining path: people and machines. Spending on code assurance has diminishing returns once the code is no longer the weakest layer (paper 18, Proposition 3).

### 5.3 Institutional

"Code is law" was never the institutional reality. The DAO was reversed by fork [3]. Sui's validators froze Cetus's funds [17]. Arbitrum's Security Council froze Kelp's (paper 18). Mango's exploiter was prosecuted and convicted, and the convictions were later set aside [13]. Each intervention made the same point: when code produces an outcome the community regards as theft, institutions with power over the system intervene, and the system's credibility depends on how rarely and how predictably they do so. Paper 22 traced how courts treat such cases.

Ten years after the DAO, its unclaimed recovered funds, more than 75,000 ether, were turned into a security endowment in January 2026, with curators including Vitalik Buterin, funding security research and incident response from staking yield [3]. Its first quadratic-funding round, from April to May 2026, paid out more than $1 million to 134 projects [3]. The history has come full circle: the first great contract failure now pays for preventing others.

### 5.4 Human and ecological

For people, the human cost of a contract failure falls on depositors who could not have read the code and relied on audits and reputation. Users cannot verify properties; they can only see who has checked what. Disclosure of which invariants have been formally verified, which contracts are upgradeable and by whom, and what caps limit outflows would let users act on the properties that matter (paper 15 argued the same for rollups).

The ecological lens finds little beyond the series' general findings (paper 25).

## 6. Synthesis

Three conclusions follow.

The first is that code has become a smaller part of the problem. In 2026, contract bugs were frequent and individually modest, while the large losses came through keys, infrastructure and people. A security budget that goes mostly to code review is aimed at a layer that is no longer the weakest.

The second is that the code-level losses that remain were mostly preventable by checking generic properties. Most of the large exploits failed a property — solvency, conservation, owner-only, health after action — that applies to every financial contract and can be checked by tests, fuzzing and formal verification. Audits, as practised, did not reliably check them. The unseen-bug model and the bounty record together say that many bugs survive audit (Proposition 1). The remedy is not more audits of the same kind but stated invariants, checked mechanically, on every version.

The third is that some losses lie outside the code, and containment is the backstop for everything. Oracle and governance attacks succeed without a bug, because the specification assumed a world the attacker could change. No method is complete, so contracts should bound what any failure can cost, automatically, at the speed attacks happen (Proposition 2).

Code is a contract only to the extent that its properties have been stated and checked. The useful question about any smart contract is: which properties, checked how, on which version, and what bounds the loss when the check is wrong.

## 7. The strongest case against

**"The coding is hindsight."** Every post-mortem makes the bug look obvious. The answer is that the properties in Table 1 are generic: they were the same before each exploit as after, and they apply to every lending market, exchange and bridge. The claim is not that someone should have guessed the specific bug, but that checking a short list of universal properties would have exposed it. §4.6 shows that reasonable recoding moves the share upward, not down.

**"Proposition 1 assumes independent auditors."** It assumes them independent given each bug's difficulty; the spread of difficulty in the Beta model is itself a form of correlation, and it is what pushes the unfound share above half. Other correlations, such as shared tools and contest deduplication, cut in uncertain directions (§4.3). The model's numbers are illustrative; its order of magnitude is the robust part.

**"Formal verification would have been too expensive."** For the protocols in Table 1, which held hundreds of millions of dollars, it would have cost a small fraction of the loss. The harder objection is that verification checks only what is specified; Observation 2 concedes this, and Observation 3 notes that the arithmetic cases, where verification's completeness matters most, are among the largest losses.

**"Containment destroys the point of smart contracts."** A capped, pausable contract is less autonomous than an unstoppable one. But every large protocol already has an upgrade key or a council (paper 15, paper 21); the question is whether the power to stop outflows is bounded, transparent and fast. A rate limit encoded in the contract is more predictable than a council's discretion.

**"The 5 per cent figure understates code risk."** It is one year's tally, dominated by one $6.3 billion theft [23][24]. In 2025, excluding Bybit, code exploits were a larger share. The direction of the trend, from code to keys, is supported by several sources [19][20][25]; its magnitude varies by year.

## 8. What would change the conclusion

- A run of large exploits that no generic property would have exposed would weaken Observation 1.
- Data on how many auditors searched each contest and the full distribution of finder counts would replace Proposition 1's illustrative parameters with an estimate.
- Evidence that formally verified protocols are exploited through code at rates similar to unverified ones would undercut the case for property checking.
- A reversal of the shift from code to keys — for example, if AI-driven exploit search made contract bugs cheap to find faster than defenders fix them — would put code back at the centre.
- Published outflow-cap configurations and drain timings for large protocols would let Proposition 2 be tested against real incidents.

## 9. What is declined

The paper does not rank auditors, tools or protocols. It does not reproduce exploits or rerun the analyses in its sources: the proxy blocks explorers and data services, so it relies on post-mortems and published studies, and its coding is the author's. It does not cover wallet security, phishing or key management except as context, or the legal status of exploits (paper 22). It treats oracle and governance attacks only at their boundary with code (papers 13 and 21).

## Related papers in this series

Paper 13 (*The Problem of Outside Truth*) treats oracle manipulation. Paper 18 (*Crossing Between Chains*) treats bridge failures, several of which are code failures. Paper 21 (*Ruling a Protocol*) treats governance attacks such as Beanstalk. Paper 22 (*Code, Law and Jurisdiction*) treats how law responds. Paper 12 (*Contagion in Composable Finance*) treats how one contract's failure spreads. Paper 16 (*Proofs Without Disclosure*) found that most proof-system failures are under-constrained circuits, a close cousin of the missing checks here.

## Appendix A. Computation

`code/20-smart-contracts/contracts.py`, output in `output.txt`:

1. Fifteen incidents with gross loss, amount returned, frozen or reversed, class, cheapest catching method, generic-property flag and audit status; shares by each.
2. Proposition 1: beta-binomial counts for n ∈ {10, 30, 100} auditors and shape a ∈ {0.1, 0.3, 1, 3, 30}, with b solved by bisection so that 54 per cent of detected bugs have one finder; undetected share P(K = 0).
3. Fit of F(t) = π(1 − e^{−ht}) to Immunefi's shares at ages 1–5 years by grid search.
4. Proposition 2: loss bound c·τ for c ∈ {2, 5, 10}% per hour and τ ∈ {0.25, 1, 6} hours.

## Claim status summary

| Claim | Status |
|---|---|
| 2026: contract flaws ~half of incidents, ~5% of losses; $8.84bn Jan–Nov | reported [24] |
| Binance, 29 Oct 2026, ~$6.3bn, North Korea-linked | reported [23] |
| ~80% of exploitable bugs machine-unauditable; ~54% of those found by one auditor | reported [8] |
| 48% of incidents, 55% of losses hit audited protocols | reported [25] |
| Eleven of fifteen exploits (~66% of net) catchable by checking a generic property | coded from post-mortems |
| Oracle, governance and compiler cases (~34%) outside code-level checks | coded |
| Eleven of fifteen audited, 93% of net loss | coded [12] |
| Undetected share ≥ ~33% (homogeneous) and >50% for varied difficulty (Prop. 1) | modelled |
| 93.9% of 5-year bounty programs paid a critical; indicative half-life ~9 months | reported [27]; fitted, indicative |
| Loss ≤ c·τ·V under an outflow cap (Prop. 2) | derived |
| Code assurance has diminishing returns once code is not the weakest layer | judgement |

## References

[1] Szabo, N. (1997). Formalizing and securing relationships on public networks. *First Monday* 2(9). https://firstmonday.org/ojs/index.php/fm/article/view/548

[2] Buterin, V. (2014). Ethereum: a next-generation smart contract and decentralized application platform. White paper. https://ethereum.org/en/whitepaper/

[3] The Block (2026). The DAO hack at 10: from $50 million exploit to a $130 million Ethereum security fund. 18 June 2026. https://www.theblock.co/post/405248/ethereum-130-million-security-fund-the-dao-hack-10-years

[4] Lessig, L. (1999). *Code and Other Laws of Cyberspace*. Basic Books.

[5] Rice, H. G. (1953). Classes of recursively enumerable sets and their decision problems. *Transactions of the American Mathematical Society* 74(2), 358–366.

[6] Atzei, N., Bartoletti, M. and Cimoli, T. (2017). A survey of attacks on Ethereum smart contracts (SoK). *Principles of Security and Trust (POST 2017)*, LNCS 10204, 164–186.

[7] Zhou, L., Xiong, X., Ernstberger, J., Chaliasos, S., Wang, Z., Wang, Y., Qin, K., Wattenhofer, R., Song, D. and Gervais, A. (2023). SoK: decentralized finance (DeFi) attacks. *IEEE Symposium on Security and Privacy 2023*. IACR ePrint 2022/1773.

[8] Zhang, Z., Zhang, B., Xu, W. and Lin, Z. (2023). Demystifying exploitable bugs in smart contracts. *ICSE 2023*. https://www.cs.purdue.edu/homes/zhan3299/res/ICSE23.pdf

[9] Rezaei, H., Eshghie, M., Andersson, K. and Palmieri, F. (2025). SoK: root cause of $1 billion loss in smart contract real-world attacks via a systematic literature review of vulnerabilities. arXiv:2507.20175.

[10] Parity Technologies (2017). A postmortem on the Parity multi-sig library self-destruct. 15 November 2017. https://medium.com/paritytech/a-postmortem-on-the-parity-multi-sig-library-self-destruct-63daca3a4cf7

[11] rekt.news (2021). Cream Finance — REKT 2. October 2021. https://rekt.news/cream-rekt-2

[12] rekt.news (2022). Beanstalk — REKT. April 2022. https://rekt.news/beanstalk-rekt

[13] The Block (2025). Judge vacates Avi Eisenberg's fraud and manipulation convictions in Mango Markets case. 23 May 2025. https://www.theblock.co/post/355666

[14] The Block (2023). Whitehat claims a bug fix inadvertently led to the $200M Euler attack. 6 September 2023. https://www.theblock.co/post/249413/euler-finance-whitehat-unknowingly-caused-200-million-hack

[15] Vyper (2023). Vyper nonreentrancy lock vulnerability technical post-mortem report. August 2023. https://hackmd.io/@vyperlang/HJUgNMhs2

[16] BlockSec (2023). Yet another tragedy of precision loss: an in-depth analysis of the KyberSwap incident. November 2023. https://blocksec.com/blog/yet-another-tragedy-of-precision-loss-an-in-depth-analysis-of-the-kyber-swap-incident-1

[17] The Block (2025). Sui DEX Cetus says overlooked flaw in open-source library used by smart contract led to $223 million exploit. 27 May 2025. https://www.theblock.co/post/355795

[18] Trail of Bits (2025). Balancer hack analysis and guidance for the DeFi ecosystem. 7 November 2025. https://blog.trailofbits.com/2025/11/07/balancer-hack-analysis-and-guidance-for-the-defi-ecosystem/

[19] Sherlock (2026). The Sherlock Web3 security report Q1 2026. https://sherlock.xyz/post/the-sherlock-web3-security-report-q1-2026-every-major-hack-exploit-and-trends

[20] The Block (2025). Crypto hacks hit $3.4 billion in 2025, attacks on individual wallets rise: Chainalysis. 18 December 2025. https://www.theblock.co/post/382477

[21] The Block (2025). Lazarus appears to compromise Safe developer machine in lead up to $1.5 billion Bybit hack: report. 26 February 2025. https://www.theblock.co/post/343530

[22] The Hacker News (2026). Drift loses $285 million in durable nonce attack. April 2026. https://thehackernews.com/2026/04/drift-loses-285-million-in-durable.html

[23] Al Jazeera (2026). Binance says $6.3bn stolen in biggest crypto heist in history: what we know. 30 October 2026. https://aljazeera.com/news/2026/10/30/binance-says-6-3bn-stolen-in-biggest-crypto-heist-in-history-what-we-know

[24] Digital Today (2026). AI speeds up vulnerability hunting as crypto hacking losses nearly triple. 9 December 2026. https://www.digitaltoday.co.kr/en/view/136869/ai-speeds-up-vulnerability-hunting-crypto-hacking-losses-nearly-triple

[25] Beyer, S. (2026). The audit gap in blockchain security: a four-year empirical study of public audit findings and real-world exploit incidents. arXiv:2606.15465.

[26] The Cryptonomist (2026). Certora security and DeFi risk in 2025. 20 January 2026. https://en.cryptonomist.ch/2026/01/20/certora-security-defi-risk-2025/

[27] Immunefi (2026). Nearly every long-running bug bounty program on Immunefi has found a critical bug. 20 April 2026. https://immunefi.com/blog/research/nearly-every-long-running-bug-bounty-program-on-immunefi-has-found-a-critical-bug/

[28] The Block (2022). Wormhole announces $10 million bug bounty payout. https://www.theblock.co/amp/post/148085/wormhole-announces-10-million-bug-bounty-payout

[29] Xiao, W., Killian, C., Sleight, H., Chan, A., Carlini, N. and Peng, A. (2025). AI agents find $4.6M in blockchain smart contract exploits. Anthropic, 1 December 2025. https://www.anthropic.com/research/smart-contracts

[30] *A Consistent Fiction: Organizational Closure and the Limit of Coherence-Based Attestation* (2026). First anthology (Derivation of Value). `dov-papers/a-consistent-fiction.md`.

[31] Blockworks (2023). Jump Crypto recovers $140M from Wormhole hacker. February 2023. https://blockworks.co/news/jump-crypto-wormhole-hack-recovery

[32] The Block (2023). KyberSwap recovers $4.7 million after exploit. https://www.theblock.co/post/264756/kyberswap-recovers-4-7-million-after-exploit

[33] The Block (2026). Verus bridge exploiter returns 4,052 ETH. May 2026. https://www.theblock.co/post/402319/verus-bridge-exploiter-returns-4052-eth

[34] The Block (2026). New Verus Ethereum bridge attack. July 2026. https://theblock.co/post/409489/new-verus-ethereum-bridge-attack

[35] TheStreet (2026). Major DeFi hack becomes the largest of 2026 yet. September 2026. https://www.thestreet.com/crypto/markets/major-defi-hack-becomes-the-largest-of-2026-yet

[36] The Block (2026). Liquid Network attacker says they will return most of 4,000 BTC after bug fix. 7 September 2026. https://www.theblock.co/news/defi/2026-09-07-liquid-network-attacker-says-they-will-return-most-of-4000-btc-after-bug-fix-413673

[37] CoinDesk (2026). Move over bitcoin and quantum risks: Anthropic's Mythos AI changes everything for DeFi. 8 April 2026. https://www.coindesk.com/markets/2026/04/08/move-over-bitcoin-and-quantum-risks-anthropic-s-mythos-ai-changes-everything-for-defi

[38] CryptoNinjas (2026). Aave V4 clears formal verification as Certora confirms core protocol security and solvency. July 2026. https://www.cryptoninjas.net/news/aave-v4-clears-formal-verification-as-certora-confirms-core-protocol-security-and-solvency/

---

*When Code Is the Contract, v0.2, 9 December 2026. v0.2 changes after a fresh-reviewer cold read and reference audit: counted the Wormhole clawback (~$140m) and KyberSwap recovery (~$4.7m), with a stated rule that backer replenishment is not recovery, so net loss is $1,118m and the generic-property share 66 per cent (was 70); Beanstalk recoded as audited (out of scope), so 11 of 15 audited carrying 93 per cent; Drift no longer called 2026's largest DeFi loss, Kelp and Liquid Network added, Liquid tested in §4.6; the 54 per cent single-finder figure restricted to machine-unauditable bugs; Mango convictions wording; bounty half-life marked indicative; §7 aligned with §4.3; Truebit recoded arithmetic; Verus documented; Mythos, Aave V4 verification and the DAO fund's first round added; all reference URLs filled and weak sources replaced.*

*Corrected in place, 18 December 2026: a cross-reference to a list of seven questions in paper 1, which has no such list, removed with its labels. See the errata.*
