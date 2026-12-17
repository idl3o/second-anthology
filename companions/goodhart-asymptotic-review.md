---
title: "Goodhart-Asymptotic, Reviewed"
subtitle: "What the principle claims, what survives checking, and a sharper statement"
date: 2026-12-14
status: "review v0.1, corrected 14 Dec 2026 · superseded by measures-that-hold.md · no existing paper changed"
code: second-anthology/code/goodhart-asymptotic/goodhart.py (output.txt beside it)
---

# Goodhart-Asymptotic, Reviewed

## 0. Summary

*Goodhart-asymptotic* is the first anthology's central security idea. It started in *Combination Proofs* (v0.1 to v0.7) and *Proof of Coherence* §1.2, *Key and Census* §I gave it a second meaning, and about fifteen other papers rely on it. The core intuition holds up. No proxy is safe under unlimited pressure, so the question worth asking is how a mechanism's exposure changes as its designer spends more of some resource. But three of the principle's load-bearing statements are wrong as written. Two more are malformed. Several of these errors had already been found inside the corpus, in later papers, without the original statement being withdrawn.

The main findings:

1. **Costs do not multiply. Probabilities can.** The headline claim is that faking a conjunction of K checks costs "the product of the per-check costs." That is dimensionally wrong (costs are resources, and resources add), and the corpus's own budget law contradicts it (*Independent and Expensive* Thm 3.4: the conjunction's fake-cost is a *sum* of sequential marginals, capped by the pool). What does multiply is the attacker's **success probability**, and so the expected number of blind attempts. That happens only when one committed attempt must pass all K checks at once and the checks are conditionally independent given the attacker's strategy. This is the setting of direct-product theorems in complexity theory. If an attacker can work on each check separately, costs add. If the checks share a latent factor, the multiplier mostly disappears (E1: at correlation 0.7, four checks cost 45 attempts, not 10,000).
2. **"Grows without bound" against what?** *Proof of Coherence* says fake-cost "grows without bound in the capability gap." Fake-cost has to *fall* as attacker capability rises, so the sentence cannot mean what it says. Worse, no mechanism can make passing cost more than doing the honest work, because the honest route is always open. Only the **ratio** of forging cost to earning cost can be unbounded. In cryptographic practice, an unbounded ratio comes from the honest party holding information the attacker lacks, such as a key or a private observation, not from structural depth. That matches the corpus's own late through-line, "what survives is information, not work."
3. **Conjunction taxes the honest too.** Gating on K checks multiplies honest completeness as well: c^K, which is 0.66 at c = 0.95 and K = 8 (E2). The right figure of merit is the *gap* between honest acceptance and attacker acceptance, and the corpus never tracks it.
4. **More checks help only on what they cover.** Optimisation drains every dimension of the goal that no check measures (Holmström & Milgrom 1991; Zhuang & Hadfield-Menell 2020). K → ∞ buys Goodhart resistance only if the checks' span converges to the goal.
5. **Goodhart is a curve, not a property.** Whether pressure on a proxy merely stops helping (weak Goodhart) or actively hurts (strong Goodhart) depends on the tail of the proxy's error and on how hard the proxy is optimised (El-Mhamdi & Hoang 2024; Gao et al. 2023). E3 reproduces this. With light-tailed error, selecting harder keeps improving the true goal. With heavy-tailed error, selecting from 10,000 candidates buys essentially nothing (0.003 against an oracle 4.29).
6. **Slack lives at the verification boundary.** *Key and Census* argues that every Goodhart-asymptotic sequence ends in a preimage check or a signature, "an integer." That is either trivial (all digital evidence is an integer up to encoding) or false (zero slack is reachable for *any* goal that is itself efficiently checkable from protocol state, such as validity of a computation, not just for preimages). The defensible version: proxy slack is zero exactly where the goal is verifiable, and Goodhart pressure concentrates on the part of the goal that lies across the oracle boundary.

§5 proposes a replacement: a definition modelled on cryptographic advantage, and seven principles (GA1–GA7), each with a status. Nothing in the dov-papers has been edited. §6 lists the edits these findings would imply, for Sam to approve or not.

---

## 1. Where the principle lives

| Source | What it says | Version |
|---|---|---|
| *Combination Proofs* §1, §3, §4, §7.4 | Definition: a mechanism is Goodhart-asymptotic when "the cost of evading it grows without bound in the resource we control." Prop 3.1: under approximate independence, fake-cost of a K-way conjunction ≈ ∏ C(πᵢ). Fake-cost "open-ended in K." Publicity-positive security. Conj 7.4 (universality). Strong reading in §4: "gaming the proxy achieves the goal." | v0.7, Prop 3.1 still informal |
| *Proof of Coherence* §1.2 | Four claims: multiplicative not additive; "capability-asymptotic: cost grows without bound in the capability gap"; structurally decoupling; falsifiable. | v0.5 |
| *Key and Census* §I | A second, narrower definition: the limit of mechanisms with proxy slack σ = sup\|m − q\| → 0. Claims every such sequence ends in a preimage check (the Key). | v0.1 |
| *Gluing the Gates* §6 | Prop 6.1: without compositionality, security is the *minimum* over levels, not the product. Goodhart's four modes across levels. | v0.3 |
| *Sign and Work* | Trace gap τ = forging cost / earning cost. Soundness ⇔ τ ≥ 1. τ > 1 is "the strong reading of Goodhart-asymptotic." | v0.4 |
| *Independent and Expensive*, *A World with Memory* | Budget law: the conjunction's fake-cost is a sum, bounded by the pool. "Richness partitions the pool and nothing multiplies it." | v0.3 / v0.1 |
| *The Multiplicity Freedom* | Sybil floor amplified by 1 + (K−1)ι, which is *linear* in K. | v0.5 |
| *Where We Stand* §4 | Lists "the multiplication claim as a theorem" as deflated: "still Prop 3.1, informal." | 7 Nov |

The concept therefore has **two definitions** (unbounded evasion cost, and σ → 0), and they are not equivalent. Its **headline mechanism** (multiplication) has been contradicted by three later papers in the same corpus, but the framework paper only lists it as "open."

---

## 2. The principle as stated, made precise

Read charitably, the corpus asserts:

- **G1 (Impossibility).** Every mechanism whose reward depends on a participant's output is gameable by a capable enough attacker.
- **G2 (Locus).** Goodhart is a property of the substrate, not the proxy.
- **G3 (Definition A).** M is Goodhart-asymptotic if the cost of evading it grows without bound in a resource the designer controls.
- **G4 (Multiplication).** If reward is gated on K approximately independent, intrinsically verifiable projections, then fake-cost ≈ ∏ᵢ C(πᵢ).
- **G5 (Open-endedness).** So security rises without limit as the mechanism learns more projections. Publishing a projection raises the attacker's cost and leaves the honest participant's cost unchanged.
- **G6 (Capability).** Cost grows without bound in the capability gap between median participant and attacker.
- **G7 (Definition B, *Key and Census*).** Goodhart-asymptotic means σ → 0. Every such sequence ends in a preimage check.
- **G8 (Strong reading).** Ideally, the cheapest way to raise the score is to do the work.
- **G9 (Composition).** Without gluing, nested security is the minimum over levels.

---

## 3. Verdicts

| Claim | Verdict | Basis |
|---|---|---|
| G1 Impossibility | **Holds, with one exception** | Skalse et al. 2022: over all stochastic policies, two reward functions are mutually unhackable only if one is constant. The exception is goals that are themselves verifiable (signature validity, state-transition validity), where the measure *is* the goal. |
| G2 Locus in the substrate | **Misplaced** | Goodhart belongs to the triple (goal, what the verifier can see, attacker class). The corpus itself found that "the substrate does the work the mechanism was credited with" only because anchors (external hardness) carried it. |
| G3 Definition A | **Malformed** | No mechanism can make passing cost more than the honest route (§4.2). Only the forge/earn ratio can be unbounded, and the sentence never names an attacker class or what "evading" is compared to. |
| G4 Multiplication of costs | **False as stated. True for probabilities under two conditions** | Dimensional argument. Contradicted by *I&E* Thm 3.4 and *AWwM* Cor 3.4 inside the corpus. Direct-product theorems give the correct form (§4.1, E1). |
| G5 Open-ended in K / publicity-positive | **False for one public substrate. Partly mis-framed** | Pool ceiling (*I&E* Cor 3.6, already amended in). Coverage (§4.4). The contrast with "secrecy-positive cryptography" is wrong: modern cryptography has followed Kerckhoffs's principle since 1883, so its security already does not depend on secrecy of the design, only of keys. |
| G6 Capability-asymptotic | **Incoherent as worded** | Cost to an attacker falls with attacker capability. The defensible version is a margin that grows in the *designer's* resource for a *fixed* attacker class (§5). |
| G7 Definition B → the Key | **Trivial or false** | σ = 0 is reachable for any efficiently verifiable goal, not only preimages. "Up to encoding, an integer" holds for all digital evidence (§4.6). |
| G8 Strong reading | **Sound, and has a literature** | It is the implementability question of strategic classification: Kleinberg & Raghavan 2019 characterise when an evaluation rule makes the desired effort a best response. Miller, Milli & Hardt 2020 show that inducing improvement rather than gaming requires causal knowledge. |
| G9 Min over levels | **Holds (weakest-link)**, with the baseline restated | The comparison should be "jointly committed and additive" or "probability product," not "product of costs." |

Manheim & Garrabrant's four modes are reported correctly in *Combination Proofs* §1. One small inaccuracy: their causal mode is broader than "a common cause that intervention severs." It covers any non-causal or indirect path from proxy to goal.

---

## 4. Findings in detail

### 4.1 What a conjunction actually does to an attacker (E1)

Let each of K checks be passed by a random attempt with probability p.

- **Decomposable attack.** The attacker can search for each check's witness separately and combine them. Expected cost ≈ K/p, which is **additive**. This is the regime of *I&E* Theorem 3.4, and it is why *The Multiplicity Freedom*'s amplification is linear: 1 + (K−1)ι.
- **Joint, independent.** One committed attempt must pass all K checks, and the events are independent given the attacker's strategy. Expected cost = p^−K, which is **multiplicative**.
- **Joint, correlated.** The checks share a latent factor. The multiplier collapses toward additive.

E1, with p = 0.1 and 4,000 trials:

| K | decomposable | joint, independent | joint, correlated (ρ = 0.7) |
|---|---|---|---|
| 1 | 9.9 | 10.0 | 9.9 |
| 2 | 19.7 | 100.6 | 21.2 |
| 4 | 40.2 | 10,012 | 45.3 |

The formal home of the multiplicative case is the **direct-product theorem**: if each instance resists an attacker of a given size with probability ε, then K independent instances resist with probability about ε^K, with a polynomial loss in attacker size (Impagliazzo, Jaiswal & Kabanets 2007, and the literature they cite). The same literature lists where it **fails**: multi-round interactive settings (parallel repetition does not decay at the naive rate; Raz 1998 proved exponential decay with a worse exponent), puzzles that are not verifiable, and settings where honest solvers also fail often.

Consequences for the corpus. Proposition 3.1 should be restated as a probability statement, and its conditions should be **commitment** (one attempt, fixed before any check is revealed) and **conditional independence of success events**. The first condition is exactly the corpus's own "commit-before-compare," the one design choice that, in *One's Own Anchor*, turned a free ride into a price. The second is what ι was trying to measure. The finding that ι depends on the attack (*Combination Proofs* §7.1) is expected: conditional independence is defined relative to the attacker's strategy.

### 4.2 The honest-route bound (G3, G6)

Let w be what the honest work costs. Any attacker can do the honest work, so the cheapest way to pass costs at most w, *whatever the mechanism*. "Evasion cost growing without bound" can therefore only mean the forging cost f (the cheapest accepted trace *without* doing the work) growing relative to w. *Sign and Work*'s τ = f/w is the right object, and the corpus already has it.

When can τ be unbounded? In cryptography it routinely is: signing costs microseconds, forging costs about 2^128 operations. The asymmetry comes from the honest party holding a secret. Where honest and attacker see the same public information, the corpus's budget law says that what any set of checks can claim is capped by the pool of paid work, and *A World with Memory* restates the pool as conditional entropy. Both point the same way: **unbounded asymmetry needs private information. Structural depth alone buys at most parity.** This is argued, not proved in general. It is proved in the corpus's set model and is consistent with how every working cryptographic primitive gets its gap. It is the most important correction, because it changes what the design target should be (§5, GA1).

### 4.3 Conjunction taxes completeness (E2)

A K-way gate multiplies honest pass rates too:

| per-check completeness c | K = 4 | K = 8 | K = 16 |
|---|---|---|---|
| 0.99 | 0.961 | 0.923 | 0.851 |
| 0.95 | 0.815 | 0.663 | 0.440 |
| 0.90 | 0.656 | 0.430 | 0.185 |

So the figure of merit is the **gap** c_K − Adv_K, not the attacker's cost alone. A gate that drives Adv down by p^K while c^K falls nearly as fast has bought little. Direct-product theorems name this limit explicitly: they cannot amplify a gap if legitimate solvers fail often. The corpus never measures honest completeness under the gate. Its noisy-honest results (the residual gates in *One's Own Anchor* and *A World with Memory*) are the place to start.

### 4.4 Coverage: what the checks do not see

Holmström & Milgrom (1991): when an agent splits effort across tasks and only some are measured, incentives on the measured tasks pull effort away from the unmeasured ones. Zhuang & Hadfield-Menell (2020) prove the machine-learning analogue: under a resource constraint, optimising a proxy that refers to only some of the goal's attributes can drive overall utility arbitrarily low. Adding checks therefore reduces Goodhart only within their span. A conjunction of K projections is Goodhart-asymptotic in K only if the span converges to the goal. The corpus's richness ρ (a ceiling on how many independent checks a substrate admits) is a coverage ceiling under another name, and the pool law says the ceiling is low for one public substrate.

### 4.5 Pressure and tails decide weak vs strong Goodhart (E3)

El-Mhamdi & Hoang (2024) show that whether over-optimising a measure stops helping (weak) or actively hurts (strong) depends on the tail of the gap between measure and goal. Heavy-tailed gaps favour Goodhart. Gao, Schulman & Hilton (2023) give the empirical curves for language-model reward models: gold reward against d = √KL rises, then falls, as d(α − βd) for best-of-n and d(α − β log d) for RL, with coefficients that scale smoothly with reward-model size.

E3 picks the best of n candidates on proxy = goal + error and reports the winner's mean true goal (400 repetitions):

| n | light-tailed error, N(0,1) | heavy-tailed error, Student t (df 1.5) | oracle |
|---|---|---|---|
| 10 | 1.07 | 0.60 | 2.15 |
| 100 | 1.81 | 0.16 | 3.03 |
| 1,000 | 2.32 | 0.01 | 3.72 |
| 10,000 | 2.72 | 0.003 | 4.29 |

The design lesson the corpus is missing is that **optimisation pressure is a design variable**. Mechanisms can bound it with capped or concave rewards, randomised thresholds, or a KL-style penalty. Whether this is safe depends on what is known about the error tail. Adversarial error is the worst case of a heavy tail, which is why the adversarial mode dominates in a blockchain setting.

### 4.6 Slack and the verification boundary (G7)

*Key and Census* is right that σ = 0 means the measurement is the quantity. It is wrong that the only such quantities are preimages and signatures. Any goal that is an efficiently checkable relation on protocol-visible data can be verified with zero slack: a valid state transition, a correct computation with a succinct proof, conservation on a ledger. These are proofs of a relation, not possession of an integer, except in the trivial sense that all bits are an integer. The defensible principle is narrower and more useful. **Slack is zero exactly on the part of the goal that is verifiable from protocol state, and all Goodhart pressure lands on the rest**: the part that refers to the outside world, where an oracle is needed. That is the oracle problem of paper 13 in the second anthology, reached from the incentive side.

---

## 5. Proposed formulation

**Setting.** A family of mechanisms M_n is indexed by a resource the designer controls: number of jointly committed checks, security parameter, observation count, or sample size. The goal is a property q of participants' actions. The honest work costs w_n, and the honest acceptance probability (completeness) is c_n. For an attacker class 𝒜 and budget B, the **gaming advantage** Adv_n(B) is the highest acceptance probability an attacker in 𝒜 achieves with cost ≤ B *without* producing q.

**Definition (Goodhart-asymptotic).** M_n is Goodhart-asymptotic against 𝒜 at budget scale B(n) if c_n stays bounded away from zero and Adv_n(B(n)) → 0 as n → ∞. Two grades:

- **Work grade.** B(n) = λ·w_n for some λ > 0, so faking at any fixed fraction of the honest cost fails in the limit. The best possible λ is 1 (parity, "forging is never cheaper than earning"), which is τ ≥ 1.
- **Key grade.** B(n) is any polynomial in n while w_n stays polynomial, which is cryptographic security. The asymmetry is unbounded.

The **strong form** adds incentive alignment: under the reward, the attacker's best response is to produce q (Kleinberg–Raghavan implementability).

**Principles.**

- **GA1 (Honest-route bound).** Passing never costs more than w. *Correction, 14 Dec 2026 (see the paper* Measures That Hold *§4.2): this bound limits* exclusion *(keeping parties out), where a ratio above one needs asymmetric access such as a key. It does not limit* elicitation*: proof of work reaches near-zero advantage for "work was done" with symmetric access, up to luck. The sentence first written here ("key grade needs private information") conflated the two.* *Status: elementary for the first half. Argued from the corpus's budget law and cryptographic practice for the second.*
- **GA2 (Conjunction multiplies probabilities, not costs).** Advantage multiplies across K checks only when they are jointly committed and the success events are conditionally independent given the attacker's strategy. Otherwise costs add, and correlation erodes the product. *Status: established (direct-product theorems with their known exceptions). E1.*
- **GA3 (Completeness tax).** Conjunction multiplies honest completeness too. Report c_n − Adv_n. *Status: established. E2.*
- **GA4 (Coverage).** Checks protect only the goal dimensions they span. Optimisation drains the rest. *Status: established (Holmström–Milgrom; Zhuang & Hadfield-Menell).*
- **GA5 (Pressure and tails).** Goodhart is a function of optimisation pressure and of the tail of the proxy's error. Bound the pressure where the tail is unknown or adversarial. *Status: established (El-Mhamdi & Hoang; Gao et al.). E3.*
- **GA6 (Verification boundary).** Slack is zero exactly on the verifiable part of the goal. Goodhart lives across the oracle boundary. *Status: argued. Standard in verifiable computation.*
- **GA7 (Composition).** Without gluing, nested mechanisms are as strong as their weakest level. *Status: corpus result (Gluing the Gates Prop 6.1), consistent with weakest-link reasoning.*

**One-sentence version, for the anthology:** *A mechanism cannot make cheating cost more than honest work unless the honest party knows something the cheat does not. Below that ceiling, adding checks shrinks the cheat's odds only when the checks are committed together, independent given the cheat's strategy, and cover the goal, and every check also costs the honest participant some chance of passing.*

---

## 6. Edits this implies (proposed, not made)

1. *Combination Proofs* Prop 3.1: restate as advantage ≤ ∏ εᵢ under commitment and conditional independence, and note that the cost form is withdrawn per *I&E* Thm 3.4. Replace the §1 definition with §5's.
2. *Proof of Coherence* §1.2: withdraw "capability-asymptotic" and "multiplicative, not additive" in the cost form. Keep "falsifiable."
3. *Combination Proofs* §4: drop the contrast with "secrecy-positive" cryptography (Kerckhoffs). Keep publicity-positivity as a claim about projections, already saturated by the v0.5 amendment.
4. *Key and Census* §I: replace "every sequence terminates in an integer" with GA6.
5. *Where We Stand* §4: move the multiplication claim from "deflated: still informal" to "corrected: probabilities, not costs."
6. Second anthology: GA1–GA7 fit the security papers (2, 4, 13, 15, 17) as a shared box, stated from first principles with the external references below and no first-anthology support.

---

## 7. References (all checked 14 Dec 2026)

1. C. A. E. Goodhart (1975). Problems of monetary management: the U.K. experience. *Papers in Monetary Economics*, Reserve Bank of Australia. Original: "any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes."
2. D. T. Campbell (1979). Assessing the impact of planned social change. *Evaluation and Program Planning* 2(1).
3. M. Strathern (1997). 'Improving ratings': audit in the British university system. *European Review* 5(3). Source of the common phrasing "when a measure becomes a target…"
4. D. Manheim and S. Garrabrant (2018). Categorizing variants of Goodhart's law. arXiv:1803.04585.
5. B. Holmström and P. Milgrom (1991). Multitask principal–agent analyses: incentive contracts, asset ownership, and job design. *Journal of Law, Economics, & Organization* 7 (special issue).
6. S. Zhuang and D. Hadfield-Menell (2020). Consequences of misaligned AI. *NeurIPS 2020*. arXiv:2102.03896.
7. J. Skalse, N. Howe, D. Krasheninnikov and D. Krueger (2022). Defining and characterizing reward gaming. *NeurIPS 2022*. arXiv:2209.13085.
8. L. Gao, J. Schulman and J. Hilton (2023). Scaling laws for reward model overoptimization. *ICML 2023*, PMLR 202. arXiv:2210.10760.
9. E.-M. El-Mhamdi and L.-N. Hoang (2024). On Goodhart's law, with an application to value alignment. arXiv:2410.09638.
10. J. Kleinberg and M. Raghavan (2019). How do classifiers induce agents to invest effort strategically? *ACM EC 2019*. arXiv:1807.05307.
11. J. Miller, S. Milli and M. Hardt (2020). Strategic classification is causal modeling in disguise. *ICML 2020*, PMLR 119.
12. R. Impagliazzo, R. Jaiswal and V. Kabanets (2007). Chernoff-type direct product theorems. *CRYPTO 2007*.
13. R. Raz (1998). A parallel repetition theorem. *SIAM Journal on Computing* 27(3).
14. A. Kerckhoffs (1883). La cryptographie militaire. *Journal des sciences militaires* IX.

Internal, cited for what they found and not as support: *Combination Proofs*, *Proof of Coherence*, *Key and Census*, *Sign and Work*, *Independent and Expensive*, *One's Own Anchor*, *A World with Memory*, *The Multiplicity Freedom*, *Gluing the Gates*, *Where We Stand*.
