---
title: "Science and Commons on Chain"
subtitle: "Decentralised science, open-source rewards and tokenised carbon credits: where an on-chain record helped, and where it laundered"
series: "Second Anthology, Part VI: The Wider Field"
paper: 37
version: "v0.2"
date: 2026-12-09
status: "draft, reviewed"
license: "CC BY 4.0"
---

# Science and Commons on Chain

*Second Anthology, Paper 37 · v0.2 · 9 December 2026*

## Abstract

Blockchains have been offered as tools for the commons: for funding science outside grant agencies, for paying the maintainers of open-source software that everyone depends on, and for making carbon markets transparent. This paper examines three such efforts and asks one question of each. Did putting the record on a chain make the underlying good more trustworthy, or did it give an untrustworthy good a trustworthy-looking wrapper? It reaches three results. First, a pool that accepts any credit above an eligibility floor and lets holders redeem any credit in it is driven to the floor's quality. Depositors put in credits worth less than the pool token, and redeemers take out credits worth more. If the token trades at what it can be redeemed for, its price falls to the value of the worst eligible credits; fees let it settle in a band just above that floor but do not restore average quality. This is what happened to Toucan's Base Carbon Tonne: more than 21.6 million Verra credits were bridged in its first six months, 84.8 per cent from projects registered before 2013, and its price fell from $5–8 at launch, when outside demand held it well above the value of its credits, to $3–4 by April 2022, and to fractions of a cent after the registry stopped further bridging. Toucan later named this the "drag to bottom" problem and redesigned its pools around narrow allow-lists. Second, a reward paid per registered artifact, such as an open-source package, attracts spam whenever the reward per unit of honest work exceeds the cost of a unit of fake work. With free entry, spam's share of the metric approaches one as that cost approaches zero. The tea protocol's rewards for npm packages drew about 15,000 spam packages in April 2024, 281,512 in a single night in July 2024, and more than 150,000 linked to a further campaign by November 2025, polluting over 1 per cent of the registry. Third, an on-chain record faithfully preserves a claim. It cannot add what the claim lacks: whether a forest would have been cut anyway, whether a package does anything, whether a study replicates. A 2023 study in *Science* found that only about 6 per cent of the potential credits from the forest-protection projects it examined were linked to additional reductions, and in 2024 the main integrity body refused its label to the older renewable-energy methods behind much of the pooled supply. A token of such a credit carries the shortfall forward. The chain's transparency did help in a way its builders did not intend. Each token kept its project and vintage on chain, so analysts could audit the pools within months, and the registry Verra banned tokenising retired credits in May 2022. Decentralised science remains small: VitaDAO, the best-known funder, had deployed $4.7 million across 31 projects in total, about one ten-thousandth of what the US National Institutes of Health spends in a single year ($47.0 billion in 2025). The on-chain record helped where the good was already verifiable and the record made audit cheap. It laundered, in the sense this paper uses, where verification was the missing piece and the token made the unverified claim liquid.

## Plain-language summary

People hoped blockchains would help shared goods: fund medical research directly, pay the volunteers who write free software, and make carbon offsets honest by putting them on a public record. This paper looks at what happened.

In carbon markets, a project turned millions of old, cheap offset credits into tokens and pooled them, treating them all as the same. Because anyone could swap a good credit out and a bad one in, the pool ended up holding the worst credits, and its token's price collapsed. In open-source software, a project paid tokens to people who registered software packages, and spammers registered hundreds of thousands of useless ones. In science, crypto-funded research is real but tiny next to government funding.

The lesson is that a blockchain records claims faithfully, but it cannot check whether they are true. Where the thing being recorded could already be checked, the public record helped, and critics used it to expose the problems quickly. Where checking was the hard part, putting claims on a chain made weak claims easier to sell.

---

## 1. The question

A commons is a resource many people use and no one fully owns: a forest, a fishery, a body of scientific knowledge, the open-source code under most of the world's software. Elinor Ostrom showed that communities can govern commons well without either privatising them or handing them to a state, given clear boundaries, monitoring, graduated sanctions and rules the users help make [15]. Web3 projects have claimed to supply some of these tools on a ledger: transparent records, programmable rewards, and tokens that let anyone fund a shared good.

This paper examines three areas where that claim has been tested at scale. In *carbon markets*, offset credits issued by registries were turned into tokens and pooled. In *open-source funding*, tokens were paid to the developers of registered software packages. In *decentralised science* ("DeSci"), research was funded by organisations of token holders, with intellectual property recorded as tokens. Public-goods funding mechanisms such as quadratic funding and retroactive rewards are treated in paper 23 and are not repeated here.

The question is the same in each area. Did the on-chain record make the good more trustworthy, or did it wrap an untrustworthy claim in a trustworthy-looking form and make it easier to trade? The paper calls the second outcome *laundering*, meaning here making an unverified claim liquid. It does not mean hiding origin: as §4.4 shows, the token records often exposed it. It is an investigation: it derives two mechanisms, pooling and per-artifact rewards, calibrates them to the published record, and reads the third area against both.

The first anthology's *Independent and Expensive* found, in an abstract model, that a record secured by an external anchor evidences the anchor that was paid for, not the substrate it describes [14]. This paper finds the same pattern in a concrete form. A token proves that a registry entry existed and moved. It says nothing more about the forest.

## 2. Background

### 2.1 Carbon credits

A carbon offset credit represents a claimed reduction or removal of one tonne of carbon dioxide (or its equivalent). A project developer issues it under a standard, such as Verra's Verified Carbon Standard, after a methodology estimates what would have happened without the project. Buyers *retire* credits to claim the reduction against their own emissions. Credits differ greatly in quality. Some fund projects that would have happened anyway, such as large hydropower or wind plants that were already profitable. Others overstate the deforestation they prevented. Prices reflect this: in mid-2021, renewable-energy credits sold for about $1–2 a tonne and forest-protection (REDD) credits for about $4 [1].

The quality problem is old and independent of blockchains. In 2023 West and colleagues, using synthetic-control methods on forest-conservation (REDD+) projects in six countries (27 in the preprint), found that most did not reduce deforestation. Of 89 million potential credits from the projects they analysed, only about 5.4 million (6 per cent) were linked to additional reductions [5][6]. In August 2024 the Integrity Council for the Voluntary Carbon Market (ICVCM) ruled that eight renewable-energy methodologies, covering about 236 million unretired credits or 32 per cent of the market, would not receive its high-integrity label. It found them "insufficiently rigorous in assessing whether the projects would have gone ahead without the incentive" of carbon revenue [7]. In May 2026 it approved a revised Verra renewable methodology for newer projects [24], which leaves the older credits the 2024 ruling covered outside the label.

### 2.2 Open-source maintenance

Open-source software is a commons whose maintenance is chronically underfunded. A widely used library may be maintained by one or two volunteers. Proposals to pay maintainers in tokens rest on measuring their contribution, by counting packages, downloads or the number of other projects that depend on theirs, and paying in proportion.

### 2.3 Science funding

Most basic research is funded by governments. The US National Institutes of Health alone had a program level of $47.035 billion in fiscal 2025 [12]. DeSci proposes funding research through organisations of token holders who vote on proposals and share in any resulting intellectual property, recorded as a token, and spin-out companies.

### 2.4 Adverse selection and measurement

Two classic economic ideas organise what follows. Akerlof's 1970 "market for lemons" showed that when sellers know quality and buyers do not, a single price drives good goods out of the market [16]. Goodhart's law, in Marilyn Strathern's phrasing, holds that "when a measure becomes a target, it ceases to be a good measure" [17]. Pooling credits is a lemons problem. Paying per artifact is a Goodhart problem.

## 3. State of the art

### 3.1 Tokenised carbon

From October 2021, Toucan Protocol let holders of Verra credits *retire* them on Verra's registry, with the retirement noted as a transfer to Toucan, and mint a corresponding token on the Polygon chain. Tokens meeting a broad eligibility rule could be deposited in a pool to mint the Base Carbon Tonne (BCT), which could be redeemed for any credit in the pool. KlimaDAO, a protocol that bought BCT for its treasury and paid holders in its own token, drove demand [1]. CarbonPlan, a research nonprofit, analysed the on-chain record in April 2022 [1]. It found:

- more than 21.6 million Verra credits had moved on chain since October 2021, mostly into BCT;
- at least 84.8 per cent came from projects registered before 2013, which would be excluded under the cutoff for the Paris Agreement's Article 6 international trading rules;
- 99.9 per cent had initial crediting periods before 2016, making them ineligible for CORSIA, the international aviation offsetting scheme;
- about 28 per cent (6.0 million tonnes) came from "zombie" projects whose credits had found no buyer for years, such as a Chinese hydropower project whose retirements were 98.9 per cent through Toucan;
- KlimaDAO's treasury held tokens representing more than 17 million tonnes.

BCT traded at $5–8 at launch and had fallen to $3–4. CarbonPlan concluded that the pool was bringing old, unsold credits to market rather than funding new projects, and that blockchain offsets "are only as good as" the registry credits behind them [1].

On 25 May 2022 Verra prohibited, with immediate effect, creating tokens from retired credits. It said retirement is "widely understood to refer to the consumption of the credit's environmental benefit." It proposed instead to explore "immobilizing" credits in its registry for tokenisation, subject to safeguards [2]; a consultation followed in 2022, but no framework for tokenising immobilised credits had been adopted by the time of writing [21]. The same day, Toucan advised users "to pause the bridging of carbon credits on-chain until further notice" [22]. Toucan's later pools changed design. Its CHAR pool, launched in 2024 for biochar removal credits certified by Puro, admits only an allow-list of projects. Toucan described the "drag to bottom" problem of its earlier pools, in which "the most desirable TCO2s in the pool were redeemed first," and added dynamic deposit and redemption fees [3]. In May 2025 Toucan announced it would become an open-source project, spinning out a separate company; its CHAR and other pools continued [23]. By late 2026 BCT traded at about $0.0008, with an on-chain market capitalisation of about $13,000 [4].

### 3.2 Token rewards for packages

The tea protocol set out to reward open-source developers in tokens according to their packages' importance. Developers registered packages by adding a `tea.yaml` file naming a wallet. During a three-week incentive on its test network in 2024, about 15,000 spam packages, many with no function, flooded the npm JavaScript registry to farm points, and tea shut the rewards off in April 2024 [10]. In July 2024 Sonatype recorded 281,512 distinct packages with gibberish names appearing on npm overnight, forked from a repository tied to tea [9]. In November 2025 Amazon's security team reported more than 150,000 packages linked to a further tea token-farming campaign, using self-replicating automation [8]. Tea's chief executive called the abuse "a canary in the coal mine." He said the campaigns had polluted more than 1 per cent of npm, and described new ownership and provenance checks, monitoring for Sybil attacks (one actor posing as many) and quarantine of suspicious registrations [10]. Tea launched its main network and token on 4 June 2026 [25], so its rewards are now live; no figures on spam since launch had been published by the time of writing.

A conventional contrast is Germany's Sovereign Tech Agency, a public body whose Sovereign Tech Fund invests in open-source components "deemed essential for economic competitiveness and innovation." Its annual budgets were €13 million in 2022, about €22 million in 2023 and up to €16 million in 2024, spread over a few dozen projects by April 2025 [20]. It selects what to fund by deliberate review rather than by a metric anyone can inflate. It is slower and narrower than a permissionless reward, and it has paid for security audits and maintenance work on infrastructure that per-artifact metrics would rank low. Paper 23 treats the wider choice between curated and mechanism-driven funding of public goods.

### 3.3 Decentralised science

VitaDAO, a token-holder organisation funding research on ageing, is the best-known DeSci funder. It raised $4.1 million in a January 2023 round that included Pfizer's venture arm [18]. By December 2026 its site listed $4.7 million deployed across 31 projects, three spin-out companies and eight intellectual-property tokens [11]. Molecule, which builds the IP-NFT standard that links a token to a legal research agreement, raised a $13 million seed round in 2022 [19]. The sector's tokens have been volatile; its research funding, on published figures, is small.

What the IP-NFT records is instructive for Proposition 3 below. The token points to a legal agreement between funders and a research institution, and the agreement, not the token, decides who owns any results and on what terms. The token makes the funders' share transferable and its history public. It does not make the research more likely to succeed or replicate. Proposals to put research data or preregistrations on a chain face the same limit. A timestamp proves that a protocol existed before results were known, which is valuable against selective reporting. But timestamping is old and cheap, as paper 30 of this series found for tamper evidence generally. Conventional trial and study registries already provide it, and what a registry cannot enforce, whether researchers follow the protocol, a chain cannot enforce either.

### 3.4 Funding core infrastructure

Protocol Guild pools donations for about 170–190 people who maintain Ethereum's core software and distributes them through transparent on-chain vesting. In its fourth-quarter 2026 membership review, membership fell from 190 to 172, and its organiser said attributable inflows had "dropped sharply in recent weeks" [13].

## 4. Investigation

The computations are in `code/37-science-commons/commons.py` (Appendix A). Chain data could not be reached from the writing environment, so figures come from the published analyses above.

### 4.1 Pooling with a floor: the drag to bottom

Consider a pool that accepts any credit meeting an eligibility rule E and issues one token per credit deposited. Any token can be redeemed for any credit in the pool, chosen by the redeemer. Let credits have market values v outside the pool, and let the token trade at price p, which the proposition assumes equals what a token can be redeemed for. Outside demand for the token itself, such as a treasury buying it, can hold p above that value for a time. Ignore fees for the moment.

**Proposition 1 (drag to bottom).** In equilibrium, no credit worth more than p stays in the pool, because a token holder can redeem it and gain v − p. No eligible credit worth less than p stays out, because its owner can deposit it and gain p − v. The pool therefore holds only credits worth about p. Since the best remaining credit is always withdrawn first, the only stable price is the value of the worst eligible credits, v_min(E). Deposit and redemption fees widen the no-arbitrage band to [p(1 − f_d), p(1 + f_r)], so the price can settle somewhat above the floor, but the pool still holds only credits near the bottom.

The proposition is Akerlof's lemons result with an exit for the good credits. Two consequences follow. The token's value is set by the eligibility rule's floor, not by the average quality of credits that meet it. And the pool attracts the credits the outside market values least, so the pool brings exactly those credits to market.

The script simulates a pool over a stylised eligible supply: 60 per cent old renewable credits worth $1–2, 25 per cent REDD credits worth $3–5, and 15 per cent newer or higher-quality credits worth $6–15. Owners deposit when the token is worth more than their credit, holders redeem a random half of the credits worth more than the token each round, and the price moves halfway toward the pool's remaining average. That price rule builds in the assumption that the token is worth the average credit it can be redeemed for, so the destination follows from the construction; the simulation shows only the speed. Starting at $6.50, the price fell to $1.31 within ten rounds and to $1.00, the eligible floor, by sixty, by which point the fee-free pool had been almost emptied. With 5 per cent and 20 per cent fees it settled at $1.05 and $1.22, inside the band, with the 1,828 and 6,916 credits left in the pool all worth less than $2. An allow-list pool admitting only the $6–15 band converges to that band's floor, $6, which is the logic of Toucan's later design [3].

The record matches the proposition's predictions. The bridged credits were overwhelmingly old and from projects whose credits had not sold (84.8 per cent pre-2013, 28 per cent zombie) [1]. The price is where the record departs from the simple proposition. At launch, demand from KlimaDAO's treasury held BCT at $5–8, well above the $1–2 value of the credits it held [1]. After Verra's ban and Toucan's pause on bridging [2][22], a redeemed token could no longer be turned back into a credit sold on Verra's market, so the outside value the proposition relies on fell away, and the token fell far below any registry credit price [4]. The composition, though, is what the proposition predicts, and the protocol's own engineers named the mechanism [3].

### 4.2 Paying per artifact: spam until the margin

Consider a reward pool R per period divided among registered artifacts in proportion to a metric. Honest contributors supply H artifacts, each scoring w_h on the metric. A spammer can create artifacts at cost c each, each scoring w_s.

**Proposition 2 (spam threshold).** A single spammer creating x artifacts earns R·x·w_s/(H·w_h + x·w_s) − c·x. This has a positive optimum if and only if

  R/(H·w_h) > c/w_s,

that is, when the reward per unit of honest metric exceeds the cost per unit of spam metric. Under free entry, spammers enter until the average reward per spam artifact equals its cost, and spam's share of the metric is 1 − (c/w_s)·(H·w_h/R), which tends to one as c tends to zero.

The proof is a one-variable maximisation (Appendix A). With R = $1 million a period and 10,000 honest packages, so that the reward is $100 a package, the script finds the following. Counting packages, spam takes 99 per cent of the metric at a cost of $1 per spam package and 90 per cent at $10. It takes none only once spam costs at least the $100 an honest package earns. Changing the metric to one where spam scores a hundredth as much, such as real dependents, ends spam at a cost of $1 per package. At $0.01 it still leaves spam with 99 per cent.

Automated package creation costs close to nothing, so any per-package reward meets the condition. The record fits. Tea's three-week incentive drew 15,000 spam packages before rewards were shut off. Later campaigns produced hundreds of thousands of packages, which security teams had to detect and report [8][9][10]. The defences tea adopted, ownership and provenance checks, Sybil monitoring and registration-time screening, all work by raising c or lowering w_s. That is Proposition 2's prediction. They also cost the reviewing labour that per-artifact rewards were supposed to replace. Paper 4 of this series treats proof of personhood, the most general way to raise c.

A purely on-chain way to raise c is a stake: each registrant posts K per artifact, forfeited if the artifact is judged spam. If spam is caught with probability q, the expected cost of a spam artifact rises by q·K, so deterring spam under a package count needs q·K at least the reward per artifact. At $100 a package, that is a stake of $1,000 per package if one spam package in ten is caught, and $2,000 if one in twenty is. An honest maintainer of ten packages would have to lock up $10,000–20,000. The stake deters spam only by pricing out the volunteers the reward was meant to help, it exposes them to losing stakes to false positives, and it still needs someone to judge what counts as spam. Either way, the cost of verification reappears, as capital or as review.

### 4.3 What a record can and cannot carry

**Proposition 3 (provenance).** Let a claim C, such as "this credit represents one tonne avoided," be recorded faithfully on a chain. The record establishes that C was made, by whom, when, and what happened to the token afterwards. It does not change the probability that C is true. A buyer's assessment of a token's real content therefore equals their assessment of the underlying claim, while the token makes the claim cheaper to trade.

This is less a theorem than a definition of what a ledger does, and stating it makes the paper's question answerable. Where the probability that C is true is high, or can be checked from the record, the token adds liquidity to a good thing. Where that probability is low and hard to check, the token adds liquidity to a weak claim. That is the paper's definition of laundering. West and colleagues' 6 per cent figure for the forest-protection projects they studied [5] means that, for forest credits of that kind, a token of one tonne carries roughly a sixteenth of a tonne of verified reduction. BCT held mostly older renewable and hydropower credits, for which no comparable estimate exists, but whose methods ICVCM found unable to show the projects needed carbon revenue [7]. The token is no worse than the credit, and no better.

The arithmetic for a buyer is direct, whatever the credit type. A company retiring 1,000 tokens of credits whose additionality is 6 per cent has paid for about 60 tonnes of verified reduction. To obtain 1,000 real tonnes it would need about 16,700 such tokens, or credits of better quality. At 25 per cent additionality it would need 4,000, and at 50 per cent, 2,000. The token's price sets what the buyer pays per claimed tonne. Its additionality sets what the buyer gets per real tonne. A pool that admits all eligible credits at one price, by Proposition 1, ends up offering the claimed tonne with the lowest additionality the rule admits.

### 4.4 Where transparency helped

The same public record that let weak credits trade also let critics see them. CarbonPlan's April 2022 analysis used Toucan's on-chain data and Verra's public registry to identify zombie projects and vintage distributions within six months of launch [1]. Verra's ban followed about seven weeks later [2]. Bridging also retired each credit on Verra's registry, so no credit was counted twice, and each token kept its project and vintage data on chain [1]. Open-source spam was detected by registry scanners because the packages and their `tea.yaml` wallet links were public [8][9]. Protocol Guild's transparent vesting lets any donor see where funds go and how membership changes [13].

The pattern is consistent. The chain made *audit* cheap. It did not make *verification of the underlying good* cheap, and where that was the binding constraint, the gain in audit came after the damage.

### 4.5 A three-question test

The three propositions give a test that can be applied to any proposal to put a commons on a chain. First, is the quality of the good observable at the point where it is tokenised? If not, and the rule treats eligible items as interchangeable, Proposition 1 predicts a drag to the bottom. Second, does the rule pay per unit of a metric that can be manufactured more cheaply than the reward per unit? If so, Proposition 2 predicts spam. Third, is the binding constraint verification of the underlying good, or coordination and audit among people who can already verify it? If verification, Proposition 3 says the chain will not supply it.

**Table 1. The test applied**

| Case | Quality observable at tokenisation? | Metric cheap to fake? | Binding constraint | Outcome |
|---|---|---|---|---|
| Toucan BCT (2021–22) | No: broad eligibility, varied quality | n/a | Verification | Drag to bottom; price ~$0.0008 [1][4] |
| Toucan CHAR (2024–) | Partly: allow-list of certified biochar projects | n/a | Verification, delegated to the certifier | Narrow pool; floor set by the allow-list [3] |
| Verra immobilisation (proposed 2022, not adopted) | As good as the registry | n/a | Verification, kept by the registry | Token mirrors registry entry [2] |
| tea package rewards (2024–25) | No | Yes: automated packages | Verification of usefulness | Hundreds of thousands of spam packages [8][9][10] |
| Protocol Guild | Yes: curated members | No: membership is reviewed | Coordination and audit | Works as designed; membership and inflows falling in 2026 [13] |
| VitaDAO IP-NFTs | Funding decision reviewed by members | No | Coordination; research risk unchanged | Small but functioning [11] |
| Sovereign Tech Fund (conventional) | Yes: reviewed selection | No | Coordination and funding | Works; scale set by a public budget [20] |

The cases that worked share a feature: a person or institution checked quality before anything was recorded. The chain then carried an already verified fact. The cases that failed asked the chain's rules to do the checking.

The test does not say chains are useless for commons. It says where their value lies: in making the record of verified facts public, durable and cheap to audit, and in moving money among people who already trust what is being funded. That is a narrower role than the one the projects claimed, but a real one.

## 5. The four lenses

### 5.1 Technical

The technical contribution is a public, append-only record with programmable rules. That record served audit well (§4.4). The programmable rules are where the trouble started. A pool rule that treats all eligible credits as equal is a lemons machine (Proposition 1), and a reward rule that pays per artifact is a spam machine (Proposition 2). The repair in both cases was to narrow the rule, through allow-lists and provenance checks, which returned discretion to people.

### 5.2 Economic

Both mechanisms fail on the same economic point. A uniform price or reward meets an unobserved quality difference. Fungibility is a virtue for money and a vice for credits whose quality varies. The commons funded by these mechanisms was the floor: the cheapest credits, the cheapest packages.

DeSci's economics are different and less damning. Its problem is scale, not laundering. VitaDAO's cumulative $4.7 million is about 1/10,000 of a single year of NIH's program [11][12]. Token-funded science can fund projects that agencies decline, and that has value, but it is not an alternative system of science funding. Open-source funding shows a similar gap of scale, smaller in degree. Germany's public fund alone budgeted roughly €50 million over its first three years for reviewed selection [20], while the largest token reward scheme for packages spent its effort fighting spam.

### 5.3 Institutional

The institutions that improved the record were not on chain. Verra's rule change [2], ICVCM's assessment of methodologies [7], independent researchers [1][5] and the security teams that found package spam [8][9] all came from outside. Ostrom's design principles include monitoring by people accountable to the users and graduated sanctions [15]. The chain supplied a monitoring surface. The monitoring itself, and every sanction, came from registries, standard-setters, researchers and package registries.

Ostrom's eight design principles for long-lived commons make the division of labour concrete [15]. Table 2 sets each against what a chain can supply.

**Table 2. Ostrom's design principles and what a ledger supplies**

| Principle | What a ledger can supply | What it cannot |
|---|---|---|
| Clearly defined boundaries (who may use the resource) | A public list of members or eligible items | Deciding who or what belongs: the eligibility rule of Proposition 1 |
| Rules fitted to local conditions | Programmable rules | Knowing local conditions, such as a forest's real baseline |
| Users take part in making rules | Token voting | Representation that tracks use rather than holdings (paper 21) |
| Monitoring by people accountable to users | A cheap public record to monitor | The monitoring itself, which outside analysts did [1][8] |
| Graduated sanctions | Automatic penalties, such as slashing a stake | Judgement of what deserves a sanction (§4.2) |
| Cheap conflict resolution | A shared record of facts | Resolving disputes about claims the record cannot verify |
| Outside authorities recognise the users' right to organise | Nothing directly | Legal recognition, which Verra's ban shows can be withdrawn [2] |
| Nested enterprises for large systems | Composable contracts | Coordination across registries, standards and states |

The ledger's column is real: a public membership list, programmable rules, a cheap monitoring surface, automatic penalties. The second column holds every judgement the principles require. The tokenised-carbon and package-reward schemes tried to replace that second column with the first, and failed in the ways §4 describes.

Where an institution chose the on-chain rule well, the outcome was better. Toucan's later allow-list pools and Protocol Guild's curated membership are curated by people, with the chain carrying the record.

### 5.4 Human and ecological

The ecological stakes are the largest in the paper. Credits that represent no real reduction allow emissions that would otherwise have been avoided or paid for. Pooled tokens brought tens of millions of old credits into use, and the retirement of a zombie credit funds no new reduction (§3.1). Whether any of those credits displaced a buyer who would otherwise have bought a better credit is not knowable from the data. CarbonPlan's analysis suggests the pool mostly created demand for credits no one had wanted [1].

Many of the people behind the 2021–22 tokenised-carbon boom believed they were helping the climate, and buyers of pool tokens often thought they were funding new projects. The gap between that belief and the composition of the pool is itself a human cost. It reduced trust in a market that needs trust to direct money toward real reductions.

The human costs of package spam fell on registry operators and on developers who must now screen dependencies for junk packages. Volunteer maintainers, the people per-artifact rewards meant to help, gained little: rewards flowed to whoever registered most.

## 6. Synthesis

Across the three areas, the on-chain record helped in one way and hurt in two. It helped by making audit cheap and fast. Critics read the record and named the problems within months. It hurt where its rules turned an unobserved quality difference into a single price (Proposition 1) or a single reward (Proposition 2). The result was a pool of the worst credits and a registry of spam. It could not do the one thing these commons most needed, verifying the underlying good (Proposition 3). That stayed with registries, standard-setters, researchers and reviewers.

The rule of thumb that follows is simple. Put a commons on chain when the good is already verifiable and the problem is coordination or audit: vesting payments to a known group, recording a research agreement, tracking retirements. Do not expect a chain to supply verification. Where verification is missing, a token makes the unverified claim liquid.

## 7. The strongest case against

**"Tokenised carbon brought transparency the market badly needed, and did no harm: every bridged credit was retired on the registry, so nothing was double-counted, and retiring a zombie credit through a pool is no worse than retiring it off chain."** Much of this is right, and §4.4 credits it. The harm, if any, lies in demand: the pool gave old, unwanted credits a buyer, and a buyer of the pool token who thought it funded new reductions was mistaken. But the transparency's first use was to expose what the tokens had done. A design that had admitted only verified, high-quality credits would have offered the same transparency without the laundering. Toucan's later pools moved toward that design.

**"The BCT collapse was about KlimaDAO's tokenomics, not pooling."** For months, demand, not arbitrage, set the price, and KlimaDAO's demand and its unwinding drove the price's path. But the composition of the pool, old and unsold credits, is what Proposition 1 predicts under any demand path, and Toucan's own engineers identified the drag to bottom as a pool-design problem [3].

**"Spam is a solvable engineering problem."** It is solvable by raising the cost of spam, which Proposition 2 makes precise. Every solution named so far, ownership checks, provenance and quarantine, adds human or institutional review. The mechanism remains useful, but it is no longer the automatic, permissionless reward that was its selling point.

**"DeSci is early, and small funders always start small."** True. The argument here is not that DeSci has failed but that, on present evidence, it complements rather than replaces public funding. A DeSci funder deploying hundreds of millions of dollars a year would change that reading.

**"Allow-lists and review recentralise what was meant to be permissionless."** They do. That is the paper's finding, not an objection to it. Permissionless rules that treat unequal things as equal fail in the ways Propositions 1 and 2 describe, and the repair is curation. A chain can still make the curators' decisions public and their records durable, which is more accountability than many conventional curators offer. What it cannot do is remove the need for them.

**"Conventional carbon markets launder too."** They do, as West and colleagues and ICVCM show [5][7]. Proposition 3 says a token is no worse than the credit, and no better. The specific harm of pooling is that it selected for the worst credits and made them liquid.

## 8. What would change the conclusion

- A pooled credit token with broad eligibility whose price held above the eligible floor for years without curation would contradict Proposition 1.
- A per-artifact reward scheme without identity or review costs that avoided spam at scale would contradict Proposition 2.
- A DeSci funder deploying research funding comparable to a mid-sized national agency (billions of dollars a year) would change the economic lens.
- Evidence that tokenised credits displaced lower-quality conventional purchases, rather than adding demand for unsold credits, would soften the ecological lens.

## 9. What is declined

The paper does not reconstruct Toucan's or KlimaDAO's pools from chain data, because the environment cannot reach it; it relies on CarbonPlan's published analysis and current tracker figures. It does not assess the quality of individual carbon projects, compliance carbon markets, or regenerative-finance projects beyond carbon. It does not treat quadratic funding or retroactive public-goods funding (paper 23), the governance of DeSci organisations (paper 21), or the securities status of research tokens. The pool simulation's adjustment rule and supply mix are stylised; the paper claims only the destination, which Proposition 1 fixes.

## Related papers in this series

Paper 4 (*One Person, One Key?*) treats identity as a way to raise the cost of fake participants. Paper 13 (*The Problem of Outside Truth*) treats oracles, the general case of Proposition 3. Paper 21 (*Ruling a Protocol*) treats token governance. Paper 23 (*Funding What Nobody Owns*) treats public-goods funding mechanisms. Paper 26 (*Tokens for Things*) treats tokenised real-world assets, of which carbon credits are a case. Paper 38 (*Keeping Records for a Century*) treats what happens to records over the long run.

## Appendix A. Computation

`code/37-science-commons/commons.py`, output in `output.txt`:

1. Proposition 1: 30,000 eligible credits (60% $1–2, 25% $3–5, 15% $6–15 per tonne, stylised); 20% of outside owners may deposit each round if the token price, net of deposit fee, exceeds their credit's value; 50% of credits in the pool worth more than the price plus redemption fee are redeemed each round; price moves halfway to the pool's remaining mean. Fees (0, 0), (5%, 5%), (20%, 20%); allow-list band $6–15.
2. Proposition 2: maximise R·x·w_s/(H·w_h + x·w_s) − c·x, giving x* = (√(R·w_s·H·w_h/c) − H·w_h)/w_s, positive iff R/(H·w_h) > c/w_s. Free entry sets R·w_s/(H·w_h + X·w_s) = c. R = $1m, H = 10,000, c ∈ {$0.01, $1, $10, $100}, w_s/w_h ∈ {1, 0.01}.
3. Scale ratios from published figures.
4. Stake needed to deter spam: K = (R/H)/q for q ∈ {0.05, 0.10, 0.25, 0.5}.
5. Offsetting with credits of additionality a ∈ {0.06, 0.25, 0.5, 1}: verified tonnes per 1,000 tokens, tokens per 1,000 real tonnes.

## Claim status summary

| Claim | Status |
|---|---|
| >21.6m Verra credits on chain since Oct 2021; 84.8% pre-2013; 28% zombie; BCT $5–8 → $3–4 (Apr 2022) | reported [1] |
| Verra bans tokenising retired credits (25 May 2022); Toucan pauses bridging; immobilisation not adopted | reported [2][21][22] |
| Toucan "drag to bottom"; CHAR allow-list pool; dynamic fees | reported [3] |
| BCT ~$0.0008, ~$13k on-chain market cap (late 2026) | reported [4] |
| West et al.: REDD+ projects in 6 countries (27 in preprint); 5.4m of 89m credits (6%) additional | reported [5][6] |
| ICVCM: 236m renewable credits (32%) denied CCP label (Aug 2024); revised VMR0017 approved May 2026 | reported [7][24] |
| tea spam: ~15,000 (Apr 2024), 281,512 overnight (Jul 2024), >150,000 (Nov 2025), >1% of npm; mainnet 4 Jun 2026 | reported [8][9][10][25] |
| VitaDAO $4.7m cumulative over 31 projects; $4.1m round with Pfizer Ventures (Jan 2023); Molecule $13m seed | reported [11][18][19] |
| NIH FY2025 program level $47.035bn | reported [12] |
| Protocol Guild members 190 → 172 (Q4 2026), inflows down | reported [13] |
| Sovereign Tech Fund budgets €13m (2022), ~€22m (2023), up to €16m (2024); Toucan open-source (May 2025) | reported [20][23] |
| Three-question test; cases that worked had quality checked before recording | interpretation (Table 1) |
| Pool with floor eligibility and redeemer's choice converges to the floor (token priced at redemption value) | derived (Prop. 1); simulation destination fixed by construction, speed stylised |
| Spam pays iff R/(H·w_h) > c/w_s; free-entry share → 1 as c → 0 | derived (Prop. 2) |
| A faithful record does not change a claim's probability of truth | definitional (Prop. 3) |
| Stake deterring spam at $100/package: $1,000 at q = 0.1, $2,000 at q = 0.05 | computed |
| At 6% additionality, ~16,700 tokens per 1,000 real tonnes | computed |
| Chain made audit cheap (CarbonPlan within six months) | interpretation of [1][2] |

## References

[1] G. Badgley and D. Cullenward (2022). Zombies on the blockchain. CarbonPlan, 7 April 2022. https://carbonplan.org/research/toucan-crypto-offsets

[2] Verra (2022). Verra addresses crypto instruments and tokens. 25 May 2022. https://verra.org/verra-addresses-crypto-instruments-and-tokens/

[3] Toucan (2024). The world's first liquid market for biochar. 22 March 2024 (updated 9 May 2024). https://blog.toucan.earth/onchain-climate-action-char

[4] DefiLlama. Toucan Base Carbon Tonne (BCT). Accessed 9 December 2026. https://defillama.com/rwa/asset/bct

[5] T. A. P. West et al. (2023). Action needed to make carbon offsets from forest conservation work for climate change mitigation. *Science* 381(6660), 873–877. Preprint: https://arxiv.org/abs/2301.03354

[6] University of Cambridge (2023). Millions of carbon credits are generated by overestimating forest preservation. 31 August 2023. https://www.energy.cam.ac.uk/news/millions-carbon-credits-are-generated-overestimating-forest-preservation

[7] ICVCM (2024). Carbon credits from current renewable energy methodologies will not receive high-integrity CCP label. 6 August 2024. https://icvcm.org/carbon-credits-from-current-renewable-energy-methodologies-will-not-receive-high-integrity-ccp-label/

[8] C. Tran and C. Bacon (2025). Amazon Inspector detects over 150,000 malicious packages linked to token farming campaign. AWS Security Blog, 13 November 2025. https://aws.amazon.com/blogs/security/amazon-inspector-detects-over-150000-malicious-packages-linked-to-token-farming-campaign

[9] Sonatype (2024). Crypto enthusiasts flood npm with more than 281,000 bogus packages overnight. 19 August 2024. https://www.sonatype.com/blog/crypto-enthusiasts-flood-npm-with-281000-bogus-packages-overnight

[10] The Register (2025). CEO spills the Tea about massive token farming campaigns. 17 December 2025. https://www.theregister.com/2025/12/17/tea_ceo_fends_off_token_farmers/

[11] VitaDAO. Research. Accessed 9 December 2026. https://www.vitadao.com/research

[12] Congressional Research Service (2026). National Institutes of Health (NIH) funding: FY1996–FY2026 (R43341). 18 May 2026. https://www.everycrsreport.com/files/2026-05-18_R43341_3cc14d4f8e161830185f61cc3883386300b058ba.html

[13] BitcoinWorld (2026). Protocol Guild membership drops as funding shortfall looms. 24 November 2026. https://bitcoinworld.co.in/protocol-guild-membership-drop-funding-shortfall/

[14] Independent and Expensive: an exclusion principle for the projections of one substrate. First anthology (Derivation of Value), v0.3, 2026. `anthology-2/dov-papers/independent-and-expensive.md`

[15] E. Ostrom (1990). *Governing the Commons: The Evolution of Institutions for Collective Action.* Cambridge University Press.

[16] G. A. Akerlof (1970). The market for "lemons": quality uncertainty and the market mechanism. *Quarterly Journal of Economics* 84(3), 488–500.

[17] M. Strathern (1997). "Improving ratings": audit in the British university system. *European Review* 5(3), 305–321.

[18] The Block (2023). Pfizer Ventures backs decentralized science startup in $4.1 million round. 30 January 2023. https://www.theblock.co/post/206552/pfizer-ventures-backs-decentralized-science-startup-in-4-1-million-round

[19] The Block (2022). Decentralized science platform Molecule raises $13 million in seed funding. https://www.theblock.co/post/151539/decentralized-science-platform-molecule-raises-13-million-in-seed-funding

[20] Wikipedia. Sovereign Tech Agency (budgets 2022–2024; projects as of April 2025). https://en.wikipedia.org/wiki/Sovereign_Tech_Agency

[21] Verra (2023). Verra's approach to third-party crypto instruments and tokens (consultation summary, 17 January 2023). https://verra.org/documents/verras-approach-to-third-party-crypto-instruments-and-tokens

[22] Toucan (2022). Response to Verra's announcement. 25 May 2022. https://blog.toucan.earth/response-to-verras-announcement

[23] Toucan (2025). Toucan Protocol is going open source and introducing Cedar. 8 May 2025. https://blog.toucan.earth/toucan-protocol-is-going-open-source-and-introducing-cedar

[24] Verra (2026). Verra secures ICVCM approval for renewable energy and mine methane methodologies. 10 May 2026. https://verra.org/verra-secures-icvcm-approval-for-renewable-energy-and-mine-methane-methodologies/

[25] Cointelegraph (2026). Tea goes live June 4: tea launches mainnet (sponsored press release). https://cointelegraph.com/press-releases/tea-goes-live-june-4-tea-launches-mainnet-with-trading-on-aerodrome-mexc-gate-and-kucoin

*v0.2 (9 December 2026), after a fresh-reviewer cold read and reference audit: fees settle the pool price in a band above the floor (not "slow the fall"); simulation's destination labelled as fixed by its price rule; Proposition 1's assumption that the token trades at redemption value stated, with launch premium and post-ban collapse explained (Toucan's bridging pause); 6% additionality scoped to forest credits, ICVCM ruling used for BCT-type renewables; VitaDAO cumulative vs NIH annual; Sovereign Tech Fund budgets, not spending; Molecule $13m; unsourced npm cleanup, token-stealing and "took years" claims removed; Prop 2 free entry uses average reward; Toucan open-source (May 2025), tea mainnet (June 2026), ICVCM VMR0017 (May 2026) and Verra immobilisation status added; "laundering" defined; strongest-case objection strengthened.*
