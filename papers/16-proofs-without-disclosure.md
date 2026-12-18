---
title: "Proofs Without Disclosure"
subtitle: "Zero-knowledge proofs in practice: what they guarantee, what that costs, how fast the cost is falling, and where the guarantee actually rests"
series: "Second Anthology, Part III: Markets and Mechanisms"
paper: 16
version: "v0.2"
date: 2026-12-09
status: "draft"
license: "CC BY 4.0"
---

# Proofs Without Disclosure

*Second Anthology, Paper 16 · v0.2 · 9 December 2026*

## Abstract

A succinct proof lets anyone check a long computation by doing a short one, and a zero-knowledge proof does so without seeing the inputs. Between 2025 and 2026 these proofs crossed a practical threshold: Ethereum blocks can now be proved in seconds on hardware a household could power. This paper asks what the guarantee is, what it costs and where it rests. It reaches five results. First, proving is cheap and the worst case is what binds. On late-2025 figures, proving an Ethereum block took 60 to 160 GPU-seconds, 0.6 to 2.1 cents, and 25 to 67 MWh a year for the whole chain. That is 0.3 to 0.9 per cent of the 2026 Cambridge measurement of Ethereum's electricity use, or 1 to 3 per cent of an older 2022 estimate. In December 2026 a team reported an average of 4.29 seconds on one GPU over 10,000 blocks, which cuts these figures by another factor of 14 to 37. At the late-2025 work rate, a full 60-million-gas block would have needed about twice the GPUs that the Ethereum Foundation's 10 kW home-proving cap allows. At the December 2026 rate, an ordinary full block fits on one GPU. What remains binding is the ratio W of the cost of the worst block an adversary can build to the cost of an ordinary one: at W = 10, the cap holds a gas limit of only about 100 million. Repricing operations that are expensive to prove is the protocol's lever. Second, the published figures for how fast proving got cheaper disagree by a factor of 60. They imply annual declines from about 7-fold to about 400-fold. The best-defined measure, single-GPU proving time, fell about 16-fold in 2025 and 14-fold in 2026. Third, most deployed hash-based proofs set their parameters on a conjecture about Reed–Solomon codes. Two papers disproved its strongest form in late 2025. Replacing the conjecture with what is proven halves the security each query buys, roughly doubles the proof, and requires a larger field. Under the proven bounds this paper evaluates, a degree-4 extension of a 31-bit field cannot reach 128 bits. The other route is to halve the code rate and double the prover's work. Proofs published in 2026 go beyond the Johnson bound and, over prime fields, approach capacity. They narrow the gap, but in deployed systems they have so far saved 5 to 11 per cent of proof size. Fourth, a trusted-setup ceremony's risk stops falling after a few dozen honest-looking participants. Beyond that point the residual risk is a flaw common to every contribution. Zcash's 2018 counterfeiting bug was exactly that kind of flaw: a ceremony that worked, protecting a scheme that did not. Fifth, the calldata alone for a 300 KiB hash-based proof costs at least 27 times as much as verifying a small pairing-based proof on Ethereum. So rollups wrap the first in the second, which reintroduces a trusted setup and an assumption that quantum computers break. The mathematics of zero knowledge is sound. The open questions in 2026 are engineering, economics, and the gap between proven and conjectured security.

## Plain-language summary

A zero-knowledge proof is a short piece of data that convinces you a statement is true without telling you why. A common example: "I know a password that unlocks this account", proven without revealing the password. Blockchains use these proofs in two ways. They keep things private, for instance hiding who paid whom. And they save work: instead of every computer on a network re-running every transaction, one computer runs them and produces a proof that anyone can check in milliseconds. This paper looks at how expensive such proofs are to make, how fast that cost has fallen, and how confident we can be that they cannot be faked. Making a proof of a whole Ethereum block now costs a fraction of a cent. The hard part is doing it fast enough for the worst blocks an attacker could build. The guarantee that a proof cannot be faked depends partly on a mathematical guess, parts of which were shown to be false in 2025, so engineers are moving to slightly larger, slower proofs whose security is fully proven. Some proof systems need a one-time setup ceremony in which many people contribute randomness. The paper shows that once a few dozen independent people take part, adding more makes little difference; the bigger danger is a mistake shared by everyone. The paper also finds that most real-world failures of these systems have been ordinary programming mistakes, not broken mathematics.

---

## 1. The question

In 1985 Goldwasser, Micali and Rackoff asked how much knowledge a proof must convey, and answered: none beyond the truth of the statement [1]. They defined an interactive proof as zero-knowledge if everything the verifier sees could have been simulated without the prover. The definition was a curiosity of complexity theory for a quarter of a century. Fiat and Shamir showed in 1986 how to remove the interaction by replacing the verifier's random challenges with a hash of the conversation so far [2]. Kilian (1992) and Micali (1994) showed that a proof could be much shorter than the computation it attests to [3]. The two properties, zero knowledge and succinctness, are distinct, and most of what blockchains call "ZK" is the second: a proof that a computation was done correctly, checkable in far less time than redoing it.

Blockchains are the first mass deployment of these ideas. Zcash launched in October 2016 with shielded transactions proved by a pairing-based SNARK [4]. A generation of rollups now post proofs of correct execution to Ethereum. In 2025 the Ethereum Foundation set out to make proving every Ethereum block routine, so that validators could check a proof instead of re-executing the block [5]. By the end of 2025 four proving teams met its target of proving 99 per cent of blocks within ten seconds on hardware costing under $100,000 and drawing under 10 kW [6]. By December 2026 one team reported proving blocks in a little over four seconds on average on a single consumer GPU [47].

Three questions are central here. *What does a participant have to trust?* A proof replaces trust in a party with trust in mathematics, code and sometimes a setup ceremony; the question is how much of each. *What does it cost, and who pays?* Proving costs hardware and energy, and verifying costs gas. *What fails, and how?* A proof system can fail by being unsound, letting a false statement through, and its failure can be silent.

The first anthology reached this ground from an unusual direction. *Sign and Work* defined the "trace gap" of a record as the ratio of the cost of forging it to the cost of earning it, and found that coherence never contributes to the trace gap; whatever gap a mechanism has comes from its anchor [37]. A succinct proof is the clearest case of a trace with an enormous gap by construction: earning it costs a few cents of computation, and forging it should cost about 2¹²⁸ operations. This paper asks where the exponent comes from and how sure we are of it.

## 2. Background

### 2.1 What a proof system promises

A proof system for a statement "this program, on this public input and some private input, outputs this value" has three properties.

- **Completeness.** An honest prover can always convince the verifier.
- **Soundness.** A cheating prover convinces the verifier of a false statement with probability at most ε. Engineers express this as λ = −log₂ ε bits of security; 128 bits means a forger must expect to do about 2¹²⁸ work.
- **Zero knowledge.** The proof reveals nothing about the private input beyond the statement's truth.

A system is **succinct** if proofs are short and fast to verify relative to the computation. A SNARK is a succinct non-interactive argument of knowledge ("argument" because soundness holds only against computationally bounded provers; "of knowledge" because a prover who convinces the verifier must in some sense know a valid private input). A STARK is a SNARK whose setup is transparent (it needs no secret) and whose security rests only on hash functions [8].

### 2.2 Two families

**Pairing-based SNARKs.** Groth16 [9], the most widely deployed, produces a proof of three elliptic-curve points, 128 to 256 bytes, verified with a fixed number of pairing operations whatever the size of the computation. It needs a *structured reference string*: public parameters generated from a secret ("toxic waste") that must be destroyed, since whoever knows it can forge proofs. Groth16 needs a fresh setup per circuit; PLONK [10] and similar systems need only a universal setup, reusable for all circuits up to a size bound. Pairing-based schemes rely on the hardness of discrete logarithms on elliptic curves, which Shor's algorithm breaks (paper 19).

**Hash-based proofs.** STARKs and their successors encode the computation's trace as evaluations of polynomials, commit to them with Merkle trees, and prove that the committed data is close to a low-degree polynomial with a protocol such as FRI [11]. They need no trusted setup and are believed to resist quantum computers, since they assume only that a hash function behaves like a random function. Their proofs are larger, typically tens to hundreds of kilobytes.

### 2.3 zkVMs

Early systems required each statement to be written as an arithmetic circuit by hand. A zkVM instead proves the execution of an ordinary instruction set, usually RISC-V. A developer compiles a program, for example an Ethereum execution client, to RISC-V, runs it inside the zkVM, and gets a proof that the program produced its output. This turned proving from a specialist craft into a compilation target. The cost is overhead: proving a RISC-V instruction costs orders of magnitude more than executing it. A zkVM splits a long execution into segments, proves each, and combines the proofs by recursion, so the final proof is small even when the computation is large.

### 2.4 Where the security bits come from

For a FRI-based proof, soundness has two parts. The *query phase* error falls exponentially in the number of random positions t the verifier checks: each query catches a cheating prover with some probability, so ε_query ≈ (1 − δ)ᵗ, where δ is how far from a valid codeword the prover's data must be for the check to bite. The *commit phase* error depends on the size of the field and on a property of Reed–Solomon codes called a proximity gap: whether a random combination of several functions, at least one far from the code, is also far from it, with high probability [12]. How large δ can be taken, and how small the commit-phase error is, depend on what is known about Reed–Solomon codes. This is where proven and conjectured security part ways (§3.3, §4.4).

A designer can also add *grinding*: the prover must find a nonce whose hash has z leading zeros before the verifier's challenges are drawn, so every attempt at a cheating proof costs 2ᶻ hashes. Grinding buys z bits cheaply and reduces the number of queries needed.

## 3. State of the art

### 3.1 A short history in five steps

1. **Theory (1985–2012).** Zero knowledge [1], the Fiat–Shamir transform [2], succinct arguments [3], and probabilistically checkable proofs established that short, non-interactive, private proofs were possible in principle.
2. **Practical pairing SNARKs (2013–2016).** The quadratic arithmetic programs of Gennaro, Gentry, Parno and Raykova and their implementation in Pinocchio (2013) [13] produced the first practical general-purpose SNARK; BCTV14 [14] compiled programs for a simple processor; Zcash deployed a variant in 2016 [4]. Groth16 (2016) cut the proof to three group elements [9].
3. **Transparent proofs (2018–2021).** FRI (2018) [11] and STARKs (2018) [8] removed the trusted setup at the cost of larger proofs; StarkWare's production system documented its security as resting on a conjecture about Reed–Solomon codes [15].
4. **Universal setups and recursion (2019–2023).** PLONK (2019) [10] made one setup serve all circuits. Recursion, a proof verifying another proof, let systems prove long computations piece by piece. Ethereum's KZG ceremony gathered 141,416 contributions over 208 days in 2023 to produce parameters for blob commitments [16].
5. **zkVMs and real-time proving (2023–2026).** General-purpose zkVMs proved Ethereum blocks, first in minutes, then in seconds. In May 2025 Succinct reported proving 93 per cent of mainnet blocks in under 12 seconds on about 160 RTX 4090 GPUs, with an average latency of 10.3 seconds [17]. By November 2025 it reported 99.7 per cent under 12 seconds on 16 RTX 5090s [18]. In April 2026 AntChain's zkDTVM was reported to have proved an Ethproofs block in 3.7 seconds, against a previous best of 4.2 [48], and in December 2026 it reported an average of 4.29 seconds over 10,000 mainnet blocks on a single RTX 5090, with final proofs under 250 KB at "128-bit security", without saying whether that figure is provable or conjectured [47].

### 3.2 Cost and speed

The Ethereum Foundation defined "real-time proving" in July 2025: 99th-percentile latency of at most ten seconds per block, on-premises capital cost at most $100,000, power at most 10 kW, at least 128 bits of security (100 bits accepted at first), proofs of at most 300 KiB, no trusted setup, and open-source code [5]. The 10 kW limit was chosen so that a well-resourced individual could prove from home.

Ethproofs, a public dashboard that tracks provers on Ethereum blocks, reported at the end of 2025, in a review by Will Corcoran with Justin Drake and Fara Woolf, that single-GPU proving time had fallen from 16 minutes to under 60 seconds for most teams, that latency had fallen five-fold and cost fifteen-fold during the year, and that four teams had reached sub-ten-second 99th-percentile latency within the capital and power limits; about 200,000 blocks had been proved since its launch on 28 January 2025, by 15 provers on 7 zkVMs [6]. The same review gave cost per proof as falling from $1.69 to under a cent, a 169-fold fall that does not match its own fifteen-fold figure. Ethproofs explained that early figures used cloud prices and operator choices, and replaced them with a fixed index for an RTX 5090 at $0.37 to $0.47 per hour [19]. For 2026 it announced energy per proof as the main metric. The Ethereum Foundation's own summary in December 2025 described latency falling from 16 minutes to 16 seconds and costs falling 45-fold [7]. In March 2026 Ethproofs gave hardware grants to five teams to run on-premises provers on one block in ten, starting in May; one team later withdrew [20].

What drives proving time is not gas. Oshitani measured proving time per opcode in two zkVMs in January 2026 and found that cryptographic precompiles cost far more per unit of gas than ordinary opcodes, that the same operation can differ ten-fold in cost between zkVMs, and that the proving time per zkVM cycle varies about fifteen-fold across operations, so cycle counts are a poor proxy for proving time [21]. A block built from the operations that are cheap in gas and expensive to prove — a "prover killer" — can take far longer than an ordinary block of the same gas. The Foundation's zkEVM team wrote in December 2025 that proving is a resource that gas does not meter, that worst-case transactions are easy to send, that some can make proving impossible by exceeding a zkVM's cycle or memory limits, and that a single inclusion list under FOCIL could force up to 680 million gas into a block if FOCIL had no gas limit of its own [49].

### 3.3 Security: the conjecture and its revision

Most deployed hash-based proof systems choose parameters on the assumption that Reed–Solomon codes have proximity gaps and correlated agreement "up to capacity": that is, up to a distance of 1 − ρ from the code, where ρ is the code rate. Under this assumption each query gives about log₂(1/ρ) bits. What is proven is weaker. Ben-Sasson, Carmon, Ishai, Kopparty and Saraf proved proximity gaps up to the Johnson bound, 1 − √ρ, with a commit-phase error that grows with the square of the domain size and shrinks with the field size [12]. At the Johnson bound each query gives about ½·log₂(1/ρ) bits, half as many.

In October 2025 Diamond and Gruen constructed families of Reed–Solomon codes that violate the up-to-capacity conjecture of Ben-Sasson et al., and warned that some deployed SNARKs may be less secure than assumed [42]. A week later Crites and Stewart disproved the correlated-agreement-up-to-capacity conjecture, WHIR's mutual-correlated-agreement-up-to-capacity conjecture, and DEEP-FRI's list-decodability-up-to-capacity conjecture, and proposed modified conjectures bounded by list-decoding capacity [22]. Arnon, Boneh and Fenzi catalogued the open problems in 2026 [23]. The proven side has also moved. In November 2025 Ben-Sasson, Carmon, Haböck, Kopparty and Saraf reduced the number of exceptional points in the Johnson-range proximity gap from O(n²) to O(n) [43]. In September 2026 Dao, Kominers and Thaler proved list-decoding and mutual-correlated-agreement bounds beyond the Johnson bound, efficient over cryptographically large fields, and reported proof-size savings of 4.6 to 11.1 per cent in three deployed systems [44]. Also in September 2026, Brakensiek, Chen, Putterman, Zhang and Zheng [46] and Jeronimo [45] gave list decoding up to capacity over prime fields; Jeronimo's result includes a proximity gap for lines with error n^{O(1)}/q, with exponents that depend on the distance to capacity and are not made explicit. These capacity results are for prime fields, not the extension fields of small primes that most zkVMs draw challenges from. None of this breaks a deployed system: the disproved conjectures concern parameters near capacity, and systems typically sit some way inside it. But it removed the comfort of the strongest assumption, and with it the assumption that the gap between proven and conjectured security would close in the conjectured direction.

The Ethereum Foundation responded by changing its target. In December 2025 it declared the speed race won and set three security milestones for zkVMs: integration with a common soundness calculator (soundcalc) by February 2026; 100 bits of *provable* security with proofs under 600 KiB by May 2026; and 128 bits of provable security with proofs under 300 KiB, plus a formal argument for recursion, by the end of 2026 [7]. In February 2026 it moved the final milestone to early December 2026 [24]. It had announced a $1 million Proximity Prize for the underlying coding problems in 2025 [25], and in August 2026 it launched better.codes, a challenge in which participants direct AI agents to raise a machine-checked lower bound on soundness for a fixed benchmark [26]. On 21 August 2026 the benchmark's proven lower bound stood at 63.99 bits and its best attack at 116.13 bits, leaving a gap of 52.14 bits [27]; by mid-September the proven bound had risen by more than four bits [50]. Succinct stated in November 2025 that its SP1 Hypercube was the first general-purpose hash-based zkVM to remove reliance on proximity-gap conjectures [18]. This paper did not find a public statement, as of 9 December 2026, of which zkVMs met the May or December milestone. The December 2026 zkDTVM release reports 128-bit security and proofs under 250 KB, but not whether the 128 bits are provable [47].

### 3.4 Security: what has actually failed

The record of real failures points elsewhere. Chaliasos and co-authors classified 141 vulnerabilities in SNARK systems from audits, disclosures and bug trackers [28]. Ninety-nine (70 per cent) were in circuits, the layer where developers express the statement, and 95 of those were *under-constrained* circuits: constraints that fail to rule out some invalid witness. Twenty-three were in back-end proof systems, thirteen in integration with the surrounding application, and six in front-end compilers. 124 of the 141 (88 per cent) broke soundness; three broke zero knowledge.

Three incidents in Zcash, one in each of three layers, illustrate the pattern.

- **The setup scheme (2018).** Ariel Gabizon found on 1 March 2018 that the BCTV14 parameter generation, as published, produced extra elements that let anyone holding the ceremony's public transcript forge proofs, and so counterfeit shielded coins. The Sapling upgrade on 28 October 2018 moved to Groth16; the flaw was disclosed on 5 February 2019 [29]. The company reported no evidence of exploitation.
- **The Fiat–Shamir transform (2022).** Trail of Bits disclosed "Frozen Heart" bugs in several implementations of PLONK, Bulletproofs and other systems in April 2022: the challenge hash omitted public values, letting a prover forge proofs [30].
- **The circuit (2026).** In late May 2026 a researcher found a flaw in the circuit of Zcash's Orchard shielded pool that could in principle have allowed undetectable counterfeiting. An emergency soft fork disabled Orchard on 2 June, corrected code followed the next day, and a new pool, Ironwood, activated on 28 July 2026, with a turnstile so that the supply leaving Orchard could be audited. No exploitation was found [31].

A soundness failure in a shielded pool has a property that paper 24 drew out: when amounts are hidden, an inflation bug is hidden too, and supply can only be checked at the boundary.

### 3.5 The gap

The literature gives benchmarks, security targets and failure catalogues. Three questions lack a direct answer. What does proving actually cost per block, set against what it is meant to replace, and what binds instead? How large is the price of provable security in proof size or prover time, and in field size? And what does a setup ceremony with 141,416 participants buy that one with a hundred does not? The investigation addresses these, and adds a fourth: why, given transparent proofs, rollups still verify pairing-based proofs on Ethereum.

## 4. Investigation

### 4.1 Method

The proxy that serves this project blocks block explorers, Ethproofs' data interface and GPU price feeds. The investigation therefore uses published figures and first-principles models, in a numpy script (`code/16-zk-proofs/zkproofs.py`, Appendix A). Each section states its inputs.

### 4.2 How fast did proving get cheaper?

Table 1 takes each published claim about 2025, assigns it the period from Ethproofs' launch on 28 January 2025 to the date of the claim (an assumption, since none of the claims states its baseline date), and computes the implied annual factor.

**Table 1. Implied annual decline in proving cost or time, from published claims.**

| Claim | Total fall | Period (years) | Implied annual factor |
|---|---|---|---|
| Single-GPU block proof, 16 min → under 60 s [6] | 16× | 0.85 | ~26× |
| Latency, 16 min → 16 s [7] | 60× | 0.89 | ~100× |
| Cost, 45-fold [7] | 45× | 0.89 | ~73× |
| Latency, five-fold [6] | 5× | 0.85 | ~7× |
| Cost, fifteen-fold [6] | 15× | 0.85 | ~24× |
| Cost per proof, $1.69 → $0.01 [6] | 169× | 0.85 | ~400× |
| Single GPU, under 60 s (Dec 2025) → 4.29 s average (Dec 2026) [6][47] | 14× | 1.0 | ~14× |
| Zcash shielded spend, 37 s → 2.3 s (2016–2018) [32] | 16× | 2.0 | ~4× |

The 2025 claims range over a factor of 60 in their implied annual rate. They measure different things. Latency on a cluster can fall by adding GPUs, which raises cost; cost per proof fell partly because the pricing method changed [19]; and "16 minutes to 16 seconds" compares a single GPU at the start with a cluster at the end. The best-defined series is single-GPU proving time on comparable hardware, which fell sixteen-fold in about ten months of 2025 and a further fourteen-fold to December 2026, when the December figure is an average over 10,000 blocks reported by its developer [47].

A second measure is work: GPU-seconds per block, the product of GPUs and latency. Succinct's May 2025 cluster used about 160 × 10.3 ≈ 1,650 GPU-seconds of RTX 4090 time per block [17]; its November 2025 cluster used at most 16 × 10 = 160 GPU-seconds of RTX 5090 time [18]. That is a fall of at least ten-fold in six months, of which the move from the 4090 to the 5090 explains perhaps a factor of 1.3 to 2. A single GPU taking 60 seconds uses only 60 GPU-seconds, and the December 2026 single-GPU result about 4.3. Parallel clusters spend two to three times more work per block than one GPU, because splitting a proof across machines has overhead: low latency costs work.

The Zcash row is a reminder of what a sustained rate looks like. The 2016–2018 improvement came from a change of proof system and circuit design and works out at about four-fold a year. Annualising ten months of 2025, a year in which the field moved from research code to optimised GPU provers, is not a forecast.

### 4.3 Proving is cheap; latency is dear

**Cost and energy.** With G GPU-seconds per block, an RTX 5090 at $0.37 to $0.47 an hour [19] and 575 W of board power, and 2,629,800 slots a year:

**Table 2. Cost and energy of proving every Ethereum block once.**

| GPU-seconds per block | Cost per block | Cost per year | Energy per block | Energy per year |
|---|---|---|---|---|
| 4.3 (single GPU, Dec 2026) | $0.0004–0.0006 | $1.0k–1.3k | 0.7 Wh | 1.8 MWh |
| 60 (single GPU, Dec 2025) | $0.006–0.008 | $16k–21k | 9.6 Wh | 25 MWh |
| 160 (16-GPU cluster, Nov 2025) | $0.016–0.021 | $43k–55k | 25.6 Wh | 67 MWh |

Energy counts GPU boards only, and cost counts GPU rental only; host machines, cooling and networking would add to both. Even doubled, these are small numbers. The Cambridge Centre for Alternative Finance measured Ethereum's consumption in 2026 at about 7.87 GWh a year [52], the figure paper 25 uses; CCRI's 2022 estimate was about 2,600 MWh [33]. On the late-2025 figures, one prover per block adds 0.3 to 0.9 per cent of the 2026 measurement (1 to 3 per cent of the 2022 estimate); five independent provers, a plausible redundancy for a network that does not want to depend on one zkVM, add 1.6 to 4.3 per cent (5 to 13). On the December 2026 figure, five provers add about 0.1 per cent. Paper 25 found that the energy of proof-of-stake is dominated by the nodes themselves; proving would not change that picture.

**Proposition 1 (the binding constraint is the worst block on time).** Let g be the GPU-seconds needed per million gas of the typical transaction mix, W ≥ 1 the ratio of proving cost per gas for the worst admissible mix to the typical mix, L the gas limit in millions, and T the latency target. Proving a full worst-case block on time requires N = W·g·L/T GPUs. Under a power cap P with per-GPU power p, the largest gas limit that can be proved on time is L_max = (P/p)·T/(W·g).

*Derivation.* Work per block is W·g·L GPU-seconds; spread over N GPUs it finishes in W·g·L/N seconds; setting this equal to T and N = P/p gives the result. Parallel overhead is absorbed into g by calibrating it on a cluster. ∎

*Calibration.* Two calibrations are used. In November 2025 Succinct's 16-GPU cluster proved 95.4 per cent of a 954-block mainnet sample in under ten seconds [18]; if those blocks used 20 to 30 million gas, g ≈ 5 to 8 GPU-seconds per million gas, central value 6.4. In December 2026 zkDTVM reported an average of 4.29 seconds on one GPU [47]; on the same assumption about gas used, g ≈ 0.14 to 0.21, central value 0.17. The second is an average reported by the developer, not a 99th percentile, so it flatters the worst case. The 10 kW cap admits at most 17 RTX 5090 boards counting GPU power alone.

**Table 3. GPUs needed to prove a full block within 10 seconds, at the November 2025 and December 2026 work rates.**

| Gas limit (millions) | Nov 2025: W = 1 | W = 3 | W = 10 | Dec 2026: W = 1 | W = 3 | W = 10 |
|---|---|---|---|---|---|---|
| 60 | 38 | 115 | 384 | 1.0 | 3.1 | 10 |
| 150 | 96 | 288 | 960 | 2.6 | 7.7 | 26 |
| 600 | 384 | 1,152 | 3,840 | 10 | 31 | 103 |
| 680 | 435 | 1,306 | 4,352 | 12 | 35 | 117 |

At the November 2025 rate, L_max under the 10 kW cap was about 27 million gas at W = 1 and about 9 million at W = 3. The proving teams met the 99th-percentile target on *organic* blocks because, under EIP-1559, blocks average about half the limit and seldom consist of the worst operations. A protocol that relies on proofs, however, must survive the block an adversary builds. A year earlier, then, a full 60-million-gas block of ordinary transactions needed about twice the GPUs the cap allows, and an adversarial block several times more.

At the December 2026 rate the picture changes. L_max is about 990 million gas at W = 1, 330 million at W = 3 and 100 million at W = 10. A full block of ordinary transactions now fits on one GPU. The cap binds only for adversarial blocks at high gas limits: a block of 680 million gas, the most a single FOCIL inclusion list could force without its own gas limit [49], needs about 12 GPUs at W = 1 and over 100 at W = 10. Efficiency outran the limit. Single-GPU work fell about fourteen-fold in 2026 while the gas limit grew far more slowly. The script's projection from the November 2025 calibration shows how much this depended on the pace of improvement. At a five-fold annual gain with the limit doubling each year, a full ordinary block would have fitted after about 0.9 years and an adversarial block with W = 3 after about 2.1 years. At a two-fold gain with the limit doubling, neither would ever have fitted.

What remains is W. It is the lever the protocol controls: repricing the operations that are expensive to prove, and capping what an inclusion list can force, are the responses the Foundation's zkEVM team has set out [49], and Oshitani's measurements are the data they need [21]. g is the lever the engineers control, and L the lever the community argues over. W also has a second side that this proposition does not capture. A transaction that exceeds a zkVM's cycle or memory limit makes a block unprovable at any number of GPUs, and repricing must rule that out too [49].

Two qualifications. W is an assumption, not a measurement; this paper did not find a published figure for the ratio of worst-case to typical proving cost per gas across zkVMs, and the per-cycle spread of about fifteen [21] suggests W could be large before repricing. And a protocol need not require every block to be proved on time. Under Ethereum's proposal for optional proofs (EIP-8025), every node continues to re-execute blocks unless it opts in as a zkAttester, and an opted-in node that does not receive enough valid proofs in time attests as it does today [34]. EIP-8025 was graded highly in the Foundation's September 2026 review of candidates for the Hegotá upgrade [35], but was recorded as declined for Hegotá on 19 October 2026 [36]. Under any design with a fallback, a late proof costs liveness or rewards, not safety.

### 4.4 The price of provable security

The query-phase arithmetic is exact. Table 4 gives bits per query in the three regimes and the queries needed for 128 bits with 16 bits of grinding.

**Table 4. Bits per query and queries for 128 bits (16 bits of grinding).**

| Rate ρ | Unique decoding: bits | queries | Johnson (proven): bits | queries | Capacity (conjectured): bits | queries |
|---|---|---|---|---|---|---|
| 1/2 | 0.415 | 270 | 0.5 | 224 | 1 | 112 |
| 1/4 | 0.678 | 166 | 1 | 112 | 2 | 56 |
| 1/8 | 0.830 | 135 | 1.5 | 75 | 3 | 38 |
| 1/16 | 0.913 | 123 | 2 | 56 | 4 | 28 |

The bits per query use the limiting distances: (1 − ρ)/2 for unique decoding, 1 − √ρ for Johnson and 1 − ρ for capacity. The modified conjectures of Crites and Stewart sit somewhat below capacity, so the right-hand columns are a lower bound on what a conjecture-based design now needs.

The commit-phase error adds a constraint on the field. Under the Johnson-range bound of Ben-Sasson et al. (2020) as usually quoted [12], the error is about (m + ½)⁷/(3ρ^{3/2}) · n²/|F|, where n is the size of the evaluation domain and m ≥ 3 sets how close to the Johnson bound the query phase may work (δ = 1 − √ρ·(1 + 1/2m)). In the unique-decoding regime the commit-phase error is about n/|F|. Many current zkVMs use 31-bit prime fields (BabyBear, KoalaBear, Mersenne-31) and draw challenges from extensions of degree 4, about 124 bits. The 2025 improvement [43] reduces the n² factor to order n; since its constants are not reproduced here, the script also evaluates an indicative variant that keeps the 2020 constant and replaces n² by n.

**Proposition 2 (the price of provable security).** For a FRI-style proof with domain size n = 2²² over an extension of a 31-bit prime field, targeting 128 bits with 16 bits of grinding:

1. *Neither proven regime evaluated here reaches 128 bits with a degree-4 extension.* The commit-phase bound is about 67 bits in the Johnson regime with the 2020 constants (about 89 bits in the indicative O(n) variant) and about 102 bits in the unique-decoding regime.
2. *A degree-5 extension (155 bits) suffices in the unique-decoding regime,* at 270 queries for rate 1/2 and 166 for rate 1/4. With the 2020 constants the Johnson regime beats unique decoding only from about degree 8 (248 bits), at 225 queries for rate 1/2 and 113 for rate 1/4; in the O(n) variant it does so from degree 6, at 234 and 116 queries.
3. *At every rate, provable security needs about twice the queries of conjectured security* (Table 4), and so roughly twice the query-dependent part of the proof.
4. *The query count can be restored by halving the rate,* which roughly doubles the prover's work, since the prover evaluates its polynomials on a domain twice as large.

*Derivation.* Parts 1 and 2 evaluate the two commit-phase bounds and search m for the smallest query count whose commit-phase error is below 2⁻¹²⁸ (Appendix A). Part 3 is the ratio of ½·log₂(1/ρ) to log₂(1/ρ). Part 4 is the standard dependence of FFT and hashing work on domain size. ∎

The coefficient in the Johnson bound and the number of functions batched together move each figure by a few bits. With n = 2²⁴ the degree-4 Johnson bound falls to about 63 bits, of the same order as the proven lower bound on the better.codes benchmark (64 bits), whose exact parameters this paper does not reproduce [27]. The order-of-magnitude agreement is what matters: proven bounds for degree-4 extensions of 31-bit fields sit far below 128 bits. The beyond-Johnson bounds of 2026 [44] improve the query count rather than the field requirement, and their reported savings of 5 to 11 per cent of proof size show how much of the factor of two they recover in practice so far.

**What it does to proof size.** A simple model of a FRI proof counts, per query, the opened column values and one Merkle path per committed tree, and for each folding round the opened coset and its path. Absolute sizes depend on the number of columns, the folding arity, path sharing and the final polynomial, and the model's levels are too high compared with the EF targets, so only its ratios are reported. Moving from the conjectured regime at rate 1/2 to the proven regime at rate 1/2 multiplies modelled size by about 2.2 (degree 8, 225 queries) to 2.5 (degree 5, 270 queries). Moving to the proven regime at rate 1/4 brings the size back to about 1.1 to 1.2 times the conjectured rate-1/2 proof, at about twice the prover work. The Foundation's targets — 600 KiB at 100 provable bits and 300 KiB at 128 — thus ask teams to pay for provability with prover time, or with new protocol ideas, rather than with proof size.

That reading is consistent with what the teams have said and done. Succinct moved to multilinear polynomials and a new commitment scheme in SP1 Hypercube [17] and stated that it no longer depends on proximity-gap conjectures [18]. The better.codes benchmark exists to raise the proven bound, so that the price falls [26].

### 4.5 What a ceremony buys

**Proposition 3 (the ceremony plateau).** Suppose each of N participants in a sequential setup ceremony is independently compromised (keeps or leaks their secret, or colludes) with probability p, and with probability s there is a flaw common to all contributions: in the scheme, the client software, or the verification of the transcript. The setup fails with probability P = s + (1 − s)·pᴺ. Once N exceeds N* = ln s / ln p, the shared term s exceeds the collusion term, and further participants reduce P by less than s.

*Derivation.* A sequential ceremony is secure if at least one participant's secret is destroyed (the "1-of-N" property [16]) and the common machinery works. ∎

**Table 5. Collusion term pᴺ and the plateau N*.**

| N | p = 0.5 | p = 0.9 | p = 0.99 |
|---|---|---|---|
| 6 | 1.6 × 10⁻² | 0.53 | 0.94 |
| 90 | 8 × 10⁻²⁸ | 7.6 × 10⁻⁵ | 0.40 |
| 1,000 | ~10⁻³⁰¹ | 1.7 × 10⁻⁴⁶ | 4.3 × 10⁻⁵ |
| N* at s = 10⁻³ | 10 | 66 | 687 |
| N* at s = 10⁻² | 7 | 44 | 458 |

Even with nine in ten participants assumed compromised, the collusion term falls below a one-in-a-thousand shared risk at about 66 participants. Ethereum's 141,416 contributions [16] drive the collusion term to zero for any p meaningfully below one; they buy legitimacy, broad participation and resistance to the claim that a few insiders could collude, which have real value, but beyond the first few hundred they do not buy measurable security. Zcash's 2016 Sprout ceremony had six participants [4]; Sapling's first phase, the "powers of tau", had 87 contributions and its second phase over 90 [51], using the protocol of Bowe, Gabizon and Miers [38].

The empirical record supports the proposition. The ceremony behind Zcash's original parameters, as far as is known, worked: no participant is known to have kept a secret. The scheme it served, BCTV14 as published, was flawed in a way that made the ceremony's transcript itself sufficient to forge proofs [29]. That is the s term made concrete. A ceremony's residual risk lies in what every participant shared.

### 4.6 Why rollups still verify pairing proofs

Ethereum's BN254 pairing precompile, as repriced by EIP-1108, costs 45,000 gas plus 34,000 per pairing [39]. A Groth16 verification with four pairings therefore costs about 181,000 gas before handling public inputs. Posting a 300 KiB hash-based proof as calldata costs about 4.9 million gas at 16 gas per non-zero byte, before any hashing to verify it. EIP-7623 also sets a floor of 40 gas per non-zero byte, a minimum of about 12.3 million gas for the same data, which applies when it exceeds the standard calldata cost plus execution [40].

**Observation 1.** The calldata for a 300 KiB proof alone costs at least 27 times a Groth16 verification. Hash-based provers on Ethereum therefore end with a "wrap": a final pairing-based SNARK that proves the STARK verified. The wrap brings back a trusted setup (usually a universal one, often derived from a public ceremony) and an elliptic-curve assumption that a large quantum computer would break.

The wrap is a cost decision, not a technical necessity. Its logic changes where proofs are verified off-chain by consensus nodes, as in EIP-8025's design [34]: there the limit is the bandwidth of a gossiped proof, hence the 300 KiB target [5], not gas, and no wrap is needed. A quantum-resistant Ethereum would need either native verification of hash-based proofs on the base layer or a repricing that made it affordable in contracts (paper 19).

### 4.7 Findings

1. Proving an Ethereum block cost about 0.6 to 2.1 cents and 10 to 26 Wh of GPU energy in late 2025, and a reported 0.05 cents and under 1 Wh in December 2026; proving every block once costs at most tens of thousands of dollars a year (derived from reported figures).
2. The binding constraint is proving the worst admissible block on time within the power cap. At the November 2025 work rate a full 60-million-gas block needed about twice the 10 kW cap's GPUs; at the December 2026 rate an ordinary full block fits on one GPU, and the cap binds only for adversarial blocks at high gas limits (about 100 million gas at W = 10). Repricing (lowering W) and limiting forced inclusion are the protocol's levers (Proposition 1; modelled).
3. Published 2025 decline figures imply annual rates from about 7× to 400×; the best-defined measure fell about sixteen-fold in 2025 and fourteen-fold in 2026 (derived).
4. Replacing conjectured with proven Reed–Solomon bounds halves bits per query, roughly doubles the query-dependent proof size at a given rate, and, under the bounds evaluated, needs at least a degree-5 extension of a 31-bit field; 2026 beyond-Johnson results recover 5 to 11 per cent of proof size (Proposition 2; derived and modelled).
5. A ceremony's security plateaus at tens to hundreds of participants; beyond that the shared-flaw term dominates, as Zcash's BCTV14 flaw showed (Proposition 3; derived).
6. On-chain verification costs make the pairing wrap rational, and it reintroduces a setup and a quantum-vulnerable assumption (Observation 1; derived).
7. Real failures are mostly under-constrained circuits, then back ends, then integration; none of the three Zcash soundness flaws was a failure of the underlying mathematics (reported).

## 5. The four lenses

### 5.1 Technical

The technical lens shows a field whose central promise holds and whose engineering is young. Soundness of the underlying protocols is proven, under stated assumptions; the theory of interactive proofs, the Fiat–Shamir heuristic in the random-oracle model, and the hardness of the problems underneath have stood for decades. What fails is the translation: a circuit that omits a constraint, a transcript hash that omits a public input, a parameter generator that leaks an element. Of the 141 classified vulnerabilities, 99 were in circuits [28]. zkVMs change the balance. A developer who writes ordinary Rust compiled to RISC-V no longer writes constraints, so the circuit layer's risk is concentrated in the zkVM itself, which a few teams write and many audit. That is a better place for risk to sit, and it is why the Foundation's milestones include a formal argument for the zkVM's architecture and recursion [24] and why Succinct reported formally verifying its RISC-V constraints with Nethermind and the Foundation [18].

A second technical point is that "128 bits" has meant different things. A system that claims 128 bits on the capacity conjecture, 128 bits with 30 bits of grinding, and 128 bits with a degree-4 extension may have far less provable security. The soundcalc project, which computes a system's security from its parameters under named assumptions, makes the claim checkable [24]. The series' standard for claims (paper 1) applies: say which assumption a security figure rests on.

### 5.2 Economic

The economic lens turns on who pays for what. Proving is cheap per block, as Table 2 shows, but the market structure matters more than the unit cost. Proving is a race against a deadline with economies of scale: a large operator with many GPUs proves faster and so wins more often, while a home prover under 10 kW can keep up only if the protocol's worst case fits under the cap. Proposition 1 makes this precise: whether home proving survives depends on the gas limit, the repricing of expensive operations and the rate of efficiency gains. A gas limit that grows faster than proving efficiency centralises proving; one that grows more slowly does not. In 2026 efficiency grew much faster, and a single consumer GPU now keeps up with ordinary blocks [47]; the remaining pressure towards scale comes from the worst case. This is the same trade-off paper 11 found for blockspace: what a protocol admits into a block sets who can afford to keep up with it.

Who pays is also unsettled. In Ethproofs' first year, proving was funded by teams and grants [6][20]. EIP-8025 described proving during its optional phase as altruistic, with late proofs costing only missed timeliness rewards [34]. A permanent design needs a paid role. Rollups pay their provers from fees; for the base layer, the question of who pays the prover is a version of the question paper 3 asked of security in general.

### 5.3 Institutional

Zero-knowledge proofs are changing institutions outside blockchains. Google open-sourced its zero-knowledge libraries in July 2025 to let a person prove they are over 18 without revealing anything else, citing the EU's digital identity wallet, which the eIDAS regulation encourages member states to build with privacy-enhancing technology [41]. Paper 4 noted that selective disclosure narrows what a credential reveals, but that combined disclosures still identify people; zero-knowledge proofs make the narrowing exact and leave the combination problem unchanged.

Inside blockchains, the institutional novelty is that security parameters are now set by public process. The Ethereum Foundation's milestones, the soundcalc calculator, prizes for coding theory [25] and a public leaderboard [26] turn what used to be a vendor's claim into a published, checkable target. The same process introduces a new kind of dependence: a handful of cryptographers and formal-verification teams whose judgement the ecosystem relies on. That is not trust in a party in the sense a blockchain removes, but it is trust in a community, of the kind paper 21 discussed for governance.

Regulation treats privacy uses differently from verification uses. A rollup proof that a state transition is correct raises no regulatory question. A shielded transfer does, and paper 22 traced how courts have treated privacy tools. The mathematics is the same; the legal status depends on what is hidden.

### 5.4 Human and ecological

For people, the human value of zero-knowledge proofs is privacy that does not require trusting a custodian: proving eligibility, age, membership or solvency without handing over the underlying records. The risk is the one §3.4 described. A failure is silent: a forged proof looks like a valid one, and in a shielded pool an inflation bug hides in the hidden amounts. Users therefore depend on audits, formal verification and the turnstile designs that let a pool's total be checked at its boundary [31].

The ecological lens finds little. Table 2 puts the energy of proving every Ethereum block once at a few per cent of the network's estimated consumption, and paper 25 showed that this consumption is itself small. Hardware matters more than energy here: over 90 per cent of the clusters Ethproofs tracks are built on one consumer GPU model [19], so proving competes with gaming and AI for the same chips, and a single supplier's product line shapes the proving market.

## 6. Synthesis

Three conclusions follow.

The first is that the cost of proving has stopped being the obstacle. Proving an Ethereum block costs a fraction of a cent. What binds is the deadline on the worst block, and the protocol controls that through its gas limit, its pricing of operations that are cheap to execute and expensive to prove, and the amount of gas an inclusion list can force (Proposition 1). The proving race of 2025 was won on organic blocks, and by late 2026 on one GPU; the race against adversarial blocks is a question of repricing.

The second is that the security of hash-based proofs has two layers, and only one is fully proven. The protocols' soundness is proven relative to properties of Reed–Solomon codes. The strongest version of those properties was used to set parameters and has now been partly disproved. Paying for provable security costs roughly a factor of two in proof size or prover work, plus a larger field (Proposition 2). Proofs published in 2025 and 2026 have begun to lower the price, but over the fields in use the gap remains. The industry is choosing to pay. That choice is visible in the Foundation's milestones and in at least one team's design, and it is the right one: a security figure should rest on what is proven.

The third is that the practical risk lies in code and in shared machinery, not in mathematics or in the number of participants. Most vulnerabilities are under-constrained circuits. A ceremony's security plateaus quickly, and its residual risk is a flaw everyone shares (Proposition 3). The pairing wrap, adopted to save gas, brings back the setup and the quantum-vulnerable assumption that transparent proofs were meant to remove (Observation 1).

In the terms of the first anthology's *Sign and Work*, a proof is a trace whose forging cost is set by a security exponent. This paper's finding is that the exponent is not one number but three: the one the system claims, the one it can prove, and the one its code actually achieves. The work of 2026 has been to bring the first two together. The third can only be raised by auditing, formal verification and time.

## 7. The strongest case against

**"Proposition 1 exaggerates: blocks are never full of prover killers, and one GPU now suffices."** At present they are not, organic blocks meet the target, and the December 2026 result removes the cap's force for ordinary blocks. But a protocol that makes validity depend on proofs must handle the block an adversary builds, since such a block costs only gas, and gas is priced for execution, not proving. Under a fallback such as EIP-8025's, a late proof costs liveness, not safety, which weakens the force of the proposition without removing it. And W is an assumption: if repricing brings it near one, the table's first column is the relevant one, and the cap binds only on the gas limit.

**"Conjectured security is fine; nobody has broken a deployed system."** True, and the disproofs concern parameters near capacity. But the question for a system that may secure hundreds of billions of dollars is not whether an attack is known but whether security is proven. The gap of nearly fifty bits between proven and attacked bounds on the better.codes benchmark [27][50] shows how much is unknown. Grinding and modified conjectures narrow the gap, but they are still conjectures.

**"Proposition 2's proof-size ratios come from a toy model."** The ratios rest on the query count, which is exact, and on the share of proof size that scales with queries, which is most of it in FRI-style proofs. Path sharing, other commitment schemes and new protocols such as WHIR or STIR change the constants; multilinear systems like SP1 Hypercube change the structure. The proposition's claim is the factor of two in queries at a given rate and the field-size requirement, not the modelled kilobytes.

**"Proposition 3 ignores the value of participation."** It does not deny it. A ceremony with 141,416 contributions makes collusion implausible to anyone, and its legitimacy is part of its function. The proposition says only that, in measurable security, the marginal participant beyond a few hundred buys almost nothing and that the residual risk is elsewhere.

**"The cost estimates are too low."** They count GPU rental at Ethproofs' index and GPU board power only. A real operator pays for hosts, networking, redundancy and margin; multiplying by three or five leaves the conclusion intact: proving every block costs less than a typical validator set spends on hardware.

## 8. What would change the conclusion

- A proof of correlated agreement up to (or near) list-decoding capacity with small, explicit error over the extension fields in use would close most of the gap in Proposition 2 and let systems return to conjectured parameter sizes with proven security. The 2026 results reach capacity only over prime fields and with unspecified exponents [45][46]; extending them is the open step.
- A measured figure for W across zkVMs, after repricing, would replace Proposition 1's assumption; a W near one would make the gas limit the only binding variable. A 99th-percentile figure for the single-GPU result [47], rather than an average, would test whether one GPU meets the deadline on every block.
- Evidence that a deployed zkVM had a soundness flaw in its back end or its recursion, rather than in a circuit, would shift the weight of §3.4.
- A cheap way to verify hash-based proofs on Ethereum, for example a precompile or a pricing change, would remove the economic case for the pairing wrap in Observation 1.
- A public report of which zkVMs met the December 2026 milestone of 128 provable bits under 300 KiB would turn §3.3's open status into a result.

## 9. What is declined

The paper does not rank zkVMs or proof systems, and it does not audit any implementation. It does not reproduce Ethproofs' measurements: the proxy blocks its data interface, so the investigation uses published figures. It does not treat folding schemes, lattice-based proofs or proof markets in detail. Its proof-size model is a simplification and is used only for ratios. It does not cover the privacy uses of zero knowledge on ledgers, which paper 24 treats, beyond the Zcash incidents.

## Related papers in this series

Paper 15 (*Rollups and the Data Question*) covers the rollups that post these proofs. Paper 19 (*The Quantum Migration*) covers why pairing-based schemes need replacing and the hash-based alternatives. Paper 24 (*Privacy on a Public Ledger*) covers shielded pools and the Orchard incident. Paper 25 (*The Physical Footprint*) covers energy. Paper 11 (*Pricing Blockspace*) covers how gas prices resources. Paper 4 (*One Person, One Key?*) covers selective disclosure in identity.

## Appendix A. Computation

`code/16-zk-proofs/zkproofs.py`, output in `output.txt`:

1. Implied annual factors: total fall^(1/years) for each published claim, with 28 January 2025 as the assumed start of 2025 claims; GPU-seconds per block for four published configurations.
2. Cost and energy: G ∈ {4.29, 60, 160} GPU-seconds; $0.37–0.47 per GPU-hour; 575 W; 2,629,800 slots a year; comparison with 2,600 and 7,870 MWh a year. Proposition 1 with g = 160/{20, 25, 30} and 4.29/{20, 25, 30} GPU-seconds per million gas, a 10 kW cap (17 boards), W ∈ {1, 3, 10}, and the years until a full block fits for efficiency gains f ∈ {2, 5, 15} a year and gas-limit growth of 1×, 2× and 3× a year.
3. Bits per query in the unique, Johnson and capacity regimes; queries for 128 bits with z ∈ {0, 16, 20}; commit-phase bits from (m + ½)⁷/(3ρ^{3/2})·n²/|F| (Johnson, 2020 constants), an indicative O(n) variant replacing n² by n, and n/|F| (unique) for KoalaBear extensions of degree 4, 5, 6, 8; a search over m for the fewest queries meeting 128 bits; a FRI proof-size model (columns × 4 bytes and one 32-byte Merkle path per tree per query; arity-4 folding with extension-field cosets and paths; final polynomial of 32 coefficients).
4. Ceremony failure P = s + (1 − s)pᴺ and N* = ln s/ln p.
5. Groth16 verification gas from EIP-1108 prices; calldata gas at 16 and 40 gas per byte for 100, 300 and 600 KiB.

## Claim status summary

| Claim | Status |
|---|---|
| Four teams met real-time proving targets in 2025; ~200k blocks proved | reported [6] |
| Single-GPU proving 16 min → under 60 s; cost figures disagree by method | reported [6][19] |
| Published 2025 decline claims imply 7× to 400× a year | derived |
| Proving cost 0.6–2.1¢ per block in late 2025; ~0.05¢ in Dec 2026 | derived from reported figures |
| zkDTVM 4.29 s average on one RTX 5090 over 10,000 blocks | reported by developer [47] |
| Full 60 Mgas block needed ~2× the 10 kW cap at the Nov 2025 rate; fits one GPU at the Dec 2026 rate; cap binds at ~100 Mgas for W = 10 (Prop. 1) | modelled (W and g assumed) |
| Bits per query: proven (Johnson) is half of conjectured (capacity) | established [12] |
| Up-to-capacity conjectures disproved (Diamond–Gruen; Crites–Stewart) | reported [42][22] |
| No proven regime evaluated reaches 128 bits with degree-4 extension of a 31-bit field at n = 2²² (Prop. 2) | derived (2020 constants; O(n) variant indicative) |
| Beyond-Johnson bounds save 4.6–11.1% proof size in deployed systems | reported [44] |
| Provable security costs ~2× proof size or ~2× prover work | derived and modelled |
| EF milestones: 100 provable bits by May, 128 by early December 2026 | reported [7][24] |
| better.codes benchmark gap 52.14 bits (21 Aug 2026), proven bound up >4 bits by mid-Sept | reported [27][50] |
| Ceremony security plateaus at N* = ln s/ln p (Prop. 3) | derived |
| BCTV14 flaw: ceremony sound, scheme flawed | reported [29] |
| 70% of SNARK vulnerabilities in circuits; 95 of 99 under-constrained | reported [28] |
| Calldata for 300 KiB proof ≈ 27× Groth16 verification (Obs. 1) | derived |
| Paying for provable security is the right choice | judgement |

## References

[1] Goldwasser, S., Micali, S. and Rackoff, C. (1989). The knowledge complexity of interactive proof systems. *SIAM Journal on Computing* 18(1), 186–208. (Conference version: STOC 1985.)

[2] Fiat, A. and Shamir, A. (1987). How to prove yourself: practical solutions to identification and signature problems. *Advances in Cryptology — CRYPTO '86*, LNCS 263, 186–194.

[3] Kilian, J. (1992). A note on efficient zero-knowledge proofs and arguments. *STOC 1992*, 723–732; Micali, S. (2000). Computationally sound proofs. *SIAM Journal on Computing* 30(4), 1253–1298 (conference version FOCS 1994).

[4] Electric Coin Company (2016). The design of the ceremony. 26 October 2016 (attributed to Z. Wilcox). https://electriccoin.co/blog/the-design-of-the-ceremony/ (now redirects to zodl.com)

[5] Gold, S. (2025). Shipping an L1 zkEVM #1: realtime proving. Ethereum Foundation blog, 10 July 2025. https://blog.ethereum.org/2025/07/10/realtime-proving

[6] Corcoran, W., with Drake, J. and Woolf, F. (2025). Ethproofs 2025 review and 2026 roadmap for real-time proving. 6 December 2025. https://hackmd.io/@willcorcoran/S1A840ZMZg

[7] Kadianakis, G. (2025). Shipping an L1 zkEVM #2: the security foundations. Ethereum Foundation blog, 18 December 2025. https://blog.ethereum.org/2025/12/18/zkevm-security-foundations

[8] Ben-Sasson, E., Bentov, I., Horesh, Y. and Riabzev, M. (2018). Scalable, transparent, and post-quantum secure computational integrity. IACR ePrint 2018/046. https://eprint.iacr.org/2018/046

[9] Groth, J. (2016). On the size of pairing-based non-interactive arguments. *EUROCRYPT 2016*, LNCS 9666, 305–326. IACR ePrint 2016/260.

[10] Gabizon, A., Williamson, Z. J. and Ciobotaru, O. (2019). PLONK: permutations over Lagrange-bases for oecumenical noninteractive arguments of knowledge. IACR ePrint 2019/953. https://eprint.iacr.org/2019/953

[11] Ben-Sasson, E., Bentov, I., Horesh, Y. and Riabzev, M. (2018). Fast Reed–Solomon interactive oracle proofs of proximity. *ICALP 2018*, LIPIcs 107, 14:1–14:17.

[12] Ben-Sasson, E., Carmon, D., Ishai, Y., Kopparty, S. and Saraf, S. (2020). Proximity gaps for Reed–Solomon codes. *FOCS 2020*; *Journal of the ACM* 70(5), 2023; IACR ePrint 2020/654. https://eprint.iacr.org/2020/654

[13] Parno, B., Howell, J., Gentry, C. and Raykova, M. (2013). Pinocchio: nearly practical verifiable computation. *IEEE Symposium on Security and Privacy 2013*, 238–252.

[14] Ben-Sasson, E., Chiesa, A., Tromer, E. and Virza, M. (2014). Succinct non-interactive zero knowledge for a von Neumann architecture. *23rd USENIX Security Symposium*, 781–796.

[15] StarkWare (2021). ethSTARK documentation. IACR ePrint 2021/582. https://eprint.iacr.org/2021/582

[16] Ethereum Foundation (2024). KZG wrap. Ethereum Foundation blog, 23 January 2024. https://blog.ethereum.org/2024/01/23/kzg-wrap

[17] Succinct (2025). SP1 Hypercube: proving Ethereum in real-time. 20 May 2025. https://blog.succinct.xyz/sp1-hypercube/

[18] Succinct (2025). SP1 Hypercube achieves real-time proving with 16 GPUs. 18 November 2025. https://blog.succinct.xyz/real-time-proving-16-gpus/

[19] Ethproofs (2025). Post 2: the Ethproofs 5090 price index. December 2025. https://hackmd.io/@willcorcoran/Sk8lhzXfbe

[20] Woolf, F. and Corcoran, W. (2026). The Ethproofs on-prem proving initiative and updated real-time proving grants. Ethproofs blog, 18 March 2026. https://ethproofs.org/blog/the-ethproofs-on-prem-proving-initiative-updated-real-time-proving-grants

[21] Oshitani, L. (2026). Measuring per-opcode proving time. Ethereum Research, 27 January 2026. https://ethresear.ch/t/measuring-per-opcode-proving-time/23955

[22] Crites, E. and Stewart, A. (2025). On Reed–Solomon proximity gaps conjectures. IACR ePrint 2025/2046 (revised 19 December 2025). https://eprint.iacr.org/2025/2046

[23] Arnon, G., Boneh, D. and Fenzi, G. (2026). Open problems in list decoding and correlated agreement. IACR ePrint 2026/680. https://eprint.iacr.org/2026/680

[24] Khovratovich, D., Zapico, A. and Kadianakis, G. (2026). zkEVM security sprint: February update. Ethereum Foundation zkEVM blog, 11 February 2026. https://zkevm.ethereum.foundation/blog/cryptography-research-update

[25] The Block (2026). Ethereum Foundation forms post-quantum security team, adds $1 million research prize. 24 January 2026. https://www.theblock.co/news/ecosystems/2026-01-24-ethereum-foundation-forms-post-quantum-security-team-adds-1-million-research-prize-386938

[26] Ethereum Foundation (2026). better.codes challenge. Ethereum Foundation blog, 20 August 2026. https://blog.ethereum.org/2026/08/20/better-codes-challenge

[27] CryptoSlate, via KuCoin (2026). Ethereum researchers narrow zkEVM security gap to 52.14 bits before December deadline. 22 August 2026. https://www.kucoin.com/news/flash/ethereum-researchers-narrow-zkevm-security-gap-to-52-14-bits-before-december-deadline

[28] Chaliasos, S., Ernstberger, J., Theodore, D., Wong, D., Jahanara, M. and Livshits, B. (2024). SoK: what don't we know? Understanding security vulnerabilities in SNARKs. *33rd USENIX Security Symposium (2024)*. arXiv:2402.15293.

[29] Electric Coin Company (2019). Zcash counterfeiting vulnerability successfully remediated. 5 February 2019. CVE-2019-7167. https://electriccoin.co/blog/zcash-counterfeiting-vulnerability-successfully-remediated (now redirects to zodl.com)

[30] Miller, J. (2022). Coordinated disclosure of vulnerabilities affecting Girault, Bulletproofs, and PlonK. Trail of Bits blog, 13 April 2022. https://blog.trailofbits.com/2022/04/13/part-1-coordinated-disclosure-of-vulnerabilities-affecting-girault-bulletproofs-and-plonk/

[31] Kuhn, D. (2026). The Block, 28 July 2026. Zcash activates Ironwood upgrade, launching new shielded pool after Orchard vulnerability. https://www.theblock.co/post/409934

[32] Electric Coin Company (2018). Reducing shielded proving time in Sapling. 17 December 2018. https://electriccoin.co/blog/reducing-shielded-proving-time-in-sapling (now redirects to zodl.com)

[33] Crypto Carbon Ratings Institute (2022). The Merge: implications on the electricity consumption and carbon footprint of the Ethereum network. September 2022.

[34] von Daniels, L. (2026). EIP-8025: bringing optional execution proofs to Hegotá. Ethereum Foundation zkEVM blog, 14 May 2026. https://zkevm.ethereum.foundation/blog/eip-8025-optional-execution-proofs-hegota

[35] Ethereum Foundation (2026). EF Protocol: the Hegotá EIP opinion post and tier list. 7 September 2026. https://blog.ethereum.org/en/2026/09/07/protocol-hegota-eips

[36] EIPsInsight (2026). Hegotá upgrade tracker. Accessed 9 December 2026. https://eipsinsight.com/upgrade/hegota

[37] *Sign and Work: Stigmergy, Sematectonic Traces, and the Cost of Forging a Residue* (2026). First anthology (Derivation of Value), v0.4, 6 August 2026. `dov-papers/sign-and-work.md`.

[38] Bowe, S., Gabizon, A. and Miers, I. (2017). Scalable multi-party computation for zk-SNARK parameters in the random beacon model. IACR ePrint 2017/1050. https://eprint.iacr.org/2017/1050

[39] Salazar Cardozo, A. and Williamson, Z. (2018). EIP-1108: reduce alt_bn128 precompile gas costs. https://eips.ethereum.org/EIPS/eip-1108

[40] Wahrstätter, T. and Buterin, V. (2024). EIP-7623: increase calldata cost. https://eips.ethereum.org/EIPS/eip-7623

[41] Google (2025). Opening up "zero-knowledge proof" technology to promote privacy in age assurance. 3 July 2025. https://blog.google/technology/safety-security/opening-up-zero-knowledge-proof-technology-to-promote-privacy-in-age-assurance/

[42] Diamond, B. E. and Gruen, A. (2025). On the distribution of the distances of random words. IACR ePrint 2025/2010 (received 28 October 2025). https://eprint.iacr.org/2025/2010

[43] Ben-Sasson, E., Carmon, D., Haböck, U., Kopparty, S. and Saraf, S. (2025). On proximity gaps for Reed–Solomon codes. IACR ePrint 2025/2055. https://eprint.iacr.org/2025/2055

[44] Dao, Q., Kominers, S. D. and Thaler, J. (2026). Reed–Solomon codes beyond Johnson: efficient decoding and smaller cryptographic proofs. IACR ePrint 2026/2056 (revised 3 November 2026). https://eprint.iacr.org/2026/2056

[45] Jeronimo, F. G. (2026). Algorithmic list decoding at capacity and optimal proximity gaps for Reed–Solomon codes. ECCC TR26-169, 6 September 2026. https://eccc.weizmann.ac.il/report/2026/169

[46] Brakensiek, J., Chen, Y., Putterman, A., Zhang, Z. and Zheng, K. Z. (2026). Algorithmic list decoding of Reed–Solomon codes up to capacity in the low-rate regime. ECCC TR26-164, 4 September 2026 (revised 5 September). https://eccc.weizmann.ac.il/report/2026/164

[47] Quantum Zeitgeist (2026). AntChain open-sources zkDTVM virtual machine with post-quantum security. 6 December 2026 (reporting AntChain OpenLabs' release of 5 December 2026). https://quantumzeitgeist.com/virtual-machine-antchain-sources-zkdtvm-security/

[48] Odaily (2026). Ant Digital's zkDTVM tops EthProofs benchmark at 3.7 seconds. 30 April 2026. https://www.odaily.news/en/newsflash/478935

[49] Hagopian, I. (2025). Repricings for block proving, part 1. Ethereum Foundation zkEVM blog, 17 December 2025. https://zkevm.ethereum.foundation/blog/repricings-for-block-proving-part-1

[50] Gurkan, K. (2026). better.codes. zkSecurity blog, 14 September 2026. https://blog.zksecurity.xyz/posts/better-codes/

[51] Electric Coin Company (2018). Completion of the Sapling MPC. 14 August 2018. https://electriccoin.co/blog/completion-of-the-sapling-mpc (now redirects to zodl.com)

[52] Cambridge Centre for Alternative Finance (2026). *Ethereum After the Merge – A Change in Power: Evaluating the Post-Merge Environmental Footprint.* https://www.jbs.cam.ac.uk/faculty-research/centres/alternative-finance/publications/ethereum-after-the-merge-a-change-in-power/

---

*Proofs Without Disclosure, v0.2 draft, 9 December 2026. v0.2 applies the cold read and reference audit: Proposition 1 recalibrated with the December 2026 single-GPU result (4.29 s average), which reverses the late-2025 conclusion for ordinary blocks and leaves the worst case (W, forced inclusion, crash faults) as the binding question; energy compared with CCAF's 2026 measurement as well as CCRI's 2022 estimate; the 2025 disproof credited to Diamond–Gruen as well as Crites–Stewart; newer proven bounds (O(n) Johnson exceptional set, beyond-Johnson, capacity over prime fields) added, with an indicative O(n) variant in Proposition 2; the EIP-7623 floor described as a minimum; the better.codes gap updated; Sapling ceremony counts sourced; EIP-1108 and EIP-7623 authors and several references corrected; the Sign and Work summary corrected. Corrections will be made in place and logged in the series errata.*

*Corrected in place, 18 December 2026: a cross-reference to a list of seven questions in paper 1, which has no such list, removed with its labels. See the errata.*
