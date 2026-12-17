---
title: "Rollups and the Data Question"
subtitle: "What a rollup's user must trust, scored for the six largest rollups from their published risk assessments: data availability is now well secured, and the rule-changers are the weakest link"
series: "The Second Anthology"
part: "III. Scale and structure"
number: 15
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (trust decomposition and exit-window condition applied to published risk data for the six largest rollups), with a literature synthesis on fraud proofs, validity proofs and data availability sampling"
---

# Rollups and the Data Question

*What a rollup's user must trust, scored for the six largest rollups from their published risk assessments: data availability is now well secured, and the rule-changers are the weakest link*

The Second Anthology · Paper 15 · v0.2 draft · 8 December 2026

---

## Abstract

A rollup is a blockchain that executes transactions elsewhere and posts its data and results to a base chain, so that its users can, in principle, rely on the base chain's security rather than the rollup operator's honesty. Whether they can in practice depends on four things: that the data needed to reconstruct the rollup's state is available, that invalid results can be rejected by a proof, that users can get their transactions in and their funds out if the operator refuses, and that whoever can change the rollup's code cannot do so faster than users can leave. This paper decomposes the trust a rollup user must place into those four parts, and scores the six largest rollups on Ethereum (Base, Arbitrum One, OP Mainnet, Mantle, Starknet and Linea, together $22.5 billion of value secured) from the risk assessments published by ETHBEAT, formerly L2BEAT, as of 8 December 2026. Four results follow. First, a user's protection is the minimum over the four parts, and for every one of the six the binding part is the upgrade path: each can be changed instantly by a council or multisig, with 5 to 11 required signers (Proposition 1). About 91 per cent of the value in rollups sits in "Stage 1" rollups, where a security council holding at least 75 per cent of signatures is the only party able to override the proof system; rollups at "Stage 2", where it cannot, held about $88,000 in total. Second, a delay on upgrades protects users only if it exceeds the time to force a transaction in, plus the time to finalise a withdrawal, plus the time to react; among the six, only Arbitrum's regular upgrade path meets this condition, delaying upgrades by 17 days and 8 hours and leaving about ten days to react in the worst case (Proposition 2). Third, data availability, once the open problem of rollups, is now well secured: all six post data to Ethereum, where erasure coding and sampling make withholding detectable with a confidence that grows exponentially in the number of samples, and Mantle moved its data from an external committee to Ethereum in April 2026 (Proposition 3). Fourth, about 42 per cent of the value on the six rollups depends on further trust in the issuers of tokens bridged or minted outside the rollup's own bridge (Proposition 4). The data question that gave rollups their name has largely been answered; the governance question has not, and in February 2026 Ethereum's co-founder argued, in The Block's summary, that rollups had decentralized "far slower" than expected.

## Plain-language summary

A rollup is a separate network that bundles up many transactions and posts a record of them to Ethereum. The idea is that people using the rollup should be as safe as if they were using Ethereum itself, even though a single company usually runs the rollup day to day. For that to be true, four things must hold. The record must be complete enough that anyone could rebuild the rollup's balances from it. There must be a way to prove, on Ethereum, that the rollup's operator posted a wrong result. Users must be able to get their transactions in, and their money out, even if the operator shuts them out. And whoever can change the rollup's software must not be able to do so faster than users can leave. This paper checks those four things for the six largest rollups, using a public rating site's published assessments. The first three have improved a great deal. In particular, the record is now posted to Ethereum in a way that ordinary computers can check by spot-sampling small pieces, and that check is extremely hard to fool, though Ethereum keeps the record for only about 18 days, so rebuilding balances later depends on someone keeping an archive. The fourth is the weak point. For every one of the six rollups, a small committee (between 5 and 11 people need to agree) can change the software immediately in an emergency. In practice, then, most of the money on rollups is as safe as those committees are trustworthy. Only one of the six gives users enough notice of an ordinary software change to leave first: on Arbitrum, about ten days to react even in the worst case.

## 1. The question

What must a rollup's user trust, and how much of that trust has been removed in practice?

Paper 2 of this series asked what it costs to make many computers agree on one history; paper 11, how room in Ethereum's blocks is priced, including the "blobs" that rollups buy to post their data. This paper asks what rollups buy with that data. The rollup has been Ethereum's chosen way to scale since about 2020: rather than every node executing every transaction, rollups execute them elsewhere and post enough to Ethereum for anyone to check. The promise is that a rollup inherits Ethereum's security. The question is how much of that promise has been kept, six years on, for the rollups that hold most of the value.

The question has become pointed. On 3 February 2026 The Block reported Vitalik Buterin as noting that rollups had decentralized "far slower" than anticipated while Ethereum's base layer had scaled; Buterin wrote that rollups "are not able or willing to satisfy the properties that a true 'branded shard' would require", and that the vision of rollups as Ethereum's shards "no longer makes sense" [3]. In November 2026 L2BEAT, the site that rates rollups' security, renamed itself ETHBEAT and widened its scope beyond rollups [4].

## 2. Background

### 2.1 What a rollup is

A rollup has an *operator*, usually one company, that runs a *sequencer* to order users' transactions, executes them, and periodically posts two things to Ethereum: the transaction data (or the resulting changes in state), and a *state root*, a short commitment to the rollup's balances after those transactions. A bridge contract on Ethereum holds the funds users have deposited and releases them on withdrawal according to the latest accepted state root.

Two families differ in how a wrong state root is caught. In an *optimistic* rollup, roots are accepted after a *challenge period*, typically about a week, unless someone proves on Ethereum that a root is wrong (a *fraud proof*, in the interactive form developed for Arbitrum by Kalodner and co-authors [14]); this requires that someone has the data to check, and is willing and allowed to challenge. In a *validity* (or "ZK") rollup, each root comes with a cryptographic proof that it follows from the posted data; Ethereum verifies the proof, and no challenge period is needed.

### 2.2 Why data is the root question

Every protection a rollup offers depends on data. A fraud proof needs the transactions to recompute the disputed result; a user who wants to withdraw without the operator's help needs the state to prove their balance; and anyone who wants to take over from a failed operator needs the full history. If the operator publishes a state root but withholds the data behind it, none of these is possible. This is the *data availability problem*. Al-Bassam, Sonnino and Buterin proposed in 2018 to solve it with erasure coding and sampling: extend the data with redundancy so that any large enough fraction reconstructs the whole, then let light clients download a few random pieces; a withholder must hide a large fraction to prevent reconstruction, and random samples will almost certainly hit it [1]. Ethereum adopted a version of this on 3 December 2025 as PeerDAS (EIP-7594) [17]: blob data is extended by a factor of two in one dimension, any 50 per cent of it suffices to reconstruct the rest, and each node downloads about one-eighth of the data by custody and sampling of columns [5].

### 2.3 The Stages framework

L2BEAT introduced "Stages" in 2023 to rate how far a rollup has removed its "training wheels", the human overrides that let operators fix bugs. The current requirements, as published by ETHBEAT [6]:

- *Stage 0*: data and state roots are posted to Ethereum, software exists to reconstruct the state, and a proof system exists, with at least five outside actors able to submit fraud proofs for optimistic rollups.
- *Stage 1*: the only way, other than bugs, to block withdrawals indefinitely or push an invalid one is to compromise at least 75 per cent of a security council; upgrades from outside the council must give users at least seven days to exit.
- *Stage 2*: the proof system is permissionless; users have at least 30 days to exit unwanted upgrades; the security council may act only on bugs that can be adjudicated on-chain.

### 2.4 Terms used below

- *Exit window W*: the time between an upgrade being announced on-chain and taking effect.
- *Forced-inclusion delay F*: the longest a user must wait to force a transaction into the rollup through Ethereum if the sequencer refuses it.
- *Withdrawal finality D*: the time from a withdrawal's inclusion to funds being releasable on Ethereum (the challenge period for optimistic rollups).
- *Value secured (TVS)*: ETHBEAT's measure of the value of assets on a rollup.

## 3. State of the art

### 3.1 Proof systems

Optimistic rollups launched first and long ran without working fraud proofs. That has changed. OP Mainnet's fault proofs are permissionless: anyone can propose a root with a 0.08 ETH bond, and anyone can challenge or defend, with stakes rising at each step of the bisection [9]. Arbitrum One uses BoLD, an interactive challenge protocol designed to resist delay attacks at modest staking cost [2], in which disputes are resolved by bisection over three levels, with a challenge period of 6 days and 8 hours [8]. Base requires each proposed root to carry either an attestation from a trusted execution environment (AWS Nitro) or a zero-knowledge proof (SP1); challenges are made with an SP1 proof, and Coinbase's coordinator multisig controls the allowlist of trusted-hardware provers [7]. Among validity rollups, Starknet verifies a STARK proof for every state update [10]; Linea uses a PLONK proof, which requires a trusted setup [12]; Mantle uses OP Succinct proofs with permissioned proposers, and a three-of-seven multisig can switch it to an optimistic mode with no proofs [11].

### 3.2 Data availability

Data availability sampling is now live on Ethereum through PeerDAS [5]. Paper 11 found that rollups use well under half the blob space Ethereum now supplies, and that blob prices sit at a reserve floor. External data-availability layers, which charge less than Ethereum did in 2024, attracted rollups that wanted cheap data at the cost of a further trust assumption. With Ethereum's data now cheap, the pull has reversed in at least one prominent case: Mantle removed its EigenDA code path in an upgrade on 16 April 2026 and now posts data only to Ethereum [11].

### 3.3 Sequencers

Most rollups still use one sequencer run by one operator [16]; Starknet runs five permissioned sequencers, all operated by StarkWare [10]. A sequencer can censor and can stop; it cannot steal if proofs and exits work. Base's sequencer stopped for 33 minutes on 5 August 2025, when a hand-off to a backup sequencer failed; deposits, withdrawals and block production halted [15]. Shared-sequencer projects have had limited adoption, and one, Astria, shut down in 2025 [16]. Forced inclusion through Ethereum bounds censorship: 12 hours on Base, OP Mainnet and Mantle, one day on Arbitrum, and no user-callable mechanism on Starknet or Linea [7]–[12].

### 3.4 Where the value is

ETHBEAT's rollup table on 8 December 2026 lists Base ($12.28 billion), Arbitrum One ($7.50 billion) and OP Mainnet ($1.25 billion) as the largest, followed by Mantle, Lighter, Ink, Starknet, Linea, ZKsync Era and Morph [13]. Summed over the 22 rollups listed, about $22.2 billion was in Stage 1 rollups, $2.2 billion in Stage 0, and about $88,000 in Stage 2 (Aztec, Cartesi and Facet) [13].

### 3.5 The gap

The Stages framework ranks rollups by a ladder of requirements. What it does not do, by design, is say which part of a rollup's trust is binding for its users today, or test whether a given exit window is long enough to use. The next section does both for the six largest rollups.

## 4. Investigation

The script `code/15-rollups/trust.py` encodes, for the six largest rollups by value secured (excluding Lighter, an application-specific chain, and Ink, an OP Stack chain similar to OP Mainnet), the figures from their ETHBEAT pages retrieved on 8 December 2026 [7]–[12], and computes the quantities below. Values are the summary table's 7-day TVS [13]; the live project pages differ slightly (Base $12.23 billion, Arbitrum One $7.52 billion). Output is in `output.txt`.

### 4.1 Decomposing trust

**Proposition 1 (the minimum rule).** A rollup user's funds are safe against theft only if all four of the following hold: the data behind each accepted state root is available; an invalid root can be rejected; the user can enter a withdrawal and finalise it without the operator's cooperation; and nobody can change the rollup's contracts faster than the user can complete that withdrawal. The user's protection is therefore the minimum over these four, and Ethereum's own security caps it from above.

*Argument.* Each condition is necessary: without data, no proof or exit can be constructed; without a proof system, the operator can post any root; without forced inclusion and open withdrawal, the operator can trap funds; and without a sufficient exit window, whoever can upgrade the bridge can replace any of the other three. Together, with Ethereum honest, they are sufficient for the user to leave with their funds [derived].

Scored against this rule (output §§2–4):

| Rollup | Value ($bn) | Stage | Proof | Data | Forced inclusion | Proposer | Instant upgrade by |
|---|---|---|---|---|---|---|---|
| Base | 12.28 | 1 | fraud (ZK challenges; TEE or ZK proposals) | Ethereum | 12 h | open | 8 of 11 council plus 3 of 6 Coinbase signers |
| Arbitrum One | 7.50 | 1 | fraud (BoLD) | Ethereum | 24 h | open | 9 of 12 council |
| OP Mainnet | 1.25 | 1 | fraud (permissionless) | Ethereum | 12 h | open | 10 of 13 council |
| Mantle | 0.88 | 0 | validity | Ethereum | 12 h | whitelisted | 6 of 14 multisig |
| Starknet | 0.36 | 1 | validity | Ethereum | none | whitelisted | 9 of 12 council |
| Linea | 0.22 | 0 | validity | Ethereum | none | whitelisted | 5 of 9 council |

Data is satisfied for all six. The proof condition is satisfied for all six (though Mantle's can be switched off by a three-of-seven multisig [11]), with permissioned proposers on the three validity rollups, which means withdrawals freeze if the proposer stops [11][12][10]. Forced inclusion is missing on two. And every one of the six can be upgraded with no delay by a council or multisig through an emergency path [7]–[12]. The binding term, for every one, is the upgrade path [derived from published data].

What this means in practice is concrete. Of the $22.5 billion on the six, $21.4 billion sits on the four Stage 1 rollups, where the parties able to change the rules instantly are councils of 11 to 13 members with thresholds of 73 to 77 per cent (Base adds three of Coinbase's six coordinator signers as a second required party) [7]–[10]. The value behind each required signer ranges from about $40 million on Starknet to about $1.1 billion on Base, counting Coinbase's three (output §2). Paper 2 found that rewriting Ethereum's own history requires control of a third to two-thirds of staked ether, tens of billions of dollars at stake and subject to destruction. A rollup user on any of the six is protected, in the last resort, by about ten people's refusal to collude.

This is what Stage 1 says it is. The framework's own requirement is that "compromising ≥75% of the Security Council" be the only way to override the proof system [6]. The finding is not that the rollups fall short of their stage; it is that, with $88,000 at Stage 2, essentially all value on rollups depends on that condition.

### 4.2 The exit-window condition

An exit window is meant to let users leave before an upgrade they do not trust. It can only do that if leaving takes less time than the window.

**Proposition 2 (exit-window condition).** A total delay U between an upgrade's announcement on-chain and its effect protects a user against that upgrade only if U > F + D + ρ, where F is the forced-inclusion delay (relevant if the sequencer censors the user's withdrawal), D the time to finalise a withdrawal on Ethereum, and ρ the user's time to notice and react. The usable exit window, the time left to react, is W = U − F − D; this is how ETHBEAT reports Arbitrum's exit window.

*Argument.* In the worst case, the operator that proposes an upgrade also refuses the user's withdrawal; the user must force it in through Ethereum (up to F), then wait for it to be finalised (D), and must start within the window [derived].

Applied to the six (output §3): Base, OP Mainnet, Mantle and Linea have no on-chain delay on upgrades, so the condition cannot hold; their users rely on the council's judgement, though OP Mainnet's charter gives a seven-day veto period for normal upgrades [9]. Starknet delays regular upgrades by seven days (eight in the governance section of the same page) and finalises withdrawals as soon as a proof is accepted, so a user who is not censored has about a week; but it has no user-callable forced inclusion, so a censored user depends on a three-of-twelve "minority" of its council to act [10]. Arbitrum One meets the condition for its regular path: upgrades are delayed by 17 days and 8 hours in total (an 8-day timelock on the rollup, the 6-day-8-hour challenge period and a 3-day timelock on Ethereum); net of a one-day forced-inclusion delay and the challenge period, that leaves about 10 days to react, or about 8 if a challenge extends the period by two days [8] [derived from published figures]. Its emergency path, like every other rollup's, has no delay at all [8].

Two observations follow. First, an optimistic rollup's challenge period works against it here: the week that makes fraud proofs safe must be added to any upgrade delay before users have time to react, which is why Arbitrum's regular path is 17 days long. The Stages page does not say how its seven- and thirty-day windows are to be computed; ETHBEAT's Arbitrum figure suggests they are net of exit delays, as Proposition 2 requires. Second, validity rollups have the opposite profile: D is short, so a modest window suffices, but the three among the six have permissioned proposers, so D is short only while the proposer runs.

### 4.3 The data layer

**Proposition 3 (sampling bound).** If data is erasure-coded so that any fraction q of it reconstructs the whole, a withholder must hide more than 1 − q of it, and a node that samples k pieces uniformly at random is fooled with probability less than q^k.

*Argument.* Each sample independently hits a withheld piece with probability greater than 1 − q, so all k miss with probability less than q^k [derived; the bound is per node and assumes the withholder cannot tell which node is asking].

With Ethereum's one-dimensional extension (q = 0.5), eight samples bound the chance of being fooled at 0.4 per cent, sixteen at 1.5 × 10^-5 and thirty at 10^-9; with the two-dimensional scheme of Al-Bassam and co-authors, in which any unrecoverable pattern must withhold about a quarter of the extended square (so q = 0.75 in the bound), thirty samples give 1.8 × 10^-4 and seventy-five give 4.3 × 10^-10 (output §6). Across many honest nodes sampling independently, the chance that all are fooled falls further, though a withholder that answers early requests selectively can target some nodes, which is why the bound is stated per node [1]. The point is not the exact figure but the shape: confidence grows exponentially in the number of samples, at a cost linear in it. For rollups that post to Ethereum, data availability now rests on the same assumptions as Ethereum's consensus, the strongest in the system [judgement]. All six rollups studied post their data to Ethereum. Sampling shows that data was published, not that it will be kept: blobs are pruned after about 18 days, so rebuilding a rollup's state later depends on someone keeping an archive, which in practice the operators, indexers and block explorers do.

### 4.4 Trust beyond the rollup

**Proposition 4 (the bridge is not the whole of it).** A rollup's protections cover only assets held through its own bridge. Assets bridged by third parties, or issued natively on the rollup by an outside issuer, carry their issuer's trust as well.

ETHBEAT reports the share of each rollup's value that relies on such additional trust assumptions: 37 per cent on Base, 50 per cent on Arbitrum One, 29 per cent on OP Mainnet, 55 per cent on Mantle, 18 per cent on Starknet and 63 per cent on Linea [7]–[12]. Across the six, $9.4 billion of $22.5 billion, about 42 per cent (output §5). A natively issued stablecoin on a rollup is as safe as its issuer and its issuer's own upgrade keys, whatever the rollup's stage [measured, from published shares; definition is ETHBEAT's].

### 4.5 Three failures, walked through

The propositions are easier to judge against concrete failures. Consider three, each on three rollups that stand for the main designs: Arbitrum One (optimistic, open proposers, an exit window on its regular path), Base (optimistic, open proposers, no exit window), and Starknet (validity, whitelisted proposer, no user-callable forced inclusion). All figures are from the rollups' ETHBEAT pages [7][8][10].

*The sequencer stops.* On all three, existing balances are safe; the question is how users get out. On Arbitrum a user sends the withdrawal through Ethereum and it is included within a day, then finalised after the 6-day-8-hour challenge period: about a week and a third in the worst case, two days more if challenged. On Base the forced-inclusion delay is 12 hours, and the challenge game then runs its course. On Starknet there is no user-callable forced inclusion; the user posts a message on Ethereum and depends on the three-of-twelve council minority to post a state root that includes it, with no protocol deadline. Base's 33-minute halt in August 2025 [15] was this failure, short enough that nobody needed the escape route.

*The proposer stops.* On Arbitrum and Base anyone can propose state roots, so another party takes over and withdrawals continue. On Starknet only a whitelisted proposer can update roots, so withdrawals freeze until it returns or the council intervenes. The validity rollup's short withdrawal time, which helped it in §4.2, depends on the one party that has stopped.

*The operator posts a false state root.* On Arbitrum and Base an honest party challenges it within the challenge period; on Arbitrum through BoLD's bisection game [2], on Base with a zero-knowledge proof [7]. On Starknet a false root cannot be accepted at all, since Ethereum verifies a STARK for each update. Here the validity rollup is strongest.

*The upgrade keys are compromised.* This is the failure Proposition 1 identifies as binding. If enough council signers, or the keys they hold, are compromised, an emergency upgrade can replace the bridge's logic on all three rollups immediately, and no exit window applies. On Arbitrum, an attacker who controls only the regular path (a DAO vote) faces a 17-day delay that leaves users about ten days to react even in the worst case; on Base and Starknet there is no comparable protection for the regular path either, beyond Starknet's seven days with no forced inclusion. The protection in every case is the number and independence of the signers.

The pattern is that the three designs differ substantially in how they handle the first three failures, and barely at all in the fourth. Technical design choices (optimistic or validity, open or whitelisted proposers, the length of forced-inclusion delays) determine how users fare when an operator fails. Governance choices determine how they fare when the rule-makers fail, and on that dimension the largest rollups have converged on the same answer: a council of about a dozen, able to act at once.

### 4.6 What it would take to move up

Each rollup's page lists what stands between it and Stage 2. For Arbitrum, the open items are upgrade delays and the council's scope [8]; for OP Mainnet, exit windows under 30 days for upgrades not tied to provable on-chain bugs [9]; Base has two open items [7]; Starknet, which fails the "walkaway test" that the others pass (users cannot exit against a malicious operator if the council disappears), has items at both stages [10]. The requirements are known and none is technically out of reach. What they cost is the ability to fix a bug in hours rather than a month, and for a rollup holding $12 billion that is a large thing to give up. The market has not yet rewarded giving it up: the three Stage 2 rollups together held about $88,000 [13].

## 5. The four lenses

### 5.1 Technical

The technical history of rollups is a history of closing gaps in the order they were easiest. Data availability was the theoretical obstacle and has been closed by Ethereum itself, with PeerDAS [5]. Proof systems were the engineering obstacle and are now live on the largest rollups, permissionless on OP Mainnet [9] and interactive on Arbitrum [8], and with zero-knowledge and trusted-hardware verifiers on Base [7]. What remains is the hardest because it is not technical: deciding to give up the ability to fix bugs instantly. Buterin's 2026 remarks suggest a technical route around it: proofs of Ethereum's own execution enshrined in the base layer, which would let rollups rely on a verifier that upgrades with Ethereum rather than with a council [3].

### 5.2 Economic

A rollup operator earns sequencer revenue, and paper 11 found that the base layer receives little of it. The economic case for keeping training wheels is that a bug in a rollup holding billions is a catastrophe, and instant upgrades are cheap insurance. The economic case against is that the insurance is written by a small group, and its value to an attacker grows with the value it protects: about $1.1 billion per required signer on Base (output §2). Paper 11 found that rollups pay Ethereum little for the data they post: in the 30 days to 11 November 2026, about 1.6 per cent of their users' fees in all costs on Ethereum. The base layer therefore earns little from securing rollups' data, and rollups have little financial reason to remove councils, which cost them nothing in revenue. Neither case is decided by the data here. What the data does show is that the market has not priced the difference: value has concentrated in Stage 1 rollups and has not moved to the Stage 2 rollups that exist [13].

### 5.3 Institutional

Security councils are the institution on which rollup security now rests. Their composition and rules vary: Arbitrum's 12 members serve staggered one-year terms and can act without the DAO, which cannot override them while they act [8]; Base nests its council inside a two-of-two arrangement with Coinbase [7]; Starknet's council can override its DAO, and a minority of three can act on censorship [10]. These are governance designs, with all the questions governance raises: who chooses members, who can remove them, under which law they act. A rollup's stage measures the formal limits on these councils, not their quality. In November 2026 ETHBEAT introduced a broader "CROPS" guide scoring projects on censorship resistance, openness, privacy and security [4], an acknowledgement that a ladder of stages does not capture everything.

### 5.4 Human and ecological

For users, the practical risks have been liveness, not theft: Base's 33-minute halt in August 2025 stopped deposits and withdrawals but lost no funds [15]. The governance risk is invisible until it is not, and most users cannot assess it; that is the reason a rating service exists, and the reason its framework matters. Rollups' ecological footprint is that of their operators' servers plus the blob data they post, small next to the networks discussed in paper 25.

## 6. Synthesis

A rollup user must trust four things: data, proofs, exits and upgrades. The first, once the open problem, is now well secured, because Ethereum provides and samples the data itself (for the 18 days it keeps it). The second is in place on the largest rollups. The third is mostly in place, with gaps on two of the six. The fourth binds for all six: each can be changed instantly by a council or multisig, and only one gives users enough notice of a regular upgrade to leave first. With about 91 per cent of rollup value in Stage 1 and almost none in Stage 2, the security of rollups in December 2026 is the security of perhaps a dozen councils, each a few people strong. That is what the Stages framework says Stage 1 means; the finding is how much depends on it. The data question that gave rollups their name has been answered. The governance question has not, and its answer is not a technology but a decision to remove the training wheels.

## 7. The strongest case against

*Councils are a feature, not a flaw.* Rollup code is young and complex; a bug could lose billions, and a council that can respond in hours is safer than a Stage 2 system that must wait 30 days or rely on on-chain adjudication. The answer is partly yes; the framework itself treats Stage 1 as a reasonable place to be. The claim here is narrower: that the binding trust is the council, and that this should be stated plainly rather than described as inheriting Ethereum's security.

*The numbers are one site's.* Every rollup figure here comes from ETHBEAT's assessments. They are the most detailed public source, and its methods are published, but they are one organisation's reading of contracts that change. Any of the figures could be out of date within weeks.

*Six rollups are not the field.* The six hold about 92 per cent of rollup value in the table [13]; smaller rollups include all three Stage 2 projects. The conclusion is about where value is, not about what is possible.

*Base's verifier adds trust, not removes it.* Base accepts a trusted-hardware attestation as one way to support a proposed root, and the allowlist of hardware provers is controlled by Coinbase's coordinator multisig alone [7]. A root that rests on AWS Nitro's integrity carries a further trust assumption, in Amazon, the enclave's design and Coinbase's allowlist. The point is fair. Challenges are made with zero-knowledge proofs, so a false root supported only by an attestation can still be disputed; the scoring above treats Base's proof condition as met on that basis, but the hardware path is an added trust point, not a neutral convenience.

*Exit-window arithmetic is a worst case.* Proposition 2 assumes the operator both proposes a bad upgrade and censors withdrawals. Most bad upgrades would come from compromised keys, not malicious operators, and users would not be censored. Then U > D + ρ suffices, and Arbitrum's users would have about eleven days. The condition is a worst case by design.

## 8. What would change the conclusion

- A large rollup reaching Stage 2, with substantial value moving to it, would change Proposition 1's binding term for that value.
- An exit window long enough to satisfy Proposition 2 on Base or OP Mainnet would change §4.2.
- Enshrined proofs of Ethereum's execution, if adopted, would offer a route to removing councils without accepting unfixable bugs [3].
- A failure of data availability on Ethereum, or a successful withholding attack against sampling, would contradict Proposition 3.

## 9. What is declined

- *Live verification.* This environment cannot read contracts on Ethereum; figures are taken from ETHBEAT's pages, retrieved on 8 December 2026. The script records them so that the analysis can be redone with new figures.
- *Alternative data-availability layers* (Celestia, EigenDA, Avail) and validiums are mentioned only where a top rollup used one; their committees and sampling deserve a paper of their own.
- *Bridges between rollups and between chains* are treated in paper 18.
- *Restaking as a source of security for rollups* is treated in paper 17.

## Related papers in this series

Paper 2 (*Agreement and Its Price*) on base-layer security; paper 11 (*Pricing Blockspace*) on blob prices; paper 16 (*Proofs Without Disclosure*) on zero-knowledge proof systems; paper 17 (*Borrowed Security*); paper 18 (*Crossing Between Chains*).

## Appendix A. Computation

`code/15-rollups/trust.py` writes `output.txt`. Sections: (1) value by stage; (2) instant-upgrade signers and value per signer; (3) the exit-window condition; (4) forced inclusion and proposers; (5) value with additional trust assumptions; (6) data-availability sampling bounds.

| Quantity | Value | Source |
|---|---|---|
| Value by stage, 22 rollups: Stage 0 / 1 / 2 | $2.20bn / $22.17bn / ~$88k | output §1, [13] |
| Stage 1 share | 91.0% | output §1 |
| Six rollups' value | $22.49bn | output §2 |
| Value per required signer, Base (incl. Coinbase's 3) / Starknet | $1,116m / $40m | output §2 |
| Arbitrum regular path: total delay U; time to react W (worst case) | 17.33 days; 10.0 days (8.0 if challenged) | output §3 |
| Value with additional trust, six rollups | $9.37bn (41.6%) | output §5 |
| P(fooled), q = 0.5, k = 8 / 16 / 30 | 3.9e-3 / 1.5e-5 / 9.3e-10 | output §6 |
| P(fooled), q = 0.75, k = 30 / 75 | 1.8e-4 / 4.3e-10 | output §6 |

## Claim status summary

| Claim | Status |
|---|---|
| Data availability sampling makes withholding detectable | established [1] |
| PeerDAS: 1D extension, 50% reconstructs, ~1/8 download per node | established [5] |
| Stage requirements | established (framework definition) [6] |
| Value by stage; Stage 2 ≈ $88k | measured [13] |
| Proposition 1: protection is the minimum of four conditions; upgrade path binds for all six | derived; scored from published data [7]–[12] |
| Proposition 2: U > F + D + ρ; only Arbitrum's regular path meets it (W ≈ 10 days) | derived; applied to published figures |
| Proposition 3: P(fooled) < q^k per node (sampling bound) | derived (standard) |
| Data availability is now well secured (for the 18 days blobs are kept) | judgement |
| Proposition 4: ~42% of value on the six carries additional trust | measured (ETHBEAT's shares) |
| Rollups decentralised slower than expected | Buterin's view, as reported by The Block [3] |

## References

[1] Al-Bassam, M., Sonnino, A. and Buterin, V. (2018). Fraud and data availability proofs: maximising light client security and scaling blockchains with dishonest majorities. arXiv:1809.09044 (v5, May 2019). https://arxiv.org/abs/1809.09044

[2] Alvarez, M. M., Arneson, H., Berger, B., Bousfield, L., Buckland, C., Edelman, Y., Felten, E. W., Goldman, D., Jordan, R., Kelkar, M., Mamageishvili, A., Ng, H., Sanghi, A., Shoup, V. and Tsao, T. (2024). BoLD: fast and cheap dispute resolution. *6th Conference on Advances in Financial Technologies (AFT 2024)*, LIPIcs 316, 2:1–2:19. arXiv:2404.10491. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.AFT.2024.2

[3] The Block (2026). Vitalik Buterin reevaluates rollup-centric roadmap, arguing L2s decentralized far slower while Ethereum base layer advanced. 3 February 2026. https://www.theblock.co/post/388285/vitalik-buterin-reevaluates-rollup-centric-roadmap-arguing-l2s-decentralized-far-slower-while-ethereum-base-layer-advanced

[4] Crypto Briefing (2026). L2BEAT rebrands as ETHBEAT, expands into privacy and staking. November 2026. https://cryptobriefing.com/l2beat-rebrands-ethbeat-privacy-staking/

[5] Ryan, D., Feist, D., D'Amato, F., Wang, H.-W. and Stokes, A. (2024). EIP-7594: PeerDAS – peer data availability sampling. Ethereum Improvement Proposals, created 12 January 2024, status Final. https://eips.ethereum.org/EIPS/eip-7594

[6] ETHBEAT (formerly L2BEAT) (2026). Stages. Retrieved 8 December 2026. https://ethbeat.org/stages

[7] ETHBEAT (2026). Base. Project risk page, retrieved 8 December 2026. https://ethbeat.org/scaling/projects/base

[8] ETHBEAT (2026). Arbitrum One. Project risk page, retrieved 8 December 2026. https://ethbeat.org/scaling/projects/arbitrum

[9] ETHBEAT (2026). OP Mainnet. Project risk page, retrieved 8 December 2026. https://ethbeat.org/scaling/projects/op-mainnet

[10] ETHBEAT (2026). Starknet. Project risk page, retrieved 8 December 2026. https://ethbeat.org/scaling/projects/starknet

[11] ETHBEAT (2026). Mantle. Project risk page, retrieved 8 December 2026. https://ethbeat.org/scaling/projects/mantle

[12] ETHBEAT (2026). Linea. Project risk page, retrieved 8 December 2026. https://ethbeat.org/scaling/projects/linea

[13] ETHBEAT (2026). Scaling summary: rollups by value secured. Retrieved 8 December 2026. https://ethbeat.org/scaling/summary

[14] Kalodner, H., Goldfeder, S., Chen, X., Weinberg, S. M. and Felten, E. W. (2018). Arbitrum: scalable, private smart contracts. *27th USENIX Security Symposium*, 1353–1370. https://www.usenix.org/conference/usenixsecurity18/presentation/kalodner

[15] The Block (2025). Base network says sequencer handoff failure caused 33-minute mainnet outage. August 2025. https://www.theblock.co/post/365732/base-network-sequencer-failure

[16] The Block (2025). 2026 Layer 2 outlook. 23 December 2025. https://www.theblock.co/news/ecosystems/2025-12-23-2026-layer-2-outlook-383329

[17] Ethereum Foundation (2025). Fusaka mainnet announcement. 6 November 2025 (activation 3 December 2025). https://blog.ethereum.org/2025/11/06/fusaka-mainnet-announcement

---

*v0.2 draft, 8 December 2026. Inputs as of ETHBEAT pages retrieved 8 December 2026. Changes from v0.1 after a cold read and reference audit: Proposition 2 restated in terms of the total upgrade delay, since ETHBEAT's exit window is already net of forced inclusion and withdrawal finality; Arbitrum's worst-case time to react corrected from about 64 hours to about ten days (eight if challenged), which the earlier version had computed by subtracting those delays twice; Base's proof system corrected (TEE or ZK proofs support proposals; challenges use ZK proofs; Coinbase controls the TEE allowlist) and its required signers counted with Coinbase's three; OP Mainnet's 0.08 ETH described as the proposal bond only; a phrase attributed to Buterin reattributed to The Block's narration; Mantle's switchable proof requirement and Starknet's five sequencers noted; Proposition 3 retitled as a sampling bound, with the 18-day pruning of blob data noted; the per-node caveat added to the script's output.*
