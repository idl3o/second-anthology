---
title: "Credentials You Carry"
subtitle: "Self-sovereign identity, verifiable credentials and the EU digital identity wallet: standards, deployments and the privacy trade"
series: "Second Anthology, Part VI: The Wider Field"
paper: 34
version: "v0.2"
date: 2026-12-09
status: "draft, reviewed"
license: "CC BY 4.0"
---

# Credentials You Carry

*Second Anthology, Paper 34 · v0.2 · 9 December 2026*

## Abstract

For two decades, digital identity has promised that people could carry their credentials, such as a driving licence, a diploma or proof of age, in a wallet they control, show only what a situation requires, and do so without the issuer learning where they went. This paper traces how that promise moved from the blockchain-based "self-sovereign identity" movement of 2016–2020 into government standards and wallets by 2026, and what it delivers on privacy. The standards are now settled: the W3C published Verifiable Credentials 2.0 as a Recommendation in May 2025, the OpenID Foundation finalised its presentation protocol in July 2025, and the IETF published SD-JWT, a selective-disclosure token format, as RFC 9901 in November 2025. The deployments are large where governments issue them: Italy's IT-Wallet passed 12 million wallet instances (cumulative, including renewals) and 10 million digital driving licences by June 2026, and US mobile driving licences are accepted at airport security in 21 states and Puerto Rico. The EU regulation requires every member state to offer a wallet by about 24 December 2026; as of December 2026, Denmark's and Italy's were the only national wallets in general use and none was yet certified under the EU scheme. Meanwhile the foundation behind Sovrin, the blockchain ledger once at the centre of the movement, dissolved in May 2025, leaving its main network as a read-only archive. The paper's investigation finds three things. First, selective disclosure protects privacy only when what is disclosed leaves a large crowd: proof of being over 18 hides an adult among about 62 million German adults aged 18 to 80, but full date of birth leaves about 2,700 and date of birth with sex and postcode leaves less than one, so most such disclosures identify. Second, when the EU wallet's formats are presented in the plain way, each presentation reveals a fixed issuer signature, so presentations of the same credential can be linked; issuing batches of single-use credentials hides that from colluding verifiers only while the batch lasts, and never from an issuer who colludes with verifiers. Zero-knowledge presentations, now open-sourced for age checks, hide both the issuer's signature and the holder's key and so defeat both kinds of linkage, leaving only metadata such as issuer and timing. Third, privacy and protection against lending pull against each other: batch size doubles as a rate limit, so a batch of single-use proofs bounds how many people one holder's credential can serve if the holder lends their phone or relays proofs, and zero-knowledge proofs, which can be generated without limit, remove that bound unless the wallet's hardware imposes one. The movement's lasting contribution is the data model and the wallet. The blockchain turned out to be the part it did not need.

## Plain-language summary

A digital identity wallet is an app on your phone that holds official documents, such as your driving licence, issued in a form that a shop, website or official can check cryptographically. The idea is that you show only what is needed, for example "over 18" instead of your whole licence, and that the government that issued it does not learn where you used it. This idea began in the blockchain world, under the name "self-sovereign identity", but the parts that are being used today are standards and phone apps run by governments, and the blockchain parts have mostly been dropped. Italy already has millions of people with digital driving licences on their phones, and every EU country is required to offer a wallet from the end of 2026, though most are late. This paper checks how private these wallets really are. Showing only your age is very private; showing your birth date, sex and postcode can identify you exactly. The formats chosen in Europe can let websites that compare notes recognise that the same credential was shown twice, unless the wallet holds many one-time copies, and even then the issuer could match them up. And the more private a proof is, the easier it is to lend it to someone else. New techniques called zero-knowledge proofs help, and Google has released them for age checks, but there is no setting that gives perfect privacy and perfect protection against misuse at once.

---

## 1. The question

In April 2016 Christopher Allen, a technologist who had co-authored the TLS standard, published "The Path to Self-Sovereign Identity," arguing that online identity had moved from centralised accounts to federated logins to "user-centric" designs, and should next become *self-sovereign*, which he glossed as "individual control across any number of authorities" [1]. He listed ten principles: existence, control, access, transparency, persistence, portability, interoperability, consent, minimalisation and protection. The idea was taken up by projects that used blockchains as public registries of identifiers and keys, with the Sovrin network the most prominent.

Ten years later, the vocabulary of that movement, *verifiable credentials*, *wallets*, *holders*, *issuers* and *verifiers*, has become the vocabulary of government identity programmes, above all the European Union's digital identity wallet. This paper asks what survived the journey, and what the resulting systems deliver on the promise that mattered most to the movement's founders and to the EU's lawmakers: that a person can prove what is needed and no more, without being tracked.

It is a synthesis of standards, deployments and the privacy research, with a small investigation that puts numbers on three trade-offs. Paper 4 of this series (*One Person, One Key?*) studied proof of personhood and found that disclosure narrows quickly: nationality plus date of birth left a median set of 13 people among 8 million. This paper extends that finding to the wallet's own disclosures.

The first anthology's *Key and Census* argued that "every verifiable mechanism, taken to its incentive-compatible limit, proves possession of a single integer and nothing else" [2]. A credential presentation is an instance. What a verifier checks is that someone holds a key that an issuer once bound to some attributes; whether that someone is the person the attributes describe is a separate matter, which the wallet's hardware and rules must supply. Section 4.4 shows where that gap opens.

## 2. Background

### 2.1 The three-party model

A verifiable credential involves three roles. An *issuer*, such as a government, university or bank, signs a set of claims about a *holder*. The holder keeps the credential in a *wallet* and presents it to a *verifier* (or *relying party*), who checks the issuer's signature and that the credential has not been revoked. The defining design goal, compared with logging in through an identity provider, is that the issuer is not contacted at presentation time and so does not learn which verifiers the holder visits.

### 2.2 Selective disclosure and unlinkability

Two privacy properties matter. *Selective disclosure* means presenting some attributes of a credential and not others: "over 18" without the birth date, or name without address. *Unlinkability* means that two presentations of the same credential cannot be recognised as coming from the same credential, either by two verifiers comparing notes or by a verifier and the issuer together. Selective disclosure limits what each presentation reveals; unlinkability limits what many presentations reveal together.

The common formats achieve selective disclosure by *salted hashes*: the issuer signs a list of hashes of each attribute with a random salt, and the holder reveals the attribute and salt for the ones they choose to disclose. Both SD-JWT (RFC 9901) [3] and the ISO mobile driving licence format, *mdoc* (ISO/IEC 18013-5) [4], work this way. The issuer's signature and the hashes are the same in every presentation of a given credential, so they act as a correlation handle. *Anonymous credentials*, an idea going back to David Chaum in 1985 and realised in schemes such as Camenisch–Lysyanskaya and BBS signatures, let the holder prove possession of a signature without revealing it, giving unlinkability by design. *Zero-knowledge proofs* more generally can prove a statement about a signed credential, such as "the birth date signed by this issuer is more than 18 years ago", without revealing the credential.

### 2.3 Self-sovereign identity and blockchains

The SSI movement used blockchains for two jobs: as a public registry of *decentralised identifiers* (DIDs), mapping identifiers to keys without a central authority, and as a registry of issuers' keys, credential schemas and revocation data. Sovrin, a permissioned ledger run by a foundation and a set of "stewards", was the best-known example. Others anchored DIDs on Bitcoin or Ethereum. Paper 33 (*Social Networks Without Owners*) describes the AT Protocol's DID registry, which is a directory run by a Swiss association, not a blockchain.

### 2.4 Before self-sovereign identity

Privacy-preserving credentials are older than the SSI movement, and some were deployed at national scale. In 2005 Kim Cameron, then Microsoft's chief identity architect, published "The Laws of Identity," which set out principles including "minimal disclosure for a constrained use" and the requirement that identity systems not create unwanted correlation between contexts [19]. The cryptography existed: IBM's Identity Mixer (Idemix), based on Camenisch–Lysyanskaya signatures from 2001, and Microsoft's U-Prove, based on Stefan Brands's work, both implemented anonymous credentials in the 2000s and early 2010s (Microsoft released U-Prove in 2010) and were piloted in European research projects, but neither became a mass consumer product.

Government eID cards went further. Germany's identity card, issued since November 2010, carries a chip that supports *restricted identification*, a per-service pseudonym that differs between services so that they cannot link a holder across them, and an *age verification* function that answers whether the holder is above a given age without revealing the birth date [20]. Estonia's national ID card, in use since 2002, gives every resident cryptographic signing and authentication. These systems delivered several of the SSI movement's privacy goals a decade before it existed, and their take-up for online use was modest, chiefly because card readers were a barrier and few services integrated them. The lesson the EU drew was that the phone, not the card, would be the carrier, and that acceptance had to be required by law.

### 2.5 The EU framework

Regulation (EU) 2024/1183, amending the 2014 eIDAS regulation, entered into force on 20 May 2024 [5]. It requires each member state to provide at least one *European Digital Identity Wallet* within 24 months of the main implementing acts, which entered into force on 24 December 2024, so by about 24 December 2026; it requires regulated private services and very large online platforms to accept the wallet a year later [5]. The regulation requires selective disclosure and that issuers not be able to track the use of the wallet, and it requires that wallets enable pseudonymous use where identification is not legally required. The technical choices are set by an *Architecture and Reference Framework* (ARF), whose version 2.0 dates from May 2025 and which has been revised several times since, and by implementing acts. The ARF's mandated formats are SD-JWT VC and mdoc.

## 3. State of the art

### 3.1 Standards

**Table 1. The standards stack, as of late 2026.**

| Layer | Standard | Status |
|---|---|---|
| Data model | W3C Verifiable Credentials Data Model 2.0 | W3C Recommendation, 15 May 2025 (one of seven published together) [6] |
| Token format | SD-JWT (IETF RFC 9901) | Proposed Standard, November 2025 [3] |
| Mobile document | ISO/IEC 18013-5 (mdoc / mDL) | International Standard, 2021 [4] |
| Presentation protocol | OpenID for Verifiable Presentations 1.0 | Final, 10 July 2025 [7] |
| Zero-knowledge age proof | Google Longfellow ZK libraries | Open-sourced 3 July 2025 [8] |

The stack converged in 2025. Its formats achieve selective disclosure by salted hashes; anonymous-credential formats such as BBS are being standardised at the IETF and W3C but are not in the EU's mandated set, in part because, as a group of cryptographers noted, "pairing-friendly curves (that are necessary for BBS) are not currently implemented in trusted phone hardware" [9].

### 3.2 Deployments

**Table 2. Deployments, late 2026.**

| Deployment | Scale | Note |
|---|---|---|
| Italy, IT-Wallet in the IO app | >12m wallet instances (cumulative, incl. renewals), >10.3m driving licences, >10.0m health cards (to Jun 2026); 15.0m active IO users [10] | Opened to all eligible residents 4 Dec 2024 |
| Denmark, AltID | National wallet in production from 3 Jun 2026 [11] | Not yet certified |
| EU wallets overall | Denmark live (Jun 2026); Italy's in general use, listed as launched as an EUDI wallet in Nov 2026; 0 certified; others in sandbox, delayed or announced (Oct–Dec 2026) [11][12][21] | Legal deadline ~24 Dec 2026; no formal postponement |
| EU age-verification app | Pilots in 7 states (Cyprus, Denmark, France, Greece, Ireland, Italy, Spain); Recommendation (EU) 2026/1035 asks states to deploy by 31 Dec 2026 [13] | Uses zero-knowledge techniques; works standalone or in a wallet |
| US mobile driving licences | Accepted at TSA in 21 states and Puerto Rico; Georgia ~800,000 users (~8% of population) [14] | ISO 18013-5 based; in Apple, Google and state apps |
| Sovrin MainNet | Shutdown announced 21 Oct 2024; foundation dissolved 21 May 2025; MainNet kept as a read-only archive with one caretaker (Jan 2026) [15][22] | Reasons: declining use, $2m debt, few stewards |

The pattern is clear. The deployments with scale are government-issued credentials in government or platform wallets, using ISO and IETF formats. The SSI ledger that was to anchor them wound down: "The community moved on," as one of Sovrin's earliest employees put it [15]; the foundation dissolved in May 2025 and MainNet survives only as a read-only archive [22]. The EU's own timetable is slipping. By December 2026, Denmark's AltID (June 2026) and Italy's IT-Wallet were the only national wallets in general use, and none was certified; ENISA's draft certification scheme was consulted on in April 2026 [11][12][21]. Germany passed its digital identities law on 15 October 2026 and plans its wallet for 2 January 2027; the Netherlands' wallet was delayed without a new date; France's existing identity app, with over 5 million users, is in production but is not an EUDI wallet [21].

### 3.3 What the wallet is asked to carry

The first credentials in the EU wallet are the *person identification data* (PID), a core set of identity attributes, and the mobile driving licence; the regulation and implementing acts add qualified electronic attestations of attributes, such as diplomas, professional qualifications and powers of representation for companies, and qualified electronic signatures, which the wallet must offer free of charge to natural persons for non-professional use [5]. Payment authentication is a planned use, through the banking industry's integration with the wallet. Italy's early experience shows what users added first: driving licences, health insurance cards and the European disability card, the credentials people carry most often [10]. In the United States, the most common use of mobile licences is at airport security, where the TSA reads them from the phone [14].

These are mostly credentials whose verifiers are institutions that already identify people: police officers, pharmacies, airlines, banks. In such uses the privacy question is less whether the verifier learns the holder's identity, which it is entitled to, than whether the issuer learns of the check, and whether verifiers can combine their records. The age-verification case is different: there the verifier is a website with no right to the holder's identity, and the privacy properties are the whole point. That is why age verification became the testing ground for zero-knowledge presentations [8][13].

### 3.4 The privacy debate

In June 2024 sixteen cryptographers, among them Jan Camenisch, Anja Lehmann, Anna Lysyanskaya, Bart Preneel and Carmela Troncoso, published a consensus feedback on the ARF [9]. Their central point was that the salted-hash approach, presented in the plain way, under a fixed issuer signature makes presentations linkable, both across verifiers and between issuer and verifiers, and leaks how many credentials a user holds and roughly when they are used: "We do not see a way to fix the proposed solution to meet all the privacy features as required by the regulation" [9]. The ARF's mitigation is *batch issuance*: the wallet holds many copies of a credential, each with its own salts, signature and key, and uses each copy once. The cryptographers noted that batch issuance does not protect against issuer–verifier collusion, conflicts with binding the credentials to one holder ("unlinkability would come at the expense of non-transferability"), and strains the limited key storage in phones' secure hardware. They recommended anonymous credentials of the BBS family and crypto-agility [9].

Two responses followed. Zero-knowledge proofs over existing mdoc credentials, which need no change to issuers' signing hardware, became practical: Google's Longfellow libraries, open-sourced in July 2025, prove statements such as age over 18 from an ECDSA-signed mdoc [8], and the EU age-verification blueprint and wallet implementations have adopted them. And in October 2026, Leonardo Rufini and Ivan Visconti described a *credential pooling* attack on the batch-issuance design: colluding holders combine credentials from different wallets into one presentation, because the fresh, unrelated keys that make batch copies unlinkable also prevent a verifier from checking that the credentials belong to one person; they proposed a binding attestation, built from standard components, that restores the check while preserving unlinkability to relying parties (though not against issuer–verifier collusion), at the cost of one extra signature verification, under half a millisecond [16].

## 4. Investigation

### 4.1 Method

The investigation uses a numpy script (`code/34-credentials/creds.py`, Appendix A). It (1) estimates how large a crowd each common disclosure leaves, calibrating a simple model against Golle's census measurement (Proposition 1); (2) counts how many presentations become linkable to colluding verifiers under batch issuance (Proposition 2); and (3) bounds how many people one holder's unlinkable age proofs can serve (Proposition 3). It uses published population figures and standards; it does not test any wallet.

### 4.2 What each disclosure leaves

Selective disclosure protects a holder only if the disclosed attributes are shared by many people. The size of that crowd is the holder's *anonymity set*.

**Calibration.** Latanya Sweeney reported in 2000 that 87 per cent of the US population was unique on sex, five-digit ZIP code and full date of birth [17]. Philippe Golle, using the 1990 and 2000 censuses, found 61 and 63 per cent and could not reproduce Sweeney's figure, so the gap is a disagreement between the studies, not a change between censuses [18]. A model that spreads the population uniformly over about 33,000 ZIP codes, two sexes and 80 years of birth dates puts 0.15 people in each cell and predicts 86 per cent unique, close to Sweeney's figure; allowing ZIP-code populations to vary (a lognormal spread with σ between 1 and 1.5) brings it to 57–72 per cent, around Golle's. The uniform model therefore overstates uniqueness somewhat and is used below as an upper bound on how identifying a disclosure is.

**Proposition 1 (most disclosures beyond a single bit identify).** Among about 62 million German adults aged 18 to 80, the uniform model gives the expected number of people sharing each disclosure as follows: over 18, about 62 million (about 70 million counting all adults); age in years, about 1 million; birth year and month, about 82,000; full birth date, about 2,700; full birth date and sex, about 1,350; full birth date, sex and postcode (of about 8,200), about 0.2, so the holder is unique with probability about 0.85.

The proposition makes concrete what the regulation's "selective disclosure" can and cannot do. Predicates (over 18, resident of a region, holds a licence of a given class) leave crowds of millions and are genuinely private. Disclosing exact values, as most online services request today, leaves crowds of thousands for one attribute and identifies the holder after three. Paper 4 found the same: nationality and date of birth narrowed 8 million people to median sets of 13. A wallet that supports selective disclosure protects privacy only if verifiers ask for predicates, and nothing in the formats obliges them to.

### 4.3 Linkability under batch issuance

**Proposition 2 (for plain presentations, batching hides linkage only while it lasts, and never from the issuer).** Suppose a holder makes n plain presentations, which reveal the issued signature, of a credential in a period and holds a batch of B single-use copies. If n ≤ B and each copy is used once, no two presentations share a signature, and verifiers comparing notes cannot link them through the credential. If n > B and copies are reused as evenly as possible, the number of pairs of presentations sharing a copy is Σ c_i(c_i − 1)/2 over the copies' use counts c_i, about B·k(k − 1)/2 with k = n/B. At 100 presentations a month, a batch of 30 yields 120 linkable pairs, a batch of 50 about 50, and a batch of 100 none; to stay unlinkable the wallet must fetch a new batch every B/n months. Against an issuer that colludes with verifiers, batching gives no protection, because the issuer knows every copy it issued. Two techniques do protect against that collusion: blind issuance, as in anonymous-credential schemes such as BBS, where the issuer never sees the signature the holder later uses, and zero-knowledge presentations, where the signature is never shown.

Two practical constraints follow. Each copy needs its own key, and if keys must live in the phone's secure hardware, the number of key slots bounds B, as the cryptographers noted [9]. And refreshing batches means contacting the issuer, which tells the issuer how often the holder uses the credential, one of the leaks the cryptographers listed. Zero-knowledge presentations remove the correlation handle at the verifier, because the proof reveals neither the signature nor the hashes. In the Longfellow scheme the circuit also verifies the device signature with the device key kept secret, so a presentation exposes neither the issuer's signature nor the holder's key [23]; what remains linkable is metadata such as the issuer, the validity window and timing.

### 4.4 Unlinkability against holder binding

A credential is meant to be used by the person it describes. Wallets enforce this by *holder binding*: each credential is bound to a key kept in the phone's secure hardware, and each presentation is signed with it. Because the key cannot be copied out of the hardware, a credential cannot simply be duplicated; lending it means handing over the phone or relaying each presentation through it in real time. Unlinkable presentations make such relaying hard to detect.

**Proposition 3 (the batch is also a lending limit).** Assume holder keys are bound to secure hardware, presentations are unlinkable, and the holder is willing to relay proofs for others. If the holder receives B single-use proofs per period, one holder's batch can serve up to B/u people (the holder included) who each need u proofs per period, without any verifier being able to detect the sharing. At a batch of 30 a month and 5 proofs a month each, one adult's credential covers six people; at 50 a month and 2 each, twenty-five. With zero-knowledge presentations, which can be generated from one credential without limit, the batch bound disappears, and only a rate limit enforced by the wallet's hardware or software remains.

In batch designs the bound is set by the issuer's batch size, which becomes a rate limit doing double duty: it controls both how often a holder must reveal usage to the issuer (Proposition 2) and how far a credential can be lent (Proposition 3). Raising it improves privacy and worsens lending; lowering it does the opposite. Rufini and Visconti's pooling attack is a related problem: naively binding all of a wallet's credentials to one key would let verifiers check they belong together but would make every presentation linkable, and their binding attestation shows that careful design can restore the check without that cost, though not against issuer collusion [16]. *Key and Census*'s point applies: the verifier learns that a key the issuer bound to "over 18" signed this presentation, and nothing about who is holding the phone [2].

### 4.5 Findings

1. The standards stack converged in 2025: VC 2.0 (May), OpenID4VP 1.0 (July), RFC 9901 SD-JWT (November) (Table 1; reported [3][6][7]).
2. Government-issued wallets reached scale where governments issued into them (Italy >12m instances, >10m licences); the EU-wide wallet deadline of about 24 December 2026 found two national wallets live and none certified; Sovrin's main network announced its likely shutdown (Table 2; reported [10]–[15]).
3. Predicates such as "over 18" leave crowds of tens of millions; exact birth date leaves thousands; birth date, sex and postcode usually identify (Proposition 1; modelled, calibrated to [17][18]).
4. For plain presentations, batch issuance prevents linkage by colluding verifiers only while each copy is used once, and never against issuer–verifier collusion; blind issuance and zero-knowledge presentations do protect against it (Proposition 2; derived, following [9][23]).
5. The batch is also a lending limit: with hardware-bound keys and a willing relaying holder, an unlinkable batch covers B/u people; zero-knowledge proofs remove that bound unless the wallet imposes one (Proposition 3; derived).

### 4.6 Sensitivity

Proposition 1's crowd sizes scale with population and the number of postcode areas; age structure is not uniform, so crowds for common birth years are larger and for rare ones smaller. The calibration shows the uniform model overstating uniqueness by about 23 percentage points for the triple (86 against 63 per cent); the qualitative ladder, millions to thousands to one, is robust. Proposition 2's count assumes even reuse after exhaustion; any reuse pattern links at least n − B presentations to earlier ones. Proposition 3 assumes verifiers cannot detect sharing by other means, such as device signals or behaviour, which in practice they partly can, and that the holder is willing to relay; without a willing holder, hardware binding prevents lending.

## 5. The four lenses

### 5.1 Technical

The technical lens shows a mature stack built on conservative choices. Salted-hash selective disclosure works with the ECDSA keys that phones' secure hardware already supports, and with the signing hardware governments already run, which is why the EU chose it. Its weakness, linkability through fixed signatures, is structural, and batching is a workaround with costs. Anonymous credentials solve it in principle but need cryptography phones' secure elements do not support. Zero-knowledge proofs over existing credentials are the bridge: they keep issuers' formats and hardware unchanged and add privacy at the holder's side, at the cost of computation on the phone, which the Longfellow work has brought within reach of ordinary devices [8].

The blockchain's role shrank to nothing in the deployments that matter. DIDs anchored on ledgers were meant to free identifiers from any authority, but government credentials have an authority by definition, and their trust lists are published by the authorities themselves. The EU wallet's trust framework is a set of lists maintained by member states and the Commission. Where a registry with no single owner is wanted, as for the AT Protocol's identifiers, a directory run by an association has been preferred to a chain.

### 5.2 Economic

The economics of identity wallets are those of two-sided platforms. Holders want a wallet only if many verifiers accept it; verifiers integrate only if many holders carry it. The SSI projects of 2016–2020 had neither side and no way to compel either. Governments have both: they issue the credentials people need and can require regulated services to accept them, which the EU regulation does from late 2027 [5]. Italy's numbers show what issuance alone achieves: millions of licences on phones within months of opening, driven by a credential people already needed [10]. Georgia's 8 per cent take-up of mobile licences, in a system where carrying the plastic card remains normal, shows the other side [14].

Who pays for verification is an open question. The issuer-not-contacted design means issuers cannot charge per check as identity providers do. Banks, which already run identity checks for regulation, are expected to be the largest relying parties, and their savings in onboarding are the main business case offered for the wallet. The SSI movement once imagined markets in which holders would be paid for sharing data, or issuers paid per verification through tokens on a ledger. None of those models reached scale. The deployed model is public infrastructure: governments issue at their own cost, wallets are free to citizens by law, and verifiers bear their own integration costs in exchange for cheaper, more reliable checks.

The privacy trade has an economic side too. Verifiers value linkable, exact data: it helps with fraud prevention, marketing and compliance. Every protection in Propositions 1 and 2 removes something a verifier would otherwise collect. Where the law requires minimisation and supervisors enforce it, verifiers will ask for predicates; where they do not, the formats allow them to ask for more, and users who want the service will usually agree.

### 5.3 Institutional

The institutional lens shows the regulation doing what code could not. The SSI movement's ten principles included persistence, portability and consent, none of which a protocol can enforce against an issuer who stops issuing. The eIDAS revision makes some of them law: wallets must be free to citizens, must allow selective disclosure, and issuers must not track usage. It also creates new duties: registration of relying parties, and the right of users to see which parties requested what [5]. These are institutional guarantees in Ostrom's and O'Neill's sense (paper 31): rules and evidence of compliance, not cryptographic impossibility.

The cryptographers' critique is in part a critique of relying on law where cryptography could do the job: an issuer *forbidden* to track usage is weaker than an issuer *unable* to [9]. The EU's response so far has been to adopt zero-knowledge techniques in the age-verification app and to allow them in wallets, moving some guarantees from law to mathematics [13].

### 5.4 Human and ecological

For users, a wallet holding a driving licence is a convenience that quickly becomes normal, as Italy's take-up suggests. The privacy questions are harder to see. Proposition 1 shows that users protected by selective disclosure are protected only when verifiers ask for little, and users cannot easily judge what a request reveals. The regulation's dashboard of past requests helps after the fact. Wallets also concentrate risk: a phone that holds every credential is a single target for theft and coercion, and people without smartphones or with older ones are left with paper and plastic. Coercion deserves particular attention. A credential that can be shown selectively can also be demanded selectively, by an employer, a landlord or a partner, and the holder's control of the wallet does not protect them from being told to open it. The regulation's dashboard of past requests helps a user see what was taken; it does not help them refuse.

There is also a question of who is left out. Germany's eID card showed that an excellent privacy design can go largely unused when it is inconvenient. The phone wallet removes the card reader, but it adds a dependence on two phone-platform companies whose operating systems control the secure hardware and, increasingly, the browser interfaces through which credentials are requested online. The W3C's Digital Credentials API, through which websites ask the browser for a credential, puts the browser and operating system in the path of every online presentation. That is a new access point in Giddens's sense (paper 31), and its operators are not the issuers. The API was still a W3C Working Draft in July 2026, though browsers had begun to ship it [24].

The ecological footprint is small. Credentials are signed documents on phones; issuance, verification and even zero-knowledge proving are modest computations, and the deployments that scaled did so without ledgers.

## 6. Synthesis

The self-sovereign identity movement set out to give people credentials they control, show selectively and use without being tracked. Ten years on, the first two have arrived through government wallets, ISO and IETF formats and W3C data models, and the third is partly delivered. The movement's blockchains did not survive the journey: the authorities that issue credentials publish their own trust lists, and the flagship ledger's foundation dissolved for lack of use, leaving a read-only archive.

The privacy result is a set of trades, not a guarantee. Selective disclosure is strong for predicates and weak for exact values (Proposition 1). The formats chosen for scale, presented plainly, carry correlation handles that batching hides only partly and never from the issuer (Proposition 2). And the batch that limits linkage also limits lending, so privacy and protection against lending pull against each other (Proposition 3). Zero-knowledge proofs ease Propositions 1 and 2, but they remove the batch limit that bounds lending in Proposition 3, because a verifier that cannot link presentations also cannot count how many came from one credential.

The useful frame is the one paper 31 suggested: which guarantees rest on mathematics, which on hardware, and which on law. In the EU wallet, issuers' signatures and selective disclosure rest on mathematics; holder binding rests on phones' secure hardware; issuer non-tracking and verifier restraint rest largely on law, with zero-knowledge proofs moving some of them to mathematics. That mix is defensible, but it is not self-sovereignty. It is a well-regulated wallet.

## 7. The strongest case against

**"Batch issuance is a temporary measure; anonymous credentials will replace it."** Possibly. The ARF allows evolution, and the cryptographers' recommendation of crypto-agility is widely accepted. Until phones' secure hardware supports the needed curves, or zero-knowledge proofs over ECDSA become the default, the deployed systems will have the properties Proposition 2 describes.

**"Proposition 1 is irrelevant because wallets will request predicates."** Some will. The regulation requires data minimisation, and the age-verification app shows predicates working. But most online services today ask for exact dates of birth and addresses, and nothing in the formats compels predicates; enforcement depends on relying-party registration and supervision.

**"Lending is not a privacy problem."** It is a holder-binding problem, but it bears on privacy because the remedies for it, binding credentials together or rate-limiting issuance, reduce privacy. That is why Proposition 3 belongs here.

**"Germany's eID card already solved this, so the wallet adds nothing."** The card shows that per-service pseudonyms and age predicates are deployable, and the paper cites it as such. Its online use stayed small because of readers and integration costs, and its credentials were limited to what the card held. The wallet's additions are the phone as carrier, credentials from many issuers, and a legal duty for services to accept it. Whether the wallet's privacy matches the card's depends on whether zero-knowledge presentations become the default.

**"The blockchain was never essential to SSI."** Many in the movement would agree, and the paper's finding is consistent with it. The point is historical: the movement began with ledgers at its centre, and the systems that scaled removed them.

## 8. What would change the conclusion

- Certified EU wallets offering unlinkable presentations by default, through zero-knowledge proofs or anonymous credentials, would weaken Proposition 2's practical force.
- Secure phone hardware supporting pairing-friendly curves, allowing BBS credentials with hardware holder binding, would change the trade in Proposition 3.
- Evidence that relying parties mostly request predicates rather than exact values would weaken Proposition 1's practical force.
- A blockchain-anchored identity system reaching government scale would change the synthesis's verdict on ledgers.

## 9. What is declined

The paper does not test any wallet or measure real presentations. It does not survey every national programme, the UK's digital driving licence or India's DigiLocker and Aadhaar, which deserve their own treatment. It does not assess the security of secure hardware or biometric unlock. It does not cover proof of personhood (paper 4) or credential use in decentralised finance.

## Related papers in this series

Paper 4 (*One Person, One Key?*) treats proof of personhood and disclosure. Paper 16 (*Proofs Without Disclosure*) treats zero-knowledge proof systems. Paper 24 (*Privacy on a Public Ledger*) treats anonymity sets in mixers, and its finding that an anonymity set shrinks with every attribute an observer can condition on is Proposition 1's in another setting. Paper 31 (*What Trust Is*) separates guarantees by mathematics, hardware and law. Paper 33 (*Social Networks Without Owners*) treats portable identifiers.

## Appendix A. Computation

`code/34-credentials/creds.py`, output in `output.txt`:

1. Proposition 1: uniform Poisson cells; P(unique) = e^(−λ) with λ = population / cells; calibration against US 2000 with ZIP sizes drawn lognormal (σ ∈ {0, 1, 1.5, 2}); German ladder with 62m adults aged 18–80, 63 birth years, 8,200 postcodes.
2. Proposition 2: linkable pairs = Σ c_i(c_i − 1)/2 with use counts as even as possible, for n ∈ {10, 30, 100} presentations per month and B ∈ {10, 30, 50, 100}.
3. Proposition 3: people covered = ⌊B/u⌋ for B ∈ {10, 30, 50}, u ∈ {2, 5, 10}.

## Claim status summary

| Claim | Status |
|---|---|
| Allen 2016: four stages, ten principles | reported [1] |
| VC 2.0 Recommendation 15 May 2025; OpenID4VP final 10 Jul 2025; RFC 9901 Nov 2025 | reported [3][6][7] |
| Longfellow ZK open-sourced 3 Jul 2025 | reported [8] |
| Cryptographers: salted hashes linkable; batching fails against issuer collusion; BBS curves absent from phone hardware | reported [9] |
| Italy: >12m wallet instances, >10.3m licences, 15.0m active IO users (Jun 2026) | reported [10] |
| EU: wallet deadline ~24 Dec 2026; Denmark and Italy in general use, 0 certified (Dec 2026); Germany 2 Jan 2027 | reported [5][11][12][21] |
| Age-verification Recommendation (EU) 2026/1035; deploy by 31 Dec 2026 | reported [13] |
| US mDL at TSA in 21 states + PR; Georgia ~800,000 users | reported [14] |
| Sovrin shutdown announced 21 Oct 2024; foundation dissolved May 2025; read-only archive | reported [15][22] |
| Credential pooling attack and CRESTA (Oct 2026) | reported [16] |
| Sweeney 87%, Golle 63% unique on sex, ZIP, birth date | reported [17][18] |
| Cameron's Laws of Identity (2005); German eID card restricted identification and age verification (2010) | reported [19][20] |
| Disclosure ladder for Germany (62m adults 18–80) | modelled (Prop. 1) |
| Batching linkage count (plain presentations); no protection against issuer collusion; ZK and blind issuance do protect | derived (Prop. 2) [23] |
| Lending bound B/u under hardware binding; removed by unlimited ZK proofs | derived (Prop. 3) |

## References

[1] Allen, C. (2016). The path to self-sovereign identity. 26 April 2016. https://www.lifewithalacrity.com/article/the-path-to-self-soverereign-identity/

[2] *Key and Census* (2026). First anthology (Derivation of Value). `dov-papers/key-and-census.md`.

[3] Fett, D., Yasuda, K. and Campbell, B. (2025). RFC 9901: Selective Disclosure for JSON Web Tokens. IETF, November 2025. https://www.rfc-editor.org/info/rfc9901/

[4] ISO/IEC 18013-5:2021. Personal identification: ISO-compliant driving licence, part 5: mobile driving licence (mDL) application. https://www.iso.org/standard/69084.html

[5] Regulation (EU) 2024/1183 amending Regulation (EU) No 910/2014 as regards establishing the European Digital Identity Framework. OJ L, 30 April 2024. https://eur-lex.europa.eu/eli/reg/2024/1183/oj ; timeline: Open ID Europe, EUDI wallet rollout timeline, https://www.openideurope.eu/digital-identity/eudi-wallet-timeline/

[6] W3C (2025). Verifiable Credentials Data Model v2.0. W3C Recommendation, 15 May 2025. https://www.w3.org/TR/vc-data-model-2.0/ ; Biometric Update, 16 May 2025, https://www.biometricupdate.com/202505/verifiable-credentials-2-0-now-a-w3c-standard

[7] OpenID Foundation (2025). OpenID for Verifiable Presentations 1.0 final specification approved. 10 July 2025. https://openid.net/openid-for-verifiable-presentations-1-0-final-specification-approved/

[8] Google (2025). Now open source: our zero-knowledge proof libraries for age assurance. 3 July 2025. https://blog.google/innovation-and-ai/technology/safety-security/opening-up-zero-knowledge-proof-technology-to-promote-privacy-in-age-assurance/

[9] Baum, C., Blazy, O., Camenisch, J., Hoepman, J.-H., Lee, E., Lehmann, A., Lysyanskaya, A., Mayrhofer, R., Montgomery, H., Nguyen, N. K., Preneel, B., shelat, a., Slamanig, D., Tessaro, S., Thomsen, S. E. and Troncoso, C. (2024). Cryptographers' feedback on the EU Digital Identity's ARF. June 2024. https://www.blazy.eu/Papers/2024-cryptographers-feedback-on-the-eu-digital-identity-s-arf.pdf

[10] De Marco, G., Rosati, C., Cestoni, L., Di Loreto, F. and Donzelli, P. (2026). From standards to adoption: the Italian IT-Wallet as an early implementation of the European Digital Identity Wallet. *Software* 5(4), 49. https://doi.org/10.3390/software5040049

[11] Open ID Europe (2026). EUDI wallet rollout timeline 2024–2027 (status October 2026). https://www.openideurope.eu/digital-identity/eudi-wallet-timeline/

[12] Signicat. EUDI Wallet live tracker (retrieved December 2026). https://www.signicat.com/eudi-wallet-live-tracker

[13] Open ID Europe (2026). EU age verification app: the blueprint explained. https://www.openideurope.eu/digital-identity/eu-age-verification/

[14] Teale, C. (2026). Mobile IDs are an "easy sell," but state leaders urge more education. Route Fifty, 8 September 2026. https://www.route-fifty.com/emerging-tech/2026/09/mobile-ids-are-easy-sell-state-leaders-urge-more-education/415833/

[15] ID Tech (2024). "The community moved on": Sovrin announces MainNet's "likely shutdown". https://idtechwire.com/the-community-moved-on-sovrin-announces-mainnets-likely-shutdown/ ; Sovrin Foundation, https://sovrin.org/sovrin-foundation-mainnet-ledger-shutdown-likely-on-or-before-march-31-2025/

[16] Rufini, L. and Visconti, I. (2026). Fooling relying parties of the EUDI wallet architecture: credential pooling attacks and CRESTA, a standard-compliant countermeasure. arXiv:2610.41655, 30 October 2026. https://arxiv.org/abs/2610.41655 (v2, 14 November 2026)

[17] Sweeney, L. (2000). Simple demographics often identify people uniquely. Carnegie Mellon University, Data Privacy Working Paper 3. https://dataprivacylab.org/projects/identifiability/paper1.pdf

[18] Golle, P. (2006). Revisiting the uniqueness of simple demographics in the US population. *Proceedings of the 5th ACM Workshop on Privacy in Electronic Society*. https://crypto.stanford.edu/~pgolle/papers/census.pdf

[19] Cameron, K. (2005). The laws of identity. Microsoft, May 2005. https://www.identityblog.com/stories/2005/05/13/TheLawsOfIdentity.pdf

[20] German Federal Office for Information Security (BSI). Technical Guideline TR-03110: Advanced security mechanisms for machine readable travel documents and eIDAS token (restricted identification, age verification). https://www.bsi.bund.de/EN/Themen/Unternehmen-und-Organisationen/Standards-und-Zertifizierung/Technische-Richtlinien/TR-nach-Thema-sortiert/tr03110/tr-03110.html

[21] Meelo (2026). EUDI wallet: état des lieux par pays de l'UE. 27 October 2026. https://getmeelo.com/en/articles-blogs/eudi-wallet-etat-des-lieux-pays-ue

[22] Trinsic (2026). Trinsic assumes caretaker role for the Sovrin network archive. January 2026. https://trinsic.id/trinsic-assumes-caretaker-role-for-the-sovrin-network-archive ; Sovrin Foundation, https://sovrin.org/?p=15740

[23] Frigo, M. and shelat, a. (2024). Anonymous credentials from ECDSA. IACR ePrint 2024/2010. https://eprint.iacr.org/2024/2010.pdf

[24] W3C (2026). Digital Credentials. Working Draft, 15 July 2026. https://www.w3.org/TR/2026/WD-digital-credentials-20260715/

---

*Credentials You Carry, v0.2, 9 December 2026. Changes from v0.1 after a fresh-reviewer cold read: zero-knowledge presentations (Longfellow) hide the holder key as well as the issuer signature, so Proposition 2 is scoped to plain presentations and notes that ZK and blind issuance defeat issuer collusion; Proposition 3 reframed (hardware binding assumed; the batch is a lending limit that unlimited ZK proofs remove); Rufini and Visconti's CRESTA correctly described as preserving unlinkability; wallet status corrected (Denmark and Italy; Germany 2 Jan 2027; none certified); Sovrin foundation dissolved May 2025, MainNet a read-only archive; Allen quoted exactly; Golle's 1990 figure added; Germany ladder on 62m adults aged 18–80; integer reuse count (120); Digital Credentials API status noted.*
