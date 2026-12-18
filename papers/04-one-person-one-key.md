---
title: "One Person, One Key?"
subtitle: "Sybil resistance and proof of personhood: what each scheme treats as scarce, what it costs to fake, whom it wrongly excludes, and what it reveals"
series: "The Second Anthology"
part: "I. Foundations: what a ledger is"
number: 4
version: "v0.3 (draft)"
date: 2026-12-08
kind: "Original investigation (biometric deduplication at scale, social-graph trust propagation, stamp scoring, and disclosure leakage, computed on models and synthetic data), with a literature synthesis on Sybil resistance and proof of personhood"
---

# One Person, One Key?

*Sybil resistance and proof of personhood: what each scheme treats as scarce, what it costs to fake, whom it wrongly excludes, and what it reveals*

The Second Anthology · Paper 4 · v0.3 draft · 15 December 2026

---

## Abstract

A blockchain knows keys, not people, and anyone can make as many keys as they like. Most of the systems built on blockchains that want to treat people equally, through one person one vote, a fair airdrop, a matching subsidy or a basic income, therefore need a way to tell how many people stand behind a set of keys. This is the Sybil problem, named by Douceur in 2002, who showed that without a logically central authority it cannot be solved except under unrealistic assumptions. This paper surveys the answers built since: social-graph defences, pseudonym parties, scored attestations such as Gitcoin (now Human) Passport, zero-knowledge proofs over passport chips such as Self, iris biometrics such as World, and national systems such as Aadhaar and the EU's digital identity wallets. Its investigation has four main results, and a fifth on combining schemes. First, biometric deduplication becomes harder as it grows: a new honest person is wrongly flagged as a duplicate with probability about N times the per-comparison false-match rate, so a system of a billion people needs per-comparison error rates below about 10⁻¹¹ to keep that chance near 1 per cent. For one iris, using Daugman's published rates, that means a threshold below about 0.28 rather than the 0.32 often used for smaller searches; because the iris error tail shrinks about tenfold per 0.01 of threshold, the tightening is cheap, and its cost, more missed duplicates, is cured by using both eyes. Second, social-graph methods score a group by the edges that join it to trusted users, not by whether its members are real: they separate Sybils from a well-connected honest core, but a Sybil region with many attack edges scores above an honest community with few links unless seeds are placed inside that community. Third, scored attestations trade attacker cost against honest exclusion: in an illustrative scoring model, raising the threshold from 5 to 20 points raised the cheapest fake identity from about $3 to $46 while the share of honest users passing fell from 84 to 6 per cent. Fourth, zero-knowledge credentials stop applications from linking a person across services, but the attributes a person discloses to any one application can still narrow them sharply: in a synthetic base of 8 million users (the size Self reported in mid-2025), nationality plus date of birth left a median anonymity set of 13. Fifth, combining schemes moves the trade-off without escaping it: requiring all of several credentials sums their costs and multiplies their exclusions, while accepting any one prices a fake at the cheapest. A sixth result bounds all of these: no scheme or combination can make an identity cost an attacker more than renting a real person's, and a credential was reported bought for about $30. The paper concludes that no scheme makes Sybils impossible; each sets a price on an extra identity and an error rate on real people, and each chooses what to treat as scarce and what to reveal in proving it.

## Plain-language summary

On a blockchain, an "account" is just a key, and making a new key is free. So if a system wants to give one vote, one airdrop or one share of a grant to each person, it needs to know which keys belong to the same person. Pretending to be many people is called a Sybil attack.

There are several ways to stop it, and each relies on something that is hard to have more than one of: your eyes, your passport, your friends, your presence at a meeting, a phone number, or money at stake. This paper compares them.

Using eyes works well for small groups but gets harder for very large ones, because with billions of people even tiny error rates produce many false "this person is already registered" results. Using friends works by checking how well connected a group is to known real people, which means a real but isolated community looks the same as a group of fakes. Using a score built from many small signals, such as phone numbers and social accounts, makes fakes cost more but also shuts out real people who lack those signals. And using passports with privacy technology hides who you are from each app, but whatever details you choose to reveal, such as your country and birthday, can still identify you.

The conclusion is that every method puts a price on fake identities and an error rate on real people. The choice between methods is a choice about whom to trust, whom to exclude and what to reveal.

## 1. The question

Paper 1 argued that a blockchain lets strangers agree on a record without trusting one keeper of it, and paper 2 that the agreement must be priced in something scarce: computation, stake or a known set of signers. Inside consensus, that is enough. Proof of work and proof of stake do not care how many people control the machines or the stake; they weight participants by a resource.

Many uses of blockchains care about people, not resources. A governance vote that means one person one vote (paper 21), a quadratic funding round whose subsidy rewards the number of donors (paper 23), an airdrop meant for real users, a universal basic income, a social network that wants to keep out bots: each needs to know whether two keys are one person or two. As AI agents become cheaper and more capable, the same need reaches beyond crypto, to any online service that wants to know whether it is talking to a person [14].

This paper asks three questions of the schemes built for that purpose. What does each treat as scarce, so that one person cannot easily have many? What does it cost to fake, and whom does it wrongly exclude? And what does proving it reveal?

The paper's answer, in brief: every scheme sets a price and an error rate rather than a guarantee; the errors grow with scale for biometrics and with isolation for social graphs; and privacy technology can hide which person you are from each service without hiding what you tell each service about yourself.

## 2. Background

### 2.1 Terms

A *Sybil attack* is one party presenting many identities to a system that treats identities as independent [1]. *Sybil resistance* is any mechanism that makes such attacks costly. *Proof of personhood* is the stronger aim of establishing that each registered account is controlled by a distinct real person, ideally without revealing which person [7], [3].

A *deduplication* system compares each new enrolment against everyone already enrolled and rejects it if it matches. Its errors are the *false match rate* (FMR), the probability that two different people's samples are judged the same, and the *false non-match rate* (FNMR), the probability that two samples from the same person are judged different. A false match wrongly rejects an honest new person; a false non-match lets a duplicate through.

An *attestation* is a signed statement by a third party about an account: that it controls a phone number, holds a social media account, passed a document check. A *nullifier* is a value derived from a credential and an application's identifier, so that each person gets one pseudonym per application and different applications cannot link their pseudonyms. *Selective disclosure* lets a credential holder reveal some attributes, such as being over 18, without revealing others.

### 2.2 First principles

Two questions are central. What is scarce, and who decides? A Sybil defence works only by tying identities to something scarce, and someone decides what counts. And who must trust whom? Every scheme in this paper relies on some party, whether a biometric operator, a passport issuer, a set of seed users or a scorer, that the rest must trust to apply its rule honestly. Douceur's result is the formal version: without such a party, the problem has no general solution [1].

The first anthology of this project reached the same point from inside mechanism design. Its paper *Key and Census* argued that under Sybil pressure every forgeable property of a participant is forged, so a mechanism that resists Sybils ends up checking only the one property it cannot forge, which in a blockchain is possession of a key; and its earlier work bounded the number of identities an adversary can field by its budget over the cost of one gated identity [15]. Proof of personhood is the attempt to make that unforgeable property a person rather than a key. A key, though, proves control of a number, not that a distinct person stands behind it: the protocol can check the key, while distinctness lies outside what it sees, so every scheme's real Sybil resistance lives at enrolment, where a person and a key are first bound. This paper asks what that attempt costs.

## 3. State of the art

### 3.1 The impossibility and the graph defences

Douceur (2002) showed that, without a logically centralised authority certifying identities, Sybil attacks are always possible except under extreme and unrealistic assumptions of resource parity and coordination among participants [1]. The rest of the field can be read as a list of the authorities people have been willing to accept.

The first decentralised answer used social graphs. If honest people form a well-connected network and fake identities can be connected to it only through a limited number of *attack edges*, links that real people have been fooled into making, then a random walk from a trusted user rarely enters the Sybil region. SybilLimit (Yu, Gibbons, Kaminsky and Xiao, 2008) showed that, if the honest region mixes fast, a verifier accepts only O(log n) Sybils per attack edge, about ten per attack edge in million-node experiments, against about 2,000 for its predecessor SybilGuard [2]. Later systems such as SybilRank (Cao, Sirivianos, Yang and Pregueiro, 2012) applied the idea at social-network scale by propagating trust from seed users for a short, fixed number of steps, and placed seeds in each detected community so that isolated honest groups would not be penalised [17].

### 3.2 Pseudonym parties and subjective schemes

Ford proposed *pseudonym parties* in 2006, developed with Strauss in 2008: everyone who wants an identity attends one of a set of physical events held at the same time, and receives one token on leaving, so that a person can be in only one place at once [18]. Borge and colleagues (2017) built on this to propose proof-of-personhood as the basis of a cryptocurrency that rewards people rather than machines or stake [3]. Siddarth, Ivliev, Siri and Berman (2020) reviewed the *subjective* schemes that followed, which use vouching, voting and challenges among participants, as in BrightID, Idena and Proof of Humanity, and contrasted them with *objective* schemes that rely on attestations from institutions such as passport issuers and identity-verification firms [4].

### 3.3 Scored attestations

Gitcoin Passport, built for Gitcoin's quadratic funding rounds (paper 23), aggregates attestations called stamps, such as a verified phone, social accounts or on-chain history, into a score, and applications set a threshold. In February 2025 the Holonym Foundation acquired it, renamed it Human Passport, and reported about 2 million users, over 110 partner applications and more than $200 million of airdrops protected by its score [5]. By June 2026 it reported 2.18 million verified accounts, 51.5 million credentials issued and $512 million of capital protected, counting an account as verified after a single verification rather than after passing a project's threshold [25]. Paper 23 recorded what scored attestations faced in practice: in Gitcoin's 14th round in 2022, 35.8 per cent of contributor accounts were flagged against an estimated true Sybil incidence of 22.1 per cent.

### 3.4 Documents and zero-knowledge proofs

Modern passports and many national identity cards contain a chip that stores the holder's data signed by the issuing state. Self, a protocol from Self Labs, reads the chip by NFC and produces zero-knowledge proofs of chosen attributes, such as being over 18 or not being on a sanctions list, without revealing the rest; in July 2025 it reported 8 million users and support for passports from 129 countries, and Google Cloud adopted it for Sybil resistance in a test-network faucet [6]. The approach inherits the state's identity checks and their limits: it serves mainly people with a chip-bearing document or a supported national credential, and it trusts the issuing state not to issue several documents to one person. Its uniqueness is per document, not per person: one passport-based scheme's design notes that "if somebody has multiple valid passports, they can verify/register addresses with each of them" [24], and dual nationals hold several valid documents from different states.

### 3.5 Biometrics

World (formerly Worldcoin), developed by Tools for Humanity, scans irises with a device called the Orb and issues a World ID. By April 2026 it reported nearly 18 million Orb-verified people in 160 countries, a protocol upgrade with key rotation and recovery, and integrations including a verified-human badge on Tinder [8]. Its privacy design has changed over time; in response to regulators it says it no longer stores the iris codes used for World ID, except as secret shares split among several parties for multiparty matching, and has deleted earlier ones [9]; its deployed check compares both irises. Regulators have nonetheless acted in several countries: Bavaria's data protection authority ordered deletion of biometric data and a compliant deletion procedure in December 2024, a decision World appealed [9], and Kenya's High Court in May 2025 ordered deletion of all biometric data collected in Kenya within seven days, finding that consent obtained with crypto incentives was not valid [10]. In October 2025 Colombia's Superintendency of Industry and Commerce ordered World's immediate and permanent closure there and the deletion of iris templates, and the Philippines issued a cease-and-desist order [19]; in November 2025 Thailand ordered it to halt operations and delete data from about 1.2 million iris scans [20].

Buterin's 2023 assessment of biometric proof of personhood summarised four risks raised by critics: privacy leaks, erosion of anonymity on the internet, coercion by authoritarian governments, and the difficulty of being secure while decentralised [7]. In June 2025, in a post asking whether digital ID has risks even when wrapped in zero-knowledge proofs, he argued for *pluralistic* identity, an ecosystem of overlapping identity systems, warning that "we risk coming closer to a world where all of your activity must de-facto be under a single public identity" and that a person with only one identity can be coerced into revealing it [11].

Iris recognition's accuracy rests on Daugman's work. Encoded iris patterns have about 250 independent degrees of freedom, so comparisons between different eyes cluster tightly around a Hamming distance of about 0.46 to 0.5; his published table, which takes the best of seven rotations as deployed systems do, gives a false match probability of 1 in 26 million at a threshold of 0.32 and 1 in 1.5 billion at 0.30, falling roughly tenfold for each 0.01 lower [21]. In an early deployment no two different eyes among 204 million comparisons came closer than 0.29 [12]. India's Aadhaar, the largest biometric system, captures ten fingerprints and both irises; an early analysis of 84 million enrolments reported that 99.965 per cent of submitted duplicates were caught [13].

### 3.6 States and wallets

The EU's revised eIDAS regulation requires every member state to offer a European Digital Identity Wallet by 24 December 2026, with selective disclosure and unlinkability among its safeguards; in September 2026 reporting suggested that most states, by one count 24 of the 27, would miss the deadline [16]. A 2024 paper by 32 authors from industry and academia proposed *personhood credentials*, with two defining properties: an issuer gives at most one credential per eligible person, and holders interact with services through pseudonyms that neither issuers nor services can link, even if they collude [14].

## 4. Investigation

The investigation uses models and synthetic data. The script is `code/04-personhood/personhood.py`; its output is `output.txt`.

### 4.1 Deduplication gets harder with scale

A biometric system that issues one identity per person must compare every new enrolment against everyone already enrolled. Two error rates matter. If the comparison is too loose, honest new people are wrongly flagged as already registered; if too strict, a person enrolling twice is not caught.

**Proposition 1 (scale).** In a system of N enrolled people with per-comparison false match rate FMR, a new honest enrollee is wrongly flagged with probability about N × FMR when this is small, and the system as a whole contains about N²/2 × FMR pairs of different people judged the same. Keeping the first below 1 per cent requires FMR below 0.01/N; keeping the second below one requires FMR below 2/N².

*Derivation.* A new enrolment is compared with N people; with independent comparisons, the probability of at least one false match is 1 − (1 − FMR)^N ≈ N × FMR. There are N(N − 1)/2 pairs among N people. ∎

The proposition is elementary, and its consequence is that error rates acceptable for a door lock are not acceptable for a world register. The script takes iris false match rates from Daugman's published table, which uses the best of seven rotations as deployed systems do [21], and also computes a single-comparison binomial model with 249 degrees of freedom, which gives rates about ten times lower and so is optimistic for one eye (output §1). By the table, the per-comparison FMR is about 4 × 10⁻⁸ at a threshold of 0.32, 7 × 10⁻¹⁰ at 0.30, 10⁻¹¹ at 0.28 and 10⁻¹³ at 0.26.

For a register of 18 million single-iris records, a threshold of 0.30 would wrongly flag about 1 per cent of new honest enrollees, and 0.32 most of them. For 1.3 billion records, Aadhaar's scale, 0.30 flags most new enrollees, 0.28 about 1.3 per cent, and 0.26 about 0.01 per cent. Keeping wrong flags below 1 per cent at a billion people needs FMR below about 8 × 10⁻¹², a single-iris threshold just below 0.28. These are single-eye figures for illustration; World's deployed check compares both irises [9], so they do not describe it.

Daugman's own reading of the same arithmetic is the strongest reply to the claim that biometric registers cannot scale: because the impostor tail shrinks about tenfold for each 0.01 of threshold, a register can absorb a hundredfold growth by lowering its threshold by about 0.02, and false matches need not accumulate [21]. The proposition and Daugman agree on the arithmetic. What tightening costs is on the other side: with Daugman's same-eye distribution for non-ideal, cross-camera imaging, centred at 0.11 with standard deviation 0.065, a threshold of 0.26 misses about 1.1 per cent of repeat enrolments, against about 0.45 per cent at 0.28 and 0.17 per cent at 0.30 (output §1). A missed repeat by an honest person enrolling twice by accident happens at these rates; a deliberate repeat need not, as the next paragraph explains. Large systems escape the trade-off by combining independent samples: two eyes at 0.30 give a combined FMR near 4 × 10⁻¹⁹, far below the billion-person bar, at the cost of about 0.35 per cent missed matches if both eyes must match. An attacker who enrols twice on purpose chooses how they present. Daugman's matching rescales a raw Hamming distance by the number of bits actually compared, HD_norm = 0.5 − (0.5 − HD_raw)·√(n/911), because a match over few bits is weak evidence [23]. That is right for honest data, but an attacker who occludes most of the iris lowers n, and the formula pushes their own same-eye comparison above the threshold: under the same-eye distribution above, a median comparison is missed at 0.28 once fewer than about 290 bits are compared (`code/sybil-review/review04.py`, R4). Requiring both eyes to match makes this worse, since the duplicate is then missed if either eye falls short. The defence is a minimum-bits or capture-quality gate that refuses poor captures. Deployed systems have such gates, and this paper does not claim any lacks one. The point is that deduplication's Sybil resistance rests on that gate, an input the attacker controls, and that the gate also refuses honest people whose captures are poor.

This is why Aadhaar captures ten fingers and two irises [13], and it is a general lesson: a global, one-per-person register needs several biometric samples per person and a threshold that falls as the register grows, and in either case a large matching operation that someone must run and everyone must trust.

### 4.2 Social graphs score connection, not honesty

The script builds a network of 4,000 honest users with average degree 8, a separate honest community of 200 users connected to the main network by L links, and a Sybil region of 1,000 fake accounts connected by g attack edges. Trust propagates from 20 honest seed users for twelve steps, about log₂ of the network size, and each user's trust is divided by their degree, as in SybilRank [17]. The script reports each region's mean degree-normalised trust divided by the honest core's mean, so 1.00 means indistinguishable from the core (output §2).

The results show what the method measures. With 10 attack edges the Sybil region received about 1 per cent of the honest core's trust per member, with 100 about 11 per cent, and with 1,000 about 68 per cent. The honest community, linked by one edge, received under 1 per cent; linked by 10 edges, about 6 per cent; by 100, about 56 per cent. In every setting, no Sybil scored above the lowest 1 per cent of the honest core, so the ranking separated Sybils from the core; the confusion is between Sybils and the weakly linked honest community. The setting with 1,000 attack edges, one per Sybil, lies outside SybilLimit's guarantee, which assumes attack edges are few relative to n/log n [2].

**Proposition 2 (connection, not honesty).** Under short-walk trust propagation, a group's score depends on the edges joining it to the trusted region relative to its size, not on whether its members are real. A Sybil region with many attack edges and an honest community with few links are scored alike unless seeds are placed inside the isolated community, and the method's guarantee assumes few attack edges.

The proposition restates the assumption of SybilLimit's guarantee [2] as a cost. The guarantee holds when honest users are well connected and Sybils are poorly connected. Where honest users are poorly connected, as new arrivals, migrants, people in small or marginalised communities, or anyone whose friends do not use the system, they are scored as Sybils. Where attackers can buy or trick their way into many links, as social engineering and purchased accounts allow, they are scored as honest. The method's output is a measure of integration into the seed users' world.

### 4.3 Scored attestations price fakes and exclude people

The script models a scoring system with eight stamps, from an email login worth one point to a biometric credential worth ten, each with an assumed probability that an honest user holds it and an assumed cost for an attacker to obtain it for a fake identity (output §3). The weights, holding probabilities and costs are illustrative, not Human Passport's.

Raising the passing threshold raised the attacker's cheapest cost per identity roughly linearly above 10 points, by about $3 per point: about $3 at 5 points, $14 at 10, $29 at 15, $46 at 20 and $61 at 25. The share of simulated honest users passing fell faster: 84, 44, 21, 6 and 1 per cent. In this model every threshold that makes fakes expensive excludes most honest users, because the model assumes that the stamps that are expensive to fake are the ones most honest users do not have, and that holdings are independent. Correlated holdings change the figures substantially. With a single latent factor of loading 0.7 on honest holdings, keeping each stamp's holding rate unchanged, the share passing at a threshold of 20 rises from 6 to 15 per cent, and at a threshold of 5 falls from 84 to 69 per cent, because those who lack one cheap stamp tend to lack others; the attacker's cost is unchanged (`code/sybil-review/review04.py`, R1). The 6 per cent figure should therefore be read as 6 to 15 per cent depending on how correlated holdings are.

The figures should be read against what an identity is worth. Paper 23 found that an extra identity on a popular project in a capped quadratic funding round could be worth tens of dollars in matching; airdrops can pay far more per qualifying account. An attacker facing a $14 cost and a $50 prize still profits. Scoring raises the price of an attack without changing its structure: a well-funded attacker buys the stamps, and the honest user without them is excluded. The 2022 Gitcoin round's over-flagging, 35.8 per cent of accounts against an estimated 22.1 per cent incidence, is the same trade seen in the field.

### 4.4 What disclosure reveals

Zero-knowledge credentials with nullifiers solve one privacy problem well: two applications cannot tell that their users are the same person, and the issuer cannot see where the credential is used. They do not solve a second: what a person tells one application about themselves.

The script builds a synthetic base of 8 million credential holders, the size Self reported in July 2025 [6], with nationalities drawn from a skewed distribution over 130 countries and birth dates uniform over 1950 to 2007, and counts how many people share each combination of disclosed attributes (output §4). Proving only "over 18" leaves a user hidden among everyone. Disclosing nationality leaves a median anonymity set of about 250,000; nationality and birth year, about 4,300; adding sex, about 2,200. Disclosing nationality and full date of birth leaves a median set of 13, with 9 per cent of users unique and 46 per cent in a set of ten or fewer.

**Proposition 3 (unlinkable is not anonymous).** Per-application nullifiers prevent cross-application linking, but each application learns the intersection of the attributes disclosed to it, and a few ordinary attributes, combined with the application's own data, can identify a person within that application.

The synthetic distribution understates the risk, since real applications also see IP addresses, timing and behaviour (paper 24). The design lesson is that the privacy of a credential system depends as much on what applications are allowed to ask for as on the cryptography: a system that lets an application request date of birth when it needs only "over 18" gives away what its cryptography protects.

### 4.5 A taxonomy

Putting the schemes side by side, each rests on one scarce thing, has a characteristic way to fail, and reveals something to prove it:

| Scheme | Treated as scarce | Cost to fake | Who is wrongly excluded | What proving it reveals | Binding after enrolment |
|---|---|---|---|---|---|
| Social graph (SybilLimit, BrightID) | Trusted relationships | Attack edges: social engineering, bought accounts | The poorly connected | The social graph, to the verifier | Weak: key only; vouchers rarely re-check |
| Pseudonym party | Presence at one place at one time | Attending several parties (impossible if simultaneous); colluding organisers | People who cannot travel or attend | Physical presence and face, to organisers and attendees | Only at the next party |
| Scored attestations (Human Passport) | A bundle of accounts and history | The market price of the stamps | Those without phones, accounts or history | The stamps held, to the scorer and often on-chain | Weak: stamps expire and are re-checked, but transfer with the accounts |
| Passport chip with ZK (Self) | A state-issued document | Several valid documents (dual nationals, several issuing states); forged documents; buying others' | People without chip documents | The attributes disclosed; the state's issuance | Possession of the document at proof time |
| Iris biometric (World) | Two irises | Spoofing the device; quality attacks on capture; buying others' enrolments | Failed captures, including refusals by quality gates; false matches at scale | At enrolment, iris images to the device and secret-shared codes to the matching parties; at use, a nullifier | Key at use; reclaim by re-scan [22] |
| National system (Aadhaar, EUDI wallet) | Civil registration | Corrupt registrars | Those outside civil registration | Identity, to the state; attributes, to services | Biometric or device checks at use, varying by service |

Three patterns stand out. Every scheme depends on a trusted party at enrolment, as Douceur's result requires [1]: the seed users, the party organisers, the scorer, the passport issuer, the Orb's manufacturer, the state. Every scheme's cost to fake can be met by buying real people's identities, which no technical scheme prevents: a credential bought from its holder is a real person's credential, and the price at which people will sell is a ceiling on any scheme's Sybil cost. And every scheme excludes a different group, so the choice of scheme is a choice of whom to leave out.

### 4.6 Combining schemes

If no single scheme is good enough, the natural response is to combine them, and there are two ways to do it. An application can require *all* of several credentials, or accept *any one* of them. The two have opposite effects.

**Proposition 4 (combination).** For schemes whose fake costs are c₁, …, c_k and whose honest pass rates are p₁, …, p_k, independent across honest users, requiring all of them prices a fake identity at about c₁ + … + c_k and admits a share p₁ × … × p_k of honest users; accepting any one prices a fake at min cᵢ and admits 1 − (1 − p₁) × … × (1 − p_k).

*Derivation.* An attacker who must pass every scheme pays for each; one who may pass any pays for the cheapest. An honest user passes all with the product of the pass rates, and fails any-of only by failing every scheme. ∎

The script applies this to four illustrative schemes, each with an assumed fake cost and honest pass rate (output §6). Requiring both a passport proof ($30, 55 per cent) and a biometric ($60, 30 per cent) prices a fake at $90 but admits only 16 per cent of honest users; accepting either prices a fake at $30 and admits 68 per cent. Pairing a passport proof with vouching in a social graph ($10, 50 per cent) gives $40 and 28 per cent under all-of, and $10 and 78 per cent under any-of.

Between "all" and "any" lies requiring k of the K schemes, and stamp scoring (§4.3) is a weighted version of exactly that. *Measures That Hold* shows that a k-of-K gate keeps honest pass rates high while an attacker's chance still falls exponentially in K, but only if no subset of checks is easier for the attacker, or if the checks are drawn at random after the attacker commits. Identity credentials are neither: they differ in price by orders of magnitude and are known in advance, so the attacker buys the k cheapest. On the four schemes above, a 2-of-4 gate prices a fake at $24.20, the two cheapest, and admits 61 per cent of honest users. Drawing two schemes at random helps only if a failed draw forfeits the identity: with free redraws the attacker simply redraws, and the cost stays $24.20; with a forfeit, the cheapest strategy costs about $108 per accepted identity, close to the all-of cost, but honest pass falls to 20 per cent, because honest failures are forfeited too (`code/sybil-identity/sybil.py`, S4).

The proposition makes the case for pluralism precise. Buterin's pluralistic identity [11] is an any-of design when it is used for access: it lets more people in, at the price of the weakest scheme, which suits uses where a fake identity gains little. For uses where a fake gains a lot, the any-of design is only as strong as its cheapest member, and an all-of design excludes most people. No combination escapes the trade-off; combinations choose a different point on it. The independence assumption matters too: in practice the people who lack one credential, such as a passport, often lack others, such as a smartphone or an online history. Then all-of designs exclude fewer people than the product suggests, but always the same people, and any-of designs include fewer than the formula suggests, because offering a second credential helps few of those who lack the first.

The second pattern of §4.5, that real identities can be bought, deserves a proposition of its own, because it bounds every scheme and every combination at once.

**Proposition 5 (rental ceiling).** Let R be the lowest price at which a real person will lend or sell their participation in a scheme: their credentials, or their presence at enrolment. Then an identity the attacker does not own costs it at most R under any scheme. If an application requires all of several schemes with fake costs c₁, …, c_k, that cost is at most min(c₁ + … + c_k, R), because a rented person brings every credential they hold at once.

*Derivation.* An attacker can always take the honest route, here by paying a real person to take it, so no check can make acceptance cost more than that route; this is the honest-route bound of the companion paper *Measures That Hold*. A person who holds all k credentials, rented once, passes all k checks. ∎

Two refinements matter. A rented identity is a real person's one identity, transferred: renting does not create identities beyond the population, but it moves one-person shares to whoever pays. And R is a supply curve, not a constant: an attacker who wants many identities buys from the cheapest sellers first. The reported prices are low. In May 2023 World credentials from people scanned in Cambodia and Africa were bought in China for as little as $30, and World responded by letting users reclaim their World ID by being scanned again [22]. Past the point where Σcᵢ exceeds R, stacking schemes adds nothing against an attacker who rents, while it keeps excluding honest people who lack one of the credentials. In the stamp model of §4.3, an R of $30 stops the attacker's cost rising at a threshold of 20 (`code/sybil-review/review04.py`, R2).

### 4.7 Worked examples

*A governance vote of 10,000 people.* A DAO wants one person one vote. With scored attestations at a threshold that most of its genuine members pass, perhaps 10 points in the illustrative model, a fake vote costs about $14. If a contested proposal moves $1 million, buying 1,000 votes for $14,000 is cheap. One person one vote is therefore safe only for decisions whose stakes per vote are below the cost of a fake identity, which is why paper 21 found most DAOs governed by tokens, not people.

*A global basic income.* A protocol pays every verified human $10 a month. Over a year a fake identity earns $120, so it is worth faking at any cost below that. Biometric deduplication can hold the cost above that level only if enrolment itself cannot be bought, and at the scale of billions it must also keep false matches rare enough not to turn away honest people (Proposition 1).

*An age-restricted application.* A service needs to know that users are adults. A zero-knowledge proof of "over 18" from a passport chip reveals one bit and leaves the user among everyone (section 4.4). If the service also asks for nationality and date of birth "for verification", it has learned enough to narrow many users to a handful.

## 5. The four lenses

### 5.1 Technical

The technical tools are mature. Zero-knowledge proofs over passport chips, nullifiers for unlinkable pseudonyms, secure multiparty computation for matching biometrics without storing them in one place, and trust propagation over graphs all work as designed. The limits are elsewhere. Biometric deduplication faces the arithmetic of Proposition 1, which tightens with every person added. Graph methods measure connection (Proposition 2). Scoring measures possession of purchasable signals. And every scheme depends on enrolment, the moment at which a person and a credential are first bound, which is where spoofing, coercion and purchase happen and where cryptography has least purchase.

### 5.2 Economic

A Sybil defence sets a price on an extra identity. Whether the price is high enough depends on what an identity unlocks, which varies by orders of magnitude, from a few dollars of matching subsidy to a vote on millions. The economically coherent design matches the defence to the stakes: cheap schemes for low-value uses, expensive ones for high-value uses, and no reliance on one-person-one-vote where a vote is worth more than an identity costs. A second economic fact is that real identities can be bought from their owners. The price of a real person's credential is therefore a ceiling on the cost of a fake, and in poorer economies that price can be low, which is one reason regulators have objected to paying people in tokens to enrol [10].

### 5.3 Institutional

Proof of personhood does not escape institutions; it chooses among them. Biometric schemes create a new institution, the operator of the devices and the matching system, and regulators have treated it as one: authorities in Germany, Kenya, Colombia, the Philippines and Thailand applied data-protection law to it between 2024 and 2025 [9], [10], [19], [20]. Passport-based schemes inherit the state's registry and its exclusions. National wallets such as the EU's put the state at the centre, with privacy safeguards written into law, and are running late [16]. Social and subjective schemes rely on communities, which are open to capture by their best-connected members. Buterin's case for pluralism [11] is an institutional argument: several overlapping systems are harder for any one government or company to control, and they let people keep separate identities in separate contexts.

### 5.4 Human and ecological

Each scheme excludes someone: the poorly connected from graphs, the undocumented from passport schemes, people whose biometrics fail capture or who refuse to give them, people without phones or online history from scoring. The excluded are disproportionately those whom the systems are often said to serve. Proof of personhood also raises the stakes of coercion: if each person has exactly one credential, a state, employer or abuser who can demand it can demand everything it unlocks, which is the risk Buterin named [11]. Biometric enrolment involves a lasting record of the body; even where templates are deleted, the act of enrolment, often in exchange for tokens, has drawn objections on grounds of consent [10]. The ecological footprint of these systems is small; the Orb is a piece of hardware, and the rest is computation.

## 6. Synthesis

A blockchain counts keys, and keys are free, so any use that counts people needs something scarcer than a key. Douceur showed that the scarcity must come from somewhere outside the protocol, and every scheme since has chosen a source: relationships, presence, accounts, documents, bodies or states. Each source sets a price on an extra identity and an error rate on real people.

The investigation adds precision to that picture. Biometric registers grow harder to run accurately as they grow, because the chance of wrongly flagging a new person rises with the number already enrolled; at billions of people, only several modalities or several regional registers suffice. Social graphs score how connected a group is to the trusted, which treats an isolated honest community like a Sybil region. Scored attestations make fakes more expensive in proportion as they shut out honest people. And zero-knowledge credentials keep applications from linking a person across services but cannot stop each application learning whatever it asks for.

The useful question is therefore not which scheme proves personhood but which combination of price, exclusion and disclosure suits a given use. A vote worth millions should not rest on identities that cost dollars; a basic income should not rest on a register that turns away honest people; and an age check should reveal one bit. Pluralism, several schemes for several contexts, is less a compromise than the conclusion the trade-offs point to.

## 7. The strongest case against

*Biometric error rates are far better than the model.* Deployed systems use better encodings, both eyes and liveness checks. Reply: agreed that real systems do better than a single iris at a fixed threshold, and section 4.1 says so, using Daugman's own published rates. Proposition 1 does not depend on the model: whatever the per-comparison error, the honest-rejection rate grows with N, and the operator must keep FMR below about 0.01/N. Daugman's point that this is cheap for irises is right; its cost appears as missed duplicates, which several samples per person cure.

*Social graph defences have been deployed successfully.* SybilRank and its successors have removed fake accounts at scale. Reply: they work where the trusted region is large and attackers have few links, and they are best at ranking rather than at admitting or excluding individuals. Proposition 2 describes their failure for weakly connected honest users, which deployments handle by combining graphs with other signals.

*The stamp model is invented.* Reply: it is illustrative, and the paper says so. Its point, that costly-to-fake signals are the ones honest users lack, follows from the assumed parameters, in which costly stamps are rare and holdings independent; the 2022 Gitcoin round's over-flagging, recorded in paper 23, is consistent with it but does not test it.

*Proof of personhood is unnecessary: stake-weighting is enough.* Reply: for consensus, yes. For uses that should treat people equally, stake-weighting gives the rich more say, which is the outcome those uses are designed to avoid (paper 21).

*Pluralism multiplies Sybils.* If a person may have several identities across schemes, a use that needs one person one identity cannot accept them all. Reply: correct. Pluralism suits uses that need "a person" in a context, not uses that need "exactly one" globally; for the latter, the paper's conclusion is that the stakes per identity must be kept below the cost of faking one.

## 8. What would change the conclusion

- Published error rates for a deployed biometric register at hundreds of millions of people, showing honest-rejection rates far below N × FMR because comparisons are not independent or are restricted by other data.
- A social-graph method that admits weakly connected honest communities while excluding well-connected Sybil regions, with validated error rates.
- Evidence that scored attestations can be calibrated to exclude few honest users while keeping fake identities above the value they unlock in common uses.
- A market study of the price of real personhood credentials, setting a measured ceiling on Sybil costs by scheme and country.
- Court or regulatory decisions establishing whether biometric proof-of-personhood can lawfully operate in the EU and elsewhere with token incentives.
- Deployment data from EU digital identity wallets showing how often services ask for more attributes than they need.

## 9. What is declined

The paper does not evaluate any vendor's security, audit any deployed system or measure real error rates; it uses published figures, a standard model of iris comparisons and synthetic data, with every assumption stated. It does not compare biometric modalities beyond iris, or treat liveness detection and presentation attacks in detail. It does not treat identity for AI agents beyond the personhood-credential proposal, which paper 28 takes up. And it does not give legal advice on data-protection law, which paper 22's approach to jurisdiction would require.

## Related papers in this series

Paper 1 (What a Blockchain Is For) on verification; paper 2 (Agreement and Its Price) on scarce resources in consensus; paper 21 (Ruling a Protocol) on one-person-one-vote and purchasable identities; paper 23 (Funding What Nobody Owns) on the value of an identity in quadratic funding; paper 24 (Privacy on a Public Ledger) on anonymity sets; paper 28 (Machines That Pay) on agent identity. The companion paper *Measures That Hold* gives the honest-route bound and the threshold-gate result used in §4.5–4.6; the companion paper *What a Personhood Check Verifies* splits personhood into binding, uniqueness and humanity and develops the rental ceiling and detection limits; *One Person, One Key?, Reviewed* records the checks behind the v0.3 changes.

## Appendix A. Computation

`code/04-personhood/personhood.py`, Python 3 and NumPy, seed 4; output in `output.txt`.

- **§1** iris false match rates from a Binomial(249, 0.5) impostor model at five thresholds; false non-match rates under an assumed normal same-eye distribution (mean 0.11, standard deviation 0.065); honest-rejection probabilities and false-pair counts at N = 18 million, 1.3 billion and 8 billion; the two-eye case.
- **§2** trust propagation for 12 steps from 20 seeds over a 4,000-user honest core (mean degree 8), a 200-user honest periphery joined by L edges and a 1,000-user Sybil region (mean degree 8) joined by g attack edges; mean degree-normalised trust relative to the core, five runs per setting.
- **§3** an eight-stamp scoring model with illustrative weights, honest holding probabilities and attacker costs; share of 100,000 simulated honest users passing and attacker's cheapest cost at five thresholds.
- **§4** anonymity sets for disclosed attribute combinations in a synthetic base of 8 million users (nationality Zipf(1.1) over 130 countries, birth year uniform 1950–2007, birth day and sex uniform).
- **§5** identities purchasable at three identity costs and two budgets.
- **§6** all-of and any-of combinations of four illustrative schemes.
- Added in v0.3: `code/sybil-review/review04.py` (R1 correlated stamp holdings, R2 rental cap, R3 k-of-K, R4 occlusion) and `code/sybil-identity/sybil.py` (S4 random draws with forfeit).

## Claim status summary

| Claim | Status |
|---|---|
| Sybil attacks unavoidable without a logically central authority | established [1] |
| SybilLimit: O(log n) Sybils per attack edge under fast mixing | established [2] |
| Human Passport: ~2m users, >110 partners, >$200m airdrops (Feb 2025) | reported [5] |
| Self: 8m users, 129 countries' passports (July 2025) | reported [6] |
| World: ~18m Orb-verified in 160 countries (April 2026) | reported [8] |
| BayLDA order (Dec 2024); Kenya High Court order (May 2025) | reported [9], [10] |
| Iris: ~250 degrees of freedom; no different-eye HD below 0.29 in 204m comparisons | reported [12] |
| Aadhaar: 99.965% of duplicates caught in 84m enrolments | reported [13] |
| EUDI wallets due 24 Dec 2026; 24 of 27 states late | reported [16] |
| Proposition 1: honest rejection ≈ N × FMR | derived |
| Iris FMR by threshold (Daugman's table, 7 rotations); FNMR under Daugman's non-ideal same-eye distribution | reported [21]; derived |
| Regulatory actions against World in Colombia, the Philippines (Oct 2025) and Thailand (Nov 2025) | reported [19], [20] |
| Proposition 2: graph trust measures connection, not honesty | derived from [2]; illustrated in simulation |
| Stamp scoring: cost rises in proportion, honest pass rate falls faster | modelled (illustrative parameters) |
| Proposition 3: unlinkable pseudonyms do not prevent narrowing by disclosed attributes | derived |
| Nationality + birth date leaves a median set of 13 in 8m synthetic users | measured in simulation (synthetic population) |
| Proposition 4: all-of sums costs and multiplies pass rates; any-of takes the cheapest cost | derived; illustrated with assumed parameters |
| Proposition 5: rental ceiling R; all-of cost ≤ min(Σcᵢ, R) | derived (honest-route bound) |
| World credentials bought for ~$30 (May 2023); reclaim by re-scan | reported [22] |
| Stamp pass rate at threshold 20 is 6–15% depending on correlation of holdings | modelled (illustrative parameters) |
| 2-of-4 gate $24.20 / 61%; random 2-of-4 with forfeit ~$108 / 20% | modelled (illustrative parameters) |
| Occlusion defeats deduplication without a capture-quality gate (median missed below ~290 bits at 0.28) | derived from [23] under the stated same-eye distribution |
| Passport schemes are unique per document; dual nationals hold several valid documents | reported for one scheme [24]; argued for the class |
| Human Passport 2.18m verified accounts, $512m protected (June 2026) | reported [25] |
| Every scheme trusts an enrolment party and can be defeated by buying real identities | judgement on the taxonomy |
| Pluralism follows from the trade-offs | judgement |

## References

[1] Douceur, J. R. (2002). The Sybil Attack. In *Peer-to-Peer Systems: First International Workshop (IPTPS 2002)*, Lecture Notes in Computer Science 2429, Springer. https://www.microsoft.com/en-us/research/publication/the-sybil-attack/

[2] Yu, H., Gibbons, P. B., Kaminsky, M. and Xiao, F. (2008). SybilLimit: A Near-Optimal Social Network Defense against Sybil Attacks. *IEEE Symposium on Security and Privacy*. https://www.comp.nus.edu.sg/~yuhf/yuh-sybillimit.pdf

[3] Borge, M., Kokoris-Kogias, E., Jovanovic, P., Gasser, L., Gailly, N. and Ford, B. (2017). Proof-of-Personhood: Redemocratizing Permissionless Cryptocurrencies. *IEEE Security & Privacy on the Blockchain (IEEE S&B)*. https://bford.info/pub/dec/pop-abs/

[4] Siddarth, D., Ivliev, S., Siri, S. and Berman, P. (2020). Who Watches the Watchmen? A Review of Subjective Approaches for Sybil-Resistance in Proof of Personhood Protocols. *Frontiers in Blockchain* 3. https://www.frontiersin.org/articles/10.3389/fbloc.2020.590171

[5] Decrypt (2025), Chainwire press release. Holonym Foundation Acquires Gitcoin Passport to Onboard Its 2M Users to Create World's Largest Proof of Humanity Solution. 10 February 2025. https://decrypt.co/305249/holonym-foundation-acquires-gitcoin-passport-to-onboard-its-2m-users-to-create-worlds-largest-proof-of-humanity-solution

[6] Biometric Update (2025). Google Cloud partners with ZKP identity verification protocol Self. 25 July 2025. https://www.biometricupdate.com/202507/google-cloud-partners-with-zkp-identity-verification-protocol-self

[7] Buterin, V. (2023). What do I think about biometric proof of personhood? 24 July 2023. https://vitalik.eth.limo/general/2023/07/24/biometric.html

[8] The Block (2026). World rolls out World ID 'proof of human' upgrade with Tinder integration, Zoom feature and ticketing tools. 17 April 2026. https://www.theblock.co/post/397857

[9] The Block (2024). German authority orders eyeball-scanning World project to delete data after investigation. 19 December 2024. https://www.theblock.co/post/331713

[10] High Court of Kenya, *Katiba Institute v Tools for Humanity*, [2025] KEHC 5629, judgment of 5 May 2025; reported in The Block, Kenya court rules against Sam Altman's World, orders data deletion and halts biometrics collection, 6 May 2025. https://www.theblock.co/news/regulation/2025-05-06-kenya-court-rules-against-sam-altmans-world-orders-data-deletion-and-halts-biometrics-collection-353182

[11] Buterin, V. (2025). Does digital ID have risks even if it's ZK-wrapped? 28 June 2025. https://vitalik.eth.limo/general/2025/06/28/zkid.html ; quoted in The Block, Vitalik Buterin warns Sam Altman's World digital IDs risk killing pseudonymity online. https://www.theblock.co/post/360201

[12] Daugman, J. and Malhas, I. (2004). Iris recognition border-crossing system in the UAE. *International Airport Review* 2004(2). https://www.cl.cam.ac.uk/~jgd1000/UAEdeployment.pdf

[13] Unique Identification Authority of India (2012). Press release on biometric accuracy, 23 January 2012. https://www.uidai.gov.in/images/pressrelease/press_release_biometrics_23012012.pdf

[14] Adler, S., Hitzig, Z., Jain, S. et al. (2024). Personhood credentials: Artificial intelligence and the value of privacy-preserving tools to distinguish who is real online. arXiv:2408.07892. https://arxiv.org/abs/2408.07892

[15] *Key and Census* (2026). Derivation-of-value track of the first anthology of this project (held in the project's files, not published), §II, drawing on its earlier papers *The Multiplicity Freedom* and *The Census of Errors*. `anthology-2/dov-papers/key-and-census.md`.

[16] Euronews (2026). EU digital wallet: 24 of 27 members will miss the deadline. 16 September 2026. https://www.euronews.com/2026/09/16/eu-digital-wallet-24-of-27-members-will-miss-the-deadline

[17] Cao, Q., Sirivianos, M., Yang, X. and Pregueiro, T. (2012). Aiding the Detection of Fake Accounts in Large Scale Social Online Services. *9th USENIX Symposium on Networked Systems Design and Implementation (NSDI '12)*. https://www.usenix.org/conference/nsdi12/technical-sessions/presentation/cao

[18] Ford, B. (2006). Sybil Parties: An Offline Foundation for Online Accountability. 24 September 2006. https://bford.info/log/2006/0924-SybilParties.html ; Ford, B. and Strauss, J. (2008). An Offline Foundation for Online Accountable Pseudonyms. *Workshop on Social Network Systems (SocialNets '08)*. https://bford.info/pub/net/sybil-abs/

[19] Biometric Update (2025). Colombia orders World shut down citing biometrics compliance failures. 20 October 2025. https://www.biometricupdate.com/202510/colombia-orders-world-shut-down-citing-biometrics-compliance-failures

[20] Invezz (2025). Thailand asks Worldcoin to suspend operations and delete all user data. 26 November 2025. https://invezz.com/news/2025/11/26/thailand-asks-worldcoin-to-suspend-operations-and-delete-all-user-data/

[21] Daugman, J. How Iris Recognition Works (Table 1 and Fig. 9), https://www.cl.cam.ac.uk/~jgd1000/irisrecog.pdf ; and Why False Match Probability does not Accumulate in Large Database Searches, https://www.cl.cam.ac.uk/~jgd1000/largedatabases.html

[22] The Block (2023). Sam Altman's Worldcoin rolls out fresh measures to combat black market. 18 May 2023 (reporting BlockBeats). https://www.theblock.co/post/231433/worldcoin-iris-black-market

[23] Daugman, J. (2005). Results from 200 billion iris cross-comparisons. University of Cambridge Computer Laboratory Technical Report UCAM-CL-TR-635, eq. 2. https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-635.pdf

[24] ytanaka6174 (2026). Sigil: Address Verification with Passport – good or bad idea? Ethereum Magicians forum, 3 June 2026. https://ethereum-magicians.org/t/sigil-address-verification-with-passport-good-or-bad-idea/28689

[25] Holonym Foundation (2026). Holonym Foundation Quarterly Update: Q2 2026. 10 July 2026. https://www.human.tech/blog/holonym-foundation-quarterly-update-q2-2026

## Change log

- v0.2 (8 Dec 2026): cold-read and reference-audited draft.
- v0.3 (15 Dec 2026): edits from *One Person, One Key?, Reviewed*, approved by the author: Proposition 5 (rental ceiling) added; stamp-model correlation range; k-of-K gates and random draws with forfeit in §4.6; quality attacks on iris deduplication in §4.1; taxonomy gains a binding column and multiple valid documents; verification-boundary sentence in §2.2; Human Passport figures updated to June 2026; claim table extended. EUDI wallet status (deadline 24 Dec 2026) to be rechecked after the deadline.

---

*v0.2 changes (8 December 2026): after a cold read and reference audit, §4.1 now uses Daugman's published false-match table (best of seven rotations, about ten times the single-comparison model), states that World checks both irises, uses Daugman's non-ideal same-eye distribution explicitly, and adds his argument that false matches need not accumulate as the strongest reply; Proposition 2 now reports that Sybils were always separated from the honest core, cites SybilRank and its per-community seeding, and notes the attack-edge regime; the sign of the correlation effect in §4.6 corrected; Buterin's 2025 post quoted from the primary source with its title; the stamp model's conclusion tied to its assumptions; World's privacy design described accurately in the taxonomy; regulatory actions in Colombia, the Philippines and Thailand added; Ford's pseudonym parties cited; Kenya judgment cited; the EU wallet count attributed.*

*Corrected in place, 18 December 2026: a cross-reference to a list of seven questions in paper 1, which has no such list, removed with its labels. See the errata.*
