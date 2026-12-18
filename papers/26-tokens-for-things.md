---
title: "Tokens for Things"
subtitle: "Real-world assets on ledgers: what a token conveys in law, what faster settlement saves and costs, and where the gap between token and title sits"
series: "Second Anthology, Part V: Governance, Institutions and People"
paper: 26
version: "v0.2"
date: 2026-12-09
status: "draft"
license: "CC BY 4.0"
---

# Tokens for Things

*Second Anthology, Paper 26 · v0.2 · 9 December 2026*

## Abstract

A token for a thing (a Treasury bill, a fund share, a share of stock, a house) is a record on a ledger that claims to stand for something the ledger cannot hold. This paper asks what that claim is worth in law, what settling it faster buys, and where the token and its legal title can come apart. It follows the legal path from token to asset in three jurisdictions: the United States, England and Wales, and Germany, with Switzerland as a reference case. It reaches four results. First, the path, not the chain, sets most of the risk. A token that is the issuer's own register, or a segregated entitlement held through a custodian, carries a few basis points a year of extra risk under illustrative parameters. A synthetic token, which is only the sponsor's promise to pay, carries the sponsor's credit risk, tens to hundreds of basis points. A token for an interest in an operated asset, such as a rental house, carries the operator's risk and the asset's, which can be larger still. The 2026 record fits that ordering: the tokenised Treasury products that grew to about $16 billion are mostly issuer-sponsored fund shares on registers their transfer agents control, or notes of established issuers, while the failures (FTX's stock tokens, Detroit's tokenised rentals) were in structures with an extra link. Second, faster settlement saves less margin than it seems and costs less liquidity than feared. Calibrating to the 23 per cent fall in the US equity clearing fund when settlement moved from two days to one, margin that scales with the settlement cycle is about 70–80 per cent of the fund, so atomic settlement would free most of it, a few billion dollars. Real-time gross settlement looks as though it needs liquidity equal to gross trading, about 66 times the netted obligations. But if cash and securities sit on the same ledger and incoming cash can be reused at once, a reflection-principle argument, checked by simulation, shows it needs only about as much liquidity as netting already leaves to settle. That advantage disappears as the lag between ledgers grows: a quarter-day lag multiplies the need about fivefold. This is the quantitative case for the "unified ledger" that central banks argue for. Third, in every jurisdiction studied the token conveys what the law of the record says, and in mirrored designs the off-chain register wins any disagreement. Fourth, the tokenised asset market is still small and wholesale: about 63,000 holders of tokenised Treasuries with a mean holding near $257,000. A token makes a claim easier to move. It does not make the claim stronger, and the useful questions about any token are which register is the legal one, whose insolvency the holder bears, and whether cash settles on the same ledger.

## Plain-language summary

People are putting things like government bonds, fund shares, stocks and even houses "on the blockchain" as tokens. A token is a digital entry that can move between wallets in seconds, at any hour. But the bond, share or house does not move onto the chain. What the token gives you depends on the legal arrangement behind it. If the token is the official record of who owns the share, owning the token means owning the share. If the token is a promise from a company to pay you whatever the share is worth, owning it means trusting that company, and if it fails you may get back only part of your money. This paper traces those arrangements in the US, the UK and Germany and finds that the arrangement, not the technology, decides most of the risk. It also looks at the promise of faster settlement. Settling trades instantly removes the risk that the other side fails before paying, but it means everyone must have the cash ready at the moment of each trade. The paper shows that this is affordable only if money and assets live on the same system, so cash received from one trade can pay for the next straight away. So far, tokenised assets are mainly used by large investors, and the biggest successes are tokens that big fund managers issue themselves.

---

## 1. The question

A ledger can hold only what is native to it. Bitcoin holds bitcoin; Ethereum holds ether and the tokens its contracts define. A Treasury bill, a fund share or a house exists elsewhere: in a government's book-entry system, a transfer agent's register, a land registry. To put one on a ledger is to issue a token and assert that it stands for the thing. Paper 13 called the general version of this the problem of outside truth: a ledger can verify its own state but must be told about the world. Tokenisation is the oracle problem with a legal system as the oracle.

The industry calls these tokens real-world assets, or RWAs. By October 2026 trackers counted about $38–46 billion of them on public chains, excluding stablecoins, depending on what each tracker includes [1]. Tokenised US Treasury funds were the largest single category, about $16 billion in August 2026 [2]. Regulators and incumbents moved from experiments to production. The US Securities and Exchange Commission (SEC) published a staff statement on tokenised securities in January 2026 [3], approved Nasdaq's rule to trade tokenised shares on its main order book in March [4], and its staff gave the Depository Trust Company relief to record securities entitlements on ledgers [4][5]. The UK chose a platform for its first digital gilt [10][11]. Germany had registered 278 issues of electronic "crypto securities" by May 2026 [12].

The paper asks three questions. What does a token convey in law, and what does the holder bear between the token and the asset? What does faster settlement, the industry's main promise, actually save and cost? And where can the token and the legal title diverge? It is an investigation: it codes the legal path in three jurisdictions, builds a loss model over that path, calibrates a margin model to the US move to one-day settlement, and simulates the liquidity needed for atomic settlement.

The first anthology's *The Involuntary Ledger* studied the atmosphere as a ledger nobody built and concluded that "the aggregate is measurable without an oracle; the attribution is not" [27]. Tokens have the same split. Anyone can read a token's balance and history from the chain without trusting anyone. What the balance entitles its holder to is not on the chain at all. That is the part this paper follows.

## 2. Background

### 2.1 What a register does

Ownership of most financial assets is a fact about a register. A share in a US company is held, for almost all investors, as a *security entitlement*: a bundle of rights against a broker, who holds rights against a custodian bank, which holds rights against the Depository Trust Company (DTC), whose nominee is the registered holder on the issuer's books. Article 8 of the Uniform Commercial Code (UCC) makes this chain of entitlements property. A customer's interest in the securities an intermediary holds for customers is not available to the intermediary's general creditors. English law reaches a similar result through trusts. German law, since 2021, allows certain securities to exist as entries in an electronic register, with no paper certificate at all.

A register does three jobs. It records who owns what. It makes transfers final: once the register changes, the transfer cannot be undone except by a new transfer or a court. And it settles disputes: if two people claim the same asset, the law says whose claim wins, usually by protecting a good-faith purchaser who relied on the register. A blockchain can do the first two jobs technically. Whether it does them legally depends on whether the law treats it as *the* register.

### 2.2 What settlement is

A trade is an agreement; settlement is the exchange of the asset for cash. Between the two, each side is exposed to the other: the seller might not deliver, the buyer might not pay, or one might fail. US equities now settle one business day after the trade (T+1), since May 2024. To manage the exposure in between, a central counterparty (CCP) such as the National Securities Clearing Corporation (NSCC) stands between buyers and sellers, collects margin into a clearing fund, and nets each member's trades into a single obligation per security and a single cash payment. Netting is powerful: in 2024 the NSCC reported about $2.2 trillion of trading on an average day netted down to about $33.5 billion requiring settlement, a 98 per cent reduction [17].

Tokenisation promises *atomic* settlement: asset and cash change hands in the same transaction, or neither does. Atomicity removes exposure between trade and settlement. But it gives up netting, because each trade settles on its own, and it requires both legs to be ready at the moment of the trade. The trade-off between exposure and liquidity is the subject of §4.3 and §4.4.

### 2.3 Three ways to tokenise

The SEC staff statement of 28 January 2026 gives a useful taxonomy [3]. A tokenised security is *issuer-sponsored* if the issuer or its transfer agent tokenises its own security, either issuing it in tokenised form or using the token in the transfer mechanics of a security whose official record is kept off-chain. Holders have direct rights against the issuer. It is *third-party-sponsored* if someone unaffiliated with the issuer tokenises it. That comes in two kinds. A *custodial* token is a security entitlement in tokenised form: the third party holds the securities and the token is the holder's indirect interest in them. A *synthetic* token is the third party's own obligation, giving economic exposure to the referenced security without ownership of it. Synthetic tokens may be structured notes, exchangeable shares or security-based swaps. The staff's message, summarised by one law firm as "new plumbing, same rules" [28], is that tokenisation does not move the regulatory perimeter: a tokenised share is still a share. Custodial holders keep the indirect rights of any holder through an intermediary; synthetic holders have no shareholder rights in the referenced issuer and depend on the sponsor's credit [3].

To these three, this paper adds a fourth common structure outside securities markets: an interest in a special-purpose company that owns and operates a physical asset, such as a rental house, sold as tokens. Its holder owns the company, not the house.

## 3. State of the art

### 3.1 The market in 2026

Tokenised assets grew fast from a small base. Token Terminal counted about $46.3 billion of tokenised real-world assets in late October 2026, with tokenised Treasury bills about $13.3 billion, yield strategies $11.6 billion and credit funds $5.7 billion. rwa.xyz, using a narrower definition, counted about $38–39 billion [1]. On 3 August 2026, rwa.xyz counted $16.16 billion in tokenised US Treasury products across 85 assets and about 62,948 holders. When the market first passed $15 billion, in May, the largest were Circle's USYC (about $3.0 billion), BlackRock's BUIDL (about $2.67 billion), Franklin Templeton's BENJI (about $2.45 billion) and Ondo's USDY (about $2.15 billion), and the five largest held about 71 per cent [2]. Token Terminal's narrower Treasury-bill category was $13.3 billion in October [1]; trackers' definitions differ. Of the four largest, three are fund shares with transfer agents; USDY is a secured note of an Ondo entity.

The largest tokenised flows are not on public chains at all. Broadridge's Distributed Ledger Repo platform, a permissioned ledger on which banks settle repurchase agreements against tokenised collateral, processed more than $8 trillion in July 2026, about $365 billion a day [18]. That is more in a day than all public-chain RWAs combined.

Tokenised shares grew as well, mostly in third-party form. Backed Finance's xStocks, tokens for US stocks backed one for one by the underlying shares and issued by a Jersey company, passed $10 billion of combined trading volume within six months of launch; their holders have creditor rights against the issuer, not ownership of the shares [25]. Kraken agreed to buy Backed in December 2025 [25]. By November 2026, tokenised stocks traded about $2.7 billion a week across 18 issuers [38].

### 3.2 Law catching up

**United States.** Most tokenisation fits existing securities law. The question has been state property law: who owns a digital asset and when a transfer is final. The Uniform Law Commission's 2022 UCC amendments added Article 12, which governs "controllable electronic records" and makes *control*, the power to use, transfer and exclude, the test of who has a property right, with a good-faith "qualifying purchaser" taking free of competing claims. By December 2025, 33 jurisdictions had adopted the amendments; New York signed them on 5 December 2025, and they took effect there on 5 June 2026 [7]. Tokenised securities remain under Article 8 when held through intermediaries; Article 12 governs native digital assets and some tokens that are not securities [3][7].

Federal regulators moved from tolerance to infrastructure in 2025–2026. On 11 December 2025 SEC staff gave DTC no-action relief for a three-year pilot in which participants can have security entitlements in Russell 1000 stocks, Treasuries and major index ETFs recorded on ledgers, as tokenised entitlements in DTC-registered wallets [4][5]. DTC's official records stay off-chain, DTC can reverse transfers through a controlling "root" wallet, and the tokens have no collateral value and no delivery-versus-payment link to a cash token [5]. The service went live on 28 October 2026 [31]. In March 2026 the SEC approved Nasdaq's rule letting tokenised shares trade on the same order book as traditional shares, fungible with them, with the same identifier and rights, and settling on the existing T+1 cycle; the rule works only within DTC's pilot [4]. On 17 September 2026 the SEC adopted a five-year conditional "innovation exemption" for on-chain trading of tokenised US equities: third-party tokens need 30 days' notice to the issuer, who may object, and synthetic tokens are excluded [30]. The first trade under it took place on 4 November 2026 [36]. In August 2026 SEC staff gave Franklin Templeton relief to let its funds hold shares of its on-chain money fund in self-custody. The letter describes the fund's official record as a "blockchain-integrated" system kept by the affiliated transfer agent: an internal database with private shareholder data, and public chains with transaction data, reconciled in real time into the master record. The transfer agent keeps administrative controls, using multiparty computation and multisignature keys, to correct errors, freeze or migrate records and restore the official record [6].

**England and Wales.** The Law Commission's 2023 report recommended recognising a third category of personal property, beyond things in possession and things in action, for digital assets such as crypto-tokens [8]. The Property (Digital Assets etc) Act 2025, which received Royal Assent in December 2025, confirms that a thing may be the object of property rights even if it is neither [9]. It leaves the content of those rights to the courts. For securities, the Digital Securities Sandbox lets firms operate digital securities depositories under modified rules. The government's Digital Gilt Instrument (DIGIT) pilot chose HSBC Orion as platform in February 2026 [11]; in July 2026 it set the first transaction for no later than the first quarter of 2027, with a link to the London Stock Exchange Group's settlement platform and a listing on the main market [10]. In November six lead managers were named and the Bank of England approved the link between the two depositories [32].

**Germany.** The Electronic Securities Act (eWpG) of 2021 let bearer bonds exist as entries in an electronic securities register; fund units followed in 2022, and from 15 December 2023 the Future Financing Act allowed registered shares as crypto securities (bearer shares only in a central register) [37]. A *crypto securities register* may be kept on a distributed ledger by a register keeper licensed and supervised by BaFin [13]. The register entry *is* the security, and the Act protects good-faith acquirers who rely on it. By the end of May 2026, 278 crypto-security issues worth about €1.3 billion had been made, 29 of them, worth about €71 million, in 2026 [12].

**Switzerland**, the reference case, created "ledger-based securities" in its DLT Act, adopted in 2020, whose provisions on them took effect on 1 February 2021: rights that exist only as entries on a ledger meeting statutory conditions, transferable only on that ledger, with good-faith protection [24].

**European Union.** The DLT Pilot Regime, in force since March 2023, lets market infrastructures trade and settle tokenised securities under exemptions. Uptake was limited. In June 2025 the European Securities and Markets Authority (ESMA) recommended making the regime permanent and relaxing its thresholds [14]. The Commission's December 2025 market-integration package kept it a pilot but proposed removing per-instrument caps and time limits, raising the overall cap to €100 billion and widening it to all financial instruments; negotiation continues [34].

### 3.3 What went wrong

The failures of tokenised real-world assets are instructive because they were failures of the path, not of the chain.

**FTX's stock tokens (2020–2022).** FTX sold tokens tracking US stocks, backed by shares held by CM-Equity AG in Germany, with FTX's Swiss affiliate as settlement counterparty. Holders received dividends but no voting rights. When FTX collapsed in November 2022 the Swiss affiliate was among the entities that filed for bankruptcy; CM-Equity said it did not redeem FTX tokens, describing itself as an infrastructure provider only [21]. The shares existed; the path from token to share ran through a failed exchange.

**Mirror Protocol (2021–2022).** Mirror issued synthetic stock tokens on Terra, collateralised by crypto-assets and priced by oracles. It was drained by an oracle exploit that went unnoticed for about seven months, worth about $90 million, and its collateral collapsed with Terra in May 2022 [23]. Nobody had a claim to any share.

**Robinhood's stock tokens (2025).** In mid-2025 Robinhood offered EU customers tokens tracking US stocks and, as a promotion, private companies including OpenAI and SpaceX. OpenAI said the tokens were not OpenAI equity; regulators sought information, and an ESMA official warned of the risk of investor misunderstanding [22].

**RealT in Detroit (2019–2026).** RealT sold tokens representing fractional interests in about 700 Detroit homes and apartment buildings, mainly to overseas investors. The City of Detroit sued over housing-code violations; in July 2025 a judge ordered rent paid into escrow, usable only for repairs. In February 2026 RealT told investors "the model no longer works," stopped almost all payouts, and its tokens traded far below their issue value [19][20]. In April 2026 a court-approved special fiduciary took control of the portfolio, with power to sell properties; about fifty were expected to be demolished [33]. The tokens moved perfectly; the houses needed roofs.

### 3.4 What central banks argue

The Bank for International Settlements (BIS) argued in 2025 that tokenisation's full benefit needs a "unified ledger," a shared programmable platform holding tokenised central bank money, commercial bank money and assets, so that settlement can be atomic and conditional [15]. Its 2026 report repeated the call and warned that stablecoins on public chains fall short on "singleness," par redemption against central bank money [16]. Paper 9 traced the forms of public money on ledgers. §4.4 below gives the unified-ledger argument a number.

### 3.5 The gap

The literature describes tokenisation's legal forms and its technical promise, but rarely joins them. Legal analyses list structures without pricing the links; technical analyses promise faster settlement without counting what netting it gives up. This paper does both, with simple models whose parameters are stated.

## 4. Investigation

### 4.1 Method

The investigation has four parts, all in a numpy script (`code/26-tokens-for-things/rwa.py`, Appendix A). First, a coding of the legal path from token to asset for each structure in each jurisdiction (Table 1). Second, a loss model over that path, with illustrative parameters (Table 2, Proposition 1). Third, a calibration of clearing margin to the US move to T+1 (Proposition 2). Fourth, a simulation of the liquidity atomic settlement needs, with and without reuse of incoming cash (Proposition 3). The proxy in this environment blocks chain data services, so on-chain figures come from published trackers; the legal coding is the author's reading of the statutes and official statements cited.

### 4.2 The legal path

**Table 1. What the token is, in law, by structure and jurisdiction.**

| Structure | United States | England and Wales | Germany | Who the holder bears |
|---|---|---|---|---|
| Native register: the ledger is the legal record | Issuer-sponsored security; the transfer agent's record governs, and may be kept partly on chain (Franklin) [3][6] | Possible within the Digital Securities Sandbox (DIGIT on HSBC Orion) [10][11] | Crypto security: the register entry is the security; good-faith acquisition from the register [12][13] | The issuer; the register keeper's operations |
| Mirrored token: the ledger reflects an off-chain register | Issuer-sponsored security with token in the transfer mechanics; off-chain record governs [3]. DTC's tokenised entitlements are of this kind [5] | Contract and trust; register governs | Not a crypto security unless the register is the ledger | The issuer; reconciliation between ledger and register |
| Custodial entitlement | Security entitlement under UCC Article 8, protected from the intermediary's creditors [3] | Beneficial interest under a trust | Custody claim; segregation under custody rules | Custodian and token platform; any shortfall |
| Synthetic or tracker | Linked security or security-based swap; holder is the sponsor's creditor [3] | Debt instrument; holder is a creditor | Debt instrument (often a certificate); holder is a creditor | The sponsor's credit, unless collateralised |
| Interest in an operated asset | Membership interest in an LLC; possibly a security | Shares or units in an SPV | Share in a company or fund | The operator and the asset |

Three patterns stand out. First, in every jurisdiction the token conveys exactly what the law of the record says. No jurisdiction gives a token rights the underlying arrangement lacks. Second, only the native-register row removes a link: the holder's claim is directly against the issuer, through the register. Every other structure adds at least one intermediary whose failure the holder bears. Third, the jurisdictions converge in substance. The US reached native registers through transfer agents and the SEC's taxonomy, Germany through a statute creating register securities, England through a sandbox and a property statute. The German and Swiss statutes are the most direct: they make the ledger entry the asset. The US and English routes keep a legal record off the chain, or partly off it, and let the chain reflect it.

The mirrored design deserves emphasis because it is how most tokenised Treasury funds work. Where a transfer agent keeps the official record and the token reflects it, the agent can correct, freeze or migrate tokens to match the record, as Franklin's letter describes [6]; DTC keeps the same power through its root wallet [5]. That is a strength for the holder whose key is lost or stolen, and a reminder that the token is not the asset. If the token and the record disagree, the record wins.

### 4.3 What each link costs

Each link between a holder and an asset can fail. Let link *i* fail with annual probability p_i and lose a fraction L_i of value if it does. The holder's expected annual loss from the path, beyond the risk of the underlying asset itself, is approximately

  EL = Σ_i p_i · L_i.

**Proposition 1 (the path prices the token).** A token's expected loss beyond its underlying is the sum, over the links in its legal path, of each link's failure probability times its loss given failure. Links whose failure leaves the holder's property segregated contribute delay and shortfall only; links whose failure leaves the holder an unsecured creditor contribute the full credit loss. A synthetic token on an unsecured sponsor therefore carries the sponsor's credit spread, whatever its chain.

Table 2 evaluates the sum with illustrative parameters. Sponsor default probabilities run from 0.2 to 3.5 per cent a year, of the order of investment-grade to single-B corporate defaults; unsecured recovery is set at 40 per cent; segregated custody loses 1–15 per cent in a custodian's failure (shortfalls and delay); the operated asset's operator and asset-level failures are set higher, with heavy losses.

**Table 2. Expected annual loss from the legal path, basis points of value (illustrative).**

| Structure | Low | Central | High |
|---|---|---|---|
| Native register | 0.0 | 0.5 | 10 |
| Mirrored token | 0.0 | 2 | 30 |
| Custodial entitlement, segregated | 0.2 | 4.5 | 60 |
| Collateralised tracker | 0.4 | 8 | 88 |
| Synthetic tracker, unsecured | 12 | 60 | 210 |
| Interest in an operated asset | 25 | 180 | 860 |

The numbers are assumptions. The ordering of the central values, or of any parameter set that treats like links alike, follows from the structure (the low and high ranges of neighbouring rows overlap): a link that leaves the holder's property segregated costs delay; a link that leaves the holder a creditor costs the credit loss; a link that leaves the holder an owner of an operating business costs that business's risks. Against a tokenised Treasury fund yielding a few per cent, a central synthetic cost of 60 basis points is a fifth or more of the yield. A tokenised Treasury bill that is a synthetic claim on a weak sponsor is not a Treasury bill.

The 2026 record fits this ordering. The largest tokenised Treasury products are issuer-sponsored fund shares or notes of established issuers [2], and their growth came after the structures most like a native register were available. The visible failures were in the costly rows: FTX's tokens (custodial chain through a failed exchange), Mirror (synthetic, collateralised by assets that collapsed) and RealT (operated asset) [19][21][23].

### 4.4 What faster settlement saves

The industry's main promise for tokenisation is faster settlement. What it saves depends on how exposure scales with the settlement cycle τ.

If a member's unsettled position is the net of τ days of roughly independent trades, it grows with √τ, and so does the margin to cover it. Moving from T+2 to T+1 should then cut margin by 1 − √(1/2) ≈ 29 per cent. The industry's after-action report found the NSCC clearing fund fell from about $12.8 billion to $9.8 billion, about 23 per cent, against the prior three-month average; against the prior one-month average the fall was about 20 per cent [29]. If part of the fund is fixed (minimums, charges unrelated to the cycle) and the rest scales with √τ, the 23 per cent fall implies that the scaling part was about 0.23/0.29 ≈ 79 per cent of the fund at T+2, and about 73 per cent of the $10 billion fund at T+1. The settlement cycle is not the whole of a CCP's risk horizon: margin also covers the period needed to close out a defaulter, which atomic settlement does not remove for positions still open. But atomic settlement removes the netted unsettled exposure itself.

**Proposition 2 (margin scales with the square root of the settlement cycle).** If netted unsettled exposure grows with √τ, a CCP's margin is M(τ) = F + S√τ. Calibrated to NSCC's 23 per cent fall from T+2 to T+1, S√2 / M(2) ≈ 0.79 (0.68 against the one-month average). Atomic settlement (τ → 0) would then cut the fund from about $10 billion at T+1 to about $3 billion (about $4 billion on the one-month calibration); settlement six hours after trade, to about $6.3 billion. If instead exposure grew linearly with τ, the scaling share would be 46 per cent and atomic settlement would leave about $7 billion.

Either way, faster settlement frees margin of a few billion dollars, not the whole fund, and the √τ law means the last steps from T+1 to same-day save less than the first. This is the saving. The next section is the cost.

### 4.5 What atomic settlement costs

Atomic settlement gives up netting. Each trade settles on its own, so the buyer must have cash and the seller the asset at the moment of each trade. If each buyer had to prefund every purchase in full, the liquidity required would be the value of all trading: of the order of $1–2 trillion a day for US equities, depending on how DTCC's $2.2 trillion counts the two sides, against $33.5 billion of netted obligations, about 66 times less [17].

But that comparison is wrong if cash received from one trade can pay for the next. With reuse, a participant needs only enough to cover the deepest point of its running cash position during the day: its peak cumulative deficit. For order flow that is equally likely to buy or sell, the reflection principle of random walks gives a clean answer: the expected deepest point of a participant's running position equals the expected size of its final net position. Summed over participants, atomic settlement with instant reuse therefore needs about as much liquidity as the total of absolute net positions, which is the quantity netting already leaves to settle. Measured against the cash that net payers alone deliver, which is half that total, the multiple is about two by construction.

The script checks this and asks what breaks it. One hundred to two hundred participants each make thousands of trades a day against a central counterparty, buying or selling with random sizes, so that netting removes about 97–99 per cent of gross value, as at NSCC. Table 3 reports the summed peak deficit under atomic settlement as a multiple of the total absolute net positions.

**Table 3. Liquidity for atomic settlement, as a multiple of total absolute net positions under deferred net settlement.**

| Case | Multiple |
|---|---|
| Atomic, no reuse of incoming cash (buyers prefund every purchase) | ~17× (half of gross, 35×) |
| Atomic, incoming cash reusable at once | ~1.0× |
| Incoming cash usable after a lag of 0.5% of the day | ~1.05× |
| … after 5% of the day | ~1.7× |
| … after 25% of the day | ~5× |
| Instant reuse, 20% of trades follow a morning-buy, afternoon-sell pattern | ~2× |
| Instant reuse, netting in batches of 200 trades | ~0.8× |

In a calibration run tuned to about 98.7 per cent netting, close to NSCC's figure, the summed peak deficit with instant reuse is about 1.1 times total absolute net positions. Reading NSCC's $33.5 billion as that total, atomic settlement with instant reuse would need roughly $35–40 billion of intraday liquidity; with no reuse, buyers would need to prefund every purchase, a trillion dollars or more.

**Proposition 3 (atomic settlement's liquidity cost depends on reuse).** Under atomic settlement, a participant's liquidity need is its peak cumulative deficit, not its gross outflow. For symmetric random order flow the expected peak deficit equals the expected absolute net position (reflection principle), so atomic settlement with instant reuse needs about the liquidity that deferred net settlement already needs. The multiple grows with the delay before incoming cash can be reused and with intraday patterns that put a participant's purchases before its sales: with the cash leg on a different ledger and a lag of a quarter of the day, it is about five.

Proposition 3 is the quantitative case for the unified ledger [15][16]. What makes atomic settlement affordable is not the speed of either leg but their being on the same ledger, so that cash received is cash available. A tokenised asset on a public chain paired with cash that settles through a bank wire hours later gets atomicity's liquidity cost without its benefit. Paired with tokenised deposits or stablecoins on the same chain, it gets both, at the price of trusting that cash token, which paper 6 and paper 9 examined. Batching recovers netting: settling in batches of 200 trades brings the multiple below one. An industry proof of concept reached a similar conclusion in 2026, finding that intraday batch settlement often outperformed trade-by-trade atomic settlement [35]. That is also why the largest working systems, such as Broadridge's repo platform, settle intraday on a shared ledger among a closed set of banks [18], and why DTC's tokenised entitlements, which have no delivery-versus-payment link to a cash token, leave settlement on the existing cycle [5].

The simulation simplifies. Order flow is random and symmetric, trades are against a single CCP, and neither the securities leg nor short sales are modelled; delivering securities would add a similar requirement on the asset side. Real order flow has stronger intraday patterns, which raise the multiple (Table 3). The robust conclusion is the shape: the liquidity cost of atomic settlement is set by reuse and lag, not by gross volume.

### 4.6 Where token and title diverge

A token and its legal title can diverge in three ways. The token can move without the title moving: a transfer on chain to a wallet the transfer agent has not approved, in a mirrored design, does not make the recipient a registered holder. The title can move without the token: a court order, an insolvency or an error correction changes the register, and the agent freezes or reissues the token to match [6]. Or the asset can change without either: a house deteriorates, a sponsor defaults, a fund's value falls, and the token still trades until the news arrives.

The first two are design choices with known answers. In every jurisdiction studied, the legal register wins. In native-register designs (German crypto securities, Swiss ledger-based securities) the two cannot diverge by construction, since the ledger is the register; the law instead protects good-faith acquirers and leaves the keeper liable for errors [12][13][24]. The third is the oracle problem of paper 13 in its plainest form. A token for a house is only as current as the last report about the house. RealT's tokens kept trading while the city's case against the properties built [19][20].

### 4.7 Findings

1. In all three jurisdictions, a token conveys what the law of its record says. Only native-register designs remove a link; every other structure adds an intermediary whose failure the holder bears (Table 1; coded).
2. The expected loss from a token's legal path is the sum of each link's failure probability times its loss given failure; synthetic and operated-asset structures cost one to two orders of magnitude more than native or segregated ones under illustrative parameters (Proposition 1; modelled).
3. Margin that scales with the settlement cycle was about 79 per cent of the US equity clearing fund at T+2 and about 73 per cent at T+1 (68 per cent on a one-month baseline); atomic settlement would cut the fund from about $10 billion to about $3 billion, or $7 billion under a linear model (Proposition 2; calibrated).
4. Atomic settlement needs about the liquidity netting already leaves to settle (total absolute net positions) if incoming cash is reusable at once, a reflection-principle result; it rises to about five times with a quarter-day lag between ledgers, and without reuse buyers must prefund all trading (Proposition 3; derived and simulated).
5. Tokenised Treasuries reached about $16 billion with about 63,000 holders, a mean holding near $257,000; the largest products are issuer-sponsored (reported [2]).

### 4.8 Sensitivity

Proposition 1's numbers are assumptions; its ordering is not. Doubling every failure probability doubles every row and leaves the order unchanged. The ordering would change only if segregated custody were routinely breached (losses near the unsecured case) or if a synthetic sponsor were as safe as the asset itself, for example a government or a fully collateralised and bankruptcy-remote vehicle, in which case it moves to the collateralised row.

Proposition 2 rests on one data point, the T+1 change. The 23 per cent fall may include other changes in the period, such as volatility, and the clearing fund includes components not modelled. On the one-month baseline the scaling share is 68 per cent and atomic settlement leaves about $3.9 billion. The models bracket the answer: atomic settlement leaves $3–7 billion of a $10 billion fund.

Proposition 3's multiple depends on the order-flow model. With 20 per cent of trades following a morning-buy, afternoon-sell pattern, the multiple doubles to about two (Table 3). It is lower with batching. The two cases that change the conclusion are a long lag between ledgers and the absence of reuse, both of which push the multiple towards gross.

## 5. The four lenses

### 5.1 Technical

The technical lens finds that tokenisation's real technical contribution is not the token but the shared record. A token on a public chain can be moved by anyone holding the key, at any hour, and read by anyone. That is valuable for collateral that must move quickly between parties who do not share a custodian; the use of tokenised Treasury fund shares as collateral on crypto exchanges and in decentralised finance (DeFi) is the clearest product-market fit so far. But public chains do not, by default, enforce who may hold a security. Every large tokenised fund uses allowlists, transfer restrictions and administrative keys that let the agent freeze or migrate tokens [6]. The design is a permissioned asset on a permissionless chain. Paper 1 asked what a blockchain is for; for real-world assets the answer is a common, always-open record of transfers whose legal force comes from elsewhere.

Atomic settlement is the technical promise with the clearest economics, and §4.5 shows it depends on where cash lives. Paper 15's question of who controls the upgrade path recurs here as who controls the agent's keys.

### 5.2 Economic

The economic lens explains why Treasuries came first. A Treasury fund share has a stable value, a known yield, a trusted issuer and an established legal form, so tokenisation adds mobility without adding much risk. It also gave crypto-native holders a way to earn the Treasury yield that stablecoins, by regulation, do not pass on (paper 6). Holders are few and large: 62,948 holders for $16.16 billion is a mean of about $257,000 [2]. This is a wholesale market serving trading firms, DAOs and exchanges, not retail investors.

The harder assets are the ones where tokenisation promised most: private credit, real estate, art, small companies. These are illiquid because information about them is costly and their value is disputed, not because their transfer is slow. A token speeds the transfer and leaves the information problem untouched. RealT shows the result: tokens that traded instantly for houses whose condition was known only to the city's inspectors [19]. Hernando de Soto argued that formal, registered title is what turns assets into usable capital [26]. A token without a reliable register behind it does the opposite: it gives the look of formal title without the substance.

Proposition 2's margin saving and Proposition 3's liquidity cost meet in an economic choice. At T+1 the US system holds about $10 billion of margin and settles about $33.5 billion of netted obligations a day. Atomic settlement with instant reuse would trade most of that margin for intraday liquidity of roughly the same size as the netted obligations, provided cash sits on the same ledger. Whether that is cheaper depends on the price of intraday liquidity, which a central bank sets. That is why central banks, not technologists, will decide how much of finance settles atomically.

### 5.3 Institutional

The institutional lens finds the incumbents absorbing tokenisation rather than being displaced by it. DTC tokenises entitlements it already records [5]. Nasdaq trades tokenised shares on its own book [4]. The UK's digital gilt runs on a bank's platform with a link to the exchange group's settlement system [10]. The largest tokenised funds are issued by the largest fund managers [2]. The intermediaries that tokenisation was once supposed to remove are the ones running it.

The jurisdictions differ more in route than in result. Germany and Switzerland wrote statutes that make the ledger entry the asset, the cleanest legal answer, but issuance has been modest: about €1.3 billion across 278 German issues by mid-2026 [12]. The US kept the transfer agent's record as the legal one and let tokens reflect it, which let the largest funds grow quickly. England confirmed digital assets as property [9] and runs securities through a sandbox. The EU's pilot regime, with tight limits, attracted little activity; ESMA asked for it to be made permanent and loosened [14], and the Commission proposed loosening it while keeping it a pilot [34]. The pattern suggests that legal clarity is necessary but not sufficient. Adoption followed the issuers and infrastructures that investors already trusted.

Paper 22 found that law reaches crypto through service, profit and control. Tokenised real-world assets are the case where that reach is complete: the asset is already regulated, and the token inherits its regulation.

### 5.4 Human and ecological

For people, the risk is misunderstanding. A token called "Apple stock" or "OpenAI" invites the belief that its holder owns a share. Under the SEC's taxonomy, a third-party synthetic token confers no shareholder rights and leaves the holder exposed to the sponsor [3]; regulators warned of misunderstanding when Robinhood's promotion reached retail customers [22]. The SEC's 2026 innovation exemption excludes synthetic tokens and lets issuers object to third-party tokens of their shares [30], a direct response to that risk. The RealT investors, many overseas, bought tokens for houses they would never see, in a city whose code enforcement they did not know. The tenants bore costs too: the city's case was about living conditions. Disclosure of which register is legal, whose insolvency the holder bears and what happens to the token in an insolvency would address most of this. These are the three questions this paper ends on.

The ecological lens finds little beyond the series' general findings. Tokenised assets on proof-of-stake chains and permissioned ledgers have small energy footprints (paper 25).

## 6. Synthesis

The paper's results support one conclusion and its corollary. The conclusion is that a token is a claim on a register, and its worth is the worth of the register and of each link to the asset. Tokenisation changes how a claim moves: faster, at any hour, between parties who share no custodian. It does not change what the claim is. Where the token is the register, as in German crypto securities or Swiss ledger-based securities, or reflects a register controlled by a trusted issuer, as in the large Treasury funds, the claim is about as good as the asset. Where the token is someone's promise, or an interest in an operated business, it is worth that promise or that business.

The corollary is that the benefits of tokenisation come from the shared ledger, not from the token. Atomic settlement removes exposure, and Proposition 2 puts its margin saving at a few billion dollars for US equities. Proposition 3 shows that its cost is reasonable only if cash and assets share the ledger, so that incoming cash can be reused at once. That is why the working systems are permissioned ledgers among banks (Broadridge's repo platform) or integrations by incumbents (DTC, Nasdaq), and why central banks argue for a unified ledger with central bank money on it. A public chain hosting tokenised assets with cash elsewhere gets the form of atomic settlement without its economics.

Taken together, these give three questions to ask of any token for a thing. Which register is the legal one, and is the token it or a reflection of it? Whose insolvency does the holder bear between the token and the asset? And does cash settle on the same ledger, so that atomicity is affordable? The answers predict the 2026 record: the funds that grew answer the first two well, and the failures answered them badly.

## 7. The strongest case against

**"Tokenisation is just a database migration; this paper overstates its novelty."** In part, yes, and the paper agrees: the large successes are incumbents moving their records onto ledgers. What is new is the public, always-open record that parties without a common custodian can use as collateral, and the possibility of atomic settlement. §4.5 shows that the second is valuable only under conditions incumbents control.

**"Synthetic tokens are fine if regulated and collateralised."** Agreed, and Table 2 has a row for them. A collateralised tracker with a security agent costs little more than custody. The objection supports the paper's point: the structure, not the token, sets the risk.

**"The loss parameters are invented."** They are illustrative and labelled so. The paper's claim is the ordering, which follows from what each link leaves the holder holding: property, a claim, or a business. Any parameter set that treats like links alike keeps it; only treating a segregated link as if it were unsecured, or a sponsor as if it were the asset, reverses it.

**"Proposition 3 ignores intraday credit."** Central banks already provide intraday credit to banks, which lowers the liquidity cost of any settlement design. That strengthens the paper's point that central banks decide how much atomic settlement is affordable. It does not change the comparison between same-ledger and cross-ledger designs.

**"The market is growing fast; this is too early to judge."** The paper's figures are 2026's. Growth would change Finding 5, not the legal path or the settlement trade-off.

## 8. What would change the conclusion

- A court treating a token on a public chain as conferring title against a conflicting off-chain register, in a mirrored design, would undercut Table 1's "the register wins."
- Evidence that segregated custody of tokenised assets fails often or with heavy losses would move the custodial row towards the synthetic one.
- Data on intraday liquidity use in a production atomic-settlement system would test Proposition 3's multiple.
- A second change in the US settlement cycle (to T+0) with published clearing-fund data would test Proposition 2.
- Substantial retail holding of tokenised securities, with holders' recoveries in a sponsor failure, would test Proposition 1 directly.

## 9. What is declined

The paper does not advise on any token, issuer or platform, or give legal advice. Its legal coding is a reading of statutes and official statements in three jurisdictions plus one reference case, not an opinion of counsel; tax, conflict-of-laws questions and the law of other jurisdictions are left out. It does not measure on-chain holdings directly: the proxy blocks chain data services, so it relies on published trackers. It treats stablecoins, the cash leg, only as they bear on settlement (papers 6 and 9), and leaves aside tokenised commodities and carbon credits (paper 37).

## Related papers in this series

Paper 13 (*The Problem of Outside Truth*) treats the oracle problem of which tokenisation is a legal case. Paper 6 (*Stablecoins After the Rules*) and Paper 9 (*Public Money on Public Ledgers*) treat the cash leg. Paper 22 (*Code, Law and Jurisdiction*) treats how law reaches crypto. Paper 18 (*Crossing Between Chains*) found that intent-based exposure is flow times settlement time, the same Little's-law logic as Proposition 2's exposure argument. Paper 15 (*Rollups and the Data Question*) treats who holds upgrade keys, the counterpart of a transfer agent's administrative keys.

## Appendix A. Computation

`code/26-tokens-for-things/rwa.py`, output in `output.txt`:

1. Proposition 1: expected annual loss Σ p_i L_i over each structure's links, with low, central and high parameters.
2. Proposition 2: margin model F + S√τ calibrated to a 23 per cent fall from T+2 to T+1 and a $3.0 billion change; projections for T+0.5, six hours and atomic; linear-in-τ alternative.
3. Proposition 3: M participants (100–200) with n trades a day (2,000–9,000), lognormal sizes, random signs; deferred net pay-in compared with the sum of peak cumulative deficits under atomic settlement, with no reuse, instant reuse, reuse after lags, intraday patterns and batching; 8–20 replications per case, means reported.
4. Market facts: total, holders, mean holding and concentration of tokenised Treasuries.

## Claim status summary

| Claim | Status |
|---|---|
| ~$38–46bn tokenised RWAs (Oct 2026), definitions differ | reported [1] |
| Tokenised Treasuries $16.16bn, 62,948 holders (3 Aug 2026); top five ~71% | reported [2] |
| SEC staff taxonomy: issuer-sponsored, custodial, synthetic; no shareholder rights for third-party holders | reported [3] |
| DTC pilot relief (Dec 2025); Nasdaq tokenised-share rule approved (Mar 2026) | reported [4][5] |
| Franklin's official record is blockchain-integrated, kept by its transfer agent with correction keys | reported [6] |
| 33 jurisdictions had adopted the 2022 UCC amendments by Dec 2025; New York effective 5 Jun 2026 | reported [7] |
| 278 German crypto-security issues, ~€1.3bn, by end-May 2026 | reported [12] |
| A token conveys what the law of its record says; only native registers remove a link | coded (Table 1) |
| Path loss ordering: native < mirrored < custodial < collateralised < synthetic < operated asset | modelled (Prop. 1), illustrative parameters |
| ~79% (T+2) / ~73% (T+1) of NSCC clearing fund scales with √τ; atomic leaves ~$3–7bn of ~$10bn | calibrated (Prop. 2) [29] |
| DTC tokenisation live 28 Oct 2026; SEC innovation exemption 17 Sep 2026 | reported [30][31] |
| Atomic settlement with instant reuse needs ~1× total absolute net positions (reflection principle), ~5× with quarter-day lag; without reuse, all of trading | derived and simulated (Prop. 3) |
| FTX, Mirror and RealT failures were path failures | reported [19]–[23]; interpretation |

## References

[1] Crypto Briefing (2026). Tokenized real-world asset market hits $46.3B as Treasuries lose their majority. 26 October 2026. https://cryptobriefing.com/tokenized-rwa-market-hits-46-billion/

[2] KuCoin News (2026). Tokenized US T-bills surpass $15B market cap in May 2026 (rwa.xyz data to 3 August 2026). https://www.kucoin.com/news/flash/tokenized-us-t-bills-surpass-15b-market-cap-in-may-2026

[3] US Securities and Exchange Commission, Divisions of Corporation Finance, Trading and Markets, and Investment Management (2026). Statement on tokenized securities. 28 January 2026. Summarised in Sidley Austin, "SEC staff unveils a playbook for tokenized securities." https://www.sidley.com/en/insights/newsupdates/2026/01/sec-staff-unveils-a-playbook-for-tokenized-securities

[4] Dechert (2026). SEC approves Nasdaq's tokenized securities trading proposal (order 34-105047, 18 March 2026; 91 Fed. Reg. 13900, 23 March 2026). 25 March 2026. https://www.dechert.com/knowledge/onpoint/2026/3/sec-issues-landmark-interpretation-on-the-application-of-federal.html

[5] Sidley Austin (2025). The Depository Trust Company gets SEC OK to tokenize securities. December 2025. https://www.sidley.com/en/insights/newsupdates/2025/12/the-depository-trust-company-gets-sec-ok-to-tokenize-securities-and-skip-key-regulations

[6] Faegre Drinker (2026). SEC staff issues no-action letter permitting Franklin Templeton funds' self-custody of shares in affiliated money market fund with blockchain-integrated recordkeeping. 19 August 2026. https://www.faegredrinker.com/en/insights/publications/2026/8/sec-staff-issues-no-action-letter-permitting-franklin-templeton-funds-self-custody-of-shares-in-affiliated-money-market-fund-with-blockchain-integrated-recordkeeping

[7] Alston & Bird (2025). New York signs 2022 UCC amendments. 9 December 2025. https://www.alston.com/en/insights/publications/2025/12/new-york-signs-2022-ucc-amendments

[8] Law Commission of England and Wales (2023). Digital assets: final report (Law Com No 412). https://lawcom.gov.uk/project/digital-assets/

[9] Property (Digital Assets etc) Act 2025 (c. 29). https://www.legislation.gov.uk/ukpga/2025/29/enacted ; The Block, "UK passes law officially recognizing crypto as third kind of property," 3 December 2025. https://www.theblock.co/news/regulation/2025-12-03-uk-new-law-crypto-property-381181

[10] HM Treasury (2026). Update on the Digital Gilt Instrument (DIGIT) pilot issuance. 16 July 2026. https://www.gov.uk/government/publications/update-on-the-digital-gilt-instrument-digit-pilot-issuance/update-on-the-digital-gilt-instrument-digit-pilot-issuance

[11] HSBC (2026). HSBC Orion awarded DIGIT platform mandate. 12 February 2026. https://www.hsbc.com/news-and-views/news/media-releases/2026/hsbc-orion-awarded-digit-platform-mandate

[12] Börsen-Zeitung (2026). Deutschland hat sich mit eWpG früh als relevanter Standort für digitale Finanzinstrumente positioniert. 10 June 2026. https://www.boersen-zeitung.de/banken-finanzen/deutschland-hat-sich-mit-ewpg-frueh-als-relevanter-standort-fuer-digitale-finanzinstrumente-positioniert

[13] BaFin. Crypto securities register keeping. https://bafin.de/EN/Aufsicht/FinTech/Geschaeftsmodelle/DLT_Blockchain_Krypto/Kryptowertpapierregisterfuehrung/Wertapierregister_node_en.html

[14] ESMA (2025). ESMA suggests amendments to the DLT Pilot Regime to make it permanent. 25 June 2025. https://www.esma.europa.eu/press-news/esma-news/esma-suggests-amendments-dlt-pilot-regime-make-it-permanent

[15] Bank for International Settlements (2025). Annual Economic Report 2025, chapter III: The next-generation monetary and financial system. https://www.bis.org/publ/arpdf/ar2025e3.htm

[16] Bank for International Settlements (2026). The path to the next-generation monetary and financial system lies in safeguarding trust in money. Press release, 23 June 2026. https://www.bis.org/press/p260623.htm

[17] DTCC (2025). 2024 Annual Report: National Securities Clearing Corporation. https://www.dtcc.com/annuals/2024/value/national-securities-clearing-corporation/

[18] The Block (2026). Broadridge's Distributed Ledger Repo platform processes $8 trillion in July volume. 11 August 2026. https://theblock.co/news/business/2026-08-11-broadridge-8-trillion-july-411365

[19] Michigan Public (2026). "The model no longer works": crypto landlord's Detroit enterprise is crumbling. 20 March 2026. https://www.michiganpublic.org/social-justice/2026-03-20/the-model-no-longer-works-crypto-landlords-detroit-enterprise-is-crumbling

[20] ClickOnDetroit (2025). Court order halts rent collection by Real Token until Detroit properties meet code standards. 23 July 2025. https://www.clickondetroit.com/news/local/2025/07/23/court-order-halts-rent-collection-by-real-token-until-detroit-properties-meet-code-standards

[21] 24/7 Wall St (2022). What happens to FTX's tokenized shares now? 15 November 2022. https://247wallst.com/investing/2022/11/15/what-happens-to-ftxs-tokenized-shares-now/

[22] Cointelegraph (2025). Robinhood's OpenAI, SpaceX tokens face EU scrutiny. https://cointelegraph.com/news/robinhood-openai-spacex-tokens-eu-investigation ; Benzinga (2025), "As Robinhood doubles up on tokenized stocks, EU securities watchdog executive flags risks of investor misunderstanding." https://www.benzinga.com/crypto/25/09/47443198/as-robinhood-doubles-up-on-tokenized-stocks-eu-securities-watchdog-executive-flags-risks-of-investor-misun

[23] The Block (2022). A $90 million DeFi exploit on Terra went unnoticed for seven months. 30 May 2022. https://www.theblock.co/post/149342/a-90-million-defi-exploit-on-terra-went-unnoticed-for-seven-months

[24] CoinDesk (2021). Switzerland's tokenized securities law ushers in new chapter for digital assets. 1 February 2021. https://www.coindesk.com/policy/2021/02/01/switzerlands-tokenized-securities-law-ushers-in-new-chapter-for-digital-assets

[25] Ledger Insights (2025). Kraken acquires Backed after xStocks tokenized securities volumes hit $10 billion. 2 December 2025. https://www.ledgerinsights.com/kraken-acquires-backed-after-xstocks-tokenized-securities-volumes-hit-10-billion/

[26] de Soto, H. (2000). *The Mystery of Capital: Why Capitalism Triumphs in the West and Fails Everywhere Else*. Basic Books.

[27] *The Involuntary Ledger: A Theory of Measuring a Civilization's Energy Through Its Residues* (2026). First anthology (Derivation of Value). `dov-papers/the-involuntary-ledger.md`.

[28] A&O Shearman (2026). SEC staff statement on tokenized securities: new plumbing, same rules. https://www.aoshearman.com/en/insights/ao-shearman-on-fintech-and-digital-assets/sec-staff-statement-on-tokenized-securities-new-plumbing-same-rules

[29] SIFMA, ICI and DTCC (2024). T+1 after-action report. https://www.dtcc.com/press-releases/2024/sifma-ici-and-dtcc-release-t1-after-action-report

[30] White & Case (2026). SEC creates five-year conditional innovation exemption for on-chain trading of tokenized US equities (release 34-106402, 17 September 2026). https://www.whitecase.com/insight-alert/sec-creates-five-year-conditional-innovation-exemption-onchain-trading-tokenized-us

[31] DTCC (2026). DTCC Tokenization Service goes live. 28 October 2026. https://www.dtcc.com/press-releases/2026/dtcc-tokenization-service-goes-live

[32] HM Treasury (2026). UK moves closer to launching first digitally native government bond. November 2026. https://www.gov.uk/government/news/uk-moves-closer-to-launching-first-digitally-native-government-bond

[33] Michigan Public (2026). Crypto real estate company cedes control of portfolio to third party. 2 May 2026. https://www.michiganpublic.org/economy/2026-05-02/crypto-real-estate-company-cedes-control-of-portfolio-to-third-party

[34] Taylor Wessing (2026). DLT Pilot Regime reform. June 2026. https://www.taylorwessing.com/en/insights-and-events/insights/2026/06/dlt-pilot-regime-reform

[35] SIFMA (2026). The future of markets: analyzing atomic settlement in equities markets. June 2026. https://www.sifma.org/news/blog/the-future-of-markets-analyzing-atomic-settlement-in-equities-markets

[36] Crypto Briefing (2026). Canton's CNTN becomes first tokenized US stock traded under SEC exemption. November 2026. https://cryptobriefing.com/canton-cntn-first-tokenized-us-stock-sec/

[37] BTC-Echo (2023). Die elektronische Aktie ist da: was ist zu beachten? https://www.btc-echo.de/news/die-elektronische-aktie-ist-da-was-ist-zu-beachten-180123

[38] Crypto Briefing (2026). Coinbase tokenized equities reach 34 percent of spot share. November 2026. https://cryptobriefing.com/coinbase-tokenized-equities-34-percent-spot-share/

---

*Tokens for Things, v0.2, 9 December 2026. v0.2 changes after a fresh-reviewer cold read and reference audit: Proposition 3 restated around the reflection principle (atomic settlement with instant reuse needs about the netted obligations, ~1× total absolute net positions, not "2× pay-in", which held by construction); no-reuse case corrected to all of trading; the $33.5bn read as two-sided netted obligations; Proposition 2 recalibrated to the after-action report ($12.8bn → $9.8bn), with a one-month baseline (68%) and the close-out horizon noted; Proposition 1's robustness claim limited to central values; DTC's tokens recoded as mirrored (off-chain record, root wallet, no DvP link); added the SEC innovation exemption, DTCC's live service, DIGIT progress, RealT's fiduciary, the EU Commission's pilot-regime proposal and SIFMA's batch-vs-atomic finding; German eWpG and Swiss dates corrected; "plumbing" quote attributed; Treasury figures dated.*

*Corrected in place, 18 December 2026: the NSCC calibration starts from the report's $12.8 billion; the six-hour figure is $6.3 billion. See the errata.*
