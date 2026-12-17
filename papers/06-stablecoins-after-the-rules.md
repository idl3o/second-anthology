---
title: "Stablecoins After the Rules"
subtitle: "What the 2024–2026 stablecoin laws fix and what they cannot: a run model with redemption gates, applied to the regulated designs, to USDC's weekend in March 2023 and to Tether's reserve"
series: "The Second Anthology"
part: "II. Money and markets"
number: 6
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (run model with fire-sale haircuts and redemption gates), with a literature and regulatory synthesis"
---

# Stablecoins After the Rules

*What the 2024–2026 stablecoin laws fix and what they cannot: a run model with redemption gates, applied to the regulated designs, to USDC's weekend in March 2023 and to Tether's reserve*

The Second Anthology · Paper 6 · v0.2 draft · 8 December 2026

---

## Abstract

Between 2024 and 2026 the European Union, the United States and the United Kingdom each wrote rules for stablecoins. MiCA's provisions for e-money tokens applied from June 2024; the US GENIUS Act was signed in July 2025 and takes effect on 18 January 2027, with the Comptroller of the Currency's implementing rule final since October 2026; the Bank of England set out its regime for systemic sterling stablecoins in June 2026. All three require full backing in short, safe assets, redemption at par, and regular disclosure, and all three forbid issuers to pay interest. The stablecoin market stood at about $286 billion at the end of November 2026, down from a record $310 billion in May. This paper asks what kind of run the rules prevent and what kind they leave. It builds a sequential-service run model in the tradition of Diamond and Dybvig, with three variables: the share of reserves that can be paid out at once, the discount at which the rest must be sold in a hurry, and whether redemption is open at all. Three results follow. First, a run can leave those who wait with less than par only if the reserve falls short of par plus the cost of a fire sale; under the new rules that buffer is a fraction of one per cent for plausible discounts (Proposition 1). The laws would therefore come close to eliminating the run driven by reserve quality if issuers held a small buffer above full backing, which the laws do not require; at exactly full backing a run of nearly all holders could still cost those who stay several cents. Second, when redemption is closed, the secondary-market price is set not by expected losses but by the return demanded by the few traders able to hold the token until redemption reopens (Proposition 2). USDC fell to about 86 cents in March 2023 when 8 per cent of its reserve was stuck at Silicon Valley Bank and redemptions were closed for a weekend; if the loss was capped at the SVB deposit, the reserve was worth at least 92 cents, and the remaining discount implies arbitrage capital demanding about 1 to 5 per cent a day. Third, two risks survive the rules: reserves held as commercial-bank deposits import bank-run risk, and MiCA requires significant tokens to hold at least 60 per cent of reserves in such deposits, with up to 25 per cent in one bank; and no rule found guarantees redemption when the banking system is closed (Proposition 3). Tether's USDT, the largest stablecoin, held assets outside the GENIUS Act's permitted list equal to about 28 per cent of its tokens outstanding (27 per cent of its reserve) at the end of September 2026, against a buffer of 4.3 per cent; a uniform fall of 15 per cent in those assets would exhaust it. The rules have turned the stablecoin from a risky fund into something close to a narrow bank; what they have not done is give it a narrow bank's access to settlement at all hours.

## Plain-language summary

A stablecoin is a token that promises to be worth one dollar (or one pound, or one euro) because the company behind it holds that much in safe assets and will swap the token back for real money. People "run" on a stablecoin, as on a bank, when they fear they will not get their dollar back and try to get out first. New laws in Europe, the United States and Britain now require stablecoin companies to hold safe, short-term assets, to let holders cash out, and to publish what they hold. This paper builds a simple model of a run and asks what the laws fix. They largely fix one kind of run: the kind where the company's investments might be worth less than a dollar per token. Under the new rules the company's assets are so safe that a rush by half the holders would cost the people who stay about half a cent per dollar; a rush by nearly everyone could cost them close to ten cents, unless the company keeps a small cushion of about half a per cent above full backing, which the laws do not require. But there are two problems the rules do not fix. The first is timing: when banks are closed, as they were one weekend in March 2023, nobody can cash out, and the token's price on the open market can fall far below what the assets are worth, because few traders are willing to hold it until Monday. The second is that some rules make stablecoin companies keep a large share of their money in ordinary banks, which can themselves fail. The largest stablecoin, Tether's USDT, also still holds a large slice of riskier assets such as gold, bitcoin and loans.

## 1. The question

What do the new stablecoin laws prevent, and what kind of run do they leave?

Paper 5 of this series (*What Money Is, for Builders*) found that stablecoins are credit money at the bottom of a hierarchy, and that they hold par exactly as well as holders can redeem them. Its evidence was the record of de-pegs: USDC fell to about 86 cents in March 2023 during a weekend when its redemptions were closed, and TerraUSD collapsed in May 2022 when its backing turned out to be its own sister token. That paper left open how a stablecoin runs and what rules can do about it. This one takes them up.

Since 2024 three major jurisdictions have written rules. They share a view of what a stablecoin is: a claim on an issuer who must hold safe reserves and redeem at par. They differ on what counts as safe, on how much must be liquid at once, and on how fast redemption must be. The question is whether those choices remove the conditions for a run, and if not, which conditions remain.

The paper proceeds as follows. Section 2 gives the background and terms. Section 3 surveys the rules and the research. Section 4 is the investigation: a run model and three propositions, applied to the regulated designs, to USDC in March 2023 and to Tether's reserve in September 2026. Sections 5 to 9 give the four lenses, the synthesis, the strongest case against, what would change the conclusion, and what is declined.

## 2. Background

### 2.1 How a stablecoin works

An issuer sells tokens for dollars and invests the dollars in reserve assets: bank deposits, Treasury bills, repurchase agreements, money-market funds or, in some designs, riskier assets. Approved customers, usually large firms, can redeem tokens with the issuer for dollars at par. Everyone else trades tokens on exchanges, the secondary market. The secondary price stays near par because approved customers ("arbitrageurs") buy tokens below par and redeem them, and create tokens above par and sell them. The issuer earns the interest on the reserves and pays holders nothing.

### 2.2 How a run works

Diamond and Dybvig showed that an institution that promises to pay depositors at par on demand, while holding assets that can only be sold quickly at a loss, has two equilibria: one in which only those who need cash withdraw, and one in which everyone withdraws because they expect everyone else to, and the institution fails [10]. The run equilibrium exists because withdrawals are paid first come, first served ("sequential service"), so whoever withdraws early is paid in full and whoever waits bears the loss from selling assets in a hurry. Goldstein and Pauzner showed that when depositors have slightly different information about the institution's assets, the multiplicity disappears and a run occurs exactly when fundamentals fall below a threshold, which makes the probability of a run a function of the institution's design [14].

A stablecoin is exposed to this logic, with two differences. Most holders cannot redeem directly; they sell on the secondary market, and the price falls until an arbitrageur is willing to buy. And the issuer's redemption depends on the banking system's opening hours, while the tokens trade at all hours.

### 2.3 Terms used below

- **Reserve value V.** The value of reserve assets per token outstanding, in dollars. V = 1 means exactly fully backed.
- **Liquid share λ.** The share of reserves (per token) that can be paid out immediately without loss.
- **Fire-sale haircut h.** The discount at which the remaining reserves must be sold to meet redemptions quickly.
- **Gate.** Any period when primary redemption is closed or limited, whether by the issuer's choice, by a rule, or because the banks the issuer uses are closed.
- **Arbitrage capital.** The money that approved redeemers are able and willing to commit to buying tokens below par and holding them until redemption.

## 3. State of the art

### 3.1 The rules

**European Union.** The Markets in Crypto-Assets Regulation (MiCA) treats a stablecoin referencing a single official currency as an e-money token, applied from 30 June 2024 [18]. Holders have a right to redeem at any time and at par, without a fee; issuers may not pay interest; and at least 30 per cent of the funds received must be held as deposits in credit institutions, with the rest in highly liquid financial instruments [18]. The European Banking Authority's draft technical standards, submitted in June 2024 and the subject of amendments proposed by the Commission in 2025 on which the EBA gave an opinion in October 2025 [20], would raise the deposit share to 60 per cent for tokens designated significant, require 20 per cent of the reserve to mature within one working day and 30 per cent within five (40 and 60 per cent if significant), and cap deposits at any one bank at 25 per cent of the reserve for a globally or otherwise systemically important bank, 15 per cent for another large bank and 5 per cent otherwise, with total exposure to any one bank capped at 30 per cent [12]. Final figures may differ from the draft.

**United States.** The GENIUS Act was signed on 18 July 2025 [13]. It requires one-for-one reserves in cash, deposits at insured institutions, Treasury bills with a remaining maturity of 93 days or less, overnight repurchase agreements backed by short-term Treasuries, and (in the Act's full list) government money-market funds and central-bank balances; it restricts reuse of reserves, requires monthly reports of reserve composition examined by an outside firm and certified by the chief executive and chief financial officer, prohibits paying interest to holders, gives holders priority in the issuer's insolvency, and lets issuers below $10 billion choose a certified state regime [13]. It takes effect on the earlier of 18 months after enactment or 120 days after final rules [13], which is 18 January 2027 [9]. The Office of the Comptroller of the Currency issued its final rule on 21 October 2026 [5, 9]. The final rule cut the proposed minimum daily liquidity from 10 to 5 per cent of reserves while keeping diversification and concentration requirements [19], set a $5 million capital floor [8], and dropped a proposed presumption that some third-party arrangements paying rewards to holders would evade the interest ban, leaving them to case-by-case review [5].

**United Kingdom.** The Bank of England's policy statement of 22 June 2026 on systemic sterling stablecoins requires 70 per cent of backing in short-term UK government debt with up to six months' residual maturity and 30 per cent in unremunerated deposits at the Bank of England itself; it dropped proposed caps on individual holdings in favour of a temporary £40 billion issuance limit per coin, requires redemption within 24 hours of a complete request, and forbids interest [3, 4]. A code of practice is due to be finalised by the end of 2026 [4].

### 3.2 The market

The stablecoin supply reached a record of about $310 billion on 6 May 2026 and fell to about $286 billion by 30 November, after the largest 30-day decline since 2022 (about $18 billion in the 30 days to 20 November); USDT was about $174 billion (61 per cent) and USDC about $69 billion (24 per cent) [6]. The Bank for International Settlements reported that 99.4 per cent of fiat-backed stablecoin value was pegged to the dollar in mid-2026 [2]. Tether's attestation for 30 September 2026, prepared by BDO, reported assets of $191.45 billion against liabilities of $183.50 billion, an excess of about $7.95 billion; the assets included $132.4 billion of Treasury exposure (bills and reverse repos), $19.08 billion of precious metals, $8.37 billion of bitcoin, $4.18 billion of listed equities, $14.18 billion of secured loans and about $6 billion of other investments [7].

### 3.3 Research on runs

Gorton and Zhang compared stablecoins with the private banknotes of America's free-banking era, which traded at varying discounts depending on the issuer, and argued for regulating them as banks [15]. Anadu and colleagues at the Federal Reserve found flight-to-safety dynamics among stablecoins like those among money-market funds: on stress days, flows move from riskier to safer coins, and the two most severe runs, in 2022 and 2023, followed this pattern; in March 2023 the flight ran from USDC to USDT [1]. Liu, Makarov and Schoar traced TerraUSD's collapse of May 2022, which destroyed about $50 billion of value over three days, to a run centred on the Anchor lending protocol; wealthier and more sophisticated holders ran first and lost least, and the public ledger let investors watch each other, accelerating the run [16]. Du, Sonawane and Watsky's analysis of March 2023 found that USDC's trough of 86 cents came after Circle disclosed that $3.3 billion, about 8 per cent of its reserves, was held at Silicon Valley Bank, which failed on Friday 10 March; secondary trading reached nearly $2 billion an hour on 11 March while redemptions were minimal over the weekend; the price recovered after the authorities' backstop on Sunday and fully when redemptions resumed on Monday; and DAI, whose peg module let traders swap USDC into it, lost its peg alongside [11]. They conclude that closing primary redemption cannot stop a stablecoin run the way closing a bank can, because secondary trading continues [11]. Ma, Zeng and Zhang showed that issuers concentrate redemption in few hands (Tether, in an average month, about six arbitrageurs), and that this concentration trades price stability against run risk: efficient arbitrage holds the peg in normal times but, by reducing the price impact of selling, makes runs easier [17]. The Bank for International Settlements argued in 2025 that stablecoins fail tests of singleness, elasticity and integrity [2].

### 3.4 The gap

The rules and the research address reserve quality and disclosure in detail. Less attention has gone to the interaction between reserve quality, redemption gates and the scarcity of arbitrage capital, and to what each regime's specific numbers imply for run risk. This paper provides a simple model that puts them in one place.

## 4. Investigation

All figures come from `code/06-stablecoins/runs.py`; its output is in Appendix A. The fire-sale haircuts are assumptions, stated where used.

### 4.1 The model

An issuer has one unit of tokens outstanding and reserves worth V per token. A share λ can be paid out at once at par. The rest, V − λ, is held in term assets that are worth face value if held to maturity but must be sold at a haircut h if needed to meet redemptions. A fraction x of holders redeems first and is paid at par, in order. Those who wait receive whatever is left, shared equally.

If x is no larger than λ, the issuer pays from liquid assets and those who wait receive (V − x)/(1 − x), which is at least 1 whenever V ≥ 1. If x exceeds λ, the issuer must sell (x − λ)/(1 − h) of term assets at face value to raise x − λ, and those who wait receive

  W(x) = [V − λ − (x − λ)/(1 − h)] / (1 − x).

A run is self-fulfilling when W(x) < 1 for large x: then each holder does better by redeeming if enough others do.

**Proposition 1 (the run-proof buffer).** *Those who wait receive at least par after a run of any size if and only if V ≥ 1 + (1 − λ)·h/(1 − h).*

*Argument.* W(x) ≥ 1 rearranges to V − 1 ≥ (x − λ)·h/(1 − h). The right side is largest as x approaches 1, where it equals (1 − λ)·h/(1 − h). *Status: derived.*

The buffer is the fire-sale cost of liquidating everything that is not already liquid. It is small when h is small, which is what the new rules aim at by restricting reserves to short, safe assets.

*Table 1. Buffer above par needed to make a reserve run-proof.*

| Design | λ (liquid share) | h = 0.1% | h = 0.5% | h = 2% | h = 5% |
|---|---|---|---|---|---|
| GENIUS Act, OCC rule (5% daily liquidity) | 0.05 | 0.10% | 0.48% | 1.94% | 5.00% |
| MiCA, non-significant (20% daily) | 0.20 | 0.08% | 0.40% | 1.63% | 4.21% |
| Bank of England systemic (30% at the central bank) | 0.30 | 0.07% | 0.35% | 1.43% | 3.68% |
| MiCA, significant (40% daily) | 0.40 | 0.06% | 0.30% | 1.22% | 3.16% |

*Status: derived; the haircuts are assumptions.* Treasury bills of under 93 days and gilts of under six months can usually be sold within a day at a discount well under half a per cent, though in March 2020's dash for cash even Treasury markets were strained. At h = 0.5 per cent, a reserve worth 1.005 per token is run-proof under any of the regimes; at exactly 1.000 and the OCC's 5 per cent liquidity, a run of half the holders would leave those who stayed with about 99.5 cents, and one of 95 per cent with about 91 cents. The laws require full backing, not a buffer, but the buffer needed is so small that the issuer's own capital or a modest over-collateralisation covers it. For reserves held as the rules require, **the run driven by fear about the value of the assets is nearly eliminated if the issuer holds a buffer of about half a per cent**; at exactly full backing, which is all the laws demand, a run equilibrium still exists, though the loss to those who wait is small unless nearly everyone runs.

Two qualifications. The bound in Proposition 1 is the limit as x approaches 1; if V falls short of it, the issuer's assets run out before every holder has redeemed (at x* = λ + (V − λ)(1 − h)), sequential service fails, and the last to redeem receive nothing at par. And the regulatory minimum λ is a worst case: an issuer holding overnight repurchase agreements, as the GENIUS Act permits, has a liquid share far above 5 per cent, and the Bank of England's liquidity backstop [3] lowers the effective h for a systemic sterling coin.

### 4.2 The gate sets the price

The model in section 4.1 assumes redemption is open. In March 2023 it was not. Circle's redemptions depended on bank wires, which do not run at weekends, so from Friday night to Monday morning redemptions fell to minimal levels [11].

**Proposition 2 (the gate sets the price).** *When primary redemption is closed for a time T, an arbitrageur who buys a token on the secondary market must hold it until redemption reopens. If the expected loss on redemption is π·L (probability π of a reserve loss L) and arbitrage capital demands a return ρ per unit of time, the secondary price is p = (1 − π·L)/(1 + ρ·T), or to first order p ≈ 1 − π·L − ρ·T. The term ρ·T is a discount set by the scarcity and risk appetite of arbitrage capital, not by the reserve.*

*Argument.* The arbitrageur pays p, waits T, and receives 1 − L with probability π and 1 otherwise; competition among arbitrageurs drives the expected return to ρ·T. *Status: derived.*

Applied to USDC, assuming the loss was capped at the SVB deposit: L is at most 8 per cent. Even with π = 1, the reserve was worth at least 92 cents, yet the price reached 86 cents [11]. The remaining 6 cents, over a gate of about two and a half days, implies ρ of about 2.4 per cent a day; with a more reasonable π of a half or a quarter, 4 to 5 per cent a day. Taking the hourly low of about 90 cents instead [11], the figures are 0.8 to 3.2 per cent a day. *Status: derived from measured inputs.* The figures are upper bounds if larger losses were feared (section 7), and part of ρ is a risk premium rather than a pure cost of capital. Whatever the exact figure, arbitrage capital in that weekend demanded returns of hundreds to over a thousand per cent a year at simple rates, which says that very little of it was available. Primary access is narrow for every large issuer: Ma, Zeng and Zhang find that Tether's redemptions run through about six arbitrageurs in an average month [17], and USDC's are limited to approved institutions with bank access. When those institutions cannot redeem, nobody can, and the price is set by whoever is willing to wait.

The first anthology described the same mechanism from the other side. Its note *Earmark and Tier* showed that a conversion with a cost confines a price to a band whose width is the round-trip cost and whose ends are attained, and that the band loses an end exactly where a conversion is barred. A redemption gate is such a bar: while it holds, nothing bounds the stablecoin's price from below except the patience of arbitrage capital.

The implication for the rules is direct. Reserve quality fixes π·L; it does not touch ρ·T. A perfectly backed stablecoin with a closed gate can still trade well below par.

### 4.3 What the rules leave

**Proposition 3 (two surviving risks).** *A stablecoin regime that requires full, safe reserves but (a) requires or permits a large share of them as commercial-bank deposits, or (b) does not guarantee redemption when the banking system is closed, leaves a run channel open: (a) imports bank-run risk into V, through a frozen deposit; (b) creates a gate, which by Proposition 2 lets the price fall regardless of V.*

*Argument.* (a) A deposit at a failed bank is unavailable for an uncertain time and may be impaired, so it moves value out of λ and into an uncertain L. (b) follows from Proposition 2. *Status: an observation that follows directly from Propositions 1 and 2; its content is in the application below.*

On (a), the regimes differ sharply. MiCA requires at least 30 per cent of an e-money token's reserve in bank deposits [18], and the draft standards 60 per cent for a significant one issued by an e-money institution, with up to 25 per cent at one systemically important bank [12]. USDC's SVB exposure was about 8 per cent of reserves [11]; MiCA's concentration limits would allow a significant token three times that exposure to a single large bank. The rule was meant to provide liquidity, and deposits are liquid while the bank is sound, but it makes the stablecoin a large, flighty depositor, which is a risk to the bank as well as to the token. The Bank of England avoids this by requiring 30 per cent at the central bank itself [3]. The GENIUS Act permits insured deposits but does not require them [13].

On (b), none of the rules found guarantees redemption at all hours. MiCA gives a right to redeem "at any time" [18], but an issuer still pays through banking systems that have hours. The Bank of England requires redemption within 24 hours of a complete request, where completeness includes identity checks and receipt of the tokens [4]. The GENIUS Act requires published redemption procedures [13]; the sources found for the OCC's final rule do not state a deadline. A stablecoin trades on chains that never close, and redeems through systems that do.

### 4.4 Tether's reserve against the rules

USDT is the largest stablecoin and is not issued under any of the three regimes. Its reserve at 30 September 2026 [7] can be read against Proposition 1.

*Table 2. Tether's reserve, 30 September 2026 [7].*

| | $bn | Share of liabilities |
|---|---|---|
| Treasury bills and reverse repos | 132.4 | 72.2% |
| Unitemised remainder (cash, money-market funds, etc.) | 7.2 | 3.9% |
| Precious metals | 19.1 | 10.4% |
| Bitcoin | 8.4 | 4.6% |
| Listed equities | 4.2 | 2.3% |
| Secured loans | 14.2 | 7.7% |
| Other investments | ≈6.0 | 3.3% |
| **Total assets** | **191.45** | **104.3%** |
| Liabilities (tokens outstanding) | 183.50 | 100% |

*Status: measured from the attestation as reported; the unitemised remainder is the difference between reported total assets and the itemised figures.* About $51.8 billion, 28 per cent of liabilities (27 per cent of assets), sits in assets the GENIUS Act does not permit as reserves. The excess of $7.95 billion (4.3 per cent) would be exhausted by a uniform fall of 15 per cent in those assets. Under an illustrative severe scenario (bitcoin down 60 per cent, metals 15, equities 30, loans 20, other investments 30), losses are about $13.8 billion and the reserve falls to about 96.8 cents per token; a run of half the holders would then leave those who stayed with about 93 cents, illustratively applying the OCC's 5 per cent liquidity and a 0.5 per cent haircut, although Tether is not subject to the OCC rule. *Status: derived; the scenario is an assumption, not a forecast.* The attestor itself noted that the valuations assume normal trading conditions [7].

This is the run Proposition 1 describes, and the one the rules eliminate for compliant coins. Tether's buffer is large by the standard of Table 1 for its Treasury holdings, and small against the volatility of its other assets.

### 4.5 TerraUSD, briefly

TerraUSD had no external reserve: holders could redeem one UST for a dollar's worth of newly minted LUNA, its sister token [16]. In the model's terms V was the market value of LUNA that redemption could deliver, and that value fell as redemptions minted more LUNA. With V falling in x, no buffer is run-proof, since every redemption lowers the value left for those who wait. The rules exclude such designs by defining permitted reserves as assets issued by someone else [13, 18]. *Status: derived from the cited account.*

## 5. The four lenses

### 5.1 Technical

The technical problem the rules leave is a mismatch of clocks. Stablecoins move on chains that settle every few seconds at all hours; redemption moves on bank and central-bank payment systems with operating hours and settlement cut-offs. Every gate in the record arose from that mismatch [11]. A technical fix would require either redemption in an asset that itself settles at all hours, such as a tokenised claim on central-bank money (examined in paper 9), or reserves that can be sold on venues open at weekends. Neither is provided by the rules.

### 5.2 Economic

The economic content of the rules is to turn stablecoins into narrow banks: institutions that hold only safe, short assets against demand liabilities. Narrow banks are nearly run-proof on the asset side, as Proposition 1 shows. They are also unprofitable when rates are low, because they cannot lend, and the ban on interest leaves all the reserve yield with the issuer; the OCC's decision to leave third-party reward arrangements to case-by-case review [5] is where that yield may leak back to holders, and with it some of the competitive pressure that money-market funds faced. Proposition 2 adds that the economics of redemption matter as much as the economics of reserves: a stablecoin with perfect assets and five arbitrageurs is only as stable as their balance sheets on a bad weekend.

### 5.3 Institutional

The three regimes encode three views of where a stablecoin sits. MiCA places it beside e-money, close to banks, and so requires bank deposits; the Bank of England places a systemic coin close to the central bank, giving it central-bank deposits and a liquidity backstop [3]; the GENIUS Act places it in a new federal category supervised by banking regulators, with no central-bank access provided in the sources found [13]. Each is internally coherent. The one that does most against the gate is the Bank of England's, because its reserves are held where settlement is final; the one that does least against imported bank risk is MiCA's, because it requires deposits at commercial banks. Paper 5 found that every stablecoin still prices itself in state money; these regimes confirm that the state decides on what terms.

### 5.4 Human

Runs fall hardest on those who cannot redeem. Liu, Makarov and Schoar found that in TerraUSD's collapse the wealthier and more sophisticated ran first and lost least [16]. In USDC's weekend, holders without access to redemption sold at 86 to 90 cents to those with it, who were made whole on Monday [11]. Concentrated arbitrage [17] means the gains from a gated weekend go to a few firms. For holders in countries where a dollar stablecoin is the safest available dollar, the difference between the reserve's value and the weekend's price is a direct transfer from them to those firms.

## 6. Synthesis

1. **The rules nearly eliminate the run on reserve quality, given a small buffer.** With reserves in short government debt, the buffer that makes a reserve run-proof is a fraction of a per cent at plausible fire-sale discounts (Proposition 1). The laws require only full backing, so a run equilibrium survives, with small losses unless nearly everyone runs. *Status: derived.*
2. **The gate, not the reserve, sets the price in a crisis.** When redemption is closed, the price is set by the return scarce arbitrage capital demands. USDC's trough implies about 1 to 5 per cent a day, if the loss was capped at the SVB deposit (Proposition 2). *Status: derived from measured inputs.*
3. **Two run channels survive.** Required commercial-bank deposits import bank-run risk, most under MiCA's significant-token rule; and no regime found guarantees redemption when payment systems are closed (Proposition 3). *Status: derived.*
4. **The largest stablecoin is outside the rules' logic.** Tether holds assets the GENIUS Act does not permit equal to about 28 per cent of its tokens outstanding, against a 4.3 per cent buffer. *Status: measured; scenario losses derived.*

The holistic reading: the rules have made a stablecoin's promise depend on the same thing a bank's does, the solvency of a regulated issuer holding safe assets, and in that they succeed. But a stablecoin's distinctive promise was to be money that moves at all hours, and its redemption still runs on banking hours. Until redemption settles in an asset that is final at all hours, a stablecoin is a narrow bank that closes at weekends, and its holders bear the gap between its reserve and its weekend price.

## 7. The strongest case against

**The model is too simple.** Real runs involve information, coordination and multiple coins at once; flows move between coins rather than out of the system [1]. *Reply:* the model is meant to isolate the variables the rules control. Goldstein and Pauzner show that adding dispersed information turns the multiple equilibria into a threshold that moves with the same variables [14], so the comparative statics survive.

**USDC's discount was about uncertainty, not liquidity.** On Saturday nobody knew whether other banks would fail, so L could have been larger than 8 per cent. *Reply:* that is fair, and it would lower the implied ρ; the figures in section 4.2 are upper bounds for that reason. Circle's cash at US banks was about $11.5 billion on 6 March, of which $3.3 billion was at SVB [11]. A loss of 14 cents per token, enough to explain the trough without any liquidity discount, would have required losing roughly another $2.3 billion of the remaining $8.2 billion of bank cash, or about 28 per cent of it, on top of the whole SVB deposit. Signature Bank did fail that weekend, so this was not impossible, but it would have needed losses at several more banks and near-zero recovery at all of them.

**Bank deposits are what make redemption fast.** Treasury bills must be sold or repoed to pay out, while deposits can be wired; MiCA's deposit requirement buys speed. *Reply:* this is true while the bank is open and sound, and Proposition 3 does not deny it. The trade-off is between speed in normal times and exposure in a bank crisis, and the Bank of England's choice of central-bank deposits shows it can be avoided.

**Tether has never failed a redemption.** It has met large redemptions, including in 2022, and its buffer has grown. *Reply:* the analysis does not predict failure; it measures how much of a fall in its riskier assets the buffer can absorb.

## 8. What would change the conclusion

- **Evidence that Treasury-bill fire-sale discounts in a stress reach several per cent** would raise the buffer in Table 1 to a level the rules do not provide, and weaken conclusion 1.
- **A regime or issuer that guarantees redemption at weekends**, through central-bank settlement at all hours or reserves tradable at all hours, would close the gate in Proposition 2.
- **A stablecoin de-peg with redemption open and reserves intact** would show a run channel this model omits.
- **A change in Tether's reserve composition** towards permitted assets, or its issuance under one of the regimes, would remove conclusion 4.
- **Publication of the OCC's redemption deadline** or a final MiCA review changing the deposit requirement would alter Proposition 3's application.

## 9. What is declined

- **Live market data.** This environment cannot reach market-data services; all figures are from cited reports, and the script can be re-run with new inputs.
- **A calibrated stress test of fire-sale discounts.** The haircuts in Table 1 are assumptions spanning the plausible range, not estimates.
- **A full model of multi-coin flight to safety** [1], and of DAI-style contagion through peg modules [11].
- **Legal analysis of each regime's text** beyond the provisions the run model needs; the OCC's final rule text was not read in full, and statements about it rely on the cited reports.
- **Other regimes**, including Hong Kong's and Singapore's.

## Related papers in this series

Paper 5 (*What Money Is, for Builders*) gives the credit theory of stablecoins that this paper develops. Paper 7 (*The Unit of Account and Its Failure*) treats the stablecoin hub whose failure March 2023 illustrates. Paper 9 (*Public Money on Public Ledgers*) examines tokenised central-bank and bank money, the asset that could close the gate. Paper 12 (*Contagion in Composable Finance*) follows a de-peg through lending protocols. Paper 29 (*Who Crypto Serves*) examines who holds dollar stablecoins and why.

## Appendix A. Computation

Script: `second-anthology/code/06-stablecoins/runs.py`. Output (`output.txt`), abridged:

```
1. RUN-PROOF BUFFER: late holders get par after any run iff V >= 1 + (1-lam) h/(1-h)
  GENIUS/OCC (5% daily liquid)       h=0.1%: 0.10%, h=0.5%: 0.48%, h=2.0%: 1.94%, h=5.0%: 5.00%
  MiCA non-significant (20% daily)   h=0.1%: 0.08%, h=0.5%: 0.40%, h=2.0%: 1.63%, h=5.0%: 4.21%
  BoE systemic (30% at BoE)          h=0.1%: 0.07%, h=0.5%: 0.35%, h=2.0%: 1.43%, h=5.0%: 3.68%
  MiCA significant (40% daily)       h=0.1%: 0.06%, h=0.5%: 0.30%, h=2.0%: 1.22%, h=5.0%: 3.16%
  late payoff at V=1.000, lam=0.05, h=0.5%: x=0.50: 0.9955, x=0.95: 0.9095
  late payoff at V=1.005, lam=0.05, h=0.5%: x=0.50: 1.0055, x=0.95: 1.0095
3. THE GATE SETS THE PRICE: p = 1 - pi*L - rho*T  (USDC, 10-13 March 2023)
  trough 0.86, P(loss)=1.00: rho*T = 0.060; rho = 2.40%/day
  trough 0.86, P(loss)=0.50: rho*T = 0.100; rho = 4.00%/day
  trough 0.86, P(loss)=0.25: rho*T = 0.120; rho = 4.80%/day
  trough 0.90, P(loss)=1.00: rho*T = 0.020; rho = 0.80%/day
  trough 0.90, P(loss)=0.25: rho*T = 0.080; rho = 3.20%/day
4. TETHER, 30 Sep 2026
  excess $7.95bn = 4.33%; non-permitted assets $51.81bn = 28.2% of liabilities
  uniform drawdown that exhausts the excess: 15.3%
  severe scenario loss $13.77bn -> V = 0.9683; late payoff after a 50% run: 0.9320
```

The "liquid share" λ for each regime is taken as its minimum share maturing within one day (OCC 5 per cent; MiCA 20 or 40 per cent) or, for the Bank of England, its central-bank deposit share (30 per cent). MiCA's required bank deposits (30 or 60 per cent) would raise λ further if counted as liquid, which assumes the banks are sound; Proposition 3 relaxes that assumption. The regulatory minimum is a worst case; actual issuers hold more.

## Claim status summary

| Claim | Status |
|---|---|
| MiCA, GENIUS Act/OCC and Bank of England requirements as described | Established (cited) |
| Stablecoin supply ≈$286bn on 30 Nov 2026, from a $310bn record in May | Measured (cited) |
| Proposition 1: run-proof iff V ≥ 1 + (1 − λ)h/(1 − h) | Derived |
| Under the new rules the buffer needed is a fraction of a per cent at h ≤ 0.5%; the laws require none, so a small-loss run equilibrium survives | Derived; haircuts assumed |
| Proposition 2: with a closed gate, p ≈ 1 − πL − ρT | Derived |
| USDC March 2023 implies ρ of about 1–5% a day if the loss was capped at the SVB deposit (an upper bound otherwise) | Derived from measured inputs |
| Proposition 3: required commercial-bank deposits and closed payment systems leave run channels | Observation from Propositions 1–2 |
| MiCA allows a significant token up to 25% of reserves at one bank, about three times USDC's SVB exposure | Derived from cited rules |
| No regime found guarantees redemption when payment systems are closed | Judgement on the sources found |
| Tether: non-permitted assets equal to 28% of tokens outstanding (27% of assets); buffer 4.3%; exhausted by a 15% fall | Measured and derived |
| Rules turn stablecoins into narrow banks that close at weekends | Judgement |

## References

[1] Anadu, K. E., Azar, P. D., Cipriani, M., Eisenbach, T. M., Huang, C., Landoni, M., La Spada, G., Macchiavelli, M., Malfroy-Camine, A. and Wang, J. C. (2023). Runs and flights to safety: are stablecoins the new money market funds? Federal Reserve Bank of Boston, Supervisory Research and Analysis Working Paper SRA 23-02, 22 September 2023 (revised 2025). https://www.bostonfed.org/publications/risk-and-policy-analysis/2023/runs-and-flights-to-safety-are-stablecoins-the-new-money-market-funds.aspx

[2] Bank for International Settlements (2025). III. The next-generation monetary and financial system. *Annual Economic Report 2025*. https://www.bis.org/publ/arpdf/ar2025e3.htm ; and (2026) III. Anchoring trust in money: innovation beyond stablecoins. *Annual Economic Report 2026*, 23 June 2026. https://www.bis.org/publications/aer-2026/anchoring-trust-money

[3] Bank of England (2026). Sterling-denominated systemic stablecoins: policy statement. June 2026. https://www.bankofengland.co.uk/paper/2026/ps/sterling-denominated-systemic-stablecoins

[4] The Block (2026). Bank of England drops proposed holding caps for sterling stablecoins, sets £40 billion issuance guardrail. 22 June 2026. https://www.theblock.co/news/regulation/2026-06-22-bank-of-england-drops-proposed-individual-holding-caps-for-sterling-stablecoins-sets-40-billion-issuance-guardrail-405545

[5] The Block (2026). First out the gate: OCC debuts final rule implementing Trump-signed GENIUS Act. 21 October 2026. https://www.theblock.co/news/regulation/2026-10-21-aba-occ-genius-rewards-rule-421470

[6] CoinPerps (2026). Stablecoin statistics, and why supply fell as usage grew. 1 December 2026 (data to 30 November 2026). https://www.coinperps.com/learn/stablecoin-statistics

[7] Crypto Briefing (2026). Tether reports $1.5B Q3 profit as excess reserves nearly double to $8B. 30 October 2026 (reporting the BDO attestation as of 30 September 2026). https://www.cryptobriefing.com/tether-q3-2026-profit-reserve-buffer/

[8] Crypto Briefing (2026). OCC finalizes GENIUS Act rule, setting the stablecoin rulebook for 2027. October 2026. https://cryptobriefing.com/occ-final-rule-genius-act-stablecoins/

[9] Decrypt (2026). OCC finalizes GENIUS Act stablecoin rules ahead of January deadline. 21 October 2026. https://decrypt.co/381502/occ-finalizes-genius-act-stablecoin-rules-ahead-of-january-deadline

[10] Diamond, D. W. and Dybvig, P. H. (1983). Bank runs, deposit insurance, and liquidity. *Journal of Political Economy*, 91(3), 401–419.

[11] Du, C., Sonawane, R. and Watsky, C. (2025). In the shadow of bank runs: lessons from the Silicon Valley Bank failure and its impact on stablecoins. *FEDS Notes*, Board of Governors of the Federal Reserve System, 17 December 2025. https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html

[12] European Banking Authority (2024). Final report: draft regulatory technical standards further specifying the liquidity requirements of the reserve of assets under Article 36(4) of Regulation (EU) 2023/1114. EBA/RTS/2024/10, 13 June 2024. https://www.eba.europa.eu/sites/default/files/2024-06/580db2f3-8370-4927-baa3-0f995722b417/Final%20report_draft%20RTS%20further%20specifying%20the%20liquidity%20requirements%20Article%2036%204.pdf

[13] Fenwick (2025). Congress enacts comprehensive stablecoin legislation: key provisions and implications of the GENIUS Act. July 2025. https://www.fenwick.com/insights/publications/congress-enacts-comprehensive-stablecoin-legislation-key-provisions-and-implications-of-the-genius-act

[14] Goldstein, I. and Pauzner, A. (2005). Demand-deposit contracts and the probability of bank runs. *Journal of Finance*, 60(3), 1293–1327.

[15] Gorton, G. B. and Zhang, J. Y. (2023). Taming wildcat stablecoins. *University of Chicago Law Review*, 90(3), 909–971.

[16] Liu, J., Makarov, I. and Schoar, A. (2023). *Anatomy of a Run: The Terra Luna Crash.* NBER Working Paper 31160. https://www.nber.org/papers/w31160

[17] Ma, Y., Zeng, Y. and Zhang, A. L. (2025). *Stablecoin Runs and the Centralization of Arbitrage.* NBER Working Paper 33882. https://www.nber.org/papers/w33882

[18] Regulation (EU) 2023/1114 of the European Parliament and of the Council of 31 May 2023 on markets in crypto-assets (MiCA), Title IV (e-money tokens), in particular Articles 49–50 and 54. https://eur-lex.europa.eu/eli/reg/2023/1114/oj

[19] Sheppard Mullin (2026). OCC finalizes GENIUS Act rules for payment stablecoin issuers. October 2026. https://www.sheppard.com/insights/blogs/occ-finalizes-genius-act-rules-for-payment-stablecoin-issuers

[20] European Banking Authority (2025). Opinion EBA/Op/2025/13 on the European Commission's amendments to the draft RTS on the liquidity requirements of the reserve of assets under MiCA, 9 October 2025. https://www.dirittobancario.it/wp-content/uploads/2025/10/Parere-EBA-09-ottobre-2025-EBA_Op_2025_13.pdf

---

*v0.2 draft, 8 December 2026. Inputs as of 22 June to 30 November 2026. Changes from v0.1 after a cold read and reference audit: the claim that the rules nearly eliminate reserve-driven runs made conditional on a small buffer the laws do not require; the solvency boundary of Proposition 1 and the worst-case nature of regulatory λ added; Proposition 2 given exactly and its USDC bounds made consistent (about 1–5 per cent a day, upper bounds if larger losses were feared); Tether's 28 per cent labelled as a share of tokens outstanding (27 per cent of assets); the EBA standards labelled as draft, with the 2025 amendment process and 30 per cent aggregate cap; Ma–Zeng–Zhang's six-arbitrageur figure limited to Tether; "no holder could redeem" corrected to minimal redemptions; the 30-day supply decline dated; the GENIUS reserve list completed; citations added.*
