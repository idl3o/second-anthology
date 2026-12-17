---
title: "Measures That Hold"
subtitle: "Goodhart's law, verification, and what a mechanism can guarantee when its measure becomes a target"
series: "The Second Anthology (companion paper)"
part: "III. Markets and mechanisms"
number: "G1 (unnumbered companion; candidate for paper 41)"
version: "v0.2 (draft)"
date: 2026-12-14
kind: "Original investigation (a definition, seven propositions, three simulations and three exact calculations), with a literature synthesis"
code: "second-anthology/code/goodhart-asymptotic/goodhart.py (output.txt beside it)"
---

# Measures That Hold

*Goodhart's law, verification, and what a mechanism can guarantee when its measure becomes a target*

The Second Anthology · Companion paper G1 · v0.2 draft · 14 December 2026

---

## Abstract

Every blockchain mechanism pays for something it cannot see directly by paying for something it can: hashes for security, stake for honesty, activity for usefulness, agreement for accuracy. Goodhart's law predicts that once the visible measure is paid for, it will be pursued for its own sake. This paper asks what a mechanism can still guarantee under that pressure, and in what precise sense its guarantee can improve as the designer spends more. It synthesises four literatures that rarely cite each other: the economics of incentives (Goodhart, Campbell, Kerr, Holmström and Milgrom), the taxonomy and mathematics of proxy failure in machine learning (Manheim and Garrabrant, Skalse et al., Gao et al., El-Mhamdi and Hoang), strategic classification (Hardt et al., Kleinberg and Raghavan, Miller et al.), and cryptographic security definitions (advantage, direct-product theorems). It proposes a definition: a family of mechanisms is *Goodhart-asymptotic* when the probability that an attacker within a budget is accepted without producing the goal goes to zero as the designer's resource grows, while honest participants keep passing. A graded version measures the goal shortfall of accepted submissions. Seven propositions follow. The two purposes of a mechanism, eliciting work and excluding parties, have different ceilings. Exclusion cannot make cheating cost more than the honest route unless the honest party has access the attacker lacks. Stacking checks multiplies an attacker's odds, not its costs, and only under joint commitment and conditional independence. All-of-K gates also tax honest participants, and threshold gates fix that when the checks are interchangeable or drawn at random. Checks protect only what they cover. Whether optimisation pressure merely stops helping or actively hurts depends on the tail of the measure's error. Zero slack is available where the goal is verifiable, and slack remains wherever it is not. Commitment defeats a simple copier only when the world moves faster than observation noise. Three simulations and three exact calculations reproduce the key numbers. The paper also corrects the first anthology's version of the idea, whose central "multiplication of costs" claim does not survive.

## Plain-language summary

When you pay people for a number, they find ways to raise the number that don't do what you wanted. Blockchains pay for numbers all the time: hashes, staked coins, transactions, agreement with other validators. This paper asks how good such a system can get. It finds firm limits. Without a secret or some other advantage, you cannot make cheating cost more than honest work, so the best you can do is make the honest route the cheapest one. Adding more checks helps only if a cheater has to pass them all at once, they really are independent, and together they cover what you care about. Requiring every check also fails some honest people, but "most of the checks" works much better. Pushing harder on a noisy measure can stop helping or start hurting. And hiding answers until everyone has submitted stops copying only when the answers change quickly.

---

## 1. The question

A mechanism, in the sense used here, is a rule that decides whom to reward from evidence it can check. Bitcoin rewards whoever presents a block whose hash is below a target. Proof-of-stake rewards validators whose votes are timely and not contradictory. Liquidity mining rewards capital supplied to a protocol. A decentralised inference network rewards models whose outputs other validators rate highly. In each case the designer wants something (secure ordering, honest validation, useful liquidity, good inference), cannot observe it directly, and pays for a measurable stand-in.

Goodhart's law is the observation that this arrangement is unstable. The question of this paper is narrower and more useful than the law itself:

> **When a mechanism's measure becomes a target, what can the mechanism still guarantee, and in what precise sense can that guarantee improve as the designer spends more?**

"Spends more" is deliberately open. The designer might add checks, raise a security parameter, gather more observations, or delay the reveal of answers. A satisfactory answer must say which of these buy what, and where each runs out.

The question arose inside the first anthology of this project, which used the phrase *Goodhart-asymptotic* for a mechanism whose cost of evasion "grows without bound in the resource we control." Its framework paper, *Combination Proofs*, proposed that gating reward on K independent checks makes the attacker's cost the product of the per-check costs. This paper does not rely on that work. §4.9 says what it claimed and which parts survive.

The paper proceeds as follows. §2 gives the background and fixes terms. §3 reviews the state of the art. §4 is the investigation: a definition, seven propositions, three simulations and three exact calculations. §5 reads the results through four lenses. §§6–9 give the synthesis, the strongest case against it, what would change it, and what is declined.

## 2. Background

### 2.1 Goals, measures and verdicts

Write the designer's **goal** as q: a property of a participant's action, possibly together with the state of the world, which is true when the participant did what the designer wanted. Write the **measure** as m: what the mechanism can actually compute from evidence submitted to it. A **verdict** V accepts or rejects a submission, usually by comparing m with a threshold t. Rewards follow verdicts.

The **slack** of a measure is how far it can differ from the goal over the actions available and the states of the world: σ = sup over (a, ω) of |m(a, ω) − q(a, ω)|, where ω is the state of the world. If σ = 0 the measure is the goal, and there is nothing to game. Every interesting mechanism has σ > 0 somewhere.

### 2.2 Two purposes

Mechanisms serve two purposes that are easy to confuse:

- **Elicitation.** Get participants to produce q. A mining reward elicits hashing. A storage reward elicits stored data. Success means that an accepted submission almost always came with q.
- **Exclusion.** Keep some parties out or ration their influence. A signature excludes everyone without the key. A proof-of-work identity cost rations how many identities one party can field (Sybil resistance [22]). Success means that the excluded party's cost of being accepted is high relative to the honest party's.

Goodhart's law is about elicitation: the measure is pursued instead of the goal. Exclusion has its own failure, cheap impersonation. The two are governed by different bounds (§4.2), and the first anthology's definition mixed them.

### 2.3 Costs, probabilities and advantage

Three kinds of quantity appear below and must not be mixed:

- **Cost.** The resources (computation, capital, time) spent to produce a submission. Costs add.
- **Probability.** The chance that a given attempt is accepted. For independent events, probabilities multiply.
- **Advantage.** Borrowed from cryptography [17]: the highest probability that an attacker within a stated budget gets a submission accepted *without* producing q. Advantage is a probability indexed by a budget.

The **honest cost** w is what a participant pays to produce q by the intended route. The **forging cost** f is the cheapest cost of getting accepted without producing q. Their ratio τ = f/w is the **trace gap** (the name comes from reading a submission as the *trace* that work leaves behind, and asking how much cheaper a fake trace is than a real one). When τ ≥ 1 the cheapest way to be accepted is to do the work. Where costs depend on the design resource n of §4.1, they are written w_n and f_n.

### 2.4 Terms used below

- **Completeness.** The probability that an honest participant is accepted.
- **Check.** One component of a verdict, such as one test, one projection or one validator's rating.
- **All-of-K gate.** A verdict that accepts only if every one of K checks passes.
- **k-of-K gate.** A verdict that accepts if at least k of K checks pass.
- **Joint commitment.** The participant fixes one submission before any check is evaluated, and every check is applied to that same submission.
- **Conditional independence.** Given the attacker's strategy, whether one check passes tells you nothing about whether another does.
- **Coverage.** The share of the goal's dimensions that some check measures.
- **Commit-reveal.** A protocol in which participants publish a cryptographic commitment to their answer first and reveal it later, so nobody can copy an answer they have not seen.
- **Latent weight.** In a model of correlated checks, each check's outcome is driven partly by one shared hidden factor and partly by its own noise. The latent weight is the share of variance from the shared factor (0 means independent checks, 1 means identical checks).
- **Projection and substrate.** The first anthology's words for a check and for the thing checked. They appear only in §4.9.
- **Paper N.** Other papers of this series, listed under "Related papers" at the end. None is needed to follow the argument.

## 3. State of the art

### 3.1 The law and its relatives

Charles Goodhart's 1975 paper on British monetary policy put it as: "any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes" [1]. The more common phrasing, "when a measure becomes a target, it ceases to be a good measure," is Marilyn Strathern's 1997 summary [2]. Donald Campbell stated the social-science version in 1979: the more a quantitative indicator is used for social decisions, the more it is subject to corruption pressures and the more it distorts the processes it was meant to monitor [3]. Robert Lucas's 1976 critique of econometric policy evaluation made the related point that relationships estimated under one policy shift when the policy changes, because agents respond to it [4]. Steven Kerr's 1975 essay "On the folly of rewarding A, while hoping for B" catalogued organisations doing exactly that [5].

These are observations, not theorems. Each says that measures degrade under pressure. None says how fast, by how much, or what the designer can do about it.

### 3.2 A taxonomy

Manheim and Garrabrant separated four mechanisms by which a proxy fails under optimisation [6]:

- **Regressional.** Selecting on a proxy that equals goal plus noise also selects on the noise.
- **Extremal.** At extreme values of the proxy, the world is unlike the ordinary cases in which the proxy and goal were related.
- **Causal.** The proxy and goal are related by a path the intervention breaks. A common cause is one case. A proxy downstream of the goal is another.
- **Adversarial.** An agent with different goals uses the proxy against the designer.

In a blockchain all four are present. The adversarial mode dominates, because the participants are the optimisers and many are paid to find gaps.

### 3.3 Incentives with unmeasured dimensions

Holmström and Milgrom's multitask model is the economic theorem behind Kerr's essay [7]. When an agent divides effort among tasks and only some are measured, strong incentives on the measured tasks draw effort from the unmeasured ones, so the optimal contract may use *weaker* incentives than a single-task model would suggest. Zhuang and Hadfield-Menell proved the machine-learning analogue [8]. When a proxy refers to only some of the attributes a principal cares about and resources are shared, optimising the proxy can drive overall utility arbitrarily low. They also showed that proxies which can be updated over time do better, and argued that reward design should be an ongoing, interactive process.

### 3.4 Is there an unhackable proxy?

Skalse, Howe, Krasheninnikov and Krueger defined reward hacking formally: a proxy is hackable relative to a true reward if improving the proxy can make the true reward worse [9]. Their main result is stark. Over the set of all stochastic policies, two reward functions are mutually unhackable only if one of them is constant. Non-trivial unhackable pairs exist only when the policy set is restricted, for example to finite sets. Any guarantee against Goodhart must therefore restrict what the attacker can do. This is why the definition in §4.1 is relative to an attacker class and budget.

### 3.5 How proxy failure scales

Gao, Schulman and Hilton measured proxy failure in language-model training [10]. They optimised policies against a proxy reward model and scored the results with a larger "gold" model. With d the square root of the KL divergence from the initial policy, the gold score follows d(α − βd) for best-of-n sampling and d(α − β log d) for reinforcement learning. Both rise, peak and fall, and the coefficients scale smoothly with the proxy's size. Goodhart is therefore a *curve* in optimisation pressure, not a yes-or-no property.

El-Mhamdi and Hoang studied the curve's shape theoretically [11]. They show that whether over-optimising a measure merely stops helping the goal ("weak Goodhart") or actively harms it ("strong Goodhart") depends critically on the tail of the distribution of the discrepancy between measure and goal. Heavy tails favour Goodhart. Karwowski and colleagues gave a geometric account for Markov decision processes: optimisation over a polytope of occupancy measures can turn away from the true reward, which happened in about 19% of their sampled experiments. From this they derived an early-stopping rule with regret bounds [12]. Taylor's quantilisers take a related approach: instead of maximising a proxy, pick at random from the top fraction of a trusted reference distribution, which limits how far optimisation can push into the tail [13].

### 3.6 Strategic classification

Computer science studies the same problem as classification when the classified can respond. Hardt, Megiddo, Papadimitriou and Wootters framed strategic classification as a game in which individuals change their features, at a cost, to obtain a favourable decision [14]. Kleinberg and Raghavan asked the elicitation question directly: when can an evaluation rule make the *desired* effort an agent's best response, rather than gaming [15]? They characterise when such rules exist, which makes Goodhart resistance an implementability property of the rule. Miller, Milli and Hardt showed that designing rules that induce improvement rather than gaming requires solving a causal problem: the designer must know which features cause the outcome [16].

### 3.7 Security definitions and repetition

Cryptography has the most precise vocabulary for guarantees that improve with a resource. A scheme is secure if every attacker running in time polynomial in a security parameter n has an advantage that is *negligible* in n, smaller than any inverse polynomial [17]. Kerckhoffs's principle of 1883 holds that a system's security must not depend on keeping its design secret, only its key [18]. The security parameter is exactly the "resource we control," and advantage is exactly the quantity that should go to zero.

Repetition amplifies hardness under conditions. A direct-product theorem says that if a problem is hard to solve with some probability, then K independent instances are hard to solve all at once, with probability falling roughly exponentially in K, at a polynomial loss in the attacker's size. Impagliazzo, Jaiswal and Kabanets proved a Chernoff-type version for weakly verifiable puzzles, where the attacker must solve a threshold fraction of instances, and noted where direct products fail [19]. They fail in multi-round settings, for non-verifiable puzzles, and when legitimate solvers also often fail. Repetition of interactive two-prover games is subtler. Earlier work had shown that the naive rate (the single-game value raised to the K-th power) can fail, and Raz's parallel repetition theorem proved that the winning probability nonetheless falls exponentially in K, at a slower rate [20].

### 3.8 Measures in web3

Blockchains are built from measures. Dwork and Naor proposed proof of work in 1992 as a price on junk mail: a moderately hard function the sender must compute [21]. Douceur showed in 2002 that without a trusted authority, a peer-to-peer system cannot prevent one party presenting many identities [22]. Nakamoto's design combined the two, using proof of work both to order transactions and to ration influence [23]. Eyal and Sirer then showed that the block reward, the measure Bitcoin pays for, can be gamed by withholding blocks, so a miner with enough hash power earns more than its share without contributing more security [24].

Since then the pattern has repeated at every layer:

- **Activity.** Cong, Li, Tang and Yang estimate that wash trading averaged over 70% of reported volume on unregulated exchanges [26].
- **Liquidity mining.** When Compound began distributing its COMP token on 15 June 2020 in proportion to interest paid and earned, supply in its small BAT market rose from under $2m to $333m within about two weeks. Governance changed the measure to the dollar value supplied or borrowed (Proposal 11, in effect early July 2020) [27].
- **Airdrops.** LayerZero's 2024 airdrop, which rewarded past use, offered farmers of many addresses 15% of their allocation if they self-reported. Up to 100,000 addresses did so by 14 May 2024 [28], and the project later published a list of about 800,000 suspected Sybil addresses, about 13% of the six million eligible [29].
- **Agreement.** In Bittensor, a validator's share of emissions depends on how well its weights agree with consensus (its "vtrust"), so agreement is rewarded indirectly. Copying consensus weights instead of scoring miners became common enough that the network introduced commit-reveal, from version 7.3.0 for root-network weights, keeping weights encrypted for a set number of blocks [31]. The documentation says the point is that copiers "cannot free-ride on others' scoring work by mirroring their submissions in the same epoch" [30].
- **Storage.** Filecoin's proof of replication was designed so that a prover cannot claim to store several copies in the space of one [25]. This is a measure built to have zero slack for one property, distinct physical storage.

### 3.9 What is missing

The literatures above answer parts of the question. Economics explains why unmeasured dimensions suffer. Machine learning shows that pressure and tails decide how bad things get. Strategic classification asks when the desired action can be made a best response. Cryptography supplies a definition that improves with a resource and a theory of repetition. No source puts these together for mechanism designers, and in particular none says when stacking checks helps, which is the design move web3 reaches for first. The investigation attempts that synthesis and adds the pieces that turn out to be needed.

## 4. Investigation

### 4.1 A definition

Let M_n be a family of mechanisms indexed by n, the designer's resource: the number of checks, a security parameter, a number of observations, or a reveal delay. Let 𝒜 be a class of attackers, each with a budget B. Define:

- **Completeness** c_n: the probability that an honest participant is accepted.
- **Advantage** Adv_n(B): the highest acceptance probability that an attacker in 𝒜 with budget at most B achieves without producing q.

> **Definition (Goodhart-asymptotic).** M_n is Goodhart-asymptotic against 𝒜 at budget scale B(n) if c_n stays bounded away from zero and Adv_n(B(n)) → 0 as n → ∞.

Three refinements matter in practice.

- **Budget grade.** At *work grade*, B(n) = λ·w_n for a fixed λ > 0: an attacker spending any fixed fraction of the honest cost is eventually refused. At *polynomial grade*, B(n) may be any polynomial in n: cryptographic security.
- **Gap.** The figure of merit for a deployed mechanism is c_n − Adv_n(B). A mechanism whose advantage falls but whose completeness falls as fast has gained little.
- **Strong form.** Under the reward schedule, the attacker's *best response* is to produce q. This is Kleinberg and Raghavan's implementability [15]. It asks more than vanishing advantage, because it constrains incentives as well as acceptance.
- **Graded version.** When the goal is a quantity rather than a yes-or-no property, replace "accepted without producing q" by the **shortfall**: Sh_n(B), the largest expected gap between the goal level the mechanism means to pay for and the goal level actually delivered by accepted submissions, over attackers within budget B. Binary advantage is the special case of a goal worth 1 or 0. The family is Goodhart-asymptotic in the graded sense if Sh_n(B(n)) → 0 with completeness bounded below.

Propositions 2 and 3 below are statements about binary advantage. Propositions 4, 5 and 7 are statements about shortfall: how much goal an optimiser of the measure delivers. Proposition 6 says where either can be zero. Proposition 1 concerns exclusion, which the definition does not cover.

The definition is this paper's proposal. Each piece is standard in its home field. Assembling them, and indexing advantage by a design resource rather than only a security parameter, is the contribution.

### 4.2 Exclusion and elicitation have different ceilings

**Proposition 1 (honest-route bound).** Let w_H be the honest party's cost of producing an accepted submission by the intended route, and w_A the attacker's cost of running the same route. Then the attacker's cheapest cost of acceptance is at most w_A, so the ratio of attacker cost to honest cost is at most w_A / w_H. If the attacker can run the honest route at the honest cost (*symmetric access*), no mechanism can make being accepted cost the attacker more than it costs the honest party.

*Proof.* The honest route is one of the attacker's options. ∎

The proposition looks trivial, and it is, but it separates the two purposes cleanly.

For **exclusion** it is a ceiling. A Sybil attacker's cost per extra identity can never exceed what one honest identity costs the attacker. A ratio above one, and certainly an unbounded one, requires *asymmetric access*: something the honest party has that the attacker lacks at the same price. A secret key is the standard case: a signer pays microseconds, a forger pays about 2^128 operations [17]. Other sources of asymmetry are physical presence, ownership of an asset, or a private observation of the world. (Status: derived.)

For **elicitation** it is no obstacle, and here the target changes from a cost to a probability. If an attacker who wants to be accepted must take the honest route, the mechanism has succeeded, because the honest route produces q. The elicitation target is therefore not "cheating costs more than any bound." In cost terms it is "cheating costs at least as much as the work" (τ ≥ 1). In the terms of §4.1 it is "no accepted submission within budget lacks q" (vanishing advantage). Proof of work shows that symmetric access is enough for the second, up to luck. A hash below the target proves that work was done *in expectation*: block discovery is a lottery, so the slack between hashes computed and blocks found is the lottery's variance, which averages out over many blocks, and no amount of capital produces valid blocks without hashing, unless the hash function is broken [21, 23]. What Bitcoin cannot measure with small slack is its real goal, honest ordering, and that is where Eyal and Sirer's withholding attack lives [24].

There is one case where a large forging cost matters for elicitation: a **saboteur**, who wants acceptance *and* the absence of q, for instance an attacker who wants a false price accepted. For a saboteur, f is the price of harm, and the larger the better. Symmetric access again caps it at the cost of whatever route yields acceptance without q.

### 4.3 What stacking checks multiplies

Suppose the verdict combines K checks, and a single attempt by a given attacker strategy passes check i with probability p_i.

**Proposition 2 (conjunction).**
(a) If the attacker must commit to one submission that every check evaluates (joint commitment), and the checks' outcomes are independent given the strategy, the probability that one attempt passes all K is ∏ p_i, and the expected number of attempts to succeed by repetition is ∏ 1/p_i. The multiplier is real, and it acts on probabilities.
(b) If the attacker can satisfy each check separately and assemble the pieces (a decomposable verdict), the expected cost is Σ 1/p_i attempts. Costs add.
(c) If the checks share a common Gaussian factor with positive weight, the probability of passing all lies between the independent product ∏ p_i and the smallest single-check probability, and moves toward the latter as the weight rises.

*Proof.* (a) and (b) are the geometric distribution applied to one event of probability ∏ p_i and to K separate events. In (c), the upper bound holds because passing all implies passing each. The lower bound is Slepian's inequality [33]: for jointly Gaussian variables, raising correlations raises the probability that all exceed their thresholds. How fast the probability moves between the bounds is measured in E1. ∎

**E1 (simulation).** With p = 0.1 per check; 4,000 trials for the first two columns and 200,000 draws for the correlated column:

| K | decomposable | joint, independent | joint, correlated (latent weight 0.7) |
|---|---|---|---|
| 1 | 9.9 | 10.0 | 9.9 |
| 2 | 19.7 | 100.6 | 21.2 |
| 3 | 30.2 | 991.7 | 33.6 |
| 4 | 40.2 | 10,012 | 45.3 |

Three consequences follow. First, a cost can never be "the product of costs." Costs are resources and add. What multiplies is a probability, and so the expected number of blind attempts. Second, the multiplier needs **joint commitment**, which is a protocol property the designer controls, and **conditional independence**, which is a property of the attacker's strategy that the designer does not control. Independence measured against one attack can vanish against a smarter one. Third, strong correlation erases most of the gain. At a latent weight of 0.7, four jointly committed checks cost about as much as four checks attacked separately (45 attempts against 40), not 10,000.

The computational version is a direct-product theorem [19], with its stated exceptions: interactive checks (parallel repetition decays more slowly [20]), checks that cannot be verified efficiently, and checks that honest participants also fail often. The last exception leads to the next proposition.

### 4.4 The completeness tax, and the threshold fix

An all-of-K gate multiplies honest pass rates as well. If an honest participant passes each check with probability c, independently, completeness is c^K.

**Proposition 3 (threshold gates).** Let the honest participant pass each check with probability c and the attacker with p < c, the same for every check, independently across checks and under joint commitment, with the attacker unable to choose which checks it faces. The all-of-K gate has completeness c^K and advantage p^K. The k-of-K gate with k = ⌈K(c + p)/2⌉ has completeness at least 1 − exp(−K(c − p)²/2) and advantage at most exp(−K(c − p)²/2), up to the rounding of k. So its gap tends to one exponentially in K, while the all-of-K gap c^K − p^K tends to zero.

*Proof.* Hoeffding's inequality [32] applied to the number of checks passed, which has mean cK for the honest participant and pK for the attacker. The threshold sits K(c − p)/2 from each mean. ∎

**E4 (measured, exact binomial).**

| c, p, K | all-of-K: honest / attacker / gap | k-of-K: honest / attacker / gap |
|---|---|---|
| 0.95, 0.5, 16 | 0.440 / 1.5×10⁻⁵ / 0.440 | 12-of-16: 0.9991 / 0.038 / 0.961 |
| 0.95, 0.5, 32 | 0.194 / 2.3×10⁻¹⁰ / 0.194 | 24-of-32: 1.0000 / 0.0035 / 0.997 |
| 0.90, 0.6, 32 | 0.034 / 8.0×10⁻⁸ / 0.034 | 24-of-32: 0.9967 / 0.058 / 0.939 |
| 0.99, 0.3, 8 | 0.923 / 6.6×10⁻⁵ / 0.923 | 6-of-8: 0.9999 / 0.011 / 0.989 |

E2 in the output file gives completeness c^K alone: at c = 0.95 it is 0.81 for K = 4, 0.66 for K = 8 and 0.44 for K = 16. The all-of-K gate drives advantage down spectacularly and takes completeness with it. At c = 0.9 and K = 32 it refuses 97% of honest participants. The threshold gate trades a larger advantage at small K for a gap near one, and its advantage still falls exponentially as K grows. This is the Chernoff-type direct product of [19] in the simplest setting.

The assumption that every check is equally hard for the attacker matters. If checks differ, a k-of-K gate lets the attacker concentrate on the k easiest and abandon the rest. The gate then protects only what those k cover, which is Proposition 4's problem. Two remedies keep the threshold's benefit. Make the checks interchangeable, so that no subset is easier. Or draw each submission's K checks at random from a large pool *after* the submission is committed, so that the attacker cannot know which checks to concentrate on. Without one of these, "prefer k-of-K" is not safe advice. Paper 4 of this series reached the same choice from biometrics, where "all of" and "any of" combinations of tests trade false rejection against false acceptance.

### 4.5 Checks protect only what they cover

**Proposition 4 (coverage).** Let the goal be U = Σ_{j=1}^{D} u(x_j) over D attributes, with u increasing and concave and u(0) = 0, and a shared budget Σ x_j = B. A measure that scores only K < D attributes, with the same form u on each of them, is maximised by spreading the whole budget evenly over those K. The goal then achieves K·u(B/K) instead of D·u(B/D). For u(x) = √x the ratio is √(K/D). If the goal is the minimum over attributes rather than the sum, any K < D yields zero.

*Proof.* Under the measure, unmeasured attributes have zero marginal value, so an optimiser sets them to zero. Concavity and symmetry put the balanced allocation at the goal's optimum. ∎

**E5 (illustration, not an independent check)** evaluates the formula at D = 10: 0.32 of the goal at K = 1, 0.71 at K = 5, 0.89 at K = 8. This is the model of Zhuang and Hadfield-Menell [8] in its simplest form, and the effort-diversion result of Holmström and Milgrom [7]. For a mechanism designer the lesson is that adding checks reduces Goodhart only within the span of what is checked. A family of mechanisms can be Goodhart-asymptotic in the number of checks only if their coverage of the goal converges to one. When the goal has a dimension no check can reach, as with the real-world usefulness of stored data, no number of checks closes the gap. The liquidity-mining episode of §3.8 shows the same pattern. The measure covered interest paid, not useful lending, so capital flowed to whichever market maximised the measure [27].

### 4.6 Pressure and tails decide weak against strong Goodhart

**Proposition 5 (selection pressure).** Let goal q ~ N(0, 1), measure m = q + e with e ~ N(0, s²) independent, and let the mechanism select the best of n candidates on m. Then the expected goal of the winner is E[M_n]/√(1 + s²), where M_n is the maximum of n standard normals. It grows without bound, like √(2 ln n)/√(1 + s²), but always falls short of the oracle's E[M_n] by the factor 1/√(1 + s²).

*Proof.* E[q | m] = m/(1 + s²), and the winning m is distributed as √(1 + s²)·M_n. ∎

So Gaussian error gives weak Goodhart: selection keeps helping, at a discount. Heavy-tailed error behaves differently, as El-Mhamdi and Hoang argue formally [11].

**E3 (simulation).** Mean true goal of the winner over 400 repetitions, with s = 1 for the Gaussian case and Student-t error with 1.5 degrees of freedom for the heavy-tailed case. The oracle, which selects on the goal itself, achieves E[M_n], estimated by simulation (E3b in the output file); the Prop. 5 prediction is E[M_n]/√2:

| n | Gaussian error | Prop. 5 prediction | heavy-tailed error | oracle E[M_n] |
|---|---|---|---|---|
| 10 | 1.07 | 1.10 | 0.60 | 1.55 |
| 100 | 1.81 | 1.78 | 0.16 | 2.51 |
| 1,000 | 2.32 | 2.29 | 0.010 | 3.25 |
| 10,000 | 2.72 | 2.75 | 0.003 | 3.88 |

With heavy-tailed error, selecting harder makes the winner *worse*. At ten thousand candidates the winner is no better than a random draw, because the largest measured value is almost always the largest error. As a heuristic rather than a result: adversarial manipulation behaves like the limiting heavy tail, since an attacker who can add arbitrary error to its own measure looks, to a selection rule, like an error distribution with no bound. E3 tests a single heavy-tailed setting (t with 1.5 degrees of freedom); the general claim rests on [11]. Two design levers follow. Bound the pressure, with capped rewards, randomised thresholds or quantilisation [13], or stop optimising early [12]. And never let a single participant's unbounded error enter an unbounded reward. Gao et al.'s curves [10] are the empirical form of the same lesson in machine learning.

### 4.7 Slack lives at the verification boundary

**Proposition 6 (verification boundary).** Let the goal depend on the action a and on the world state ω, with ω = (ω_v, ω_o): the part visible to the protocol and the part outside it. (a) If q depends only on (a, ω_v) and is efficiently decidable, a mechanism can set m = q, so σ = 0 and the advantage of every attacker is zero up to breaking the decision procedure or its stated assumptions. (b) If the protocol learns about ω_o only through some report r, every verdict is a function of (a, ω_v, r), and σ > 0 whenever q is not determined by (a, ω_v, r).

*Proof.* (a) m := q is computable from what the protocol sees. (b) Two worlds that agree on (a, ω_v, r) but differ in q get the same verdict. ∎

Part (b) says slack remains, not how much. Its size depends on how tightly the report is coupled to the world: an honest but noisy report leaves slack too. In an adversarial setting the cheapest way to exploit that slack is usually to influence the report, which is why gaming pressure tends to concentrate there (judgement, supported by paper 13's catalogue of oracle failures).

Zero or near-zero slack is available for far more than "possession of a number." Validity of a signed transaction, correctness of a state transition and a succinct proof that a computation was performed are efficiently checkable goals, and none is just a preimage. Filecoin's distinct-storage property [25] is close: its proofs are time-bounded and rest on computational assumptions, so its slack is bounded by those assumptions rather than zero. Goodhart pressure concentrates on whatever part of the real goal lies outside: whether the transactions are economically meaningful, whether the stored data is useful, whether the reported price is true. This is the oracle problem, studied as such in paper 13 of this series, reached here from the side of incentives. A designer's first move against Goodhart should therefore be to push as much of the goal as possible across the verification boundary and to name what remains.

### 4.8 Commitment against copying

Agreement measures are common in web3: validators paid for agreeing with consensus, oracles paid for being near the median, raters paid for matching other raters. Copying the consensus scores perfectly on such a measure without doing any work. Commit-reveal stops copying of the *current* answer [30, 31]. Whether it stops copying altogether depends on how fast the answer changes.

**Proposition 7 (commitment and drift).** Let true scores drift as a random walk with step s per epoch, let each of N honest validators observe them with independent noise of standard deviation σ_o, and let each validator be scored by its mean squared distance from the consensus (the honest mean). An honest validator's expected distance is σ_o²(1 − 1/N). A copier that, under commit-reveal with a lag of L epochs, submits the last consensus it has seen has expected distance L·s² + 2σ_o²/N. This copier outscores honest work if and only if L·s² < σ_o²(1 − 3/N).

*Proof.* The consensus at t is the truth plus noise with variance σ_o²/N. The copier's submission is the consensus at t − L: truth at t − L plus independent noise. The difference has variance L s² + 2σ_o²/N. ∎

**E6 (simulation).** N = 16, σ_o = 1, L = 1, 64 miners, 300 epochs. The honest distance is about 0.94 at every drift (0.92–0.95 across runs; theory 0.9375). Without commitment the copier's distance is zero. With commitment it is 0.125, 0.19, 0.38, 1.14 and 4.12 at drift s = 0, 0.25, 0.5, 1 and 2. Copying wins below the predicted threshold s ≈ 0.90 and loses above it.

Two limits on the result. It covers one copier strategy. A smarter copier that averages several past consensuses, or filters them as a forecaster would, reduces its noise term and so copies successfully at higher drift than the threshold above. The threshold is therefore the *least* drift at which commitment could defeat copying, not a guarantee. And Bittensor's consensus is a stake-weighted, clipped median rather than a mean [31], which changes the constants, though not the logic.

Commitment, then, turns copying into *prediction*. It defeats copying only when the world moves faster, over the reveal lag, than validators' observation noise. In a slowly changing world a copier using last epoch's consensus still beats honest validators. The remedies are a longer lag, scoring against later ground truth rather than against peers, or tasks whose answers change by design. The first anthology reached a parallel result. *A World with Memory* found that when the world has momentum, an attacker predicting from the public record passes an agreement gate with no fresh work and can outscore honest participants.

### 4.9 The first anthology's version, checked

The first anthology's framework paper, *Combination Proofs*, defined Goodhart-asymptotic security as evasion cost "growing without bound in the resource we control." It claimed that under approximate independence a K-way conjunction makes "the attacker's fake-cost the product of per-projection fake-costs," and that security is therefore open-ended in K. A companion paper, *Proof of Coherence*, added that the cost "grows without bound in the capability gap." A later paper, *Key and Census*, used a second definition (slack tending to zero) and argued that every such sequence ends in a preimage check or signature. Measured against the results above:

- **Product of costs.** Not true as stated. By Proposition 2 the product applies to probabilities, under joint commitment and conditional independence. The first anthology's own later papers had reached the additive form for its model: *Independent and Expensive* showed that the conjunction's forging cost is a sum of marginal costs bounded by the substrate's paid work, and *A World with Memory* restated that bound in information terms ("richness partitions the pool and nothing multiplies it"). The framework paper kept the product as an open conjecture.
- **Unbounded in the designer's resource.** Malformed for exclusion by Proposition 1, unless access is asymmetric. For elicitation the right target is vanishing advantage, which the definition in §4.1 states.
- **Unbounded in the capability gap.** An attacker's cost falls as its capability rises, so the claim cannot mean what it says. The defensible version is a gap that improves in the designer's resource against a fixed attacker class.
- **Open-ended in K.** Bounded by coverage (Proposition 4) and by correlation (Proposition 2c).
- **"Publicity-positive" as opposed to "secrecy-positive cryptography."** Modern cryptography is already publicity-neutral about design, by Kerckhoffs's principle [18].
- **Termination at a preimage.** By Proposition 6, zero slack is available for any efficiently decidable goal. The useful statement is about the verification boundary, not about integers.
- **What survives.** The intuitions that no proxy is safe under unlimited pressure, that gaming is cheapest where checks can be satisfied separately, that the strongest outcome is "the cheapest way to score is to do the work," and that nested mechanisms without joint checking are only as strong as their weakest level. *Gluing the Gates* showed the last for its model. Paper 18 of this series found the same for bridges.

The argument of this paper does not depend on any of these mentions.

### 4.10 Composition

When mechanisms are nested (validators inside subnets inside networks, bridges stacking committees, rollups stacking provers), an attacker can usually choose the level to attack. If the levels' checks are not evaluated jointly, the attack needs to pass only the weakest. Its advantage is then the *maximum* over levels and its cost the *minimum*. This is Proposition 2(b) with levels in place of checks. Joint evaluation across levels, a single submission that every level's checks must accept together, is the composition-level version of joint commitment. (Status: derived, immediate.)

## 5. The four lenses

### 5.1 Technical

The engineering content reduces to five rules. Push as much of the goal across the verification boundary as possible (Prop. 6). Commit before checking, and evaluate every check on the same commitment (Props. 2, 7, §4.10). Prefer k-of-K to all-of-K, with interchangeable checks or checks drawn at random after commitment (Prop. 3). Measure correlation between checks against the strongest attack available, not a convenient one (Prop. 2c). Bound optimisation pressure wherever a measure's error can be heavy-tailed, which in an adversarial setting is everywhere (Prop. 5). None of these needs new cryptography. Commit-reveal, threshold verdicts and capped rewards are all deployed today.

### 5.2 Economic

The economic content is Holmström and Milgrom's [7]: where some of the goal is unmeasurable, strong incentives on the measurable part are harmful, and weaker or broader incentives can be optimal. Web3 tends to do the opposite. It sets very strong, very transparent incentives on a narrow measure, as when liquidity mining paid on one market's interest [27] or airdrops paid on activity [28, 29], and then patches the measure after the gaming. Proposition 1 adds a budgetary point. A mechanism without asymmetric access cannot price an attacker out more than the honest work costs, so security budgets that assume otherwise are overstated.

### 5.3 Institutional

Zhuang and Hadfield-Menell's result that updatable proxies outperform fixed ones [8] makes governance part of Goodhart resistance, not an afterthought. Compound's Proposal 11 [27], LayerZero's self-report programme [28] and Bittensor's commit-reveal [30, 31] were all institutional responses to measured gaming. A protocol whose measure cannot be changed is committed to whatever gaming its measure admits. A protocol whose measure can be changed has to trust whoever changes it. The trade between the two is the governance question of paper 21.

### 5.4 Human and ecological

Campbell's warning concerned the people inside the measured process [3]. Measures that reward activity reshape behaviour toward activity: wash trading [26], farmed addresses [29], liquidity that leaves when the reward ends [27]. The cost falls on participants who acted in good faith and on the credibility of the measure itself. Ecologically, a measure tied to physical resources inherits the same logic. Paying for energy spent does not distinguish useful work from waste unless the goal is placed across the verification boundary.

## 6. Synthesis

The question was what a mechanism can still guarantee once its measure becomes a target, and in what sense the guarantee can improve. The answer has seven parts, each with a status. Parts 3 and 4 concern binary advantage, parts 5 and 6 the graded shortfall, part 2 exclusion, and part 7 where either can vanish.

1. **Define the guarantee as vanishing advantage.** A mechanism improves in the designer's resource if the probability that a bounded attacker is accepted without producing the goal goes to zero, while honest participants keep passing (§4.1). *Derived, assembled from established definitions.*
2. **Exclusion is capped by access.** Without asymmetric access, no mechanism makes being accepted cost an attacker more than the honest route (Prop. 1). Unbounded exclusion needs a key, a position or a private observation. *Derived.*
3. **Conjunction multiplies odds, not costs, and only under joint commitment and conditional independence.** Correlation erodes the multiplier quickly (Prop. 2, E1). *Derived; measured.*
4. **Use thresholds, not unanimity, with interchangeable or randomly drawn checks.** All-of-K gates tax honest participants as fast as attackers. k-of-K gates drive the gap toward one exponentially when no subset of checks is easier for the attacker (Prop. 3, E4). *Derived; exact calculation; established in its computational form.*
5. **Coverage bounds everything.** Checks protect only the dimensions they measure (Prop. 4). *Established; derived in a simple model.*
6. **Pressure and tails decide the sign.** Gaussian error gives diminishing help, heavy-tailed or adversarial error gives harm (Prop. 5, E3). *Established; derived for the Gaussian case; measured.*
7. **Zero slack is available on the verifiable part of the goal and slack remains elsewhere; commitment defeats a simple copier only in a fast-moving world, and smarter copiers need faster worlds still.** (Props. 6, 7, E6.) *Derived; simulated.*

In one sentence: *a mechanism cannot make cheating cost more than honest work unless the honest party has access the cheat lacks; below that ceiling, adding checks shrinks a cheat's odds only when the checks are committed together, independent given the cheat's strategy, and cover the goal, and the honest participant's chance of passing must be protected by thresholds rather than unanimity.*

Confidence is high in parts 2–5, which are either elementary or established elsewhere and reproduced here. It is high for the direction of part 6 and moderate for its magnitudes, since this paper simulates one heavy-tailed setting and relies on [11] for generality. It is moderate in part 1, because the definition is a proposal and its usefulness is a judgement. It is high in part 7's verification boundary and moderate in the commitment result, which rests on a stylised drift model and one copier strategy. Parts 3 and 4 also assume the attacker's per-check success rate is fixed; §7 takes up what happens when attackers learn.

## 7. The strongest case against

**The case.** The definition is too cryptographic for the problems web3 actually faces. Cryptographic advantage presupposes a well-specified attacker class and a well-specified goal. Most web3 goals (useful liquidity, good inference, meaningful activity) are not well specified, and attackers are not a fixed class: they innovate, collude and change the game. A guarantee of vanishing advantage against a stated class is therefore either unattainable for real goals or attainable only against attackers nobody faces. Worse, Skalse et al.'s result [9] says that over unrestricted policies no non-trivial proxy is unhackable. The honest conclusion, on this view, is the one the folk law already gives: measures degrade, and governance must keep changing them. A formal definition adds precision without adding protection.

**The answer, and the concession.** The concession first. For goals across the verification boundary, the definition will usually be met only against restricted attacker classes, and its value lies in forcing the designer to state that class, not in delivering security. Governance remains necessary, and Zhuang and Hadfield-Menell's result supports that [8]. But the definition does three things the folk law cannot. It separates exclusion from elicitation, which shows that some security budgets are overstated by construction (Prop. 1). It turns "add more checks" from a hope into a checklist with conditions that can be tested: joint commitment, independence against the strongest known attack, coverage, thresholds. And it identifies design moves that improve the gap without any new assumption about attackers: threshold gates, commitment and bounded pressure. Skalse et al.'s result itself says the attacker class must be restricted. The question is whether to do so explicitly or implicitly, and this paper argues for explicitly.

**A second case: attackers learn.** Propositions 2 and 3 hold the attacker's per-check success rate p, and the correlation between checks, fixed while the designer adds checks. In web3 the checks are public and rewards are large, so attackers study the check family, and p tends to rise toward c as rewards grow. The exponential gains then depend on the designer producing fresh, independent checks faster than attackers learn them, an arms race the propositions do not model.

**The answer, and the concession.** This is conceded as a real limit. The paper's propositions describe the state of the race at a given moment, not who wins it. Two parts of the paper bear on the race nonetheless. Proposition 6 identifies the one kind of check attackers cannot learn their way past: a check that *is* the goal, on the verifiable side of the boundary. And drawing checks at random from a large pool after commitment (§4.4) makes learning any one check worth less. How fast checks must be renewed relative to attackers' learning is left as an open problem (§8).

## 8. What would change the conclusion

- **A mechanism with unbounded exclusion and symmetric access.** A Sybil-resistance scheme in which the attacker's cost per identity provably exceeds an honest identity's cost, with no secret, position or private observation, would refute Proposition 1's reading. Proposition 1 itself is a tautology, so the refutation would show that "symmetric access" was mis-specified.
- **A cost multiplier without commitment.** A deployed conjunction in which attackers could satisfy checks separately, yet measured attack costs grew multiplicatively, would contradict Proposition 2(b) and point to hidden coupling worth formalising.
- **Threshold gates underperforming all-of-K in practice.** That would happen if honest failures were strongly correlated across checks, breaking Proposition 3's independence assumption. Such data would make correlated honest failure the binding constraint.
- **Light-tailed adversarial error.** Evidence that real gaming adds bounded, light-tailed error to measures would weaken the case for bounding pressure.
- **Commit-reveal stopping copying in a slow world.** That would mean copiers face costs the model omits, such as detection.
- **Attack success rates that rise with K.** If logged attacks on a deployed mechanism show per-check success rising as checks are added, Propositions 2 and 3 overstate the gains, and the renewal rate of §7 becomes the quantity to measure.

## 9. What is declined

- **No on-chain measurement.** The paper's numbers are simulations of stylised models plus published figures. Measuring correlation between real checks, honest completeness under real gates, or copier performance under Bittensor's commit-reveal would need chain and subnet data the project's environment cannot reach. The procedure is the one in E1, E4 and E6 applied to logged submissions.
- **No general theory of attacker classes.** The definition is parameterised by 𝒜, and the paper does not say which class is right for which mechanism.
- **No treatment of collusion beyond correlation.** Coalitions appear only through the correlation of their submissions (Prop. 2c, Prop. 7). Coalition-proofness is a separate literature.
- **No proof of the strong form for any web3 mechanism.** Kleinberg and Raghavan's implementability is cited as the right target. Applying their characterisation to a deployed protocol is future work.
- **Sybil resistance as such** is treated only as an instance of exclusion. Paper 4 of this series covers personhood.

## Related papers in this series

Paper 4 (*One Person, One Key?*) for all-of against any-of combinations of tests. Paper 13 (*The Problem of Outside Truth*) for the verification boundary as the oracle problem. Paper 18 (*Crossing Between Chains*) for composition as the weakest layer. Paper 21 (*Ruling a Protocol*) for who may change a measure. Paper 23 (*Funding What Nobody Owns*) for Sybil gaming of matching funds. Paper 27 (*Physical Networks on Ledgers*) for the verification bound in physical networks.

## First-anthology papers named in this paper

Named for what they found, not as support: *Combination Proofs* (the multiplication claim, §4.9), *Proof of Coherence* (capability-asymptotic claim), *Key and Census* (termination at a preimage), *Independent and Expensive* (additive budget law), *A World with Memory* (momentum lets record-only attackers pass), *Gluing the Gates* (weakest level without joint checking).

## Appendix A. Reproducing the numbers

All figures in §4 come from `second-anthology/code/goodhart-asymptotic/goodhart.py`, which is seeded, uses only numpy and runs in under a second. Its output is saved beside it as `output.txt`. E1, E3 and E6 are simulations. E2 and E4 are exact calculations (powers and binomial sums), and E5 evaluates Proposition 4's formula, so it illustrates rather than tests it. E1–E3 use one random stream, and E6 and E3b (the oracle and prediction values for E3) use a second, so the two halves can be changed independently. Analytic predictions from Propositions 2, 5 and 7 are printed beside the simulated values.

## Claim status summary

| # | Claim | Status | Where |
|---|---|---|---|
| 1 | Goodhart's, Campbell's and Strathern's formulations as quoted or paraphrased | Established | §3.1 [1–3] |
| 2 | Four modes of proxy failure | Established | §3.2 [6] |
| 3 | Unmeasured tasks lose effort under strong incentives; incomplete proxies can drive utility arbitrarily low | Established | §3.3 [7, 8] |
| 4 | Over all stochastic policies, only trivial reward pairs are unhackable | Established | §3.4 [9] |
| 5 | Gold reward follows d(α − βd) / d(α − β log d) | Established | §3.5 [10] |
| 6 | Weak against strong Goodhart depends on the discrepancy's tail | Established | §3.5 [11] |
| 7 | Direct-product amplification and its exceptions | Established | §3.7 [19, 20] |
| 8 | Web3 cases (wash trading >70%, COMP/BAT, LayerZero, Bittensor) | Established, dated | §3.8 [26–31] |
| 9 | Definition of Goodhart-asymptotic (advantage-based, with grades and gap) | Derived (proposal) | §4.1 |
| 10 | Honest-route bound; exclusion needs asymmetric access | Derived | §4.2 Prop. 1 |
| 11 | Proof of work's work property has near-zero slack; its ordering goal does not | Established + derived | §4.2 [21, 23, 24] |
| 12 | Conjunction multiplies probabilities only under commitment and conditional independence | Derived | §4.3 Prop. 2 |
| 13 | Latent weight 0.7 reduces 4 checks from 10,000 to ~45 attempts | Measured (simulation) | E1 |
| 14 | k-of-K gap → 1 exponentially (identical, non-chosen checks); all-of-K gap → 0 | Derived | §4.4 Prop. 3 |
| 15 | Threshold against unanimity figures | Measured (exact) | E4 |
| 16 | Coverage bound √(K/D); zero for min-goals | Derived (E5 illustrates) | §4.5 Prop. 4 |
| 17 | Gaussian selection: E[M_n]/√(1+s²) | Derived; measured | §4.6 Prop. 5, E3 |
| 18 | Heavy-tailed error: winner's goal → baseline | Established; measured | [11], E3 |
| 19 | Zero slack available on efficiently decidable goals; slack > 0 where q is not fixed by what the protocol sees | Derived | §4.7 Prop. 6 |
| 19a | Gaming pressure concentrates on reports | Judgement | §4.7 |
| 20 | Commit-reveal stops a last-consensus copier iff L·s² ≥ σ_o²(1 − 3/N); smarter copiers need more drift | Derived; measured | §4.8 Prop. 7, E6 |
| 20a | Attackers learning checks can erode Props. 2–3 | Judgement (conceded) | §7 |
| 21 | Product-of-costs claim of *Combination Proofs* does not hold | Derived | §4.9 |
| 22 | Nested mechanisms without joint checking: weakest level | Derived | §4.10 |
| 23 | Web3 sets strong incentives on narrow measures and patches afterwards | Judgement | §5.2 |
| 24 | Confidence levels in §6 | Judgement | §6 |

## References

1. C. A. E. Goodhart (1975). Problems of monetary management: the U.K. experience. *Papers in Monetary Economics* I, Reserve Bank of Australia. Reprinted in Goodhart, *Monetary Theory and Practice* (Macmillan, 1984), ch. 4. https://doi.org/10.1007/978-1-349-17295-5_4
2. M. Strathern (1997). 'Improving ratings': audit in the British university system. *European Review* 5(3), 305–321. https://www.cambridge.org/core/journals/european-review/article/improving-ratings-audit-in-the-british-university-system/FC2EE640C0C44E3DB87C29FB666E9AAB
3. D. T. Campbell (1979). Assessing the impact of planned social change. *Evaluation and Program Planning* 2(1), 67–90. https://econpapers.repec.org/RePEc:eee:epplan:v:2:y:1979:i:1:p:67-90
4. R. E. Lucas Jr. (1976). Econometric policy evaluation: a critique. *Carnegie-Rochester Conference Series on Public Policy* 1, 19–46. https://e-web.sgh.waw.pl/atoroj/makroekonomia_zaawansowana/lucas76.pdf
5. S. Kerr (1975). On the folly of rewarding A, while hoping for B. *Academy of Management Journal* 18(4), 769–783. https://appstate.edu/~steelekm/classes/psy5150/Documents/Kerr1975-95.pdf
6. D. Manheim and S. Garrabrant (2018). Categorizing variants of Goodhart's law. arXiv:1803.04585. https://arxiv.org/abs/1803.04585
7. B. Holmström and P. Milgrom (1991). Multitask principal–agent analyses: incentive contracts, asset ownership, and job design. *Journal of Law, Economics, & Organization* 7 (special issue), 24–52. https://people.duke.edu/~qc2/BA532/1991%20JLEO%20Holmstrom%20Milgrom.pdf
8. S. Zhuang and D. Hadfield-Menell (2020). Consequences of misaligned AI. *NeurIPS 2020*. arXiv:2102.03896. https://arxiv.org/abs/2102.03896
9. J. Skalse, N. H. R. Howe, D. Krasheninnikov and D. Krueger (2022). Defining and characterizing reward gaming. *NeurIPS 2022*. arXiv:2209.13085 (as "Defining and characterizing reward hacking"). https://arxiv.org/abs/2209.13085
10. L. Gao, J. Schulman and J. Hilton (2023). Scaling laws for reward model overoptimization. *ICML 2023*, PMLR 202. arXiv:2210.10760. https://arxiv.org/abs/2210.10760
11. E.-M. El-Mhamdi and L.-N. Hoang (2024). On Goodhart's law, with an application to value alignment. arXiv:2410.09638. https://arxiv.org/abs/2410.09638
12. J. Karwowski, O. Hayman, X. Bai, K. Kiendlhofer, C. Griffin and J. Skalse (2024). Goodhart's law in reinforcement learning. *ICLR 2024*. arXiv:2310.09144. https://arxiv.org/abs/2310.09144
13. J. Taylor (2016). Quantilizers: a safer alternative to maximizers for limited optimization. *AAAI-16 Workshop on AI, Ethics, and Society*. https://intelligence.org/2015/11/29/new-paper-quantilizers/
14. M. Hardt, N. Megiddo, C. Papadimitriou and M. Wootters (2016). Strategic classification. *ITCS 2016*. arXiv:1506.06980. https://arxiv.org/abs/1506.06980
15. J. Kleinberg and M. Raghavan (2019). How do classifiers induce agents to invest effort strategically? *ACM EC 2019*. arXiv:1807.05307. https://arxiv.org/abs/1807.05307
16. J. Miller, S. Milli and M. Hardt (2020). Strategic classification is causal modeling in disguise. *ICML 2020*, PMLR 119, 6917–6926. https://proceedings.mlr.press/v119/miller20b.html
17. J. Katz and Y. Lindell (2020). *Introduction to Modern Cryptography*, 3rd ed. CRC Press. https://www.cs.umd.edu/~jkatz/imc.html
18. A. Kerckhoffs (1883). La cryptographie militaire. *Journal des sciences militaires* IX, 5–38 and 161–191. https://en.wikipedia.org/wiki/Kerckhoffs%27s_principle (summary with scans linked)
19. R. Impagliazzo, R. Jaiswal and V. Kabanets (2007). Chernoff-type direct product theorems. *CRYPTO 2007*. https://www.iacr.org/archive/crypto2007/46220493/46220493.pdf
20. R. Raz (1998). A parallel repetition theorem. *SIAM Journal on Computing* 27(3), 763–803. https://collaborate.princeton.edu/en/publications/a-parallel-repetition-theorem/
21. C. Dwork and M. Naor (1992). Pricing via processing or combatting junk mail. *CRYPTO '92*. https://www.microsoft.com/en-us/research/publication/pricing-via-processing-or-combatting-junk-mail/
22. J. R. Douceur (2002). The Sybil attack. *IPTPS 2002*. https://doi.org/10.1007/3-540-45748-8_24
23. S. Nakamoto (2008). Bitcoin: a peer-to-peer electronic cash system. https://bitcoin.org/bitcoin.pdf
24. I. Eyal and E. G. Sirer (2014). Majority is not enough: Bitcoin mining is vulnerable. *Financial Cryptography 2014*, LNCS 8437, 436–454. https://doi.org/10.1007/978-3-662-45472-5_28
25. J. Benet, D. Dalrymple and N. Greco (2017). Proof of replication. Protocol Labs technical report, 27 July 2017. https://filecoin.io/proof-of-replication.pdf
26. L. W. Cong, X. Li, K. Tang and Y. Yang (2023). Crypto wash trading. *Management Science* 69(11), 6427–6454. https://nber.org/papers/w30783
27. B. Dale, CoinDesk, republished by Nasdaq (30 June 2020). Compound changes COMP distribution rules following 'yield farming' frenzy. https://www.nasdaq.com/articles/compound-changes-comp-distribution-rules-following-yield-farming-frenzy-2020-06-30
28. The Block (14 May 2024). LayerZero Labs CEO says up to 100,000 addresses have self-reported as airdrop sybils. https://www.theblock.co/news/ecosystems/2024-05-14-layerzero-labs-ceo-says-up-to-100000-addresses-have-self-reported-as-airdrop-sybils-294230
29. The Defiant (20 May 2024). LayerZero Labs identifies 800,000 potential sybil addresses in public list. https://thedefiant.io/layerzero-labs-identifies-800-000-potential-sybil-addresses-in-public-list
30. Bittensor documentation (accessed 14 Dec 2026). Commit-reveal weights enabled (hyperparameter). https://www.bittensor.com/docs/hyperparameters/commit-reveal-weights-enabled
31. Taostats documentation (accessed 14 Dec 2026). Weight copying. https://docs2.taostats.io/concepts/weight-copying/
32. W. Hoeffding (1963). Probability inequalities for sums of bounded random variables. *Journal of the American Statistical Association* 58(301), 13–30. https://doi.org/10.1080/01621459.1963.10500830
33. D. Slepian (1962). The one-sided barrier problem for Gaussian noise. *Bell System Technical Journal* 41(2), 463–501. https://www.nokia.com/bell-labs/publications-and-media/publications/the-one-sided-barrier-problem-for-gaussian-noise/

---

*Change log. v0.1 (14 Dec 2026): first draft, written from the review "Goodhart-Asymptotic, Reviewed" (same folder) at Sam's request. v0.2 (14 Dec 2026): after a cold read, number audit and reference audit by a fresh reviewer: a graded (shortfall) version of the definition added and each proposition mapped to it; Proposition 3 limited to interchangeable checks, with random drawing after commitment as the remedy; Proposition 6 restated (zero slack available where the goal is decidable, slack positive otherwise; "exactly" and the lower bound withdrawn; world state added to the slack definition); proof of work and proof of replication described as low-slack up to luck and stated assumptions, not zero; Proposition 7 limited to one copier strategy and Bittensor's median noted; E3's oracle column corrected to exact E[M_n]; experiments relabelled (three simulations, three exact calculations; E5 an illustration); Proposition 2(c) proved by Slepian's inequality; E1 wording corrected; Raz, El-Mhamdi–Hoang, Karwowski et al., Bittensor and Taostats statements corrected; a second strongest-case-against (learning attackers) added and conceded.*
