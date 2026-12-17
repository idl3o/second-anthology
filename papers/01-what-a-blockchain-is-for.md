---
title: "What a Blockchain Is For"
subtitle: "When a shared record kept by strangers beats a database, a log, a court or a clerk"
series: "The Second Anthology"
part: "I. Foundations"
number: 1
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation, with a literature synthesis"
---

# What a Blockchain Is For

*When a shared record kept by strangers beats a database, a log, a court or a clerk*

The Second Anthology · Paper 1 · v0.2 draft · 8 December 2026

---

## Abstract

Since 2015 at least thirty published decision schemes have tried to say when a blockchain is the right tool, and a 2018 review found that they contradict each other and mostly ignore the alternatives. This paper starts again from what a shared record must do. It separates three guarantees a blockchain can give: a history that no single keeper can rewrite, admission that no gatekeeper controls, and rules that every participant enforces for themselves. It sets these against the cheaper tools that give each one: a registry with an accountable clerk, a database shared among trusted parties, and a signed append-only log watched by outside auditors. The analysis finds that only open admission, together with rule enforcement among participants whom nobody admitted, cannot be had more cheaply. Ten deployed systems are then scored: Bitcoin, a decentralised exchange, dollar stablecoins, Certificate Transparency, Georgia's land registry, TradeLens, the Australian Securities Exchange's CHESS replacement, the bank trade-finance networks we.trade and Marco Polo, Broadridge's Distributed Ledger Repo, and Diem. In every case where the blockchain was necessary, someone would otherwise have been excluded or overruled. In every case where it was not, the project's fate was decided by something else: industry coordination, regulation, or the truth of the data going in. The paper proposes one question to replace the flowcharts: *who would be excluded or overruled without it?* If the answer is nobody, a database or a log will do.

## Plain-language summary

A blockchain is a record that many people keep copies of and that nobody can quietly change. That is useful, but there are older and cheaper ways to get most of it: a trusted registry, a shared database, or a public log that outside auditors check. This paper asks what a blockchain gives that those cannot. The answer is narrow: it lets people who were never invited take part on the same rules as everyone else. Looking at ten real systems, the ones that needed a blockchain all needed that. The ones that did not need it mostly failed, or succeeded, for reasons that had nothing to do with the blockchain. A useful test for any project is to ask who would be shut out, or overruled, if the record were kept in an ordinary way. If nobody would be, the blockchain is probably not needed.

---

## 1. The question

When does a shared, append-only record kept by parties who do not trust each other do better than the alternatives?

The question matters for money and attention. Some of the best-funded enterprise ledger projects were cancelled after years of work: the Australian Securities Exchange wrote off A$245 to 255 million before tax on one of them in 2022 [25]. Meanwhile open blockchains have kept growing, and stablecoins alone stood at about $282 billion in supply at the end of November 2026 [28]. Both facts need explaining. A good answer should say why the first kind of project fails and the second kind persists, and it should say so in advance.

The paper is built to give that answer in a form someone could apply to a new proposal. Section 2 defines the terms and the alternatives. Section 3 reviews what is already known. Section 4 is the investigation: it separates what a blockchain guarantees, matches each guarantee to the cheapest tool that provides it, and scores ten deployed systems. Section 5 reads the result through four lenses (technical, economic, institutional, human). Sections 6 to 9 give the synthesis, the best case against it, what would change it, and what is not claimed.

## 2. Background

### 2.1 A record and its keepers

A **record** here is a list of entries that only grows, such as transactions, titles or certificates, together with a **state** computed from it, such as balances or current owners. A **writer** is anyone who can add an entry. A **reader** is anyone who relies on the record. The record is **shared** when more than one party writes to it or relies on it.

The difficulty in keeping a shared record is never the storage. It is agreement: making sure every reader sees the same history, that nobody can change an entry after others have relied on it, and that every entry obeys the rules (no one spends money they do not have, no title is sold twice).

### 2.2 Four ways to keep a shared record

There are four broad designs. They differ in who must be trusted, and for what.

1. **A registry with a clerk.** One party keeps the record and is trusted to keep it honestly: a land registry, a central securities depository, a bank's ledger. Honesty is enforced from outside, by audit, law, and the clerk's reputation. This is the oldest design and the cheapest per entry.
2. **A shared database among trusted parties.** Several parties write to one replicated database, and they trust each other or a common operator to follow the rules. Enforcement is by contract. The database may replicate across parties for availability, using a **crash-fault-tolerant** protocol such as Paxos [17], which survives machines that stop but not machines that lie.
3. **A signed append-only log with auditors.** One or a few parties keep the record, but every entry is chained by cryptographic hashes so that a later change to an earlier entry is detectable, and outside parties ("monitors" or "auditors", who download the log and compare what different readers have been shown) check that every reader is shown the same log. The keeper can still misbehave, but not without leaving evidence. Certificate Transparency [21] and the timestamping service of Haber and Stornetta [13] are the main examples.
4. **A replicated ledger with Byzantine consensus: a blockchain.** Many parties each hold a full copy, and they agree on each new entry by a protocol that tolerates some participants actively lying. Every participant checks every entry against the rules. If the set of participants is fixed and admitted by someone, the ledger is **permissioned**; if anyone can join, it is **permissionless**.

Some technical terms used below:

- A **hash function** maps any data to a short fingerprint so that finding two inputs with the same fingerprint is infeasible. Including the hash of the previous entry in each new one makes a **hash chain**: changing an old entry changes every later fingerprint.
- A **Merkle tree** [23] summarises many entries in one fingerprint, so that a single entry can be shown to be included without revealing the rest.
- **Byzantine fault tolerance (BFT)** is the property of reaching agreement when some participants send false or contradictory messages [18]. Classical BFT protocols such as PBFT [6] need a known set of participants and tolerate fewer than a third being faulty.
- **Nakamoto consensus** [24] replaces the known set with a costly lottery (proof of work), so that the right to add entries is proportional to resources spent, and anyone can enter.
- An **always-online trusted third party (TTP)** is a party everyone trusts to be available and honest at the moment it is needed.
- **Anchoring** means publishing the fingerprint of a private record in a public place (a newspaper, a public blockchain) so that any later change to the private record can be detected by comparing fingerprints.
- A **decentralised exchange (DEX)** is a program on a blockchain that lets anyone trade one token for another without an operator holding their funds.
- A **repurchase agreement (repo)** is a short-term loan in which one party sells a security and agrees to buy it back later at a slightly higher price. **CHESS** is the Australian Securities Exchange's system for clearing and settling share trades.

### 2.3 What each design trusts

| Design | Must be trusted to keep history intact | Must be trusted to admit writers fairly | Must be trusted to apply the rules | Cost per entry |
|---|---|---|---|---|
| Registry with clerk | the clerk | the clerk | the clerk | lowest |
| Shared database | the operator or all parties | the consortium | the operator or all parties | low |
| Signed log with auditors | nobody (changes are detectable) | the log keeper | the log keeper, checked after the fact | low |
| Permissioned blockchain | nobody, if fewer than a third collude | the consortium that admits validators | nobody, if fewer than a third collude | moderate |
| Permissionless blockchain | nobody, if no one controls most resources | nobody | nobody, if no one controls most resources | highest |

The table is a summary of the definitions above, not a finding. The investigation in §4 asks which columns a real use case needs.

## 3. State of the art

### 3.1 History: the parts existed before the whole

Every ingredient of a blockchain predates Bitcoin, a point Narayanan and Clark make in detail [26]. Double-entry bookkeeping, published by Pacioli in 1494, made a ledger checkable against itself [27]. Merkle trees date from Merkle's work of 1979, published in 1987 [23]. Lamport, Shostak and Pease posed the Byzantine generals problem in 1982 [18], and Castro and Liskov made Byzantine agreement practical in 1999 [6]. Haber and Stornetta built a timestamping service in 1991 that chained documents by hash so that no one, including the service, could backdate one [13]; with Bayer they added Merkle trees in 1993 [3], and the commercial version of their service has published its chain's latest fingerprint in the *New York Times* since 1995, which is arguably the longest-running hash chain in existence [38]. Proof of work as a cost on spam appeared in 1992 [9].

Nakamoto's contribution in 2008 was the combination [24]: a hash chain of blocks, Merkle-summarised transactions, and proof of work used not as a spam filter but as the way an open, unknown set of participants agrees on one history. That combination gave something none of its parts gave: agreement among writers that no one admitted.

### 3.2 Economics: what the ledger saves, and what it costs

Catalini and Gans frame blockchains as lowering two costs: the cost of verifying a transaction's attributes, and the cost of networking without an intermediary who can exercise market power [7]. Their argument predicts value where an intermediary's power is the main cost, not where verification is cheap already.

Abadi and Brunnermeier state a "blockchain trilemma": no ledger can be fully correct, fully decentralised and cost-efficient at once [1]. A centralised ledger is correct and cheap but concentrates power and rent. A decentralised one can be correct only by making it expensive to rewrite, and that expense is paid continuously. Budish makes the same cost precise for proof of work: the recurring payment to miners must be large relative to the value an attacker could gain, so security is a flow cost proportional to the value secured [5]. These results agree that decentralisation is paid for, every block, and that the payment is justified only if the power it removes from an intermediary is worth more.

### 3.3 Decision frameworks

Practitioners began publishing checklists early. Greenspan's 2015 list for MultiChain asked whether a project had a shared database, multiple writers, absence of trust, disintermediation, and interaction between transactions, and advised that a project missing any of them should consider alternatives [12]. Wüst and Gervais turned this into a flowchart [33]. In order, it asks: do you need to store state; are there multiple writers; can you use an always-online TTP; are all writers known; are all writers trusted; is public verifiability required. "No" to the first two, or "yes" to the TTP or to trusted writers, leads to "don't use a blockchain." Unknown writers lead to a permissionless blockchain; known but untrusted writers lead to a permissioned one, public or private according to the last question. NIST's overview of the same year includes a similar flowchart [34].

Koens and Poll then compared thirty such schemes [16]. They found contradictions among them, and found that most share a structural flaw: they end in "blockchain" or "no blockchain" without asking which alternative would do the job. Their improved scheme asks, at each step, which alternative to a blockchain would meet the need.

### 3.4 The record of deployments

Enterprise blockchain has a public record of cancellations. TradeLens, a shipping-document platform built by Maersk and IBM, closed in early 2023 because, in Maersk's words, "the need for full global industry collaboration has not been achieved" [22]. The bank trade-finance network we.trade announced in May 2022 that it would discontinue [30]. Marco Polo, a trade-finance network built on R3's Corda, was declared insolvent in February 2023 [31]. The ASX cancelled its CHESS replacement in November 2022 after an independent review, citing technology, governance and delivery problems [25]. The Diem Association, formed by Meta to issue a global stablecoin, wound down and sold its assets to Silvergate Bank in January 2022 after regulators opposed it [8].

The record also has persistent users. Broadridge's Distributed Ledger Repo platform, a permissioned ledger for repurchase agreements, processed $7.3 trillion in January 2026, an average of about $365 billion per trading day [4]. Bitcoin has produced blocks continuously since January 2009 [24]. Stablecoins held about $282 billion at the end of November 2026, 86 per cent of it in two dollar tokens, USDT and USDC [28].

### 3.5 Critics

Schneier argues that a blockchain does not remove trust but moves it from institutions to code, miners, wallet software and exchanges, and that the move is usually a downgrade, because the new trusted parties are less accountable [29]. Rosenthal argues that permissionless systems tend to centralise in practice because of economies of scale in mining, so the decentralisation the cost buys is partly notional [20]. Both arguments are taken up in §7.

### 3.6 The gap this paper fills

The frameworks tell a reader which ledger fits a set of answers. They do not explain the deployment record: why projects whose flowchart answers pointed to a permissioned blockchain still failed, and why one that by the same flowchart needed none (Broadridge's, with a single operator) succeeded. The rest of this paper takes that as its question.

## 4. Investigation

### 4.1 Three guarantees, and one that is not offered

A blockchain offers three guarantees. Stated so that each can be checked separately:

- **G1. Integrity of history.** Once an entry has been accepted and others have relied on it, no single party, including the one who kept the record, can remove or change it without the change being detected. (A blockchain goes further: honest participants also refuse the change, so it does not take effect. For most uses detection is enough, because readers who detect a change stop relying on the keeper.)
- **G2. Open admission.** No party decides who may read, write or validate. A newcomer can join on the same terms as everyone else without anyone's permission.
- **G3. Self-enforced rules.** Every participant checks every entry against the rules and refuses invalid ones, so no party can override the rules for itself or for others.

And one guarantee that a blockchain does **not** offer:

- **G0. Truth of inputs.** Whether an entry corresponds to a fact in the world (that the container held what the bill of lading says, that the land belongs to the person registered) is outside the ledger. The ledger records claims and enforces rules on them. It does not check them against the world.

*Status: G0 to G3 are definitions, chosen so that the cases below can be scored. The observation that a blockchain does not supply G0 is established; it is usually called the oracle problem (see paper 13 of this series).*

The first anthology reached the same boundary from the other side. After building several mechanisms meant to stake something real, it found that each one met what it called "the attestation wall": the substrate was real, but something outside the mechanism had to say so, and "that something was a meter, an inspector, a certificate, a form" [35]. A later paper put it in one line: anchors "make the fiction unforgeable and well-attributed. They do not make it true" [36]. That is G0 in other words.

### 4.2 The cheapest tool for each guarantee

For each guarantee, ask what the cheapest of the four designs in §2.2 is that delivers it.

**G1, integrity of history.** A signed append-only log with auditors delivers it, in the tamper-evident form defined above. The keeper of such a log can refuse to add an entry, but it cannot rewrite an entry once auditors have seen the log, because every reader can check a short proof that the new log extends the old one [21]. If the keeper shows different logs to different readers, auditors who compare notes detect it. Haber and Stornetta achieved the same thing by publishing the chain's fingerprint in a newspaper [13]. So G1 needs neither consensus nor many replicas. It needs a hash chain and a few independent watchers. *Status: established [13, 21].*

**G3, self-enforced rules.** A permissioned blockchain delivers it among its admitted members, and so does a shared database where every member replicates and validates. But where a party exists that all members already trust to apply the rules (a central securities depository, a regulated operator), a registry delivers the same outcome at lower cost, and the remaining risk, that the operator breaks the rules, is covered by audit and law. G3 is distinctive only where no such operator is acceptable to the members. *Status: derived from the definitions and §2.3.*

**G2, open admission.** None of the alternatives delivers it. A registry, a shared database, a signed log and a permissioned blockchain all have someone who admits writers or validators. In a permissionless blockchain nobody does, because admission is bought with a resource (work or stake) rather than granted. Open admission without a gatekeeper is what Nakamoto's combination added (§3.1), and it is also what makes the design expensive, because a costly resource is the only thing that stops one party from admitting itself a million times (paper 4 of this series takes up that problem). *Status: derived; the claim that no cheaper design delivers G2 is argued here and checked against the cases below.*

The conclusion is that **the one guarantee only a blockchain provides is G2, together with G3 among participants who were admitted by nobody.** G1 alone is a log. G3 among known parties is a database or a consortium. G2 is the reason to pay.

One way to see why: G2 is a guarantee to people who are not yet present. A registry's clerk, a consortium's members and a log's keeper all decide, now, who may join later. A permissionless ledger removes that decision. The people it protects are precisely those who would otherwise be excluded or overruled by whoever holds it.

### 4.3 The ten cases

The cases were chosen to cover success and failure, open and permissioned designs, and money and non-money uses, from systems with a public record. For each, the table gives:

- the Wüst–Gervais (W–G) verdict, from the flowchart in §3.3, answered as the system's own design documents describe the use case;
- which of G1 to G3 the system actually relied on (G0 is marked when the system's value depended on inputs being true);
- whether a cheaper design would have delivered the same guarantees;
- the outcome, and what decided it.

The coding rules are in Appendix A.

| # | System | W–G verdict | Guarantees relied on | Cheaper design would do? | Outcome (as of Dec 2026) | What decided the outcome |
|---|---|---|---|---|---|---|
| 1 | Bitcoin (payments, 2009–) | permissionless | G1, G2, G3 | no | persists | open admission: anyone can hold and send without an account |
| 2 | A decentralised exchange (e.g. Uniswap, 2018–) | permissionless | G2, G3 | no | persists | anyone can list or trade a token without approval |
| 3 | Stablecoins (chiefly USDT and USDC) | permissionless for transfers; TTP for issuance | G2 for transfers; issuer as TTP for redemption and freezing | partly | ~$282bn supply [28] | open transfer to anyone, with dollars held by a trusted issuer |
| 4 | Certificate Transparency (2013–) | permissioned (known, untrusted writers) | G1 | yes: a signed log, which is what it is | running since 2013; required by Chrome since 2018 [11, 21] | browser enforcement, not consensus |
| 5 | Georgia land registry anchoring | don't use (TTP: the registry) | G1 (hashes anchored to Bitcoin) | yes: a signed log or newspaper publication | persists as a back-end receipt [32] | the registry's own authority; G0 stays with the registry |
| 6 | TradeLens (2018–2023) | permissioned | G1, G3 among members | yes: a shared database | closed | "full global industry collaboration has not been achieved" [22]; read here as competitors declining a rival's platform (judgement) |
| 7 | ASX CHESS replacement (2017–2022) | don't use (TTP: ASX itself) | G3 among market participants | yes: the existing registry | cancelled; A$245–255m write-off [25] | delivery and governance; ASX was already the trusted operator |
| 8 | we.trade and Marco Polo (2017–2023) | permissioned | G1, G3 among banks | yes: a shared database | closed (2022), insolvent (2023) [30, 31] | too few banks and clients to sustain the network |
| 9 | Broadridge Distributed Ledger Repo (2021–) | don't use (TTP: Broadridge) | G1 and G3 under one operator | yes, in principle | ~$7.3tn per month [4] | a single trusted operator and an existing client base (judgement) |
| 10 | Diem (2019–2022) | permissioned | G3 among association members | yes | wound down [8] | regulators would not admit a private global currency |

### 4.4 What the table shows

**F1. Where a blockchain was necessary, the reason was always G2.** Systems 1 and 2 have no cheaper alternative, and in both the guarantee doing the work is open admission: a person can hold and send bitcoin, or list and trade a token, without anyone's permission. System 3 is a hybrid, discussed under F4. No case relied on G1 or G3 alone and needed a blockchain to get it. *Status: measured, on this sample, by the coding in Appendix A.*

**F2. The Wüst–Gervais flowchart over-approves, and is silent about the outcome.** It points to a permissioned blockchain in four cases (4, 6, 8, 10), and in all four a cheaper design would have delivered the same guarantees. Certificate Transparency (4) is the proof: it took the cheaper design and succeeded. The other three failed. Of the systems the flowchart would have rejected, one (9) succeeded and one (7) was cancelled. In none of these did the ledger technology decide the outcome. TradeLens closed because "full global industry collaboration has not been achieved" [22]; the most likely reading, and it is this paper's reading rather than Maersk's statement, is that competing carriers would not commit to a platform owned by one of them. The trade-finance networks failed for lack of members [30, 31]. Diem failed because regulators would not accept it [8]. Broadridge, in this paper's judgement, succeeded because it already had the clients and was already trusted to run their processing. *Status: measured on the sample; the causal reading is a judgement supported by the sources cited.*

That a flowchart says "a permissioned blockchain fits" does not mean "a permissioned blockchain will be adopted." Adoption of a shared record among competitors is a coordination problem, and a permissioned ledger does not solve it, because someone still has to decide who is admitted and who runs the platform. That is exactly the power G2 removes, and exactly the guarantee a permissioned ledger does not give.

**F3. Anchoring buys G1 cheaply, and leaves G0 where it was.** Georgia's registry writes a fingerprint of each land transaction to Bitcoin [32]. That makes later tampering with the registry's records detectable, which is G1, at almost no cost, by borrowing Bitcoin as a public newspaper in the way Haber and Stornetta borrowed the *New York Times* [13]. But whether a registered title is the true owner's is decided, as before, by the registry. A corrupt or mistaken entry is recorded as faithfully as a correct one. Anchoring is a sound and cheap use of a public chain, and it should be described as a tamper-evident receipt, not as a blockchain land registry. *Status: derived from [32] and the definitions.*

**F4. A stablecoin is a permissionless ledger carrying permissioned money.** Anyone can receive and send USDT or USDC on a public chain without an account, and that open transfer (G2) is plausibly the main reason for their growth. But the dollars behind them sit with an issuer who is trusted to redeem them, and the token contracts of both large issuers include functions that let the issuer freeze an address [14, 15]. US law now expects such capability: the GENIUS Act of July 2025 lets foreign issuers' coins be offered in the United States only if the issuer "has the technological capability to comply and complies with the terms of any lawful order" [10]. So in a stablecoin, G2 holds for moving the token and does not hold for keeping it. The holder is admitted by nobody and can be excluded by one party. *Status: established for the facts [10, 14, 15, 28]; the reading is derived.*

**F5. Certificate Transparency shows that G1 among untrusted writers needs no blockchain.** Certificate authorities do not trust each other, and the public cannot trust any of them, which is a textbook case for a permissioned blockchain under the flowchart. The design chosen instead was a set of independent append-only logs, each kept by one operator, with monitors checking consistency and browsers refusing certificates that are not logged [11, 21]. It has run since 2013, and at internet scale since Chrome required it in 2018, with no consensus protocol at all. This is the strongest single piece of evidence for Koens and Poll's complaint that decision schemes ignore the alternatives [16]. *Status: established.*

### 4.5 One question instead of a flowchart

The findings suggest a shorter test than the flowcharts. Ask:

> **Who would be excluded or overruled if this record were kept by a registry, a shared database, or a signed log?**

- **If nobody**, use one of those. The blockchain will cost more and add a guarantee nobody needs.
- **If someone, and they can be admitted by a party everyone accepts**, the problem is governance, not technology. A permissioned ledger may be a convenient database for it, but it will not solve the governance problem. TradeLens is the warning.
- **If someone, and no party exists that everyone will accept as gatekeeper**, then G2 is needed and a permissionless design is justified, at its cost.
- **Separately, ask whether the value depends on inputs being true.** If it does, name who attests to them. The blockchain will not.

*Status: this test is proposed here. It is consistent with all ten cases by construction, since it was drawn from them. Section 8 says how it could be refuted.*

The test agrees with Catalini and Gans [7] that the gain from a blockchain lies in removing an intermediary's power, not in verification. It agrees with Abadi and Brunnermeier [1] that the gain must pay for a continuing cost. It adds a way to find the intermediary: look for whoever would be in a position to exclude or overrule.

## 5. The four lenses

### 5.1 Technical

The technical case for a blockchain is narrow and sound. Integrity of history (G1) is achieved more cheaply by a hash-chained log with outside auditors, a technique thirty-five years old [13]. Rule enforcement among known parties (G3) is achieved by replicated databases with fewer moving parts. Only open admission (G2) requires the machinery that makes blockchains expensive: a resource-based lottery or stake to stop a party admitting itself many times, and full replication so that every participant can check the rules. Engineers proposing a blockchain should be able to say which participant is protected by G2. If they cannot, the design is over-built.

### 5.2 Economic

The cost of a blockchain is a continuous payment to whoever secures it, in energy, in capital locked as stake, or in the operation of many replicas [1, 5]. That payment is justified when it is smaller than the rent an intermediary would otherwise extract, or than the value of access for those an intermediary would exclude [7]. Permissioned projects among firms that already had trusted intermediaries paid the cost of building new infrastructure without removing an intermediary. In TradeLens the platform's owner was itself a competitor, so on this paper's reading a new intermediary was added rather than one removed. The economic lens predicts the enterprise record without reference to the technology.

### 5.3 Institutional

Every system in the sample sits inside institutions that decided its fate more than its code did. Diem met monetary sovereignty. The ASX project met its own governance. Stablecoin issuers meet courts and sanctions law through their freeze functions [14, 15], and US law now conditions some issuers' access to the US market on being able to comply with lawful orders [10]. Even Certificate Transparency works because one browser vendor, by policy, refuses unlogged certificates [11]: the guarantee is enforced by an institution with market power, chosen and accepted by the ecosystem. Institutions are not an external constraint on these systems. They are part of the design. Lessig's observation that code regulates alongside law, norms and markets [19] applies in both directions: the code constrains the institutions, and the institutions constrain the code.

### 5.4 Human and ecological

The people G2 protects are those who would otherwise be shut out: people without bank accounts, people in countries with capital controls or high inflation, developers who want to build without asking a platform's permission. The same openness admits fraud and theft, and a permissionless system has no clerk to reverse a mistaken or stolen payment. Who is served and who is harmed is an empirical question that paper 29 of this series takes up with data. The ecological cost depends on the mechanism: proof of work turns electricity into security directly, proof of stake turns locked capital into it, and the difference is large (paper 25). A use case that does not need G2 incurs this cost for nothing.

## 6. Synthesis

A blockchain is a tool for one job: letting people agree on a record and its rules when nobody is in a position to decide who may take part. That job is real. It explains why open systems such as Bitcoin, decentralised exchanges and stablecoin transfers persist, and why their cost is tolerated.

Most of what blockchains were proposed for in the late 2010s was a different job: keeping a tamper-evident record among firms, or replacing an existing trusted operator's database. For the first, a signed log is cheaper and proven. For the second, the existing operator is cheaper. Where such projects failed, they failed for reasons the ledger could not touch: competitors would not join, regulators would not approve, the operator could not deliver. Where they succeeded, the ledger was a database run by a trusted operator.

The test to apply is the one in §4.5: who would be excluded or overruled without it? And alongside it: who attests to the inputs? Confidence in the main finding, that G2 is the only guarantee a blockchain uniquely provides, is high, because it follows from the definitions and is consistent with every case examined. Confidence in the causal reading of each failure is moderate: each relies on the operators' own statements and on press accounts, and a project can fail for many reasons at once.

## 7. The strongest case against

**The argument.** A blockchain's value is not any single guarantee but *credible neutrality*: infrastructure that no participant owns, so that competitors can share it without handing power to a rival [2]. On this view TradeLens failed because it was owned by Maersk, not because it used a ledger, and a neutral permissionless chain would have succeeded where a permissioned one did not. Moreover, the internet itself showed that open networks beat closed ones over decades, even when closed ones were cheaper at first. The enterprise failures of 2017 to 2023 were early, and they used the wrong kind of ledger. Tokenised repo processing trillions a month shows that institutions are now adopting the technology, and they will move to open chains when the regulation allows.

**The answer.** Much of this is conceded, and it is consistent with the paper's finding. Credible neutrality is G2 in other words: it is valuable exactly when no party is accepted as gatekeeper. The argument strengthens the conclusion that permissioned ledgers among competitors solve the wrong problem. What it does not show is that neutrality is needed wherever records are shared. Certificate Transparency achieved a neutral record without a blockchain, by spreading log operation among several parties and letting browsers enforce it. And the Broadridge case does not show demand for blockchains as such: one trusted operator running a ledger for its own clients is a registry, whatever software it runs. If institutions do move tokenised assets to open chains, the test in §4.5 predicts why: to reach counterparties that no single operator would admit. That would be a confirmation, not a refutation.

**What is conceded.** Two points. First, the sample is ten systems, chosen from those with a public record, and a different sample could show a case where G1 or G3 alone justified a blockchain. Second, the costs of open admission have fallen as proof of stake replaced proof of work, most prominently when Ethereum switched in September 2022 [37], so the threshold at which G2 is worth paying for is lower than it was. The test is unchanged; the answer to it is "yes" more often than it was in 2018.

## 8. What would change the conclusion

- **A case where G1 or G3 alone required a blockchain**: a shared record among known parties that could not be kept by a signed log or a replicated database at comparable cost. That would refute the claim in §4.2 that only G2 is unique.
- **A permissioned consortium among competitors that succeeded because of the ledger**, where members say the ledger, rather than an operator they already trusted, was the reason they joined. That would refute F2.
- **A permissionless system that persisted without relying on G2**, for example one where every user is identified and admitted by one party. That would refute F1. Stablecoins are the nearest candidate, and §4.4 F4 argues they rely on G2 for transfers.
- **Evidence that anchoring changed outcomes in Georgia**, for instance fewer contested titles after 2016 than before, attributable to the anchor rather than to other reforms. That would show G1 doing more work than F3 allows. No such evaluation was found [32].

## 9. What is declined

- **That blockchains are useless outside money.** The test in §4.5 names when they are useful, which includes any use where a gatekeeper is unacceptable: open software registries, public goods funding, decentralised social identity.
- **That the failed projects failed only because of the ledger.** The paper argues the reverse: the ledger rarely decided the outcome.
- **That the ten cases are a representative sample.** They are a range, chosen for a public record.
- **That the coding in Appendix A is free of judgement.** The rules are stated so a reader can disagree case by case.
- **Any figure beyond those cited.** The paper makes no estimate of global spending on enterprise blockchain.

---

## Related papers in this series

Paper 2 (*Agreement and Its Price*) compares the consensus families named in §2. Paper 3 (*Who Pays for Security*) takes up the continuing cost of G2. Paper 4 (*One Person, One Key?*) takes up why open admission needs a costly resource. Paper 6 (*Stablecoins After the Rules*) develops F4. Paper 13 (*The Problem of Outside Truth*) develops G0. Paper 30 (*The Ledger Before the Blockchain*) extends §3.1.

## Appendix A. Coding rules

Each case was coded from its operators' own descriptions and the sources cited.

- **W–G verdict.** The Wüst–Gervais flowchart [33] answered for the use case as its operators described it. "TTP" means an existing party that all users already relied on to be online and honest (the registry in case 5, ASX in case 7, Broadridge in case 9).
- **Guarantees relied on.** A guarantee is marked if the operators' account of the system's value would fail without it. G2 is marked only if a user can take part without anyone's admission.
- **Cheaper design would do?** "Yes" if one of the designs 1 to 3 in §2.2 delivers every guarantee marked, under the system's own trust assumptions. "Partly" if it delivers some.
- **What decided the outcome.** Taken from the operators' or regulators' stated reasons where they exist [8, 22, 25, 30, 31], and otherwise marked as a judgement in §4.4.

## Claim status summary

| Claim | Status |
|---|---|
| G1 can be delivered by a signed log with auditors | established [13, 21] |
| G2 is the only guarantee no cheaper design delivers | derived (§4.2) |
| In all ten cases, blockchain necessity coincides with reliance on G2 (F1) | measured on the sample |
| The ledger did not decide the outcome of the permissioned projects (F2) | judgement, supported by [8, 22, 25, 30, 31] |
| Anchoring gives G1 and leaves G0 with the registry (F3) | derived |
| Stablecoins give G2 for transfer, not for holding (F4) | derived from established facts [10, 14, 15] |
| The test in §4.5 | proposed; consistent with the sample by construction |

## References

[1] Abadi, J. and Brunnermeier, M. (2018). *Blockchain Economics.* NBER Working Paper 25407. https://www.nber.org/papers/w25407

[2] Buterin, V. (2020). *Credible Neutrality as a Guiding Principle.* Nakamoto, 3 January 2020. https://nakamoto.com/credible-neutrality/

[3] Bayer, D., Haber, S. and Stornetta, W. S. (1993). Improving the efficiency and reliability of digital time-stamping. In *Sequences II* (Capocelli, De Santis and Vaccaro, eds.), Springer, 329–334. https://doi.org/10.1007/978-1-4613-9323-8_24 (preprint, March 1992: https://www.math.columbia.edu/~bayer/papers/Timestamp_BHS93.pdf)

[4] A-Team Insight (2026). Broadridge's Distributed Ledger Repo platform records $7.3 trillion in monthly volume (January 2026). https://a-teaminsight.com/briefs/broadridges-distributed-ledger-repo-platform-records-7-3-trillion-in-monthly-volume/

[5] Budish, E. (2018). *The Economic Limits of Bitcoin and the Blockchain.* NBER Working Paper 24717. https://www.nber.org/papers/w24717

[6] Castro, M. and Liskov, B. (1999). Practical Byzantine fault tolerance. *Proceedings of OSDI '99*, 173–186.

[7] Catalini, C. and Gans, J. S. (2016). *Some Simple Economics of the Blockchain.* NBER Working Paper 22952; published in *Communications of the ACM* 63(7), 2020.

[8] Diem Association (2022). Statement by Diem CEO Stuart Levey on the sale of the Diem Group's assets to Silvergate, 31 January 2022. https://www.diem.com/en-us/updates/stuart-levey-statement-diem-asset-sale/ ; and CoinDesk, "Diem confirms shutdown as Silvergate acquires the project's assets," 31 January 2022. https://www.coindesk.com/business/2022/01/31/silvergate-bank-confirms-diem-tech-acquisition/

[9] Dwork, C. and Naor, M. (1992). Pricing via processing or combatting junk mail. *CRYPTO '92*, LNCS 740, 139–147.

[10] Guiding and Establishing National Innovation for U.S. Stablecoins (GENIUS) Act, Public Law 119-27 (18 July 2025); 12 U.S.C. §5907(a)(1). https://www.law.cornell.edu/uscode/text/12/5907

[11] Chromium CT Policy (2018). Certificate Transparency enforcement in Google Chrome: certificates issued after 30 April 2018. https://groups.google.com/a/chromium.org/g/ct-policy/c/wHILiYf31DE

[12] Greenspan, G. (2015). *Avoiding the Pointless Blockchain Project.* MultiChain blog, November 2015. https://www.multichain.com/blog/2015/11/avoiding-pointless-blockchain-project/

[13] Haber, S. and Stornetta, W. S. (1991). How to time-stamp a digital document. *Journal of Cryptology* 3(2), 99–111. https://doi.org/10.1007/BF00196791

[14] Circle. *FiatToken* contract source (USDC), including the `blacklist` function. https://github.com/circlefin/stablecoin-evm

[15] Tether. *TetherToken* contract source (USDT on Ethereum), including the `addBlackList` and `destroyBlackFunds` functions. Etherscan, contract 0xdAC17F958D2ee523a2206206994597C13D831ec7.

[16] Koens, T. and Poll, E. (2018). What blockchain alternative do you need? In *Data Privacy Management, Cryptocurrencies and Blockchain Technology* (DPM/CBT 2018), LNCS 11025, Springer. https://doi.org/10.1007/978-3-030-00305-0_9

[17] Lamport, L. (1998). The part-time parliament. *ACM Transactions on Computer Systems* 16(2), 133–169.

[18] Lamport, L., Shostak, R. and Pease, M. (1982). The Byzantine generals problem. *ACM Transactions on Programming Languages and Systems* 4(3), 382–401.

[19] Lessig, L. (1999). *Code and Other Laws of Cyberspace.* Basic Books.

[20] Rosenthal, D. S. H. (2014). Economies of scale in peer-to-peer networks. *DSHR's Blog*, 7 October 2014. https://blog.dshr.org/2014/10/economies-of-scale-in-peer-to-peer.html

[21] Laurie, B., Langley, A. and Kasper, E. (2013). *Certificate Transparency.* RFC 6962, IETF. https://www.rfc-editor.org/rfc/rfc6962 ; obsoleted by RFC 9162 (2021).

[22] Maersk (2022). *Maersk and IBM to discontinue TradeLens*, 29 November 2022. https://www.maersk.com/news/articles/2022/11/29/maersk-and-ibm-to-discontinue-tradelens

[23] Merkle, R. C. (1987). A digital signature based on a conventional encryption function. *CRYPTO '87*, LNCS 293, 369–378.

[24] Nakamoto, S. (2008). *Bitcoin: A Peer-to-Peer Electronic Cash System.* https://bitcoin.org/bitcoin.pdf

[25] The Block (2022). ASX cancels years-long blockchain settlement and clearing system project, 16 November 2022. https://www.theblock.co/news/business/2022-11-16-asx-cancels-years-long-blockchain-settlement-and-clearing-system-project-187809 ; ASIC, *ASX CHESS Replacement Application Delivery Review* (2023). https://download.asic.gov.au/media/ku2aa1kz/23-035-asx-chess-replacement-application-delivery-review-2022.pdf

[26] Narayanan, A. and Clark, J. (2017). Bitcoin's academic pedigree. *Communications of the ACM* 60(12), 36–45. https://cacm.acm.org/magazines/2017/12/223058-bitcoins-academic-pedigree/fulltext

[27] Pacioli, L. (1494). *Summa de arithmetica, geometria, proportioni et proportionalità.* Venice.

[28] Stablecoin Insider (2026). Stablecoin supply snapshot: $282.17B in the week to 30 November 2026 (DefiLlama data). https://stablecoininsider.org/stablecoin-supply-snapshot-2026-11-30/

[29] Schneier, B. (2019). There's no good reason to trust blockchain technology. *Wired*, 6 February 2019.

[30] S&P Global Market Intelligence (2022). Trade finance industry remains hopeful on blockchain despite failed projects, October 2022 (we.trade's May 2022 announcement). https://www.spglobal.com/market-intelligence/en/news-insights/articles/2022/10/trade-finance-industry-remains-hopeful-on-blockchain-despite-failed-projects-72557910

[31] Trade Finance Global (2023). Marco Polo network runs insolvent, February 2023. https://www.tradefinanceglobal.com/posts/marco-polo-network-runs-insolvent/

[32] New America (2020). Project Capsule: Georgia land titling system. https://www.newamerica.org/insights/project-capsule-georgia-land-titling-system/

[33] Wüst, K. and Gervais, A. (2018). Do you need a blockchain? *2018 Crypto Valley Conference on Blockchain Technology (CVCBT)*. https://doi.org/10.1109/CVCBT.2018.00011 ; IACR ePrint 2017/375. https://eprint.iacr.org/2017/375

[34] Yaga, D., Mell, P., Roby, N. and Scarfone, K. (2018). *Blockchain Technology Overview.* NISTIR 8202. https://doi.org/10.6028/NIST.IR.8202

[35] *What Cannot Be Helped* (2026). Derivation of Value anthology, Volume V, v0.2, 6 August 2026. First anthology, `anthology-2/dov-papers/what-cannot-be-helped.md`.

[36] *A Consistent Fiction* (2026). Derivation of Value anthology. First anthology, `anthology-2/dov-papers/a-consistent-fiction.md`.

[37] Ethereum Foundation. *The Merge* (completed 15 September 2022). https://ethereum.org/en/roadmap/merge/

[38] Oberhaus, D. (2018). The world's oldest blockchain has been hiding in the New York Times since 1995. *Vice*, 27 August 2018. https://www.vice.com/en/article/what-was-the-first-blockchain/

---

*What a Blockchain Is For, v0.2 draft, 8 December 2026. v0.2 applies the cold read and reference audit: F2's count corrected, G1 stated as tamper-evidence, the stablecoin figure relabelled as all stablecoins, Merkle's date, the New York Times source, and the TradeLens and Broadridge readings marked as judgements. Corrections will be made in place and logged in the series errata.*
