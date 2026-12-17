---
title: "Funding What Nobody Owns"
subtitle: "Quadratic and retroactive funding in theory and in seven years of practice: why the matching pool is always too small, what an identity is worth to a cheat, and why the field has moved from mechanisms to institutions"
series: "The Second Anthology"
part: "V. Governance, institutions and people"
number: 23
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (capped quadratic funding, a Sybil break-even condition and the pairwise collusion bound, computed; and the published record of Gitcoin and Optimism rounds read together), with a literature synthesis on public goods funding"
---

# Funding What Nobody Owns

*Quadratic and retroactive funding in theory and in seven years of practice: why the matching pool is always too small, what an identity is worth to a cheat, and why the field has moved from mechanisms to institutions*

The Second Anthology · Paper 23 · v0.2 draft · 8 December 2026

---

## Abstract

Open-source software, protocol research and the other shared goods on which blockchains depend are public goods: everyone can use them, and no one can be charged for doing so, so markets underfund them. The crypto ecosystem has run the largest live experiments with two mechanisms designed to do better. Quadratic funding, proposed by Buterin, Hitzig and Weyl (2019), matches small donations so that a project's total is the square of the sum of the square roots of its contributions, which in theory funds public goods at the efficient level. Retroactive funding, pioneered by Optimism, rewards projects after the fact for impact already delivered. This paper computes what the mechanisms imply and reads them against the published record of Gitcoin's rounds since 2019 and Optimism's since 2021. Four results follow. First, quadratic funding's ideal match is (n − 1) times the direct contributions when n donors give equally, so no real pool can meet it: every round is capped, scaling all matches down by a common factor, which turns the mechanism into an allocation rule for a fixed budget that strongly favours breadth of support (Proposition 1). Second, a donor who splits a contribution c across m fake identities, on a project whose honest donors' square roots sum to S, gains about (S√(c/m) + c)/k from the next identity, where k is the capping factor: scarcity of matching funds is itself a Sybil defence, and the most profitable projects to inflate are the popular ones (Proposition 2). In Gitcoin's 14th round in 2022, 35.8 per cent of contributor accounts were flagged as likely Sybils. Third, Buterin's pairwise rule bounds what k colluders can extract to k(k − 1)M, but it damps honest donors who co-fund many of the same projects, so collusion resistance and support for real communities trade off (Proposition 3). Fourth, the record shows retreat from pure mechanisms: Gitcoin's crowdfunding peaked around 2021 and its 2025–26 round split $1.8 million across curated domains with several mechanisms; an analyst at Optimism's measurement partner wrote in 2024 that they lacked data to show retroactive funding produces better outcomes, and the Collective paused Retro Funding from May 2025, having committed 9.5 per cent of its 859 million OP allocation, with no new issuance forecast to April 2027 (Proposition 4). The mechanisms solved the arithmetic of public goods and ran into its sociology: identity, collusion and the measurement of impact. What has persisted are institutions, such as curated domains, expert juries and pledges to a defined group of contributors, that look more like Ostrom's commons than like a market.

## Plain-language summary

Some things everyone benefits from but no one wants to pay for, such as free software that thousands of businesses rely on. Economists call these public goods, and they are chronically underfunded. The crypto world has tried two clever ways to fund them.

The first, quadratic funding, uses a pool of donated money to match small gifts from the public, giving much more matching money to projects that many people support than to projects that a few people support generously. In theory, this funds each project at the right level. In practice, the matching it calls for is enormous, far more than any pool holds, so every round shrinks all the matches in proportion. The method also invites cheating: because breadth of support is rewarded, someone can create many fake accounts to look like many supporters. In one 2022 round, about a third of the accounts were flagged as likely fakes. Defences exist, but they also catch real communities whose members support the same projects.

The second method pays projects afterwards for the good they have already done. It avoids guessing in advance, but someone has to judge what impact a project had, which turned out to be hard. The network that ran the largest version paused it in 2025, after saying it did not yet have the data to show the approach worked better.

What has lasted are more ordinary arrangements: experts choosing which areas to fund, committees, and groups of core developers who receive pledged funds over several years. These look less like clever markets and more like the community institutions that have long managed shared resources.

## 1. The question

How well have the mechanisms designed to fund public goods on blockchains worked, and what limits them?

The question follows from the series' first principles. Blockchains depend on goods that no one owns: client software, cryptographic research, developer tools, specifications. Paper 3 asked who pays for a chain's security; this paper asks who pays for the shared work that makes a chain usable at all. It is also a test of a broader ambition, that mechanism design can replace committees and patrons with rules. If the mechanisms work, they are among the most transferable ideas the field has produced; if they do not, the reasons matter beyond crypto. The experiments are also unusually well documented. Contributions, matches and allocations are public, the designs are written down, and the programmes' own reviews are published, so the record allows a reading that most philanthropic or public funding programmes, whose internal deliberations are private, do not.

The paper's answer, in brief: quadratic funding's arithmetic forces capping and its incentives require identity; retroactive funding's promise depends on measuring impact, which has not been solved; and the funding that persists has moved to institutions.

## 2. Background

### 2.1 Public goods

Samuelson (1954) defined a public good as one whose consumption by one person does not reduce its availability to others, and showed that its efficient level is where the sum of everyone's marginal benefit equals its marginal cost [1]. Markets fail to reach that level because each beneficiary prefers that others pay. Open-source software is close to the textbook case: copying is free, and exclusion is impractical once code is published. Ostrom's work on commons, discussed in paper 21, describes how communities sometimes overcome the problem through institutions rather than markets.

### 2.2 Quadratic funding

Buterin, Hitzig and Weyl (2019) proposed that a project receive (Σᵢ √cᵢ)², the square of the sum of the square roots of its individual contributions cᵢ, with the difference between this and the sum of contributions paid from a matching pool [2]. Under their model's assumptions this yields the efficient level of funding, because each contributor's marginal effect on the total is proportional to the project's breadth of support. Many small contributions draw much more matching than one large contribution of the same total. The rule is the funding counterpart of quadratic voting, in which casting v votes costs v² (Lalley and Weyl 2018) [15]. The authors noted that the mechanism is vulnerable to collusion and to fake identities, and that its deficit, the matching required, can be large.

### 2.3 Retroactive funding

Retroactive public goods funding, proposed by Optimism, reverses the timing: rather than predicting which projects will produce value, a body of voters rewards projects for impact already delivered, on the principle that it is easier to agree on what was useful than on what will be. Optimism ran rounds from 2021, with voters called badgeholders and later a mix of citizens and guest voters, and dedicated a large share of its token supply to the programme [6], [8].

### 2.4 Older answers

The problem is old, and so are the answers. Olson (1965) showed that large groups fail to provide collective goods unless members are coerced or offered "selective incentives", private benefits available only to those who contribute [16]. States answer with taxation; open-source software has historically answered with patronage, by firms that employ developers because they depend on the software, and with reputation, a selective incentive for contributors. Tabarrok (1998) proposed the dominant assurance contract, in which an entrepreneur promises to refund contributors and pay them a bonus if a funding target is not met, making contribution a dominant strategy when the target is reached [17]; crowdfunding platforms use the refund half of this idea.

The crypto ecosystem added two things. Its foundations and protocol treasuries, funded by token issuance, created large patrons with an interest in the shared infrastructure, and a culture of open experimentation let them try new allocation rules in public. Quadratic and retroactive funding are best understood as allocation rules for those patrons' money, not as replacements for patronage: in every round discussed below, most of the money came from a treasury or foundation, and the mechanism decided how to divide it.

### 2.5 Terms used below

- **Matching pool**: the funds available to match contributions in a round.
- **Capping factor k**: the factor by which ideal matches are scaled down so that their total equals the pool.
- **Sybil**: a fake identity created to appear as several contributors.
- **Collusion**: coordination among real contributors, such as reciprocal donations, to increase matching.
- **Badgeholder**: a voter in Optimism's retroactive funding rounds.

## 3. State of the art

### 3.1 Theory and its refinements

Pasquini (2020, revised 2022) analysed the matching required by quadratic funding [3]. The required match grows with the square of the number of contributors while direct contributions grow linearly, so in practice every round runs a "capped" version in which all ideal matches are scaled down by one constant. Capped quadratic funding no longer equalises marginal social benefits across projects, and the inefficiency grows as funds become scarcer, contributions more evenly spread and contributors more numerous. In Gitcoin's 2020 rounds (GR7 and GR8) he found the funding constraint binding early, capping factors in the range of about 10 to 20, and the constraint reached in "less than four days"; a 25 per cent mid-round increase in the pool barely changed the factor; and reciprocal backing, team members funding the projects of their own contributors, made up about 20 per cent of contributions, a lower bound.

Buterin (2019) proposed pairwise coordination subsidies: each pair of contributors' joint subsidy is scaled by M/(M + their total joint subsidy across all projects), which bounds what any k colluding agents can extract to k(k − 1)M [4]. Miller, Weyl and Erichsen (2023) proposed connection-oriented cluster matching, which rewards support that comes from socially diverse groups rather than one cluster, and argued it resists several technical definitions of collusion [5].

### 3.2 Gitcoin's record

Gitcoin has run quadratic funding rounds since 2019. A summary posted to its forum in May 2026, which its author marks as drafted with an AI assistant and possibly containing errors, gives the arc [7]. The first round in 2019 raised a few thousand dollars from a few hundred contributors. Round 12, in December 2021, raised $6.1 million for about 1,800 grants. Round 14, in June 2022, faced a Sybil wave: Gitcoin's governance brief recorded 16,073 of 44,886 contributor accounts flagged, 35.8 per cent, and 167,988 of 623,400 contributions, 26.9 per cent, against an estimated true Sybil incidence of 22.1 per cent (±3) [9]. Later rounds were smaller: about $680,000 crowdfunded in GG18 (August 2023), and $933,000 in total across 11 rounds and 517 projects with 7,700 donors in GG21 (August 2024), with $370,000 of Gitcoin's own matching [7]. GG24, whose donation window ran from 14 to 28 October 2025 (some domains continued into 2026), the first round of a "Gitcoin 3.0" strategy, distributed over $1.8 million across six domains, such as developer tooling, research and privacy, each with its own operator and mechanism; about 35 per cent came from partners, a figure computed from the summary's components (its own "54% co-funded" is inconsistent with them) [7]. One GG24 domain used "deep funding", in which models and prediction markets estimate the weights of a dependency graph of open-source projects, checked against pairwise comparisons submitted by human evaluators; $350,000 was approved for allocation this way, to be finalised when the round closes with GG25 [10]. When checked on 8 December 2026, Gitcoin's grants site still showed GG24 as its current round and announced no GG25.

### 3.3 Optimism's record

Optimism's retroactive rounds grew and then contracted [6]. Round 1 distributed $1 million with 24 voters; Round 2, 10 million OP with 74 voters; Round 3, 30 million OP with 146 voters and over 600 approved projects; Round 4, 10 million OP; Round 5, 8 million OP; Round 6, 2.4 million OP; and Round 7 two tracks of up to 8 million OP each. The designs changed every round: median-based scoring, metric-based scoring, category allocations, guest voters chosen by trust graphs or random sortition. Top recipients included Protocol Guild, go-ethereum and Solidity in the early rounds, and in Round 7's onchain-builders track, Uniswap, Aerodrome and Velodrome.

In November 2024 an analyst with Optimism's measurement partner wrote that "we don't (yet) have the data to show that retroactive funding produces superior outcomes", that voters with over 600 projects "felt overwhelmed", that metric-based scoring produced "a steep power law distribution" while the next round's results were "very flat", and that one round created an incentive to split work into smaller projects [11]. The Foundation announced for 2025 a continuous, metrics-driven programme with 850 million OP dedicated [12]. In August 2026 it reported that Retro Funding had been paused for the year to April 2026, "no new rounds or missions were initiated", that cumulative commitments stood at 81.4 million OP, about 9.5 per cent of the 859 million allocation, and that the pause "allows the Collective to evaluate the impact of the OP committed to date"; its forecast for the year to April 2027 showed no new OP from Retro Funding [8]. A social-choice analysis of Optimism's voting rules by Briman, Talmon, Kreitenweis and Idrees (2025), using Round 4's 108 badgeholders and 229 projects, found that a rule called Majoritarian Phantoms resisted bribery and manipulation better than the median rules used, with small differences in fairness [13].

### 3.4 Institutions

Alongside the mechanisms, simpler arrangements have grown. Protocol Guild pools pledges of tokens to a defined list of Ethereum core developers, vesting over four years; by November 2024 it had distributed $20 million to 181 members, with $33.5 million more vesting [14]. Gitcoin's shift to curated domains with named operators [7] and Optimism's move to expert-guided, metric-informed allocation [12] point in the same direction.

### 3.5 The gap

The theory and the record are usually discussed apart. What is missing is a computation of what capping, Sybils and collusion do to the mechanism's incentives, read together with the record, to explain why practice moved as it did.

## 4. Investigation

The script `code/23-public-goods/fund.py` implements quadratic funding, capped matching, Sybil splitting and pairwise bounding, and tabulates the published record; its output is in `output.txt` (Appendix A).

### 4.1 Why the pool is always too small

**Proposition 1 (the matching requirement and capping).** With n donors each giving c to a project, quadratic funding's total is n²c, so the ideal match is n²c − nc = (n − 1) times the direct contributions. Any round with a fixed pool D and ideal matches summing to more than D must scale every match by k = (Σ ideal matches)/D, and the resulting allocation is proportional to each project's ideal match, (Σ√cᵢ)² − Σcᵢ, which grows with the square of the number of donors.

*Derivation.* (Σᵢ √c)² = (n√c)² = n²c. The capped rule divides each ideal match by the same k, so shares of the pool equal shares of ideal matches. ∎

The numbers make the point (output §1): 100 donors of $10 call for $99,000 of matching on $1,000 of donations; 10,000 donors call for nearly $1 billion. No real pool approaches this, so in every round the mechanism's efficiency result is set aside and what remains is an allocation rule. In a simulated round of 200 projects with heavy-tailed donor counts and a pool the size of GG21's $370,000 Gitcoin matching (output §2), the scaling factor was 8.4, the top ten projects took 95 per cent of matching, and the top project alone took 52 per cent. A project's match correlated 0.93 with its number of donors and 0.92 with its direct dollars, since in this round the two move together. Capped quadratic funding is, in effect, a popularity-weighted division of a fixed sum, with popularity measured by the square of summed root contributions. That is a defensible rule for a community fund, but it is not the efficient provision the theory promised, which is Pasquini's point [3].

### 4.2 What an identity is worth

Because the rule rewards donor count, it rewards fake donors.

**Proposition 2 (Sybil break-even).** Suppose a project's honest contributors' square roots sum to S, and an attacker contributes a total c split equally across m identities. The project's ideal total is (S + √(mc))². Under capping by k, and to first order for a project with a small share of the round's total ideal matches, the attacker's gain in matching from adding one more identity is approximately

(S√(c/m) + c) / k.

Splitting pays whenever the cost of an identity is below this.

*Derivation.* The attacker's identities contribute m√(c/m) = √(mc) to the sum of roots. Differentiating (S + √(mc))² with respect to m gives (S + √(mc)) · √(c/m) = S√(c/m) + c, and capping divides the match by k. ∎

The approximation holds k fixed, but k = Σ(ideal)/D rises as the attacker inflates the project. For a project with ideal match I in a round of total ideal Σ and pool D, an inflation Δ of its ideal match raises its payout by DΔ(Σ − I)/(Σ(Σ + Δ)), about (Δ/k)(1 − I/Σ). A project that already holds a large share of the round gains less than the fixed-k figure, because much of its extra ideal match is absorbed by the larger k; the formula is exact only in the limit of small projects (output §9).

The script's figures (output §3) show three features. Capping is a Sybil defence: at k = 50, the eleventh identity on a modest project is worth $0.40, against $19.76 uncapped. Honest support amplifies the gain: for an attacker giving $10, the tenth identity is worth $1.98 on a project with S = 10 and $5.88 on one with S = 50, at k = 10; so, among projects with small shares of the round, the most profitable to inflate are the popular ones (the endogenous-k correction trims this for projects that dominate a round), and the most tempting identities are added to projects that already deserve support. And the gain falls slowly with m, so an attacker with cheap identities keeps adding them.

Gitcoin's response, identity scoring through what became Gitcoin Passport and algorithmic flagging, is an attempt to raise the cost of an identity above this break-even. Round 14's figures show the scale of the problem and the cost of the defence: 35.8 per cent of accounts flagged against an estimated incidence of 22.1 per cent [9] means that many honest accounts were caught. The same structure appeared in paper 21, where quadratic voting with purchasable identities became linear for holders much larger than the identity price: square-root mechanisms are only as good as the identity system beneath them.

### 4.3 Collusion and community

**Proposition 3 (the pairwise trade-off).** Under Buterin's pairwise rule, a pair of contributors' subsidy on any project is scaled by M/(M + Σ_p √(cᵢₚcⱼₚ)), summed over all projects they co-fund. This bounds the total subsidy any k colluders can extract to k(k − 1)M, however much they give. It also damps the subsidy of any honest pair by the factor M/(M + their summed √(cᵢcⱼ)), which falls roughly as 1/r for a pair co-funding r projects.

The script shows both sides (output §4 and §6). With M = $5, ten colluders can extract at most $450, against $90,000 for ten colluders each giving $1,000 to one project under plain quadratic funding. But a group of real community members who each give $1 to each of their 20 shared projects sees each pair's per-project subsidy damped to 20 per cent of the plain rule at M = $5 (and to 5 per cent at M = $1, the value used in output §4). The rule cannot tell a collusion ring from a close community, because both look the same in the data: the same people supporting the same projects. Connection-oriented cluster matching [5] makes the same trade in a different form, rewarding diversity of support and so discounting support from tight groups. Whether that is right depends on whether a tight group is a cartel or a community, which is a judgement the mechanism was meant to avoid.

### 4.4 The record, read together

**Proposition 4 (retreat from pure mechanisms).** In both large programmes, the share of funds allocated by a single open mechanism fell after a peak, and the programmes moved towards curated domains, expert judgement and pauses for evaluation.

The evidence (output §5):

- Measured inconsistently, Gitcoin's reported totals fell from $6.1 million (Round 12 in 2021, "raised") to under $1 million (GG18 crowdfunded; GG21 total) by 2023–24; GG24 restored the total to $1.8 million by bringing in partners and splitting it across six domains with their own operators and mechanisms, one of them a dependency-graph method checked by human evaluators [7], [10].
- Optimism's per-round budgets fell from 30 million OP (Round 3) to 2.4 million (Round 6) before recovering to up to 16 million across Round 7's two tracks; voter numbers varied (111 to 178), and OP per voter fell from about 205,000 in Round 3 to 13,000 in Round 6. Each round changed the voting design. The Collective then paused Retro Funding entirely, having committed 9.5 per cent of the allocation, to evaluate the impact of what it had spent [8], after an analyst at its measurement partner wrote that the data to show the approach works better did not yet exist [11]. In January 2026 the Foundation said Retro Funding would not run for at least the next twelve months while it reviewed how the programme fits Optimism's strategy, and that it might propose reallocating the reserve set aside for it [19].
- Meanwhile Protocol Guild, which does no allocation at all beyond a list of members and a vesting schedule, had distributed $20 million [14].

Two cautions apply. Gitcoin's round-by-round figures come from a summary that its author flags as possibly containing errors [7], and the figures are not all on the same basis (crowdfunded, raised, total including matching). And the token-denominated budgets of both programmes moved with token prices, so a fall in budgets partly reflects markets rather than choices. Whether the share of public-goods funding allocated by a single open mechanism has fallen is therefore a judgement on these figures, not a measurement.

### 4.5 What the breadth premium does to a pool

Proposition 1 says capped quadratic funding divides a pool in proportion to ideal matches, which grow with the square of donor count. The script compares it with two simpler rules on the same simulated round (output §7): dividing the pool in proportion to dollars donated, and in proportion to the number of donors. Capped quadratic funding gave the top ten projects 95 per cent of the pool, with a Gini coefficient of 0.97, and left 151 of 200 projects with less than $100. Dividing in proportion to dollars gave the top ten 54 per cent; in proportion to donors, 51 per cent, with every project receiving at least $100.

The comparison is illustrative, since the simulated round's heavy-tailed donor counts drive much of the concentration. But the direction is general. Under capping, a project with twice as many donors of the same size receives about four times the match, so the rule amplifies differences in popularity rather than tracking them. That can be the intended design: the theory's point is that breadth of support signals public value. It also means that a round's results depend heavily on which projects can mobilise donors, which favours projects with existing audiences, and that the reward to mobilising, or to faking, donors is steep. Gitcoin's later move to splitting rounds into domains with their own operators [7] can be read partly as a response to this concentration.

### 4.6 Retroactive funding as an incentive

Retroactive funding's case rests on incentives before the fact: builders work on public goods because they expect to be rewarded for impact later, much as a startup expects to be valued for its results. That case depends on the expectation being credible. If a builder expects a reward R with probability p, the promise is worth p·R before any adjustment for risk, and less to a builder who cannot bear the variance.

Optimism's round budgets varied by a factor of about 12.5 between the largest (Round 3, 30 million OP) and the smallest (Round 6, 2.4 million OP), with a coefficient of variation of 0.78 across Rounds 2 to 6 (population standard deviation; 0.87 with the sample standard deviation; output §8), and the token's own price varied besides. Then the programme paused through April 2026, with zero forecast to April 2027 [8], and in January 2026 the Foundation said it would not run for at least twelve months [19]. One builder quoted when the 2025 programme was announced said that rewards came "too infrequently" and without "enough predictability with reward amounts" [12]. A promise that varies this much, and can stop, supports the incentive only weakly. This is not a criticism of the decision to pause, which was the reasonable response to missing evidence; it is an observation that a retroactive programme's incentive effect depends on a commitment the programme could not credibly make while it was uncertain whether its rewards tracked impact.

There is a circularity here. To show that retroactive rewards improve outcomes, a programme must run long and steadily enough for builders to respond to it; to justify running long and steadily, it must show that rewards improve outcomes. Optimism's pause broke the circle in the direction of caution.

### 4.7 Why measurement is the binding constraint

Retroactive funding moves the hard problem from prediction to measurement. A voter must judge how much value a project created, which for public goods is exactly what markets cannot reveal. Optimism tried human voting at scale (voters overwhelmed), metrics (power laws that rewarded what was measurable), category budgets (flat results), and guest voters chosen by trust graphs and sortition [6], [11]. Each change addressed a failure of the last. The pause is the honest outcome: without a way to show that rewards tracked impact, there was no basis to keep spending [8]. Deep funding is one answer, replacing direct judgement with a graph of credit between projects, estimated by models and checked by jurors [10]; it shifts the measurement problem to the graph's weights rather than removing it.

### 4.8 Three cases, walked through

*A popular developer library in a capped round.* It has 2,000 donors giving $5 each. Its ideal match is about $20 million; with k = 50 it receives about $400,000. A Sybil farm adding 1,000 identities at $1 each would raise its sum of roots from about 4,470 to about 5,470 and its ideal total by about $9.9 million, which would add about $200,000 of matching if k stayed at 50. Because the attack raises k, the gain depends on the library's share of the round: in a $1 million pool, where the library holds 40 per cent of ideal matches, it is about $100,000; in a $2 million pool, about $145,000 (output §9). Either way it is bought for $1,000 of donations and the cost of 1,000 identities. Identity costs of a few dollars do not deter that.

*A close research community.* Twenty researchers each give to each other's 20 projects. Under plain quadratic funding their mutual support draws large matches; under pairwise bounding with M = $1 it draws about a twentieth as much per pair, and with M = $5 a fifth. If the community is genuine, the bound underfunds it; if it is a ring, the bound has done its job.

*A retroactive round with 600 applicants.* A hundred voters cannot evaluate 600 projects carefully. They fall back on reputation and visibility, which advantages projects already known. Metrics help where impact is measurable, such as transactions or dependencies, and fail where it is not, such as research or education.

### 4.9 What it would take to do better

The investigation points to three conditions. Identity costs must exceed the Sybil break-even of Proposition 2 for the projects that matter, which for popular projects is tens of dollars per identity or more; proof-of-personhood systems are the route, with the privacy costs paper 24 discusses. Collusion resistance must be tuned to the community: a pairwise parameter M small enough to bound rings but large enough not to starve genuine clusters, set openly. And retroactive funding needs measurement before it needs money: published evidence, round by round, that rewards tracked impact.

The evidence need not be elaborate. A programme could publish, for each round, the allocation, the measures of impact available a year later (dependencies, usage, citations, contributors retained), and the correlation between the two, alongside the same correlation for projects that applied but were not funded. That comparison, between funded and unfunded applicants of similar standing, is the minimum needed to tell whether funding changed anything, and the public data that blockchain programmes generate make it cheaper to run than in most fields. Without it, every round's design change answers the complaints about the last round rather than evidence about outcomes.

## 5. The four lenses

### 5.1 Technical

The technical problems are identity and measurement, and neither is a matter of smart-contract engineering. Quadratic funding's contracts are simple; the hard part is deciding which addresses are people. Retroactive funding's distribution is simple; the hard part is deciding what a project was worth. Both depend on data outside the chain, which makes them oracle problems in the sense of paper 13.

Cryptography offers partial help against one kind of collusion: bribery. Minimal Anti-Collusion Infrastructure (MACI), maintained by the Ethereum Foundation's Privacy and Scaling Explorations group, encrypts votes and uses zero-knowledge proofs to publish a correct tally without revealing individual choices, so a voter can claim to have voted as a briber wished but cannot prove it [18]. That removes the briber's ability to verify the purchase. It does not stop reciprocal backing among friends, who need no proof, and it relies on a coordinator who can decrypt the votes and must be trusted not to collude, though not to count honestly, since the proofs check the count. MACI addresses the market for votes, not the community of like-minded donors that Proposition 3 cannot tell apart from a ring.

The two problems also interact. Strong identity, which defeats Sybils, makes donors legible, which makes bribery and coordination easier to arrange; privacy, which defeats bribery, makes Sybil detection harder, since flagging relies on patterns in donors' behaviour. A funding system must choose where on that trade to sit, and the choice is not technical.

### 5.2 Economic

Proposition 1 is an economic constraint: the mechanism's efficiency requires a subsidy that grows quadratically, so in practice it allocates a fixed budget, and the budget, not the mechanism, sets total funding. The budgets have come from foundations and treasuries funded by token issuance, which ties public goods funding to token prices. When prices fell, budgets fell; and when a treasury had to justify its spending, as Optimism's did, the absence of measured impact made the case hard. There is also a question of whose money it is. A protocol treasury funded by issuance is paid for by token holders through dilution, so its public goods spending is a tax on holders whose benefit is indirect. Holders tolerate such a tax when it plausibly raises the value of the network, which is again a claim about measured impact. Olson's selective incentives reappear here: the most durable programmes, such as Protocol Guild, fund contributors whose work the funders directly depend on, so the benefit to the funder is visible.

### 5.3 Institutional

The movement in Proposition 4 is an institutional story. Curated domains with named operators, expert juries, membership lists and vesting schedules are the kind of arrangements Ostrom found in long-lived commons: defined boundaries, rules matched to local conditions, monitoring by participants (paper 21). They trade the impartiality of a formula for the judgement of identifiable people, who can be held accountable and can adapt. That is not a failure of mechanism design so much as a finding about where mechanisms help: as inputs to judgement, such as a quadratic signal of community support or a dependency graph's weights, rather than as replacements for it.

### 5.4 Human and ecological

For recipients, the record has been volatile, as section 4.6 quantifies: budgets that ranged 12.5-fold across rounds, designs that changed every round, and a pause. One builder quoted by Optimism said rewards came "too infrequently" and without "enough predictability" [12]. For voters, the burden of evaluating hundreds of projects was heavy and unpaid. For donors, small contributions were amplified many times, which drew participation and also drew fakes. No ecological dimension is specific to the question.

## 6. Synthesis

Quadratic funding solved the arithmetic of public goods on paper: under its assumptions, matching breadth of support yields the efficient level. In practice the required subsidy grows with the square of the number of donors, so every round is capped and the mechanism becomes a popularity-weighted division of a fixed pool. Its reward for breadth makes identity the binding constraint, since a fake identity is worth (S√(c/m) + c)/k; its defence against collusion cannot distinguish a ring from a community. Retroactive funding moved the problem to measuring impact and has not solved it; Optimism paused its programme to evaluate what it had spent. What has persisted are institutions with identifiable people making judgements, informed by mechanisms rather than replaced by them.

The first principle at stake is the one paper 1 began with: a ledger replaces trusted judgement only where the facts it needs are on the ledger. Contributions are on the ledger; who contributed, and what the funded work was worth, are not. Public goods funding is therefore a case where the ledger can make an allocation transparent and auditable, but cannot make it objective.

## 7. The strongest case against

*The decline reflects token prices, not mechanism failure.* Reply: in part, and section 4.4 says so. But Optimism's pause was explained by the need to evaluate impact, not by a lack of funds: 777.6 million OP remained uncommitted [8]. The reply is weaker than it was, though: the Foundation has since said it may propose reallocating that reserve [19], so the funds may not stay earmarked for public goods.

*Capped quadratic funding is still a good rule.* A popularity-weighted division of a pool, resistant to capture by single large donors, is valuable even if not efficient. Reply: agreed; the paper's claim is that it is an allocation rule, not the efficient mechanism of the theory, and that its value depends on identity.

*Sybil defences have improved.* Passport scoring and cluster matching are better than in 2022. Reply: likely, but Proposition 2 says what they must achieve: identity costs above the break-even for the projects that matter. Published evidence that they do so would weaken this paper's conclusion.

*Pure mechanisms were never the goal.* Gitcoin and Optimism always described their programmes as experiments. Reply: yes, and the experiments produced a result. The paper reports it.

*The comparison is unfair because the mechanisms were asked to do more.* Quadratic and retroactive funding aimed at the whole open-source ecosystem, while Protocol Guild funds a known list. Reply: that is a fair description of the difference in ambition. The paper's claim is not that the broad programmes failed and the narrow one succeeded on equal terms, but that the broad programmes' difficulties came from exactly the features that breadth requires, open entry and judgement of unknown projects, which identity and measurement problems make hard.

*Protocol Guild is not a counterexample, since it serves a narrow group.* Reply: that is the point. A narrow, defined group with a simple rule has distributed more reliably than broad open mechanisms; boundaries, in Ostrom's sense, may be what made it work.

## 8. What would change the conclusion

- Published evidence from Optimism's evaluation that retroactive rewards tracked measured impact, followed by a resumed programme.
- A quadratic funding round with an identity system demonstrably above the Sybil break-even, and with flagging rates close to true incidence.
- Evidence that pairwise or cluster matching can separate rings from communities, for example by validating flagged clusters against independent information.
- Deep funding's graph weights shown to predict independent measures of a project's importance.
- A large programme that keeps an open mechanism as its main allocation rule for several years with stable budgets and published outcome evidence, which would show that the retreat in Proposition 4 was a phase rather than a finding.

## 9. What is declined

- **A fresh measurement of round outcomes.** The proxy blocks the indexers that hold round-level data; the record is taken from published summaries, with their caveats. The script's functions run on a round's contribution list, and the procedure is to compute ideal matches, the capping factor and the Sybil break-even per project from a round export.
- **Impact evaluation.** Whether funded projects produced value is the question Optimism paused to answer; this paper does not attempt it.
- **Public goods funding outside crypto.** Taiwan's use of quadratic voting and funding, philanthropic matching and government research funding are mentioned only in passing.
- **Protocol-level funding.** Proposals to fund public goods from protocol fees or issuance are related to paper 3 and left there.

## Related papers in this series

Paper 3 (Who Pays for Security) for the budget that funds a chain; paper 13 (The Problem of Outside Truth) for identity and impact as oracle problems; paper 21 (Ruling a Protocol) for quadratic voting with purchasable identities and Ostrom's principles; paper 24 (Privacy on a Public Ledger) for the privacy costs of identity systems.

## Appendix A. Computation

`code/23-public-goods/fund.py`, Python 3 and NumPy; output in `output.txt`.

- **§1** ideal match for n equal donors.
- **§2** a simulated capped round: 200 projects, donor counts from a Pareto(1.1) draw (times 5, plus 1), donations lognormal(1.5, 1.2), pool $370,000; reports the capping factor, concentration and correlations. Illustrative, not calibrated to any round.
- **§3** Sybil gains for m identities and the marginal identity value at m = 10, for three (S, c) settings and k = 1, 10, 50.
- **§4** r donors on one project under plain and pairwise-bounded quadratic funding, and the per-project damping for a pair co-funding r projects (M = $1).
- **§5** the published record, with arithmetic checks.
- **§6** the pairwise bound k(k − 1)M against plain quadratic funding.
- **§7** the same pool divided by capped quadratic funding, by dollars donated and by donor count.
- **§9** the library example of section 4.8 with k endogenous: the attacker's gain at three pool sizes against the fixed-k estimate.
- **§8** the variation of Optimism's round budgets.

## Claim status summary

| Claim | Status |
|---|---|
| Quadratic funding efficient under its model | established [2] |
| Required match grows quadratically; capped QF inefficient; Gitcoin 2020 capping factors | established [3] |
| Proposition 1: ideal match (n − 1) × direct; capped allocation ∝ ideal match | derived |
| Proposition 2: marginal identity worth (S√(c/m) + c)/k, to first order; ≈ (Δ/k)(1 − I/Σ) with k endogenous | derived |
| GR14: 35.8% of accounts, 26.9% of contributions flagged; 22.1% estimated incidence | reported [9] |
| Proposition 3: pairwise bound k(k − 1)M; damps honest co-funders | derived from [4] |
| Gitcoin round figures | reported (summary with stated caveats) [7] |
| Optimism round budgets and voters | reported [6] |
| Retro Funding paused; 81.4m of 859m OP committed; 0 OP forecast | reported [8] |
| Retro Funding not to run for at least 12 months; reserve may be reallocated (Jan 2026) | reported [19] |
| "We don't (yet) have the data..." | reported [11] |
| Protocol Guild: $20m to 181 members | reported [14] |
| Capped QF concentrates more than pro-rata rules (simulated round) | measured in simulation (illustrative) |
| Optimism round budgets: CV 0.78 (population; 0.87 sample), 12.5× range | derived from reported figures [6] |
| MACI: encrypted votes defeat verifiable bribery; trusted coordinator | established (documentation) [18] |
| Proposition 4: retreat from pure mechanisms | judgement on reported figures |
| The field has moved from mechanisms to institutions | judgement |

## References

[1] Samuelson, P. A. (1954). The Pure Theory of Public Expenditure. *Review of Economics and Statistics* 36(4): 387–389.

[2] Buterin, V., Hitzig, Z. and Weyl, E. G. (2019). A Flexible Design for Funding Public Goods. *Management Science* 65(11): 5171–5187. arXiv:1809.06421. https://arxiv.org/abs/1809.06421

[3] Pasquini, R. A. (2020, revised 2022). Quadratic Funding and Matching Funds Requirements. arXiv:2010.01193. https://arxiv.org/abs/2010.01193

[4] Buterin, V. (2019). Pairwise coordination subsidies: a new quadratic funding design. Ethereum Research, 4 June 2019. https://ethresear.ch/t/pairwise-coordination-subsidies-a-new-quadratic-funding-design/5553

[5] Miller, J., Weyl, E. G. and Erichsen, L. (2023). Beyond Collusion Resistance: Leveraging Social Information for Plural Funding and Voting. SSRN 4311507; described in RadicalxChange, Designing pluralistic mechanisms for quadratic funding, 12 January 2023. https://www.radicalxchange.org/media/blog/designing-pluralistic-mechanisms-for-quadratic-funding/

[6] Optimism governance forum (2025). RetroPGF/RF Evolution & Numbers. 19 July 2025. https://gov.optimism.io/t/retropgf-rf-evolution-numbers/10128

[7] Gitcoin governance forum (2026). Gitcoin Grants Rounds: GR1 → GG24. 10 May 2026 (author notes AI-assisted drafting and possible errors). https://gov.gitcoin.co/t/gitcoin-grants-rounds-gr1-gg24/25253

[8] Optimism governance forum (2026). Collective Year 4 Budget Update and Year 5 Budget Outlook. 6 August 2026. https://gov.optimism.io/t/collective-year-4-budget-update-and-year-5-budget-outlook/10796

[9] Gitcoin governance forum (2022). GR14 Governance Brief. 1 July 2022. https://gov.gitcoin.co/t/gr14-governance-brief/11050

[10] Yeung, E., Lesaege, C. and Mehta, D. (2025). Deep Funding: A Prediction Market for Open Source Dependencies. Ethereum Research, 25 September 2025. https://ethresear.ch/t/deep-funding-a-prediction-market-for-open-source-dependencies/23101

[11] Optimism governance forum (2024). Lessons learned from two years of Retroactive Public Goods Funding. 5 November 2024. https://gov.optimism.io/t/lessons-learned-from-two-years-of-retroactive-public-goods-funding/9239

[12] Optimism (2024). Retro Funding 2025. Blog post, 21 November 2024. https://www.optimism.io/blog/retro-funding-2025

[13] Briman, E., Talmon, N., Kreitenweis, A. and Idrees, M. (2025). A Social Choice Analysis of Optimism's Retroactive Project Funding. arXiv:2508.16285. https://arxiv.org/abs/2508.16285

[14] The Defiant (2024). Protocol Guild has distributed $20M to support Ethereum development. 7 November 2024. https://thedefiant.io/news/blockchains/protocol-guild-has-distributed-usd20m-to-support-ethereum-development

[15] Lalley, S. P. and Weyl, E. G. (2018). Quadratic Voting: How Mechanism Design Can Radicalize Democracy. *AEA Papers and Proceedings* 108: 33–37. https://doi.org/10.1257/pandp.20181002

[16] Olson, M. (1965). *The Logic of Collective Action: Public Goods and the Theory of Groups*. Harvard University Press.

[17] Tabarrok, A. (1998). The private provision of public goods via dominant assurance contracts. *Public Choice* 96: 345–362.

[18] Privacy & Scaling Explorations (2026). MACI: Minimal Anti-Collusion Infrastructure, documentation. https://maci.pse.dev/docs/introduction

[19] Optimism Foundation (2026). Season 9: From Experiment to Organization. Blog post, 8 January 2026 ("The Retro Funding program will not run for at least the next 12 months"; the Foundation may propose to "re-allocate all or a portion of the tokens reserved for Retro Funding (~775M OP)"). https://optimism.io/blog/season-9-from-experiment-to-organization

---

*v0.2 changes (8 December 2026): after a cold read and reference audit, Proposition 2 now states that it holds k fixed and gives the endogenous-k gain (Δ/k)(1 − I/Σ), with a new script section (§9); the library example in §4.8 now reports about $100,000 in a $1 million pool rather than $200,000; Pasquini's capping factors corrected to 10–20; Proposition 3's damping described as falling roughly as 1/r, with the M = $5 figure (20 per cent); Optimism's Round 7 recovery, varying voter numbers and the Foundation's January 2026 statement added, with §7's reply weakened accordingly; Gitcoin's trend labelled as mixing measures; GG24 dates and Deep Funding's allocation status corrected; attributions narrowed to one analyst and one builder; "tenth" corrected to "eleventh" identity; CV labelled as population figure.*
