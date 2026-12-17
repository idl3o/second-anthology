---
title: "What a Personhood Check Verifies"
subtitle: "Binding, uniqueness and humanity: where Sybil resistance can grow without bound, where it is capped, and where it becomes a contest of detection"
series: "The Second Anthology · companion paper S1 (to paper 4)"
version: "v0.4 (draft)"
date: 2026-12-15
kind: "Original investigation (six models computed on stated parameters, and an analysis of published flag rates from deployed Sybil filters), with a literature synthesis on personhood, credential markets and bot detection"
code: second-anthology/code/sybil-identity/sybil.py (output.txt beside it)
---

# What a Personhood Check Verifies

*Binding, uniqueness and humanity: where Sybil resistance can grow without bound, where it is capped, and where it becomes a contest of detection*

The Second Anthology · Companion paper S1 · v0.4 draft · 15 December 2026

---

## Abstract

Systems that want to treat people equally online (one person one vote, a fair airdrop, a matching subsidy, a basic income) need to know how many people stand behind a set of accounts. The checks built for this are usually called "proof of personhood", but they verify three different things that fail in different ways. *Binding*: the person acting now is the one who enrolled. *Uniqueness*: this person holds no other identity in the system. *Humanity*: a person, not a program, is acting at all. This paper separates the three and asks of each how far a designer's spending can push it. It finds three regimes. Binding can be made as strong as the designer likes, because impersonating an existing key costs about 2^λ operations in a security parameter λ. That protection does nothing against Sybils: a Sybil attacker never breaks anyone's key, it simply claims a new one, and each new key comes with the same advantage for free. Uniqueness is capped. By a bound shown in a companion paper, no scheme can make an identity the attacker does not own cost more than renting a real person's, and a rented person brings every credential they hold at once, so stacking schemes does not stack against rental. Reported prices for real identity bundles run from about $20 to $100 by country (January 2026) and about $30 for a biometric credential (2023). Rental transfers identities rather than multiplying them beyond the population, so the cap turns the Sybil problem partly into a market for real people's participation. Two designs push against the cap. Secret revocation, where a seller can take back a sold identity without the buyer noticing, cuts what a sale can fetch to the share of sellers who never defect, though only for uses whose payoff the buyer cannot check on delivery, such as votes. Randomised checks raise the cost of an identity from $24 to $108 in an illustrative model, but only if a failed check costs the identity, and that penalty cuts the honest pass rate from 61 to 20 per cent. Repeated re-verification alone cannot beat rental, because it raises honest and rented costs in the same proportion. Humanity is a detection problem, and as bots improve it reaches a hard limit: for any detector, the area under its ROC curve is at most ½ + TV − TV²/2, where TV is the total variation distance between human and bot behaviour. At a modest separation, catching 90 per cent of bots means wrongly flagging 61 per cent of humans. Published airdrop filters show the same pressure: one Gitcoin round flagged at least 14 to 21 per cent of honest users. What survives is detection across accounts, since a Sybil operator's signal is the correlation among its identities. Hiding that signal requires each account's residual correlation to fall as 1/N in the group size N. That makes the operator's cost superlinear in N when decorrelation gets steadily harder, and caps group size outright when some shared component cannot be removed. Nothing examined makes the price of a fake exponential in anything that bears on Sybils. The paper concludes that the asymptotic regime exists only for binding. Uniqueness is a price set by what people will sell. Per-account humanity checks erode on appearance, which camouflage closes cheaply, but not on usefulness: a companion paper shows that a bot more useful per account than a person, in a way the public record shows, is caught by a test on mean payoff whose error falls exponentially with observations. Capable bots therefore hide only by being no more useful per account than people, by earning off the record, or by rotating identities, and the last ties humanity back to the price of uniqueness. This suggests binding useful bots to accountable people rather than trying to exclude them.

## Plain-language summary

"Prove you are a person" can mean three things. That you are the same person who signed up. That you have signed up only once. Or that you are a person at all, not a bot. These need different tools, and they fail differently.

The first can be made very strong with cryptography: stealing someone's account by guessing their key is hopeless. But that does nothing to stop one person making many accounts, because every new account gets its own unguessable key for free.

The second always has a price ceiling, because a fake account never needs to cost more than paying a real person for theirs. Some designs make such deals unreliable, which lowers what buyers will pay.

The third gets harder as bots get better. Once bots behave almost like people, any test that catches most bots also turns away most people. But a bot that earns more than a person through one account shows it in its results, and that can be caught. What still works is spotting many accounts that act together.

## 1. The question

A blockchain identifies participants by keys, and anyone can make as many keys as they like. Paper 4 of this series surveyed the schemes that try to tie keys to people: social graphs, pseudonym parties, scored attestations, passport chips with zero-knowledge proofs, iris biometrics and national identity systems. It concluded that each scheme sets a price on a fake identity and an error rate on real people, and that none makes fakes impossible.

That conclusion leaves a sharper question open, which this paper takes up. A companion paper, *Measures That Hold* (MTH), asked when a check can keep improving as its designer spends more: more checks, larger keys, more observations. It defined a family of checks as *Goodhart-asymptotic* when an attacker within a budget is accepted with probability tending to zero as the designer's resource grows, while honest participants keep passing. It found that this is possible only where the honest party has *asymmetric access*, something the attacker cannot get at the same price.

So: **which parts of personhood admit that kind of improvement, which are capped, and what sets the cap?** The answer depends on splitting "personhood" into the three predicates it bundles. The paper's framing follows a suggestion from the project's author: verification becomes asymptotically reliable when the threat must break the asymmetric advantage a new identity is given freely, and the hard Sybil problem is telling bot signal from noise.

## 2. Background

### 2.1 Terms

A *Sybil attack* is one party presenting many identities to a system that treats identities as independent; the term and the first impossibility result are Douceur's [1]. *Sybil resistance* is any mechanism that makes such attacks costly. *Proof of personhood* is the aim of establishing that each account is controlled by a distinct real person, ideally without revealing which person [21].

*Enrolment* is the moment at which a person and a credential are first bound: an iris scan, a passport read, a vouching ceremony. *Re-verification* is any later check that the credential's holder is still the enrolled person.

A *security parameter* λ is the number that sets a cryptographic scheme's strength: the best known attack on a well-chosen 128-bit scheme takes about 2^128 operations. A *nullifier* is a value derived from a credential and an application identifier, giving each person one pseudonym per application.

*Completeness* is the probability that an honest participant passes a check. *Advantage* is the highest probability that an attacker within a stated budget passes without being what the check is meant to admit. The *gap* is completeness minus advantage; MTH argues it is the right figure of merit for a deployed check.

Three results from the companion paper *Measures That Hold* (MTH) are used below, and each is restated where it is used. The *honest-route bound*: since an attacker can always take the honest route, no check can make acceptance cost the attacker more than that route costs it; a larger ratio needs *asymmetric access*, something the honest party has that the attacker cannot get at the same price. The *threshold-gate result*: requiring k of K checks, rather than all K, keeps honest participants passing while an attacker's chance still falls exponentially in K, but only if no subset of checks is easier for the attacker. The *verification boundary*: a protocol can check exactly what it can see, and slack between a measure and a goal lives in whatever part of the goal lies outside. MTH calls a family of checks *Goodhart-asymptotic* when an attacker within a budget is accepted with probability tending to zero as the designer's resource grows, while honest participants keep passing; it speaks of *polynomial grade* when the attacker's budget may be any polynomial in the resource, the standard of cryptographic security.

A *detector* assigns each account a score and flags accounts above a threshold. Its *false positive rate* is the share of honest accounts flagged; its *precision* is the share of flagged accounts that are really fake. The *ROC curve* plots true positives against false positives as the threshold moves, and the *AUROC* is the area under it: 1 for a perfect detector, ½ for a coin toss. The *total variation distance* TV between two distributions is the largest difference in probability they assign to any event: 0 if identical, 1 if they never overlap.

### 2.2 Three predicates

The paper's organising claim is that every personhood check verifies some mix of three predicates.

- **Binding**: *the person acting now is the person who enrolled.* Attacked by theft, impersonation, rental, sale and coercion.
- **Uniqueness**: *this person holds no other identity in the system.* Attacked by re-enrolment, multiple documents, purchased identities and, at scale, by the arithmetic of matching errors.
- **Humanity**: *a person, not a program, is acting.* Attacked by bots, AI agents, deepfakes and injected camera feeds.

The predicates are independent. A system can be strong on one and weak on another. A hardware key bound to a person proves binding perfectly and says nothing about uniqueness. A biometric register proves uniqueness at enrolment and says nothing, by itself, about who is holding the phone a year later. A CAPTCHA tests humanity at one moment and says nothing about whether the same human solved a thousand others.

### 2.3 First principles

The series asks seven first-principles questions of each subject (set out in paper 1). Two carry this paper. *What is scarce, and who decides?* Each predicate rests on a different scarcity: a secret for binding, a body or a document for uniqueness, a capability that machines lack for humanity. *Who must trust whom?* Douceur's result [1] says uniqueness needs an authority somewhere; the paper asks what the authority's check can and cannot be pushed to.

## 3. State of the art

### 3.1 Uniqueness: Douceur and after

Douceur (2002) showed that without a logically central authority certifying identities, Sybil attacks are always possible except under unrealistic assumptions of resource parity and coordination [1]. The defences since then can be read as a list of authorities people accept. Social-graph defences such as SybilLimit bound accepted Sybils to O(log n) per *attack edge*, a link from the honest network into the Sybil region, provided the honest network mixes fast [2]. Pseudonym parties rely on a person being in one place at one time [22]. Borge and colleagues proposed proof of personhood as a basis for cryptocurrency [21]. Biometric registers match every new enrolment against everyone enrolled, and paper 4 showed that the chance of wrongly flagging a new honest person grows with the size of the register.

The most recent general proposal is *personhood credentials* (Adler et al. 2024, 32 authors): credentials issued at most one per eligible person by trusted institutions, used through pseudonyms that neither issuers nor services can link, and explicitly not required to be biometric [3]. The proposal's motivation is humanity, telling people from AI online, but its mechanism is uniqueness at issuance plus binding at use.

### 3.2 Binding: keys, rental and collusion

Binding against *theft* is the home ground of cryptography: a signature scheme whose forging problem takes about 2^λ operations makes impersonation hopeless at λ = 128. Binding against *willing transfer* is harder, because the holder cooperates with the attacker. Buterin's 2023 assessment of biometric proof of personhood named the problem directly. A credential can be rented or sold, and no amount of enrolment rigour prevents a real person from handing over what they have [4].

The best-known design against willing transfer comes from voting. Minimal anti-collusion infrastructure (MACI), proposed by Buterin in 2019, lets a voter change their key at any time through an encrypted message to an operator. A voter can show a briber their vote on chain, but "they have no way of proving that they did not send an earlier transaction that switched the key", so the briber cannot know the vote counted [5]. The same idea applies to identity: if a seller can secretly take a sold identity back, a buyer cannot rely on what they bought. World adopted a version of it in 2023 after reports that its credentials were being sold. It said users could reclaim their World ID by being scanned by an Orb a second time, and that this made credentials harder to sell [7].

### 3.3 Markets for real identities

Credential markets are documented, though thinly. In May 2023 the Chinese outlet BlockBeats, reported by The Block, found World credentials from people scanned in Cambodia and Africa being bought in China for as little as $30. World described the problem as confined to "a few hundred instances" [7]. In January 2026 the anti-money-laundering firm AMLTRIX surveyed 25 dark-web markets and forums and reported "full identity package" listings (an ID scan, a matching selfie and personal data) at $45–$100 for the United States, $30–$35 for the UK and $20–$30 for Australian, Russian or French identities. Already-verified crypto exchange accounts sold for $200–$400 [8]. These are prices for identities usable against *document-and-selfie* checks, and for accounts already past a platform's checks. They are not prices for renting a person to attend a biometric enrolment, which no source found here measures.

### 3.4 Humanity: from CAPTCHAs to the Turing test

Von Ahn, Blum, Hopper and Langford (2003) defined the CAPTCHA as a test most humans pass and current programs fail, grounded in a hard AI problem, and observed that either the test holds or an AI problem has been solved [10]. Two decades later, Searles and colleagues (USENIX Security 2023) measured 1,400 people solving 14,000 CAPTCHAs and compared them with bot results in the literature. Bots matched or beat humans on every type with data. Human accuracy ranged from 50 to 85 per cent; bot accuracy from 85 to 100 per cent, mostly above 96 [11].

Conversational tests have followed. In a pre-registered three-party Turing test, Jones and Bergen (2025) had participants talk for five minutes simultaneously with a human and an AI, then judge which was human. GPT-4.5, prompted to adopt a humanlike persona, was judged human 73 per cent of the time, more often than the real humans it was paired with. LLaMa-3.1 was judged human 56 per cent of the time [12].

Camera-based liveness, the humanity check inside most remote identity verification, faces injected and face-swapped video. A World Economic Forum report (January 2026) reviewed 17 face-swap and 8 camera-injection tools. It found 5 with genuine real-time swapping, 3 of those with a virtual-camera path into a verification flow, and injection tools priced from free to about $3,000. It relies on the tools' own documentation rather than testing them, and cites the vendor iProov's figure of a 783 per cent rise in injection attacks in 2024 [9].

### 3.5 Detection under base rates and adaptation

Two results bound any humanity detector. Axelsson (2000) showed for intrusion detection that when the events to be caught are rare, the false alarm rate, not the detection rate, limits usefulness. With intrusions at about 2 in 100,000 events, a false alarm rate of 10⁻³ means only about 2 per cent of alarms are real [14]. Sadasivan and colleagues proved that for distinguishing AI-generated from human text, the AUROC of any detector satisfies AUROC ≤ ½ + TV − TV²/2, where TV is the total variation distance between the machine and human distributions [13]. The bound is not specific to text: it holds for any two distributions and any detector, so it applies to behaviour as well.

Strategic classification studies classifiers whose subjects change their features to pass. Hardt, Megiddo, Papadimitriou and Wootters (2016) model a contest in which the classifier commits and the subject responds at a cost [15]. Kleinberg and Raghavan (2019) ask when a rule makes genuine improvement the best response rather than gaming [23]. A bot operator is such a subject, with the extra freedom to change what kind of agent it is.

### 3.6 Field evidence from airdrops and grants

Deployed Sybil filters publish flag counts more often than error rates. Gitcoin's 14th grants round (2022) flagged 35.8 per cent of its users against an estimated Sybil incidence of 22.1 ± 3 per cent, and its own brief called the process over-flagging [16]. LayerZero's 2024 airdrop first flagged over 2 million addresses, then narrowed the list to 803,093 through refined criteria, self-reports and analysis by outside firms, with a bounty for reports [17]. Linea, working with the analytics firm Nansen, filtered 516,960 of 1,297,203 eligible addresses in January 2025 and offered an appeal process [18]. Human Passport, the scored-attestation system descended from Gitcoin Passport, reported 2.18 million verified accounts and 51.5 million credentials issued as of June 2026. It counts an account as verified after one verification, not after passing a project's threshold [20].

### 3.7 What is missing

The literature treats the three predicates together under "personhood", measures detector accuracy on fixed populations rather than against adaptive bots, and has almost no data on what renting a real person costs at enrolment. It also lacks a general account of which personhood properties can improve without bound and which cannot. Sections 4.1 to 4.6 address the last gap. Section 4.7 uses published flag rates to put lower bounds on deployed error.

## 4. Investigation

The computations use `code/sybil-identity/sybil.py`; its output is `output.txt` beside it. Section numbers S1 to S6 refer to that output. Where a result reuses a parameter set from paper 4, the paper says so.

### 4.1 Binding is the asymptotic regime, and it does not touch Sybils

A designer protecting binding against theft can choose the security parameter λ. An attacker who wants to act as an existing identity without its holder's help must forge a signature, which for a well-chosen scheme takes about 2^λ operations (S1: 1.8 × 10¹⁹ at λ = 64, 3.4 × 10³⁸ at λ = 128). The honest holder signs in microseconds. The forging-to-signing cost ratio grows without bound in λ: the honest cost stays polynomial in λ while the attacker's grows exponentially. That is MTH's Goodhart-asymptotic case at polynomial grade, the only one in this paper.

**Proposition 1 (two regimes).** Against impersonation without the holder's cooperation, the attacker's cost grows as 2^λ in the designer's security parameter. Against Sybil creation, the attacker's cost per extra identity does not depend on λ at all: it is the cost of enrolling one more identity.

*Derivation.* Impersonation requires producing a valid signature under someone else's key, the forging problem. A new identity requires generating a fresh key pair, which costs the same as the honest holder's, and passing enrolment. Nothing in the second involves the first's hard problem. ∎

The proposition states the framing of §1 precisely. Verification goes asymptotic when the threat must break an asymmetric advantage, here the holder's secret. A Sybil attacker never needs to break it, because a fresh key comes with the same advantage at no cost. Every personhood scheme is an attempt to stop handing out that advantage freely: to make the key worth something only once it has been tied, at enrolment, to something scarce. From then on, Sybil resistance is the strength of that tie, and the tie lives outside the cryptography. In MTH's terms it lies across the *verification boundary*: the protocol sees the key, and the person behind it is outside what it sees.

Binding against *willing transfer* is a different matter. Once the holder cooperates, the attacker does not need to forge anything. The holder signs on its behalf or hands over the key. Proposition 1 covers theft only. Rental and sale belong to the next section.

*Status:* derived.

### 4.2 Uniqueness is capped by what people will sell

MTH's first proposition, the *honest-route bound*, says an attacker's cheapest cost of being accepted is at most its cost of taking the honest route, because that route is always open to it. For personhood the honest route is to be a person with credentials. An attacker cannot become another person, but it can pay one.

**Proposition 2 (rental ceiling).** Let R be the lowest price at which a real person will lend or sell their participation in a scheme: their credentials, or their presence at enrolment. Then an identity the attacker does not own costs it at most R under any scheme. If an application requires all of several schemes with forge costs c₁, …, c_k, that cost is at most min(c₁ + … + c_k, R), because a rented person brings every credential they hold at once.

*Derivation.* The first part is MTH Proposition 1 with the honest route bought. For the second, a person who holds all k credentials, rented once, passes all k checks. ∎

Two refinements keep the proposition honest. First, a rented identity is a real person's one identity, transferred; renting does not create identities beyond the population. What it breaks is the *point* of uniqueness, one person one share, by moving shares from people to whoever pays. Second, R is not a constant but a supply curve. In a use that gives one share per person, a seller gives up their own share, so R is at least what that share is worth to them; in uses that most eligible people never claim (most airdrops, most grant rounds), the seller gives up nothing and R can be very low. An attacker who wants many identities walks up the curve, buying from the cheapest sellers first. Proposition 2 bounds the price of one identity, not the number an attacker can assemble, which is limited by the pool of willing sellers.

The second part of the proposition changes how stacking should be read. Paper 4 showed that requiring all of several credentials adds their forge costs while multiplying honest exclusion. Proposition 2 adds that past the point where Σcᵢ exceeds R, further stacking adds nothing against an attacker who rents, while it keeps excluding honest people who lack one of the credentials. The review of paper 4 (*One Person, One Key?, Reviewed*, §4.1; computation `code/sybil-review/review04.py`, R2) applied this to paper 4's stamp-scoring model, in which eight attestations (a phone number, social accounts, wallet history, a document check, a biometric and others) carry points and an application sets a pass mark. At an assumed R of $30, the attacker's cost stops rising at a score threshold of 20, and every higher threshold removes honest users for no security gain.

What is R? The reported figures (§3.3) put the price of a document-and-selfie identity bundle at $20–$100 depending on the country, of an already-verified exchange account at $200–$400 (both January 2026) [8], and of a World credential at about $30 (May 2023) [7]. The values that identities unlock range just as widely. Paper 23 of this series estimated that an extra identity in a capped quadratic-funding round (a grants mechanism whose subsidy rewards the number of donors) can be worth tens of dollars in matching. A basic income of $10 a month, paper 4's example, pays $120 a year. A contested governance vote can be worth far more. Wherever the value of an identity exceeds R, Proposition 2 says no enrolment rigour will make faking unprofitable, because the attacker never needs to beat the enrolment.

The ceiling also explains a pattern in where markets form. R is lowest where incomes are lowest and enrolment pays a reward. The 2023 World credentials were scanned in Cambodia and Africa and bought in China, where enrolment was not open [7]. Kenya's High Court found consent obtained with crypto incentives invalid in May 2025 [25]. A scheme that pays people to enrol is, among other things, setting a floor under what they will later accept for the credential.

*Status:* the bound is derived. The prices are reported, from secondary sources, for specific periods and markets. No measured R for renting presence at a biometric enrolment was found.

### 4.3 Secret revocation lowers what a sale can fetch

Proposition 2 is a ceiling. The designer cannot raise it, but can try to make sales worth less to buyers. MACI's insight is that a sale is only worth what the buyer can verify [5]. If the seller can take back a sold identity at any time, at a cost k, and the buyer cannot tell whether that has happened, the buyer is buying a promise.

**Proposition 3 (unverifiable sale).** Suppose an identity is worth V to whoever controls it at the moment of use. A seller can revoke it secretly at cost k, and buyers cannot detect revocation or tell sellers apart. Let h be the share of sellers who never revoke whatever the gain. If k < V, the most a buyer will pay is h·V. If k ≥ V, the sale carries up to V (a seller indifferent at k = V is assumed not to revoke).

*Derivation.* A seller who revokes gains V (it can use or resell the identity) and pays k, so a seller who maximises payoff revokes whenever V > k. Undetectable revocation means a seller's history carries no information, so no reputation forms and buyers face the population share h. A risk-neutral buyer pays at most the expected value h·V. ∎

S2 gives the numbers for V = $100: a sale fetches nothing when revocation is free and every seller would revoke, $30 when 30 per cent of sellers are honest by temperament, and the full $100 only when revocation costs more than the identity is worth. The design lessons follow directly. Revocation should be cheap for the holder and invisible to anyone else. World's re-scan-to-reclaim [7] is cheap only if Orbs are nearby, and it is visible, because the buyer's credential stops working. A buyer who sees that can blacklist the seller, so reputations can form. The proposition also marks its own limits. Sales where the buyer keeps physical control (holds the phone, accompanies the seller, holds the seller's documents) defeat secret revocation. So does coercion, where the "seller" has no choice. Proposition 3 changes the economics of voluntary markets, not of coerced or custodial ones.

It has a further limit, set by what the buyer can observe. Secret revocation works for MACI because a bribed vote's effect cannot be checked. Where the payoff is visible, as with an airdrop claim, a basic-income payment or a matching grant that lands on chain, the buyer can pay *on delivery*: after the claim settles, or period by period. The risk of revocation then moves to the seller, and h·V no longer binds. Proposition 3 therefore protects uses whose outcome is secret (ballots, private attestations) and is weak for the funding uses that motivate most personhood schemes.

*Status:* derived; the parameter values in S2 are illustrative.

### 4.4 Re-verification cannot outrun rental on its own

An obvious response to rental is to check binding again: require the enrolled person to re-verify often, so that a renter must keep a real person on call. S3 models this. Let f be the number of checks per period, c_h the honest person's cost per check (time, travel), π the premium a real person demands to lend themselves for each check, v the value of an identity per period to the attacker, and b the honest burden a scheme can impose before people leave.

**Proposition 4 (re-verification window).** Rental is unprofitable when f(c_h + π) > v, and the honest burden is acceptable when f·c_h ≤ b. A frequency satisfying both exists if and only if π > c_h(v/b − 1). At every frequency the ratio of the renter's cost to the honest cost is (c_h + π)/c_h.

*Derivation.* Rearranging the two inequalities gives v/(c_h + π) < f ≤ b/c_h, which is non-empty exactly when the stated condition holds. The ratio does not involve f. (Treating f as continuous; with whole checks per period the window must contain an integer, which tightens the condition.) ∎

The result is MTH's honest-route bound in a new form. Re-verifying more often scales the honest and the rented cost together, so it cannot open a gap the premium does not already provide. What frequency can do is lift the absolute cost of a rented identity above its value, provided honest people will tolerate the burden. With c_h = $2 and b = $6 a period (illustrative), an identity worth $10 a period is defended by any premium above $1.33, an identity worth $30 needs a premium above $8, and one worth $100 needs more than $31 per check (S3). High-value uses therefore need a premium that comes from somewhere other than inconvenience: legal penalties for lending one's identity, social stigma, or Proposition 3's unreliability. Frequent re-verification is a multiplier on those, not a substitute for them.

*Status:* derived; parameters illustrative.

### 4.5 Random checks help only if failure costs something

MTH's threshold-gate result says a k-of-K check beats an all-of-K check, with a gap tending to one as K grows, but only if the checks are equally hard for the attacker or are drawn at random *after* the attacker commits. Identity credentials are neither: they differ in cost by orders of magnitude and are known in advance. The review of paper 4 showed that a static 2-of-4 gate over paper 4's four illustrative schemes (passport proof $30 and 55 per cent of honest users, biometric $60 and 30 per cent, social vouching $10 and 50 per cent, stamp score $14.20 and 44 per cent) prices a fake at the two cheapest, $24.20.

Random draws change this only under one condition. S4 compares designs on the same parameters.

| design | attacker cost per identity | honest pass |
|---|---|---|
| any one of four | $10.0 | 91.2% |
| static 2 of 4 | $24.2 | 60.9% |
| all four | $114.2 | 3.6% |
| draw 2 of 4 at random, free retries | $24.2 | 60.9% |
| draw 2 of 4 at random, failure burns the identity | $108.4 | 19.7% |

**Proposition 5 (random draws need a burn).** If the verifier draws j of K checks at random after the attacker commits, and the attacker may redraw freely, the attacker's cost is the cost of the j cheapest checks: randomisation adds nothing. If a failed draw forfeits the identity, the attacker's cost per accepted identity is minₘ C(m)·(K choose j)/(m choose j), where C(m) is the cost of the m cheapest checks.

*Derivation.* With free redraws, holding the j cheapest passes with positive probability per draw, so the attacker redraws until it does; an honest person holding any j credentials does the same, so honest completeness equals the static j-of-K gate's. With a burn, an attacker holding the m cheapest checks passes a draw with probability (m choose j)/(K choose j) and must re-buy on failure, so its expected cost per success is the quotient, minimised over m. ∎

With a burn, a random draw of 2 from 4 prices an identity at $108.40, close to the all-four cost of $114.20, while admitting 19.7 per cent of honest users against 3.6 per cent. That moves the trade-off rather than escaping it, and its price is real: against the free-retry version, the burn takes honest completeness from 60.9 to 19.7 per cent. The burn falls on honest people too. An honest person who holds two of the four credentials and is asked for the other two loses their identity unless the scheme can tell them apart from an attacker, which is the problem it set out to solve. Rate-limiting attempts per enrolled person is a softer version of the same lever. Proposition 5 does not touch Proposition 2: a rented person who holds all four credentials passes every draw.

*Status:* derived; measured on paper 4's illustrative parameters.

### 4.6 Humanity is detection, and detection meets a limit

When identities are cheap, the remaining Sybil question is whether an account's *behaviour* comes from a person or a program. That is signal detection, in the framing of §1: telling bot signal from noise. S5 models it in the simplest form: a behavioural score distributed N(0, 1) for humans and N(d, 1) for bots, where d measures how far apart they are. For this pair TV = 2Φ(d/2) − 1, where Φ is the standard normal distribution function, and the best detector's AUROC is Φ(d/√2).

**Proposition 6 (detection limit).** For any detector of bots, AUROC ≤ ½ + TV − TV²/2 [13]. As bot behaviour approaches human behaviour (TV → 0), any threshold that catches a share q of bots also flags about a share q of humans. At a bot share s among accounts and a false positive rate α, the precision of the flags is q·s / (q·s + α(1 − s)).

*Derivation.* The first statement is Sadasivan et al.'s Theorem 1. The second follows from the definition of TV: for any flagging rule A, the share of bots flagged and the share of humans flagged differ by at most TV, so a rule catching a share q of bots flags at least q − TV of humans. The third is Bayes's rule, as in Axelsson [14]. ∎

S5 gives the numbers with the threshold set to catch 90 per cent of bots:

| separation d | TV | humans flagged | precision at 1% bots | at 10% bots | at 50% bots |
|---|---|---|---|---|---|
| 4.0 | 0.95 | 0.3% | 73% | 97% | 99.6% |
| 3.0 | 0.87 | 4.3% | 18% | 70% | 96% |
| 2.0 | 0.68 | 24% | 3.7% | 30% | 79% |
| 1.0 | 0.38 | 61% | 1.5% | 14% | 60% |
| 0.5 | 0.20 | 78% | 1.1% | 11% | 54% |

Two lessons follow. First, the limit arrives quickly. At d = 2, a separation most classifiers would call good (AUROC 0.92), catching 90 per cent of bots flags a quarter of humans. Second, the base rate decides what a flag means. Where bots are rare, most flags are wrong even at strong separation, which is Axelsson's result transferred from intrusions to Sybils.

The adaptive case is where the framing's third part enters. A bot operator can spend to make its bots more human. S5 assumes, for illustration, that separation falls as d(s) = 3·e^(−s/5) with spend s in dollars per account. Then $5 per account raises the share of humans flagged at 90 per cent bot catch from 4 to 57 per cent, and $20 raises it to 89 per cent. The functional form is an assumption. What does not depend on it is the direction: whatever detection uses as signal is exactly what a better bot learns to imitate. Searles and colleagues' CAPTCHA data [11] and Jones and Bergen's Turing test [12] are the field form of the same movement, with d already near zero for the tasks they measured.

*Status:* the bound is established [13]; the second statement is derived; the base-rate arithmetic is established [14]; the Gaussian figures are derived on an illustrative model; the adaptive form is assumed.

Proposition 6 concerns one account observed once. Two kinds of aggregation escape it, and the second is where Sybil detection actually lives. Observing one account many times raises TV toward 1 unless the bot's behaviour matches human behaviour sample by sample, and Sadasivan et al. note the same for text. More important, a Sybil operator's signal is not any one account's inhumanity but the *correlation among its accounts*: shared funding sources, timing, transaction clusters, the features airdrop filters use (§4.7). Over the joint behaviour of N accounts, an operator whose accounts are individually human-like but coordinated is far from N independent humans. To close that gap it must make each account independently plausible, which multiplies its cost by N, or run fewer accounts. This is the sense in which the Sybil problem is telling signal from noise: the signal is coordination, and hiding it is a cost the operator pays per identity. That cost competes with capability. A more capable bot is more useful but no cheaper to make independent, so the operator trades scale against capability.

*Status:* judgement, consistent with [13] and with deployed filters' features [17], [18].

*Appearance and usefulness are different channels.* Proposition 6 bounds detection on whatever features the detector sees, and as stated it is silent about which features those are. The companion paper *What a Bot Is For* (G2) separates two kinds [26]. On *appearance* features (timing, phrasing, background activity), camouflage is cheap: in its simulation, a detector trained on one bot missed a camouflaged bot that earned 3.8 times a person, while an adaptive detector caught every variant except an exact copy of a person. On the *usefulness* channel, the payoff a bot earns, camouflage costs the usefulness itself. G2's Proposition 4: if each opportunity gives a payoff in [0, R] computable from the public record, and a bot earns Δ more per opportunity than a person's mean μ_H, then the test "flag if the mean payoff over n opportunities exceeds μ_H + Δ/2" needs to know only μ_H, and its false positive and miss rates are each at most exp(−nΔ²/(2R²)) [26]. On a blockchain, captures, transfers and fees are public, so the condition usually holds. This is where "veracity goes asymptotic" applies to humanity: the detector's resource is observations per identity, and its error falls exponentially in them.

G2 names three ways out, and each connects to this paper. A bot can have no edge per account (Δ → 0), and then it is useful only in numbers: a farm, whose signal lies in what its accounts share (§4.9). It can earn off the record, through influence or off-chain payoffs, which the test cannot see. Or it can rotate identities before evidence builds up. G2's Proposition 5 shows that if a new identity costs c, a bot choosing its edge keeps an excess of at most about C/(4c) per opportunity, where C = 2R²ln(1/ε) and ε is the detector's target error [26]. Identity cost limits the *rate* of excess, not its existence. That ties humanity directly to uniqueness: the price c of a fresh identity is capped by the rental ceiling R of Proposition 2.

**Conjecture 1 (the capability frontier, restated for appearance and off-record channels).** Let a bot of capability κ be worth u(κ) to its operator if accepted as human, cost g(κ) to run, and be caught with probability q(κ). If u rises with κ (more capable bots are more useful), q falls with κ (more capable bots are harder to tell from people), and g rises more slowly than u, then the operator's best response is a high-capability bot. Per-account detection *on appearance features, or on payoffs the record does not show,* holds against cheap, simple bots and erodes against expensive, capable ones: the designer's detection effort does not drive the operator's success probability to zero, because the operator's response (higher κ) moves the distributions the detector separates. On the public payoff channel the conjecture does not hold: there, capability that shows up as per-account edge is what gets the bot caught.

In v0.3 this conjecture was stated for per-account detection in general. G2's Proposition 4 shows that is too broad, and it is restated here. The conclusion follows quickly once the hypotheses hold. What is conjectured is the hypotheses: that usefulness and human-likeness rise together in a single capability, and that running cost rises more slowly than usefulness. The conjecture states the framing's claim that a bot's usefulness is related to its complexity, and draws its consequence for per-account humanity checks. It does not cover detection across accounts, which the previous paragraph argued survives. In particular, "capability" here stands for whatever property makes a bot both useful and human-like. G2 finds that usefulness tracks *relational* complexity, what a bot senses and acts on, rather than code length or behavioural entropy [26]. That makes the conjecture's hypotheses sharper. A bot whose usefulness comes from better sensing shows an edge on the payoff channel, so it is caught there. The bots that fit the conjecture are those whose value lies off the record or in human-likeness itself: influence, persuasion, impersonation. Where the conjecture holds, humanity checks are a contest the designer loses at the frontier. The coherent response there is not better detection but a change of predicate. Instead of asking whether an account is human, ask whether a human is *accountable* for it. That is binding again, applied to a bot. Personhood credentials [3] already separate the credential (one per person) from its use (pseudonymous), and nothing in that structure stops a person from authorising an agent to act under it. A system that admits bots bound to accountable people, one per person, has turned an unwinnable detection contest back into a uniqueness problem, capped by Proposition 2 but at least priced.

*Status:* the channel distinction and the payoff test are established in the companion paper [26] (derived there; measured in its E3); the restated hypotheses are conjectured; the conclusion is derived from them. The design suggestion is judgement.

### 4.7 What deployed filters' flag rates imply

Deployed Sybil filters rarely publish error rates, but flag counts and incidence estimates bound them. S6 computes what can be computed.

Gitcoin's 14th round flagged 35.8 per cent of its users (26.9 per cent of contributions) against an estimated Sybil incidence of 22.1 ± 3 per cent [16]. Even if every Sybil was flagged, 13.7 per cent of all users were honest and flagged. So the honest false positive rate was at least 17.6 per cent at the central estimate (13.7 of the 77.9 per cent honest), and between 14.3 and 20.6 per cent across the confidence interval; the precision of flags was at most 61.7 per cent (53.4 to 70.1). These are best cases. Any missed Sybil makes both worse. Gitcoin's own brief described the process as over-flagging, attributed this to its model's bias toward heuristics, and judged that it probably did not change the round's outcomes materially [16]. The incidence estimate itself comes from human review of a sample, so it shares the labelling problem discussed below.

Linea filtered 39.9 per cent of eligible addresses, with no published estimate of incidence [18], so no error bound follows. LayerZero's flagged set moved from over 2 million to 803,093 [17], a factor of 2.5. The later figure combined self-reports with analysis by LayerZero and two analytics firms and was not final, so the narrowing mixes refined criteria with new information; still, criteria alone moved the set by a large multiple.

These figures fit Proposition 6. Airdrop filters work on behavioural signals (funding patterns, timing, clustering of transactions), the operators they target spend to look organic, and the filters' flagged sets move by large multiples as criteria change. Appeal processes [18] are the operational admission that false positives are expected. The academic literature on airdrop Sybil detection reports high accuracy on labelled data sets, but its labels typically come from earlier filters. One 2025 study reports precision 0.94 and recall 0.92 on 193,701 addresses from a Binance airdrop. Its "confirmed Sybil" labels are addresses an earlier manual and clustering analysis flagged, that then did not appeal or lost their appeal [24]. That measures agreement with an earlier filter plus an appeal process, not with ground truth.

*Status:* the bounds are measured from reported data. The reading of the academic literature is judgement.

### 4.8 Uniqueness at enrolment: two gaps the schemes share

Two findings from the review of paper 4 belong here, because they are uniqueness failures that no amount of cryptography downstream repairs.

*Documents are not people.* A passport-chip scheme's nullifier is unique per document. One passport-based scheme's design discussion says plainly that "if somebody has multiple valid passports, they can verify/register addresses with each of them", making it "unique at the document level and not necessarily individual level" [19]. Dual nationals hold several valid documents, each honestly issued by a different state. A uniqueness check over documents has a ceiling set by the number of states willing to issue to one person.

*Biometric deduplication rests on a quality gate.* Daugman's iris matching rescales a raw Hamming distance by the number of bits actually compared, HD_norm = 0.5 − (0.5 − HD_raw)·√(n/911), because a match over few bits is weak evidence [6]. That is correct for honest data. An attacker re-enrolling on purpose can lower n by occluding most of the iris, and the formula pushes their own same-eye comparison above the match threshold. Under paper 4's same-eye distribution (raw distance with mean 0.11), a median comparison is missed at threshold 0.28 once fewer than about 290 bits are compared. (This median figure does not depend on how the spread of raw distances changes with n; miss rates at other quantiles do, and the review's percentages understate that spread.) The defence is a minimum-bits or capture-quality gate at enrolment. Deployed systems have such gates, and this paper does not claim any lacks one. The point is that deduplication's uniqueness guarantee is as strong as that gate, an input the attacker controls, and that the gate's refusals fall on honest people whose captures are poor too.

*Status:* the document-level point is established for one scheme [19] and argued for the class. The occlusion figures are derived from [6] under paper 4's assumptions.

### 4.9 Can the price of a fake identity grow exponentially?

The project's author asked whether the price of a fake identity can be made to grow exponentially. The answer depends on what it grows in: the designer's resource, or the number of identities the attacker wants.

*In the designer's resource, exponential growth appears twice, and neither instance reaches Sybils.* Binding against theft costs about 2^λ (Proposition 1), but a fresh key gets the same protection free. Random checks with a burn (Proposition 5) drive the chance that an attacker who holds credentials passing each check with probability p gets through K checks down as p^K. That is exponential in K, but honest people pass as c^K, so it pays only where the checks separate attackers from honest people sharply. And a rented person who holds the credentials passes every draw, so the price stays capped at R (Proposition 2).

*In the number of identities, the place to look is coordination.* Section 4.6 argued that a Sybil operator's signal is the correlation among its accounts. The question is whether hiding that correlation costs more than linearly in the number of accounts N. S7 models it. Each of N accounts emits T standardised observations (transaction timings, amounts, behavioural features). An observation is x_it = √ρ·f_t + √(1 − ρ)·e_it, where f is a component the operator shares across accounts (one model, one funding pipeline, one schedule), e is independent noise and ρ is the residual correlation the operator leaves. The detector sums the group's observations and compares the variance of the sum with what N independent accounts would give.

**Proposition 7 (coordination cost).** Under this model the detector's statistic has mean (N − 1)ρ and, for independent accounts, standard deviation about √(2/T). A group escapes a z-standard-deviation test only if

> ρ < ρ*(N) = z·√(2/T) / (N − 1).

If reducing an account's residual correlation to ρ costs c(ρ), the operator's cost of keeping N accounts undetected is N·c(ρ*(N)). It is linear in N if c is flat (the shared component can be removed outright at a fixed price per account). It is N log N if c grows like log(1/ρ), N^(1+a) if c grows like ρ^(−a), and exponential in N only if c grows like e^(1/ρ). If the shared component has a floor ρ_min that the operator cannot go below, no group larger than N* = 1 + z·√(2/T)/ρ_min escapes at all.

*Derivation.* The sum of N unit-variance accounts with pairwise correlation ρ has variance N(1 + (N − 1)ρ), so its variance divided by N, minus one, has mean (N − 1)ρ. The sample variance of T independent standard normal values has standard deviation about √(2/T). Setting the mean below z times that gives ρ*(N). Each of the N accounts must meet it, so the total cost is N·c(ρ*). Substituting the forms of c, with ρ* proportional to 1/N, gives the stated growth rates. N* solves ρ*(N) = ρ_min. ∎

The companion paper G2 reached the same structure independently. In its simulation of a 40-account farm, a detector using only shared timing, with 1 per cent of each account's actions replaced by the farm's batch times, separated the farm from people with AUC 0.89 over a week of observation [26]. S7 checks the threshold by simulation. At ρ equal to half, one and two times ρ*(N), the share of groups flagged is about 9, 48 and 98 per cent, the same at N = 10, 30, 100 and 300. So the required residual correlation does fall as 1/N, as the proposition says. With T = 200 and z = 3, the cost per account rises from 3.4 to 8.1 (in units of c₀) between N = 10 and N = 1,000 if c grows like log(1/ρ), from 5.5 to 58 if it grows like ρ^(−1/2), and from 30 to 3,330 if it grows like 1/ρ. With a floor of ρ_min = 0.002, the largest group that escapes is 151 accounts at T = 200, and 31 at T = 5,000.

Three conclusions follow, and they answer the question.

1. **Superlinear, yes; exponential, almost certainly not.** The growth rate is set entirely by how expensive it is to make each account a little less like its siblings. For the correlation sources one can name, such as funding paths, timing and infrastructure, an independent copy has a roughly fixed price, so c is flat or slowly rising. The cost is then linear or N log N. A polynomial rate N^(1+a) needs residual correlation that gets steadily harder to remove, which is plausible for behavioural fingerprints left by a shared model or operator. No source examined has the e^(1/ρ) form that exponential growth would need.
2. **The strongest effect is a cap, not a curve.** Where some shared component cannot be removed, coordination detection limits how many accounts one operator can run undetected. That limit *falls* as the designer observes for longer (N* shrinks as 1/√T). Observation time is the designer's resource, and here it buys something real, polynomially rather than exponentially. The payoff action is often such an irreducible component: an airdrop's proceeds must eventually be consolidated, and a bought vote must point the same way. That is why it works against rental too. Rented people, directed by one operator, share the operator's component on the action that matters.
3. **The conditions are restrictive.** The detector must know, or find, the group. Searching a population of M accounts for the right group adds a multiple-testing penalty that raises z slowly with M (judgement; standard in scan statistics). Honest people also correlate (they follow the same news and vote the same way), so ρ must be measured against an honest baseline, and on actions where honest correlation is high, such as popular votes, the operator's excess is small. The operator can also split into several smaller groups that do not share a component, each below N*, at the price of duplicating the component. That restores linear cost in the number of groups.

So the price of a fake identity cannot be made exponential in anything that bears on Sybils. What a designer can get is a superlinear cost in the size of a coordinated group, under conditions on the cost of decorrelation, and a hard cap on group size where some shared component cannot be removed, a cap that tightens with observation time. Of the routes in this paper, that is the only one along which the price of many identities rises faster than the number of identities.

*Status:* Proposition 7 is derived under the stated Gaussian one-factor model; the 1/N threshold is checked by simulation (S7); the cost forms c(ρ) are assumptions, and which form holds for which correlation source is judgement; the absence of exponential growth is derived given those forms; the multiple-testing remark is judgement.

## 5. The four lenses

### 5.1 Technical

Binding is a solved technical problem against theft and an unsolved one against cooperation. Uniqueness is a matching and enrolment problem whose weakest points (quality gates, multiple documents, rental) sit before the cryptography begins. Humanity is a statistical problem whose ceiling is set by the distance between human and bot behaviour (Proposition 6), and that distance is shrinking on every task with public measurements [11], [12]. The technical lesson is that adding cryptography to a personhood scheme strengthens the predicate that was already strong.

### 5.2 Economic

Each predicate has a different price structure. Binding against theft has a price that rises exponentially with λ. Uniqueness has a ceiling, R, set in labour and identity markets that the scheme does not control and that are cheapest where people are poorest (Proposition 2). Humanity, per account, has a price that falls as AI improves, because the cost of making a bot look human falls with it (judgement, supported by [11], [12]). A coherent design matches the value an identity unlocks to the predicate that can hold at that value. Where an identity is worth more than R, uniqueness cannot be the only defence, and Propositions 3 and 4 say what can help: unverifiable sales and premiums attached to lending oneself.

### 5.3 Institutional

Uniqueness needs an authority, as Douceur showed [1], and Proposition 2 adds that it needs one able to make lending an identity costly: a legal penalty, a social sanction or a design that makes sale unreliable. States already do this for passports. Private schemes cannot impose penalties and have to rely on design (Proposition 3) or on partnerships with those who can. Airdrop and grant filters are a third kind of institution: private, after-the-fact and appealable [16], [18]. Their flagged sets move by multiples as criteria change (§4.7), so the institution's choices, as much as the data, decide who counts as a person.

### 5.4 Human and ecological

Each predicate's failures fall on different people. Binding checks exclude people who lose devices or keys. Uniqueness checks exclude the undocumented, people with poor biometric captures, and anyone in a population a register mismatches. Humanity checks exclude whoever behaves least like the detector's model of a human. In the CAPTCHA data, that is a substantial share of real people on every test type [11]. As detection approaches its limit, the share of humans flagged at a fixed bot catch rises toward the catch rate itself (Proposition 6). The burn penalty that makes random checks work (Proposition 5) would fall on honest people as hard as on attackers. Rental markets draw their supply from people for whom $30 is worth a lasting record of their body. The ecological footprint of these systems is small relative to their social footprint.

## 6. Synthesis

"Proof of personhood" verifies three predicates, and they sit in three different regimes.

**Binding** is the one place where verification can be made as strong as a designer wants, because breaking it means breaking a secret. That strength is irrelevant to Sybils, because a Sybil attacker never breaks anyone's secret: it claims new ones, and each comes with the same advantage for free. Against willing transfer, binding is as weak as the holder's willingness to sell.

**Uniqueness** is capped by the price at which real people will lend themselves. The cap does not move with enrolment rigour, and combining schemes does not stack against it. Rental transfers identities rather than multiplying them, so the cap turns the Sybil problem partly into a market for real people's participation, priced along a supply curve. Two levers push against it. Making sales unverifiable lowers what they fetch where the buyer cannot check the payoff, and attaching a premium to lending oneself lets re-verification lift the cost of a rented identity above its value. Randomised checks help only if failure is costly, and that cost falls on honest people too.

**Humanity** is signal detection, and per-account detection meets a limit set by how far apart human and bot behaviour are. The limit tightens on appearance features as bots improve. It does not tighten on the public payoff channel, where a bot more useful per account than a person is caught with error falling exponentially in observations [26]. Capable bots hide by having no per-account edge, by earning off the record, or by rotating identities at a rate capped by identity cost. Where value lies off the record, Conjecture 1 suggests detection fails exactly where it matters most. Published filter data already show honest false positive rates of at least one in seven to one in five. Detection across accounts survives, because a Sybil operator's signal is coordination. Hiding it requires residual correlation per account falling as 1/N, which makes the price of many identities superlinear under stated conditions and caps the size of a coordinated group where a shared component cannot be removed (Proposition 7). That is the only route in this paper along which the price of many identities rises faster than their number, and it is polynomial, not exponential.

Confidence varies by part. The two-regime result and the rental ceiling are derived and robust. The sale and re-verification results are derived under stated simplifications. The detection limit is established. The figures attached to them are illustrative, except the field bounds, which are measured from reported data. The capability frontier is a conjecture, now limited to appearance and off-record channels, and the suggestion that follows from it, binding bots to accountable people rather than excluding them, is a judgement. If the conjecture holds, though, it is the conclusion the rest of the paper points toward. Binding is strong but does not bear on Sybils; per-account humanity erodes on appearance and holds on public payoffs. Of the predicates that bear on Sybils, uniqueness is the one whose price a designer can set against the value an identity unlocks, so a Sybil-resistant system should rest on it, backed by detection of coordination across accounts. Where uniqueness cannot be priced high enough, the system should limit what one identity can unlock.

## 7. The strongest case against

*"Biometric uniqueness is not rentable in the way documents are."* An iris cannot be handed over. Renting a person to enrol means getting them to an Orb, and re-scanning to reclaim [7] makes the sale unreliable. Reply: agreed that biometric enrolment raises R above the price of a document bundle, and Proposition 3 explains why reclaim helps. But the ceiling still exists, a 2023 market existed at about $30 [7], and binding after enrolment, rather than enrolment itself, is what the buyer needs. The case against is strongest for schemes that re-verify biometrically at the moment of use. Proposition 4 says those win only where the premium for lending oneself is large.

*"Detection is improving too."* Behavioural classifiers, device attestation and network analysis improve alongside bots. Reply: Proposition 6 is a bound on *any* detector given the distributions, not on today's detectors, so improvements in detection help only by finding features on which TV stays large. Device attestation does exactly that, but by checking hardware (binding) rather than behaviour (humanity), which supports the paper's reading.

*"The Gaussian model and the adaptive spend function are invented."* Reply: they are illustrative, and the paper says so. The bound they illustrate is general [13], and the field evidence [11], [12], [16] points the same way. The specific dollar figures should not be quoted as estimates.

*"Rental is rare in practice."* World described its 2023 market as "a few hundred instances" [7]. Reply: possibly, and the paper reports that as stated. Proposition 2 is about the ceiling, not the frequency. Rental matters where an identity is worth more than R, and its rarity today may reflect the low value of most identities today.

*"Payment on delivery defeats secret revocation."* Reply: conceded for uses whose payoff the buyer can observe, and §4.3 now says so. Proposition 3 protects secret-outcome uses such as ballots; for airdrops and payments it is weak, and the remaining levers are Propositions 4 and 5.

*"Rental is vote-buying, not Sybil multiplication."* Reply: largely conceded, and §4.2 draws the distinction. Rental cannot create identities beyond the population; it moves shares to whoever pays, at prices that rise as the cheapest sellers are used up. For one-person-one-share uses that defeats the purpose as surely as multiplication does, which is why the paper treats it under uniqueness, but its remedies (making sales unreliable, penalising lending) differ from those against multiplication.

*"Detection need not be per account."* Reply: agreed, and §4.6 now argues that detection across accounts is where Sybil resistance survives. Proposition 6 and Conjecture 1 concern per-account humanity checks.

*"Binding bots to people just recreates the Sybil problem: one person, many bots."* Reply: correct if the binding allows it. The suggestion is one accountable agent per credential, which is uniqueness again, capped by Proposition 2. Its claim is not that the problem disappears, but that it moves from an unwinnable contest (detection at the frontier) to a priced one.

## 8. What would change the conclusion

- A measured R for renting presence at biometric enrolment, by country, showing it far above the value of common uses. That would make uniqueness hold for those uses without further design.
- A humanity check whose separation stays large against state-of-the-art AI under adaptive testing, with published error rates. On appearance features, that would contradict Conjecture 1's premise that detectability falls with capability.
- Deployment data from a scheme with secret revocation showing that credential markets failed to form. That would confirm Proposition 3, or showing they formed anyway, through custody or coercion. That would limit it.
- Ground-truth audits of airdrop filters, giving their precision and recall rather than flag counts.
- Measurements of what it costs operators to decorrelate accounts, showing which form of c(ρ) holds for behavioural fingerprints. That would settle whether Proposition 7's cost is near-linear or polynomial.
- A legal regime that penalises lending one's identity to a Sybil operator, with evidence on the premium it creates.

## 9. What is declined

The paper does not audit any deployed scheme, measure any real detector, or estimate any operator's error rates. Its models use stated parameters, several of them borrowed from paper 4, and illustrative figures are labelled. It does not treat coercion beyond noting that it defeats Proposition 3. It does not define bot "complexity", which is a separate research line in this project. It does not give legal advice on identity lending or data protection.

## Related papers in this series

Paper 4 (*One Person, One Key?*) surveys the schemes; its review (*One Person, One Key?, Reviewed*) checks them against MTH. *Measures That Hold* gives the honest-route bound, threshold gates and the verification boundary used here. Paper 21 treats one-person-one-vote governance; paper 23 the value of an identity in quadratic funding; paper 24 anonymity sets; paper 28 machine identity.

## First-anthology papers named in this paper

None is load-bearing. *Key and Census* (§II) argued that under Sybil pressure a mechanism ends up checking only possession of a key. Proposition 1 agrees that binding reduces to a key, and adds that uniqueness does not, because the key is free.

## Appendix A. Computation

`code/sybil-identity/sybil.py`, Python 3 with NumPy and the standard library's NormalDist; deterministic. Output in `output.txt`.

- **S1** 2^λ at λ = 64 to 256.
- **S2** maximum sale price h·V under secret revocation, V = $100, for k ∈ {0, 50, 150} and h ∈ {0, 0.3, 0.7}.
- **S3** re-verification window v/(c_h + π) < f ≤ b/c_h, with c_h = $2 and b = $6, for v ∈ {5, 10, 30, 100} and π ∈ {5, 20, 100}.
- **S4** paper 4's four schemes (cost, honest pass): passport-ZK ($30, 0.55), biometric ($60, 0.30), graph/vouching ($10, 0.50), stamps at threshold 10 ($14.20, 0.44); static k-of-4, and random draws of j with and without a burn.
- **S5** humans N(0, 1), bots N(d, 1); TV, AUROC, Sadasivan bound, false positive rate at 90 per cent bot catch, precision at bot shares 1, 10 and 50 per cent; adaptive d(s) = 3e^(−s/5).
- **S7** one-factor model of N accounts over T observations; threshold ρ*(N) = 3√(2/T)/(N − 1); Monte Carlo with 400 groups per cell at T = 200, seed 16; operator cost under four cost forms; group-size cap N* for ρ_min = 0.002.
- **S6** Gitcoin GR14 bounds from 35.8 per cent flagged and 22.1 per cent incidence; Linea flag share; LayerZero narrowing factor.

The occlusion figures in §4.8 come from `code/sybil-review/review04.py` (R4).

## Claim status summary

| Claim | Status |
|---|---|
| Sybil attacks unavoidable without a logically central authority | established [1] |
| Proposition 1: impersonation cost grows as 2^λ; Sybil cost independent of λ | derived |
| Proposition 2: rental ceiling R; all-of cost ≤ min(Σcᵢ, R) | derived (from MTH Prop. 1) |
| Identity bundles $20–$100 by country; verified exchange accounts $200–$400 (Jan 2026) | established [8] |
| World credentials bought for ~$30 (May 2023); reclaim by re-scan | established [7] |
| Proposition 3: under secret revocation a sale carries at most h·V | derived; illustrated with assumed values |
| MACI: key changes make bribed votes unverifiable | established [5] |
| Proposition 4: re-verification window exists iff π > c_h(v/b − 1); ratio fixed | derived; illustrated with assumed values |
| Proposition 5: random draws add nothing without a burn; $108 vs $24 with one, honest pass 20% vs 61% | derived; computed on paper 4's illustrative parameters |
| Proposition 6: AUROC ≤ ½ + TV − TV²/2 for any detector | established [13] |
| Base-rate limit on detector precision | established [14] |
| Prop. 6 second statement (flag share ≥ q − TV) | derived |
| Gaussian detection figures; adaptive-spend figures | derived on an illustrative model; spend function assumed |
| Bots match or beat humans on CAPTCHAs (85–100% vs 50–85% accuracy) | established [11] |
| GPT-4.5 judged human 73% in a three-party Turing test | established [12] |
| 5 of 17 face-swap tools real-time, 3 with injection path (Jan 2026) | established [9] |
| Conjecture 1: capability frontier, limited to appearance and off-record channels | hypotheses conjectured; conclusion derived from them |
| A per-account public-payoff edge Δ is caught with error ≤ exp(−nΔ²/2R²) | established in companion paper G2 [26] |
| Identity cost c caps a rotating bot's excess at about C/(4c) | established in companion paper G2 [26] |
| Fixed detector misses a camouflaged bot earning 3.8× a person; adaptive detector catches all but an exact copy | established in companion paper G2 (measured there) [26] |
| 40-account farm, 1% shared actions, detected at AUC 0.89 over a week | established in companion paper G2 (measured there) [26] |
| Detection across accounts survives per-account limits | judgement |
| Proposition 7: undetected groups need ρ < z√(2/T)/(N − 1); cost N·c(ρ*); cap N* under a floor | derived (one-factor Gaussian model); threshold checked by simulation |
| Cost per account 3.4→8.1, 5.5→58, 30→3,330 (N = 10→1,000) for log, ρ^(−½), 1/ρ forms; N* = 151 at T = 200 | derived on assumed cost forms |
| No exponential growth of a fake's price in anything bearing on Sybils | derived given the cost forms examined; judgement that no source has the e^(1/ρ) form |
| Rental transfers rather than multiplies identities; R is a supply curve | derived |
| Secret revocation weak where payoff is observable on delivery | derived |
| Binding useful bots to accountable people | judgement |
| Gitcoin GR14 honest false positive ≥ 14.3–20.6%, precision ≤ 53.4–70.1% | measured from reported data [16] |
| Airdrop-detection benchmarks label Sybils by earlier filters plus appeals | established for one study [24]; generalisation is judgement |
| Linea 39.9% filtered; LayerZero flagged set narrowed 2.5× | measured from reported data [17], [18] |
| Passport nullifiers unique per document, not person | established for one scheme [19]; argued for the class |
| Occlusion defeats deduplication without a quality gate | derived from [6] under paper 4's assumptions |
| Human Passport 2.18m verified accounts (June 2026) | established [20] |

## Change log

- v0.1 (15 Dec 2026): first draft.
- v0.4 (15 Dec 2026): §4.6 now separates appearance features from the public payoff channel, citing companion paper G2 (usefulness leaks; identity cost caps a rotating bot's rate of excess). Conjecture 1 is restricted to appearance and off-record channels. G2's farm-timing result is cited in §4.9. Abstract, plain-language summary, synthesis and claim table updated.
- v0.3 (15 Dec 2026): added §4.9 and Proposition 7 at the author's request, answering whether the price of a fake identity can grow exponentially; abstract, synthesis, §8 and claim table updated.
- v0.2 (15 Dec 2026): after cold read, reference and number audit, and opposing read. Fixed honest pass under free retries (60.9%, not 19.7%); added rental-as-transfer and supply-curve refinement to Prop. 2; limited Prop. 3 to uses whose payoff the buyer cannot observe on delivery; added detection across accounts (§4.6); restated Conjecture 1's status; Gitcoin bounds over the confidence interval; LayerZero narrowing described accurately; MTH terms defined in §2.1; statuses aligned to the series' five categories; authors added to [24]; Kenya judgment cited directly [25].

## References

[1] Douceur, J. R. (2002). The Sybil Attack. *Peer-to-Peer Systems: First International Workshop (IPTPS 2002)*, LNCS 2429, Springer. https://www.microsoft.com/en-us/research/publication/the-sybil-attack/

[2] Yu, H., Gibbons, P. B., Kaminsky, M. and Xiao, F. (2008). SybilLimit: A Near-Optimal Social Network Defense against Sybil Attacks. *IEEE Symposium on Security and Privacy*. https://www.comp.nus.edu.sg/~yuhf/yuh-sybillimit.pdf

[3] Adler, S., Hitzig, Z., Jain, S. et al. (2024). Personhood credentials: Artificial intelligence and the value of privacy-preserving tools to distinguish who is real online. arXiv:2408.07892 (v4, January 2025). https://arxiv.org/abs/2408.07892

[4] Buterin, V. (2023). What do I think about biometric proof of personhood? 24 July 2023. https://vitalik.eth.limo/general/2023/07/24/biometric.html

[5] Buterin, V. (2019). Minimal anti-collusion infrastructure. Ethereum Research, 4 May 2019. https://ethresear.ch/t/minimal-anti-collusion-infrastructure/5413

[6] Daugman, J. (2005). Results from 200 billion iris cross-comparisons. University of Cambridge Computer Laboratory Technical Report UCAM-CL-TR-635, eq. 2. https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-635.pdf

[7] The Block (2023). Sam Altman's Worldcoin rolls out fresh measures to combat black market. 18 May 2023 (reporting BlockBeats). https://www.theblock.co/post/231433/worldcoin-iris-black-market

[8] Liang, L.-H. (2026). Dark web identity trading in cheap full identity packs undermine biometric security. *Biometric Update*, 8 January 2026 (reporting AMLTRIX). https://www.biometricupdate.com/202601/dark-web-identity-trading-in-cheap-full-identity-packs-undermine-biometric-security

[9] World Economic Forum (2026). *Unmasking Cybercrime: Strengthening Digital Identity Verification against Deepfakes*. January 2026. https://reports.weforum.org/docs/WEF_Unmasking_Cybercrime_Strengthening_Digital_Identity_Verification_against_Deepfakes_2026.pdf

[10] von Ahn, L., Blum, M., Hopper, N. J. and Langford, J. (2003). CAPTCHA: Using Hard AI Problems for Security. *Advances in Cryptology – EUROCRYPT 2003*, LNCS 2656, Springer. https://doi.org/10.1007/3-540-39200-9_18

[11] Searles, A., Nakatsuka, Y., Ozturk, E., Paverd, A., Tsudik, G. and Enkoji, A. (2023). An Empirical Study & Evaluation of Modern CAPTCHAs. *32nd USENIX Security Symposium*, Table 3 and §7.3. https://www.usenix.org/conference/usenixsecurity23/presentation/searles

[12] Jones, C. R. and Bergen, B. K. (2025). Large Language Models Pass the Turing Test. arXiv:2503.23674. https://arxiv.org/abs/2503.23674

[13] Sadasivan, V. S., Kumar, A., Balasubramanian, S., Wang, W. and Feizi, S. (2023). Can AI-Generated Text be Reliably Detected? arXiv:2303.11156 (v4, January 2025), Theorem 1. https://arxiv.org/abs/2303.11156

[14] Axelsson, S. (2000). The base-rate fallacy and the difficulty of intrusion detection. *ACM Transactions on Information and System Security* 3(3), 186–205. https://doi.org/10.1145/357830.357849 (open copy: https://www.profsandhu.com/cs6393_s20/p186-axelsson.pdf)

[15] Hardt, M., Megiddo, N., Papadimitriou, C. and Wootters, M. (2016). Strategic classification. *ITCS 2016*. arXiv:1506.06980. https://arxiv.org/abs/1506.06980

[16] Gitcoin (2022). GR14 Governance Brief. Gitcoin governance forum, 1 July 2022. https://gov.gitcoin.co/t/gr14-governance-brief/11050

[17] Cryptonews (2024). LayerZero Flags 800,000 Potential Sybil Addresses, Down from 2 Million Identified Initially. 20 May 2024. https://cryptonews.com/news/layerzero-flags-800000-potential-sybil-addresses/

[18] The Block (2025). Linea filters over half a million Sybil addresses from upcoming token airdrop. 21 January 2025. https://www.theblock.co/post/335979/linea-filters-over-half-a-million-sybil-addresses-from-upcoming-token-airdrop

[19] ytanaka6174 (2026). Sigil: Address Verification with Passport – good or bad idea? Ethereum Magicians forum, 3 June 2026. https://ethereum-magicians.org/t/sigil-address-verification-with-passport-good-or-bad-idea/28689

[20] Holonym Foundation (2026). Holonym Foundation Quarterly Update: Q2 2026. 10 July 2026. https://www.human.tech/blog/holonym-foundation-quarterly-update-q2-2026

[21] Borge, M., Kokoris-Kogias, E., Jovanovic, P., Gasser, L., Gailly, N. and Ford, B. (2017). Proof-of-Personhood: Redemocratizing Permissionless Cryptocurrencies. *IEEE Security & Privacy on the Blockchain*. https://bford.info/pub/dec/pop-abs/

[22] Ford, B. (2006). Sybil Parties: An Offline Foundation for Online Accountability. https://bford.info/log/2006/0924-SybilParties.html ; Ford, B. and Strauss, J. (2008). An Offline Foundation for Online Accountable Pseudonyms. *SocialNets '08*. https://bford.info/pub/net/sybil-abs/

[23] Kleinberg, J. and Raghavan, M. (2019). How do classifiers induce agents to invest effort strategically? *ACM EC 2019*. arXiv:1807.05307. https://arxiv.org/abs/1807.05307

[24] Liu, Q., Huang, Q., Fan, F., Wu, H. and Tang, X. (2025). Detecting Sybil Addresses in Blockchain Airdrops: A Subgraph-based Feature Propagation and Fusion Approach. arXiv:2505.09313, Table I. https://arxiv.org/abs/2505.09313

[25] High Court of Kenya, *Katiba Institute v Tools for Humanity*, [2025] KEHC 5629, judgment of 5 May 2025; reported in The Block, 6 May 2025. https://www.theblock.co/news/regulation/2025-05-06-kenya-court-rules-against-sam-altmans-world-orders-data-deletion-and-halts-biometrics-collection-353182

[26] *What a Bot Is For* (2026). Companion paper G2 of this series, v0.2, 15 December 2026, Propositions 4 and 5 and experiments E3 and E5. `second-anthology/reviews/what-a-bot-is-for.md`; code in `second-anthology/code/bot-complexity/`. Cited for its stated results, each of which carries its own derivation or reproducible computation.

Internal (this series, not load-bearing): paper 1 (*What a Blockchain Is For*), paper 4 (*One Person, One Key?*), paper 23 (*Funding What Nobody Owns*), `reviews/sybil-identity-review.md` (*One Person, One Key?, Reviewed*), `reviews/measures-that-hold.md` (*Measures That Hold*).
