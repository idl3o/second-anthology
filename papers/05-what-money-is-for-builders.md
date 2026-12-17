---
title: "What Money Is, for Builders"
subtitle: "Five theories of money, and which one each crypto design silently relies on"
series: "The Second Anthology"
part: "II. Money and value"
number: 5
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Literature synthesis, with an original classification"
---

# What Money Is, for Builders

*Five theories of money, and which one each crypto design silently relies on*

The Second Anthology · Paper 5 · v0.2 draft · 8 December 2026

---

## Abstract

Every token designed to be money carries a theory of why people will accept it, usually unstated. This paper sets out the five main theories in the economics and history of money: money as a commodity valued for its own scarce qualities (Menger), as transferable credit (Innes, Minsky, Mehrling), as a creature of the state that defines the unit and accepts it in taxes (Knapp, Lerner), as a self-fulfilling convention (Kiyotaki and Wright), and as a substitute for a public memory of who owes what (Kocherlakota). It then classifies twelve tokens by what their designs actually depend on: Bitcoin, Ether, Monero, Tether's USDT, Circle's USDC, JPMorgan's deposit token, Sky's DAI and USDS, Liquity's LUSD, Ethena's USDe, Paxos Gold, China's e-CNY and TerraUSD. The classification finds that the most common rhetoric, digital scarcity, describes the native coins' supply rules but not why they are accepted, which is convention resting on a public memory. Stablecoins are credit money at the bottom of a hierarchy, and their record of de-pegs is the record credit theory predicts: USDC fell to about 86 cents in March 2023 during the weekend when its redemptions were paused, and recovered when the US authorities backstopped the failed bank's deposits. Attempts to get credit money's stability without either a creditor or a redeemable claim on collateral, TerraUSD most clearly, failed as convention without a claim. And every token surveyed still prices itself in state money: 99.4 per cent of fiat-backed stablecoin value is pegged to the US dollar. Builders can choose which theory their token relies on, but they then inherit that theory's failure mode, and should design for it.

## Plain-language summary

Why do people accept money? Economists have five answers: because it is a scarce useful thing, because it is a reliable IOU, because the government demands it in taxes, because everyone else accepts it, or because it keeps a record of who has contributed what. Crypto projects usually talk as if the first answer applied to them. This paper looks at twelve real tokens and finds that the first answer rarely explains them. Bitcoin and its relatives are accepted because others accept them, and because their ledgers keep a public record. Stablecoins are IOUs, and they wobble exactly when IOUs wobble: when holders cannot cash them in. And nearly everything is still measured in dollars. Each answer has its own way of failing, and a builder who knows which answer their token depends on knows what to guard against.

---

## 1. The question

What makes people accept a token as money, and which answer does each crypto design rely on?

Builders of tokens make monetary claims constantly: that a coin is "sound money" because its supply is fixed, that a stablecoin is "as good as a dollar" because it is backed, that a protocol's token will become a medium of exchange because it is useful. Each claim takes a side in a debate about the nature of money that is centuries old and unresolved. The aim of this paper is not to resolve it but to make the sides visible, so that a builder can see which theory a design depends on, and therefore how it can fail.

## 2. Background

### 2.1 The functions of money

The standard textbook list gives money three functions, a simplification of the four Jevons named in 1875 (he separated a "common measure of value" from a "standard of value" for deferred payments) [12]:

- a **medium of exchange**: accepted in payment for goods and services;
- a **unit of account**: the measure in which prices and debts are stated;
- a **store of value**: a way to carry purchasing power through time.

The functions can come apart. A currency in high inflation may still be the unit of account while people store value in dollars. A token may be a store of value for speculators while almost no prices are stated in it.

### 2.2 Terms used below

- **Par**: a token trades at par when it is worth exactly its face value in the unit it claims to represent, for example one dollar.
- **Redemption**: the right to exchange a token with its issuer for the asset it represents.
- **Singleness of money**: the property that all forms of a currency (cash, deposits at different banks) are accepted at par with each other "without hesitation" [1].
- **Hierarchy of money**: the observation that monies are promises to pay higher monies: bank deposits are promises to pay central-bank money, and central-bank money is the final means of settlement [19].
- **Native token**: the coin a blockchain's own protocol issues, such as bitcoin or ether.
- **Stablecoin**: a token designed to hold a constant value in an outside unit, usually the dollar.
- **Seigniorage**: the profit from issuing money, the difference between the value of money issued and the cost of issuing it.
- **Numéraire**: the asset in which other assets' prices are stated.
- **Perpetual futures and funding rates**: derivative contracts with no expiry date, kept close to the spot price by periodic "funding" payments between long and short holders.
- **TVL (total value locked)**: the value of assets deposited in a protocol.
- **Peg stability module (PSM)**: a contract that swaps one stablecoin for another at a fixed rate.

## 3. State of the art: five theories

### 3.1 Commodity theory

Menger argued in 1892 that money emerges without design, as traders converge on the most "saleable" commodity, the one most widely wanted and easiest to carry, divide and keep [21]. On this view a money's acceptability rests on qualities of the thing itself: scarcity, durability, portability, divisibility. Gold is the canonical case. Much of the early writing on Bitcoin draws on this theory, most explicitly Szabo's account of collectibles as proto-money, whose value came from being costly to produce and hard to fake [26].

**What it predicts for builders.** A token is money if it is scarce, durable and portable, and acceptance follows from those qualities. **Its failure mode.** Demand for the commodity collapses, or a cheaper substitute with the same qualities appears.

### 3.2 Credit theory

Innes argued in 1913 that money is not a commodity but a transferable record of debt. "A sale," on his account, "is not the exchange of a commodity for some intermediate commodity called the 'medium of exchange,' but the exchange of a commodity for a credit" [11]. Graeber's history of debt extends the argument across five thousand years [9]. Minsky put the modern form in one line: "everyone can create money; the problem is to get it accepted" [22, p. 228]. Mehrling describes the result as a hierarchy: each money is a promise to pay a higher one, and its acceptance depends on the market's confidence that the promise will be kept, which is greatest at the top [19]. The Bank of England's account of money creation is credit theory in practice: commercial banks create deposits when they lend [17].

**What it predicts for builders.** A token is money if it is a claim on a solvent issuer that the holder can enforce or easily sell. **Its failure mode.** A run: holders doubt the issuer can pay, and try to redeem at once [4].

### 3.3 State theory

Knapp argued in 1905 that money is "a creature of law": the state defines the unit of account and declares what it will accept in payment of taxes [15]. Lerner put the mechanism precisely in 1947: a modern state "can make anything it chooses generally acceptable as money" by being willing to accept it in payment of taxes [16]. On this view the unit of account is primary, and it belongs to the state.

**What it predicts for builders.** A private token can become a medium of exchange or a store of value, but the unit of account will remain the state's unless the state adopts the token. **Its failure mode.** Regulation, prohibition, or the state's refusal to accept it.

### 3.4 Convention theory

Kiyotaki and Wright modelled money as an equilibrium of a search game: an object becomes a medium of exchange when each trader expects others to accept it, and the expectation is self-fulfilling [13]. Intrinsically worthless fiat money can be valued in such an equilibrium, but an equilibrium in which it is not valued also exists. Samuelson's overlapping-generations model makes the same point about a store of value: a token is valuable today because people expect it to be valuable tomorrow [24].

**What it predicts for builders.** Any token can be money if enough people expect it to be. **Its failure mode.** Coordination failure: if confidence in future acceptance falls, acceptance falls with it, and there is no floor.

### 3.5 Memory theory

Kocherlakota proved in 1998 that, in a broad class of economies, "from a technological point of view, money is equivalent to a primitive form of memory": anything money can achieve, a complete public record of every agent's past trades can also achieve, and money is valuable precisely because such a record does not exist [14]. Money lets strangers trade without knowing each other's history, because the coin itself is a record that its holder has given something to someone.

**What it predicts for builders.** A public ledger is memory. A token on a public ledger is both a money and the record that money substitutes for. **Its failure mode.** Loss of the record's integrity: if the memory can be rewritten, the money fails.

### 3.6 Recent work on crypto money

Eichengreen reads cryptocurrencies against the history of commodity and fiat monies, argues that cryptocurrencies do not yet work as money because their value is too volatile to serve as a unit of account, and doubts that stablecoins can be made both stable and cheap without the backing of an institution [6]. Gorton and Zhang compare stablecoins with the private banknotes of the American "free banking" era, which traded at varying discounts depending on the issuing bank, and argue that stablecoins share their weaknesses [8]. Garratt and Shin argue that stablecoins "may entail departures in their relative exchange values away from par", breaking singleness, while tokenised bank deposits that settle in central-bank money preserve it [7]. The Bank for International Settlements argued in 2025 that stablecoins fail three tests of money (singleness, elasticity and integrity) and "cannot be the mainstay of the future monetary system" [1], and in 2026 that they "settle neither directly nor indirectly on central bank balance sheets", so cannot guarantee par in all conditions [2]. Liu, Makarov and Schoar dissect the collapse of TerraUSD in May 2022 as a run [18].

## 4. Investigation: twelve tokens

### 4.1 Method

Each token was coded on five questions, answered from its issuer's or protocol's own documentation and the sources cited:

1. **Issuer liability.** Is the token anyone's debt? (None; a private firm; a bank; a central bank; a protocol's collateral.)
2. **Redemption.** Can a holder exchange it with an issuer for something else at a fixed rate, and who may do so?
3. **Unit of account.** In what unit is its value stated: its own, or an outside currency?
4. **Supply rule.** How is the amount in circulation determined?
5. **What the design depends on for acceptance.** The theory under which the token's acceptance is explained by its design. A token can depend on more than one.

The coding rules are in Appendix A.

### 4.2 The classification

| # | Token | Issuer liability | Redemption | Unit of account | Supply rule | Depends on (primary; secondary) |
|---|---|---|---|---|---|---|
| 1 | Bitcoin (BTC) | none | none | own, but priced in USD | fixed schedule, capped | convention; memory (rhetoric: commodity) |
| 2 | Ether (ETH) | none | none | own, but priced in USD | issuance to stakers minus burn | convention; memory; demand for blockspace |
| 3 | Monero (XMR) | none | none | own, but priced in USD | fixed tail emission | convention; private memory |
| 4 | Tether (USDT) | private firm | at par, for verified customers, subject to a minimum and a fee | USD | issued against reserves on demand | credit |
| 5 | USD Coin (USDC) | private firm | at par, for verified customers, in banking hours | USD | issued against reserves on demand | credit; state (regulated reserves) |
| 6 | JPMorgan deposit token (JPMD) | commercial bank | at par, institutional clients | USD | bank deposits represented on a public chain | credit (higher in the hierarchy) |
| 7 | DAI / USDS (Sky) | none in law; enforced by protocol against collateral | via a peg stability module into USDC, and by liquidation | USD | minted against over-collateralised loans | claim on collateral; borrows USDC's credit |
| 8 | Liquity LUSD | none in law; enforced by protocol against ETH collateral | any holder can redeem for $1 of ETH from the riskiest loans | USD | minted against loans over-collateralised in ETH only | claim on collateral |
| 9 | Ethena USDe | issuing firm, to approved minters | for approved minters only | USD | minted against spot crypto plus short perpetuals | synthetic credit, resting on exchange counterparties and funding rates |
| 10 | Paxos Gold (PAXG) | custodian holds allocated gold for the holder | for physical gold, above a minimum | gold (troy ounce), priced in USD | one token per ounce held | commodity, held through a custodian |
| 11 | e-CNY | central bank until 2025; from 1 January 2026, wallet balances are commercial-bank liabilities [3] | convertible at par | CNY | issued through banks | state; credit since 2026 |
| 12 | TerraUSD (UST), 2020–2022 | none in substance | swap for newly minted LUNA | USD | algorithmic, via LUNA | convention, presented as credit |

*Status: coded from issuers' documentation and the sources cited; the "depends on" column is this paper's classification and involves judgement, explained in §4.3.*

### 4.3 Reading the table

**Native coins (1–3).** Bitcoin's design fixes supply and makes new coins costly to produce, which matches the commodity theory's list of qualities. But nothing in the design gives a bitcoin a use other than being a bitcoin: unlike gold, it has no demand outside its role as a money or asset. Its acceptance is therefore best explained by convention, each holder accepting it because they expect others to [13, 24], and by memory: the ledger is a public, tamper-evident record of every transfer, which is exactly the record Kocherlakota shows money substitutes for [14]. A restricted supply is necessary for this, since a convention about a token anyone can create without limit cannot hold value, but it is not sufficient. Both coins also have a small non-monetary demand: they must be spent as fees to use their own ledgers. On Ethereum that demand is larger, because ether pays for computation by applications; the commodity theory would recognise it, though it is small relative to ether's market value. Monero, which pays a small fixed reward to miners for every block indefinitely (a "tail emission"), keeps a ledger that hides amounts and parties, so its memory is private: it records that transfers were valid without recording who made them.

**Stablecoins backed by reserves (4–6).** USDT and USDC are claims on private firms that hold reserves, mainly Treasury bills and bank deposits (Tether also holds some bitcoin, gold and secured loans). JPMorgan's deposit token, JPM Coin (JPMD), launched for institutional clients in November 2025 on Base, a network built on Ethereum, represents deposits at a bank [10]. All three are credit money. Their position in the hierarchy differs: a deposit token is a bank's own liability, backed by the bank's access to central-bank money; a stablecoin is a claim on a firm that holds bank deposits and Treasury bills. The credit theory predicts that each holds par exactly as well as its holders can redeem it, and USDC's record in March 2023 shows the prediction at work. When Circle disclosed that $3.3 billion of its reserves, about 8 per cent, were held at the failed Silicon Valley Bank, USDC fell to about 86 cents. Redemptions were constrained by the working hours of US banks, so over the weekend holders could not redeem, and the market price fell. It recovered sharply after the US authorities announced on Sunday that the failed bank's depositors would be made whole, and fully when redemptions resumed on Monday [5]. The rescue of the bank behind the stablecoin was itself an act of the state, which is a point for the state theory as well as the credit theory.

**Collateralised and synthetic dollars (7–9).** DAI and its successor USDS are minted against loans over-collateralised with crypto assets, and part of their backing is USDC. In March 2023 DAI lost its peg alongside USDC: its peg stability module, which let traders swap USDC for DAI one-for-one, became, in the Federal Reserve's words, "an escape valve for USDC holders" and filled with USDC up to its daily limit [5]. A collateralised stablecoin borrows the credit of its collateral. Liquity's LUSD takes a stricter path: it accepts only ether as collateral, and any holder can redeem one LUSD for a dollar's worth of ether taken from the riskiest loans [20]. No firm owes the holder anything, but the protocol gives every holder an enforceable claim on collateral, and that redemption right is what holds the peg. USDe is backed by spot crypto assets hedged with short positions in perpetual futures, and its yield comes from the funding rates on those positions [25]. Only approved minters can mint and redeem it with the issuing firm. Its par depends on the exchanges that hold the hedges and on funding rates staying favourable. When funding rates fell in late 2025, the value locked in it halved, from $14.8 billion to $7.6 billion, as leveraged positions built on its yield unwound once the yield fell below the cost of borrowing USDC to buy it [25].

**The commodity token (10).** Paxos Gold is the one token in the sample whose value rests on a commodity in the commodity theory's sense. Paxos describes the holder as owning allocated gold held in custody, so the holder's exposure is to the gold and to the custodian's honesty, not to a debt.

**State money (11).** China's e-CNY was issued as the central bank's own liability. From 1 January 2026, balances in real-name wallets became liabilities of the commercial banks that hold them, and began to earn interest [3]. Its acceptance rests on the state's currency, as Knapp and Lerner describe; the 2026 change moved it down the hierarchy into bank money without changing the unit or why it is accepted.

**The failure (12).** TerraUSD presented itself as a dollar, but no one owed its holders a dollar. A holder could swap one UST for a dollar's worth of newly minted LUNA, a token whose value depended on confidence in UST. When large holders began to exit on 7 May 2022 [18], the swap issued LUNA faster than demand could absorb it, and about $50 billion of value disappeared in three days. Liu, Makarov and Schoar show that wealthier, more sophisticated holders ran first and lost less, and that the public ledger let investors watch each other run [18]. UST was a convention dressed as a credit, and it failed in the way convention theory predicts: with no floor.

### 4.4 Findings

**F1. The unit of account remains the state's.** Every token in the table is quoted in dollars or another state currency, including the three that have their own unit. The BIS reported in 2026 that 99.4 per cent of fiat-backed stablecoin value was pegged to the US dollar, in a market worth about $320 billion at the end of May 2026 [2]. Crypto has produced new media of exchange and new stores of value, but no unit of account in wide use. This is what state theory predicts [15, 16]. History offers commodity monies, weighed out with no issuer, that served as units of account; but none of them was a token whose only demand was monetary. *Status: established for the facts; the reading is derived.*

The first anthology of this project reached a related result from a different direction. Its money track modelled exchange rates among many tokens as a network and showed that a single unit of account exists exactly when the rates are consistent around every loop of the network, so that every round trip of conversions returns exactly what it started with [27]. Where conversion is costly, it found, a cost "bounds prices and never sets one" [28]. Read together with the table above, that suggests why the dollar persists as the crypto unit of account: it is the one asset at the centre of almost every trading pair, so it is the one numéraire the network of prices is consistent around.

**F2. Scarcity is the rhetoric; convention and memory are the mechanism.** For native coins, the design property most often cited, a fixed or predictable supply, is necessary for the coin to hold value but does not explain why it is accepted. Apart from paying fees on its own ledger, a bitcoin has no use outside its monetary role, so commodity theory's account of acceptance does not apply to most of its value. What the design supplies is a public memory, in Kocherlakota's exact sense, and a focal point for a convention. *Status: derived from the theories in §3 and the coding.*

This has a practical consequence. A convention has no floor: if expectations of future acceptance fall, nothing in the design stops the fall. A commodity's value is supported by its non-monetary uses; a credit's by its issuer's assets. A pure convention's value is supported only by the convention.

**F3. Stablecoins are credit money, and fail as credit fails.** Every stablecoin in the table that held its peg did so because holders could, or believed they could, redeem it with a solvent party. The de-pegs on record happened when redemption was constrained: USDC over a weekend when banks were closed, DAI when its route into USDC drained [5]. This is the run dynamic of Diamond and Dybvig [4], and the same breach of singleness the BIS describes [1, 7]. *Status: established for the cases cited; general claim derived.*

The first anthology's money track recorded the same pattern across a larger set: the three largest de-pegs of redeemable tokens it examined each happened while redemption was barred [29].

**F4. Getting credit money's stability without a claim has failed; with a claim on collateral it can work, at small scale.** UST attempted it with an algorithm and collapsed. USDe attempts it with a hedge, which moves the credit risk to exchanges and the funding market rather than removing it, and its size halved when the hedge's yield fell. Over-collateralised designs come closest. DAI's par failed when USDC's did, because it had borrowed USDC's credit. LUSD, with only ether as collateral and a redemption right for every holder, has held close to par, but it is small, and what holds its peg is a claim on collateral that the protocol enforces, which is credit theory's mechanism without a legal creditor. In the sample, nothing has produced a stable dollar without either someone owing a dollar or a holder's enforceable claim to a dollar's worth of collateral. *Status: established for the cases [5, 18, 20, 25]; the general claim is a judgement on a small sample.*

**F5. New rails do not change old monies.** The deposit token and the e-CNY put existing bank and state money on new ledgers. The technology changes how quickly and to whom they can be transferred, and what can be programmed around them. It does not change why they are accepted. *Status: derived.*

## 5. The four lenses

### 5.1 Technical

The technical properties that matter for money differ by theory. For convention and memory money, the critical property is ledger integrity, which papers 1 to 3 of this series examine. For credit money, it is redemption: who may redeem, when, and through which systems. USDC's 2023 weekend shows that a stablecoin running on a chain open all hours is still bound to the opening hours of the banks behind it [5]. For synthetic designs, it is the reliability of the hedging venues and the oracles that report prices.

### 5.2 Economic

Each theory implies a different economics of issuance. Commodity and convention monies capture seigniorage for early holders through price appreciation. Credit monies capture it for the issuer through the yield on reserves: a stablecoin issuer holding Treasury bills earns their interest and pays holders nothing. State money captures it for the state. A builder choosing a design is also choosing who gets the seigniorage, and holders are entitled to ask.

### 5.3 Institutional

The institutional lens favours the state theory. El Salvador made bitcoin legal tender in 2021 and required businesses to accept it. In January 2025, as part of an agreement with the IMF, its legislature made acceptance voluntary and stopped accepting bitcoin for taxes [23]. Lerner's mechanism, acceptance in taxes, was tried and withdrawn. Meanwhile the laws that regulate stablecoins, including the US GENIUS Act of 2025 and the EU's MiCA, treat them as claims on issuers that must hold reserves, which is credit theory written into statute. Paper 6 of this series examines those laws.

### 5.4 Human

The theories also predict who bears losses. In a run on credit money, the first to redeem are paid in full, and the last bear the loss; in TerraUSD's collapse, wealthier and more sophisticated holders ran first and lost least [18]. In a convention money's collapse, there is no queue and no recovery. For people in countries with high inflation, a dollar stablecoin offers access to the state money of another country, which is the state theory at work across borders, and is examined with data in paper 29.

## 6. Synthesis

A builder choosing a design for money is choosing a theory of why it will be accepted, and with it a way of failing. Five theories are available: commodity, credit, state, convention and memory. Twelve tokens examined here use them as follows. Native coins rely on convention and memory, whatever their rhetoric of scarcity. Stablecoins rely on credit, and hold par exactly as well as holders can redeem. Synthetic dollars move credit risk rather than removing it. Central-bank and bank tokens bring state and bank money onto new ledgers without changing why they are accepted. And the unit of account remains the state's.

The practical advice follows directly. A convention money must protect its convention: its ledger's integrity and its users' expectations, with nothing beneath them. A credit money must protect redemption: reserves, access and opening hours. A synthetic money must say who ultimately owes the dollar. And any token that hopes to become a unit of account should explain why it would succeed where every private money in the historical record has not.

Confidence in the theories as accounts in the literature is high. Confidence in the classification is moderate: it applies judgement to designs that often mix theories. Confidence in F1 and F3 is high, because the record is clear. F4 rests on a small sample.

## 7. The strongest case against

**The argument.** The commodity theory is not mere rhetoric for Bitcoin. Bitcoin's scarcity is enforced by a costly process, mining, exactly as gold's is by the cost of extraction, and its "use" is as a neutral, unseizable store of value, which is a genuine non-monetary demand in a world of capital controls and confiscation. Gold also has little industrial demand relative to its value; it too is mostly held as a store of value by convention, and nobody calls gold a mere convention. The distinction between commodity and convention is therefore not as sharp as F2 claims. Moreover, the unit-of-account finding is a snapshot. Every new money begins as a store of value and only later becomes a unit of account; that Bitcoin has not done so in seventeen years says little about the next fifty.

**The answer.** The first point is partly conceded. Gold's value is also mainly monetary, and the line between a commodity held as a store of value and a convention is a matter of degree. F2 should be read as saying that Bitcoin sits further towards convention than gold, because gold has some non-monetary demand and a history of thousands of years as a focal point, and Bitcoin has neither. The claim that unseizability is a non-monetary use is interesting, but it is a property of the ledger, the memory, rather than of the coin as a commodity, which is F2's point. The second point is fair. F1 is a statement about December 2026, not a prediction. But the burden lies with the prediction: in the historical record, units of account have been either state monies or commodities with non-monetary demand, and a volatile token is poorly suited to the role [6].

**What is conceded.** The boundary between commodity and convention is fuzzy, and a reasonable reader could code Bitcoin's primary dependence as commodity-and-convention rather than convention-and-memory. The table's secondary column is meant to allow for this.

## 8. What would change the conclusion

- **Widespread pricing in a native coin**: wages, rents or contracts commonly stated in bitcoin or ether, outside a country that has adopted it as official currency. That would refute F1.
- **A stablecoin that holds par through a period when no holder can redeem it**, by market confidence alone. That would weaken F3.
- **A synthetic or algorithmic dollar that survives a severe market stress at par**, with neither a creditor nor a redemption claim on collateral. That would refute F4. LUSD does not meet this test, because its holders have such a claim.
- **A state that accepts a native coin in taxes and sustains it**, which would put a native coin under the state theory.

## 9. What is declined

- **That any theory of money is correct and the others wrong.** The theories answer different questions, and real monies mix them.
- **That convention money is worthless.** Conventions can be durable; the claim is only that they have no floor.
- **That the classification is objective.** It involves judgement, and Appendix A states the rules.
- **Any prediction of prices.**
- **That the twelve tokens are representative.** They were chosen to cover the designs, not the market.

---

## Related papers in this series

Paper 1 (*What a Blockchain Is For*) explains why a public ledger is worth its cost. Paper 6 (*Stablecoins After the Rules*) develops F3 with a run model and the new regulation. Paper 7 (*The Unit of Account and Its Failure*) develops F1 mathematically. Paper 8 (*Monetary Policy by Code*) examines supply rules. Paper 9 (*Public Money on Public Ledgers*) examines central-bank and bank tokens. Paper 30 (*The Ledger Before the Blockchain*) extends the history.

## Appendix A. Coding rules

- **Issuer liability**: "none" if no party has a legal or contractual duty to pay holders anything; otherwise the type of party that does.
- **Redemption**: as stated in the issuer's terms or the protocol's rules; "for verified customers" where only onboarded clients may redeem directly and others must sell.
- **Unit of account**: "own, but priced in USD" where the token has its own unit but is predominantly quoted in dollars on markets.
- **Depends on**: the theory under which the design's features explain acceptance. Commodity if the token's value rests on a scarce thing with demand outside its monetary role. Credit if it rests on a party's obligation to pay. State if it rests on a state's acceptance or definition. Convention if it rests on expectations of acceptance alone. Memory if the design's distinctive contribution is a public record of transfers. Rhetoric is noted where a token's promoters cite a theory that the design does not support.

## Claim status summary

| Claim | Status |
|---|---|
| The five theories (§3) | established in the literature [11, 13, 14, 15, 16, 19, 21, 22, 24] |
| The classification (§4.2) | coded from sources; dependence column is judgement under stated rules |
| F1: the unit of account remains the state's | established facts [2]; derived reading |
| F2: convention and memory, not commodity, explain native coins | derived; contested in §7 |
| F3: stablecoins fail as credit fails | established for cases [5]; derived in general |
| F4: no stable dollar without a creditor or a claim on collateral | established for cases [5, 18, 20, 25]; general claim a judgement |
| F5: new rails do not change old monies | derived |

## References

[1] Bank for International Settlements (2025). III. The next-generation monetary and financial system. *Annual Economic Report 2025*, June 2025. https://www.bis.org/publ/arpdf/ar2025e3.htm

[2] Bank for International Settlements (2026). III. Anchoring trust in money: innovation beyond stablecoins. *Annual Economic Report 2026*, 23 June 2026. https://www.bis.org/publications/aer-2026/anchoring-trust-money

[3] Caixin (2026). Caixin explains why China's digital yuan is getting a major makeover, 9 January 2026 (from 1 January 2026, e-CNY in real-name wallets is a commercial-bank liability and earns interest). https://www.caixinglobal.com/2026-01-09/caixin-explains-why-chinas-digital-yuan-is-getting-a-major-makeover-102401854.html

[4] Diamond, D. W. and Dybvig, P. H. (1983). Bank runs, deposit insurance, and liquidity. *Journal of Political Economy* 91(3), 401–419.

[5] Du, C., Sonawane, R. and Watsky, C. (2025). In the shadow of bank runs: lessons from the Silicon Valley Bank failure and its impact on stablecoins. *FEDS Notes*, Board of Governors of the Federal Reserve System, 17 December 2025. https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html

[6] Eichengreen, B. (2019). *From Commodity to Fiat and Now to Crypto: What Does History Tell Us?* NBER Working Paper 25426.

[7] Garratt, R. and Shin, H. S. (2023). Stablecoins versus tokenised deposits: implications for the singleness of money. *BIS Bulletin* 73, 11 April 2023. https://www.bis.org/publ/bisbull73.htm

[8] Gorton, G. B. and Zhang, J. Y. (2023). Taming wildcat stablecoins. *University of Chicago Law Review* 90(3), 909–971.

[9] Graeber, D. (2011). *Debt: The First 5,000 Years.* Melville House.

[10] The Block (2025). JPMorgan officially rolls out "JPM Coin" deposit token on Base, 12 November 2025. https://www.theblock.co/news/business/2025-11-12-jpmorgan-deposit-token-jpm-coin-378493

[11] Innes, A. M. (1913). What is money? *Banking Law Journal* 30(5), 377–408.

[12] Jevons, W. S. (1875). *Money and the Mechanism of Exchange*, ch. III. Henry S. King.

[13] Kiyotaki, N. and Wright, R. (1989). On money as a medium of exchange. *Journal of Political Economy* 97(4), 927–954.

[14] Kocherlakota, N. R. (1998). Money is memory. *Journal of Economic Theory* 81(2), 232–251.

[15] Knapp, G. F. (1905). *Staatliche Theorie des Geldes.* Duncker & Humblot. Abridged English translation by H. M. Lucas and J. Bonar: *The State Theory of Money* (1924), Macmillan.

[16] Lerner, A. P. (1947). Money as a creature of the state. *American Economic Review* 37(2), 312–317.

[17] McLeay, M., Radia, A. and Thomas, R. (2014). Money creation in the modern economy. *Bank of England Quarterly Bulletin* 2014 Q1, 14–27.

[18] Liu, J., Makarov, I. and Schoar, A. (2023). *Anatomy of a Run: The Terra Luna Crash.* NBER Working Paper 31160. https://www.nber.org/papers/w31160

[19] Mehrling, P. (2013). The inherent hierarchy of money. In L. Taylor, A. Rezai and T. Michl (eds.), *Social Fairness and Economics: Economic Essays in the Spirit of Duncan Foley*, Routledge, 394–404.

[20] Liquity. *Liquity v1 documentation*: redemptions and the 110% minimum collateral ratio. https://docs.liquity.org/

[21] Menger, C. (1892). On the origin of money. *Economic Journal* 2(6), 239–255.

[22] Minsky, H. P. (1986). *Stabilizing an Unstable Economy.* Yale University Press.

[23] Reason (2025). El Salvador walks back its bitcoin law, 3 February 2025 (amendments passed 29 January 2025). https://reason.com/2025/02/03/el-salvador-walks-back-its-bitcoin-law/

[24] Samuelson, P. A. (1958). An exact consumption-loan model of interest with or without the social contrivance of money. *Journal of Political Economy* 66(6), 467–482.

[25] The Block (2025). Yield compression triggers 50% TVL drop in USDe despite rising onchain usage, 25 November 2025. https://www.theblock.co/post/380210/yield-compression-triggers-50-tvl-drop-in-usde-despite-rising-onchain-usage

[26] Szabo, N. (2002). *Shelling Out: The Origins of Money.* https://nakamotoinstitute.org/shelling-out/

[27] *Tensor Money* (2026). Tensor-money track of the first anthology of this project (held in the project's files, not published). `anthology-2/tm-papers/tensor-money.md`, §4, as corrected in *Earmark and Tier*, Proposition 1 (`anthology-2/tm-papers/earmark-and-tier.md`).

[28] *Earmark and Tier* (2026). Tensor-money track of the first anthology, §4. `anthology-2/tm-papers/earmark-and-tier.md`.

[29] *Money as Found* (2026). Tensor-money track of the first anthology, §5.3. `anthology-2/tm-papers/money-as-found.md`.

---

*What Money Is, for Builders, v0.2 draft, 8 December 2026. v0.2 applies the cold read and reference audit: e-CNY recoded for its 2026 move to commercial-bank liability; Liquity's LUSD added and F4 narrowed accordingly; the tokenised fund row removed to keep twelve tokens; the Innes and Kocherlakota quotations corrected to the originals; Jevons's four functions noted; the summary of Eichengreen corrected; the 99.4 per cent figure attributed to fiat-backed stablecoins; the US backstop of March 2023 added. Corrections will be made in place and logged in the series errata.*
