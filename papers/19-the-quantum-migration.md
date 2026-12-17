---
title: "The Quantum Migration"
subtitle: "What a quantum computer would break in today's blockchains, what moving away costs in bytes and in years, and who decides about the coins that cannot move"
series: "The Second Anthology"
part: "IV. Scale, security and durability"
number: 19
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (exposure and block-space accounting), with a literature synthesis"
---

# The Quantum Migration

*What a quantum computer would break in today's blockchains, what moving away costs in bytes and in years, and who decides about the coins that cannot move*

The Second Anthology · Paper 19 · v0.2 draft · 8 December 2026

---

## Abstract

Bitcoin, Ethereum and nearly every other public blockchain authorise spending with elliptic-curve signatures. Shor's algorithm, run on a large enough fault-tolerant quantum computer, recovers a private key from its public key. Estimates of how large that computer must be fell sharply in 2025 and 2026: Google researchers now estimate that the 256-bit elliptic-curve discrete logarithm needs fewer than 1,450 logical qubits and could be solved in minutes on fewer than half a million physical qubits, and an IonQ team estimates about 26 days per key on about 20,000 trapped-ion qubits. No such machine exists, and the largest roadmaps (IBM's, for 2029) promise 200 logical qubits. But a migration takes years, and this paper measures how many. It separates three exposures that are often merged: coins whose public keys are already on the chain (an estimated 1.6 to 1.7 million bitcoin in the oldest output type and about 5 million more through address reuse), coins whose keys are revealed only when spent, and the consensus signatures of proof-of-stake validators. It then counts the cost in bytes. Moving every one of Bitcoin's 164 million unspent outputs once into a new output type takes about 80 to 230 days of completely full blocks, and roughly one to two and a half years at a quarter of block space. After migration, a spend signed with a standardised post-quantum scheme takes 8 to 35 times the block space of a spend today, so the chain's capacity for such spends falls to between 3 and 13 per cent of its present level per input unless signatures are aggregated or the rules change. BIP-360, an output type without a key-path spend, was merged as a draft into Bitcoin's proposal repository in February 2026, and there is a contested proposal to freeze coins that are not moved (BIP-361); the Ethereum Foundation's internal target for a hash-based migration is December 2029. The coins whose owners are absent force a decision that a protocol cannot decline, since doing nothing is also a decision: freeze them, rate-limit them, or let the first quantum attacker take them. Mosca's inequality, applied to the measured migration time, says that the decision is already late if a cryptographically relevant quantum computer arrives within about seven years (surveyed experts put one within ten years at 28 to 49 per cent).

## Plain-language summary

When you spend bitcoin or ether, you prove you own it with a digital signature. Those signatures rest on a mathematical problem that ordinary computers cannot solve in any practical time but a large quantum computer could. Nobody has built such a computer yet, but estimates of how big it would need to be have shrunk several-fold in the last two years. This paper asks what would be at risk, how long it would take to move to new, quantum-safe signatures, and what to do about coins whose owners will never move them. About a twelfth of all bitcoin sits in old addresses that already show the information a quantum attacker would need, and a quarter more sits in addresses that have been reused. Moving every coin on Bitcoin to new addresses would fill every block for months. The new signatures are much bigger than today's, so after the move the network could process far fewer payments per block. And someone has to decide what happens to coins whose owners are gone, including the coins believed to belong to Bitcoin's creator: freeze them, let them leak out slowly, or let whoever builds the first quantum computer take them. Because the move takes years, the decision has to be made long before the threat is certain.

## 1. The question

What would a cryptographically relevant quantum computer break in today's public blockchains, what does moving away from that risk cost, and who decides about the coins that cannot be moved?

Paper 3 of this series examined who pays for a blockchain's security. That paper took the cryptography as given. This one does not. Every guarantee a blockchain offers about ownership rests on the assumption that a signature cannot be forged without the private key. If that assumption fails, the ledger still records who holds what, but can no longer tell owners from thieves. The question is when that might happen, what it would take to prepare, and what the preparation reveals about how a decentralised system makes decisions it cannot avoid.

The paper proceeds as follows. Section 2 explains what quantum algorithms do to the cryptography used on blockchains. Section 3 surveys the state of the art in quantum resource estimates, hardware, standards, and blockchain proposals. Section 4 is the investigation: a separation of three exposures, an accounting of migration in bytes and days, and an analysis of the decision about unmoved coins. Sections 5 to 9 give the four lenses, the synthesis, the strongest case against, what would change the conclusion, and what is declined.

## 2. Background

### 2.1 Two algorithms

Shor's algorithm, published in 1994, finds the period of a function on a quantum computer exponentially faster than any known classical method, and so solves both integer factoring and the discrete logarithm problem in polynomial time [28]. Every signature scheme in wide use on blockchains rests on one of those problems: ECDSA and Schnorr signatures on the secp256k1 curve (Bitcoin, Ethereum's accounts), EdDSA on Curve25519 (Solana and others), and BLS signatures on pairing-friendly curves (Ethereum's validators). A large enough quantum computer running Shor's algorithm would recover a private key from its public key.

Grover's algorithm gives a quadratic speedup for unstructured search [14]. Against hash functions it halves the effective security in bits: a 256-bit preimage search takes about 2¹²⁸ quantum steps. That is still out of reach, and the speedup is hard to realise in practice, because Grover's steps are sequential and quantum gates are slow. Aggarwal and colleagues concluded in 2018 that Bitcoin's proof of work is "relatively resistant to substantial speedup by quantum computers in the next 10 years", while its signatures "could be completely broken by a quantum computer as early as 2027, by the most optimistic estimates" [1]. The second date now looks unlikely to be met, but the asymmetry stands. The quantum threat to blockchains is a threat to signatures, not to hashing or mining.

### 2.2 When a public key is visible

A Shor attack needs the public key. Whether the chain reveals it depends on how coins are locked.

- **Pay-to-public-key (P2PK)**, used in Bitcoin's earliest years, puts the public key itself in the output. It is visible from the moment the coins are received.
- **Hashed outputs** (P2PKH, P2WPKH and Ethereum addresses) show only a hash of the public key. The key appears when the owner first spends. After that, any coins remaining at, or later sent to, the same address are exposed.
- **Taproot (P2TR)** outputs, introduced in Bitcoin in 2021, put a tweaked public key directly in the output, so the key is visible from receipt, as with P2PK.

This gives two kinds of exposure. **Long exposure**: the key has been visible for a long time, and an attacker can work on it at leisure. **Short exposure**: the key appears only in a transaction waiting to be confirmed, and the attacker must recover it and broadcast a competing spend before the original is confirmed, on Bitcoin roughly ten minutes.

### 2.3 Terms used below

- **Logical qubit.** An error-corrected qubit, built from many physical qubits. Algorithms are stated in logical qubits; hardware is built from physical ones.
- **Cryptographically relevant quantum computer (CRQC).** A quantum computer able to break a widely used public-key scheme, such as 2048-bit RSA or 256-bit elliptic curves, in a practically useful time.
- **Post-quantum (PQ) signature.** A signature scheme believed secure against quantum computers. The NIST standards are ML-DSA (lattice-based), SLH-DSA (hash-based) and, in preparation, FN-DSA (lattice-based, from Falcon).
- **Unspent transaction output (UTXO).** A Bitcoin coin: an output not yet spent.
- **Virtual byte (vB).** Bitcoin's unit of block space. A block holds 4 million weight units, or 1 million virtual bytes; witness data (signatures) counts at a quarter of other data.
- **Migration.** Moving coins from outputs locked by vulnerable keys to outputs that a quantum computer cannot unlock.

## 3. State of the art

### 3.1 How large a computer?

Estimates of the quantum resources needed fell steeply between 2019 and 2026. For factoring 2048-bit RSA, Gidney and Ekerå estimated in 2019 that 20 million noisy qubits could finish in about eight hours [12]; Gidney's 2025 revision needs fewer than a million noisy qubits and less than a week, under the same assumptions of a 0.1 per cent gate error rate and a one-microsecond cycle [11].

For the 256-bit elliptic-curve problem that protects blockchains, two 2026 estimates matter. Babbush, Zalcman, Gidney and co-authors, including Justin Drake of the Ethereum Foundation and Dan Boneh, give circuits using fewer than 1,200 logical qubits and 90 million Toffoli gates, or fewer than 1,450 logical qubits and 70 million, and estimate that on superconducting hardware with 0.1 per cent error rates they "can execute in minutes using fewer than half a million physical qubits" [2]. They note that such fast-clock machines could enable "on-spend attacks on public mempool transactions", meaning short-exposure attacks, while slow-clock architectures (trapped ions, neutral atoms) could not. An IonQ team estimated, specifically for secp256k1, about 1,450 logical qubits, about 19,400 physical trapped-ion qubits and about 26 days per key, with 63 per cent success [15]. The two estimates agree on the logical size of the problem and disagree on hardware: a faster machine needs many more physical qubits, a slower one far fewer.

### 3.2 How large are today's computers?

No machine is close. IBM's roadmap aims for a fault-tolerant system, Starling, in 2029 that will run "100 million quantum operations using 200 logical qubits", followed by Blue Jay with 2,000 logical qubits, undated [16]. Against an attack needing about 1,450 logical qubits and tens of millions of Toffoli gates, Starling would be a seventh of the size. CoinShares, arguing that the threat is overstated, put the requirement for breaking a key within a day at about 13 million physical qubits, "roughly 100,000 times the capacity of the largest machine in existence" [7]; that figure predates the 2026 estimates.

Expert opinion is wide. The Global Risk Institute's 2025 survey of quantum researchers put the chance of a CRQC within ten years at 28 to 49 per cent ("quite possible") and within fifteen at 51 to 70 per cent ("likely") [13].

### 3.3 Standards

NIST published its first post-quantum standards in August 2024: FIPS 203 (ML-KEM, key encapsulation), FIPS 204 (ML-DSA, lattice signatures) and FIPS 205 (SLH-DSA, hash-based signatures) [19, 20, 21]. It selected HQC as a further key-encapsulation scheme in March 2025 [23]. FN-DSA, the lattice signature derived from Falcon, is to be FIPS 206; no public draft had been released by December 2026, and in September 2026 NIST revised its plan to specify fixed-point arithmetic for key generation and signing [26, 33]. In April 2026 NIST also proposed additional SLH-DSA parameter sets for uses with a limited number of signatures, which are about half the size [24]. In October 2026 NIST finalised its transition guidance, IR 8547: RSA, ECDSA and EdDSA are deprecated at every approved strength after 2030 and disallowed after 2035 [22].

The new signatures are large. Table 1 gives sizes.

Table 1. Signature and public key sizes (bytes)

| Scheme | Public key | Signature | Basis |
|---|---|---|---|
| Schnorr / ECDSA on secp256k1 | 32–33 | 64–72 | elliptic curve (broken by Shor) |
| FN-DSA / Falcon-512 (padded) | 897 | 666 | NTRU lattice [25] |
| ML-DSA-44 | 1,312 | 2,420 | module lattice [20, 25] |
| ML-DSA-87 | 2,592 | 4,627 | module lattice [20, 25] |
| SLH-DSA, limited-use 128-bit (draft) | 32 | 3,856 | hash [24] |
| SLH-DSA-SHA2-128s | 32 | 7,856 | hash [21] |

The first anthology examined this choice from its own angle. *Borrowed Hardness* had argued that the post-quantum migration was a move away from "structured hardness that Shor unravels, toward unstructured and physical hardness" [30]. Its successor, *Borrowed Again*, checked that against the standards and found it held for what was abandoned and not for what was chosen: two of the three NIST signature schemes rest on algebraic lattice structure, and the hash-based one, which fits the description, is designated a backup and is the largest [31]. The point carries over here as a design choice: lattice schemes are smaller and rest on newer assumptions; hash-based schemes rest only on the hash function but cost more bytes.

### 3.4 Blockchain proposals

**Bitcoin.** BIP-360, by Hunter Beast, Ethan Heilman and Isabel Foxen Duke, defines Pay-to-Merkle-Root (P2MR): an output type like Taproot but without the key-path spend, so that the output commits only to a tree of scripts and reveals no public key until spent [3]. It was merged as a draft into the BIP repository in February 2026; one technical roadmap suggests activation in 2027 to 2029, subject to consensus [27]. It does not itself add post-quantum signatures, and by its own statement protects only against long-exposure attacks. A depth-one P2MR spend's witness is 135 bytes, against 66 for a Taproot key-path spend [3]. BIP-361, by Jameson Lopp and five co-authors, proposes a "Post Quantum Migration and Legacy Signature Sunset": after activation, a phase of about three years (160,000 blocks) that "disallows sending of any funds to quantum-vulnerable addresses", and then a flag day after which legacy signatures are restricted and unmigrated coins can move only through a rescue protocol that proves ownership without exposing the key [17]. It is a draft, contested, and depends on a post-quantum signature proposal that does not yet exist. For P2PK coins it states that a rescue protocol is not currently believed possible, and points to Hourglass instead. The Hourglass proposal takes a third line for P2PK outputs: limit their spending to one per block, capped at one bitcoin per block in its second version [10].

**Ethereum.** Every externally owned Ethereum account that has sent a transaction has revealed its public key, so the long-exposure problem covers nearly all active user accounts (contract accounts have no key); the consensus layer's BLS signatures are also vulnerable. Buterin proposed in 2024 an emergency plan: roll back blocks after large-scale theft begins, disable ordinary account transactions, and let users move funds by proving, with a STARK, knowledge of the seed behind their key [4]. In March 2026 the Ethereum Foundation launched a post-quantum hub with a plan to replace validator BLS signatures with a hash-based scheme, leanXMSS, and to let users move to quantum-safe authentication through account abstraction, avoiding a flag day [6]. In November 2026 the Ethereum Foundation's internal target for the migration was reported as December 2029, with rival proposals of 2027 and 2028 and a review in January 2027 [29].

**Measured exposure.** Estimates of exposed bitcoin vary with what is counted. Chaincode Labs' 2025 report put 20 to 50 per cent of supply (4 to 10 million bitcoin) as potentially vulnerable, citing Project Eleven's count of 6,262,905 bitcoin in outputs with exposed keys, and estimated that migrating all outputs would take 76 to 568 days depending on block space [5]. Coinbase's advisory board in June 2026 put about 7 million bitcoin at risk: about 1.7 million in roughly 20,000 P2PK outputs and about 5 million through address reuse, including exchange cold wallets [8]. CoinShares put P2PK holdings at about 1.6 million, but argued that only about 10,200 bitcoin sit in outputs large enough to disrupt markets if stolen [7].

### 3.5 The gap

The literature has resource estimates, standards, proposals and exposure counts. It treats them separately. What it lacks is an accounting that puts the timing of the threat, the time a migration takes, and the cost of the new signatures in the same units, and that states plainly the decision the unmoved coins force. Section 4 attempts that.

## 4. Investigation

### 4.1 Three exposures, not one

The figures in §3.4 differ because they mix three exposures that call for different responses.

**E1. Long exposure.** Coins whose public keys are already on the chain: P2PK outputs (1.6 to 1.7 million bitcoin [7, 8]), reused addresses (about 5 million [8]), and Taproot outputs (146,715 bitcoin in Chaincode's count [5]). A slow quantum computer suffices: IonQ's 26 days per key would do [15]. The defence is to move the coins to an output that does not reveal a key, which P2MR provides, before the attacker arrives. For coins whose owners are present and attentive, this is a matter of time and block space. For coins whose owners are absent, it is not possible at all (§4.4).

**E2. Short exposure.** Every coin, even in a hashed or P2MR output, reveals its key when spent. If a quantum computer can recover a key in less than the time to confirmation, it can race the owner. This needs a fast machine: Babbush and colleagues' "minutes" on superconducting hardware [2], not IonQ's 26 days. No output type defends against E2. Only post-quantum signatures do, and BIP-360 says so explicitly [3]. E2 is why P2MR is a first step and not a migration.

**E3. Consensus signatures.** Proof-of-stake validators sign blocks and attestations with keys that are public by design. On Ethereum these are BLS keys, which Shor breaks. A quantum attacker with validator keys could sign conflicting blocks and attestations in their names. Bitcoin's proof of work has no consensus signatures, which is one of the few places where proof of work's design is simpler to migrate. Ethereum's plan replaces BLS with hash-based signatures, aggregated by a small zero-knowledge virtual machine because the new signatures are larger [6].

The three exposures have different deadlines. E1 is at risk from the first CRQC of any speed. E2 needs a fast one. E3 needs the attacker to recover many keys, or the keys of a large share of stake, within the period the attack must last.

### 4.2 Migration in bytes and days

The script `code/19-quantum-migration/migration.py` counts the block space needed to move every Bitcoin output once. It takes the UTXO set at 164,079,624 outputs, the count on 22 November 2026 [9], and assumes each is moved by one input to one new P2MR output, a 43-virtual-byte output, plus about 10.5 virtual bytes of transaction overhead. Table 2 gives the results for different assumptions about what kind of output is being spent and what share of each block the migration can use.

Table 2. Days to move every Bitcoin UTXO once into P2MR outputs

| If every UTXO were spent as | vB per UTXO | 100% of blocks | 50% | 25% | 10% |
|---|---|---|---|---|---|
| P2TR key path | 111 | 126 d | 253 d | 506 d | 1,265 d |
| P2WPKH | 121.5 | 138 d | 277 d | 554 d | 1,384 d |
| P2PK | 167.5 | 191 d | 382 d | 763 d | 1,909 d |
| P2PKH | 201.5 | 230 d | 459 d | 918 d | 2,296 d |
| P2WPKH, batched into few outputs | ~70 | 80 d | 160 d | 319 d | 798 d |

The range agrees with Chaincode's 76 to 568 days [5]. The migration is a block-space problem of months even at full capacity, and of years at the share of blocks a migration could plausibly claim while the chain continues to serve ordinary payments. It cannot be done in an emergency. And it moves coins only into P2MR outputs, which defend against E1 and not E2.

### 4.3 The cost after migration

Defending against E2 requires spending with post-quantum signatures. No post-quantum signature opcode exists in Bitcoin today; the script estimates the size of a spend if one were added inside a P2MR leaf, taking the signature and public key from Table 1 and adding the 39 bytes of script and control-block overhead that a depth-one P2MR spend adds to a Schnorr signature and key. Table 3 gives the results.

Table 3. One input, after migration

| Signature | Witness bytes | vB per input | Inputs per block | Relative to today |
|---|---|---|---|---|
| Schnorr, Taproot key path (today) | 66 | 57.5 | 17,391 | 1.00 |
| Schnorr, P2MR leaf (BIP-360) | 135 | 74.8 | 13,377 | 0.77 |
| Falcon-512, padded | 1,602 | 441.5 | 2,265 | 0.13 |
| ML-DSA-44 | 3,771 | 983.8 | 1,016 | 0.058 |
| SLH-DSA limited-use 128 (draft) | 3,927 | 1,022.8 | 977 | 0.056 |
| SLH-DSA-SHA2-128s | 7,927 | 2,022.8 | 494 | 0.028 |

So a post-quantum spend takes between about 8 times (Falcon) and 35 times (SLH-DSA-128s) the block space of a Taproot spend today, and a block holds between 13 and 3 per cent as many such spends. Fees per spend rise in proportion: at 5 satoshis per virtual byte, a Taproot spend costs about 290 satoshis, an ML-DSA spend about 4,900 and an SLH-DSA-128s spend about 10,100. The smallest scheme, Falcon, is the one whose standard is not yet published [26]. The witness discount already favours signatures; without it the ratios would be about twice as bad (about 15 and 74 times). The ratios are per input and use a Taproot spend as the baseline; against the more common P2WPKH input (68 vB), Falcon is about 6.5 times.

Three ways to recover capacity are under discussion in the wider literature and in the Ethereum plan: aggregating many signatures into one proof [6], using hash-based signatures that are smaller when each key signs only a few times (stateful schemes such as XMSS, or NIST's stateless limited-use SLH-DSA sets [24]), and raising the block's capacity for witness data. Each has a cost: aggregation adds a new proof system to consensus, stateful schemes fail if their state is reused, limited-use sets lose security past their signature bound, and larger blocks raise the cost of running a node. This paper does not choose among them.

### 4.4 The coins that cannot move

The migration in §4.2 moves coins whose owners act. Some owners will not. P2PK outputs hold 1.6 to 1.7 million bitcoin in roughly 20,000 to 32,000 outputs [7, 8], most from Bitcoin's first years and many believed lost or belonging to its pseudonymous creator. Their keys are already public. When a CRQC exists, whoever controls it can take them.

There are three responses, and each is a decision about property:

- **Freeze.** After a deadline, legacy signatures stop being valid, and unmigrated coins can be moved only by a rescue protocol that proves ownership some other way (BIP-361 [17]). For P2PK coins, BIP-361 states that a rescue protocol is not currently believed possible [17]. Coins whose owners cannot prove ownership become permanently unspendable.
- **Rate-limit.** Let the coins move, but slowly, so that a thief cannot dump them at once (Hourglass [10]). At one bitcoin per block, 1.7 million bitcoin would take about 1.7 million blocks, about 32 years (`output.txt`, Part 4). A critic on the development forum noted that this sets off a decades-long contest for each block's allowance, transferring value from holders to miners [10].
- **Do nothing.** Let the coins go to whoever can sign for them first. The Google-led paper calls the general question one of "digital salvage", and argues that technical fixes need public policy support [2].

No neutral option exists. A protocol that declines to decide has chosen the third response, and with it a transfer of up to 8 per cent of the supply to the first operator of a CRQC. A protocol that freezes has overridden the property of owners who may still exist. A protocol that rate-limits has chosen both, slowly. The series' second first principle, that every guarantee is paid for by someone, says who pays in each case: the absent owners under a freeze, the holders of other coins (through market disruption) under doing nothing, and transaction users (through fees bid up by the contest) under a rate limit.

Ethereum faces the same choice in a different form. Buterin's emergency plan begins by reverting blocks after theft begins and disabling ordinary transactions [4]: that is a freeze with a rescue path, applied after the fact. Ethereum's account abstraction lets users move without a flag day [6], but accounts whose owners do nothing remain exposed, and the same decision awaits them.

### 4.5 Mosca's inequality, measured

Mosca's rule of thumb for migration states that if the time a secret must stay safe (x) plus the time a migration takes (y) exceeds the time until a quantum computer can break it (z), that is if x + y > z, the migration is already late [18]. For signatures, unlike encrypted data, an attacker cannot harvest now and forge later: a key need only stay safe until its coins are moved. So x is effectively zero for owners who migrate, and the condition reduces to whether y exceeds z. (For owners who never migrate, x is unbounded, which is §4.4's problem.)

The measured y has two parts. Governance: BIP-360 was assigned a number in December 2024 and merged in February 2026, and its activation is discussed for 2027 to 2029 [3, 27]; BIP-361's phases would then take about five years from its own activation to the flag day [17]. Ethereum targets December 2029 [29]. Block space: months to years (Table 2). Taken together, a Bitcoin migration that begins activation in 2028 and follows BIP-361's timetable would reach its flag day around 2033; Ethereum's target is the end of 2029. Both dates are optimistic: BIP-361 is contested and still requires a post-quantum signature proposal that does not yet exist.

The estimated z is uncertain: 28 to 49 per cent within ten years, 51 to 70 per cent within fifteen [13]. NIST's guidance deprecates elliptic-curve signatures after 2030 and disallows them after 2035 [22]. On these numbers, a migration that reaches its flag day in 2033 is late with a probability somewhat below the 28 to 49 per cent the survey assigns to ten years. That is not a prediction that a CRQC will arrive. It is a statement that the risk of being late is not small, and that it is set by the time the migration takes, which is in the protocol's control, more than by the time the threat takes, which is not.

## 5. The four lenses

### 5.1 Technical

On a technical reading, the migration has three distinct engineering problems: an output type that does not reveal keys (P2MR, done in specification), a post-quantum signature that the chain can verify (not yet specified for Bitcoin; leanXMSS for Ethereum's validators), and enough capacity to carry the new signatures (Table 3). The second and third interact. The cheapest standard scheme by size, Falcon, is the least mature and the hardest to implement safely; the most conservative, SLH-DSA, is the largest. Hybrid constructions, signing with both an elliptic-curve and a post-quantum scheme during the transition, add size but hedge against a flaw in the new schemes; *Borrowed Again* recommends signing with a structured scheme where throughput demands it and anchoring with an unstructured one wherever security claims are load-bearing [31].

### 5.2 Economic

Economically, the migration is a transfer of block space from ordinary use to a one-off move, followed by a permanent rise in the cost per spend. Table 2's months at full capacity mean fee pressure for everyone during the move. Table 3's eight- to thirty-five-fold rise means either higher fees per payment or fewer payments per block, permanently, unless aggregation succeeds. The unmoved coins are an economic risk of a different kind: 1.6 to 1.7 million bitcoin entering the market at once, which is why CoinShares' 10,200 figure, the share in outputs large enough to move the market, is the economically relevant one for a sudden theft [7], and why the full figure is the relevant one for a rate limit lasting decades.

### 5.3 Institutional

Institutionally, the quantum migration is the hardest test yet of decentralised decision-making, because it requires a decision about property that cannot be deferred without being made. Bitcoin's process has produced a specification (BIP-360) and a contested proposal (BIP-361) in two years; activating either needs broad agreement among node operators, miners and users, and has no deadline mechanism other than the threat itself. Ethereum's process has a foundation that sets targets and coordinates client teams, and so moves faster, at the price of a more visible centre. Outside the chains, NIST's dates (2030, 2035) will move banks, custodians and hardware vendors on their own schedule [22], and custodians holding exchange cold wallets in reused addresses [8] face their own regulators' expectations whatever the chains decide.

### 5.4 Human

The human reading is about the absent owners. The largest P2PK holdings are widely attributed to Bitcoin's creator, whose coins have not moved since 2010 and whose identity is unknown. Others belong to people who died, lost keys or forgot. A freeze treats all of them as forfeit; doing nothing hands them to a stranger with a machine. Either outcome will be judged by people for whom the coins have meaning beyond their price: the creator's coins as a symbol of the system's founding, an heir's coins as an inheritance. There is also the ordinary user, who will need to move coins during a period of high fees, with new wallet software, and who will be the target of scams offering help with the move.

## 6. Synthesis

A cryptographically relevant quantum computer would break the signatures that protect ownership on every major public blockchain. It would not break hashing or mining. Its arrival is uncertain: no machine is close, but the estimated size of the attack fell several-fold in 2025 and 2026 and surveyed experts put a CRQC within ten years at 28 to 49 per cent. Three exposures need separating. Long exposure, about a twelfth of bitcoin in P2PK and a quarter more in reused addresses, is defended by moving coins to outputs that hide keys, which Bitcoin has specified. Short exposure, which every spend faces, is defended only by post-quantum signatures, which no major chain yet verifies for user transactions. Consensus signatures in proof of stake need their own replacement, which Ethereum has planned.

The migration costs months of full blocks to move every coin once, and afterwards each spend costs eight to thirty-five times its present block space. It also forces a decision about coins whose owners are absent, and no option is neutral: freezing overrides owners, rate-limiting sets off a decades-long contest, and doing nothing hands the coins to the first attacker. Mosca's inequality, with the migration's measured duration, says the decision is already late if a CRQC arrives within about seven years.

Confidence in the exposure categories and the block-space arithmetic is high: they follow from the protocols' rules and published counts. Confidence in the timing is low, because the arrival of a CRQC is uncertain. Confidence in the claim that no response to unmoved coins is neutral is high: it follows from the fact that the coins' keys are already public.

## 7. The strongest case against

**The argument.** The threat is overstated and the urgency is manufactured. No quantum computer has factored anything beyond toy numbers; the 2026 estimates assume error rates, connectivity and clock speeds that no machine has shown at scale; IBM's 2029 target is 200 logical qubits, a seventh of what is needed, and roadmaps slip. Rushing a migration risks adopting post-quantum schemes that are less studied than elliptic curves: SIKE, a key-encapsulation candidate, and Rainbow, a signature finalist, were both broken classically in 2022 after years of standardisation work [32, 34]. The CoinShares analysis shows that the coins that matter economically are few. Bitcoin can wait for a clear signal, such as a demonstration of a few hundred logical qubits, and migrate then.

**The answer.** The first points are fair about timing and are reflected in the low confidence §6 gives it. The danger of new schemes is real, which is why §5.1 notes the case for hybrid signatures and for the conservative hash-based scheme. But the argument for waiting assumes that a migration can be completed between the signal and the threat. Table 2 and the governance record say it cannot: activation takes years, and the move takes months to years of block space after that. A demonstration of a few hundred logical qubits would leave, on the estimates of §3.1, a factor of a few in machine size to go, which is perhaps a hardware generation, less than the migration's measured length. And the CoinShares argument addresses a sudden theft's market impact, not the decision about the 1.6 million bitcoin, which has to be made whatever their market impact.

**What is conceded.** The probability that a CRQC arrives within the migration's duration is genuinely uncertain, and could be small. The case for starting now rests on the asymmetry between the cost of an early migration (block space, new code, contested governance) and the cost of a late one (theft of exposed coins and a forced, rushed decision), not on confidence about the date.

## 8. What would change the conclusion

- **A demonstrated fault-tolerant machine with about a thousand logical qubits** running deep circuits. That would shorten z sharply and make the migration urgent beyond dispute.
- **A sustained failure of hardware scaling**, such as error rates that stop improving, would lengthen z and weaken the urgency.
- **A classical or quantum attack on lattice signatures**, which would push chains toward hash-based schemes and make Table 3's upper rows the relevant ones.
- **A practical signature aggregation scheme for Bitcoin**, which would remove most of the capacity cost in §4.3.
- **A social consensus on the unmoved coins**, adopted in a BIP with broad support, would settle §4.4.

## 9. What is declined

- **A date for a CRQC.** The paper reports estimates and surveys; it does not forecast.
- **A recommendation among freeze, rate-limit and doing nothing.** The paper shows that none is neutral and who pays under each; the choice belongs to the people who run and hold the systems.
- **A recommendation among signature schemes.** The paper gives their costs; scheme choice involves security judgements outside its scope.
- **Chains other than Bitcoin and Ethereum.** Others face the same exposures with different details.
- **A measurement of the chain.** The figures come from published counts; this environment cannot query a node, and the script works from those counts.

---

## Related papers in this series

Paper 2 (*Agreement and Its Price*) describes the consensus signatures that E3 concerns. Paper 3 (*Who Pays for Security*) treats who pays for a chain's guarantees, the question §4.4 applies to the unmoved coins. Paper 11 (*Pricing Blockspace*) studies the fee markets that the migration would strain. Paper 21 (*Ruling a Protocol*) examines the governance through which the decision in §4.4 must pass. Paper 38 (*Keeping Records for a Century*) asks what a record's cryptography must survive over its life.

## Appendix A. Block-space accounting

Bitcoin blocks hold at most 4,000,000 weight units; non-witness bytes weigh 4 units and witness bytes 1, and a virtual byte is 4 weight units. Input sizes used: P2PKH 148 vB, P2WPKH 68 vB, P2TR key path 57.5 vB, P2PK 114 vB. A P2MR output is 43 vB (8-byte value, 1-byte length, 34-byte witness program). Transaction overhead is taken as 10.5 vB per transaction, and the unbatched case assumes one input and one output per transaction. The batched case charges each UTXO its input plus 2 vB. Days are blocks divided by 144. Post-quantum spends in Table 3 are illustrative: they assume a signature-checking opcode that does not yet exist in Bitcoin, inside a depth-one P2MR leaf, with 39 bytes of overhead beyond signature and key, which is what BIP-360's depth-one spend adds to a 64-byte signature and 32-byte key (135 − 96). The non-witness part of each input is 41 bytes. The 39-byte overhead slightly understates a real post-quantum spend: elements over 252 bytes need longer length prefixes and push opcodes, adding about 6 bytes, and tapscript's 520-byte limit on pushed elements would have to change to carry keys and signatures of these sizes.

## Claim status summary

| Claim | Status |
|---|---|
| Shor breaks blockchain signatures; Grover does not practically threaten hashing (§2.1) | established [1, 14, 28] |
| 2025–26 resource estimates (§3.1) | established as published estimates [2, 11, 15] |
| Hardware roadmaps and expert survey (§3.2) | established as reported [13, 16] |
| NIST standards and dates (§3.3) | established [19–24, 26] |
| BIP-360, BIP-361, Hourglass, Ethereum plans (§3.4) | established as of December 2026 [3, 4, 6, 10, 17, 27, 29] |
| Three exposures E1–E3 (§4.1) | derived |
| Table 2: migration days | derived from published UTXO count and protocol rules |
| Table 3: post-quantum spend sizes | derived; illustrative, since no such opcode exists |
| No neutral response to unmoved coins (§4.4) | derived |
| Mosca's inequality on measured timelines (§4.5) | judgement on stated numbers |

## References

[1] Aggarwal, D., Brennen, G. K., Lee, T., Santha, M. and Tomamichel, M. (2018). Quantum attacks on Bitcoin, and how to protect against them. *Ledger*, 3. https://arxiv.org/abs/1710.10377

[2] Babbush, R., Zalcman, A., Gidney, C., Broughton, M., Khattar, T., Neven, H., Bergamaschi, T., Drake, J. and Boneh, D. (2026). Securing elliptic curve cryptocurrencies against quantum vulnerabilities: resource estimates and mitigations. arXiv:2603.28846. https://arxiv.org/abs/2603.28846

[3] Beast, H., Heilman, E. and Foxen Duke, I. BIP-360: Pay-to-Merkle-Root (P2MR). Draft, assigned 18 December 2024. https://raw.githubusercontent.com/bitcoin/bips/master/bip-0360.mediawiki

[4] Buterin, V. (2024). How to hard-fork to save most users' funds in a quantum emergency. *Ethereum Research*, 9 March 2024. https://ethresear.ch/t/how-to-hard-fork-to-save-most-users-funds-in-a-quantum-emergency/18901

[5] Forklog (2025). Chaincode Labs sizes up the quantum threat to Bitcoin (report by A. Milton and C. Schickelmann, May 2025). 11 June 2025. https://forklog.com/en/chaincode-labs-sizes-up-the-quantum-threat-to-bitcoin/

[6] CoinDesk (2026). Ethereum Foundation launches post-quantum security hub with more than 10 client teams. 25 March 2026. https://www.coindesk.com/tech/2026/03/25/ethereum-foundation-prepares-for-quantum-threat-with-new-cryptography-roadmap

[7] The Block (2026). CoinShares says only 10,200 BTC face real quantum risk, pushing back on "overblown" estimates. 8 February 2026. https://www.theblock.co/post/388969/coinshares-says-only-10200-btc-face-real-quantum-risk-pushing-back-on-overblown-estimates

[8] The Block (2026). Coinbase quantum report flags exchange cold wallets among millions of bitcoin exposed by address reuse. 13 June 2026. https://www.theblock.co/post/404685/coinbase-quantum-report-flags-exchange-cold-wallets-among-millions-of-bitcoin-exposed-by-address-reuse

[9] CryptoSlate (2026). Bitcoin's blockchain keeps growing as its live ledger sheds 25 million entries. 22 November 2026. https://cryptoslate.com/bitcoins-blockchain-keeps-growing-as-its-live-ledger-sheds-25-million-entries/

[10] Delving Bitcoin (2026). Hourglass V2 update. Thread of 10 February 2026 (BIP draft by H. Beast and M. Casey). https://delvingbitcoin.org/t/hourglass-v2-update/2246

[11] Gidney, C. (2025). How to factor 2048 bit RSA integers with less than a million noisy qubits. arXiv:2505.15917. https://arxiv.org/abs/2505.15917

[12] Gidney, C. and Ekerå, M. (2021). How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits. *Quantum*, 5, 433 (arXiv 2019). https://arxiv.org/abs/1905.09749

[13] Global Risk Institute (2025). Quantum Threat Timeline Report 2025. https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b/

[14] Grover, L. K. (1996). A fast quantum mechanical algorithm for database search. *Proceedings of the 28th Annual ACM Symposium on Theory of Computing (STOC '96)*, 212–219.

[15] Häner, T., Tripier, F., Young, J., Naehrig, M., Maksymov, A., Alam, S., Maslov, D., Parrott, M., de Sereville, Y., Sullivan, J., Webster, M., Delfosse, N., Gamble, J. and Roetteler, M. (2026). Computing 256-bit elliptic curve discrete logarithms in 26 days on a fault-tolerant trapped-ion quantum computer with 20,000 qubits. Cryptology ePrint Archive 2026/1916. https://eprint.iacr.org/2026/1916

[16] IBM (2025). IBM sets the course to build world's first large-scale, fault-tolerant quantum computer at new IBM Quantum Data Center. Press release, 10 June 2025. https://newsroom.ibm.com/2025-06-10-IBM-Sets-the-Course-to-Build-Worlds-First-Large-Scale,-Fault-Tolerant-Quantum-Computer-at-New-IBM-Quantum-Data-Center

[17] Lopp, J., Papathanasiou, C., Smith, I., Ross, J., Vaile, S. and Dallaire-Demers, P.-L. BIP-361: Post Quantum Migration and Legacy Signature Sunset. Draft, assigned 11 February 2026. https://raw.githubusercontent.com/bitcoin/bips/master/bip-0361.mediawiki

[18] Mosca, M. (2015). Cybersecurity in an era with quantum computers: will we be ready? Cryptology ePrint Archive 2015/1075 (published in *IEEE Security & Privacy*, 16(5), 2018). https://eprint.iacr.org/2015/1075

[19] NIST. Post-Quantum Cryptography Standardization (FIPS 203, 204 and 205 published 13 August 2024; FN-DSA to be FIPS 206). https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post-Quantum-Cryptography-Standardization

[20] NIST (2024). FIPS 204: Module-Lattice-Based Digital Signature Standard. 13 August 2024. doi:10.6028/NIST.FIPS.204

[21] NIST (2024). FIPS 205: Stateless Hash-Based Digital Signature Standard. 13 August 2024. doi:10.6028/NIST.FIPS.205

[22] PostQuantum.com (2026). NIST IR 8547 final: what changed (final report published 27 October 2026). https://postquantum.com/security-pqc/nist-ir-8547-final/

[23] NIST (2025). NIST selects HQC as fifth algorithm for post-quantum encryption. 11 March 2025. https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption

[24] NIST (2026). SP 800-230 (initial public draft): Additional SLH-DSA parameter sets for limited-signature use cases. 13 April 2026. https://www.nist.gov/node/1910411; sizes from NIST presentation, https://csrc.nist.gov/csrc/media/presentations/2025/sphincs-smaller-parameter-sets/sphincs-dang_2.2.pdf

[25] Open Quantum Safe. liboqs algorithm datasheets: ML-DSA and Falcon. https://openquantumsafe.org/liboqs/algorithms/sig/ml-dsa ; https://openquantumsafe.org/liboqs/algorithms/sig/falcon

[26] NIST PQC forum (2025–26). FIPS 206 status update (thread; latest message 13 April 2026). https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1HXzjlMUU6Y/m/KNSPqC02BgAJ

[27] PostQuantum.com (2026). Fixing Bitcoin: the post-quantum migration technical roadmap. 12 May 2026, updated 3 July 2026. https://postquantum.com/quantum-threat-crypto/fixing-bitcoin-pqc-migration/

[28] Shor, P. W. (1997). Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer. *SIAM Journal on Computing*, 26(5), 1484–1509 (conference version 1994).

[29] The Quantum Insider (2026). Ethereum plans shift to hash-based signatures for post-quantum security. 27 November 2026. https://thequantuminsider.com/2026/11/27/ethereum-shift-hash-based-signatures-post-quantum-security/

[30] *Borrowed Hardness* (2026). Derivation of Value, Volume IV, first anthology. `anthology-2/dov-papers/borrowed-hardness.md`.

[31] *Borrowed Again* (2026). Derivation of Value, first anthology. `anthology-2/dov-papers/borrowed-again.md`.

[32] Castryck, W. and Decru, T. (2023). An efficient key recovery attack on SIDH. *Advances in Cryptology: EUROCRYPT 2023*. Cryptology ePrint Archive 2022/975. https://eprint.iacr.org/2022/975

[33] NIST PQC forum (2026). New plan for FN-DSA. Post by R. Perlner for the FIPS 206 team, 28 September 2026. https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7z-y5qp-W2Y/m/a11CmUsuBQAJ

[34] Beullens, W. (2022). Breaking Rainbow takes a weekend on a laptop. *Advances in Cryptology: CRYPTO 2022*. Cryptology ePrint Archive 2022/214. https://eprint.iacr.org/2022/214

---

*The Quantum Migration, v0.2 draft, 8 December 2026. v0.2 applies the cold read and reference audit: the abstract's day range aligned with Table 2; Mosca's inequality restated for signatures (x is zero for owners who migrate) and the lateness probability lowered to below the survey's ten-year range; the horizon made consistent at about seven years; BIP-360's merge described as a draft and its activation dates as one roadmap's suggestion; FIPS 206 status brought to December 2026; stateful and limited-use hash signatures distinguished; the witness-discount effect quantified; Ethereum's target attributed to the Foundation; SIKE correctly described and Rainbow added. Corrections will be made in place and logged in the series errata.*
