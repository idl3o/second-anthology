---
title: "The Gain That Shows"
subtitle: "Verification, Sybils and bots read together: the properties that appear only in combination, and the design rules they give"
series: "The Second Anthology (companion synthesis)"
part: "III. Markets and mechanisms"
number: "C1 (unnumbered companion synthesis; reads G1, S1 and G2 together)"
version: "v0.2 (draft)"
date: 2026-12-15
kind: "Synthesis with original investigation (six propositions: two restated, one reached jointly with G2, three new; six computations), drawing on three companion papers and the wider literature"
code: "code/three-lines/synth.py (output.txt beside it)"
depends_on: "G1 Measures That Hold v0.2 (cold-read); S1 What a Personhood Check Verifies v0.4 (cold-read at v0.2); G2 What a Bot Is For v0.2 (draft)"
---

# The Gain That Shows

*Verification, Sybils and bots read together: the properties that appear only in combination, and the design rules they give*

The Second Anthology · Companion synthesis C1 · v0.2 draft · 15 December 2026

---

## Abstract

Three research lines in this project ask, from different sides, what a protocol can know about the parties it pays. The first asks when a check can keep improving as its designer spends more, and finds that it can do so only where the honest party holds something the attacker cannot get at the same price. The second splits "proof of personhood" into binding, uniqueness and humanity, and finds one regime that improves without bound (binding), one capped by what people will sell (uniqueness), and one that becomes a detection contest (humanity). The third asks what measures of bot "complexity" measure, and finds that usefulness tracks what a bot senses, and that usefulness leaks into the record. This paper reads the three together. It is a synthesis in the sense of the series plan: it restates each result it uses with its evidence, so it can be read alone. It finds nine properties that no single line shows. The central one concerns where verification can improve. Only a secret gives an asymptote in the strict sense: breaking a key costs about 2^λ. Observation gives a second, weaker kind. An attacker who profits must show its profit where the profit is realised, and on a public ledger that is often inside what the protocol can see, even when the defender's own goal is not. Watching longer then drives a profitable attacker down, not to zero, but to the top of the honest distribution. Three results fix the limits of this. A test on mean payoff catches an edge Δ per opportunity within about C/Δ² opportunities, so the attacker that extracts most before detection is the marginal one, up to √(C·T) per identity over a lifetime T. An identity price c, which a bot meets by choosing a smaller edge, cuts its rate of excess to about C/(4c) without stopping it (a result reached jointly with the bot-complexity line). And honest people differ in skill, so however long the protocol watches, a bot that earns no more than the best honest participants is never flagged. A fourth result shows that copiers, whom agreement scoring rewards in a slow world, are caught by planted interventions that act as drift the designer supplies, provided the plants cannot be told from ordinary tasks. Read together these give the paper's main design conclusion. Per-identity defences (payoff caps, gradual release, observation) bound *how much* one identity can take. Identity price and coordination detection bound *how many* identities an operator can run. The realistic attacker, a farm of bots that each earn like the best honest participant, is the product of the two, so a design needs both. Ten design rules follow, among them: detect on the payoff channel, release value no faster than evidence accumulates, cap per-identity excess at an honest quantile, price identities above what one identity can earn under that cap, and choose explicitly between unlinkable payoffs and detection across accounts.

## Plain-language summary

Three earlier studies asked how far checking can be trusted, how to tell whether accounts belong to distinct people, and what makes a bot sophisticated. Read together, they show something none shows alone. Only a secret, such as a key, makes cheating hopeless outright. Time helps in a different way. A bot that earns more than people has to collect its winnings somewhere, and on a blockchain that is often visible, so watching long enough catches it. But a bot that earns only as much as the most skilled real people can never be caught that way. So the defence has two halves. One limits how much any single account can take: pay out gradually, and cap earnings at what the best honest participants make. The other limits how many accounts one operator can run: make accounts cost something, and look for accounts that move money together. Privacy tools weaken the second half, so that trade-off should be chosen openly.

---

## 1. The question

A blockchain protocol pays parties for what it can check. It checks keys, hashes, stake, timing, and outcomes recorded on its ledger. It wants something it cannot check directly: honest work, distinct people, useful activity. Three companion papers in this series took up three faces of that gap.

- **G1, *Measures That Hold*** (v0.2, 14 December 2026), asked what a mechanism can still guarantee once its measure becomes a target, and when that guarantee improves as the designer spends more.
- **S1, *What a Personhood Check Verifies*** (v0.4, 15 December 2026), asked which parts of "one person, one identity" can be made strong, which are capped, and what sets the cap.
- **G2, *What a Bot Is For*** (v0.2 draft, 15 December 2026), asked what measures of bot complexity measure, and what a bot's usefulness is tied to.

The project's author framed the three lines together on 15 December 2026, in three claims. Veracity goes asymptotic when the threat tries to brute-force or solve the asymmetric advantage given freely to new identities. The interesting Sybil problem is distinguishing bot signal from noise. And a bot's usefulness is often related to its complexity, in the fullest sense. Each companion paper tested the claim nearest to it. None tested the three as one picture.

This paper's question is therefore:

> **What properties of verification, identity and automation appear only when the three lines are read together, and what does each let a protocol designer do?**

"Appear only when read together" is the test for inclusion. A result that one paper already states is restated here only where another line changes its meaning or its limits. While this paper was being written, two of its results passed into G2's v0.2: the bot's best response to an identity price (here Prop. 3) and the honest-spread floor (here Prop. 4). They are kept here because the synthesis rests on them, and credited as joint.

§4 gives the investigation: a map of regimes, six propositions and six computations. §5 names the nine emergent properties, and §6 turns them into ten design rules with a worked example.

## 2. Background

### 2.1 Terms

The paper uses the following terms throughout. Each is standard in its field or defined in the companion paper named.

- **Goal and measure.** The *goal* is what the designer wants (honest work, a distinct person). The *measure* is what the protocol can compute from evidence. A *verdict* accepts or rejects a submission, usually by comparing the measure with a threshold.
- **Advantage and Goodhart-asymptotic.** An attacker's *advantage* at a budget is the highest probability that it is accepted without delivering the goal. A family of checks indexed by a designer's resource n (a key length, a number of checks, a number of observations) is called **Goodhart-asymptotic** when advantage goes to zero as n grows while honest participants keep passing (G1, §4.1). When the goal is a quantity, G1 uses the *shortfall*, the gap between the goal level paid for and the level delivered, in place of advantage. The probability that an honest participant passes is called *completeness* (spelled out here, since c below means a price).
- **Asymmetric access.** Something the honest party has that the attacker cannot get at the same price: a secret key, physical presence, a private observation.
- **Verification boundary.** The line between the part of the world a protocol can see (its ledger, its inputs) and the part it cannot. Where the goal lies wholly on the visible side and can be decided efficiently, a measure can equal the goal. Where it depends on the hidden side, some gap between measure and goal must remain (G1, Prop. 6).
- **Binding, uniqueness, humanity.** The three predicates of personhood (S1, §2.2). *Binding*: the person acting now is the one who enrolled. *Uniqueness*: this person holds no other identity in the system. *Humanity*: a person, not a program, is acting.
- **Rental ceiling R.** The lowest price, in dollars, at which a real person will lend or sell their participation in an identity scheme. No scheme can make a fake identity cost an attacker more than R (S1, Prop. 2).
- **Opportunity, payoff, opportunity-value.** An *opportunity* is one occasion on which a participant can earn: an arbitrage, a task, an eligible action. Payoffs are scaled so that one opportunity pays between 0 and 1. One **opportunity-value** is the largest payoff a single opportunity can give; prices such as c below are stated in this unit. Converting to dollars needs the dollar value of one opportunity, which §6.1 sets at $1 for illustration.
- **Honest mean, edge, excess, profit.** v_h is the honest participants' mean payoff per opportunity. A bot's **edge** Δ is its mean payoff per opportunity minus v_h. **Excess** is edge accumulated over opportunities. **Excess profit** is excess minus what the bot spends on identities; it leaves out the honest rate v_h, which a bot also earns.
- **Identity price c.** What it costs an attacker to obtain one new identity, in opportunity-values. S1's rental ceiling bounds it: c ≤ R in the same units.
- **Payoff channel.** The part of the record from which a participant's payoff can be computed: captures, transfers, rewards, fees.
- **Total variation distance (TV)** between two distributions is the largest difference in the probability they give to any event. The **Bhattacharyya coefficient (BC)** is ∫√(p·q), equal to 1 for identical distributions and 0 for disjoint ones. For any two distributions TV ≤ √(1 − BC²) [30]. The best test between them with equal prior probabilities errs with probability at most ½·BC [8], and with n independent observations at most ½·BC^n.
- **Size, power, AUC.** A test's *size* α is the share of honest accounts it flags. Its *power* is the share of bots it flags. The ROC curve plots power against size as the threshold moves, and the AUC is the area under it: the probability that a random bot scores above a random honest account (1 is perfect, ½ is chance).
- **Normal quantiles.** z_p is the upper-p quantile of the standard normal distribution: z_0.01 = 2.326, z_0.10 = 1.282.
- **Farm.** One operator running N identities, each of which may look like a person.
- **Commit-reveal and copying.** Under *commit-reveal*, participants publish a cryptographic commitment to their answer first and reveal it later, so nobody can copy an answer they have not seen. A *copier* is a participant in an agreement-scored network that submits the last revealed consensus instead of doing the work; its lag L is how many epochs old that consensus is.
- **Planted task.** A task inserted by the designer whose correct answer the designer knows, mixed into the ordinary task stream. Crowdsourcing calls these *gold* questions [21].

### 2.2 What each line found, in brief

The three lines are summarised here so that §4 can be followed without them. Each statement carries the status given in its source paper.

**G1 (verification).** (a) An attacker can always take the honest route, so no check can make being accepted cost an attacker more than the honest route costs it. An unbounded ratio of attacker cost to honest cost needs asymmetric access (Prop. 1, derived). (b) Stacking K checks multiplies an attacker's *probability* of passing, not its costs, and only if one submission must pass all checks at once and the checks are independent given the attacker's strategy (Prop. 2, derived). (c) Requiring all K checks also multiplies honest failure. A "k of K" threshold fixes this when the checks are interchangeable or drawn at random after the attacker commits (Prop. 3, derived). (d) Checks protect only what they cover (Prop. 4). (e) Selecting the best of many candidates on a measure with Gaussian error keeps helping at a discount (Prop. 5, derived). With heavy-tailed error, selecting harder makes the winner worse (established from El-Mhamdi and Hoang; simulated), and G1 offers it as a heuristic, not a result, that adversarial manipulation behaves like the heavy-tailed case. The remedy is to bound pressure, for example by picking at random from a top fraction rather than taking the maximum, a *quantiliser* [4]. (f) Zero slack is available on the visible, decidable part of a goal (Prop. 6, derived). (g) Commit-reveal stops a validator from copying the current consensus, but a copier who submits the last consensus it saw still beats honest work whenever the world changes slowly relative to observation noise. G1 lists the remedies as a longer lag, scoring against later ground truth, or "tasks whose answers change by design" (Prop. 7, derived and simulated).

**S1 (personhood).** (a) Impersonating an existing identity costs about 2^λ in a security parameter λ, but creating a new identity costs nothing extra, because each new key comes with the same advantage at no cost (Prop. 1, derived). (b) Uniqueness is capped by the rental ceiling R, and a rented person brings every credential at once, so stacking schemes does not stack against rental (Prop. 2, derived). Reported prices are $20–$100 for a document-and-selfie identity pack, by country, in January 2026 [25], and as little as $30 for an iris-scan credential in May 2023 [26]. (c) Humanity is a detection problem. For any detector, the AUC is at most ½ + TV − TV²/2 [6]; where bots are rare, most flags are wrong even at good separation [7] (Prop. 6, established). (d) Published airdrop filters show the pressure: one Gitcoin round flagged at least about one in six honest accounts [27] (measured from reported data). (e) Detection across accounts survives where per-account detection fails, because an operator's signal is coordination. In a one-factor model where an operator leaves residual correlation ρ among N accounts observed T times, the group escapes a z-standard-deviation test only if ρ < z√(2/T)/(N − 1). Hiding N accounts then costs N·c(ρ) at that ρ, which is linear in N where the shared component can be removed at a fixed price and superlinear where decorrelation gets steadily harder. Where some shared component cannot be removed, there is a largest group that escapes at all, and it shrinks as 1/√T. S1 argues that the payoff action is often such a component, since an airdrop's proceeds must be consolidated and a bought vote must point one way, so even rented people directed by one operator share it (Prop. 7, derived in the model; cost forms assumed).

**G2 (bots).** (a) Five families of complexity measure (description length, behavioural randomness, sensing, capability, distinguishability) rank bots of known construction differently (Observation 1, measured). (b) Usefulness tracks sensing. Across 300 random synthetic bots, the rank correlation of capability with two sensing measures was 0.81 and 0.83, against 0.47 for description length, and description is unrelated or slightly negative within any one construction (measured). The gain over blind play is bounded by the information the bot gathers about its task (Prop. 2, derived). A copier's usefulness is borrowed from the agents whose actions it reads. (c) A detector measures difference from people, and matching a person's response to the world requires sensing that world (Prop. 3, derived). (d) **Usefulness leaks.** If a bot's edge Δ shows in the record, a test that knows only the honest mean has error at most exp(−nΔ²/2) after n opportunities, TV ≥ Δ, and the best detector's error is at most ½(1 − Δ²)^{n/2} (Prop. 4, derived). (e) Identity cost limits the rate of excess, not its existence (Prop. 5, derived; reached jointly with this paper, §4.4). (f) A farm of person-like accounts shows itself in what the accounts share. In a simulation in which 1 per cent of each account's actions come from one scheduler, a pairwise detector reached AUC 0.89 after a week (measured; G2 calls its small-share cells noisy).

G2 is at v0.2, released after a cold read, number audit and reference audit by a fresh reviewer, and has had no review beyond that. Results here that depend on it are marked **[G2]** in the claim table.

### 2.3 First principles

The series plan states seven first principles as questions (P1–P7), and three carry this paper. *Identity is cheap and uniqueness is expensive* (P5, after Douceur [1]): what does a mechanism assume about one person, one key? *A finite record can witness a violation, never an absence* (P3): which of an attacker's acts leave evidence? *Behaviour follows incentives at equilibrium* (P4): what does an attacker do once it knows the defence? The investigation is in effect an answer to P3 asked of P5: when the attacker is many identities, or a machine, what must it leave in the record?

## 3. State of the art

This section reviews the outside literature that bears on the joint picture, beyond what the companion papers cover.

### 3.1 Sybils, keys and the price of identity

Douceur showed in 2002 that without a logically central authority, a peer-to-peer system cannot stop one party presenting many identities, except under assumptions about resource parity that do not hold in practice [1]. Cryptography supplies the other half of the picture: the security of a signature scheme is defined by an attacker's advantage in forging, which for well-chosen parameters falls exponentially in the key length [5]. The two results meet at the key. A key is hard to steal and free to create. Adler and colleagues' proposal for *personhood credentials* separates the two problems: a trusted issuer gives each person one credential, and the person uses it pseudonymously, with nothing in the design that stops them authorising software to act under it [19].

### 3.2 Detection, base rates and adversaries

Detection theory sets the limits of telling bots from people. Kailath's 1967 paper related the Bhattacharyya coefficient to the error of the best test, giving the bound ½·BC, which multiplies over independent observations [8]. Le Cam's inequality, in the form given by Tsybakov, relates the coefficient to total variation, TV ≤ √(1 − BC²) [30]. Wald's sequential probability ratio test, from 1945, accumulates evidence one observation at a time and stops as soon as it is strong enough [10]. Wald and Wolfowitz proved in 1948 that no other test with the same error rates needs fewer observations on average [29]. When the attacker's distribution is unknown but its payoff is higher, the Karlin–Rubin theorem gives the most powerful test for a family ordered by one parameter, such as the success rate of 0/1 payoffs: a threshold on the observed mean [31]. Hoeffding's inequality bounds how far an average of bounded observations strays from its mean, and so gives tests that need no model of the alternative [9]. Axelsson showed for intrusion detection that when attacks are rare, the false alarm rate, not the detection rate, decides whether alarms are worth anything [7]. Sadasivan and colleagues proved that as the total variation distance between machine and human output shrinks, the best detector's AUC falls toward ½ [6].

The social-bot literature is the field record of the contest. Varol and colleagues estimated in 2017 that between 9 and 15 per cent of active Twitter accounts were bots [15]. Cresci's review of a decade of social-bot detection describes a "vicious circle" in which early detection successes "forced bot developers to put in place sophisticated countermeasures", and records the field's turn toward "targeting groups of accounts as a whole" by "spotting suspiciously coordinated and synchronized behaviors" [14].

### 3.3 Detecting multiplicity from joint structure

Two systems deployed at Facebook made the group turn concrete. CopyCatch detected *lockstep* behaviour: groups of accounts that liked the same pages in the same time windows [13]. SynchroTrap clustered accounts that performed the same actions on the same targets within short time windows, measuring pairwise similarity over a period such as a week. Deployed in five applications at Facebook and Instagram, it found more than two million malicious accounts in 1,156 campaigns in a month, with sampled precision above 99 per cent [12]. Both rest on the same observation: an operator running many accounts toward one goal makes them act together.

Blockchain airdrops use the funding graph instead. The Arbitrum Foundation's published method built one graph from transfers and another from each address's first funding transfer and last sweep, partitioned it into connected components and communities, and flagged clusters of addresses funded from one source or moving funds together [18].

### 3.4 Discounting correlation in collective decisions

Quadratic funding matches small contributions generously, on the assumption that contributors are independent people [17]. When they are not, the matching is captured. Miller, Weyl and Erichsen proposed mechanisms that discount contributions according to how connected or clustered their contributors are, so that matching grows with the number of *independent* groups behind a project rather than the number of accounts [16]. Gitcoin introduced a cluster-matching variant in its GG18 grants round, grouping donors with similar donation profiles "under the same square root" [16].

### 3.5 Peer agreement, copying and planted tasks

Mechanisms that pay participants for agreeing with each other belong to the *peer prediction* family. Shnayder and colleagues showed that when each participant answers many tasks, a mechanism that rewards agreement on the same task and penalises agreement across different tasks makes truthful reporting at least as good as any other strategy, and strictly better than strategies that ignore the participant's own signal, provided the mechanism knows the tasks' correlation structure [20]. Crowdsourcing platforms took a cruder route: they plant gold questions with known answers in the work stream, and Oleson and colleagues showed how to generate such questions at scale and use them to score workers [21]. Bittensor's network faced the copying problem directly, adding commit-reveal for validators' weights so that weight-copying validators "cannot free-ride on others' scoring work by mirroring their submissions in the same epoch" [28].

### 3.6 Bots in web3, and what they sense

Daian and colleagues documented bots competing in *priority gas auctions* to capture arbitrage and front-running opportunities on Ethereum, and named the value at stake *miner extractable value* (MEV) [22]. These bots earn in public: their captures are on the ledger. Ashby's *law of requisite variety* holds that a regulator can achieve only as much control over outcomes as the variety of states it can sense and respond to [11]. G2 uses it to explain why a bot's usefulness tracks its sensing.

### 3.7 Incentives when some of the goal is unmeasured

Holmström and Milgrom showed that when an agent divides effort among tasks and only some are measured, strong rewards on the measured tasks can be worse than weak ones [24]. Kleinberg and Raghavan asked when an evaluation rule can make the *desired* action an agent's best response [23]. Manheim and Garrabrant separated four ways a proxy fails under optimisation, one of them adversarial [3]; G1 argues that the adversarial mode dominates where participants are paid to find gaps. These are the economic background to §6's rule that per-identity rewards be capped.

### 3.8 What is missing

Each of these literatures treats one face of the problem. Cryptography gives asymptotic security against impersonation and nothing against multiplicity. Detection theory gives limits on telling distributions apart, but usually takes the distributions as fixed rather than chosen by an attacker who weighs detection against profit. Social-network practice found that group signals outlast individual ones, and S1 now prices hiding them, but no source joins that price to the per-account picture. Peer prediction treats copying, but not the case where the world moves slowly. None asks how identity price, observation length, honest variety, coordination and payoff visibility combine to set what an automated attacker can extract. That combination is this paper's subject.

## 4. Investigation

The computations are in `code/three-lines/synth.py`, which uses only numpy and the standard library, is seeded, and runs in a few seconds. Its output is saved beside it as `output.txt`, and sections C1 to C6 below refer to that output.

### 4.1 A map of regimes

Each line asked what a designer's spending buys. Read together, they cover seven resources a designer can spend, and each meets a different counter.

*Table 1. What each defender resource buys, and what caps it.*

| Defender's resource | Attacker's counter | What it buys | Regime | Source |
|---|---|---|---|---|
| Security parameter λ | none against impersonation; a Sybil simply makes a new key | binding against theft | Goodhart-asymptotic (cost ≈ 2^λ); no effect on Sybils | S1 Prop. 1 |
| Enrolment rigour, stacked credentials | rent a real person | uniqueness | capped at the rental ceiling R | S1 Prop. 2 |
| Number of checks K | correlate, learn the checks, exploit coverage gaps | a multiplier on odds, under conditions | capped by coverage and correlation | G1 Props. 2–4 |
| Detector features on appearance (timing, activity) | camouflage | little that lasts | arms race | G2 Prop. 3, Table 3; [14] |
| Observations n of one identity's payoff | lower the edge, rotate identities, hide among skilled people | excess pushed down to the top of the honest distribution | converges to the honest frontier, not to zero; rate set by identity price | this paper, Props. 2–4 |
| Observations of a group's joint behaviour | decorrelate, split into groups | a cost per identity and, where a shared component is irreducible, a cap on group size that shrinks as 1/√T | superlinear at best, polynomial not exponential | S1 Prop. 7; G2 E5; [12, 13] |
| Planted interventions | recognise the plants | separates sensing from copying | works when plants are indistinguishable and large enough | this paper, Prop. 5 |

The table is the paper's first finding. The project author's first claim, that veracity goes asymptotic when the threat must break an asymmetric advantage, is exactly right for the first row and for no other. Every other resource meets a ceiling set outside the protocol: the rental market, the coverage of checks, the spread of honest skill, the cost of decorrelating accounts. The fifth row is new in kind. It is not an asymptote in G1's sense, because shortfall does not go to zero, but it converges to a definite level, the top of the honest distribution, and §§4.3–4.5 compute how fast. *(Status: derived, by assembly of the cited results.)*

### 4.2 The gain shows (restated)

The bridge between the lines is G2's Proposition 4(b), restated here with its proof because what follows depends on it.

**Proposition 1 (the gain shows).** Let a participant's expected payoff on one opportunity, given the record Z a detector observes, be h(Z) = E[payoff | Z], with values in [0, 1], and let h be the *same function* for bots and people: the payoff depends on the record in the same way whoever produced it. If a bot's expected payoff per opportunity differs from a person's by Δ ≠ 0, then TV(P_bot, P_person) ≥ |Δ| on one opportunity's record, BC ≤ √(1 − Δ²), and the best test on n independent opportunities, with equal priors, errs with probability at most ½(1 − Δ²)^{n/2}.

*Proof.* For any function h with values in [0, 1], |E_P h − E_Q h| ≤ TV(P, Q), by the definition of total variation. Apply this to h to get TV ≥ |Δ|. Then TV ≤ √(1 − BC²) [30] gives the BC bound, and the error bound is ½·BC^n [8]. ∎

The same-function condition is where the verification boundary enters. G1's Proposition 6 says the *defender's* goal (a distinct person, honest work) usually lies partly outside what the protocol sees. Proposition 1 says nothing about the defender's goal. It needs only the *attacker's* payoff to be computable from the record in the same way for everyone. Where payoffs are realised on the ledger, as arbitrage captures, reward claims, matching payouts and token transfers are, the condition holds. Where they are realised elsewhere (through an exchange account, another identity, or an off-chain deal), it fails. This asymmetry, the attacker's goal sometimes inside the boundary while the defender's lies outside, is property X2 of §5.

**C1** checks the bound on G2's per-opportunity model. A person reacts to 30 per cent of opportunities with a lognormal delay of median 6 seconds and shape parameter 0.5; the opportunity is taken by others after an exponential time with mean 12 seconds; and the expected payoff given the record is 1[reacted]·e^{−delay/12}. Over 24 bots varying reaction rate (0.3 to 1) and median delay (0.3 to 9 seconds), computed by numerical integration on a fine grid, the ratio |Δ|/TV never exceeds 0.80, and the bot that copies the person exactly has Δ = 0 and TV = 0. The bound has room to spare: a bot's record differs from a person's in more ways than its payoff does. *(Status: derived [G2]; checked numerically.)*

### 4.3 Observation on mean payoff

Proposition 1 bounds the best test on the full record, which knows the bot's behaviour. A defender rarely does. The defender usually knows only what honest people earn, and so tests mean payoff. From here on, payoffs are 0/1 (an opportunity is captured or not) with honest mean v_h = 0.177, the same mean as C1's model.

**Proposition 2 (observation on mean payoff).** Let honest payoffs per opportunity have mean v_h and variance s², and let a test flag an identity whose mean payoff over n opportunities exceeds a threshold set for size α. To catch a bot with small edge Δ with power 1 − β, the test needs about n*(Δ) = C/Δ² opportunities, where C ≈ (z_α + z_β)²·s². Consequently:
(a) the excess a bot extracts before a flag of that power, n*·Δ ≈ C/Δ, grows as its edge *shrinks*;
(b) if an identity lives for T opportunities, the most excess it can extract before such a flag is about max over Δ of Δ·min(T, C/Δ²) = √(C·T), reached at Δ = √(C/T).

*Derivation.* The mean of n payoffs is approximately normal with standard deviation s/√n (for small Δ the bot's variance is close to s²). The threshold sits z_α·s/√n above v_h; the bot's mean must exceed it with probability 1 − β, which needs Δ ≥ (z_α + z_β)·s/√n. Solve for n. For (b), Δ·T rises in Δ and C/Δ falls; the maximum is where they cross. ∎

For 0/1 payoffs this threshold test is the most powerful test on mean payoff against every higher success rate, by the Karlin–Rubin theorem [31], so knowing the bot's edge would not improve it. It is weaker only than tests that use more of the record than the payoff. G2's Table 4 shows how much: for a bot that reacts to 30 per cent of opportunities with a 4.5-second median delay (Δ = 0.024), the full-record test reaches 1.3 per cent error by 200 opportunities, while the mean-payoff test needs about 3,400 for 1 per cent size and 90 per cent power.

At α = 1 per cent and power 90 per cent, C ≈ (2.326 + 1.282)² × 0.177 × 0.823 ≈ 1.9. **C2** computes n* with exact binomial tails (with a normal approximation for the last row, where n* exceeds 20,000):

*Table 2. Opportunities a test on mean payoff needs, by edge (size 1%, power 90%).*

| Edge Δ | n* | n*·Δ² | Excess before detection, n*·Δ |
|---|---|---|---|
| 0.4 | 18 | 2.9 | 7.2 |
| 0.1 | 224 | 2.2 | 22.4 |
| 0.05 | 847 | 2.1 | 42.4 |
| 0.02 | 4,998 | 2.0 | 100 |
| 0.01 | 19,391 | 1.9 | 194 |
| 0.005 | 76,439 (normal approx.) | 1.9 | 382 |

n*·Δ² falls toward 1.9 as Δ shrinks, because the bot's variance approaches the honest one. **C4** computes part (b) with the same test (exact below 20,000 opportunities, normal above). The worst-case excess per identity is 15.6 opportunity-values at a lifetime of 100 opportunities, 44 at 1,000, 138 at 10,000, 430 at 100,000 and 1,300 at a million. Each is within 6 per cent of √(C·T) with C read off at the worst edge, which is close to an identity by construction.

The consequence for design is that the dangerous bot is not the most capable one. A bot with a large edge is caught almost at once and extracts little. The bot that extracts most is the one whose edge is just large enough to matter and small enough to take a long time to see. G2 reached the same direction for the best full-record test (its Prop. 5); Proposition 2 shows it holds for the test a defender can actually run, with a constant about three times smaller than the one in G2's Hoeffding-based test at the same error targets (C ≈ 3.2 with both errors at 1 per cent, against 2 ln(1/ε) ≈ 9.2) and, for the bot above, about ten times larger than the full-record optimum. In this model, with all honest people alike, an identity's worst-case excess grows without bound as √T, so lifetime itself is an exposure. §4.5 shows that once honest people differ, a second and larger term appears that grows linearly in T. *(Status: derived; computed.)*

### 4.4 Identity price buys a rate, not a wall (reached jointly with G2)

A natural reading of identity costs is that rotating identities becomes unprofitable once a new identity costs more than the excess one identity can yield before it is caught. That holds for a bot of fixed edge. But the bot chooses its edge. This result was found here and passed to G2, whose v0.2 states it as Proposition 5.

**Proposition 3 (identity price buys a rate).** Suppose payoffs are earned per opportunity, a flagged identity is lost, a new one costs c opportunity-values, and the bot chooses its edge Δ. Under Proposition 2's approximation, the bot's excess profit per opportunity is π(Δ) = Δ − c/n*(Δ) = Δ − cΔ²/C, which is maximised at Δ* = C/(2c), where π* = C/(4c) > 0. So for any finite identity price the bot keeps a positive rate of excess profit, which falls as 1/c. The approximation holds while Δ* is feasible and n*(Δ*) = 4c²/C does not exceed the identity's lifetime.

*Derivation.* Over one identity the bot earns Δ·n* in excess and pays c, across n* opportunities. Maximise the quadratic in Δ. ∎

**C6** tests this with a *sequential* test, which checks each identity at 16, 32, 64, … opportunities (lifetimes capped at 2^24) and spends its 1 per cent size across the checks, halving it at each, so that it can flag an identity at any time. Only 0.6 per cent of honest identities were ever flagged. The bot chose its edge from a grid of 45 values to maximise excess profit per opportunity:

*Table 3. The bot's best response to an identity price c (opportunity-values), all honest people alike.*

| c | Best edge | Mean opportunities until flagged | Excess per identity | Excess profit per opportunity | c × profit |
|---|---|---|---|---|---|
| 10 | 0.111 | 222 | 24.7 | 0.066 | 0.66 |
| 30 | 0.051 | 1,240 | 63.4 | 0.027 | 0.81 |
| 100 | 0.018 | 12,455 | 226 | 0.010 | 1.01 |
| 300 | 0.007 | 88,657 | 648 | 0.0039 | 1.18 |
| 1,000 | 0.0026 | 835,902 | 2,167 | 0.0014 | 1.40 |

The output also has rows for c = 1 and 3, where the best edge hits the top of the grid (0.6); they are left out. Over c = 10 to 1,000, excess profit falls about as c^−0.85, close to the 1/c of Proposition 3. The effective constant C = 4c·π is 2.6 to 5.6, larger than the fixed-sample 1.9 and rising slowly with c, because the sequential test's threshold rises with the number of checks it has made (about as the square root of the log of n). *(Status: derived; simulated.)*

Two scope conditions matter. First, the "rate" reading applies where payoffs are earned per opportunity. Where a reward is paid per identity (a fixed airdrop allocation, one vote), a bot with no edge at all earns the whole reward, and the question is the plain one of reward against identity price, which §4.6 takes up. Second, since S1's Proposition 2 caps what any identity can cost at the rental ceiling R, the bot's rate has a floor of about C/(4R) under any enrolment, however rigorous.

### 4.5 Honest variety sets a floor

Propositions 1 to 3 compare a bot with *a* person. Real people differ. Some are faster, better informed or better equipped, and the most skilled earn more than the average for honest reasons.

**Proposition 4 (the heterogeneity floor).** Let honest identities have per-opportunity payoff rates that differ across identities, and let a test on mean payoff flag the top share q of honest identities. As n → ∞ the flag threshold tends to the honest (1 − q) quantile of skill, so the smallest edge (over v_h) that the test catches with high power tends to that quantile minus v_h, not to zero. If skill is normal with standard deviation σ, the floor is z_q·σ. A bot whose edge is below the floor is flagged by such a test no more often than an honest identity of the same earnings, however long it is watched.

*Derivation.* An honest identity's mean over n opportunities is its own rate plus sampling noise of variance v_i(1 − v_i)/n. As n grows the noise vanishes and the honest (1 − q) quantile of means tends to the (1 − q) quantile of rates. A bot whose rate is below that quantile has mean below the threshold with probability tending to one. ∎

**C3** simulates 20,000 honest identities per cell with rates drawn from a beta distribution of mean 0.177 and standard deviation σ, flagging the top 1 per cent. Bot power is computed with a normal approximation:

*Table 4. Smallest edge caught with 90% power by a test flagging the top 1% of honest identities, by honest spread σ and observations n.*

| σ | n = 50 | 200 | 1,000 | 5,000 | 20,000 | 100,000 | z_0.01·σ |
|---|---|---|---|---|---|---|---|
| 0 | 0.222 | 0.107 | 0.046 | 0.021 | 0.010 | 0.005 | 0 |
| 0.01 | 0.243 | 0.117 | 0.056 | 0.035 | 0.030 | 0.026 | 0.023 |
| 0.03 | 0.263 | 0.148 | 0.099 | 0.085 | 0.081 | 0.078 | 0.070 |
| 0.06 | 0.324 | 0.220 | 0.184 | 0.173 | 0.163 | 0.162 | 0.140 |

With no honest spread the detectable edge keeps falling as 1/√n. With any spread it stalls. At n = 100,000 the entries sit 11 to 16 per cent above z_0.01·σ: partly because the beta distribution's 99th percentile lies 3 to 15 per cent above the normal one (0.024, 0.075 and 0.161 for the three spreads), and partly because the table asks for 90 per cent power at finite n, not just for the threshold. The edge a bot can hold without ever being flagged is the beta quantile itself: about 0.024, 0.075 and 0.16. *(Status: derived; simulated.)*

Proposition 4 changes what a detector on mean payoff is doing. Below the floor it cannot tell a bot from a skilled person, and more observation will not change that. Tests on other features of the payoff stream (its timing, its variance, its co-movement with market conditions) are not covered by the proposition and may still separate the two, but then they are tests on more than the payoff, and the bot can learn to imitate them on G2's appearance terms. So at the floor, the question "bot or human?" has no answer from mean payoff, and a defender who needs one will either flag skilled people or pass bots. The question that does have an answer is "is this identity earning more than the honest distribution can explain?". That is G1's advice on bounded pressure: cap or quantilise per-identity reward rather than try to classify its source.

**How the floor and rotation combine.** A bot's options are not exclusive. Without a cap it can hold its edge at the floor indefinitely, unflagged, *and* add a rotating increment above the floor, flagged and replaced at identity price c, worth about C_σ/(4c) by Proposition 3 (C_σ is the constant for detecting excess over the honest threshold, larger than C because the threshold itself carries the honest spread). Its achievable excess rate is therefore about (floor) + C_σ/(4c). A cap at the honest (1 − q) quantile, paying nothing above it, removes the increment entirely, because nothing above the threshold is paid. It does not remove the floor: a bot at the floor earns what the best honest participants earn, and no test or cap on mean payoff touches it. *(Status: derived from Props. 3 and 4.)*

### 4.6 How much, and how many

What limits a bot that sits at the floor? Not anything that acts on one identity. Each such bot takes v_h + floor per opportunity, the same as a top honest participant, for as long as its identity lasts. What limits the attacker is the *number* of such identities it can run. That is the farm question, and here the three lines meet.

**Proposition 5 (the product rule).** Let an operator run N identities, each paid at most b over its lifetime (the per-identity cap on total reward, or the capped payoff rate times the lifetime), each costing c to obtain and g to run (both per identity, in the same units). (a) The operation is profitable if and only if b > c + g, whatever N, unless something limits N. (b) The operator's total take is at most N_max·b, where N_max is the largest number of identities it can run undetected. (c) Per-identity defences (caps, gradual release, observation of one identity's payoff) act only on b. Identity price acts on the profitability condition and so on whether N > 0 at all. Coordination detection acts only on N_max: by S1's Proposition 7, an operator with an irreducible shared component of correlation ρ_min cannot run more than N* = 1 + z√(2/T)/ρ_min identities undetected, and below that it pays N·c(ρ*(N)) to decorrelate.

*Derivation.* (a) and (b) are arithmetic. (c) assigns each defence to the factor it changes; the N* bound is S1 Prop. 7 [S1]. ∎

The proposition is simple, and its value is in what it rules out. A design that relies only on per-identity defences leaves N unbounded, so a farm of floor-level bots takes N·b. A design that relies only on identity price leaves b at whatever honest participants earn in a lifetime, which in a long-running programme can easily exceed any identity price an honest-friendly design can charge. The realistic attacker, a farm of bots each earning like the best honest participant, is the product of the two factors, and a design needs a defence on each. *(Status: derived; the N* bound depends on S1's model.)*

**Where the farm's signal lives.** G2 found that a farm's signal is in what its accounts share, and S1 argues that the payoff action is often a component that cannot be removed: an airdrop's proceeds must be consolidated to be sold, and bought votes must point the same way. Read with Proposition 1, this puts the bot's signal and the farm's signal in the same place. For a bot with an edge, the payoff shows per account. For a farm of accounts with no edge, the payoff shows in the joint structure of where the proceeds go. Either way the attacker's gain shows on the payoff channel, if the payoff is realised where the protocol can see it. The funding graph is the shared component farms find hardest to separate, which is why deployed airdrop filters build it first [18]. *(Status: judgement, supported by S1 Prop. 7 and G2 E5.)*

This also explains why social-bot detection turned to groups [14]: a group signal outlasts an individual one because hiding it costs the operator its economy of scale, and in S1's model that cost grows at least linearly in N.

### 4.7 Interventions supply the drift that copying needs to fail

G1's Proposition 7 found that commit-reveal stops a copier only when the world moves fast. A copier who submits the last consensus it saw, L epochs late, has expected squared error L·s_d² + 2σ_o²/N_v against the current consensus, where s_d is the drift per epoch, σ_o the honest observation noise and N_v the number of honest validators. An honest validator's is σ_o²(1 − 1/N_v). In a slow world the copier wins. Among its remedies G1 named "tasks whose answers change by design". G2's Proposition 3(b) found that matching a person's response to the world requires sensing it, and measured sensing by *intervention*: change the world and see who responds. Read together, they make G1's remedy precise.

**Proposition 6 (interventions as designer-made drift).** Suppose the designer can, in randomly chosen epochs, add to the truth a shock δ with mean zero and variance d² that validators cannot anticipate, and scores validators on those epochs against the truth. Honest validators observe the shocked truth with their usual noise. An honest validator's expected squared error there is σ_o². A copier with lag L has d² + L·s_d² + σ_o²/N_v. The copier scores worse if and only if d² + L·s_d² > σ_o²(1 − 1/N_v). If the copier can tell which epochs carry shocks, it can work honestly on those alone and copy elsewhere, and the separation disappears.

*Derivation.* The honest validator's report is the truth plus its own noise. The copier's report is the consensus from L epochs earlier: the old truth plus averaged noise of variance σ_o²/N_v. Its difference from the current truth is the drift over L epochs plus the shock plus that noise, three independent terms. ∎

**C5** simulates 16 honest validators with unit noise, lag 1, and 30 shocked epochs among 300, over 64 runs:

*Table 5. Agreement scoring against intervention scoring in slow worlds. "Agreement" is mean squared distance to the consensus on ordinary epochs (lower scores better). "Error on shocked epochs" is mean squared error against the designer's truth. AUC is the probability, across runs, that the copier's error on shocked epochs exceeds an honest validator's.*

| Drift s_d | Shock d | Agreement: honest / copier | Error on shocked epochs: honest / copier | AUC | AUC if shocks are recognisable |
|---|---|---|---|---|---|
| 0.10 | 1 | 0.95 / 0.13 | 1.04 / 1.11 | 0.58 | 0.43 |
| 0.50 | 1 | 0.93 / 0.39 | 0.95 / 1.27 | 0.77 | 0.55 |
| 0.10 | 2 | 0.95 / 0.14 | 1.01 / 3.93 | 1.00 | 0.49 |
| 0.50 | 2 | 0.94 / 0.38 | 0.99 / 4.27 | 1.00 | 0.49 |

Agreement scoring prefers the copier in every row, as G1 predicts. Scoring on interventions separates the two completely at d = 2σ_o (AUC 1.00) and only partly at d = σ_o (0.58 to 0.77), and barely at all when shocks are recognisable. *(Status: derived; simulated. The rows for s_d = 0.25 in the output agree.)*

Three limits follow, and each is one of the companion papers' conditions in new form. The plants must be indistinguishable from ordinary tasks, which is G1's condition for threshold gates (interchangeable checks, or checks drawn at random after commitment). The designer must be able to *author* the truth of a plant, which is possible for synthetic tasks (a planted inference query, a planted data sample) and impossible where the truth is outside the protocol (a market price), so the remedy works only for goals the designer can bring across the verification boundary by construction. And the plant must be large relative to observation noise, which costs something: an intervention in a real task stream distorts that stream. Multi-task peer prediction [20] is the refined version of the same idea. It uses differences *across* tasks, rather than planted truth, to make copying a losing strategy, and it needs the designer to know the tasks' correlation structure.

## 5. Emergent properties

This section names the properties that appear only when the lines are read together. Each lists the lines it draws on, the evidence, and its useful application.

**X1. One asymptote, and a frontier.** (G1, S1, G2.) Only a secret gives verification that improves without bound: forging a key costs about 2^λ, and that protects binding and nothing else (S1 Prop. 1). Observation gives something weaker and more useful against Sybils and bots. It drives a profitable attacker's per-identity excess down, not to zero, but to the top of the honest distribution (Props. 2–4). Every other resource meets a ceiling set outside the protocol (Table 1). *Application:* when a design claims to be "Sybil-resistant" or "bot-resistant", ask which resource it relies on and what caps it, and expect at best to reduce attackers to the level of the best honest participants.

**X2. The attacker's goal can lie inside the verification boundary even when the defender's does not.** (G1 Prop. 6, G2 Prop. 4.) A protocol cannot see whether an account is a distinct person. It can often see whether the account was paid, and where the payment went. Proposition 1 needs only the second. Value has to be realised to be worth extracting, and where it is realised on the ledger, extraction leaves a trace. *Application:* place detection on the payoff channel (captures, rewards, sweeps, consolidation), not on appearance (timing, activity patterns), and keep rewards on the record long enough to be observed (rules D1, D2).

**X3. The attacker that extracts most before detection is marginal, not capable.** (G2 Prop. 5, Prop. 2.) Detection time on mean payoff grows as 1/Δ², so the excess extracted before detection grows as 1/Δ, and the worst case for one identity grows as √(C·T) in its lifetime. Highly capable bots are caught fast. Bots slightly better than people last. *Application:* bound per-identity lifetime exposure and re-score with consequence (rule D3); do not size defences by the most impressive bot.

**X4. Identity price buys a rate, not a wall.** (S1 Prop. 2, G2 Prop. 5, Prop. 3.) Where payoffs are per opportunity, a bot chooses its edge, and no finite identity price makes extraction unprofitable. It cuts the rate of excess profit to about C/(4c), and the rental ceiling puts c ≤ R. Where rewards are per identity, the question is a plain comparison of reward with price (Prop. 5a). *Application:* do not justify enrolment costs by claiming they stop automated extraction; they slow it. Their real job is the profitability condition for farms (rule D4).

**X5. Honest variety is the noise, and at the floor "bot or human?" becomes "too much for one identity?".** (S1 Prop. 6, G1 Prop. 5, Prop. 4.) The project author's framing of the Sybil problem as telling bot signal from noise is right, and Proposition 4 identifies the noise: the spread of honest skill. Below the floor no test on mean payoff can tell a bot from a skilled person. G1's remedy for unbounded pressure, a cap or quantiliser, removes everything above the floor, including the gains from rotating identities, and nothing on mean payoff removes the floor itself. *Application:* cap per-identity excess at an honest quantile, accepting that the cap binds on the most skilled people, and do not expect it to deal with farms (rule D5).

**X6. Per-identity defences bound how much; identity price and coordination detection bound how many.** (S1 Props. 2, 7; G2 Props. 4–5; Props. 3–5.) The realistic attacker is a farm of bots, each earning like a top honest participant. Its take is N_max × b. Caps, gradual release and observation act on b. Identity price acts on whether b exceeds c + g. Coordination detection acts on N_max. No defence on one factor substitutes for a defence on the other. *Application:* every design needs at least one defence on each factor, and should state which (rules D4–D6).

**X7. Independence is the scarce resource, and privacy spends it.** (G1 Prop. 2c, S1 Prop. 7, G2 E5, Prop. 5; series paper 40's finding that independence, not the number of parties, sets risk.) Coordination detection works because a farm's accounts share something, often the payoff action itself. Unlinkability, from mixers to zero-knowledge credentials, removes the links coordination detection reads, and so takes away the only defence on N_max that does not rely on identity price. *Application:* decide explicitly, per application, whether payoffs are linkable; where they are not, rely on credentials of priced uniqueness and lower per-identity reward b to match (rule D7).

**X8. Usefulness is coupling to the world, and coupling can be tested by intervening in it.** (G2 Props. 2–3, G1 Prop. 7, Prop. 6.) A bot's usefulness tracks what it senses, and a copier's is borrowed. The same intervention that measures sensing separates world-sensing from peer-copying, and it does so in the slow worlds where agreement scoring fails. It needs plants indistinguishable from ordinary tasks, shocks larger than observation noise, and a truth the designer can author. *Application:* score validators and agents on planted tasks with fresh truth (rule D8) in any network that pays for agreement.

**X9. Every detector is a measure, and Goodhart applies to it.** (G1 throughout, G2 Table 3, S1 §4.7.) In G2's simulation a fixed detector trained on naive bots missed every reliable bot with a delay of 3 seconds or more, including one earning 3.8 times what a person earns, and across a zoo of random bots gave the more capable ones *lower* bot scores. A retrained detector caught every bot except the exact copy of a person. Features on appearance decay once they are learned. Features tied to payoff (X2) or drawn after commitment (X8) do not, because evading them costs the attacker what it wants. *Application:* build detectors from payoff and intervention features, and treat appearance features as temporary (rule D9).

The project author's three claims, read through these properties:

1. *Veracity goes asymptotic when the threat must break the asymmetric advantage given freely to new identities.* Confirmed, and in a strong form: that is the only place it goes asymptotic in the strict sense (X1). Observation adds a convergence to the honest frontier, limited by identity price and honest variety (X4, X5), and coordination detection adds a cap on how many identities one operator can run (X6).
2. *The interesting Sybil problem is distinguishing bot signal from noise.* Confirmed, with the signal and the noise identified. The signal is the payoff, per account for bots with an edge and in joint structure for farms (X2, X6). The noise is the spread of honest skill (X5).
3. *A bot's usefulness is often related to its complexity in the fullest sense.* Confirmed where "fullest sense" means coupling to the world, including coupling borrowed from others (X8). Usefulness then makes a bot easier to catch on the payoff channel and harder on appearance (X9). S1's Conjecture 1, that detection erodes against capable bots, holds for appearance features and, on the payoff channel, for bots that keep their edge below the honest floor. It fails for bots whose edge exceeds it. The bot that extracts most is marginal (X3).

## 6. Design rules

The rules follow from the properties. Each names its basis and its main cost.

- **D1. Detect on the payoff channel.** Score identities on what they are paid and where it goes, not on how they look. *Basis:* X2, X9. *Cost:* payoff only becomes visible after it is earned, so detection lags extraction (D2 addresses this).
- **D2. Release value no faster than evidence accumulates.** Never release to one identity, in one step, more than that identity cost to create. Stream, vest or delay the rest, so that observations accumulate before most value leaves. One-shot payouts (a single airdrop claim, a single decisive vote) give n = 1, where observation does nothing. *Basis:* X1, Props. 2–3. *Cost:* slower payment for honest participants.
- **D3. Bound lifetime exposure per identity.** Re-score identities over rolling windows, and make a flag cost the identity, since re-scoring without a consequence changes nothing. *Basis:* X3, Prop. 2(b). *Cost:* the consequence falls on the roughly 1 per cent of honest identities a test flags, which needs an appeal route.
- **D4. Price identities above what one identity can earn under the cap.** Set the effective identity price, c_eff = min(sum of the forge costs of the credentials required, R) plus any penalty for lending one's identity, above the capped lifetime reward b less running costs. Where that is not possible, lower b. *Basis:* X4, X6, Prop. 5(a), S1 Props. 2–4. *Cost:* honest exclusion grows with every credential required (S1, paper 4).
- **D5. Cap per-identity excess at an honest quantile.** Pay each identity at most what the top honest share earns, or pick winners at random from a top fraction rather than taking the maximum. *Basis:* X5, G1's bounded-pressure rule, Prop. 4. *Cost:* the cap binds on the most skilled honest participants. Whether that is acceptable depends on whether the protocol wants to reward skill (an arbitrage market does; a fair distribution does not).
- **D6. Count independence classes, not identities, and look for shared payoffs.** Where rewards scale with the number of supporters, discount by connection or cluster, as cluster-matching quadratic funding does [16]. Build the funding and consolidation graph of rewarded identities. *Basis:* X6, X7, Prop. 5(c). *Cost:* honest communities that really are connected are discounted too.
- **D7. Choose linkability explicitly.** Where payoffs are linkable, use coordination detection. Where they are not, because the application protects privacy, rely on credentials of priced uniqueness and lower per-identity reward to match. *Basis:* X7. *Cost:* privacy and coordination detection cannot both be maximised on one channel.
- **D8. Score sensing by intervention.** In networks that pay validators for agreement, plant tasks with fresh, designer-authored truth, indistinguishable from ordinary tasks, with shocks larger than observation noise. *Basis:* X8, Prop. 6. *Cost:* plants distort the task stream, and they work only where the designer can author the truth.
- **D9. Treat detectors as measures.** Prefer payoff and intervention features, expect appearance features to decay, and renew them. *Basis:* X9, G1 throughout. *Cost:* thresholds that are not published are harder to appeal, which pulls against D3's appeal route. The conflict is real and is a governance question (series paper 21).
- **D10. Bind useful bots rather than excluding them.** Where exclusion is a contest the designer cannot win, admit agents authorised by an accountable identity, one agent per credential or a priced number per credential. Then D4 and D5 apply to the credential. *Basis:* S1 §4.6 and [19], X6. *Cost:* uniqueness remains capped at R; the problem is priced, not solved.

### 6.1 Worked example: a points programme

The figures below come from the computations above and from S1, with one opportunity-value taken as one dollar. They illustrate the rules; they are not estimates for any real programme.

A protocol pays participants points for eligible actions and will convert points to tokens. Each opportunity pays 0 or 1. Honest participants capture 0.177 on average, with a spread of 0.03 across people (beta-distributed). An identity costs about $30, the low end of S1's reported prices. A typical identity sees 1,000 opportunities over the programme.

- *Without defences.* A bot with an edge rotates identities and keeps an increment above the floor; a farm of person-like accounts earns 177 points per identity against a $30 identity price, so it is profitable at any size (Prop. 5a).
- *With a cap at the honest 99th percentile (D5).* The cap sits at about 0.177 + 0.075 = 0.25 per opportunity, so 250 points per identity. The rotation increment disappears. A bot that sits at the floor earns 250, like the best honest 1 per cent, and is never flagged by any test on mean payoff (Prop. 4). The cap has done its job, and the farm problem is untouched.
- *Identity price (D4).* To make a farm of such bots unprofitable, an identity must cost more than about $250 less running costs. That is above most reported identity prices and far above what an honest-friendly enrolment can charge. So D4 alone cannot hold, and the programme must lower b (convert fewer tokens per identity) or bound N.
- *Coordination detection (D6).* If an operator's accounts share an irreducible component, such as consolidation of proceeds to a common exit, with residual correlation 0.002, S1's model allows at most about 150 accounts undetected over 200 observations and about 30 over 5,000. Streaming conversion over the observation period (D2) gives the detector those observations before most value leaves. A farm of 30 floor-level bots then takes at most about 30 × 250 points.
- *A copier among validators.* If the programme pays validators for agreeing on slowly changing scores, copiers win on agreement (Table 5). Planted tasks with shocks about twice the validators' noise expose them (D8).

The example shows X6 at work. The cap removes the per-identity excess and leaves the number of identities untouched; coordination detection and streaming bound the number; identity price decides whether the operation pays at all, and at realistic prices it does unless per-identity rewards are small.

## 7. The four lenses

### 7.1 Technical

The technical content is the regime map (Table 1) and four quantities a designer can compute from the honest baseline and its spread, which a protocol can estimate from its own history: the observations needed to catch an edge (about C/Δ²), the worst-case excess per identity in a homogeneous population (about √(C·T)), the bot's excess-profit rate under an identity price (about C/(4c)), and the heterogeneity floor (the honest top quantile, z_q·σ for normal skill). With S1's coordination bound they give the two factors of Proposition 5. None of the rules needs new cryptography. Cluster-discounted matching [16] and planted gold questions [21] are already in use in the settings cited.

### 7.2 Economic

The economic content is that each defence prices a different factor of the attacker's take. Identity price acts on the profitability of each identity, and on edge-bearing bots only in rate (X4). Caps tax edge-bearing bots and the most skilled honest participants alike (X5). Coordination detection taxes farms by forcing them to decorrelate, at a cost at least linear in their size and, where a shared component is irreducible, by capping their size (S1 Prop. 7). In each case the designer chooses who pays: honest participants through slower payouts, flags and caps, or attackers through identity and decorrelation costs. The rental ceiling is set in labour and identity markets the protocol does not control, and is lowest where incomes are lowest (S1 §4.2). A design that relies on a high c relies on a price the poorest sellers set.

### 7.3 Institutional

Three institutional questions follow. Who sets the honest baseline, the cap quantile and the flag threshold? These are measures, and whoever can change them can change who is paid (G1 §5.3; series paper 21). Who hears appeals from flagged honest identities, given that a flag rate near 1 per cent is the price of observation? And who can raise R by making it costly to lend one's identity? States can do so for documents, and private schemes cannot (S1 §5.3). Airdrop filters already show the institutional reality: private, after-the-fact, appealable decisions whose thresholds move by multiples (S1 §4.7).

### 7.4 Human and ecological

Each rule's burden falls on identifiable people. Payoff tests flag skilled people in the top quantile (Prop. 4). Caps bind on the same people (D5). Streaming delays payment to everyone, which matters most to those who need the money soonest. Coordination detection discounts real communities whose members act together for honest reasons (D6). Privacy-preserving designs protect people who need unlinkability and give up a defence in doing so (D7). The rules are better than the alternative, per-account humanity detection near its limit, where the share of humans flagged rises toward the share of bots caught (S1 Prop. 6). But they are not free, and their costs should be stated alongside their benefits. The ecological footprint of these mechanisms is small: they are statistics on records the ledger already keeps.

## 8. Synthesis

The question was what properties appear only when verification, identity and automation are read together, and what each lets a designer do. The answer has five parts.

1. **One asymptote and a frontier.** Verification improves without bound only against an attacker who must break a secret. Against an attacker who must profit visibly, observation drives its per-identity excess down to the top of the honest distribution and no further. *Derived (Prop. 1, Table 1, Props. 2–4); Prop. 1 depends on G2 Prop. 4.*
2. **The limits are computable.** A test on mean payoff needs about C/Δ² observations; marginal bots extract most, up to about √(C·T) per identity when honest people are alike; an identity price c holds a bot's excess-profit rate to about C/(4c), with c ≤ R; and honest variety sets a floor, the honest top quantile, below which no test on mean payoff distinguishes a bot from a skilled person. *Derived; computed (Props. 2–4, C2–C4, C6).*
3. **How much, and how many.** Per-identity defences bound how much one identity takes; identity price and coordination detection bound how many identities pay. The realistic attacker is the product, and a design needs a defence on each factor. *Derived (Prop. 5); the coordination bound depends on S1's model.*
4. **Independence is what a farm lacks, and privacy removes the evidence of its absence.** *Derived in part (Prop. 5c, via S1 Prop. 7), judgement in part (X7).*
5. **Copying fails against interventions the designer authors**, where agreement scoring fails, if the plants are indistinguishable and large enough. *Derived; simulated (Prop. 6, C5).*

In one sentence: *a protocol cannot see who stands behind an identity, but it can often see what the identity is paid, so it can hold each identity to what the best honest participants earn and then must limit how many identities one operator can run, by price, by watching for shared payoffs, or by paying each identity less.*

Confidence is high in parts 1 and 2, whose propositions follow from standard inequalities and whose numbers reproduce. It is moderate in part 3, which assumes independent opportunities, a stable honest baseline (§9) and S1's one-factor model of coordination. It is moderate in part 4, whose privacy step is a judgement. It is high for the mechanics of part 5 and moderate for its reach, since planted tasks work only where the designer can author the truth.

## 9. The strongest case against

**The case: this is a restatement.** G2's Propositions 4 and 5 already say that usefulness leaks and that identity cost limits only the rate of excess; S1's Proposition 7 already prices coordination. On this view the synthesis adds a table and some names. *Answer.* Three results here are in no companion paper: the mean-payoff scaling and the √(C·T) worst case (Prop. 2), the product rule that separates how much from how many and identifies the farm of floor-level bots as the attacker every design must face (Prop. 5), and the precise condition under which interventions defeat a copier, with its indistinguishability requirement (Prop. 6, which formalises a remedy G1 named). The floor (Prop. 4) and the rate result (Prop. 3) were found here and have passed into G2 v0.2. The two-attackers correction and the privacy trade (X6, X7) appear only when the three lines are combined. *Partly conceded:* X1 and X2 are G2 Prop. 4 read through G1 Prop. 6, and their novelty is in the reading.

**The case: observation is just another cap, so the regime map is a list of ceilings with nothing special about any.** *Answer.* Conceded in substance, and v0.2 says so: observation is not an asymptote in G1's sense. What is special about it is the level it converges to. Every other ceiling in Table 1 is set by an outside market or by the coverage of checks. Observation's ceiling is set by the honest participants themselves, which is the level a fair mechanism is trying to pay anyway. Holding attackers to that level is the most a mechanism that pays for performance can ask.

**The case: the honest baseline is not fixed.** Every proposition in §§4.3–4.5 compares bots with an honest distribution the defender can estimate. But bots change the field. In G2's model, the honest payoff depends on how fast others take opportunities, and a population of bots takes them faster, lowering what people earn. Honest people also use tools, so the line between a person and a bot blurs. *Answer, and concession.* Conceded as a real limit on the detection results. The baseline must be re-estimated, and a drifting baseline acts like a larger spread in Proposition 4, raising the floor. But the design rules mostly do not need the human-bot line. Caps on per-identity excess (D5), identity prices against farms (D4), coordination detection (D6) and streaming (D2) work against "identities earning more, or more of them, than the honest population can explain", whoever or whatever they are. That is a strength of reading the lines together: the rules survive the blurring that defeats humanity detection.

**The case: opportunities are not independent.** Propositions 1–3 assume independent opportunities. Real opportunities cluster (market volatility, popular tasks), so n observations carry less information than n independent ones, and a bot can concentrate its edge where honest variance is high. *Answer.* Conceded for the constants: correlation reduces the effective n, and the formulas should be read with an effective sample size. The scaling in Δ is unaffected.

**The case: payoffs leave the ledger.** Proposition 1 needs the payoff to be computable from the record. Influence operations, off-chain deals, bribes, exchange withdrawals and payoffs realised in a later account escape it. *Answer.* Agreed. This is G2's second way out, and where it applies, per-account and coordination detection on a ledger both weaken. The claims here are limited to payoffs realised on the record, and rule D1 includes keeping them there.

**The case: capping skill is unfair.** Rule D5 caps the best honest participants, who earned their edge. *Answer.* It does, and §7.4 says so. Where a protocol wants to reward skill (an open arbitrage market), it should not cap, and it should not try to exclude bots either: G2 §4.8 notes that arbitrage bots are easy to detect and that nothing excludes them because the protocol is indifferent to who captures an opportunity. D5 applies where the protocol means to distribute fairly per identity, and there an edge from skill and an edge from automation are equally a departure from the goal.

## 10. What would change the conclusion

- **Field data on honest spread.** If logged per-identity payoffs in a real programme showed honest spread near zero, the floor would vanish and observation would approach a true asymptote against edge-bearing bots (X1, X5).
- **A large farm that stays hidden cheaply.** A measured farm with an irreducible shared component that ran far more identities than S1's N* without detection, over long observation, would weaken the coordination factor of Proposition 5.
- **A sequential test whose best response falls faster than 1/c.** That would show Proposition 3's approximation is too pessimistic about identity prices.
- **Copiers that recognise plants.** If validators in a network with planted tasks were shown to identify plants reliably, Proposition 6's remedy would fail in practice.
- **Off-ledger realisation becoming the norm.** If most Sybil and bot gains moved off the record, the observational convergence and coordination detection would cover little, and the joint picture would fall back on priced uniqueness and small per-identity rewards alone.
- **Changes in the companion papers.** If G2's Propositions 2–5 change at its cold read, or S1's Proposition 7 does, the results marked [G2] or [S1] in the claim table must be rechecked.

## 11. What is declined

- **No real data.** All numbers are computed on stated models or taken from the companion papers. The project's environment cannot reach chain data or detectors' logs. The procedure for a real study is C2–C4 applied to logged per-identity payoffs, with the honest spread estimated from identities known to be honest.
- **No optimal sequential test.** The tests here are a fixed-sample threshold and a sequential test with doubling checkpoints. Wald's test [10, 29] and tests against composite alternatives would do better by constant factors.
- **No collusion among honest participants**, beyond noting that D6 discounts honest communities.
- **No legal analysis** of penalties for lending identities, of data protection limits on linking payoffs, or of the regulation of payout delays.
- **No revision of the companion papers.** Implications for G2 (the rate result and the floor, now in its v0.2) were passed to its thread, not edited here.

## Dependencies on companion papers

| Result here | Depends on | State of that paper |
|---|---|---|
| Prop. 1, X1, X2 | G2 Prop. 4 | v0.2 draft |
| X3 (direction) | G2 Prop. 5 | v0.2 draft |
| X8, X9 | G2 Props. 2–3, Tables 2–3 | v0.2 draft |
| Table 1 rows 1–2, c ≤ R, D4, D10 | S1 Props. 1–2, §4.6 | v0.4 (cold-read at v0.2) |
| Prop. 5(c), X6, X7, worked example's coordination figures | S1 Prop. 7 | v0.4 (added at v0.3, after its cold read) |
| Table 1 row 3, X5's link to caps, Prop. 6's premise, X9 | G1 Props. 2–7 | v0.2, cold-read |

Props. 2–4, 6 and C1–C6 are this paper's own and do not depend on the drafts beyond parameter values borrowed from G2's model (human reaction rate, delay and field speed).

## Related papers in this series

Paper 4 (*One Person, One Key?*) surveys personhood schemes; paper 21 (*Ruling a Protocol*) treats who may change a measure; paper 23 (*Funding What Nobody Owns*) sizes Sybil gains in quadratic funding; paper 24 (*Privacy on a Public Ledger*) treats the anonymity that X7 trades against; paper 28 (*Machines That Pay*) bounds an agent's losses by limits enforced outside it, the same form as D2 and D3; paper 34 (*Credentials You Carry*) treats unlinkable credentials; paper 40 (*The Series Read Together*) found that independence, not the number of parties, sets the risk of arrangements that spread trust, which X7 meets from the identity side.

## First-anthology papers named in this paper

None is load-bearing. *Combination Proofs* proposed that stacking checks multiplies an attacker's cost and that security can grow without bound in the checks; G1 found that costs add and only probabilities multiply. *Key and Census* argued that under Sybil pressure a mechanism ends by checking only possession of a key; this paper's X2 locates the useful check elsewhere, at the attacker's payoff. *The Census of Errors* proposed paying each independence class of errors once, so that a copy and its original share one payment; rule D6 is the same instinct, reached here from coordination detection.

## Appendix A. Reproducing the numbers

All figures in §4 come from `code/three-lines/synth.py` (numpy and the standard library only; a few seconds). Run `python3 -I synth.py > output.txt`. C1 integrates the per-opportunity model numerically on a log grid of 200,001 points. C2 and C4 use exact binomial tails below 20,000 opportunities and a normal approximation above. C3 simulates 20,000 honest identities per cell (seed 7) for the threshold and computes bot power by a normal approximation with continuity correction. C5 runs 64 repetitions of 300 epochs (seed 11). C6 simulates 2,000 identities per edge on a grid of 45 edges, and 20,000 honest identities for the false-flag rate (seed 13).

## Claim status summary

| # | Claim | Status | Where |
|---|---|---|---|
| 1 | G1, S1, G2 results as summarised in §2.2 | Established (in the companion papers, with their statuses) | §2.2 |
| 2 | Douceur's impossibility; signature security | Established | §3.1 [1, 5] |
| 3 | BC bound on Bayes error; TV ≤ √(1−BC²); Hoeffding; SPRT and its optimality; Karlin–Rubin | Established | §3.2 [8–10, 29–31] |
| 4 | Detection limit and base-rate effect | Established | §3.2 [6, 7] |
| 5 | Bots 9–15% of active Twitter accounts (2017); detection arms race; turn to groups | Established | §3.2 [14, 15] |
| 6 | CopyCatch and SynchroTrap; >2m accounts, 1,156 campaigns, >99% precision | Established | §3.3 [12, 13] |
| 7 | Arbitrum funding-graph method | Established | §3.3 [18] |
| 8 | Cluster-discounted quadratic funding; Gitcoin GG18 cluster matching | Established | §3.4 [16, 17] |
| 9 | Multi-task peer prediction; gold questions; Bittensor commit-reveal | Established | §3.5 [20, 21, 28] |
| 10 | Regime map (Table 1) | Derived (assembly) | §4.1 |
| 11 | The gain shows: TV ≥ |Δ|, error ≤ ½(1−Δ²)^{n/2}, given the same-function condition [G2] | Derived | §4.2 Prop. 1 |
| 12 | |Δ|/TV ≤ 0.80 on G2's model; mimic Δ = TV = 0 | Measured (numerical integration) | C1 |
| 13 | Test on mean payoff needs ≈ C/Δ²; excess ∝ 1/Δ; worst case ≈ √(C·T) | Derived | §4.3 Prop. 2 |
| 14 | Table 2 and C4 figures | Measured (exact binomial; normal approx. above 20,000) | C2, C4 |
| 15 | Identity price cuts excess-profit rate to ≈ C/(4c) (joint with G2) | Derived | §4.4 Prop. 3 |
| 16 | Table 3 (sequential test; c × profit 0.66–1.40; slope ≈ c^−0.85) | Measured (simulation) | C6 |
| 17 | Heterogeneity floor: honest top quantile (z_q·σ if normal) | Derived | §4.5 Prop. 4 |
| 18 | Table 4 | Measured (simulation and normal approx.) | C3 |
| 19 | Floor and rotation add; a cap removes rotation gains, not the floor | Derived (from 15, 17) | §4.5 |
| 20 | Product rule: take ≤ N_max·b; profitable iff b > c + g; defences act on separate factors [S1 for N*] | Derived | §4.6 Prop. 5 |
| 21 | Bot and farm signals both lie on the payoff channel | Judgement (supported by S1 Prop. 7, G2 E5) | §4.6 |
| 22 | Interventions defeat a copier iff d² + L·s_d² > σ_o²(1 − 1/N_v); fail if recognisable | Derived | §4.7 Prop. 6 |
| 23 | Table 5 | Measured (simulation) | C5 |
| 24 | Emergent properties X1–X9 | Derived from the propositions, except X7's privacy step (judgement) | §5 |
| 25 | The author's three claims, as refined | Derived (from X1–X9) | §5 |
| 26 | Design rules D1–D10 | Judgement, each resting on the cited basis | §6 |
| 27 | Worked example figures | Illustrative (from C3, Prop. 5, S1 Prop. 7) | §6.1 |
| 28 | Confidence levels | Judgement | §8 |

## References

1. J. R. Douceur (2002). The Sybil attack. *IPTPS 2002*, LNCS 2429, Springer. https://doi.org/10.1007/3-540-45748-8_24
2. C. A. E. Goodhart (1975). Problems of monetary management: the U.K. experience. *Papers in Monetary Economics* I, Reserve Bank of Australia. Reprinted in *Monetary Theory and Practice* (Macmillan, 1984), ch. 4. https://doi.org/10.1007/978-1-349-17295-5_4
3. D. Manheim and S. Garrabrant (2018). Categorizing variants of Goodhart's law. arXiv:1803.04585. https://arxiv.org/abs/1803.04585
4. J. Taylor (2016). Quantilizers: a safer alternative to maximizers for limited optimization. *AAAI-16 Workshop on AI, Ethics, and Society*. https://intelligence.org/2015/11/29/new-paper-quantilizers/
5. J. Katz and Y. Lindell (2020). *Introduction to Modern Cryptography*, 3rd ed. CRC Press. https://www.cs.umd.edu/~jkatz/imc.html
6. V. S. Sadasivan, A. Kumar, S. Balasubramanian, W. Wang and S. Feizi (2023). Can AI-generated text be reliably detected? arXiv:2303.11156, Theorem 1. https://arxiv.org/abs/2303.11156
7. S. Axelsson (2000). The base-rate fallacy and the difficulty of intrusion detection. *ACM Transactions on Information and System Security* 3(3), 186–205. https://doi.org/10.1145/357830.357849
8. T. Kailath (1967). The divergence and Bhattacharyya distance measures in signal selection. *IEEE Transactions on Communication Technology* 15(1), 52–60. https://doi.org/10.1109/TCOM.1967.1089532
9. W. Hoeffding (1963). Probability inequalities for sums of bounded random variables. *Journal of the American Statistical Association* 58(301), 13–30. https://doi.org/10.1080/01621459.1963.10500830
10. A. Wald (1945). Sequential tests of statistical hypotheses. *Annals of Mathematical Statistics* 16(2), 117–186. https://doi.org/10.1214/aoms/1177731118
11. W. R. Ashby (1956). *An Introduction to Cybernetics*. Chapman & Hall. https://www.archive.org/download/introductiontocy00ashb/introductiontocy00ashb_bw.pdf
12. Q. Cao, X. Yang, J. Yu and C. Palow (2014). Uncovering large groups of active malicious accounts in online social networks. *ACM CCS 2014*. https://cse.sc.edu/~huangct/CSCE813F15/SynchroTrap-ccs14.pdf
13. A. Beutel, W. Xu, V. Guruswami, C. Palow and C. Faloutsos (2013). CopyCatch: stopping group attacks by spotting lockstep behavior in social networks. *WWW 2013*. https://doi.org/10.1145/2488388.2488400
14. S. Cresci (2020). A decade of social bot detection. *Communications of the ACM* 63(10), 72–83. https://doi.org/10.1145/3409116 (open copy: https://arxiv.org/abs/2007.03604)
15. O. Varol, E. Ferrara, C. A. Davis, F. Menczer and A. Flammini (2017). Online human-bot interactions: detection, estimation, and characterization. *ICWSM 2017*. https://arxiv.org/abs/1703.03107
16. J. Miller, E. G. Weyl and L. Erichsen (2022). Beyond collusion resistance: leveraging social information for plural funding and voting. SSRN 4311507. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4311507 ; Gitcoin, "WTF is cluster matching QF" (GG18). https://app.gitcoin.co/blog/wtf-is-cluster-matching-qf
17. V. Buterin, Z. Hitzig and E. G. Weyl (2019). A flexible design for funding public goods. *Management Science* 65(11), 5171–5187. https://doi.org/10.1287/mnsc.2019.3337
18. Arbitrum Foundation (2023). sybil-detection: methodology for the ARB airdrop Sybil filter. GitHub. https://github.com/ArbitrumFoundation/sybil-detection
19. S. Adler, Z. Hitzig, S. Jain et al. (2024). Personhood credentials: artificial intelligence and the value of privacy-preserving tools to distinguish who is real online. arXiv:2408.07892. https://arxiv.org/abs/2408.07892
20. V. Shnayder, A. Agarwal, R. Frongillo and D. C. Parkes (2016). Informed truthfulness in multi-task peer prediction. *ACM EC 2016*. arXiv:1603.03151. https://arxiv.org/abs/1603.03151
21. D. Oleson, A. Sorokin, G. Laughlin, V. Hester, J. Le and L. Biewald (2011). Programmatic gold: targeted and scalable quality assurance in crowdsourcing. *HCOMP 2011 (AAAI Workshop)*. https://dblp.uni-trier.de/rec/conf/aaai/OlesonSLHLB11.html
22. P. Daian, S. Goldfeder, T. Kell, Y. Li, X. Zhao, I. Bentov, L. Breidenbach and A. Juels (2020). Flash Boys 2.0: frontrunning in decentralized exchanges, miner extractable value, and consensus instability. *IEEE S&P 2020*. arXiv:1904.05234. https://arxiv.org/abs/1904.05234
23. J. Kleinberg and M. Raghavan (2019). How do classifiers induce agents to invest effort strategically? *ACM EC 2019*. arXiv:1807.05307. https://arxiv.org/abs/1807.05307
24. B. Holmström and P. Milgrom (1991). Multitask principal–agent analyses: incentive contracts, asset ownership, and job design. *Journal of Law, Economics, & Organization* 7 (special issue), 24–52. https://people.duke.edu/~qc2/BA532/1991%20JLEO%20Holmstrom%20Milgrom.pdf
25. L.-H. Liang (2026). Dark web identity trading in cheap 'full identity packs' undermine biometric security. *Biometric Update*, 8 January 2026 (reporting AMLTRIX). https://www.biometricupdate.com/202601/dark-web-identity-trading-in-cheap-full-identity-packs-undermine-biometric-security
26. R. Weeks, The Block (18 May 2023). Sam Altman's Worldcoin rolls out fresh measures to combat black market. https://www.theblock.co/post/231433/worldcoin-iris-black-market
27. Gitcoin (1 July 2022). GR14 governance brief. https://gov.gitcoin.co/t/gr14-governance-brief/11050
28. Bittensor documentation (accessed 14 Dec 2026). Commit-reveal weights enabled. https://www.bittensor.com/docs/hyperparameters/commit-reveal-weights-enabled
29. A. Wald and J. Wolfowitz (1948). Optimum character of the sequential probability ratio test. *Annals of Mathematical Statistics* 19(3), 326–339. https://doi.org/10.1214/aoms/1177730197
30. A. B. Tsybakov (2009). *Introduction to Nonparametric Estimation*. Springer, Lemma 2.3 (Le Cam's inequalities). https://doi.org/10.1007/b13794
31. S. Karlin and H. Rubin (1956). The theory of decision procedures for distributions with monotone likelihood ratio. *Annals of Mathematical Statistics* 27(2), 272–299. https://doi.org/10.1214/aoms/1177728259

---

*Change log. v0.1 (15 Dec 2026): first draft, written at the project author's request for a synthesis of the three research lines, after G1 v0.2, S1 v0.2 and G2 v0.1. v0.2 (15 Dec 2026): after a fresh reviewer's cold read, number audit, reference audit and opposing read (report: the-gain-that-shows-coldread.md). "Two asymptotes" withdrawn: observation converges to the honest frontier, not to zero (X1, Table 1, §8). The combined bound corrected from max(floor, C/(4c)) to floor plus rotation increment, with caps removing the increment and not the floor. New Proposition 5 (product rule: per-identity defences bound how much, identity price and coordination detection bound how many), answering the reviewer's farm-of-floor-bots objection; X6, D4, D6 and the worked example rewritten around it. The independence-costs-up-to-R argument replaced by S1 v0.3's Proposition 7. The mean-payoff test identified as most powerful on payoff (Karlin–Rubin), and the unsupported "twice as large" constant replaced by computed comparisons. Prop. 1's same-function condition added. Prop. 6 (was 5) credited to G1's listed remedy. Rate result and floor credited as joint with G2 v0.2. G2 figures updated to its v0.2. Terms, symbols (s_d, N_v, b) and table captions clarified; "exact" labels corrected; refs [18], [25], [26] corrected; [29]–[31] added. Corrected in place, 18 Dec 2026: G2's review status; the comparison with G2's constant made at the same error targets (about three times smaller, not five); cross-references point to `companions/`. See the errata.*
