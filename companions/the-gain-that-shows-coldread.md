# Cold read: "The Gain That Shows" (C1 v0.1 draft)

Reviewer: fresh reader with no other context. Date: 15 December 2026.
Scope: cold read, derivation check, number audit, reference audit, opposing read.
Inputs: the paper; `code/three-lines/synth.py` and `output.txt`; G1 (`measures-that-hold.md`), S1 (`what-personhood-verifies.md`), G2 (`what-a-bot-is-for.md`) and `code/bot-complexity/output.txt`.

**Reproduction.** `cd /tmp && python3 -I .../synth.py` reproduces `output.txt` byte for byte (checked with `diff`). The run took about 5 s, not the "about 45 seconds" that Appendix A states.

---

## A. Cold read: where a reader would have to guess

1. **§2.1, "opportunity-values".** The definition is circular ("value units called opportunity-values"). Fix: "one opportunity-value is the largest payoff a single opportunity can give (payoffs are scaled to [0, 1])". Later, c, R and the C/(4c) rate are written in this unit, and §4.4 compares c with R, which is in dollars (S1). State the conversion every time R appears (§4.4 "C/(4R)", X4), and not only in §6.1.
2. **Prop. 2, C.** C is defined only inside Prop. 2, as (z_α+z_β)²s² for a fixed-sample test. Prop. 3, X3, X4, §7.1 and §8 reuse "C" as if it were one number. Table 3, however, uses a sequential test whose effective C is 2.6 to 5.6 (c × profit = 0.66 to 1.40 equals C/4). Fix: write C(α, β, s, test), give the value of C for each table, and say that C/(4c) with C ≈ 1.9 understates Table 3 by a factor of 1.4 to 3.
3. **Prop. 2, z_α and z_β.** "z denotes standard normal quantiles" does not say they are *upper* quantiles. Fix: "z_p is the upper-p standard normal quantile (z_0.01 = 2.326)". Do the same for z_q in Prop. 4, and explain Table 4's notation z₀.₀₁.
4. **Symbol clashes.**
   - *s* is the honest payoff SD in Prop. 2 and the drift per epoch in Prop. 5 and §4.6.
   - *u* is the payoff function u(Z) in Prop. 1 and the per-identity reward in Prop. 6.
   - *c* is the identity price here, but completeness in G1 (§2.1 imports G1's terms).
   - *R* is the rental ceiling here, but the payoff bound in G2 Prop. 4, which Prop. 1 restates with R = 1 without saying so.
   - *k* is the farm size here, but the k in "k of K" in §2.2.
   - *v* appears undefined in the Prop. 4 derivation (it should be v_h, or v_i per identity).

   Fix: rename (for example, s_d for drift, r for reward), and note R = 1 in Prop. 1.
5. **Prop. 6(a), g.** "Running costs g" does not say whether g is per identity or for the whole farm. If g is total, then "u > c + g whatever the number of identities" is false (the condition becomes k(u − c) > g). Fix: "running costs g per identity".
6. **Edge Δ with heterogeneity.** §2.1 defines the edge against "an honest person's" payoff. From §4.5 on, honest people differ. Fix: define Δ against the honest mean v_h, and say so in Prop. 4.
7. **"Excess" against "profit".** These are not distinguished. Table 3's "profit" is excess over the honest rate minus amortised identity cost. It is not the bot's total profit, which also includes v_h per opportunity. Fix: define both in §2.1.
8. **§4.2, C1 model.** The lognormal shape parameter (σ = 0.5) is not given. The payoff used is continuous (e^{−delay/12}), while C2–C6 use 0/1 payoffs. Fix: give σ = 0.5, and say that C2–C6 switch to a Bernoulli(0.177) payoff with the same mean.
9. **Table 5 headers.** The table does not say that "Agreement" is mean squared distance to consensus (lower is better), or that "AUC" means P(copier's shocked-epoch error > honest validator's), computed across runs with one honest validator per run. Fix: say both in the caption.
10. **Table 3, "Opportunities per identity".** This is the mean number of opportunities until a flag, with lifetimes capped at 2^24. Say so.
11. **Table 4.** Only the honest threshold is simulated. Bot power comes from a normal approximation with continuity correction (`c3()`). Say so in the caption and in Appendix A.
12. **Undefined acronyms and labels.**
    - Terms: AUC/ROC (first used in §2.2), commit-reveal, consensus, lag L (all before §4.6), GG18, GR14, MEV.
    - Series and companion labels: "P3/P4/P5" and "the series' seven questions" (§2.3); "series paper 4/21/23/40"; G2's "E3", "E5", "Table 3". These are used as evidence in Table 1, X9 and §6.1 without a one-line description.

    Fix: add these to §2.1 or describe them where they are first used.
13. **X5, "the only remedy that works on both".** It is unclear what "both" refers to (heavy-tailed error and honest variety?). Rewrite.
14. **§4.3, "the most excess it can extract before detection".** This is the excess before a 90%-power flag on a fixed-sample test, not an expected value. The 10 per cent of bots that survive keep extracting. Say "≈" and give the definition.

## B. Derivations and claims stated more widely than the evidence

1. **Prop. 1 (correct, but a condition is missing).** TV ≥ Δ via |E_P h − E_Q h| ≤ TV for h ∈ [0, 1] is right. So are BC ≤ √(1 − TV²) ≤ √(1 − Δ²) and error ≤ ½BC^n (BC multiplies over independent observations). One condition is missing: h(Z) = E[u | Z] must be the *same function* under the bot and person distributions. If the payoff depends on something hidden whose relation to Z differs between bots and people, the argument fails. Add it. Also: (i) the bound uses |Δ|, and C1 includes a bot with negative Δ; (ii) TV ≤ √(1 − BC²) is not in Kailath [8]. Cite Le Cam, or Tsybakov (2009, Lemma 2.3), for it.
2. **C1 status.** "Checked by exact numerical integration" is a Riemann sum on a 200,001-point log grid. Say "numerical integration". Claim table row 12 has the same wording.
3. **Prop. 2 (algebra correct).**
   - The algebra holds: s²(z_α + z_β)²/Δ² for n*, and max over Δ of Δ·min(T, C/Δ²) = √(CT) at Δ = √(C/T). The derivation assumes the bot's payoff variance equals s². For 0/1 payoffs it is p₁(1 − p₁), which is why n*Δ² drifts from 2.9 to 1.9 in Table 2. Say "for small Δ".
   - **Error: "A test that uses only that baseline is weaker."** For 0/1 payoffs, the one-sided threshold test on the mean is uniformly most powerful against every higher rate (Karlin–Rubin). On the payoff channel it is exactly as good as a test that knows the bot. It is weaker only than a test on the *full record*. G2 E4 shows how much weaker: for the r = 0.3, 4.5 s bot (Δ = 0.0235), the full-record bound reaches 1 per cent error in about 320 opportunities, while C/Δ² ≈ 3,400.
   - **Error: "holds, with a constant about twice as large" (§4.3).** Nothing in the output computes this. G2 Prop. 5's small-Δ excess is 2R²ln(1/(2ε))/Δ ≈ 7.8/Δ at ε = 1 per cent. That is about four times *larger* than Prop. 2's 1.9/Δ, and the two use different error criteria (a symmetric ε against α = 1 per cent, β = 10 per cent). Against the full-record optimum, the factor is about ten. Delete the factor or compute it.
4. **"Grows without bound" (§4.3, second consequence).** This holds only in the homogeneous model. Under Prop. 4, the paper's own result, per-opportunity excess tends to z_qσ, so extraction grows linearly in T at rate z_qσ. That is unbounded, but for a different reason, and no re-scoring removes it. State both.
5. **Prop. 3 (algebra correct).** π = Δ − cΔ²/C, Δ* = C/(2c), π* = C/(4c), n*(Δ*) = 4c²/C all check. Issues:
   - The feasibility rider matters. Output rows c = 1 and 3 hit the grid edge (Δ = 0.6, c × profit 0.54 and 1.24) and are silently dropped from Table 3. Say so.
   - Profit excludes the honest rate v_h, which the bot also earns. A bot at Δ = 0 earns v_h forever for one c. Say that π* is *excess* profit.
   - "Falls roughly as 1/c": the fitted slope over c = 10 to 1,000 is about c^−0.84 (0.066 to 0.0014). Say "about as c^−0.85 for this sequential test".
   - "A threshold that rises with the log of the number of checks": α_j halves at each checkpoint, so the z-threshold rises about as √j, that is √(log n). Correct the wording.
6. **Prop. 4 (correct for a normal skill distribution; the general form is a quantile).** The floor is the honest (1 − q) skill quantile minus v_h. That equals z_qσ only for normal skill. Give the general form, with z_qσ as the normal case.
   - "Nothing about longer observation will change that" and X5's "as far as *any* payoff test can tell" go further than the proposition. Prop. 4 covers a test on the *mean* payoff only. Tests on payoff timing, variance, autocorrelation, or co-movement with market conditions are payoff tests too, and are not covered. Narrow to "any test on mean payoff".
   - **The "10 to 15 per cent above" explanation is partly wrong.** The beta 99th-percentile excess over the mean, computed directly (4 million draws), is 0.0239, 0.0754 and 0.161 for σ = 0.01, 0.03 and 0.06: 3, 8 and 15 per cent above z₀.₀₁σ. The rest of the gap in Table 4 (0.026 against 0.0239 at σ = 0.01) comes from the 90%-power requirement at finite n, not from the tail. The observed gaps are 11 to 16 per cent, not 10 to 15.
7. **"max(z_qσ, C/(4c))" (§4.5, claim table row 19) is wrong.** The bot's options are not exclusive.
   - A bot can sit at the floor *and* add a rotating increment above it, so the achievable rate is about z_qσ + C_σ/(4c). C_σ is the effective constant for detecting excess above the floor (it differs from the homogeneous C, because the honest threshold also carries spread).
   - So "it does not rotate" and "raising the identity price changes nothing" (§6.1) do not follow. Identity price still controls the increment, and (see E.2) the number of floor-bots.
   - Fix: replace "max" with an additive bound, or show why rotation adds nothing.
8. **§6.1, misreading of Table 4.** "Earn about 0.07–0.08 … and never be flagged (Table 4, σ = 0.03)" is wrong. Table 4 entries are edges caught *with 90% probability*: at n = 100,000, an edge of 0.078 is flagged 90 per cent of the time. The never-flagged edge tends to the honest 99th percentile, about 0.075 for this beta. It is higher at small n, where the threshold is noisier. Fix the sentence.
9. **§6.1, "a cap at the honest 99th percentile … removes the excess above the floor, and that is the only rule that binds".** A bot that sits at the floor has no excess above it, so the cap binds on nothing. Against a floor-bot, no rule in the paper reduces per-identity extraction below z_qσ. This undermines §8 part 3 ("bots with an edge are stopped by caps"). Restate: caps bound per-identity excess at the floor level; they do not stop it.
10. **Prop. 5 (correct).** Honest error σ_o². Copier error d² + Ls² + σ_o²/N, from three independent terms. Condition d² + Ls² > σ_o²(1 − 1/N). All check. Issues:
    - "A shock … that it knows and the validators do not": the validators do *observe* the shocked truth with noise. Say "a shock the validators cannot anticipate".
    - Novelty: G1 Prop. 7's own discussion already lists the remedies "scoring against later ground truth rather than against peers, or tasks whose answers change by design". Prop. 5 formalises that remedy. Credit G1, and soften §9's claim that Prop. 5 is "not in any companion paper".
    - "Separates the two cleanly once the shock is about twice the observation noise" rests on two values of d (1 and 2). Say "at d = 2σ_o (AUC 1.00) but not at d = σ_o (0.58–0.77)".
11. **Prop. 6(b).** The ψ√t scaling is right for a scheduler whose events reach every account. Status "derived [G2]" is fair, but G2 E5 has only 120 pairs per cell, and G2 calls its small-ψ AUCs noisy. Carry that caveat into §6.1.
12. **Prop. 6(c) conflicts with S1 v0.3.**
    - The paper cites S1 v0.2. S1 is now v0.3 and adds **Prop. 7 (coordination cost)**. That result shows the cost of hiding a group is N·c(ρ*(N)): linear in N where shared components can be removed at a fixed price (funding paths, timing, infrastructure), and superlinear only under rising decorrelation costs.
    - S1 also argues (§4.9, conclusion 2) that **rented people directed by one operator still share the operator's component on the payoff action**. That directly contradicts 6(c)'s step "an identity with its own decision-maker … is, from the protocol's side, a rented person".
    - A software decision-maker with its own random schedule costs almost nothing, so "independence costs up to R" is at best an *upper* bound on hiding cost. D4, X6 and X7 use it as if it were a floor.
    - Fix: update the dependency to S1 v0.3, summarise S1 Prop. 7 in §2.2, reconcile 6(c) with it, and state 6(c) as "at most R, and as low as the fixed price of separate funding and exit paths".
13. **X1 and §8 part 1, "improves without bound".** This contradicts Table 1, row 5 ("capped by identity price and by honest variety") and Prop. 4. Under G1 §4.1's definition, the observational regime is Goodhart-asymptotic only when σ = 0 and identities cannot rotate freely. See E.1.
14. **§5 claim 3: "S1's Conjecture 1 … fails for payoff".** Prop. 4 shows that a capable bot that chooses Δ ≤ z_qσ is undetectable on payoff. Conjecture 1's erosion therefore also holds on the payoff channel, at the floor. Narrow to "fails for bots whose edge exceeds the honest skill floor".
15. **Abstract and §4.2, "on a public ledger that is usually inside what the protocol can see".** No evidence is offered for "usually" (§11 declines real data). Profit can be realised through centralised exchanges, other accounts or off-chain deals (§9 concedes this). Say "where the payoff is realised on the ledger", or cite measurements.
16. **§7.1, "streaming payouts, rolling re-scoring, per-identity caps, cluster discounting and planted tasks are all deployed somewhere today".** Only cluster discounting [16] and gold questions [21] are cited. Cite the others or delete.
17. **§2.2 G1(e).** It is summarised as "heavy-tailed *or adversarial* error makes outcomes worse … (Prop. 5, established and simulated)". G1 Prop. 5 is the Gaussian result (derived). The heavy-tail result is established from [11]. G1 explicitly calls the adversarial case "a heuristic rather than a result". Correct the statuses.
18. **§2.2 G2(d).** "The best detector's error falls as ½(1 − Δ²)^{n/2}": G2 states this as an upper bound ("at most"). Say "is at most".

## C. Number audit

All figures in Tables 2–5, C1 and C4 match `output.txt` after rounding. Mismatches and inaccurate characterisations:

1. **Table 2, last row, and §4.3 "computes n* exactly with binomial tails".** In `n_needed`, any case whose normal estimate exceeds 20,000 uses the normal approximation. So Δ = 0.005 (n* = 76,439) is approximate, not exact. Appendix A says so; the body does not. Fix the body text.
2. **C4 (§4.3), "with the same exact test".** For T = 100,000 and 1,000,000 the worst edge needs n* > 20,000, so those rows use the normal approximation. Same fix.
3. **§4.3, "within 6 per cent of √(C·T)".** The check holds (0.6, 2.4, 1.5, 1.6 and 5.7 per cent). It is near-circular, because C is read off at the chosen edge. Say so.
4. **§4.5, "10 to 15 per cent above z_q·σ".** The output gives 13, 11 and 16 per cent (0.026/0.023, 0.078/0.070, 0.162/0.140). The stated cause is only partly right (B.6).
5. **§2.2 G2(b), 0.80 and 0.39.** These match G2's *text* (Table 2) but not G2's `output.txt`, which gives ρ(S_mi, K) = 0.81, ρ(S_int, K) = 0.83 and ρ(D, K) = 0.47 (and 187, not 184, sensing bots). The fault lies in G2, but this paper inherits it. Flag it for G2's cold read, and quote the output values or mark them [G2].
6. **X9, "evaded by any bot slower than about 3 seconds".** This matches G2's text. G2's output shows the reliability-0.3 bot at 9 s still caught 5 per cent (text: 10 per cent), and G2's Table 3 differs slightly from its output (0.916 against 0.913; 50 against 45 per cent). These are G2-side discrepancies; recheck at G2 v0.2.
7. **§6.1, "about $30 each (S1's figure for a credential bundle)".** §2.2 attributes $30 to a *biometric credential* (May 2023 [26]); bundles are $20–$100 [25]. Fix: "S1's figure for a biometric credential, also the low end of document bundles".
8. **§6.1, "about 0.027 per opportunity (Table 3)".** Table 3 assumes homogeneous honest earners (σ = 0). The example assumes σ = 0.03, so the figure does not transfer. Flag it as illustrative or recompute.
9. **Appendix A, "about 45 seconds".** The measured runtime is about 5 s.
10. **Code labels.** In `synth.py` the section banners say "C3 … (Prop. 3)", "C4 … (Prop. 4)" and "C6 … (Prop. 4)". The paper maps C3 to Prop. 4, C4 to Prop. 2(b) and C6 to Prop. 3. The module docstring also omits C6 and numbers the heterogeneity floor as Prop. 3. Align the labels (code edit for the author).
11. **D3 "1 per cent or so" against C6's 0.6 per cent.** Both are fine; no action needed.
12. **G2 E5 (ψ = 0.01, 7 days, AUC 0.89), the Gitcoin "one in six" (13.7/77.9 = 17.6 per cent, S1 §4.7), the $20–$100 and $30 prices.** All match their sources.

## D. Reference audit

Verified by fetching the source or a reliable index, unless marked otherwise. Crossref, arXiv, ACM, INFORMS and SSRN pages could not be reached directly from this session; for these I used indexes or mirrors.

1. **[1] Douceur 2002, LNCS 2429, DOI 10.1007/3-540-45748-8_24.** Consistent with standard records. Not fetched.
2. **[2] Goodhart 1975/1984.** Details are consistent with standard records (ch. 4 of *Monetary Theory and Practice*). Not fetched.
3. **[3] Manheim and Garrabrant, arXiv:1803.04585.** Correct. "Of which the adversarial one dominates where participants are paid to find gaps" is the paper's reading, not a claim of [3]. Mark it as interpretation.
4. **[4] Taylor 2016, AAAI-16 workshop.** Correct. The URL is the MIRI blog post (2015); acceptable.
5. **[5] Katz and Lindell, 3rd ed., CRC 2020.** Correct.
6. **[6] Sadasivan et al. 2023, Theorem 1.** Authors and bound are correct (AUROC ≤ ½ + TV − TV²/2).
7. **[7] Axelsson 2000, TISSEC 3(3) 186–205.** Correct.
8. **[8] Kailath 1967, IEEE Trans. Commun. Technol. 15(1) 52–60.** Verified (index record). Two issues: it is a paper, not a "survey" (§3.2); and it is not a source for TV ≤ √(1 − BC²) (B.1).
9. **[9] Hoeffding 1963, JASA 58(301) 13–30.** Correct.
10. **[10] Wald 1945, Ann. Math. Statist. 16(2) 117–186, DOI 10.1214/aoms/1177731118.** The DOI resolves to Project Euclid euclid.aoms/1177731118; the details are correct. Calling the SPRT "the optimal way" (§3.2) relies on Wald and Wolfowitz (1948), not [10]. Cite it or say "an efficient way".
11. **[11] Ashby 1956.** Correct.
12. **[12] Cao, Yang, Yu and Palow, CCS 2014 (SynchroTrap).** Verified from the PDF: "more than two million malicious accounts and 1156 large attack campaigns within one month"; "deployed … in five applications at Facebook and Instagram"; precision "higher than 99%"; pairwise similarity over a period T_p "e.g. a week". The paper's description is accurate.
13. **[13] Beutel et al., WWW 2013, DOI 10.1145/2488388.2488400.** Correct.
14. **[14] Cresci 2020, CACM 63(10) 72–83, DOI 10.1145/3409116.** The DOI and quotes are verified against the arXiv version: "forced bot developers to put in place sophisticated countermeasures", "vicious circle", "targeting groups of accounts as a whole", "spotting suspiciously coordinated and synchronized behaviors". Volume, issue and pages agree with the standard record, but the ACM page could not be fetched; the arXiv copy carries a placeholder "Vol. 1, No. 1". Minor: the quoted phrase in the text is "targeting groups of accounts as a whole, rather than individual accounts"; only the first part could be confirmed verbatim.
15. **[15] Varol et al., ICWSM 2017, 9–15 per cent.** Correct.
16. **[16] Miller, Weyl and Erichsen, "Beyond Collusion Resistance: Leveraging Social Information for Plural Funding and Voting", SSRN 4311507.** Title, authors and SSRN id are correct. The year is December 2022 per summaries; RadicalxChange's post about it is dated 12 January 2023. "(2022)" is acceptable. Gitcoin blog: verified, "With the introduction of Cluster-Matching QF during GG18 …", donors with similar donation profiles placed "under the same square root". §3.4's GG18 sentence should carry the citation [16] inline.
17. **[17] Buterin, Hitzig and Weyl, Management Science 65(11) 5171–5187, DOI 10.1287/mnsc.2019.3337.** Volume, issue and pages verified via RePEc (v65 i11 p5171–5187). The DOI is consistent; the INFORMS page was not reachable.
18. **[18] Arbitrum Foundation, sybil-detection repo.** Exists. The README describes graph 1 (all transfers with msg.value), graph 2 (funder = first ether transfer, sweep = last ether transfer), strongly and weakly connected components, and Louvain communities. The description is accurate. Unconfirmed: the README I fetched contained no code. Check whether the repo holds code before keeping "methodology and code" in the reference title.
19. **[19] Adler, Hitzig, Jain et al. 2024, arXiv:2408.07892.** Correct.
20. **[20] Shnayder, Agarwal, Frongillo and Parkes, EC 2016.** Correct. The result is stronger than stated: truthful reporting is at least as good as *any* strategy and strictly better than uninformed ones. The paper's "at least as good as any strategy that ignores the participant's own signal" understates it.
21. **[21] Oleson et al. 2011, "Programmatic gold", HCOMP 2011 (AAAI workshop).** Authors and venue are consistent with standard records. The dblp page was blocked.
22. **[22] Daian, Goldfeder, Kell, Li, Zhao, Bentov, Breidenbach and Juels, IEEE S&P 2020, arXiv:1904.05234.** The author list and order are correct, as is "miner extractable value".
23. **[23] Kleinberg and Raghavan, EC 2019, arXiv:1807.05307.** Correct.
24. **[24] Holmström and Milgrom 1991, JLEO 7 special issue 24–52.** Correct.
25. **[25] Liang, Biometric Update, 8 January 2026.** Verified. The exact headline puts the phrase in quotation marks: "Dark web identity trading in cheap 'full identity packs' undermine biometric security". Prices are $45–$100 (US), $30–$35 (UK) and $20–$30 (AU/RU/FR), so "$20–$100 by country" is right. The underlying survey is AMLTRIX; S1 credits it, and this paper might too.
26. **[26] The Block, 18 May 2023.** Verified headline and date. The author is Ryan Weeks; add the byline. The figure is "as little as $30" for iris-scan credentials. The paper's "about $30" should read "as little as $30".
27. **[27] Gitcoin GR14 governance brief, 1 July 2022.** Verified: 35.8 per cent of users flagged and incidence 22.1 ± 3 per cent, so honest false positives were at least 17.6 per cent at the central estimate (about one in six).
28. **[28] Bittensor docs, commit-reveal-weights-enabled.** Verified. The page reads "so weight-copying validators cannot free-ride on others' scoring work by mirroring their submissions in the same epoch", and the paper's quoted fragment matches it verbatim.

No reference is fabricated. The corrections needed are minor: [26] wording and byline, the [18] "code" claim, the [8]/[10] attributions, and the [16] inline citation for GG18.

## E. Opposing read

Strongest case against the central conclusions, not answered in §9:

1. **The "observational asymptote" is, by the paper's own Props. 3–4, a cap, not an asymptote.**
   - G1 §4.1 defines Goodhart-asymptotic as advantage (or shortfall) → 0 as the resource grows.
   - Here, the attacker chooses Δ. With any honest spread σ > 0, its undetected excess per opportunity tends to z_qσ, not to zero, however long the protocol watches (Prop. 4). With free rotation it adds about C/(4c) on top.
   - So the observational regime has the same structure as uniqueness: it improves with spending up to a ceiling set outside the protocol (honest skill variety here, the rental market there).
   - Table 1, row 5 already says "capped". X1, §8 part 1 and the abstract headline ("two asymptotes … improves without bound") do not.
   - Unless honest payoffs are nearly homogeneous, which §10 lists as untested, the honest statement is: "one asymptote (cryptographic) and several caps, one of which (honest variety) is new".
   - §9's "restatement" objection is a different point, and its baseline-drift answer makes this one *worse* (a drifting baseline raises the floor).
2. **"Bots and farms need different defences" collapses for the realistic attacker: a farm of floor-bots.**
   - An operator runs k identities, each a bot at edge just below z_qσ. No identity is flagged (Prop. 4), and none exceeds the honest-quantile cap (D5), so the cap binds on nothing (B.9).
   - Total extraction is k·(v_h + z_qσ) per opportunity. The only things limiting k are identity price c against per-identity lifetime earnings, and joint detection, which is the farm defence.
   - So identity price, which X6 calls "almost useless" against bots, is in fact the main limit on aggregate bot extraction. The per-account cap that the paper presents as the bot defence does nothing to this attacker.
   - §6.1's separation (the bot stopped by the cap, the farm by price and clustering) holds only because each attacker is given one strategy.
   - Fix: analyse the joint strategy (edge per identity × number of identities). Restate X6 and D4/D5: identity price limits the *number* of floor-level extractors, caps limit per-identity excess above the floor, and only joint detection bites below it.
3. **A secondary point.** "Identity price buys a rate, not a wall" is per identity and in excess terms. When the reward is per identity (airdrops, points), a bot at Δ = 0 earns the full per-identity reward, so the wall question is u against c, exactly the farm condition. The "rate" framing matters only where the payoff is per opportunity. State that scope in X4.

---

## Most serious issues (summary)

1. Combining Props. 3–4 as max(z_qσ, C/(4c)) is wrong. The options add, so "it does not rotate / identity price changes nothing" (§4.5, §6.1) does not follow.
2. §6.1 misreads Table 4 (90%-power edges, not never-flagged edges). Its claim that the cap "removes the excess above the floor" is empty for a bot sitting at the floor. Caps do not stop edge-bearing bots (§8 part 3).
3. X1's "two asymptotes / improves without bound" contradicts Prop. 4 and Table 1. The observational regime is capped by honest variety.
4. Prop. 6(c) cites S1 v0.2. S1 v0.3 Prop. 7 gives linear-to-superlinear hiding costs and argues that rented people still share the operator's component. This conflicts with "independence costs up to R", which is in any case an upper bound used as a floor.
5. The claim that the baseline-only test is weaker, "with a constant about twice as large", is unsupported. For 0/1 payoffs the test is UMP; against G2 Prop. 5 the constant is about four times smaller; against the full-record optimum it is about ten times larger.
6. Prop. 5's novelty claim overlooks G1 Prop. 7's own listed remedy.
7. Minor: "exact" figures that use normal approximations; G2 correlation values that differ from G2's output; the $30 attribution; symbol clashes (s, u, c, R, k).
