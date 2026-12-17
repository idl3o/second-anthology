---
title: "One Person, One Key?, Reviewed"
subtitle: "Paper 4 checked against Measures That Hold: what each personhood check verifies, what bounds its price, and where it fails"
date: 2026-12-15
status: "review v0.1 · §6 edits approved by Sam and applied to paper 4 v0.3 on 15 Dec 2026 (rental ceiling is paper 4 Proposition 5; EUDI recheck pending after 24 Dec)"
code: second-anthology/code/sybil-review/review04.py (output.txt beside it)
reviews: second-anthology/papers/04-one-person-one-key.md (v0.2, 8 Dec 2026)
against: second-anthology/reviews/measures-that-hold.md (MTH, v0.2, 14 Dec 2026)
---

# One Person, One Key?, Reviewed

## 0. Summary

Paper 4 holds up. Its four propositions are correct as stated, its numbers reproduce, and its main judgement (every scheme sets a price on a fake and an error rate on real people) survives every check below. The review found no errors that need retracting. It found five places where *Measures That Hold* (MTH), written six days later, either sharpens a claim in paper 4 or exposes a gap:

1. **Rental puts a ceiling on every scheme, and the paper half-states it.** Paper 4 §4.5 says the price at which people sell their credentials is a ceiling on any scheme's Sybil cost. That is MTH's honest-route bound (Proposition 1) applied to identity, and it is the most important structural fact about personhood. It belongs in a proposition. Its consequence for combinations is missing: a rented person arrives with *all* their credentials, so stacking schemes does not stack against rental. Under rental, the all-of cost is min(Σ forge costs, R), not Σ forge costs (R2).
2. **Stamp scoring and k-of-K gates are the same object, and MTH explains why both fail.** A weighted score with a threshold is a threshold gate over heterogeneous checks. MTH Proposition 3 says threshold gates help only when the checks are interchangeable or drawn at random after commitment. Static identity credentials are neither, so the attacker buys the cheapest checks that clear the bar (R3). A random draw rescues the gate only if a failed draw costs the attacker the identity (R3).
3. **The independence assumption in the stamp model is load-bearing, in the direction the paper guessed.** With a latent factor of loading 0.7 on honest holdings, the honest pass rate at threshold 20 rises from 6% to 15%, and at threshold 5 it falls from 84% to 69% (R1). The attacker's cost is unchanged. The paper's qualitative claim stands, and its 6% figure should carry the caveat in numbers.
4. **"Missed duplicate" is not a random event when the duplicate is an attacker.** Paper 4 uses the honest false non-match rate as the rate at which duplicates slip through. An attacker controls the capture. Daugman's score normalisation, which correctly discounts comparisons over few bits, turns a deliberately occluded capture into a near-certain non-match: below about 290 compared bits, a median same-eye comparison fails at threshold 0.28 (R4). Deduplication security therefore rests on a minimum-quality gate that the paper does not mention, and that gate's failures fall on honest people too. This is MTH Proposition 5's point about adversarial tails, applied to biometrics.
5. **Personhood is three checks, and the taxonomy covers two.** *Humanity* (is a person present), *uniqueness* (is this their only identity) and *binding* (is that person the one acting now) fail differently. Paper 4's taxonomy treats humanity and uniqueness. Binding is where rental and coercion live, and only some schemes check it again after enrolment. Passport-chip schemes also have a uniqueness gap the paper names only in part: their nullifier is unique per *document*, so a person with several valid passports holds several identities (§4.5).

6. **Sam's framing places the asymptote (§4.7).** Veracity goes asymptotic against an attacker who tries to break the asymmetric advantage a new identity gets for free, such as forging a key. A Sybil attacker never breaks it. It claims the same free advantage again for each new identity. So binding can be asymptotic, uniqueness is capped by rental, and the hard remaining problem is humanity: telling bot signal from noise, against bots whose usefulness grows with the complexity that makes them hard to detect.

Status checks on paper 4's current-fact claims (§5) found nothing wrong. Human Passport has newer figures. The EU wallet deadline falls on 24 December 2026, nine days from this review, and needs a recheck before the paper is finalised.

---

## 1. What was checked

| Paper 4 claim | Section | Checked against |
|---|---|---|
| Proposition 1: honest rejection ≈ N × FMR | §4.1 | Arithmetic; Daugman's table; MTH Prop. 5 (adversarial tails) |
| Proposition 2: graph trust measures connection | §4.2 | SybilLimit's assumptions; MTH Prop. 6 (verification boundary) |
| Stamp scoring: cost rises, pass rate falls faster | §4.3 | MTH Props. 2c and 3; re-run with correlated holdings (R1) |
| Proposition 3: unlinkable is not anonymous | §4.4 | Arithmetic only; outside MTH's scope |
| Taxonomy; "buying real identities is a ceiling" | §4.5 | MTH Prop. 1 (honest-route bound); rental model (R2) |
| Proposition 4: all-of sums, any-of takes the minimum | §4.6 | MTH Props. 2b and 3; k-of-K and random draws (R3) |
| §2.2 reading of *Key and Census* | §2.2 | MTH §4.9 and Prop. 6 |
| Current facts (World, Self, Human Passport, EUDI, regulators) | §3 | Sources rechecked 15 Dec 2026 |

All new numbers come from `code/sybil-review/review04.py` (seed 15). The stamp and scheme parameters are paper 4's own illustrative values, reused unchanged so that the comparison is like for like.

## 2. Verdicts

| Claim | Verdict | Basis |
|---|---|---|
| Prop. 1 (scale) | **Holds** | Elementary and correctly derived; numbers reproduce. Its companion statement about missed duplicates is optimistic against attackers (§4.4). |
| Prop. 2 (connection, not honesty) | **Holds** | A clean instance of MTH Prop. 6: the protocol sees edges, and honesty lies outside what it sees. |
| Stamp scoring result | **Holds as modelled; the caveat needs numbers** | R1: correlation lifts high-threshold pass rates two- to fivefold and lowers low-threshold ones. |
| Prop. 3 (disclosure) | **Holds** | Not tested against MTH; nothing in MTH bears on it. |
| Taxonomy | **Holds; incomplete** | No binding column; document-level uniqueness for passport schemes (§4.5). |
| "Buying real identities is a ceiling" | **Holds; under-stated** | It is MTH Prop. 1. It should be a proposition, with its consequence for combinations (§4.1). |
| Prop. 4 (combination) | **Holds without rental; incomplete** | Matches MTH Prop. 2b. It omits k-of-K gates (MTH Prop. 3) and the cap from rental (§4.1, §4.2). |
| §2.2 on *Key and Census* | **Fair, could be sharper** | A key proves control of a number, not that a distinct person stands behind it (§4.6). |

## 3. What the paper gets right that MTH confirms

Three of paper 4's choices line up with MTH results that were derived independently.

- **Costs add.** Proposition 4 sums fake costs under all-of rather than multiplying them. MTH Proposition 2 shows that is the right form whenever checks can be satisfied separately, which is always true of identity credentials acquired one at a time. Paper 4 avoided the first anthology's product-of-costs error.
- **The gap, not the price.** Paper 4 always reports attacker cost next to honest exclusion. That is MTH's figure of merit, the gap between completeness and advantage.
- **Pluralism as any-of.** MTH notes that paper 4 reached the all-of/any-of choice from biometrics. The two papers agree that neither end escapes the trade-off.

## 4. Findings in detail

### 4.1 The rental ceiling, and why combinations do not stack against it

MTH Proposition 1: the attacker's cheapest cost of acceptance is at most its cost of taking the honest route. For identity, the honest route is to *be* a person with credentials. An attacker cannot become another person, but it can rent or buy one. The price R at which real people will hand over their credentials, or come and enrol on someone else's behalf, is therefore an upper bound on the cost of a fake identity under *any* scheme. The asymmetric access that personhood relies on, one body per person, survives only as long as people will not sell what their body gives them.

Paper 4 §4.5 says this in one sentence. It deserves a proposition, because it implies something the paper does not say. A rented person brings *every* credential they hold at once. Under rental, the all-of cost is not c₁ + … + c_k but min(c₁ + … + c_k, R), and the stamp score's cost is min(cheapest forge, R). R2 shows the effect on the stamp model. At an assumed R of $30, the attacker's cost stops rising at threshold 20. At R = $10 it stops at threshold 10, and every higher threshold removes honest users for no gain in security.

One market price has been reported: about $30 for a World ID credential, bought in China from people scanned in Cambodia and Africa (BlockBeats via The Block, May 2023) [3]. World's response was to let a person reclaim their World ID by being scanned again [3]. That is a *binding* defence (§4.5): it does not stop the sale, but it lets the seller take the identity back, which lowers its value to the buyer. Paper 4 §8 already lists a market study of credential prices as the evidence that would most change its conclusion. This review agrees, and the companion paper should attempt one.

*Status:* the ceiling is derived (MTH Prop. 1). The $30 figure is reported for one scheme, one period and one market. The R values in R2 are assumptions.

### 4.2 Stamp scores are threshold gates, and threshold gates need interchangeable checks

Paper 4 treats scored attestations (§4.3) and combinations of schemes (§4.6) as separate topics. They are the same object: a weighted sum of checks compared with a threshold. MTH Proposition 3 says a k-of-K threshold gate beats an all-of gate, with a gap that tends to one, *only if* the checks are equally hard for the attacker or are drawn at random after the attacker commits. Otherwise the attacker concentrates on the cheapest checks that reach the threshold.

Identity credentials violate both conditions. They differ in price by orders of magnitude (an email login against a biometric), and they are static: the attacker knows in advance what will be asked. R3 applies k-of-K to paper 4's four schemes. A 2-of-4 gate prices a fake at $24.20, the two cheapest schemes, and admits 61% of honest users. That sits between any-of ($10, 91%) and all-of ($114, 4%). It is another point on the same trade-off, not an escape from it.

R3 also tests the random-draw remedy. The verifier draws j schemes at random after the attacker commits to a credential set and requires all of them. If a failed draw is free to retry, the attacker holds the j cheapest and redraws until it gets them: holding the two cheapest passes a draw of 2 from 4 one time in six, so it needs about six tries. Random draws raise the attacker's cost only if a failed draw burns the identity, or if attempts are rate-limited per person. That condition is a protocol design choice, and it points the companion paper toward randomised re-verification with a penalty for failure.

*Status:* derived (MTH Prop. 3 applied); figures computed on paper 4's illustrative parameters.

### 4.3 The independence caveat, measured

Paper 4 §4.3 notes that its stamp model assumes independent holdings and that, if holdings are correlated, high-threshold pass rates would be higher. R1 measures this. A single latent factor with loading r is added to honest holdings, keeping each stamp's marginal rate unchanged:

| r | th 5 | th 10 | th 15 | th 20 | th 25 |
|---|---|---|---|---|---|
| 0.0 | 84.5% | 44.6% | 20.9% | 6.2% | 1.5% |
| 0.3 | 81.0% | 43.1% | 21.8% | 8.0% | 2.4% |
| 0.5 | 75.5% | 41.1% | 23.2% | 10.9% | 4.5% |
| 0.7 | 68.8% | 38.1% | 24.7% | 14.6% | 7.9% |

The paper's guess is right, and the effect is not small. Correlation also *lowers* pass rates at low thresholds, because the people who lack one cheap stamp tend to lack the others. This is MTH Proposition 2c seen from the honest side: correlation pulls an all-or-nothing outcome toward its single-check value. The paper's conclusion stands (every threshold that makes fakes cost more than a few dollars excludes most honest users), but the 6% figure should be quoted as "6 to 15 per cent depending on how correlated holdings are."

*Status:* measured in simulation, illustrative parameters.

### 4.4 Missed duplicates are chosen, not drawn

Paper 4 §4.1 uses Daugman's same-eye distribution for non-ideal imaging (mean Hamming distance 0.11, standard deviation 0.065) to compute how often a repeat enrolment is missed: about 0.45% at threshold 0.28. That is the rate for an honest person who enrols twice by accident. An attacker who enrols twice on purpose chooses how they present.

Daugman's matching rescales a raw Hamming distance by the number of bits actually compared, since eyelids, lashes and reflections mask part of the iris: HD_norm = 0.5 − (0.5 − HD_raw)·√(n/911) [1]. This is correct for honest data. A close match over few bits is weak evidence, and the formula pulls it toward 0.5, the distance between unrelated eyes. Against an attacker it does something else. By occluding most of the iris (half-closed eyes, a tilted head, a partial obstruction) the attacker lowers n, and the formula pushes their own genuine comparison above the threshold. R4:

| bits compared | mean HD_norm | missed at 0.28 | missed at 0.30 |
|---|---|---|---|
| 911 | 0.110 | 0.45% | 0.17% |
| 500 | 0.211 | 7.6% | 3.2% |
| 300 | 0.276 | 46% | 26% |
| 200 | 0.317 | 89% | 71% |

Below about 290 compared bits, a median same-eye comparison fails at 0.28. Requiring both eyes to match makes this worse, not better: under that rule the duplicate is missed if *either* eye falls short.

The defence is a minimum-bits or capture-quality gate at enrolment: refuse any capture with too little visible iris. Deployed systems have such gates, and this review does not claim any system lacks one. The point is that deduplication's Sybil resistance rests on that gate, an input the attacker controls, rather than on the error rates paper 4 analyses. The gate also has an honest cost. People whose captures are poor for reasons of age, eye conditions or eyelid shape fail to enrol. That is a further row of exclusion the taxonomy should carry. It is the same pattern MTH Proposition 5 describes: a measure that behaves well under honest noise can behave very differently when one participant chooses the noise. Paper 4 §9 declines presentation attacks. This finding is not a presentation attack (the eye is real) but a quality attack, and it bears directly on Proposition 1's companion claim.

*Status:* the formula is reported [1]; the miss rates are derived under paper 4's same-eye distribution, with the standard deviation scaled by the same factor. That scaling understates the spread, since the sampling variance of a raw distance rises as fewer bits are compared; the ~290-bit median figure does not depend on it, but the percentages in the table should be read as indicative (correction noted 15 Dec 2026 after the companion paper's audit). Whether a deployed gate closes the gap is not known from public sources: an open question, not a finding against any operator.

### 4.5 Three predicates, and the taxonomy's missing column

"Proof of personhood" bundles three predicates that fail in different ways:

- **Humanity**: a living person, not software, is behind this enrolment or this action. AI agents, deepfakes and injected camera feeds attack it. The World Economic Forum's 2026 report on deepfakes and identity verification documents face-swap and camera-injection tools aimed at remote KYC [6].
- **Uniqueness**: this person holds no other identity in the system. Scale attacks it (Proposition 1), and so do quality attacks (§4.4) and multiple documents. A passport-chip scheme's nullifier is unique per document, and one passport-based scheme's own design discussion says plainly that "if somebody has multiple valid passports, they can verify/register addresses with each of them," so it is "unique at the document level and not necessarily individual level" [4]. Paper 4 §3.4 says such schemes trust "the issuing state not to issue several documents to one person." The larger gap is several *states*: dual nationals hold several valid documents from different issuers, each honestly issued.
- **Binding**: the person who enrolled is the one acting now. Rental, sale and coercion attack it. A one-time enrolment cannot check it. Only re-verification at the moment of use can, and only for as long as the re-verification is itself not rentable.

Paper 4's taxonomy has a column for what each scheme treats as scarce, and its rows mix humanity and uniqueness. A binding column would show that most schemes check binding weakly or not at all after enrolment, and that the rental ceiling of §4.1 is a binding failure. This split organises the companion paper.

*Status:* the split is this review's proposal (judgement). The document-level uniqueness is reported for one scheme [4] and argued for the class.

### 4.6 The reading of *Key and Census*

Paper 4 §2.2 reports *Key and Census* §II fairly: under Sybil pressure every forgeable property is forged, so a Sybil-resistant mechanism ends up checking only the property it cannot forge, "which in a blockchain is possession of a key". It then frames proof of personhood as the attempt to make that property a person rather than a key. MTH §4.9 found *Key and Census* §I "trivial or false" on the measurement side. On the identity side, MTH Proposition 6 gives the same diagnosis. A signature check has zero slack for the goal "holds this key." It has full slack for the goal "is a distinct person," because distinctness lies outside what the protocol sees. The verification boundary for identity sits at enrolment, where a person and a key are first bound, and every scheme's real Sybil resistance lives there. A key is where the trust ends up, not where it comes from. Paper 4 §5.1 already says enrolment is "where cryptography has least purchase". One sentence in §2.2 joining the two would make the point explicit.

*Status:* derived from MTH Prop. 6.

### 4.7 Sam's framing: where veracity goes asymptotic, and where it does not

Sam's framing for this research line (15 Dec 2026) has three parts. First, veracity goes asymptotic when the threat tries to brute-force or solve the asymmetric advantage that a new identity is given freely. Second, the interesting Sybil problem is telling bot signal from noise. Third, a bot's usefulness is often related to its complexity, in the fullest sense. Read against the results above:

- **The first part is right, and it marks exactly where Sybil resistance is not asymptotic.** A new key comes with an asymmetric advantage at no cost: its holder signs in microseconds, and anyone else must do about 2^128 work to forge (MTH Prop. 1, the asymmetric-access case). An attacker who tries to *break* that advantage, by impersonating an existing identity, faces a cost that grows without bound in the security parameter. That is the one place in the identity picture where MTH's Goodhart-asymptotic definition is met at polynomial grade. A Sybil attacker never tries to break the advantage. It *claims* the same advantage for each new identity, because the advantage is given freely. So the asymptotic regime protects **binding** (no one can act as you) and does nothing for **uniqueness** (anyone can be many). Every personhood scheme is an attempt to stop handing out the advantage for free, by attaching it to something scarce at enrolment. Once that happens, the cost of a new identity is bounded by the rental ceiling (§4.1) rather than by any security parameter. *Status:* derived (MTH Props. 1 and 6).
- **The second part moves the problem to humanity, and makes it a detection problem.** If each new identity is cheap, the remaining question is whether its *behaviour* is a person's or a program's. That is a classification question with base rates, error tails and an adaptive adversary. MTH Props. 3 and 5 apply directly: the classifier is a measure under selection pressure, and an attacker who controls its own noise turns a well-behaved detector into a heavy-tailed one. Section 4.4's quality attack is a small biometric instance of the same thing. *Status:* framing (judgement); the companion paper will treat detection formally.
- **The third part says why detection has no clean end.** If a bot's usefulness rises with its complexity, then the bots worth running, and worth faking a person for, are the ones whose behaviour is hardest to tell from a person's. The detector's best signals are exactly what a useful bot gets better at. That predicts a frontier, not a fixed point: detection holds against cheap, simple bots and erodes against expensive, capable ones, at a cost that tracks the bot's capability rather than the designer's resource. It also raises a design question the series has not asked: whether a useful bot should be *excluded* at all, or instead *bound* to an accountable person, as the personhood-credential proposal suggests (Adler et al. 2024, paper 4 ref [14]). The bot-complexity research line is taking up what "complexity" should mean here. *Status:* conjecture, to be tested.

Put together, the framing gives the companion paper its spine. Binding can be made asymptotic, because breaking a key is hard. Uniqueness cannot, because new keys are free, and its price is capped by what real people will sell. Humanity is a signal-detection problem whose difficulty grows with the very capability that makes a bot worth deploying.

## 5. Current facts, rechecked 15 December 2026

| Claim in paper 4 | Now | Action |
|---|---|---|
| Human Passport ~2m users, >110 partners, >$200m protected (Feb 2025) | 2.18m+ verified accounts, 51.5m+ credentials, $512m+ capital protected, 150+ campaigns (snapshot 10 June 2026) [2] | Optional update; note that "verified account" means one verification, not a passing score [2] |
| World ~18m Orb-verified (April 2026) | No newer official figure found; Wikipedia gives ~15m at September 2025 [5] | Keep |
| Regulatory actions to November 2025 | No new national order against World found in 2026 in this check | Keep; recheck at finalisation |
| EUDI wallets due 24 Dec 2026; 24 of 27 late | Deadline in nine days; September 2026 count still the latest found | Recheck after 24 Dec |
| Self 8m users (July 2025) | Not rechecked beyond the original source | Keep |

## 6. Edits this implies (proposed, not made)

1. **New Proposition 5 (rental ceiling)** in §4.5: the cost of a fake identity under any scheme is at most the price R at which real people will hand over theirs. Add the corollary that all-of combinations cost min(Σcᵢ, R), and cite MTH Prop. 1.
2. **§4.3 caveat in numbers:** replace the independence sentence with the R1 range (6–15% at threshold 20), and note that low-threshold pass rates fall.
3. **§4.6:** add the k-of-K case and one sentence tying stamp scoring to it. Note that random draws help only if failure is costly (R3). Cite MTH Prop. 3.
4. **§4.1:** add a paragraph on quality attacks and the minimum-bits gate (§4.4), and soften "a missed repeat is a successful Sybil" to distinguish honest from adversarial misses. Add failure-to-enrol from quality gates to the biometric row of the taxonomy.
5. **§4.5 taxonomy:** add a binding column. Change the passport row's "forged or multiple documents" to name multiple *valid* documents across states.
6. **§2.2:** one sentence on the verification boundary at enrolment (§4.6).
7. **§3.3:** optionally update Human Passport figures [2].
8. **Claim status table:** add rows for the new proposition and the R1, R3 and R4 figures.
9. **Before finalising:** recheck the EUDI deadline outcome.

None of these changes paper 4's conclusion. Items 1, 4 and 5 strengthen it: the price of a fake is bounded by what real people will sell, and the strongest biometric check is only as strong as its capture-quality gate.

## 7. What the companion paper takes from this

The companion paper (next in this thread) will be organised by the three predicates of §4.5, read through Sam's framing (§4.7): binding is the asymptotic regime, uniqueness is capped by rental, and humanity is signal detection against bots whose usefulness grows with their complexity. It will treat four questions this review raises but does not answer: (a) a survey of reported credential rental and sale prices by scheme and country, the measured R; (b) whether randomised re-verification with a failure penalty can keep the gap open against rental, and how often it must happen; (c) humanity checks as signal detection against AI agents and camera injection, how detection error scales with bot capability, and the personhood-credential alternative of binding bots to people instead of excluding them (Adler et al.); (d) field evidence from airdrop Sybil filters (LayerZero, Linea) on what deployed filters catch and wrongly flag.

## 8. References (all checked 15 Dec 2026)

[1] Daugman, J. (2005). *Results from 200 billion iris cross-comparisons*. University of Cambridge Computer Laboratory Technical Report UCAM-CL-TR-635, eq. 2. https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-635.pdf

[2] Holonym Foundation (2026). *Holonym Foundation Quarterly Update: Q2 2026*. 10 July 2026. https://www.human.tech/blog/holonym-foundation-quarterly-update-q2-2026

[3] The Block (2023). *Sam Altman's Worldcoin rolls out fresh measures to combat black market*. 18 May 2023 (reporting BlockBeats). https://www.theblock.co/post/231433/worldcoin-iris-black-market

[4] ytanaka6174 (2026). *Sigil: Address Verification with Passport – good or bad idea?* Ethereum Magicians forum, 3 June 2026. https://ethereum-magicians.org/t/sigil-address-verification-with-passport-good-or-bad-idea/28689

[5] Wikipedia. *World (blockchain)*. Accessed 15 December 2026. https://en.wikipedia.org/wiki/World_(blockchain)

[6] World Economic Forum (2026). *Unmasking Cybercrime: Strengthening Digital Identity Verification against Deepfakes*. https://reports.weforum.org/docs/WEF_Unmasking_Cybercrime_Strengthening_Digital_Identity_Verification_against_Deepfakes_2026.pdf

Internal: paper 4, `papers/04-one-person-one-key.md`; *Measures That Hold*, `reviews/measures-that-hold.md`; *Key and Census*, `dov-papers/key-and-census.md` §II.
