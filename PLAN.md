# The Second Anthology: Plan

**A series of self-contained investigations into the web3 space, written from first principles and from a holistic standpoint**

Plan v1.2 · 18 December 2026 · scope agreed with S. Lavi: a full series of 40 papers, open to more. **All 40 papers are written (v0.2 drafts, 8–9 December 2026), with four companion papers and three reviews (14–15 December 2026). The series is published at [idl3o.github.io/second-anthology](https://idl3o.github.io/second-anthology/).** v1.2 brings the plan up to date with what was written: the companion papers (§4.1), the workflow as practised (§5.2), the folder layout and site (§5.3), status (§5.5) and the open questions (§6). v1.1 (8 December) added data access (§5.4) and the first status list, and adjusted four investigations that needed live chain data.

---

## 0. What this plan is

The first anthology took one rule, *derive the staked quantity, do not borrow it*, and attacked it from every angle while building internally. It is published as [derivation-of-value](https://github.com/idl3o/derivation-of-value); its closing synthesis, *The Loop and the Key*, is not yet published. The second anthology does something different: a broad series of papers, each of which a stranger can pick up, read alone, and trust, because every claim in it is either cited to outside literature, derived in the paper, or measured with a method the paper states.

This document sets out:

1. what the first anthology teaches, including what its internal building cost (§1),
2. the first principles the new series grounds in (§2),
3. the standard every paper must meet to stand alone (§3),
4. the papers, grouped in seven parts, with a scope for each, and the companion papers that followed (§4),
5. the order of writing and the workflow per paper (§5),
6. the questions for S. Lavi (§6).

---

## 1. Lessons from the first anthology

### 1.1 What worked, and carries over

- **A sharp question beats a broad theme.** "Is this quantity derived or borrowed?" produced real results: the trace-gap bound, the exclusion principle, the reduction of anchors to keys. Each new paper should open with one question that has a checkable answer.
- **Correction in place.** Errata files, struck text and dated versions made the corpus honest. `errata.md` and *Where We Stand* §4 ("What has been deflated") are models to keep.
- **"What is declined."** Ending each paper with the claims it does *not* make stopped overreach. Keep it in every paper.
- **Claim statuses.** The synthesis's labels (correction, identification, conjecture) let a reader see what weight a sentence bears. The new series extends them (§3.3).
- **Instruments and machine checks.** The strongest results were proofs (one Lean-checked) or measurements reproduced to the third decimal (*No Route Beats the Quote*). The weakest were reported numbers with no instrument (*The Census of Errors*, "standing as reported and not as reproduced").
- **The money track's citation habit.** The seven tensor-money papers cite outside work heavily (roughly 19 dated external references per paper, by a rough count of the files) and are the easiest papers in the corpus to read cold.

### 1.2 What internal building cost

- **The corpus cited itself, not the world.** By the same rough count, the Derivation of Value papers average about one dated external reference each, against about twenty references to other papers in the series. A reader cannot check a claim without reading its ancestors, and the ancestors lean on theirs.
- **Private vocabulary.** τ, ι, "anchors," "readings," "the cover," "residue," "the wall" are well defined inside the series and opaque outside it. Several are standard ideas under new names (the cover is the comparison graph, the obstruction is H¹ of a cochain, the safety/liveness split is Alpern and Schneider's).
- **Order dependence.** Papers were numbered "orders" and only made sense in sequence. *Where We Stand* had to exist because no single paper could be read alone.
- **One lens confirms itself.** Conjecture R ("a change of formalism relocates the difficulty") gathered eleven confirmations and no new kind of test. A single operator applied to everything finds itself everywhere.
- **Two tracks built the same object without noticing.** The value track and the money track both built a 1-cochain on a comparison complex and read its class oppositely. They noticed only in the master synthesis, because neither track was reading outside literature (HodgeRank, which both cite, was the bridge).
- **The corpus became its own subject.** Late open problems were about the corpus (compute the nerve *of the papers*; is the cover of papers good?).
- **The first anthology's own result explains this.** *A Consistent Fiction* found that a coherence mechanism is operationally closed, and that closing its "fiction space" costs outside contact which internal use does not buy. The anthology was such a mechanism. The second anthology buys outside contact on purpose: literature, data and opposing views in every paper.

### 1.3 What the new series changes, in one line each

| First anthology | Second anthology |
|---|---|
| one rule applied to everything | many questions, each from the subject itself |
| papers lean on earlier papers | every paper stands alone; no load-bearing internal citations |
| private notation | the field's standard notation, every term defined |
| results earned in sequence | papers written in any order |
| technical lens | four lenses: technical, economic, institutional, human and ecological |
| measurement sometimes not reproducible | every number cited or reproducible from the paper |

---

## 2. First principles

These are the ground every paper stands on. They are stated as questions, because a principle used as a rule becomes a lens that finds itself (§1.2). Each is anchored in outside literature, so no paper needs the first anthology to justify it.

**P1. A ledger is an agreement among parties who do not trust each other.** Everything else is the cost of keeping that agreement. *Question: who must agree, on what, and what does disagreement cost?* (Lamport, Shostak and Pease 1982; Fischer, Lynch and Paterson 1985; Nakamoto 2008; Garay, Kiayias and Leonardos 2015.)

**P2. Every guarantee is paid for by someone.** The payment may be computational hardness, staked capital, burned energy, legal recourse, reputation, or a trusted party. *Question: what secures this, who pays, and what happens when the payer stops?* This is the first anthology's operator, kept as one question among seven and checked against outside work (Budish 2018; Catalini and Gans 2016).

**P3. A finite record can witness a violation, never an absence.** A theft, a de-peg, a failed check show in the record. Security, solvency and "no attack exists" can only be proved or asserted. *Question: which claims here are observable, and which are declared?* (Alpern and Schneider 1985.)

**P4. Behaviour follows incentives at equilibrium, not designers' intentions.** *Question: who can deviate profitably, and what stops them?* (Myerson 1981; Roughgarden 2021; Chung and Shi 2023.)

**P5. Identity is cheap and uniqueness is expensive.** *Question: what does this assume about one person, one key, one vote?* (Douceur 2002.)

**P6. Information arrives in order, and order is power.** Whoever sees or sequences first can extract value. *Question: who sees what, when, and who decides the order?* (Daian et al. 2020.)

**P7. Every system sits inside law, energy, institutions and people.** *Question: who outside the protocol is affected, and what outside the protocol does the protocol depend on?* (Ostrom 1990; Lessig 1999; De Filippi and Wright 2018.)

**The holistic standpoint.** Each paper reads its subject through four lenses and gives each at least a section:

1. **Technical**: how it works and what it guarantees.
2. **Economic**: who pays, who gains, and what equilibria follow.
3. **Institutional**: law, regulation, governance, power.
4. **Human and ecological**: who is served or harmed, energy and material footprint, culture.

A paper may find one lens dominant. It must say so after looking, not before.

---

## 3. The standard for a self-contained paper

### 3.1 Standing alone

- A reader who has read nothing else in either anthology can follow every step.
- No claim depends on another paper of either anthology. The first anthology is named wherever it is natural to: where it reached the same question, a related result, or a finding the paper tests. Each such mention says in a sentence what the earlier work found, so the reader does not need to open it, and the argument must stand if the mention is removed. Papers in this series may point to each other in the same way.
- Every symbol and term is defined in the paper. Use the field's standard notation. Repeating a definition another paper also gives is expected, not a fault.
- A short "Background" section brings a newcomer to the level the investigation needs.

### 3.2 Contact with the world

- **A literature review** of the question's state of the art, with at least 15 references, most of them primary: peer-reviewed papers, protocol specifications, statutes and regulatory texts, official data sets. Secondary press only for events, and dated.
- **Every reference verified**: it exists, says what the paper says it says, and has a link or DOI.
- **"As of" dates** on every fast-moving fact (prices, TVL, regulation, upgrade status).
- **The strongest case against**: a section that states the best opposing view in its proponents' terms and answers it or concedes it.

### 3.3 Claim statuses

Each substantive claim carries one of five statuses, shown in the text or in a closing table:

- **Established**: cited to outside work.
- **Derived**: proved or argued in this paper.
- **Measured**: computed here from stated data by a stated method, reproducible from the paper (script or exact procedure in an appendix).
- **Conjectured**: would follow if a stated hypothesis held.
- **Judgement**: the author's assessment, labelled as such.

### 3.4 Shape

1. Title, one-paragraph abstract, plain-language summary (under 150 words).
2. The question.
3. Background.
4. State of the art (literature review).
5. Investigation: the paper's own work. This may be original (a model, a proof, a data analysis, a case study, a comparison) or a synthesis of the literature that organises it in a way no single source does. A synthesis paper says which it is in its abstract.
6. The four lenses.
7. Synthesis: what the paper concludes and how confident it is.
8. The strongest case against.
9. What would change the conclusion: the tests or events that would overturn it.
10. What is declined.
11. References.

Length: 6,000 to 12,000 words. Each paper has a version number and a change log, and is corrected in place.

### 3.5 Checks before a paper is final

- **Cold read**: a reviewer with no other context reads the paper alone and lists every point where they had to guess. Each is fixed.
- **Reference audit**: each citation checked against the source.
- **Number audit**: each figure traced to a citation or a reproducible computation.
- **Opposing read**: a reviewer argues against the conclusion; the paper answers in §8.

---

## 4. Proposed papers

Forty papers in seven parts, and the list stays open: S. Lavi asked for the scope to be as wide as possible, so new topics can be added as the series goes. Titles are working titles. Each line gives the question, the scope and the investigation the paper would carry out. Starred papers (★) are where a first-anthology finding gets tested against outside work; the paper must re-derive or re-cite it from scratch and must not lean on the first anthology.

### Part I. Foundations: what a ledger is

1. **What a Blockchain Is For.** When does a shared append-only record among strangers beat a database, a court or a trusted clerk? From double-entry bookkeeping and Haber–Stornetta timestamping to Nakamoto. *Investigation:* apply the published decision frameworks (Wüst and Gervais 2018 and successors) to ten deployed systems and score where a blockchain was necessary.
2. **Agreement and Its Price.** Consensus families (proof of work, BFT, proof of stake, DAG) compared on safety, liveness, finality, and cost. FLP, CAP and the "trilemma" examined as claims. *Investigation:* a comparison table built from the specifications, with the cost of one more unit of security for each.
3. **Who Pays for Security** ★. Every guarantee is bought: hardness, stake, energy, law. Budish's economic limit, the shrinking Bitcoin subsidy, slashing as a bond. *Investigation:* a security-budget accounting across major chains, with attack cost against value secured.
4. **One Person, One Key?** Sybil resistance and proof of personhood: Douceur, social graphs, biometrics (World), passports and attestations (Gitcoin Passport, zk-passport). *Investigation:* a taxonomy of what each scheme assumes about uniqueness, and what each leaks.

### Part II. Money and value

5. **What Money Is, for Builders.** Commodity, credit, state and network theories of money (Menger, Innes, Knapp, Kiyotaki–Wright, Graeber). Which theory each crypto design silently assumes. *Investigation:* place twelve tokens in the theories by what their designs depend on.
6. **Stablecoins After the Rules.** Reserve design, redemption, run dynamics, and the 2024–2026 regulation (MiCA; the US GENIUS Act of July 2025). *Investigation:* a Diamond–Dybvig style run model applied to the major de-pegs (Terra, USDC in March 2023), with redemption gates as the key variable.
7. **The Unit of Account and Its Failure** ★. When is a set of exchange rates consistent with one price level? Triangular and cyclic arbitrage, Hodge decomposition of rates (Jiang, Lim, Yao and Ye 2011), AMMs as pricing machines (Angeris and Chitra 2020), loss-versus-rebalancing (Milionis et al. 2022). *Investigation:* compute the cyclic inconsistency of a real DEX rate graph at one block.
8. **Monetary Policy by Code.** Fixed supply, issuance schedules, the EIP-1559 burn, staking yield, and what happens to security when issuance ends. *Investigation:* model fee revenue against security need under stated scenarios.
9. **Public Money on Public Ledgers.** CBDCs, tokenised deposits and stablecoins compared on privacy, disintermediation and control (Brunnermeier, James and Landau 2019; BIS work). *Investigation:* a design-space map of live pilots.

### Part III. Markets and mechanisms

10. **The Order of Things.** MEV: what it is, how much, who gets it. Proposer–builder separation, enshrined PBS, encrypted mempools, fair-ordering protocols (Daian et al. 2020). *Investigation:* MEV share by builder from published datasets and studies over a stated window, with a script others can rerun on live data (see §5.4).
11. **Pricing Blockspace.** Transaction fee mechanism design: first price, EIP-1559, multidimensional and blob fees (Roughgarden 2021; Chung and Shi 2023). *Investigation:* the blob market since PeerDAS, compared with predictions.
12. **Contagion in Composable Finance.** Lending, liquidations, oracle dependence and systemic risk; case studies from 2020 to 2026. *Investigation:* a dependency graph of major DeFi protocols and the paths a failure travels.
13. **The Problem of Outside Truth** ★. Oracles: how a ledger learns about the world, and why attestation is the hard wall. Push oracles, optimistic oracles, committees, TEEs. *Investigation:* a catalogue of oracle failures, sorted by which assumption broke.
14. **Markets That Predict.** Prediction markets: information aggregation (Wolfers and Zitzewitz 2004), market scoring rules (Hanson 2003), and their regulated growth. *Investigation:* calibration of on-chain markets against outcomes, from published resolution datasets and studies (see §5.4).

### Part IV. Scale, security and durability

15. **Rollups and the Data Question.** Optimistic and validity rollups, fraud proofs, data availability sampling (Al-Bassam, Sonnino and Buterin 2018), PeerDAS, sequencer centralisation. *Investigation:* trust assumptions of the top rollups, scored on published criteria.
16. **Proofs Without Disclosure.** Zero-knowledge proofs in practice: SNARKs, STARKs, zkVMs, trusted setups, proving cost. *Investigation:* cost trends of proving over time, from published benchmarks.
17. **Borrowed Security.** Restaking and shared security: slashing, correlated failures, cascades (Durvasula and Roughgarden 2024). *Investigation:* stress a stated restaking graph for cascading loss.
18. **Crossing Between Chains.** Bridges and interoperability: trust models, light clients, and the largest bridge hacks. *Investigation:* sort bridge losses by trust model.
19. **The Quantum Migration** ★. Shor and Grover against today's signatures; NIST's post-quantum standards (FIPS 203–205, 2024); Bitcoin's BIP-360 and the freeze-or-steal question for exposed coins; Ethereum's plans. *Investigation:* count exposed value by script type and the migration cost per byte.
20. **When Code Is the Contract.** Smart contract failures, audits, formal verification, bug bounties as markets. *Investigation:* a taxonomy of exploited bugs and which method would have caught each.

### Part V. Governance, institutions and people

21. **Ruling a Protocol.** DAOs and on-chain governance: token voting, delegation, quadratic voting, plutocracy, and Ostrom's design principles for commons. *Investigation:* voting concentration in major DAOs, from published governance studies and datasets, with a rerunnable script (see §5.4).
22. **Code, Law and Jurisdiction.** "Code is law" against law: the Tornado Cash cases, MiCA, US agency shifts since 2025, legal wrappers for DAOs. *Investigation:* map where liability lands for developers, validators and users.
23. **Funding What Nobody Owns.** Public goods: quadratic funding (Buterin, Hitzig and Weyl 2019), retroactive funding, Gitcoin and Optimism rounds, collusion. *Investigation:* outcome data from funded rounds.
24. **Privacy on a Public Ledger.** Chain analysis, mixers, privacy pools (Buterin et al. 2023), the travel rule. *Investigation:* what a public address reveals, demonstrated on synthetic data.
25. **The Physical Footprint** ★. Energy and material: Bitcoin's electricity (Cambridge index), the Ethereum merge, grid flexibility claims, hardware waste, and the thermodynamic floor. *Investigation:* energy per unit of security, not per transaction, across chains.
26. **Tokens for Things.** Real-world assets: tokenised treasuries and funds, settlement speed, and the gap between legal title and a token. *Investigation:* the legal path from token to claim in three jurisdictions.
27. **Physical Networks on Ledgers** ★. DePIN (Helium, Filecoin, Render): proving physical work to a ledger, and the oracle problem in hardware. *Investigation:* token incentives against measured service delivered.
28. **Machines That Pay.** AI agents with wallets, machine-to-machine payments (for example HTTP 402 schemes), agent identity and liability. *Investigation:* a threat model for an autonomous agent holding funds.
29. **Who Crypto Serves.** Remittances, inflation hedging, unbanked access, and harm: scams and fraud. *Investigation:* adoption and loss data by country, read together.

### Part VI. The wider field

30. **The Ledger Before the Blockchain.** A history of shared records: clay tallies, double-entry bookkeeping, land registries, notaries, clearing houses. What each trusted, and what blockchains inherit or discard. *Synthesis:* economic and accounting history.
31. **What Trust Is.** Philosophy and sociology of trust (Luhmann, Hardin, Baier, Giddens, Ostrom) set against "trustless" systems. *Synthesis:* where "trustless" is accurate and where it moves trust elsewhere.
32. **Owning the Digital.** NFTs, digital scarcity, provenance and art: what a token confers in law and in practice, and the 2021–2026 market record. *Investigation:* sales and royalty data against the claims made.
33. **Social Networks Without Owners.** Decentralised social protocols (Nostr, the AT Protocol, Farcaster, ActivityPub): identity, moderation, portability. *Investigation:* compare their trust and moderation models.
34. **Credentials You Carry.** Self-sovereign identity, verifiable credentials and the EU digital identity wallet, with zero-knowledge selective disclosure. *Synthesis:* standards, deployments and the privacy trade.
35. **Play, Ownership and Virtual Economies.** Game economies before and after tokens (EVE Online, Axie Infinity and its collapse), inflation and sinks. *Investigation:* the token economy of one game against its design document.
36. **Paying Creators by the Minute.** Streaming payments, micropayments and creator economies: why micropayments failed (Szabo, Odlyzko), and what changes with cheap settlement. *Investigation:* fee floors at which per-second payment works.
37. **Science and Commons on Chain.** Decentralised science, open-source funding, and climate and carbon markets (ReFi, tokenised carbon credits and their audit record). *Synthesis:* where on-chain provenance helped and where it laundered.
38. **Keeping Records for a Century.** Long-term preservation: what survives fifty to a hundred years (Arweave's endowment model, Filecoin, archives, time capsules) and what a chain's death means for its record. *Investigation:* the economics of a prepaid permanent-storage endowment.
39. **The Ideas Behind Web3.** Cypherpunks, crypto-anarchy, cooperative economics, techno-libertarian and commons traditions, and their critics. *Synthesis:* which ideas the systems carried out and which they dropped.

### Part VII. Synthesis

40. **The Series Read Together.** Written last. The only paper allowed to cite the series, and still written so that every claim it makes is restated with its evidence. It names what the series found across papers, and where papers disagree.

### 4.1 Companion papers and reviews

After the forty were written, S. Lavi picked three research lines to follow further (15 December 2026): whether a mechanism's guarantee can approach its goal as spending grows (Goodhart pressure), what identity checks verify against Sybil attacks, and how complex bots are, judged by what the measures measure. Each became a companion paper held to the same standard as the series, and a fourth reads them together. They are labelled rather than numbered, and sit beside Part III.

- **G1. Measures That Hold.** Goodhart's law, verification, and what a mechanism can still guarantee when its measure becomes a target; in what precise sense the guarantee can improve as the designer spends more. A candidate for paper 41. Supersedes the review *Goodhart-Asymptotic, Reviewed*.
- **S1. What a Personhood Check Verifies.** Companion to paper 4. Separates binding, uniqueness and humanity, and finds where each can grow without bound, where it is capped, and where it becomes a contest of detection.
- **G2. What a Bot Is For.** Groups bot-complexity measures into five families (description, behaviour, sensing, capability, distinguishability from people), scores synthetic bots of known construction with all five, and finds that a bot's usefulness tracks what it measures.
- **C1. The Gain That Shows.** Synthesis of G1, S1 and G2: the properties that appear only in combination and the design rules they give. Only a secret gives a true asymptote; observation drives a bot's excess to the honest top quantile, not to zero; per-identity defences bound how much, identity price and coordination detection bound how many.

Three reviews sit with them: *Goodhart-Asymptotic, Reviewed* (the principle checked, superseded by G1), *One Person, One Key?, Reviewed* (paper 4 checked against G1), and the cold-read report on C1.

---

## 5. Order and workflow

### 5.1 Writing order

Papers can be written in any order. A suggested order that front-loads the papers other readers will want first:

- **Wave 1 (foundations):** 1, 2, 3, 5. They set the vocabulary every later paper will define for itself.
- **Wave 2 (the starred papers):** 7, 13, 19, 25, 27. These test first-anthology findings against the world, which is the most direct way to learn from it.
- **Wave 3 (markets and scale):** 6, 10, 11, 12, 15, 17.
- **Wave 4 (institutions and people):** 21, 22, 23, 24, 29.
- **Wave 5 (the rest, including Part VI, then 40).**

### 5.2 Per-paper workflow

1. **Brief**: the question, the four lenses, and the planned investigation, half a page.
2. **Research**: literature search, with current status checked on the web as of the writing date.
3. **Investigation**: the model, proof, data or case study, with scripts kept beside the paper.
4. **Draft** to the shape in §3.4.
5. **Checks** from §3.5: cold read, reference audit, number audit, opposing read.
6. **Publish** in `second-anthology/papers/`, with any scripts in `second-anthology/code/<paper>/`, and an entry in `errata.md` for every change the checks forced.

In practice (all 40 papers and the companions): each draft was released as v0.2 after a cold read and reference audit by a fresh reviewer who had not seen the paper written, and every one of those checks corrected something. A paper becomes v1.0 after S. Lavi's review.

### 5.3 Folder layout

```
second-anthology/
  PLAN.md            this document
  papers/            one file per paper
  reviews/           companion papers G1, S1, G2, C1, and the reviews
  code/              one folder per paper that computes anything
  errata.md          corrections across the series, dated
```

The published copy is the repository [idl3o/second-anthology](https://github.com/idl3o/second-anthology), served as a website at [idl3o.github.io/second-anthology](https://idl3o.github.io/second-anthology/). There the companions sit in `companions/`, and the scripts that only edited paper text are left out of `code/`. The site is rebuilt from the Markdown with `build.py`.

### 5.4 Data access

The environment these papers are written in cannot reach blockchain nodes or market-data services: public RPC endpoints and price APIs are blocked. Papers 1–13 showed the workable pattern. An investigation that needs live chain data is done from published datasets, studies and project disclosures, plus a simulation or model where one helps, and ships a script that anyone with node access can run to repeat it on live data (as paper 7 does). The paper says so in its *What is declined* section. Investigations affected: 7 (done this way), 10, 11, 14, 21, 23, 27, 32.

### 5.5 Status

- **Done (v0.2, cold-read and audited):** 1, 2, 3, 5 (wave 1); 7, 13, 19, 25, 27 (wave 2).
- **Wave 3 (complete):** 6, 10, 11, 12, 15, 17 done.
- **Wave 4 (complete):** 21, 22, 23, 24, 29 done.
- **Wave 5 (complete):** 4, 8, 9, 14, 16, 18, 20, 26, 28, 30–39 and 40 done (9 Dec 2026). All 40 papers at v0.2.
- **Series audit (paper 40):** 532 claim rows across the series, about half established from outside sources, a quarter derived in the papers and an eighth measured. All 39 earlier papers had errata.
- **Companions (§4.1):** G1 and G2 at v0.2, S1 at v0.4, C1 at v0.2, each cold-read and reference-audited (14–15 Dec 2026). C1 depends on G2 v0.2, which has had no independent cold read yet, and on S1's Proposition 7, added after S1's cold read.
- **Published** 17 Dec 2026 at [idl3o.github.io/second-anthology](https://idl3o.github.io/second-anthology/).
- **Next:** S. Lavi's review of the series, then v1.0.
- Lessons so far, applied to every paper: re-check the live status of any protocol cited; count incident losses net of returns and label each amount's measure; when two sources disagree, check whether they measure the same thing under the same conventions before reconciling; never mix dates in a ratio without saying so; renumber references only after all review edits.

---

## 6. Questions for S. Lavi

1. ~~**Scope.** Thirty papers, or a tighter first volume of about twelve?~~ Decided 8 December 2026: the full series, since widened to 40 (§4).
2. ~~**The first anthology's place.**~~ Decided 8 December 2026: name it wherever it is natural, never as load-bearing support (§3.1).
3. ~~**Investigation depth.**~~ Decided 8 December 2026: widen the scope as far as possible. Papers may be original investigations or syntheses of the literature (§3.4), and Part VI widens the topics.
4. **Topics.** Anything to add or drop. Several older misc-paper subjects became papers (streaming payments as 36, the time capsule as 38, games as 35). G1 is a candidate for paper 41; the list stays open.
5. **Review.** Which papers to review first for v1.0, and whether the companions join the numbered series.

---

## References used in this plan

Al-Bassam, Sonnino and Buterin (2018), *Fraud and Data Availability Proofs*. Alpern and Schneider (1985), *Defining Liveness*. Angeris and Chitra (2020), *Improved Price Oracles: Constant Function Market Makers*. Brunnermeier, James and Landau (2019), *The Digitalization of Money*. Budish (2018), *The Economic Limits of Bitcoin and the Blockchain*. Buterin, Hitzig and Weyl (2019), *A Flexible Design for Funding Public Goods*. Buterin, Illum, Nadler, Schär and Soleimani (2023), *Blockchain Privacy and Regulatory Compliance: Towards a Practical Equilibrium*. Catalini and Gans (2016), *Some Simple Economics of the Blockchain*. Chung and Shi (2023), *Foundations of Transaction Fee Mechanism Design*. Daian et al. (2020), *Flash Boys 2.0*. De Filippi and Wright (2018), *Blockchain and the Law*. Douceur (2002), *The Sybil Attack*. Durvasula and Roughgarden (2024), *Robust Restaking Networks*. Fischer, Lynch and Paterson (1985), *Impossibility of Distributed Consensus with One Faulty Process*. Garay, Kiayias and Leonardos (2015), *The Bitcoin Backbone Protocol*. Hanson (2003), *Combinatorial Information Market Design*. Jiang, Lim, Yao and Ye (2011), *Statistical Ranking and Combinatorial Hodge Theory*. Lamport, Shostak and Pease (1982), *The Byzantine Generals Problem*. Lessig (1999), *Code and Other Laws of Cyberspace*. Milionis, Moallemi, Roughgarden and Zhang (2022), *Automated Market Making and Loss-Versus-Rebalancing*. Myerson (1981), *Optimal Auction Design*. Nakamoto (2008), *Bitcoin: A Peer-to-Peer Electronic Cash System*. Ostrom (1990), *Governing the Commons*. Roughgarden (2021), *Transaction Fee Mechanism Design*. Wolfers and Zitzewitz (2004), *Prediction Markets*. Wüst and Gervais (2018), *Do You Need a Blockchain?*

Current-status checks made for this plan (8 December 2026): Bitcoin post-quantum proposals BIP-360 and BIP-361 ([Cointelegraph](https://cointelegraph.com/features/bitcoin-s-quantum-upgrade-path-what-bip-360-changes-and-what-it-does-not), [The Block](https://www.theblock.co/news/ecosystems/2026-04-15-bitcoin-researchers-propose-phased-sunset-of-legacy-signatures-to-address-quantum-risks-397556)); Ethereum's Fusaka (PeerDAS) live since December 2025 and Glamsterdam (ePBS) next ([The Block](https://www.theblock.co/news/ecosystems/2025-12-03-fusaka-rollout-ethereum-twice-year-hard-fork-schedule-381285), [ethereum.org](https://blog.ethereum.org/2026/01/20/checkpoint-8)). Each paper re-checks the status of its own subject when it is written.
