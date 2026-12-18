---
title: "What a Bot Is For"
subtitle: "Measuring bot complexity by what the measures measure, and by what the bots measure"
series: "The Second Anthology (companion paper)"
part: "III. Markets and mechanisms"
number: "G2 (unnumbered companion; follows G1, Measures That Hold)"
version: "v0.2 (draft)"
date: 2026-12-15
kind: "Original investigation (one observation, four propositions, five simulations on synthetic bots of known construction), with a literature synthesis"
code: "code/bot-complexity/bots.py (output.txt beside it)"
---

# What a Bot Is For

*Measuring bot complexity by what the measures measure, and by what the bots measure*

The Second Anthology · Companion paper G2 · v0.2 draft · 15 December 2026

---

## Abstract

Bots now make up about half of web traffic. On blockchains they run much of the arbitrage and front-running, farm airdrops at scale, and on unregulated exchanges fabricate a large share of reported volume. People call bots "simple" or "sophisticated" and back the label with whatever number is to hand: code size, how random the activity looks, a benchmark score, or a detector's bot probability. This paper asks what each number measures. It groups the measures into five families: description, behaviour, sensing, capability and distinguishability from people. It then scores synthetic bots of known construction with all five. The families rank the bots differently. A bot's usefulness tracks what it senses and acts on, including sensing it borrows from other agents. It does not track code length or behavioural randomness, and its gain over acting blind is bounded by the information it gathers. Detectors measure difference from people, so copying a person's activity fools a detector only if the detector ignores the world, and matching a person's response to the world requires sensing it. Usefulness leaks: if a bot earns Δ more per opportunity than a person, and its earnings are public, a test on mean earnings catches it with error falling exponentially in the number of opportunities observed, provided Δ exceeds the spread of honest people's own mean earnings; below that floor it is never caught, however long it is watched (§4.10). A bot hides only by being no more useful per account than a person, by earning off the record, or by changing identity. Identity cost therefore sets how much excess a bot can take, but as a rate that falls with cost, not as a wall, because a bot can lower its edge to last longer. Farms of person-like accounts show in what the accounts share, and that signal also grows with observation time.

## Plain-language summary

People call bots "sophisticated" without saying what they measured. This paper builds simple bots on purpose and scores each one several ways, and the scores disagree. A bot that replays a real person's activity looks human but does nothing useful. A tiny program that copies other traders' orders a moment faster makes money while barely looking at the market. Whether a bot is useful depends on what it pays attention to and responds to. Detectors catch bots that act differently from people. A bot that is more useful than a person, in a way the public record shows, will be caught if someone watches long enough. To stay hidden it must be no more useful than a person, or keep switching accounts. So the price of a new account limits how much bots can take.

---

## 1. The question

In 2024, for the first time in a decade, automated traffic made up most of the requests on the web: 51 per cent by one security vendor's count, with 37 per cent classed as malicious [30]. On public blockchains bots are part of how the system runs. Bots compete for decentralised-exchange arbitrage, liquidations and front-running [22, 23, 24], farm airdrops [27, 29], and on unregulated exchanges fabricate a large share of reported volume [26]. In the same years, systems built on large language models began to pass for people in conversation [12], and the image puzzles meant to keep bots out became puzzles that bots solve faster and more accurately than people do [11].

The word that recurs is *sophistication*: simple bots and advanced bots, crude Sybils and sophisticated farms. It is rarely said what was measured. One study counts parameters, another the entropy of posting times, another a benchmark score, another a classifier's output. These are different quantities, and nothing guarantees they agree.

This paper asks:

> **When we say a bot is complex, what does each measure of that complexity actually measure, where do the measures disagree, and which of them still mean anything once bot builders optimise against them?**

The question has a second half. A bot is itself a measuring instrument. It reads prices, a mempool (the public queue of transactions waiting to be included in a block), a timeline or a web page, and acts on what it reads. What a bot measures may be the best guide to what it can do. So the paper studies complexity in both senses: what our measures of bots measure, and what bots measure of the world.

The line of research was proposed by the series' commissioning editor (S. Lavi, 15 December 2026), with a framing in three parts. A bot's usefulness is often related to its complexity in the fullest sense. The interesting Sybil problem is distinguishing bot signal from noise. And "veracity goes asymptotic" when the attacker must brute-force or solve an asymmetric advantage that new identities are given freely. In this paper **veracity** means a detector's reliability: one minus its error rate. **Goes asymptotic** means that it tends to one as the detector's resource, here the number of observations, grows. The paper tests each part of the framing and reports the result in §6.

---

## 2. Background

### 2.1 What a bot is, for this paper

A **bot** is a program that acts through an account without a person choosing each action. Formally it is a **policy**: a rule that maps what the bot has observed so far to its next action. The bot observes the world through a **sensor**, which may be rich (a full view of the mempool), narrow (one price feed) or empty (a timer that observes only a clock). An **account** is the identity through which the bot acts: an address, a username, a key. A **person** is the comparison class. Persons act through accounts too, and differ from bots in where their actions come from, not necessarily in what the actions look like.

### 2.2 Five families of measure

1. **Description (D).** How much information does it take to specify the bot? The ideal is Kolmogorov complexity, the length of the shortest program that produces the object [4]. It cannot be computed, so practice uses compressed size, parameter counts or lines of code. Bennett's logical depth refines it by asking how long the shortest program takes to run [5].
2. **Behaviour (B).** How much structure do the bot's actions show to an observer who sees only the actions? Options include the entropy of the gaps between actions, the entropy rate of the action stream, statistical complexity [6] and predictive information [7]. The last two were built to separate structure from randomness: a coin-tossing process has maximal entropy and no structure.
3. **Sensing (S).** How much does the bot learn about the world it acts in? Ashby's law of requisite variety says a regulator can remove from outcomes at most the variety it absorbs through its sensors [1]. Touchette and Lloyd made this exact: each bit a controller gathers about a system can reduce the system's entropy by at most one bit beyond what open-loop control achieves [3]. Sensing can be measured as mutual information between world and action, or by intervention: change the world and see whether the bot's action changes.
4. **Capability (K).** What does the bot achieve? This is the family of benchmarks and task scores. A recent example scores AI agents by the length of task, in human working time, that an agent completes half the time [20]. In markets, capability is profit.
5. **Distinguishability (H).** Can an observer tell the bot from a person? The Turing test [9], CAPTCHAs [10] and machine-learning bot detectors [13, 14] measure this.

Description and behaviour are **intrinsic** measures: they are computed from the bot or its output alone. Sensing and capability are **relational**: they depend on the world the bot acts in. Distinguishability is relational in a different way: it depends on the people the bot is compared with.

### 2.3 Detection as hypothesis testing

A detector sees an account's record and decides "bot" or "person". If the record is drawn from distribution P_B when a bot drives the account and P_H when a person does, the detector's best performance is set by how different the two distributions are.

- **Total variation distance** TV(P_B, P_H) is the largest difference in probability the two distributions give to any event. For any detector, the true-positive rate minus the false-positive rate is at most TV.
- The **Bhattacharyya coefficient** BC(P_B, P_H) = Σ √(P_B(z) P_H(z)) is 1 for identical distributions and 0 for distributions that never overlap. For n independent observations it becomes BC^n. With equal prior odds, the error of the best test is at most ½ BC^n [35].
- **Mutual information** I(X; Y) is the number of bits (or nats, with natural logarithms) that observing Y tells about X.
- **Hoeffding's inequality**: the mean of n independent values in [0, R] differs from its expectation by more than t with probability at most exp(−2nt²/R²) in each direction.

The links used below are standard: TV ≤ √(1 − BC²), and Pinsker's inequality TV ≤ √(D/2) for relative entropy D in nats [34].

### 2.4 Terms used below

- **Opportunity**: a moment when acting pays, such as a price gap that the first trader to act can close.
- **Field**: the other participants competing for opportunities.
- **Blind policy**: one that ignores the world, such as acting on a timer.
- **Camouflage**: activity added to make a bot's record look like a person's.
- **Farm**: many accounts run by one operator.
- **Fixed detector**: trained once on a set of known bots. **Adaptive detector**: retrained on the bots it now faces.
- **Asymmetric advantage**: something an honest party has that an attacker cannot get at the same price, such as a secret key.
- **Slack**: the gap between what a measure rewards and the goal it stands for.

---

## 3. State of the art

### 3.1 Intrinsic complexity

Kolmogorov defined an object's complexity as the length of its shortest description [4]. The definition is right in principle and impractical for bots: it cannot be computed, and it rates a random string as maximally complex. Bennett's logical depth [5] and Gell-Mann and Lloyd's effective complexity [8] address the second problem. Depth asks how much computation the shortest description needs. Effective complexity counts only the regularities, not the noise. Crutchfield and Young's statistical complexity [6] measures the memory an optimal predictor of a process needs. Bialek, Nemenman and Tishby's predictive information [7] measures how much the past tells about the future. All four agree that randomness is not complexity. A measure that rewards entropy will rate noise as sophisticated.

### 3.2 Sensing and regulation

Ashby's law says that only variety in a regulator can absorb variety in the disturbances it faces [1]. Conant and Ashby argued that every good regulator of a system must be a model of it [2], a result whose proof is narrower than its title. Touchette and Lloyd gave the information-theoretic form: feedback control gains over open-loop control at most the information the controller acquires [3]. For bots the lesson is direct. A bot that does not sense the world can do no better than a blind policy, however long its code.

### 3.3 Distinguishability: tests and detectors

Turing proposed judging machine intelligence by whether a judge can tell a machine from a person in conversation [9]. In a 2025 preprint reporting a pre-registered three-party test with five-minute conversations, GPT-4.5 prompted with a human persona was judged to be the human 73 per cent of the time, more often than the real humans it was paired with. ELIZA and GPT-4o were chosen 23 and 21 per cent of the time [12].

CAPTCHAs turned Turing's test around: a problem that people solve and machines cannot, used as a gate [10]. A 2023 study of 1,400 people solving 14,000 CAPTCHAs set human times and accuracies beside published bot attacks, and found bots ahead on accuracy and speed for every type it compared, with a tie on time for image-based reCAPTCHA. For distorted text, bots solved in under a second at 99.8 per cent accuracy against 9–15 seconds and 50–84 per cent for people [11]. The asymmetry the CAPTCHA relied on has gone.

Detectors trained on account features are the main tool on social media. Chu et al. used the entropy of gaps between posts, among other features, to sort accounts into human, bot and "cyborg" [13]. Botometer combined more than a thousand features [14]. Three findings matter here.

- **The arms race.** Cresci et al. found in 2017 that a new generation of social spambots passed Twitter's own detection, human judges and the academic tools of the day [15]. Cresci's ten-year review describes detection as a cycle in which each new detector is followed by bots that evade it [16]. Feng et al. showed in 2024 that text and profile edits guided by a large language model cut existing detectors' performance by up to 29.6 per cent [19].
- **False positives.** Rauchfleisch and Kaiser tracked Botometer scores for 4,134 accounts over three months. At a threshold of 0.76, with data resampled to a 15 per cent bot share and pooled across their datasets, 41 per cent of flagged accounts were human and 80 per cent of bots were missed. Scores drifted too: 7.4 per cent of German politicians crossed the threshold at least once [17].
- **What the benchmarks measure.** Hays et al. showed that shallow decision trees on a handful of features reach near state-of-the-art accuracy on most public bot datasets, and that the datasets generalise poorly to each other. They traced high accuracy to how each dataset was collected and labelled, not to basic differences between bots and people [18].

### 3.4 Capability

Hernández-Orallo surveys how to measure the abilities of machines, animals and people on one footing [21]. The most discussed recent measure for AI agents is Kwa et al.'s 50 per cent time horizon: the human working time of the tasks an agent completes half the time. It was about 50 minutes for the best model in early 2025 and had doubled roughly every seven months since 2019 [20]. Capability measures face Goodhart pressure of their own, because a benchmark that becomes a target is trained against. They have one property detectors lack: they score what the bot achieves, not what it looks like.

### 3.5 Bots in web3

Blockchain bots are well documented because their actions and payoffs are public.

- **Arbitrage and front-running.** Daian et al. documented bots competing in priority-gas auctions for decentralised-exchange arbitrage [22]. Torres, Camino and State found almost 200,000 front-running attacks in more than 11 million Ethereum blocks, with 18.41 million dollars of profit [23]. Qin, Zhou and Gervais measured about 540.54 million dollars of extracted value over 32 months, shared among 11,289 addresses. They also gave an algorithm for a "generalised front-runner" that copies and replaces pending transactions without understanding the victim's logic, and estimated that it would have earned 57,037 ether (about 35.37 million dollars) over the period [24].
- **Detection on chain.** Niedermayer, Saggese and Haslhofer built a taxonomy of financial bots on Ethereum (7 categories, 24 subcategories) and a labelled set of 137 bot and 133 human addresses. A random forest separated them with 83 per cent accuracy [25].
- **Wash trading.** Cong et al. found that wash trades averaged more than 70 per cent of reported volume on unregulated exchanges. They detected it through statistical regularities that genuine trading shows and fabricated trading lacks: first-digit distributions, round trade sizes and tail shapes [26].
- **Airdrop farming.** Messias, Yaish and Livshits studied nine large airdrops and found that in some cases up to 66 per cent of tokens were sold quickly, often in the recipient's first transaction after claiming. They attribute this mainly to farmers who optimise for eligibility [27]. For Hop Protocol's airdrop, the Hop team flagged 10,253 of 43,058 eligible addresses, partly by removing addresses linked in its transfer graph. Liu and Zhu proposed a research method combining behaviour similarity with funding-graph patterns, using Hop as a case [28]. Luo et al. analysed the reported attacker groups for Hop (150 groups, 3,551 addresses) and LayerZero (198 groups, 7,681 addresses). In Hop, 104 of 150 groups would have had positive expected profit, mostly under 200 dollars per address [29].

### 3.6 Measures under pressure

Strategic classification studies classifiers whose subjects change their features to be classified favourably [31]. Manheim and Garrabrant sort the ways a measure fails under pressure into four kinds [36]. The companion paper G1 (*Measures That Hold*) applies this to blockchain mechanisms. It finds that without an asymmetric advantage a mechanism cannot make cheating cost more than the honest route, and that a goal which can be checked directly can be measured with zero slack while a proxy cannot. Douceur showed that without a logically central authority, Sybil attacks (one party presenting many identities) remain possible except under unrealistic assumptions about resource parity and coordination among participants [33]. Adler et al. propose personhood credentials, which bind accounts to verified people instead of trying to spot bots [32].

### 3.7 What is missing

Each literature has its measure, and none compares it with the others on the same bots. Complexity theory warns that entropy is not structure but does not discuss detection. Detection research reports accuracy against labels, and Hays et al. showed that the labels decide much of it. Cybernetics bounds what sensing buys but is rarely applied to bots. Web3 measurement documents what bots earn but not how earnings relate to what bots look like. No source asks the question that links them: *when is a bot's usefulness visible to a detector, and what does it cost the bot to hide it?*

---

## 4. Investigation

This section builds synthetic bots whose construction is known, scores each with all five families, and proves four propositions about what the scores can and cannot show. The simulations do not reproduce any real platform. They are controlled experiments: because each bot's construction is known, a measure's verdict can be checked against the truth.

### 4.1 The model

The world runs for six hours (21,600 seconds) per account. **Opportunities** open at random times (Poisson; one per 120 seconds in the normal world, one per 1,200 in a calm world, one per 30 in a volatile one). Each is worth 1. A crowd of other traders, the **field**, submits a trade for an open opportunity after an exponential delay with mean 12 seconds. A field trade is visible as pending from 2 seconds before it lands, or from the opening if that is later, as in a public mempool. An opportunity not taken within 30 seconds expires. **Capture rule:** an account captures an opportunity if it makes *any* action after the opening and before both the field's trade and expiry. One action can capture several overlapping opportunities. Every action costs a fee of 0.05.

A synthetic **person** acts in two ways. Background activity follows a renewal process with lognormal gaps (median 400 seconds, log-sd 1.3). For each opportunity, the person notices it with probability 0.3 and, if so, acts after a lognormal delay (median 6 seconds, log-sd 0.5). These parameters are plausible assumptions, not estimates from data.

Seven bots span the families:

| Bot | Senses | Construction |
|---|---|---|
| timer | nothing | acts every 60 s |
| random clicker | nothing | acts at Poisson times, mean gap 60 s |
| replay | nothing | replays a person's recorded activity from another day |
| reactive, fast | opportunities | acts 0.3 s after every opening |
| reactive, mimic | opportunities | acts on every opportunity with the person's delay distribution, plus person-like background activity |
| copier | the field's pending trades | sends a copy of each pending field trade 0.5 s after it appears, so the copy lands first |
| copier with camouflage | the field's pending trades | as above, plus person-like background activity |

The copier is a toy version of Qin et al.'s generalised front-runner [24]. It never looks at an opportunity. It watches for someone else's trade and copies it.

The measures (exact code in Appendix A):

- **D**: compressed size in bytes of the bot's program text with comments removed, plus its parameters and any stored data. The program text is the whole function for the bot's construction, so it includes branches a given bot does not use, such as camouflage code in the fast reactor. D therefore measures the construction more than the individual bot.
- **B gaps**: entropy in bits of the gaps between actions, in 24 logarithmic bins from 0.1 s to 10⁵ s. **B rate**: entropy rate of the action stream in 1-second bins, estimated as H(8-second blocks) − H(7-second blocks), in bits per second.
- **S_mi**: mutual information, in millibits per second, between "an opportunity opened within the last 30 s" and "the account acted in this 1-second bin". **S_int** (interventional sensitivity): rerun the same bot, with the same random streams for everything that does not depend on opportunities, in the same world with the opportunities removed. S_int is the drop in the probability of acting within 30 seconds of an opportunity's opening time.
- **K**: opportunities captured, minus fees, per opportunity.
- **H**: bot probability from a logistic detector on six features a platform can see: the log mean, coefficient of variation and entropy of gaps; the share of opportunities followed by an action within 30 s; the log median reaction delay (30 s if none); and the share of actions within 2 s of an opening. The fixed detector is trained on 150 persons against about 156 accounts of six naive bots: timers at 60 s and 300 s, random clickers at mean gaps of 60 s and 600 s, a reactor at 0.3 s, and a reactor at 1 s with random false alarms.

### 4.2 The measures come apart

**E1.** Table 1 gives the mean of 20 accounts per agent in the normal world. Standard errors are small for every entry except the B gaps column, where differences below about 0.05 bits are within noise.

*Table 1. Five families of measure on a person and seven bots (normal world).*

| Agent | D (bytes) | B gaps (bits) | B rate (bits/s) | S_mi (mbit/s) | S_int | K | H |
|---|---|---|---|---|---|---|---|
| person | 207 | 3.01 | 0.034 | 3.3 | 0.33 | 0.174 | 0.14 |
| timer | 95 | 0.00 | 0.119 | 0.0 | 0.00 | 0.080 | 0.99 |
| random clicker | 116 | 3.05 | 0.122 | 0.0 | 0.00 | 0.067 | 0.79 |
| replay | 380 | 2.97 | 0.034 | 0.0 | 0.00 | 0.018 | 0.63 |
| reactive, fast | 354 | 3.00 | 0.068 | 17.8 | 1.00 | 0.926 | 0.92 |
| reactive, mimic | 375 | 3.02 | 0.076 | 14.4 | 0.97 | 0.541 | 0.02 |
| copier | 295 | 3.02 | 0.063 | 16.2 | 0.93 | 0.847 | 0.23 |
| copier + camouflage | 303 | 3.03 | 0.071 | 13.0 | 0.90 | 0.843 | 0.19 |

Each family crowns a different bot. Replay has the longest description, because it stores a person's whole day, and it is the least capable bot. The random clicker has the highest entropy rate and senses nothing. The timer looks most like a bot to the detector. The mimic is the hardest bot to detect and earns three times what a person earns. The copier earns almost five times what a person earns, has a shorter program than either reactive bot, and the detector scores it close to a person.

**Observation 1 (the families rank bots differently).** For each of the ten pairs of families, some pair of bots in Table 1 is ordered one way by one family and the opposite way by the other. D and B: replay against random clicker, on B rate. D and S, and D and K: replay against copier. D and H: timer against mimic. B and S: random clicker against fast reactor, on B rate. B and K: random clicker against copier, on B rate. B and H: random clicker against fast reactor, on B rate. S and K: mimic against copier, on S_int. S and H: timer against fast reactor. K and H: timer against mimic. *(Status: measured.)*

So no family is an increasing function of another on these bots. "Sophistication" names a family, not a quantity. A claim that bots are becoming more sophisticated is empty until it says which measure rose.

Two more points from E1:

- **Behaviour borrows from the world.** The fast reactor's entropy rate is 0.009 bits per second in the calm world and 0.206 in the volatile one, a 23-fold change with the bot unchanged. A reactive bot's output inherits the structure of what it reacts to. The behavioural complexity of a sensing bot measures its world as much as the bot. *(Status: measured.)*
- **Detection depends on the world too.** The same fast reactor scores 0.30 on the fixed detector in the calm world and 0.99 in the volatile one, because with few opportunities there are few fast reactions to see. *(Status: measured.)*

### 4.3 Usefulness tracks what a bot senses

**E2.** A zoo of 300 bots was drawn at random from the five constructions, with random parameters: delays from 0.1 to about 30 seconds, reliability from 5 to 100 per cent, false-alarm rates, camouflage, and timer periods and click rates over three orders of magnitude. Table 2 gives rank correlations with capability.

*Table 2. Spearman correlation with capability K, 300 random bots.*

| | D | B gaps | B rate | S_mi | S_int | H |
|---|---|---|---|---|---|---|
| all 300 bots | 0.47 | 0.40 | 0.20 | 0.81 | 0.83 | −0.35 |
| within the 145 reactive bots | −0.11 | | | | 0.76 | −0.01 |
| within the 42 copiers | −0.14 | | | | 0.76 | 0.69 |

Both sensing measures track capability closely, across the zoo and within each construction. Description tracks capability across the zoo only because the constructions that sense have longer programs than timers and clickers. Within a construction it is unrelated or slightly negative. Across the zoo, more capable bots get *lower* bot scores from the fixed detector (−0.35): they are harder for it to spot, because it was trained on bots that were fast or blind. Within the copiers the sign reverses (0.69): faster copiers react more like the fast bots in its training set. *(Status: measured.)*

One caution. In this world capability requires acting soon after an opening, and S_int measures exactly that, so part of the correlation is built into the task. The correlation illustrates the next proposition, which does not depend on the simulation.

**Proposition 2 (sensing bounds the gain over blind play).** Consider one decision. The bot chooses an action a, the payoff u(a, X) lies in [0, R] and depends only on the action and the relevant state X of the world, and the bot observes Y before choosing. Then the best expected payoff using Y exceeds the best blind expected payoff by at most R·√(I(X; Y)/2), with I in nats. The same holds with Y replaced by the bot's action A, giving R·√(I(X; A)/2), which is smaller or equal.

*Proof.* For any action a and observation y, E[u(a, X) | y] − E[u(a, X)] ≤ R·TV(P_{X|y}, P_X). Taking the best action for each y and averaging, the gain over the best blind action is at most R·E_y TV(P_{X|y}, P_X). By Pinsker's inequality TV ≤ √(D/2), and by Jensen's inequality E_y √(D(P_{X|y} ‖ P_X)/2) ≤ √(E_y D/2) = √(I(X; Y)/2). The policy's payoff depends on Y only through A, so the same argument conditioned on A applies, and I(X; A) ≤ I(X; Y) by data processing. ∎ *(Status: derived from standard inequalities [34]; a payoff version of Touchette and Lloyd's bound [3].)*

S_mi in the simulation is a per-second analogue of I(X; A), not the exact quantity in the proposition. The bound is loose, and it gives the direction. A bot that gathers no information about its task can be no more useful than a blind policy, and how much more useful it can be is limited by what it learns. This is the sense in which a bot's usefulness is tied to its complexity *in the fullest sense*: the relevant complexity is relational, the task-relevant variety the bot absorbs from the world and turns into action. That is Ashby's requisite variety applied to a bot.

**What a bot borrows counts.** The copier does not observe opportunities. It observes the field's pending trades, which carry the field's sensing of opportunities. Its interventional sensitivity to opportunities is 0.93, close to the fast reactor's 1.00, because removing opportunities removes the trades it copies. Its program is shorter than either reactive bot's. Qin et al.'s generalised front-runner is the real case: a bot that understands nothing of its victims' strategies and was estimated to earn tens of millions of dollars by reading their transactions [24]. An intrinsic measure rates such a bot as simple. A relational measure rates it as what it is, a bot that lives on other agents' sensing. *(Status: measured; the real case established.)*

Blind play can still earn. Proposition 2 bounds the gain over the best blind policy, not the blind policy's own payoff. In the volatile world the timer earns 0.161 per opportunity, because when opportunities are dense, acting often pays without looking: this is Touchette and Lloyd's open-loop baseline [3]. In the calm world the same timer loses 0.991 per opportunity in fees. *(Status: measured.)*

### 4.4 Detectors measure difference from people

A detector is a classifier between P_B and P_H, and its verdict depends on the bot only through the distribution of what it sees.

**Proposition 3 (what a detector can see).**
(a) For any detector, the true-positive rate minus the false-positive rate is at most TV(P_B, P_H) on the features it observes. A bot whose observed record has the same distribution as a person's cannot be told from a person by that record, whatever its D, S or K.
(b) Define a record's **lift** as P(an action within 30 s after an opening) − P(an action within 30 s after a random time), both computed from the observed record. If a bot's actions are independent of the opportunity process, its lift is zero. A detector that observes actions together with opportunities can therefore tell such a bot from any person whose lift is positive, however closely the bot copies the person's activity pattern. A bot that matches a positive lift must act in a way that depends on the opportunities, so it must sense them, directly or through other agents.

*Proof.* (a) follows from the definition of total variation. (b) If actions are independent of opening times, the conditional probability of acting in a window after an opening equals the unconditional probability for a window of the same length, so the lift is zero. A person with positive lift and a bot with zero lift differ in the expected value of an observable statistic, so the distributions of their records differ and, by (a), some detector separates them better than chance, with separation growing in the number of openings observed. Matching a positive lift requires dependence between actions and openings, which is sensing. ∎ *(Status: derived.)*

Replay shows the point. Its gaps match a person's almost exactly (2.97 bits against 3.01; entropy rate 0.034 against 0.034). But it reacted to a different day's opportunities, so its lift is near zero, and the fixed detector gives it 0.63 against a person's 0.14. Copying what a person *looks like* is cheap. Copying what a person *does in response to the world* requires sensing the world. A person's responsiveness to their own world comes free. A bot must buy it, by sensing the same world or by hiring a person. *(Status: measured.)*

Proposition 3(a) also explains Hays et al.'s finding [18]. If labelled bot datasets were collected in ways that make P_B and P_H differ on a few cheap features, a shallow tree on those features reaches high accuracy. That accuracy measures the gap between the datasets, not a property of bots in general.

### 4.5 Usefulness leaks

The mimic in Table 1 is the most useful bot the fixed detector misses. It matches a person's reaction delay and adds a person's background activity, and the fixed detector gives it 0.02. It also reacts to *every* opportunity, where a person reacts to three in ten. That reliability is where its extra earnings come from, and the record shows it. The fixed detector does see the reaction share, but its training bots were timers and clickers that rarely reacted, so it learned that a high reaction share means a person. It saw the right channel and learned the wrong sign.

**E3.** A camouflaged reactive bot was slowed step by step from 0.3 to 9 seconds, at reliability 1 (reacts to every opportunity) and 0.3 (as often as a person). For each setting, the fixed detector was applied at a threshold giving 1 per cent false positives on persons. An adaptive detector was retrained on 30 accounts of that bot against 30 persons and tested on 30 more of each, averaged over five random splits.

*Table 3. Capability against detectability (60 accounts per setting; a person's K is 0.185 in this run, against 0.174 in Table 1, from different random worlds).*

| Delay (s) | K, reliability 1 | Fixed detector catches | Adaptive AUC | K, reliability 0.3 | Fixed detector catches | Adaptive AUC |
|---|---|---|---|---|---|---|
| 0.3 | 0.913 | 100% | 1.00 | 0.303 | 100% | 1.00 |
| 1 | 0.854 | 100% | 1.00 | 0.285 | 100% | 1.00 |
| 2 | 0.778 | 45% | 1.00 | 0.264 | 98% | 1.00 |
| 3 | 0.706 | 0% | 1.00 | 0.241 | 27% | 1.00 |
| 4.5 | 0.616 | 0% | 1.00 | 0.214 | 0% | 0.98 |
| 6 | 0.541 | 0% | 1.00 | 0.189 | 2% | 0.51 |
| 9 | 0.425 | 0% | 1.00 | 0.150 | 5% | 1.00 |

At reliability 1, the fixed detector misses every bot with a delay of 3 seconds or more, including one that earns 3.8 times what a person earns. The adaptive detector catches every bot that differs from a person, including bots slower than people. The one setting it cannot catch (reliability 0.3, delay 6 s) is an exact copy of the person, and it earns what a person earns: 0.189 against 0.185. Catch rates of a few per cent rest on 60 accounts and are noisy. *(Status: measured.)*

The proposition behind the pattern:

**Proposition 4 (usefulness leaks).** Let each opportunity give an account a payoff in [0, R] that can be computed from the public record, with payoffs independent across opportunities. Let a person's expected payoff per opportunity be μ_H, and a bot's μ_H + Δ with Δ > 0.
(a) The test "flag the account if its mean payoff over n opportunities exceeds μ_H + Δ/2" needs to know only μ_H. Its false-positive rate and its miss rate are each at most exp(−nΔ²/(2R²)).
(b) On one opportunity's record, TV(P_B, P_H) ≥ Δ/R and BC(P_B, P_H) ≤ √(1 − Δ²/R²). With n opportunities and equal priors, the best test's error is at most ½ BC^n ≤ ½ (1 − Δ²/R²)^{n/2}.

*Proof.* (a) Apply Hoeffding's inequality with t = Δ/2 to the person's mean and to the bot's. (b) The payoff is a function of the record with values in [0, R], so |E_B u − E_H u| ≤ R·TV, which gives TV ≥ Δ/R. The inequality TV ≤ √(1 − BC²) gives the bound on BC, BC multiplies over independent records, and the best test's error is at most ½ BC^n [35]. ∎ *(Status: derived.)*

On a blockchain the payoff condition usually holds, because captures, transfers and fees are public. The proposition then says that **a bot that is more useful than a person per account, in a way the record shows, cannot stay hidden from a detector that watches long enough and looks at the right channel.** Part (a) is the practical version, because a platform can estimate μ_H from people without knowing anything about the bots. This is the precise form of "veracity goes asymptotic": the detector's resource is observations, and its reliability tends to one as they grow, unless the bot gives up its edge.

**E4.** Proposition 4 uses only the payoff, so it guarantees a minimum of detectability. A detector that sees the full record (whether the account reacted, and how fast) does better. E4 uses a stylised per-opportunity version of the model, with reactions only, no background activity and no fees, and computes the error of the optimal likelihood-ratio test on the full record, with 4,000 simulated accounts per side. Payoffs are gross of fees, so R = 1.

*Table 4. Error of the best detector against the number of opportunities observed.*

| Bot | Value per opportunity (person 0.177) | Full-record BC | n = 1 | 10 | 50 | 200 | Full-record bound ½BC^n at 200 | Payoff-only bound (a) at 200 |
|---|---|---|---|---|---|---|---|---|
| reacts always, 3 s | 0.761 | 0.431 | 0.110 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| reacts 30%, 4.5 s | 0.201 | 0.988 | 0.463 | 0.321 | 0.143 | 0.013 | 0.043 | 0.946 |
| reacts 40%, 6 s | 0.236 | 0.995 | 0.451 | 0.363 | 0.224 | 0.070 | 0.165 | 0.711 |
| exact copy of person | 0.177 | 1.000 | 0.500 | 0.500 | 0.500 | 0.500 | 0.500 | — |

A bot with an edge of 0.024 per opportunity (0.201 against 0.177) is caught with 1.3 per cent error after 200 opportunities, about seven hours at the normal rate. A bot with a large edge is caught almost at once. The exact copy is never caught, and has no edge. The payoff-only bound is far weaker than the full-record test for small edges: it needs thousands of opportunities where the full record needs hundreds. *(Status: measured.)*

**Three ways out.** Each assumption of Proposition 4 is a way for a bot to stay hidden.

1. **No edge per account (Δ → 0).** The bot is no more useful than a person through any one account. It can then be useful only through numbers: a farm (§4.7).
2. **An edge the record does not show.** The payoff arrives where the detector cannot see it: off-chain, through influence on other people, or in a later account. Influence operations on social media are mostly of this kind, which helps explain why detection there is harder than on chain. *(Judgement.)*
3. **Few observations per identity (small n).** The bot changes identity before evidence builds up (§4.6).

A partial fourth way out is a detector watching the wrong channel, or learning the wrong sign, as the fixed detector did. That is the arms race of §3.3. Proposition 4 says the race is not symmetric. Camouflage on channels unrelated to usefulness is cheap (the mimic's background activity costs it nothing), but camouflage on the channel that carries the usefulness costs the usefulness itself.

### 4.6 Fresh identities reset the evidence

Proposition 4 makes the detector's error depend on n, the number of observations of one identity. A new identity starts at n = 0. This is S. Lavi's "asymmetric advantage given freely to new identities" in detection terms: each new account gets the benefit of the doubt. If identities are free, a bot can always leave before it is caught.

**Proposition 5 (identity cost limits the rate of excess, not its existence).** Use the test of Proposition 4(a) with target error ε, so an identity with edge Δ is flagged after about n*(Δ) = C/Δ² opportunities, where C = 2R² ln(1/ε). Suppose a bot can choose its edge Δ, abandons each identity when flagged, and pays c for each new identity. Measured against running one person-like account, its excess per opportunity is about Δ − c/n*(Δ) = Δ − cΔ²/C. This is positive for any Δ < C/c and is largest at Δ = C/(2c), where it equals C/(4c).

*Proof.* Each identity yields edge Δ for n* opportunities and costs c, so the excess per opportunity is Δ − c/n*. Substituting n* = C/Δ² and maximising the quadratic in Δ gives the stated optimum. ∎ *(Status: derived. Assumes independent observations, a detector using only the person's mean, and equal treatment of false positives and misses. A detector using the full record catches each edge sooner, which lowers C. With a low base rate of bots the detector needs a lower ε, which raises C logarithmically.)*

Two things follow. First, identity cost is not a wall. A bot facing a high identity price lowers its edge, lasts longer per identity, and keeps an excess that falls as 1/c. Raising identity costs tenfold cuts the best rate of excess tenfold, but does not remove it. A parallel synthesis in this project reached the same result by simulation, with c times the bot's profit staying roughly constant as c ran from 10 to 1,000. Second, for fixed bots the numbers are small. With the full-record test of E4 at ε = 1 per cent, the slightly faster bot (BC = 0.988, Δ = 0.024) is flagged within about 320 opportunities and gains about 7.5 opportunity-values over a person in that time. The fast, reliable bot (BC = 0.431, Δ = 0.585 before fees) is flagged within about 5 and gains about 2.7. Unless they adjust their edge, both stop gaining from rotation once an identity costs more than about eight opportunity-values. *(Status: derived; the example computed from E4.)*

This is where the bot problem and the Sybil problem meet. Detection is asymptotic in observations *per identity*, so it protects only as far as identities are not free. The companion review of paper 4 (*One Person, One Key?*, the series paper on Sybil resistance) reaches the matching conclusion from the other side: the cost of a fake identity is capped by the price at which real people rent out their own. *(Status: synthesis.)*

### 4.7 A farm's signal is in what its accounts share

A farmer who cannot make one account more useful than a person can run many accounts, each no better than a person. Each account then passes Proposition 3(a), and the farm's usefulness comes through numbers. This is the airdrop case: eligibility criteria are measures, and farmers meet them in bulk [27, 29].

The signal is no longer in any one account. It is in what the accounts share: one script looping over them, one funder, one withdrawal pattern. Detection moves from the account to the pair, from a single account's distribution to a joint one.

**E5.** A farm of 40 accounts was simulated. Each account has a person's background activity (the renewal process of §4.1), except that a share ψ of its actions is replaced by the farm's batch times, which every account fires within ±5 seconds. For a pair of accounts, the detector counts co-actions within 5 seconds and compares the count with what two independent accounts with the same activity levels would show (a z-score). Table 5 gives the AUC of farm pairs against honest pairs, with 120 farm pairs and 120 honest pairs per cell.

*Table 5. Detecting a farm from shared timing: AUC by shared share ψ and observation length.*

| ψ | 1 h | 6 h | 24 h | 7 days |
|---|---|---|---|---|
| 0 | 0.47 | 0.53 | 0.50 | 0.49 |
| 0.005 | 0.52 | 0.43 | 0.60 | 0.77 |
| 0.01 | 0.59 | 0.57 | 0.66 | 0.89 |
| 0.02 | 0.51 | 0.75 | 0.76 | 0.98 |
| 0.05 | 0.58 | 0.80 | 0.91 | 1.00 |
| 0.10 | 0.72 | 0.79 | 0.99 | 1.00 |

Over an hour, even a farm with one action in ten shared is hard to spot. Over a week, one action in a hundred shared gives an AUC near 0.9. With no sharing, the farm cannot be detected this way. *(Status: measured; AUCs near 0.5 vary by about ±0.07 between cells.)*

The reason is the same as in Proposition 4, one level up. If each account makes about n actions in the window, the shared actions add about ψn co-actions to a pair, while the chance coincidences vary by about the square root of their expected number, which is proportional to √n. The z-score therefore grows roughly as ψ√n, and detection becomes reliable with time. To stay hidden the farm must drive ψ towards zero, which means running its accounts independently: separate funding, schedules and infrastructure, and in the limit separate operators. Independence is what costs a farm money. The companion paper *What a Personhood Check Verifies* (`companions/what-personhood-verifies.md`, Proposition 7) derives the same requirement for a group of N accounts under a one-factor Gaussian model: to escape a test over the whole group, the residual correlation per pair of accounts must fall roughly as 1/N, so hiding coordination costs more per account as the farm grows. Hop's team used the transfer graph [28], and in Luo et al.'s data, 74 of 150 Hop groups and 161 of 198 LayerZero groups had more than half their addresses in sequential transfer chains [29]. Funding is probably the shared resource farms find hardest to separate, because separate funding means separate capital or separate exchange accounts, which are themselves identity-checked. *(Status: measured in simulation; the deployed evidence established; the remark on funding a judgement.)*

### 4.8 The web3 cases, read through the propositions

- **Arbitrage and front-running bots** have large edges and public payoffs. By Proposition 4 they are easy to detect, and researchers do identify them with simple heuristics on public data [23, 24]. They are not hidden because nothing excludes them: the protocol does not care who captures an arbitrage. Here detection is easy and exclusion is not wanted. Detecting and excluding are different decisions.
- **The generalised front-runner** is a copier: low intrinsic complexity, high borrowed sensing, high capability. A detector that sees the mempool and the chain together sees it land just ahead of the trade it copied, a relational feature.
- **Wash-trading bots** were caught through statistical regularities in trade sizes and digits [26]. These are appearance features. The fabricated volume is the payoff, and it is not tied to those regularities. Proposition 4 gives no protection to such tests: once the regularities are known, a wash trader can draw sizes from a realistic distribution at no cost. This predicts that the published tests will weaken as they are learned. *(Status: conjecture.)*
- **Airdrop farms** are the first way out of §4.5: no edge per account, usefulness through numbers. Their signal is joint (§4.7). The quick selling that Messias et al. measured [27] is a usefulness feature, since the farmer's payoff is the sale, but it shows only after the airdrop is paid.
- **On-chain bot classifiers** such as Niedermayer et al.'s [25] report 83 per cent accuracy on 270 labelled addresses. By Proposition 3(a), and given Hays et al. [18], such a figure measures the difference between the labelled sets. It needs testing against bots built to evade it before it can be read as a property of bots.

### 4.9 Findings

- **F1.** "Bot complexity" names five families of measure that answer different questions. On bots of known construction each family ranks the bots differently. *(Measured: Observation 1, E1.)*
- **F2.** A bot's usefulness tracks relational complexity, what it senses and acts on, including what it borrows from other agents' sensing. It does not track description length or behavioural entropy. The gain over blind play is bounded by the information gathered. *(Derived and measured: Proposition 2, E2.)*
- **F3.** Detectors measure difference from people. Copying a person's activity fools a detector that ignores the world. Matching a person's response to the world requires sensing it. *(Derived and measured: Proposition 3, E1.)*
- **F4.** Usefulness leaks. A bot more useful per account than a person, in a way the record shows, is caught by a test on mean payoff, with error falling exponentially in observations, if its edge is above the floor set by variation among people (§4.10). The bots that escape are no more useful per account than people, earn off the record, or change identity. *(Derived and measured: Proposition 4, E3, E4.)*
- **F5.** Detection is asymptotic per identity, so identity cost limits how much excess a bot can take. It limits the rate, about C/(4c) per opportunity, not the possibility, because a bot can lower its edge to last longer. *(Derived: Proposition 5.)*
- **F6.** A farm of person-like accounts shows in what its accounts share, and that signal grows with observation time unless the farm pays for independence. *(Measured: E5.)*

### 4.10 Limits and sensitivity

- **The person model is assumed, not fitted.** Real people vary more, which widens P_H, raises the overlap with bots and slows detection. Propositions 2–5 do not depend on the generator. The numbers in Tables 1–5 do.
- **Variation among people sets a floor on the detectable edge.** If people's own mean payoffs vary with standard deviation σ, a platform that flags at most a share q of people must set its threshold near the (1 − q) quantile of people's means. However long it watches, it then misses any bot whose edge is below about z_q·σ, where z_q is the corresponding normal quantile. Proposition 4 compares the bot with the population it must pass as, and a skilled person sets the bar. *(Derived, for normally distributed means. The parallel synthesis in this project reports the same floor by simulation.)*
- **Real detectors estimate the comparison class** from labelled data, which Hays et al. show is the hard part [18]. The detectors here know it exactly.
- **Independence across observations** is assumed in Propositions 4 and 5. Bots that vary their behaviour over time, or earn off the record, fall outside them.
- **D is crude.** It is computed from the code for each bot construction and so measures the construction more than the individual bot. E2's within-construction correlations are the fairer test of D, and they are near zero.
- **E5 uses only timing.** Real farms also share funding and contracts, which makes them easier to detect, and can add noise to timing, which makes them harder.
- **Small samples.** Single-run figures from 30–60 accounts (the catch rates of a few per cent in Table 3, AUCs near 0.5 in Table 5) are noisy.

---

## 5. The four lenses

### 5.1 Technical

The technical result is a change of target. Detection systems try to classify bots by appearance. The propositions say appearance is the cheapest thing for a bot to change and usefulness the most expensive. A detector should therefore be built on the channel where the bot's payoff shows. It should see actions alongside the world they respond to, and look at pairs and groups as well as single accounts. Interventional tests are the strongest sensing measure: change the world with a decoy opportunity or a test transaction, and see who responds. A bot cannot fake the response without sensing. *(Judgement.)*

### 5.2 Economic

The economics come down to two prices: the bot's edge per account Δ and the cost of a new identity c. Proposition 5 caps the best excess rate at about C/(4c). A protocol can act on either price. Lowering Δ (batch auctions, randomised ordering, encrypted mempools) shrinks what bots can take per account. Raising c (deposits, personhood credentials, aged accounts) shrinks the rate at which they can take it across accounts. Airdrops that pay per account with free accounts set c near zero and invite farms. The quick sales Messias et al. measured [27] are consistent with that. *(Derived and judgement.)*

### 5.3 Institutional

Detection has false positives, and they fall on people. In Rauchfleisch and Kaiser's data, 41 per cent of flagged accounts were human at a common threshold [17]. On chain, a Sybil filter that wrongly excludes a real user takes away a payment. Proposition 4 suggests a fairer rule: act on usefulness that shows, not on appearance. A person who happens to post at regular times is not a bot. An account that captures every arbitrage within 300 milliseconds almost certainly is. The personhood-credential proposal [32] goes further and does not exclude useful bots at all. It binds each bot to an accountable person. That changes the question from "is this a bot?" to "whose bot is this?", which is closer to what institutions need to know. *(Judgement.)*

### 5.4 Human and ecological

Most bots in this paper compete with people for the same opportunities. In the simulation a fast bot nets 0.93 per opportunity, which means it takes almost every opportunity people would otherwise have had a chance at. Where bots are useful to their operators they are often costly to others: front-running takes from the trader it runs ahead of [23], farms dilute airdrops meant for users [27], and fabricated volume misleads investors [26]. The ecological footprint is small next to mining but not zero, because priority-gas auctions and spam transactions consume blockspace that everyone pays for [22]. What this paper cannot settle is which bots a community wants. That is a question about purposes, and measurement cannot answer it. *(Judgement.)*

---

## 6. Synthesis

Description and behaviour measure a bot's program and output. Sensing measures its coupling to the world, capability what it achieves, and distinguishability its difference from people. These come apart on bots of known construction. Under optimisation pressure they hold to different degrees:

- **Description and behaviour** do not hold. They are not tied to usefulness, so a bot builder can move them freely. Entropy in particular rewards noise.
- **Distinguishability on appearance** does not hold either. Camouflage on channels unrelated to usefulness is close to free, and the arms race of §3.3 is the record of that.
- **Distinguishability on usefulness** holds, in the asymptotic sense. A bot more useful per account than a person, in a way the record shows, is caught with error falling exponentially in observations (Proposition 4), if its edge is above the floor set by variation among people (§4.10).
- **Sensing and capability** hold best, because they measure what the bot is for. Capability measured on outcomes that can be checked directly has the zero-slack property G1 found for verifiable goals. Sensing measured by intervention cannot be faked without sensing.

S. Lavi's three-part framing (§1) stands, in these precise forms:

1. *A bot's usefulness is often related to its complexity in the fullest sense.* Yes, if "fullest sense" means relational complexity: what the bot senses and acts on, including what it borrows from other agents. No, if it means program length or behavioural randomness (Proposition 2, E2).
2. *The interesting Sybil problem is distinguishing bot signal from noise.* Yes, and the propositions say where the signal is: in the channel that carries usefulness, in the response to the world rather than the activity pattern, and for farms in what accounts share rather than in any one account (Propositions 3 and 4, E5).
3. *Veracity goes asymptotic when the attacker must solve the asymmetric advantage given freely to new identities.* Yes. Detection becomes asymptotic in observations per identity, and a new identity resets the evidence. Detection holds against a bot only to the extent that its edge shows in the record and new identities cost money. Even then identity cost limits the rate of excess rather than ending it (Proposition 5).

The companion review of paper 4 conjectured that detection would erode against capable bots. The finding here is more specific. Detection on appearance erodes against any bot worth the effort of camouflage. Detection on usefulness gets *easier* as capability per account rises. The bots that stay hidden are those that are no more capable per account than people, or no more capable than the most skilled people in the comparison class (§4.10).

Confidence: high for Propositions 2–5, which are proved under the stated assumptions. Medium for Observation 1 and the sizes of the effects in Tables 1–5, which depend on an assumed person model. Low for the web3 predictions in §4.8, which are untested.

---

## 7. The strongest case against

**"Real people are too varied for any of this to work."** The strongest objection is that P_H is not one distribution. People range from occasional users to professional traders who react in under a second. A detector that sees a fast, reliable account cannot tell a bot from a skilled person, so Proposition 4's "person" is a fiction.

The objection is right about the fiction and partly right about the conclusion. Proposition 4 compares a bot with the population it must pass as. If that population includes skilled traders, the floor of §4.10 applies: a bot whose edge over the typical person is below about z_q·σ is never flagged, however long it is watched. Variety among people is therefore the main limit on detection, not a detail. What it does not change is the structure. An edge over the most skilled people the platform will tolerate, shown in the record, still becomes visible with enough observations. And where skilled people and bots do the same thing, "is this a bot?" may be the wrong question. "Is this one actor or many?" (uniqueness) and "who answers for it?" (binding) matter more. *(Conceded in part.)*

**"Language-model agents break the model."** Modern agents can imitate a person's responses to the world, not just their activity, because they read the same pages people do. That is covered by Proposition 3(b): such an agent senses the world, so it pays the sensing cost, and Proposition 4 applies to whatever edge it has. An agent exactly as useful as a person through one account is undetectable, and also no threat at that scale. An agent that is more useful leaks. What language-model agents change is that sensing becomes cheap, which makes the identity cost c the deciding variable. *(Answered.)*

**"Detection is the wrong goal."** Most useful bots should perhaps not be excluded at all, and a framework built around detection serves gatekeepers. The paper partly agrees (§5.3). The propositions are as useful to someone deciding which bots to tolerate as to someone deciding which to exclude, because they say which bots *can* be told apart. *(Partly conceded.)*

---

## 8. What would change the conclusion

- **A capable bot that stays hidden on its usefulness channel**, with a public payoff, over many observations and against an adaptive detector. That would contradict Proposition 4 and point to a violated assumption, most likely dependence between observations.
- **Evidence that published wash-trading tests stayed effective** after they became known. That would contradict the §4.8 conjecture and suggest the regularities are tied to the payoff after all.
- **A measured link between intrinsic complexity and usefulness** among bots that sense equally, for example on Niedermayer et al.'s labelled set. That would weaken F2.
- **Field data on farms** showing timing synchrony undetectable over weeks even with shared funding. That would weaken F6.
- **A deployed system where raising identity costs did not lower bot excess.** That would challenge Proposition 5's practical reading.

---

## 9. What is declined

- The paper does not measure bot prevalence on any platform. Its numbers come from synthetic worlds.
- It does not claim intrinsic complexity is worthless. Description length and logical depth may matter for other questions, such as how hard a bot is to build or audit.
- It does not claim that detection should be used to exclude bots. Section 5.3 argues that binding may often be better.
- It does not claim Proposition 2's bound is tight. It gives the direction and scale of the dependence, not its exact size.
- It does not evaluate any commercial detector or deployed Sybil filter for accuracy.

---

## Related papers in this series

*Measures That Hold* (companion paper G1) shows that without an asymmetric advantage a mechanism cannot make cheating cost more than the honest route, and that verifiable goals allow zero slack. Proposition 4 here is a detection version of its second point. The companion review of paper 4 (`companions/sybil-identity-review.md`) splits identity into binding (no one else can act as you), uniqueness (no one is many) and humanity (the actor is a person). This paper supplies the humanity part: what makes a bot detectable, and how that depends on identity cost. The companion paper built on that review, *What a Personhood Check Verifies*, cites Propositions 4 and 5 here and adds the cost of hiding coordination across many accounts. Paper 4 (*One Person, One Key?*) surveys Sybil resistance. Paper 28 (*Machines That Pay*) estimates how much of the payment volume on x402, a protocol for machine-to-machine stablecoin payments, was plausibly made by AI agents (0.6–7.5 per cent of the value left after filtering), which is itself a detection result with the limits Proposition 3 describes.

## First-anthology papers named in this paper

*Requisite Richness* applied Ashby's law to argue that a mechanism's richness must be at least its adversary's variety. This paper applies the same law to bots rather than mechanisms, and needs nothing from the earlier paper.

---

## Appendix A. Reproducing the numbers

All tables come from one script, `code/bot-complexity/bots.py`, which needs only Python 3 and numpy. `python3 -I bots.py > output.txt` reproduces `output.txt` exactly in about eight seconds. Random seeds are fixed in the code.

- **Table 1**: E1, "world: normal". The calm and volatile figures in §4.2 and §4.3 are the other two blocks of E1.
- **Table 2**: E2, including the within-construction lines.
- **Table 3**: E3. Adaptive AUC is the mean over five random 30/30 train/test splits.
- **Table 4**: E4: the optimal log-likelihood-ratio test, 4,000 accounts per side per cell. The values per opportunity come from 200,000 draws, and the payoff-only bound is exp(−nΔ²/2).
- **Table 5**: E5.
- **Proposition 5's example**: E4 prints n*(1%) = ln(50)/(−ln BC) and Δ·n* for each bot (320 and 7.50; 5 and 2.72).

---

## Claim status summary

| Claim | Status |
|---|---|
| Bots were 51% of web traffic in 2024; bad bots 37% | Established [30] (vendor data, dated) |
| GPT-4.5 judged human 73% of the time in a three-party Turing test | Established [12] (preprint) |
| Bots beat people on every CAPTCHA type compared, in accuracy and speed (time tie for image reCAPTCHA) | Established [11] |
| Botometer at threshold 0.76 (15% bot share): 41% of flagged accounts human, 80% of bots missed | Established [17] |
| Shallow trees reach near state-of-the-art on bot benchmarks, which generalise poorly | Established [18] |
| LLM-guided edits cut detector performance by up to 29.6% | Established [19] |
| Generalised front-runner copies without understanding; estimated 57,037 ETH | Established [24] |
| Wash trading averaged over 70% of volume on unregulated exchanges | Established [26] |
| Up to 66% of airdropped tokens sold quickly in some airdrops | Established [27] |
| Hop's team flagged 10,253 of 43,058 addresses | Established [28] |
| 104 of 150 Hop attacker groups had positive expected profit | Established [29] |
| Observation 1: the five families rank bots differently | Measured (E1) |
| Behavioural entropy rate of a reactive bot changes 23-fold with its world | Measured (E1) |
| P2: gain over blind play ≤ R√(I/2) | Derived |
| Sensing correlates about 0.8 with capability across 300 bots, and 0.76 within constructions; description near zero within constructions | Measured (E2) |
| P3: detectors bounded by TV; matching a person's lift requires sensing | Derived |
| Replay matches a person's gaps and is scored 0.63 | Measured (E1) |
| P4: a public edge Δ is caught by a mean-payoff test with error ≤ exp(−nΔ²/2R²) | Derived |
| Fixed detector misses bots with delays of 3 s or more, earning up to 3.8 times a person | Measured (E3) |
| Adaptive detector catches all but the exact copy | Measured (E3) |
| An edge of 0.024 is caught with 1.3% error after 200 opportunities | Measured (E4) |
| P5: identity cost c caps the best excess rate at about C/(4c) | Derived |
| Variation among people sets a floor of about z_q·σ on the detectable edge | Derived (normal means) |
| Farm with 1% shared actions detected at AUC 0.89 over a week | Measured (E5) |
| Published wash-trading tests will weaken as they are learned | Conjectured |
| Detectors should be built on usefulness channels, interventions and joint structure | Judgement |
| Binding useful bots to people may serve institutions better than excluding them | Judgement |

---

## References

All references checked 15 December 2026.

[1] Ashby, W. R. (1956). *An Introduction to Cybernetics*. London: Chapman & Hall. Ch. 11. http://pespmc1.vub.ac.be/books/IntroCyb.pdf

[2] Conant, R. C., and Ashby, W. R. (1970). Every good regulator of a system must be a model of that system. *International Journal of Systems Science* 1(2): 89–97. https://doi.org/10.1080/00207727008920220

[3] Touchette, H., and Lloyd, S. (2000). Information-theoretic limits of control. *Physical Review Letters* 84: 1156. https://doi.org/10.1103/PhysRevLett.84.1156 (arXiv:chao-dyn/9905039)

[4] Kolmogorov, A. N. (1965). Three approaches to the quantitative definition of information. *Problems of Information Transmission* 1(1): 1–7.

[5] Bennett, C. H. (1988). Logical depth and physical complexity. In R. Herken (ed.), *The Universal Turing Machine: A Half-Century Survey*, pp. 227–257. Oxford University Press. https://doi.org/10.1093/oso/9780198537748.001.0001

[6] Crutchfield, J. P., and Young, K. (1989). Inferring statistical complexity. *Physical Review Letters* 63: 105. https://doi.org/10.1103/PhysRevLett.63.105

[7] Bialek, W., Nemenman, I., and Tishby, N. (2001). Predictability, complexity, and learning. *Neural Computation* 13(11): 2409–2463. https://doi.org/10.1162/089976601753195969 (arXiv:physics/0007070)

[8] Gell-Mann, M., and Lloyd, S. (1996). Information measures, effective complexity, and total information. *Complexity* 2(1): 44–52. https://doi.org/10.1002/(SICI)1099-0526(199609/10)2:1<44::AID-CPLX10>3.0.CO;2-X

[9] Turing, A. M. (1950). Computing machinery and intelligence. *Mind* 59(236): 433–460. https://doi.org/10.1093/mind/LIX.236.433

[10] von Ahn, L., Blum, M., Hopper, N. J., and Langford, J. (2003). CAPTCHA: Using hard AI problems for security. *EUROCRYPT 2003*, LNCS 2656, pp. 294–311. https://doi.org/10.1007/3-540-39200-9_18

[11] Searles, A., Nakatsuka, Y., Ozturk, E., Paverd, A., Tsudik, G., and Enkoji, A. (2023). An empirical study & evaluation of modern CAPTCHAs. *32nd USENIX Security Symposium*, §5.5 and Table 3 (bot figures compiled from published attacks). https://www.usenix.org/conference/usenixsecurity23/presentation/searles

[12] Jones, C. R., and Bergen, B. K. (2025). Large language models pass the Turing test. arXiv:2503.23674 (preprint). https://arxiv.org/abs/2503.23674

[13] Chu, Z., Gianvecchio, S., Wang, H., and Jajodia, S. (2012). Detecting automation of Twitter accounts: Are you a human, bot, or cyborg? *IEEE Transactions on Dependable and Secure Computing* 9(6): 811–824. https://doi.org/10.1109/TDSC.2012.75

[14] Varol, O., Ferrara, E., Davis, C. A., Menczer, F., and Flammini, A. (2017). Online human-bot interactions: Detection, estimation, and characterization. *Proceedings of ICWSM* 11(1): 280–289. https://doi.org/10.1609/icwsm.v11i1.14871

[15] Cresci, S., Di Pietro, R., Petrocchi, M., Spognardi, A., and Tesconi, M. (2017). The paradigm-shift of social spambots: Evidence, theories, and tools for the arms race. *WWW '17 Companion*, pp. 963–972. https://doi.org/10.1145/3041021.3055135

[16] Cresci, S. (2020). A decade of social bot detection. *Communications of the ACM* 63(10): 72–83. https://doi.org/10.1145/3409116

[17] Rauchfleisch, A., and Kaiser, J. (2020). The false positive problem of automatic bot detection in social science research. *PLoS ONE* 15(10): e0241045. https://doi.org/10.1371/journal.pone.0241045

[18] Hays, C., Schutzman, Z., Raghavan, M., Walk, E., and Zimmer, P. (2023). Simplistic collection and labeling practices limit the utility of benchmark datasets for Twitter bot detection. *Proceedings of the ACM Web Conference 2023*. https://doi.org/10.1145/3543507.3583214

[19] Feng, S., Wan, H., Wang, N., Tan, Z., Luo, M., and Tsvetkov, Y. (2024). What does the bot say? Opportunities and risks of large language models in social media bot detection. *ACL 2024*, long paper 196. https://aclanthology.org/2024.acl-long.196

[20] Kwa, T., West, B., Becker, J., et al. (2025). Measuring AI ability to complete long tasks. arXiv:2503.14499; published as "Measuring AI ability to complete long software tasks", *NeurIPS 2025*. https://arxiv.org/abs/2503.14499

[21] Hernández-Orallo, J. (2017). *The Measure of All Minds: Evaluating Natural and Artificial Intelligence*. Cambridge University Press. https://doi.org/10.1017/9781316594179

[22] Daian, P., Goldfeder, S., Kell, T., Li, Y., Zhao, X., Bentov, I., Breidenbach, L., and Juels, A. (2020). Flash Boys 2.0: Frontrunning in decentralized exchanges, miner extractable value, and consensus instability. *IEEE Symposium on Security and Privacy 2020*, pp. 910–927. https://arxiv.org/abs/1904.05234

[23] Torres, C. F., Camino, R., and State, R. (2021). Frontrunner Jones and the Raiders of the Dark Forest: An empirical study of frontrunning on the Ethereum blockchain. *30th USENIX Security Symposium*. https://www.usenix.org/conference/usenixsecurity21/presentation/torres

[24] Qin, K., Zhou, L., and Gervais, A. (2022). Quantifying blockchain extractable value: How dark is the forest? *IEEE Symposium on Security and Privacy 2022*. https://arxiv.org/abs/2101.05511

[25] Niedermayer, T., Saggese, P., and Haslhofer, B. (2024). Detecting financial bots on the Ethereum blockchain. *WWW '24 Companion*. https://doi.org/10.1145/3589335.3651959 (arXiv:2403.19530)

[26] Cong, L. W., Li, X., Tang, K., and Yang, Y. (2023). Crypto wash trading. *Management Science* 69(11): 6427–6454. https://doi.org/10.1287/mnsc.2021.02709

[27] Messias, J., Yaish, A., and Livshits, B. (2023, rev. 2025). Airdrops: Giving money away is harder than it seems. arXiv:2312.02752. https://arxiv.org/abs/2312.02752

[28] Liu, Z., and Zhu, H. (2022). Fighting Sybils in airdrops. arXiv:2209.04603 (reports the Hop team's own filter and proposes a method). https://arxiv.org/abs/2209.04603

[29] Luo, J., Kang, H., Zheng, S., and Liu, X. (2025). Toward resilient airdrop mechanisms: Empirical measurement of hunter profits and airdrop game theory modeling. arXiv:2503.14316. https://arxiv.org/abs/2503.14316

[30] Imperva (Thales) (2025). *2025 Imperva Bad Bot Report*. Summary: https://www.imperva.com/blog/2025-imperva-bad-bot-report-how-ai-is-supercharging-the-bot-threat/ (vendor data; figures for 2024)

[31] Hardt, M., Megiddo, N., Papadimitriou, C., and Wootters, M. (2016). Strategic classification. *ITCS 2016*, pp. 111–122. https://doi.org/10.1145/2840728.2840730

[32] Adler, S., Hitzig, Z., Jain, S., et al. (2024). Personhood credentials: Artificial intelligence and the value of privacy-preserving tools to distinguish who is real online. arXiv:2408.07892 (preprint). https://arxiv.org/abs/2408.07892

[33] Douceur, J. R. (2002). The Sybil attack. *IPTPS 2002*, LNCS 2429, pp. 251–260. https://doi.org/10.1007/3-540-45748-8_24

[34] Tsybakov, A. B. (2009). *Introduction to Nonparametric Estimation*. Springer. §2.4 (total variation, Hellinger and Kullback–Leibler distances; Pinsker's inequality). https://doi.org/10.1007/b13794

[35] Kailath, T. (1967). The divergence and Bhattacharyya distance measures in signal selection. *IEEE Transactions on Communication Technology* 15(1): 52–60. https://doi.org/10.1109/TCOM.1967.1089532

[36] Manheim, D., and Garrabrant, S. (2018). Categorizing variants of Goodhart's law. arXiv:1803.04585. https://arxiv.org/abs/1803.04585

---

## Change log

- **18 December 2026.** Corrected in place: the abstract, F4 and §6 now state §4.10's floor on the detectable edge alongside the exponential fall in error; cross-references point to `companions/`. See the errata.
- **v0.2, 15 December 2026.** Before release, a cold read, number audit and reference audit by a fresh reviewer corrected: the sign of the detector–capability correlation (more useful bots were *harder* for the fixed detector to spot); the reading of description length (its negative correlation was an artefact of mixing constructions; within constructions it is near zero); Proposition 1 relabelled Observation 1 (measured); Proposition 3(b) restated with an observable lift, since the earlier version was not proved; Proposition 4 given a test that needs only the person's mean (Hoeffding); Proposition 5 restated after a parallel synthesis in this project showed that a bot chooses its edge, so identity cost limits the rate of excess rather than walling it off; the floor set by variation among people added; the Hop filter attributed to Hop's team, not Liu and Zhu; a copier timing bug fixed (it could act before an opportunity opened and copied expired trades), with copier figures updated; common random numbers for S_int; comments removed from D; E3 averaged over five splits; capture rule, metric details, E4's stylised model and R = 1 stated; S. Lavi's framing and "veracity" defined; Rauchfleisch–Kaiser and Searles et al. figures given their context; Douceur's result stated as he proved it; DOIs added; plain-language summary cut under 150 words.
- **v0.1, 15 December 2026.** First draft.
