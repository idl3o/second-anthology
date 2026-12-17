---
title: "Public Money on Public Ledgers"
subtitle: "Central bank digital currencies, tokenised deposits and stablecoins compared on privacy, disintermediation and control"
series: "Second Anthology, Part II: Money and Value"
paper: 9
version: "v0.2"
date: 2026-12-09
status: "draft"
license: "CC BY 4.0"
---

# Public Money on Public Ledgers

*Second Anthology, Paper 9 · v0.2 · 9 December 2026*

## Abstract

Three kinds of digital money compete to carry the payments of the coming decade. Central bank digital currencies (CBDCs) are claims on the central bank, tokenised deposits are claims on a commercial bank, and stablecoins are claims on a non-bank issuer that holds reserves. This paper compares them on the three questions that public debate keeps returning to: who can see a payment, how much money leaves the banks, and who can stop a payment. It maps eighteen live, piloted, proposed, stopped or banned arrangements as of December 2026 and builds two models. Four results follow. First, the map splits cleanly. No arrangement anywhere puts a central bank's liability on a public, permissionless ledger. Every retail arrangement on such a ledger is privately issued, by a non-bank or a commercial bank; its payments are visible to anyone and its issuer can freeze balances. Every retail CBDC whose design has been published caps how much a person may hold, and China's, the largest, has become a liability of the banks that hold it. Public ledgers carry private money, and public money avoids public ledgers. Second, deposits leave the banking system only to the extent that the backing of the new money ends up as a liability of the central bank, or is bought with the banks' own liquid assets. A stablecoin whose reserves sit in banks keeps the deposits in the system. Third, it does not keep the banks' liquidity. Under the Basel liquidity rule, moving a euro from a stable retail deposit into a CBDC and moving it into a stablecoin whose reserves are held as bank deposits cost the banking system exactly the same liquidity headroom, 95 cents per euro. Only a tokenised deposit held by the same retail customer costs nothing. The label on the money matters less than where its backing sits. Fourth, a holding-limit model calibrated to the European Central Bank's 2025 stress scenario (€699 billion at a €3,000 limit) finds that the €5,000 to €10,000 range EU finance ministers discussed in 2025 would put about €1.0 to €1.6 trillion, 12 to 19 per cent of retail sight deposits, within reach of a full run. That is 1.4 to 2.3 times the scenario the ECB tested and found manageable. The paper's synthesis is that the old question of public against private money has been overtaken by a narrower and more useful one: which balance sheet ends up holding the backing, and who controls the ledger it moves on.

## Plain-language summary

Governments, banks and crypto firms all want to issue digital money. A central bank can issue it directly to the public, which is what a "digital euro" or "digital pound" would be. A bank can put its ordinary deposits on a blockchain, which is a "tokenised deposit". Or a private company can issue a "stablecoin" backed by safe assets, like USDT or USDC. This paper compares the three. It finds that, so far, no central bank has put its money on an open public blockchain; the only money on those blockchains is private, its payments are visible to anyone, and its issuers can freeze it. Central banks that are planning digital money all cap how much a person can hold, to protect banks. The paper then shows that what really matters for banks is not who issues the new money but where the money that backs it ends up. If people move savings into a stablecoin whose reserves sit in banks, the banks keep the deposits, but those deposits become the kind that can leave overnight, which costs the banks as much safety margin as if the money had gone to the central bank. Finally, it estimates that the higher holding limits European ministers discussed would expose about one and a half to two and a third times as much money to a run as the scenario the ECB checked.

---

## 1. The question

For most of the last century, ordinary people have held two kinds of money. Cash is a claim on the central bank. Bank deposits are claims on commercial banks. Payments between people move bank deposits, and banks settle with each other in central bank money that the public cannot hold. This two-tier arrangement survived the arrival of cards, online banking and instant payments, because each was a new way to move the same deposits.

Digital ledgers raise the possibility of changing the arrangement itself. A central bank could give the public a digital claim on itself, which would be a retail CBDC. A bank could issue its deposits as tokens that move on a shared ledger, which would be a tokenised deposit. A non-bank could issue tokens backed one-for-one by safe assets and let them circulate freely, which would be a stablecoin. Brunnermeier, James and Landau set out the stakes in 2019: digital currencies could unbundle the functions of money, tie users to platforms, and let foreign or private currencies displace domestic ones in countries with weak institutions [1].

Seven years later the field has sorted itself in ways few predicted. China has turned its CBDC into a bank deposit in all but name: since January 2026 e-CNY balances are liabilities of the bank or payment firm that holds them, and banks pay interest on them [9][32]. Brazil has shut down the blockchain infrastructure of its digital real project [23]. The United States barred federal agencies from working on a retail CBDC by executive order in January 2025 [21] and, in July 2026, after the House had passed a standalone ban in 2025 [22], barred the Federal Reserve from issuing one by statute [31], while the stablecoin market, mostly dollar-denominated and almost all on public blockchains, stood at about $286 billion at the end of November 2026 (paper 6). The European Union is negotiating a digital euro law whose central political fight is over a number: how much each person may hold [16][35].

This paper asks: **when money moves onto digital ledgers, who can see a payment, how much money leaves the banks, and who can stop a payment, and how do the answers depend on whether the issuer is a central bank, a commercial bank or a non-bank?**

## 2. Background

### 2.1 Three liabilities

The useful way to classify digital money is by whose liability it is.

A **CBDC** is a direct claim on the central bank. It carries no credit risk. Whether it is held in an account at the central bank or in a wallet run by an intermediary, the central bank owes the holder.

A **tokenised deposit** is a claim on a commercial bank, recorded as a token rather than an entry in the bank's own ledger. It is a deposit in law, with whatever deposit insurance and regulation applies, and settles between banks in central bank money [4].

A **stablecoin** is a claim on a non-bank issuer that holds reserves, typically short government bills, repurchase agreements and bank deposits. Under the 2024–2026 rules in the European Union, United States and United Kingdom, reserves must be full and safe, redemption must be at par, and issuers may not pay interest (paper 6).

### 2.2 Three questions

Debate over these forms turns on three questions.

**Privacy.** Who can see a payment, beyond the two parties? On a public blockchain, anyone can. In a bank or card system, the intermediaries can, and law enforcement with a warrant. In a CBDC system it depends on the design: the central bank, the intermediary, both or neither.

**Disintermediation.** How much money leaves the banks when people adopt the new form? Banks fund loans with deposits. If deposits move into a CBDC, banks must replace that funding, perhaps at higher cost, and in a panic the CBDC offers a safe place to run to.

**Control.** Who can stop, reverse or attach conditions to a payment? Issuers of stablecoins can freeze balances at an address. Central banks and intermediaries in a CBDC system can block wallets. Programmable money lets the issuer or a sponsor restrict where and when funds can be spent.

### 2.3 Terms

*Public permissionless ledger*: a blockchain anyone can read and write to, such as Ethereum or Tron. *Permissioned ledger*: a distributed ledger whose nodes are chosen by an operator. *Centralised*: a conventional database run by one operator. *Holding limit*: a cap on the balance one person may hold. *HQLA*: high-quality liquid assets, which banks hold against expected outflows. *LCR*: liquidity coverage ratio, HQLA divided by the outflows expected over 30 days of stress [28]. *Run-off rate*: the share of a funding source the LCR assumes leaves in that stress. *Headroom*: HQLA minus expected net outflows.

## 3. State of the art

### 3.1 Theory

The economics of CBDC has a clear core. Fernández-Villaverde, Sanches, Schilling and Uhlig showed that a CBDC can replicate what private banks achieve in normal times, but that in a panic it is a safer place for deposits, so depositors anticipate this and the central bank becomes a deposit monopolist, crowding out the maturity transformation banks perform [3]. Keister and Sanches showed that the effect on welfare depends on what banks do with their market power: a CBDC raises the rate banks must pay on deposits, which crowds out some lending but improves the efficiency of exchange; the best design can be interest-bearing or not depending on how competitive deposit markets are [2]. Both papers make disintermediation the central cost of a CBDC and its safety in a run the main reason for worry.

Garratt and Shin framed the comparison between stablecoins and tokenised deposits around the "singleness" of money, the property that all forms of money in a currency trade at par with one another. Stablecoins circulate as bearer instruments and can trade away from par; tokenised deposits settle in central bank money and so preserve singleness [4]. The Bank for International Settlements extended this in 2025 into three tests (singleness, elasticity and integrity) that stablecoins fail [5], and in 2026 argued that stablecoin designs "resemble exchange-traded fund (ETF) shares rather than a means of payment", with a market of about $320 billion at the end of May 2026, 99.4 per cent pegged to the dollar [6].

### 3.2 Evidence on disintermediation

Central banks have run their own numbers. The ECB's closing report on its preparation phase (30 October 2025) found that holding limits up to €3,000 per person would not harm euro-area financial stability even in a conservative crisis scenario [13]. Its simulation, reported by Reuters on 10 October 2025, put outflows in a bank-run scenario with a €3,000 limit at €699 billion, about 8.2 per cent of retail sight deposits, with 13 of 2,025 banks depleting their liquidity buffer; in a "business as usual" scenario, just over €100 billion would leave [14]. The Bank of England's Financial Stability Paper 53 (November 2025) modelled limits of £5,000 to £20,000 for both a digital pound and systemic stablecoins under severe stress: the share of firms falling below a 100 per cent LCR rose from 4 per cent with no new digital money to 9, 10 and 12 per cent at £5,000, £10,000 and £20,000, and to 21 per cent with no limits [20].

For stablecoins, Wang's Federal Reserve note of December 2025 sets out how the effect on banks depends on where issuers hold reserves: deposits at banks keep total deposits but shift them from insured retail to uninsured wholesale; bills and repo may drain deposits depending on whether the proceeds are redeposited; and a Federal Reserve account for issuers would be the "maximum degree of bank disintermediation" [27]. Issuers differ widely: bank deposits were about 13 per cent of Circle's reserves, near zero at Tether's [27].

### 3.3 The landscape

The Atlantic Council's tracker (last updated May 2026) counts 146 countries and currency unions exploring a CBDC, 77 in an advanced phase, 41 pilot projects, and three launched retail CBDCs, in the Bahamas, Jamaica and Nigeria [7]. It notes that Canada, Australia and Norway have deprioritised retail CBDCs [7].

### 3.4 The gap

The literature compares the three forms mostly in principle. What it lacks is a single map of the arrangements actually running in 2026, coded on the same dimensions, and a single accounting of disintermediation that treats CBDCs and stablecoins with the same tools. The central banks' stress tests examine CBDC holding limits; the Fed note examines stablecoin reserves. Nobody has run the same liquidity calculation through both, to see whether they differ. This paper does.

## 4. Investigation

### 4.1 Method

All calculations are in `code/09-public-money/pubmoney.py`, with output in `output.txt`. The script is deterministic. It has three parts: the design-space map (§4.2), the holding-limit model (§4.4), and the backing accounting (§4.3). Inputs are published figures, each cited. The coding of each arrangement is the author's, from the sources in Table 1; §7 discusses where the coding is a judgement.

### 4.2 The map

Table 1 codes eighteen arrangements on six dimensions: whose liability it is, what ledger it runs on, who may hold it, whether there is a holding limit, who beyond the parties can see a payment, and who can stop one.

| Arrangement | Liability | Ledger | Holders | Holding limit | Who sees a payment | Who can stop it | Status, Dec 2026 |
|---|---|---|---|---|---|---|---|
| Sand Dollar (Bahamas) | central bank | centralised | retail | yes (tiers: B$500 / B$8,000) [8] | central bank and intermediary | intermediary | live since Oct 2020 [8] |
| eNaira (Nigeria) | central bank | permissioned | retail | yes (tiers) | central bank and intermediary | intermediary | live [7] |
| JAM-DEX (Jamaica) | central bank | centralised | retail | yes (tiers) | central bank and intermediary | intermediary | live [7] |
| e-CNY (China) | commercial bank or payment firm since 1 Jan 2026 [32] | centralised | retail | for lower verification tiers (¥10,000 phone-only; ¥500,000 ID-verified) [10] | central bank ("managed anonymity") and intermediary | intermediary | pilot; interest-bearing, deposit-insured from 1 Jan 2026 [9] |
| e-rupee-R (India) | central bank | permissioned | retail | none published [12] | central bank and intermediary | intermediary; programmable conditions [12] | pilot; ₹1,016 crore, 6m users (Mar 2025) [11] |
| Digital euro | central bank | centralised | retail | yes; Parliament agreed the level be set in 2028 [36] | intermediary; ECB pseudonymised; offline cash-like [13][17] | intermediary | in trilogue; pilot H2 2027 [15]; 2029 issuance needed a 2026 law, and the ECB has warned of delay [13][37] |
| Digital pound | central bank | centralised | retail | yes, £5,000–£20,000 modelled [20] | intermediary | intermediary | design phase through 2026 [19] |
| US retail CBDC | — | — | — | — | — | — | barred by executive order, Jan 2025 [21], and by statute, Jul 2026 [31] |
| Drex (Brazil) | central bank and banks | permissioned (EVM on Besu) | wholesale | — | — | — | blockchain shut down Nov 2025 [23] |
| mBridge | central banks | permissioned | wholesale | — | participating central banks | central banks | live; BIS left 2024, Saudi Arabia left Sep 2026 [24] |
| Project Agorá | central banks and banks | permissioned | wholesale | — | participants | participants | prototype done May 2026; real-value testing next [25] |
| JPM Coin (JPMD) | commercial bank | public (Base, Ethereum) | institutional | — | public | issuer | live; Base Nov 2025, Ethereum Oct 2026 [26] |
| USDT | non-bank | public | anyone | none | public | issuer (≈$3.29bn frozen, 2023–25) [29] | live; ~$174bn (paper 6) |
| USDC | non-bank | public | anyone | none | public | issuer (≈$109m frozen, 2023–25) [29] | live; ~$69bn (paper 6) |
| MiCA e-money token (non-bank issuers) | non-bank | public | anyone | none | public | issuer | live since Jun 2024 (paper 6) |
| SoFiUSD | commercial bank (SoFi Bank) | public (Ethereum) | anyone with a SoFi account | none | public | issuer | live; open to all members May 2026 [33] |
| EURI | commercial bank (Banking Circle), MiCA e-money token | public | anyone | none | public | issuer | live [34] |
| UK systemic stablecoin | non-bank | public | anyone | no individual cap; £40bn per coin (paper 6) | public | issuer | regime set Jun 2026 (paper 6) |

*Table 1. Eighteen arrangements, coded as of 9 December 2026. "Who sees" and "who can stop" are coded from published design documents and are the author's reading; for live public-chain tokens they follow from the ledger and the issuer's contract.*

Counting across the sixteen arrangements that are not stopped or banned (output §1):

**Observation 1 (measured from the coding).** *No arrangement puts a central bank's liability on a public permissionless ledger. All six retail arrangements on such ledgers are privately issued, four by non-banks and two by commercial banks; in each, any payment is visible to anyone who looks, and the issuer can freeze balances. Every retail central-bank money whose design states a policy (five of six; India's has published none) has or plans a holding limit.*

The pattern holds in both directions. Public ledgers are where private money lives. Public money, where it exists, lives on ledgers its issuer controls, behind intermediaries, and is capped. Commercial banks have begun to issue on public ledgers too: JPMorgan for institutional clients [26], SoFi Bank and Banking Circle for anyone [33][34]. Their tokens are as visible and as freezable as the non-banks'.

The privacy picture is inverted from what the rhetoric suggests. The money most often described as free from state control, stablecoins on public chains, is the most visible: every transfer is public, and analysis firms can link addresses to people (paper 24). It is also freezable at the issuer's discretion, which Tether did to about $3.29 billion across 7,268 addresses between 2023 and 2025 [29]. The money most feared as a surveillance tool, the CBDC, is, in the two most developed Western designs, the most legally constrained: the European Parliament's committee text requires privacy by design and bars the ECB from holding personal identification data, and offline payments would be cash-like [13][17]. China's design is different, with "managed anonymity" under which the central bank can see more [10]. The United States has barred a retail CBDC outright on surveillance grounds [21][31], while enacting a regime for private stablecoins whose payments are public by construction (paper 6).

A second pattern is convergence. China's e-CNY is now a liability of the commercial bank or payment firm that holds it, pays interest through banks and carries deposit insurance [9][32]: it has become, in effect, a tokenised deposit under a central-bank brand. Brazil shut down the shared blockchain of its wholesale project; an anonymous participant told Forbes Brasil the architecture had been judged insecure and too costly, and the central bank had not commented [23]. The wholesale projects that continue, mBridge and Agorá, are permissioned and run by central banks and banks [24][25]. Retail public money is converging on a bank-mediated, capped, permissioned form; the public blockchains carry tokens issued by private firms.

### 4.3 Where the backing sits

The central bank stress tests measure deposits lost to a CBDC. The question for any digital money is subtler: where does the money that backs it end up? Consider a household that moves €X out of a bank deposit into a new digital form. The issuer of the new form now holds €X and must place it somewhere: at the central bank, in a bank, or in government bills bought from someone.

**Proposition 1 (derived; accounting).** *Aggregate commercial-bank deposits fall by X·(κ + β), where κ is the share of the backing that ends as a liability of the central bank (a CBDC, or an issuer's account at the central bank) and β is the share invested in assets bought from banks. A stablecoin whose reserves are held as bank deposits, or invested in bills bought from non-banks who keep the proceeds in banks, leaves aggregate deposits unchanged.*

The proof is double-entry. Deposits are destroyed only when a bank pays out of its reserves at the central bank, which happens when the money's final holder is the central bank or when a bank sells an asset and the buyer's deposit is extinguished. In every other path, the deposit changes owner: from the household to the issuer, or to whoever sold the issuer its bills. Two cases need care. Bills bought at primary issuance, whose proceeds go to the Treasury's account at the central bank, count in κ. Reverse repo with a bank counterparty extinguishes the issuer's deposit and counts in β, while a placement at a central-bank reverse repo facility counts in κ. This is the same structure as Wang's back-of-envelope rule, in which the net drain is the share not recycled into banks [27]; the proposition states it as an identity.

Proposition 1 seems to favour stablecoins. Proposition 2 shows that it does not, because what matters to a bank is not only how many deposits it has but whose they are.

**Proposition 2 (derived).** *Let the household's deposit carry the LCR run-off rate r_R (5 per cent for stable retail deposits [28]). Moving €X into the new form changes the banking system's liquidity headroom (HQLA minus expected net outflows) by*

*ΔH = −X·(κ + β) + X·r_R − X·(δ·r_F + ν·r_W + φ·r_F),*

*where δ is the share held by the issuer as bank deposits, ν and φ are the shares invested in bills bought from non-financial and financial sellers who redeposit the proceeds, r_W = 40 per cent is the run-off rate for non-financial wholesale deposits and r_F = 100 per cent for deposits of financial institutions [28]. Because r_F = 100 per cent, a CBDC (κ = 1) and a stablecoin whose reserves are all bank deposits (δ = 1) cost exactly the same: ΔH = −X·(1 − r_R).*

The proof is substitution. A CBDC takes €X of reserves (HQLA) out of the banks and removes a deposit that required r_R·X of cover: net −X(1 − r_R). A deposit-backed stablecoin leaves the reserves in place but turns a deposit needing r_R of cover into one needing r_F = 100 per cent: net −X(r_F − r_R) = −X(1 − r_R).

The equivalence holds before the central bank responds, and the responses differ. A central bank can replace reserves drained by a CBDC, for instance by lending to banks against collateral that is not itself HQLA, and so restore headroom; it has no comparable tool against the reclassification of a deposit as financial-sector funding. The 5 per cent rate applies only to fully insured relationship deposits [28]; for less stable retail deposits (10 per cent or more) both paths cost 90 cents per euro (output §3). The 75 per cent cap on inflows does not bind on any path in Table 2, and reserves placed as term deposits of more than 30 days would carry no 30-day outflow.

Table 2 shows the headroom lost per €100 moved from stable retail deposits (output §3).

| Where the backing goes | Deposits | HQLA | Expected outflows | Headroom |
|---|---|---|---|---|
| Unremunerated CBDC | −100 | −100 | −5 | **−95** |
| Tokenised deposit, held by the same retail customer | 0 | 0 | 0 | **0** |
| Stablecoin, all reserves as bank deposits | 0 | 0 | +95 | **−95** |
| MiCA significant e-money token (60% deposits per draft EBA standard, paper 6; 40% bills from financial sellers) | 0 | 0 | +95 | **−95** |
| MiCA significant e-money token (60% deposits, 40% bills from non-financial sellers) | 0 | 0 | +71 | **−71** |
| UK systemic stablecoin (30% at Bank of England, 70% gilts bought from banks) | −100 | −100 | −5 | **−95** |
| UK systemic stablecoin (30% at Bank of England, 70% gilts from non-financial sellers) | −30 | −30 | +23 | **−53** |
| USDC-like (13% deposits, 87% bills and repo with financial counterparties) | 0 | 0 | +95 | **−95** |
| USDC-like (13% deposits, 87% reverse repo with banks) | −87 | −87 | +8 | **−95** |
| Bill-backed, bills bought from non-financial sellers | 0 | 0 | +35 | **−35** |

*Table 2. Liquidity headroom lost per €100 moved from stable retail deposits. In the reverse-repo row the bank's pledged Level 1 collateral leaves HQLA and secured funding against it carries no run-off. The MiCA and UK shares are those described in paper 6; the USDC share is from [27]. Where bills come from depends on market conditions; the rows bracket it.*

Three readings follow.

First, **the label does not decide the outcome**. A CBDC, a fully deposit-backed stablecoin, a MiCA-compliant e-money token and a UK systemic stablecoin can all cost the banks 95 cents of liquidity headroom per euro. The CBDC does it by draining reserves; the stablecoins do it by turning sticky retail deposits into flighty financial ones. The debate that treats CBDCs as a threat to banks and stablecoins as benign, or the reverse, is arguing about a distinction that the liquidity rule does not see.

Second, **the only form that costs nothing is a tokenised deposit kept by its retail owner**. That is the BIS's preferred direction [4][6], and the table shows the liquidity reason for it. But a tokenised deposit that moves to an institutional or financial holder, which is how JPMorgan's token is used [26], carries that holder's run-off rate, not the retail rate.

Third, **the softest case is a bill-backed stablecoin whose bills come from non-financial sellers**, at 35 cents per euro. Even there, the cost is seven times the 5 cents of cover the original retail deposit needed.

The ECB's run scenario put €699 billion in motion at a €3,000 limit [14]. Routed through a CBDC or a deposit-backed stablecoin, Proposition 2 says that consumes about €664 billion of headroom; through a bill-backed stablecoin bought from non-financial sellers, about €245 billion (output §4). The point is not that stablecoins are worse than a CBDC; it is that a regime which caps CBDC holdings to protect banks but places no individual cap on stablecoins, as the UK did in June 2026 when it dropped proposed caps in favour of a £40 billion limit per coin (paper 6), has protected banks from one channel and left the equivalent channel open.

### 4.4 How much a holding limit lets out

The ECB found €699 billion at a €3,000 limit manageable [13][14]. In September 2025 euro-area finance ministers agreed that the ECB would propose the limit and the Council would approve it, and the press reported a discussed range of €5,000 to €10,000 [18]. The co-legislators' positions now differ on the procedure (a Council implementing decision on an ECB recommendation, or a Commission delegated act), and in June 2026 Parliament agreed internally that the figure would be set in 2028 [35][36]. How much would those limits put within reach of a run?

The answer depends on how deposits are spread across people. The ECB's technical note gives two points in its flight-to-safety scenario: €156 billion (1.8 per cent of retail sight deposits) at €500 and €699 billion (8.2 per cent) at €3,000 [38]. The script fits a lognormal distribution of retail sight deposits per resident, with a share of residents holding almost nothing, to their total (about €8.52 trillion) and to both points, across 350 million residents. The best fit has about 0.5 per cent of residents holding nothing and reproduces both points exactly (output §2b). Families with 15 or 30 per cent holding nothing, tried first, miss the €500 point (giving €142 and €122 billion) and are rejected.

**Proposition 3 (modelled).** *Calibrated to the ECB's two points, the maximum outflow is about €511 billion at €2,000, €1.01 trillion at €5,000, €1.60 trillion at €10,000 and €2.37 trillion at €20,000, which at €5,000 and €10,000 is 12 and 19 per cent of retail sight deposits.*

| Limit | Outflow if fully used (€bn) | Share of retail sight deposits |
|---|---|---|
| €500 (ECB point) | 156 | 1.8% |
| €1,000 | 288 | 3.4% |
| €2,000 | 511 | 6.0% |
| €3,000 (ECB point) | 699 | 8.2% |
| €5,000 | 1,012 | 11.9% |
| €10,000 | 1,595 | 18.7% |
| €20,000 | 2,367 | 27.8% |

*Table 3. Maximum outflow by holding limit (output §2b). The €500 and €3,000 rows are the calibration points.*

At €5,000, the exposure is about 1.45 times what the ECB tested; at €10,000, about 2.3 times. This is an upper bound on a run, not a forecast: it assumes every resident fills the limit from deposits, as the ECB's scenario did, and ignores those with several accounts. Bundesbank staff analysis used a demand-adjusted take-up of 0.5 × 0.8 of the limit for its milder scenario [30]; applying any such factor scales every row of Table 3 alike and leaves the ratios unchanged. Bank of England Paper 53 reaches the same qualitative conclusion by a different route: each step up in the limit raised the share of firms falling below a 100 per cent LCR, from 9 per cent at £5,000 to 12 per cent at £20,000 [20]. The ECB's reassurance, in other words, is a statement about €3,000. If the law that emerges sets a higher limit, it will need a new test.

### 4.5 Findings

1. No central bank's liability sits on a public permissionless ledger; all retail money on such ledgers is privately issued (by non-banks or commercial banks), publicly visible and freezable by its issuer; every retail central-bank money with a published design has a holding limit (measured from coding).
2. Aggregate deposits fall only by the share of backing that ends at the central bank or is bought with banks' assets (derived).
3. In liquidity terms, a CBDC and a deposit-backed stablecoin cost banks the same 95 cents of headroom per euro of stable retail deposit; only a retail-held tokenised deposit costs nothing (derived).
4. Calibrated to the ECB, a €10,000 limit exposes about €1.6 trillion to a run, 2.3 times the tested case (modelled).
5. Retail public money is converging on capped, bank-mediated, permissioned designs (reported pattern; judgement).

## 5. The four lenses

### 5.1 Technical

The technology question has largely answered itself. Central banks have tested public, permissioned and centralised ledgers, and have chosen centralised or permissioned designs for retail money and permissioned designs for wholesale settlement (Table 1). Brazil's experience is the clearest case: it shut down an EVM-based permissioned ledger, which a participant quoted anonymously described as insecure by the central bank's standards and too costly [23]. Agorá's prototype reports that atomic settlement across currencies works on a shared programmable platform, that privacy can be protected at balance and transaction level, and that tokenisation does not change the legal nature of reserves or deposits [25]. What public blockchains offer that these designs do not is openness: anyone can build on them, and tokens move between applications without permission. That is why private money has gone there, and why central banks have not.

### 5.2 Economic

The economics of disintermediation is the economics of where backing sits (Propositions 1 and 2). The theory of §3.1 assumed that the CBDC is the channel through which deposits leave. In practice the stablecoin is a larger channel already: about $286 billion of stablecoins outstanding (paper 6), against three small launched retail CBDCs, of which the eNaira had about ₦18.3 billion (roughly $11 million) outstanding in September 2024 [39] and the Sand Dollar about B$1 million in March 2023, under 1 per cent of Bahamian currency [8]. Remuneration is the other economic lever. A CBDC or stablecoin that pays no interest competes only on convenience; China's move to pay interest on e-CNY [9] changes its economics, and the GENIUS Act's ban on stablecoin interest (paper 6) is, among other things, a protection for bank deposits.

### 5.3 Institutional

The three forms answer to different institutions. A CBDC answers to a central bank and, in the EU, to a law still in negotiation: the Parliament voted 416 to 169 on 9 July 2026 to open trilogue talks, which began on 13 July [16]; the ECB reported on 2 December that they continue [15], and an ECB board member warned in November that the digital euro would be delayed if they dragged on [37]. A tokenised deposit answers to banking supervision. A stablecoin answers to the new stablecoin regimes, which regulate reserves and redemption but leave freezing powers with the issuer. The institutional asymmetry in the United States is sharp: a public digital dollar is barred by statute, reportedly until the end of 2030, and by executive order [21][31], while a private one has a statute of its own (paper 6). The first anthology's paper *Earmark and Tier* found that a conversion fee does not set the price of a labelled unit but confines it to a band whose width is the round-trip cost, and that a barred conversion removes one end of the band. Holding limits and closed redemption windows are barred conversions in exactly that sense; the institutional choice of where to bar conversion decides where singleness can fail.

### 5.4 Human and ecological

For people, the trade-offs are privacy against protection. A stablecoin wallet is open to anyone, works across borders, and exposes every payment to anyone who looks. A CBDC wallet is limited, intermediated, and in the European design legally protected from central bank access. For people without bank accounts, the relevant question is access, which neither design guarantees: India's e-rupee reached 6 million users in its pilot [11], while stablecoins reach anyone with a phone and an exchange account (paper 29 discusses who that is). Ecologically, the forms differ little at the payment layer: centralised and permissioned ledgers use little energy, and stablecoins mostly run on proof-of-stake chains (paper 25).

## 6. Synthesis

The comparison between public and private money was framed, in the theory of the last decade, as a question about who issues. The 2026 evidence suggests a different frame. The issuers have sorted themselves by ledger: private issuers on public ledgers, public issuers on ledgers they control. And the effect on banks, which was supposed to be the main difference between public and private digital money, turns out to depend on where the backing sits, not on whose liability the money is. A CBDC and a deposit-backed stablecoin draw down the same liquidity; a tokenised deposit draws down none.

That reframing changes what policy should watch. A holding limit on a CBDC, which every Western design includes, protects banks only if equivalent channels are also limited, and the UK has chosen not to cap individual stablecoin holdings. Privacy rules that bind a central bank do not bind a public blockchain. Freezing powers that the law gives intermediaries in a CBDC system are held privately and exercised at scale by stablecoin issuers.

The question that matters, then, is not public against private money but two narrower ones: **whose balance sheet ends up holding the backing, and who controls the ledger it moves on.** The first decides the effect on banks. The second decides privacy and control.

## 7. The strongest case against

**"The coding is subjective."** "Who sees a payment" and "who can stop it" are judgements, especially for designs not yet built. That is right; Table 1 is a coding, not a measurement. But the main pattern in Observation 1 rests on facts that are not judgements: which ledger, whose liability, and whether a holding limit is stated.

**"The LCR is the wrong measure."** Banks' behaviour depends on funding costs, net stable funding, deposit pricing and supervisors' discretion, not on the LCR alone. Run-off rates are regulatory assumptions, not behaviour. The Fed note says wholesale funding can show two to three times the volatility of retail deposits, and that stablecoin-related balances are financial-sector liabilities with higher outflow rates [27], which supports the direction of Proposition 2 but not its exact numbers. The proposition is a statement about the rule banks are held to, which is what decides their buffers.

**"Stablecoin reserve deposits are operational, not 100 per cent run-off."** Some issuer deposits may qualify as operational deposits at 25 per cent [28], or supervisors may treat them differently. With r_F = 25 per cent, a deposit-backed stablecoin costs 20 cents per euro, not 95. The equivalence in Proposition 2 depends on the 100 per cent rate, and the Fed note treats them as financial-sector liabilities with higher outflow rates [27]; but a different classification would change the comparison, and §8 lists it.

**"The holding-limit model is fitted to two points."** Yes, and it reproduces both, but a distribution with a different upper tail could fit the same two points and give different numbers above €3,000. The ECB's own microdata would settle this. The model's purpose is to show that the tested case does not cover the discussed range.

**"Public ledgers will host public money soon."** Agorá's next phase and the growth of tokenised deposits on public chains may change Observation 1 within a few years. JPMorgan's move to Ethereum [26] is a step in that direction. The observation is about December 2026.

## 8. What would change the conclusion

- A central bank issuing its liability on a public permissionless ledger, even for wholesale use, would break Observation 1.
- Supervisors classifying stablecoin reserve deposits as operational (25 per cent run-off) would turn Proposition 2's equivalence into a ratio of nearly 5:1 (95 cents against 20) in the CBDC's disfavour.
- Microdata on the distribution of euro-area deposits per person would replace Proposition 3's two-point fit with a measurement.
- A digital euro law that sets a limit of €3,000 or below would make the ECB's existing test sufficient.
- Retail adoption of tokenised deposits at scale would test whether the only zero-cost path in Table 2 is one people want.

## 9. What is declined

This paper does not cover public-sector tokens that are not central-bank liabilities, such as Wyoming's state token. It does not assess whether any CBDC should be issued, model welfare, or evaluate cross-border payment efficiency beyond what Agorá and mBridge report. It does not model stablecoin runs (paper 6) or chain analysis (paper 24). The map covers eighteen prominent arrangements, not all 146 jurisdictions in the Atlantic Council's tracker. No figure was read from a ledger; the proxy this work runs behind blocks chain and data APIs, and all inputs are published figures.

## Related papers in this series

Paper 5 (*What Money Is, for Builders*) places tokens in theories of money. Paper 6 (*Stablecoins After the Rules*) models stablecoin runs and the 2024–2026 rules; this paper uses its figures. Paper 7 (*The Unit of Account and Its Failure*) treats singleness as a consistency condition on rates. Paper 22 (*Code, Law and Jurisdiction*) covers how law reaches code. Paper 24 (*Privacy on a Public Ledger*) shows what public payments reveal. Paper 26 (*Tokens for Things*) takes up tokenised assets, the other half of the unified ledger.

## Appendix A. Computation

`code/09-public-money/pubmoney.py`:

1. The map: eighteen rows, coded as in Table 1; counts of issuer by ledger, public-ledger retail arrangements, holding limits, visibility and freeze power.
2. Holding limit: retail sight deposits = 699 / 0.082 = €8.52 trillion; 350 million residents; per-resident deposits lognormal with mean €24,355 and a share z holding nothing; σ solved so that E[min(d, 3,000)] = €1,997; z chosen on a grid so that the €500 outflow matches €156 billion (§2b); outflow at limit L = N·E[min(d, L)]. §2 keeps the first-pass families z = 0, 0.15, 0.30 for comparison.
3. Backing: per €100 moved from stable retail deposits (run-off 5 per cent), deposits, HQLA and expected outflows for each path, including reverse repo with banks, with r_W = 40 per cent and r_F = 100 per cent [28]; repeated for less-stable retail deposits (10 per cent).
4. The ECB's €699 billion routed through three paths.

## Claim status summary

| Claim | Status |
|---|---|
| No central-bank liability on a public permissionless ledger (Obs. 1) | measured from coding |
| All retail public-ledger money is privately issued (non-bank or bank), public, freezable | measured from coding |
| Every retail central-bank money with a published design has a holding limit | measured from coding |
| e-CNY a commercial-bank liability since Jan 2026 | reported |
| Deposits fall only by κ + β (Prop. 1) | derived |
| CBDC and deposit-backed stablecoin cost the same headroom (Prop. 2) | derived (under Basel run-off rates, before any central-bank response) |
| Table 2 values | derived; reserve shares reported |
| ~€1.6tn exposed at €10,000 (Prop. 3) | modelled (calibrated to two ECB points) |
| ECB €156bn at €500, €699bn at €3,000; 13 of 2,025 banks | reported |
| BoE: 9–12% of firms below 100% LCR at £5k–£20k | reported |
| e-CNY interest from Jan 2026; Drex blockchain shut | reported |
| Convergence of retail CBDC on capped bank-mediated designs | judgement |
| The relevant question is backing and ledger, not issuer | judgement |

## References

[1] Brunnermeier, M. K., James, H. and Landau, J.-P. (2019). *The Digitalization of Money.* NBER Working Paper 26300.

[2] Keister, T. and Sanches, D. (2023). Should central banks issue digital currency? *Review of Economic Studies* 90(1), 404–431.

[3] Fernández-Villaverde, J., Sanches, D., Schilling, L. and Uhlig, H. (2021). Central bank digital currency: central banking for all? *Review of Economic Dynamics* 41, 225–242.

[4] Garratt, R. and Shin, H. S. (2023). Stablecoins versus tokenised deposits: implications for the singleness of money. *BIS Bulletin* 73, 11 April 2023. https://www.bis.org/publ/bisbull73.htm

[5] Bank for International Settlements (2025). *Annual Economic Report 2025*, Chapter III: The next-generation monetary and financial system. https://www.bis.org/publ/arpdf/ar2025e3.htm

[6] Bank for International Settlements (2026). *Annual Economic Report 2026*, Chapter III: Anchoring trust in money: innovation beyond stablecoins, 23 June 2026. https://www.bis.org/publications/aer-2026/anchoring-trust-money

[7] Atlantic Council. Central Bank Digital Currency Tracker (updated May 2026). https://www.atlanticcouncil.org/cbdctracker/

[8] *Intereconomics* (2023). The evolution of SandDollar, 58(4). https://www.intereconomics.eu/contents/year/2023/number/4/article/the-evolution-of-sanddollar.html

[9] The Block (2025). China to let banks pay interest on digital yuan to drive adoption, 29 December 2025. https://www.theblock.co/post/383824/china-interest-digital-yuan

[10] Forkast (2021). China reveals e-CNY wallet specifications, 14 June 2021. https://forkast.news/china-reveals-e-cny-wallet-specifications/

[11] Telangana Today (2025). E-rupee in circulation grows to Rs 1,000 crore (RBI annual report, end-March 2025), 29 May 2025. https://telanganatoday.com/e-rupee-in-circulation-grows-to-rs-1000-crore

[12] Reserve Bank of India. Frequently asked questions: e₹ (CBDC). https://rbi.org.in/scripts/FAQDisplay.aspx?Id=169

[13] European Central Bank (2025). Progress on the preparation phase of a digital euro: closing report, 30 October 2025. https://www.ecb.europa.eu/euro/digital_euro/progress/html/ecb.deprp202510.en.html

[14] Reuters (2025), via Yahoo Finance. Digital euro could drain up to 700 billion euros of deposits in bank run, ECB says, 10 October 2025. https://finance.yahoo.com/news/digital-euro-could-drain-700-095548365.html

[15] European Central Bank (2026). Press release: ECB publishes new digital euro progress report, 2 December 2026. https://www.banque-france.fr/system/files/2026-12/ecb.pr261202_1.en_.pdf

[16] Eunews (2026). Digital euro, Parliament says yes: inter-institutional negotiations to start on 13 July, 9 July 2026. https://www.eunews.it/en/2026/07/09/digital-euro-parliament-says-yes-inter-institutional-negotiations-to-start-on-13-july/

[17] PPC Land (2026). MEPs cap digital euro holdings and force 24-month rollout after 43–14 vote, 28 June 2026. https://ppc.land/meps-cap-digital-euro-holdings-and-force-24-month-rollout-after-43-14-vote/

[18] Il Sole 24 Ore (2025). Digital euro, so the European Union finds compromise, 19 September 2025. https://en.ilsole24ore.com/art/digital-euro-so-the-european-union-finds-compromise-AHoGSgjC

[19] British Retail Consortium (2026). Digital pound: latest developments and implications for retail payments, 11 March 2026. https://brc.org.uk/news-and-events/news/finance/2026/ungated/digital-pound-latest-developments-and-implications-for-retail-payments/

[20] Bank of England (2025). The role of holding limits for sterling-denominated systemic stablecoins and a potential digital pound. Financial Stability Paper 53, 10 November 2025. https://www.bankofengland.co.uk/financial-stability-paper/2025/holding-limits-for-sterling-denominated-systemic-stablecoins-and-a-digital-pound

[21] Executive Order 14178, Strengthening American Leadership in Digital Financial Technology, 23 January 2025. *Federal Register* 90(20), 31 January 2025. https://www.govinfo.gov/content/pkg/FR-2025-01-31/html/2025-02123.htm

[22] Office of Rep. Tom Emmer (2026). Whip Emmer's CBDC ban legislation sent to Senate (H.R. 1919 passed the House 219–210 on 17 July 2025), 29 April 2026. https://emmer.house.gov/media-center/press-releases/whip-emmer-s-cbdc-ban-legislation-sent-to-senate

[23] Forbes Brasil (2025). Banco Central abandona o blockchain do Drex, o projeto do real digital, 4 November 2025. https://forbes.com.br/forbes-money/2025/11/banco-central-abandona-o-blockchain-do-drex-o-projeto-do-real-digital/

[24] Ledger Insights (2026). Saudi withdraws from mBridge cross-border CBDC platform: report, 21 September 2026. https://www.ledgerinsights.com/saudi-withdraws-from-mbridge-cross-border-cbdc-platform-report/

[25] Bank for International Settlements (2026). Project Agorá shows how tokenisation can improve wholesale cross-border payments, 27 May 2026. https://www.bis.org/media-releases/20260527-project-agora-shows-how-tokenisation-can-improve-wholesale-cross-border-payments-work-will

[26] The Block (2025, 2026). JPMorgan officially rolls out 'JPM Coin' deposit token on Base, 12 November 2025; JPMorgan expands 'JPM Coin' deposit token to Ethereum for institutional clients, 19 October 2026. https://www.theblock.co/news/business/2025-11-12-jpmorgan-deposit-token-jpm-coin-378493 ; https://theblock.co/news/business/2026-10-19-jpmorgan-jpm-coin-deposit-token-ethereum-418874

[27] Wang, J. J. (2025). Banks in the age of stablecoins: implications for deposits, credit, and financial intermediation. *FEDS Notes*, Board of Governors of the Federal Reserve System, 17 December 2025. https://www.federalreserve.gov/econres/notes/feds-notes/banks-in-the-age-of-stablecoins-implications-for-deposits-credit-and-financial-intermediation-20251217.html

[28] Basel Committee on Banking Supervision. Basel Framework, LCR40: Cash outflows (stable retail 5%, LCR40.7; less stable retail ≥10%, LCR40.13; operational 25%, LCR40.26; non-financial wholesale 40%, LCR40.40; financial and other legal entities 100%, LCR40.42). https://www.bis.org/committees/bcbs/basel-framework/LCR/standard-no-footnotes.pdf

[29] AMLBot (2025). Stablecoin freezes 2023–2025: a data-backed analysis of USDT vs USDC, 5 December 2025. https://blog.amlbot.com/stablecoin-freezes-2023-2025-a-data-backed-analysis-of-usdt-usdc-by-amlbot/

[30] Becker, H. and Grabia, L. (2024). A quantitative analysis of the holding limit for a digital euro. Deutsche Bundesbank presentation, 30 September 2024. https://www.ecb.europa.eu/euro/digital_euro/timeline/profuse/shared/pdf/Presentation-6-for-publication-A-quantitative-analysis-of-the-holding-limit-for-a-digital-euro-Hendrik-Becker.pdf

[31] The Block (2026). Housing bill with CBDC ban passed into law without Trump signature, 11 July 2026 (21st Century ROAD to Housing Act, law on 10 July 2026). https://www.theblock.co/news/regulation/2026-07-11-housing-bill-cbdc-ban-passed-into-law-without-trump-signature-406548 ; Yellow (2026), on the ban's term to 31 December 2030. https://yellow.com/news/cbdc-ban-law-2030-trump-signature

[32] Chorzempa, M. (2026). China gives state-backed digital cash: the US and Europe should take note. PIIE *RealTime Economics*, 10 February 2026 ("The e-CNY will now remain a liability on the balance sheet of the commercial bank or payment company where it is held"). https://www.piie.com/blogs/realtime-economics/2026/china-gives-state-backed-digital-cash-us-and-europe-should-take-note

[33] American Banker (2026). SoFi launches native stablecoin to all its banking customers, 28 May 2026. https://www.americanbanker.com/news/sofi-launches-native-stablecoin-to-all-its-banking-customers ; CoinMarketCap Academy, SoFi Bank issues SoFiUSD stablecoin on Ethereum. https://coinmarketcap.com/academy/article/sofi-bank-issues-sofiusd-stablecoin-on-ethereum

[34] Ledger Insights. Banking Circle launches MiCAR-compliant stablecoin (EURI). https://www.ledgerinsights.com/banking-circle-launches-micar-compliant-stablecoin/

[35] Freshfields (2026). Europe's digital euro heads to last stage of negotiations: what Council and Parliament positions mean for banks. https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/europes-digital-euro-heads-to-last-stage-of-negotiations-what-council-and-parl-102nbx6

[36] Quotidiano.net (2026). Fonti su euro digitale: accordo (Parliament agreement that the holding limit be set in 2028), 4 June 2026. https://www.quotidiano.net/ultimaora/fonti-su-euro-digitale-accordo-a08aa195

[37] Bloomberg Government (2026). ECB's Cipollone warns of delay in digital euro if talks drag on, 10 November 2026. https://news.bgov.com/crypto/ecbs-cipollone-warns-of-delay-in-digital-euro-if-talks-drag-on

[38] European Central Bank (2025). Technical data on the financial stability impact of the digital euro (flight-to-safety: €156bn, 1.8%, at €500; €699bn, 8.2%, at €3,000). https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/ComunicadosBCE/NotasInformativasBCE/25/presbce2025-122en.pdf

[39] Nairametrics (2025). eNaira value declined to N18.32 billion in September 2024: CBN, 14 January 2025. https://nairametrics.com/2025/01/14/enaira-value-declined-to-n18-32-billion-in-september-2024-cbn

---

*Public Money on Public Ledgers, v0.2 draft, 9 December 2026. v0.2 applies the cold read and reference audit: the US statutory CBDC bar of July 2026 added; e-CNY recoded as a commercial-bank liability from January 2026; bank-issued public-chain stablecoins (SoFiUSD, EURI) added and Observation 1 restated; the holding-limit model refitted to the ECB's two published points, narrowing the €10,000 exposure to about €1.6 trillion; Proposition 1's treatment of primary issuance and reverse repo, and Proposition 2's asymmetry in central-bank response, stated; the digital euro's limit-setting procedure and timeline updated; the eNaira, not the Sand Dollar, named as the largest launched retail CBDC. Corrections will be made in place and logged in the series errata.*
