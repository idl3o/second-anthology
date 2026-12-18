---
title: "Who Crypto Serves"
subtitle: "Remittances, saving under inflation, access for the unbanked, and the losses to scams and speculation, read together: where the benefits fall, where the harms fall, and why they are not the same people"
series: "The Second Anthology"
part: "V. Governance, institutions and people"
number: 29
version: "v0.2 (draft)"
date: 2026-12-08
kind: "Original investigation (a remittance cost stack, the parallel-rate gain, a saver's choice under inflation, a harm ledger from US complaint data, a global scale comparison, and a model of why most retail investors lose), with a literature synthesis on adoption, inclusion and fraud"
---

# Who Crypto Serves

*Remittances, saving under inflation, access for the unbanked, and the losses to scams and speculation, read together: where the benefits fall, where the harms fall, and why they are not the same people*

The Second Anthology · Paper 29 · v0.2 draft · 8 December 2026

---

## Abstract

Claims about who cryptocurrency serves come in two kinds that rarely meet. One says it serves migrants sending money home, savers escaping inflation and the 1.3 billion adults without a bank account. The other says it mainly serves speculators and criminals, and harms the people they target. This paper reads the evidence for both together. It reviews adoption data from Chainalysis's 2025 and 2026 indices and Pew's 2026 US survey, the World Bank's remittance-cost and financial-inclusion data, a 2026 Banca d'Italia field test of stablecoin remittances, the El Salvador bitcoin experiment, the BIS's evidence that most retail app users lost money, and fraud data from the FBI, Chainalysis and the UN Office on Drugs and Crime. The investigation has six results. First, in a stablecoin remittance the on-chain leg costs about 0.4 per cent of a global average cost of 6.36 per cent; the rest of the cost sits in on- and off-ramps and exchange spreads, so the chain cannot by itself deliver cheap remittances. Second, where capital controls create a gap between official and parallel exchange rates, the gap dwarfs any fee: in Argentina in September 2023 a dollar sold at the parallel rate fetched 129 per cent more pesos. Third, a dollar stablecoin protects a saver in a high-inflation economy in the way a dollar bank account would, while bitcoin, at plausible volatility and with no drift assumed, loses more than a fifth of its dollar value in a given year with a probability near one half (3 to 13 per cent at its 2015–2022 drift). Fourth, US complaints in 2025 recorded $11.4 billion of crypto-related losses, 54 per cent of all losses reported to the FBI, with people aged 60 and over bearing 39 per cent of them though few in their age group use crypto. Fifth, even if every remittance to low- and middle-income countries fell from today's average cost to the 3 per cent target, the saving, roughly $23 to $25 billion a year, would be of the same order as one year's estimated crypto scam revenue. Sixth, a majority of retail investors under water can arise from volatility alone only when an asset's median holding shrinks: with volatility near bitcoin's and zero arithmetic drift (a median that falls about 30 per cent a year), three-quarters of entrants are under water, but at bitcoin's realised 2015–22 growth the share is under a fifth, so the BIS finding reflects late entry and a measurement date near a trough. The paper concludes that crypto's measurable service is largest where states' monetary and capital regimes fail, that its reported harms fall mostly on different people, heavily on older people in richer countries and on trafficked workers in scam compounds, and that the two cannot be netted against each other.

## Plain-language summary

People say crypto helps the poor: cheaper money transfers home, protection from inflation, a bank account for people who have none. People also say crypto mostly enriches speculators and scammers. Both sides are partly right, and this paper puts their evidence side by side.

On transfers, the blockchain part of a stablecoin payment is cheap, but getting money in and out of crypto, through exchanges and agents, is where most of the cost lies, and a 2026 test by Italy's central bank found stablecoin transfers sometimes cheaper and sometimes dearer than ordinary services. Crypto's big advantage appears where governments hold an artificial exchange rate: in Argentina in 2023, dollars sold on the parallel market fetched more than twice as many pesos as the official rate, and crypto made that market easy to reach.

On inflation, a digital dollar protects savings much as a dollar account would. Bitcoin is a different matter: its price swings mean a saver has a large chance of losing a big share in any one year. And most retail investors losing money, as central bankers have found, owes more to when people bought than to the asset itself.

On harm, Americans reported $11.4 billion lost to crypto-related fraud in 2025, more than half of all the internet-crime losses the FBI recorded, and people over 60 reported losing about $99,000 per complaint. Worldwide, crypto scams took an estimated $17 billion, much of it through scam compounds in Southeast Asia staffed partly by trafficked workers.

The people who gain and the people who lose are mostly not the same. The paper's conclusion is that crypto serves people let down by their own country's money, and harms people targeted by organised fraud, and that these two facts should be judged separately rather than added up.

## 1. The question

Earlier papers in this series asked what blockchains are for (paper 1) and what money must do (paper 5). This paper asks the question from the other end: for whom, in practice, does it work? A technology can be well designed and still serve its users badly, or serve some people and harm others. The answer matters for builders, who choose which users to build for; for policymakers, who weigh benefits against harms; and for the users themselves.

The question has three parts. Who uses crypto, and where? What does it do for them that alternatives do not, measured in money? And who bears its harms, measured the same way? The paper looks at four claimed benefits, remittances, saving under inflation, access for the unbanked and investment returns, and at two harms, fraud and speculative loss. It ends by asking whether benefits and harms can be compared, and argues they can be compared in scale but not netted.

The paper's answer, in brief: the measurable benefits concentrate where monetary or capital regimes fail; most of the cost of moving money lies off-chain; the harms concentrate on different people; and a majority of retail investors losing money is what volatility predicts.

## 2. Background

### 2.1 Terms

A *remittance* is money sent by a migrant to family in another country. Its cost is usually measured as the total of fees and exchange-rate margin as a share of a $200 transfer. An *on-ramp* converts local money into crypto; an *off-ramp* converts it back. A *stablecoin* is a token designed to hold a fixed value, usually one US dollar (paper 6). The *parallel* or *informal* exchange rate is the rate at which money changes hands outside official channels when a government fixes or rations foreign exchange; the gap between the two rates is called in Argentina the *brecha*.

*Financial inclusion* is measured by the World Bank's Global Findex as the share of adults with an account at a financial institution or a mobile-money provider. The *unbanked* are adults with neither.

*Volatility drag* is the gap between an asset's average return and the growth of its typical (median) holding: for an asset whose log price moves with volatility σ, the median grows at the average rate less σ²/2. For an asset as volatile as bitcoin has been, the drag is large.

### 2.2 First principles

Three questions organise this paper. Who bears the cost when things go wrong? Here, the question is literal: whose money is lost. What does the system assume about the world outside it? Every benefit measured here depends on outside conditions: inflation, capital controls, the cost of cash agents. And what does the system replace? A blockchain payment competes with banks, money transfer operators, mobile money and cash, and its value to a user is the difference, not the absolute.

## 3. State of the art

### 3.1 Who uses crypto

Chainalysis publishes an annual index of grassroots adoption from on-chain and service data. Its 2025 index, which weighted activity by purchasing-power-adjusted GDP per capita across 151 countries, ranked India first, followed by the United States, Pakistan, Vietnam, Brazil and Nigeria [1], [2]. Its 2026 index, published on 23 September 2026, was rebuilt on four equally weighted measures across 117 countries and ranked Brazil first, then the United States, Nigeria, Japan, South Korea, India, Ukraine, Thailand, South Africa and Canada [3]. The change of method moved countries sharply, which is a caution: adoption rankings depend on how adoption is defined. The 2026 report also found stablecoins carrying 32.1 per cent of Latin America's cross-border crypto value and 22.1 per cent of its domestic peer-to-peer transfers, Mexico's monthly cross-border stablecoin flows at about $1.8 billion, roughly four times the early-2024 pace, and global cross-border stablecoin value up 77.5 per cent to $220 billion, with typical payments near $3,000 [3].

In the United States, Pew Research found in January 2026 that 19 per cent of adults had ever invested in, traded or used cryptocurrency, up from 16 per cent in 2021; the survey ran from 20 to 26 January 2026. Use rose with income (27 per cent of upper-income adults, 16 per cent of lower-income) and fell with age (28 per cent of those aged 30 to 49, 10 per cent of those 50 and over) [4].

Cross-country studies relate adoption to institutions. An IMF working paper found crypto usage significantly associated with higher perceived corruption and more intensive capital controls [5].

### 3.2 Remittances

Remittances to low- and middle-income countries reached an estimated $685 billion in 2024, with India ($129 billion), Mexico ($68 billion), China, the Philippines and Pakistan the largest recipients [6]. The World Bank's Remittance Prices Worldwide put the global average cost of sending money at 6.36 per cent in its August 2025 update [7], against a Sustainable Development Goal target of 3 per cent; sending $200 to sub-Saharan Africa cost 8.46 per cent in the third quarter of 2025 [7], about 9 per cent in the round figure IMF staff use [8]. These are simple averages for a $200 transfer; volume-weighted costs are lower, because large corridors and digital services are cheaper. The International Fund for Agricultural Development put remittances to low- and middle-income countries at $728.6 billion in 2025 [22].

The most direct test of stablecoin remittances is a Banca d'Italia study published in July 2026, which sent transfers of 200 USDC across ten corridors on 24 and 26 March 2026, between Italy and Argentina, Brazil, South Africa, the UAE and Japan in each direction [9]. End-to-end costs ranged from about 0.3 per cent to about 9 per cent; the lowest, Italy to Argentina, was flattered by valuing pesos at the official rather than the parallel rate. The on-chain transfer averaged 0.4 per cent and was the cheapest step; exchange fees, exchange-rate spreads and fiat deposit and withdrawal charges made up nearly all the rest. Against a leading money transfer service, USDC was cheaper in some corridors (Brazil to Italy, 2.21 per cent against 4.68 to 4.89 per cent) and dearer in others (Argentina to Italy, Italy to the UAE). The authors found no consistent cost advantage, and concluded that the largest gain would come if recipients could spend stablecoins directly, removing the off-ramp.

For Nigeria, IMF staff reported in June 2026 that the country received about $59 billion in crypto inflows between July 2023 and June 2024 and has taken roughly 60 per cent of sub-Saharan Africa's stablecoin inflows since 2019, and described stablecoins as a response to persistent cross-border payment frictions rather than a passing trend [8].

### 3.3 Inclusion

The Global Findex 2025 found nearly 80 per cent of adults worldwide with an account, up from 50 per cent in 2011, and about 1.3 billion still unbanked, of whom about 900 million have a mobile phone and 530 million a smartphone [10]. The benchmark for a technology that served the unbanked is mobile money: Suri and Jack (2016) estimated that access to M-Pesa lifted about 194,000 Kenyan households, some 2 per cent, out of extreme poverty, with larger effects for households headed by women [11].

The largest test of crypto as an inclusion tool was El Salvador's 2021 law making bitcoin legal tender, with a government wallet, Chivo, and a $30 bonus. A nationally representative survey of 1,800 households by Alvarez, Argente and Van Patten found that about half of households downloaded the app, but more than 60 per cent of early downloaders made no transaction after spending the bonus; only 20 per cent of firms accepted bitcoin despite the legal requirement, and 88 per cent of those converted it to dollars [12]. Those figures were measured while acceptance was mandatory; in January 2025, as part of an agreement with the IMF, El Salvador amended the law to make acceptance voluntary.

### 3.4 Investment returns

The Bank for International Settlements assembled daily data on retail use of crypto exchange apps in 95 countries from 2015 to 2022 [13]. It found that rising bitcoin prices drew new users, about 40 per cent of them men under 35, and estimated that 73 to 81 per cent of retail investors had likely lost money on their initial investment by late 2022. A companion bulletin found that during the Terra and FTX collapses, large investors sold while smaller retail investors bought, and that a majority of app users in nearly all economies made losses on their bitcoin holdings [14].

### 3.5 Fraud

The FBI's Internet Crime Complaint Center received 181,565 crypto-related complaints in 2025 reporting $11.4 billion of losses, out of $20.9 billion of losses across all categories [15]. Investment fraud accounted for $7.2 billion; people aged 60 and over for $4.4 billion; crypto ATMs and kiosks for $389 million. Chainalysis estimated global crypto scam revenue in 2025 at about $17 billion, a record, projecting from about $14 billion observed on-chain, with the average scam payment rising from $782 to $2,764 and impersonation scams using deepfakes of officials growing more than fourteenfold [16]. The UN Office on Drugs and Crime estimated in July 2026 that scam operations cost victims in East and Southeast Asia, Australia and New Zealand between $88 billion and $114 billion in 2025, with much of the money moving through crypto and people from at least 80 countries identified inside scam compounds [17]. Not all of that is crypto, and the estimates overlap; they are different measures of a large and growing industry. Even the two crypto figures do not nest: the FBI's $11.4 billion of US complaints is two-thirds of Chainalysis's global estimate because the FBI counts reported losses of all crypto-related kinds, while Chainalysis counts on-chain flows to addresses it attributes to scams.

## 4. Investigation

The investigation combines published figures with simple models. Each section states which numbers are measured, which reported and which assumed. The script is `code/29-who-crypto-serves/serve.py`; its output is `output.txt`.

### 4.1 Where the cost of a remittance lies

A stablecoin remittance has four legs: the sender's on-ramp, the chain transfer, the recipient's off-ramp, and the exchange-rate spreads at each conversion. The Banca d'Italia test measured the chain leg at about 0.4 per cent of the amount [9].

**Proposition 1 (the ramp bound).** A crypto route is cheaper than an incumbent channel costing C only if its on-ramp, off-ramp and exchange spreads together cost less than C minus the chain leg. Against the global average of 6.36 per cent, the ramps must cost less than 5.96 per cent; against sub-Saharan Africa's 8.46 per cent, less than 8.06 per cent (output §1).

*Derivation.* The route's total cost is the sum of its legs; it beats C if and only if that sum is below C. ∎

The proposition is arithmetic, and its point is where it locates the problem. The chain's own cost is about 6 per cent of the average remittance cost; the other 94 per cent is in conversion and cash handling, which a blockchain does not touch. The test's results bear this out: where ramps were cheap and domestic instant payments existed, as in Brazil, USDC beat the comparator by about 2.5 points; where funding required a credit card, as from the UAE, a 3.8 per cent surcharge made it dearer; where off-ramps ran through slow bank transfers, as in South Africa, it took one to two business days, though at 5.44 per cent it still beat the World Bank's 15.23 per cent average for that corridor [9]. Crypto remittances tend to be cheapest where the rest of the financial system is already good, which is not where the poorest recipients live; South Africa, where crypto beat a very expensive incumbent despite slow rails, shows the other route to a saving.

The off-ramp is the constraint the Banca d'Italia authors named, and it has a deeper form. The first anthology of this project notes, following the transaction-cost literature, that where conversion between two monies costs something in proportion to the amount, the cost bounds the price between them and never sets it: the band of possible prices has a width equal to the round-trip cost [18]. A remittance family that must convert stablecoins to local cash pays the off-ramp leg every time, and the round trip bounds how far the token's local price can drift from the exchange rate. One that can spend the stablecoin directly does not, which is why the study's authors saw the largest gain in direct spending, and why, in economies where merchants accept dollar tokens, the token is beginning to act as money rather than as a channel.

### 4.2 The parallel-rate gain

When a government fixes its exchange rate below the market's, an official remittance channel converts dollars at the official rate, while a stablecoin sold for local cash fetches the parallel rate. On 29 September 2023, Argentina's official rate was 350 pesos to the dollar and the parallel rate 800, a gap of 128.6 per cent [19]. A $200 remittance received through official channels became 70,000 pesos; the same $200 sent as a stablecoin and sold at the parallel rate became 160,000 (output §2).

That gain is large beside any fee: a 6.36 per cent fee is a rounding error against a 129 per cent gap. Where controls bind, the exchange rate, not the fee, decides the channel, and crypto is the most accessible route to the parallel market. Two caveats matter. The gain is not created by crypto; parallel markets existed before it, through cash dollars and informal brokers. Crypto lowers the cost of reaching them. And the gain is a transfer as much as a saving: the official rate is a policy that taxes holders of foreign currency, and crypto lets households avoid the tax. Whether that serves the country depends on one's view of the policy. Argentina's December 2023 devaluation narrowed the gap, but it widened again to about 50 per cent in mid-2024 and closed only after controls on individuals were lifted in April 2025; in 2026 it is near zero, and with it this particular benefit has gone; Argentina's on-chain activity nevertheless grew 15.3 per cent in the year to June 2026 [3], suggesting that other uses, such as dollar saving, had taken over.

### 4.3 Saving under inflation

Argentina's consumer prices rose 117.8 per cent in 2024 [20] and Nigeria's 34.8 per cent [21]. Cash held for the year lost 54 per cent and 26 per cent of its real value respectively (output §3).

A dollar stablecoin keeps its dollar value, less US inflation of about 3 per cent. In local real terms its return depends on whether the local currency depreciated against the dollar faster or slower than local prices rose, which is the same question that governs a dollar bank account or dollar notes under a mattress. In Argentina in 2024 the answer was unfavourable: the official peso rate moved only from about 808 to about 1,032 to the dollar while prices more than doubled, so a dollar kept 59 per cent of its local purchasing power, against 46 per cent for peso cash (output §3, at approximate official rates). The dollar still beat the peso, but by much less than the inflation rate suggests, because the peso appreciated in real terms. A dollar hedge protects against depreciation, not against inflation as such. The stablecoin's distinctive advantage is access, not economics: where dollar accounts are restricted or banks distrusted, a phone wallet holding a dollar token is easier to obtain than either. The risks are the issuer's (paper 6) and the wallet's.

Bitcoin is a different instrument. Modelling its dollar price as lognormal with zero drift for illustration, a saver holding it for one year loses more than 20 per cent of its dollar value with probability 42 per cent at an annual volatility of 0.5, and 51 per cent at 0.7; more than half its value with probability 13 and 26 per cent (output §3). At the arithmetic drift of 0.82 used in §4.6, the same model gives a loss of more than a fifth with probability 3 and 13 per cent. These volatilities are assumptions in the range bitcoin has shown, not forecasts. With Nigeria's 2024 inflation, cash lost 26 per cent for certain; bitcoin at the higher volatility had about even odds of losing more than 20 per cent. Bitcoin can be a hedge against long-run monetary debasement for savers who can wait out its swings. It is a poor store of a household's next year of food money.

### 4.4 The harm ledger

The FBI's figures [15] allow a rough per-user calculation for the United States (output §4). The mean loss per crypto-related complaint was about $62,600; per investment-fraud complaint, about $117,000; per complaint from someone aged 60 or over, about $98,800; per crypto ATM complaint, about $28,900. These are means over people who complained, a minority of victims, so they describe the size of reported losses, not their frequency.

Dividing by the number of Americans who have ever used crypto, about 19 per cent of roughly 260 million adults [4], or about 49 million people, gives reported crypto-related losses of about $230 per ever-user per year, and 3.7 complaints per 1,000 ever-users. The comparison is loose in both directions: some victims, especially of investment scams, became crypto users only when the scammer told them to buy, and many victims do not report.

Two features stand out. Crypto-related losses were 54 per cent of all losses reported to the FBI in 2025, from a technology used by a fifth of adults. And people aged 60 and over bore 39 per cent of crypto-related losses, though on Pew's figures they are a small minority of users: only 10 per cent of Americans aged 50 and over have used crypto [4], which puts people over 60 at roughly one in eight ever-users. The comparison mixes age bands and measures, a share of losses against a usage rate, and is indicative only. The ATM figures show the mechanism for some of them: kiosks that convert cash to crypto are a favourite tool of scammers who direct older victims to deposit their savings. Some victims, especially of kiosk scams, appear to have been recruited into crypto by the scam itself; the complaint data do not say how many.

Globally, the human cost has another dimension. The UNODC's account of scam compounds staffed partly by trafficked workers [17] means that some of crypto's fraud is produced by forced labour, so its victims include the people made to run the scams as well as the people scammed.

### 4.5 Comparing the sums

Remittances to low- and middle-income countries totalled about $685 billion in 2024 [6]. If every dollar of them moved from the 6.36 per cent average to the 3 per cent target, by any channel, families would save about $23 billion a year; at IFAD's 2025 volume of $728.6 billion [22], about $24.5 billion (output §5). That is a rough ceiling rather than a strict bound, because the 6.36 per cent is a simple average for a $200 transfer and the volume-weighted cost is lower, which makes the true ceiling smaller. A crypto channel carrying 20 per cent of remittances at 2 points cheaper than the average would save about $2.7 billion a year; one carrying half at the full 3.36 points, about $11.5 billion.

Chainalysis's estimate of crypto scam revenue in 2025 was about $17 billion [16]. At a saving of 2 points, crypto would need to carry 124 per cent of all remittances, which is impossible, for the savings to match it (output §5).

**Proposition 2 (scale, not net).** At present volumes and costs, a rough ceiling on the remittance saving any technology could deliver is of the same order as one year of estimated crypto scam revenue.

The comparison is one of scale and the paper does not net the two. The sums fall on different people: savings go to families receiving remittances, mostly in lower-income countries; reported scam losses fall heavily on older people in richer countries and on victims across Asia. Welfare does not add across such groups without a judgement about whose dollar counts for how much, and a dollar saved by a family on $5 a day is worth more to them than a dollar lost is to a retiree with savings, but a retiree who loses their savings is not consoled by that. The comparison also leaves out the benefits of sections 4.2 and 4.3, which may be large for the households concerned but are hard to total, and harms other than fraud.

### 4.6 Why most retail investors lose

The BIS finding that 73 to 81 per cent of retail app users likely lost money [13] is often read as evidence of bad timing: people bought near peaks. The script asks how much of it needs timing at all (output §6).

**Proposition 3 (volatility drag).** If an asset's price follows a geometric random walk with arithmetic drift μ and volatility σ, an investor who buys at a random time and holds for T years is under water with probability Φ((σ²/2 − μ)√T/σ). When σ²/2 exceeds μ, a majority lose, with no bad timing at all.

*Derivation.* The log return over T is normal with mean (μ − σ²/2)T and standard deviation σ√T; the investor is under water if it is negative. ∎

With σ = 0.8, σ²/2 is 0.32. With zero arithmetic drift, so that the median holding falls by about 30 per cent a year, averaging over holding times up to seven years, 75 per cent of uniformly timed entrants are under water at the end; with arithmetic drift 0.3, which leaves the median roughly flat, 52 per cent; with drift 0.82, a median growth of about 0.5 a year in log terms, roughly bitcoin's record from 2015 to 2022, only 15 per cent (output §6). The simulated paths agree. Adding entry that follows recent returns, so that more people buy after rallies, raised the loser share to 77 to 80 per cent at zero drift, 57 per cent at drift 0.3 and 17 to 19 per cent at drift 0.82, even though returns in the model are unpredictable, because buying after rallies concentrates purchases at a path's local highs, measured against that path's end price. The effect is specific to one realised history measured at a common date, which is the BIS's situation; pooled across many histories, where heavy entry after a rally is followed by further gains as often as by losses, it vanishes (78 against 76 per cent at zero drift; output §6). It describes what happened, not what an entrant should expect.

So volatility alone does not explain the BIS figure. A majority under water follows from volatility only when the arithmetic drift is below σ²/2, that is, when the median holding shrinks. At bitcoin's realised 2015–22 growth the model gives under a fifth, so the BIS's 73 to 81 per cent reflects what the BIS itself documented: entry concentrated after price rises, in 2021, and a measurement date in late 2022, near a trough. The lesson for a retail investor is narrower than "most people lose": in a volatile asset, when you buy and when you are measured matter more than the long-run average return, and a rally that draws you in is weak evidence about what follows.

### 4.7 Worked examples

*A Mexican worker in Texas sending $300 a month home.* Mexico is the second-largest remittance recipient [6] and its cross-border stablecoin flows have quadrupled since early 2024 [3]. If the worker's money transfer service charges 5 per cent and a stablecoin route with cheap ramps on both sides costs 2 per cent, the saving is about $108 a year. If the family must take the stablecoin to a cash agent charging 3 per cent, the saving disappears (Proposition 1).

*A Lagos saver with 500,000 naira.* With 34.8 per cent inflation, holding naira lost about a quarter of its real value in 2024. Moving to a dollar stablecoin protected the dollar value; whether it protected purchasing power in naira depended on the exchange rate's path, as for any dollar holding. Moving to bitcoin gave roughly even odds of losing more than a fifth in dollar terms in the year (section 4.3).

*A retired American contacted by a stranger online.* After weeks of friendly messages the stranger suggests a crypto investment, directs the retiree to a kiosk to convert cash, and shows fake gains on a website. The FBI's mean reported loss for complainants aged 60 and over was about $99,000 [15]. The retiree had never owned crypto before the scam.

## 5. The four lenses

### 5.1 Technical

The technical contribution to the benefits is narrower than claimed. A blockchain moves a dollar token across borders for a fraction of a per cent [9], settles in minutes, and runs every day. But the cost of a remittance lies mostly in conversion to and from local money (Proposition 1), which is a problem of local payment systems, agents and regulation. Where instant domestic payments exist, as in Brazil, crypto routes work well; where they do not, they inherit the same frictions. The technical contribution to the harms is also specific: irreversible transfers and pseudonymous addresses make crypto the preferred payment rail for fraud that persuades victims to pay, and kiosks give scammers a cash on-ramp.

### 5.2 Economic

Crypto's largest measurable benefits are arbitrage against failing policy: the parallel-rate gain under capital controls (section 4.2) and dollar access under inflation (section 4.3). These are real gains to households, and also transfers away from the state's monetary or exchange regime. They shrink when the policy is fixed: Argentina's gap closed after controls on individuals were lifted in 2025. For investors, volatility drag makes a majority of losers the default only for assets whose median holding shrinks (Proposition 3); for bitcoin's actual history the BIS's majority of losers came from entry that followed price and a measurement near a trough. The economics of fraud are those of an industry with low marginal cost and high reach: the average scam payment more than tripled in 2025 [16], and the compounds that produce it operate at industrial scale [17].

### 5.3 Institutional

Adoption correlates with capital controls and perceived corruption [5], though the 2026 index's top ten includes several rich democracies [3], and crypto's most measurable benefits are workarounds for failing institutions. That makes its benefit partly a verdict on other institutions. It also makes regulation of crypto a regulation of escape routes, which governments weigh differently: some see a threat to monetary control, others a pressure for reform. El Salvador shows the limits of mandating adoption from above: a legal-tender law, a government wallet and a cash bonus produced little sustained use [12]. Mobile money in Kenya shows the alternative path, adoption driven by a service that solved a local problem cheaply [11]. On harms, the institutions that matter are those at the ramps: kiosks, exchanges and banks that can stop a victim's payment before it leaves, and law enforcement that can reach compounds across borders.

### 5.4 Human and ecological

The people who gain and the people who lose differ by place, age and power. The gains go to remittance families and savers in countries with failing money, and to younger people with the time to ride out volatility. Reported losses fall heavily on older people in richer countries, some of whom appear to have become crypto users only because a scammer directed them to, and on workers trafficked into the compounds that run the scams. A full account would also count the stress of volatility on households that hold crypto as savings, which no data set here measures. The ecological costs of the networks involved are the subject of paper 25; for stablecoins on proof-of-stake chains they are small per payment.

## 6. Synthesis

Crypto serves real people in measurable ways, and the measurements say where. The service is largest where a country's own money or exchange regime fails: in a parallel-rate economy, a stablecoin can more than double what a remittance fetches; under high inflation, a dollar token gives a household what a dollar account would, where dollar accounts are hard to get. The chain's own contribution to cheap remittances is small, because most of the cost of moving money lies in getting it in and out of crypto; where local payment systems are good, crypto routes are cheap, and where they are not, crypto inherits their frictions.

The harms are equally real and fall on different people. Reported crypto-related fraud in the United States in 2025 exceeded half of all internet-crime losses, borne disproportionately by older people, some of them recruited into crypto by the scam. Globally, scam revenue is estimated in the tens of billions, produced in part by trafficked labour. Among investors, the BIS's majority under water reflects when people bought and when they were measured; volatility alone produces it only for an asset whose typical holding shrinks.

The paper's central claim is that these two ledgers should be kept apart. Comparing their scale is informative: the largest saving any remittance technology could deliver is of the same order as a year's crypto scam revenue. But netting them would treat a dollar saved by a family in Lagos as offsetting a retirement lost in Ohio, which is a judgement no ledger can make. The useful questions are separate: how to widen the service where institutions fail, and how to cut the harm where criminals exploit the rails.

## 7. The strongest case against

*The benefits are underestimated.* The paper measures remittance savings and the parallel-rate gain, but not the value of censorship resistance to dissidents, of dollar access to people under sanctions or hyperinflation, or of open financial infrastructure to builders. Reply: agreed that these are unmeasured here, and they may be large for small groups. The paper says what it can measure; unmeasured benefits are a reason for further work, not for assuming they outweigh measured harms.

*The harms are overestimated.* Fraud would exist without crypto, through wire transfers and gift cards; crypto is the rail, not the cause. Reply: partly. Fraud long predates crypto, but crypto-related losses grew to more than half of reported US internet-crime losses, and irreversibility and kiosks make crypto unusually suitable for it. The counterfactual loss without crypto is not zero, but it is unlikely to be the same.

*Adoption indices measure activity, not people served.* Reply: agreed, and the 2026 index's change of method, which moved countries sharply [3], shows how much depends on definitions. The paper uses the indices only for where activity is, and draws its benefit estimates from cost and price data.

*Proposition 3 ignores bitcoin's actual returns.* Reply: agreed, and section 4.6 now says so: at bitcoin's actual drift the model gives under a fifth of entrants under water, so the BIS figure needs the late entry and trough measurement the BIS documented. The proposition's use is to separate the two explanations, not to replace one with the other.

*Stablecoins are a dollar account by another name, so their benefit is not crypto's.* Reply: largely right in economics, and the paper says so. The difference is access: a token in a phone wallet is available where a dollar account is not.

## 8. What would change the conclusion

- Corridor-level data showing crypto remittance costs, including ramps, consistently below incumbents in low-income corridors where domestic payment systems are weak.
- Evidence that crypto use for saving persists and grows in economies after inflation and exchange-rate gaps are brought under control.
- Survey data on who loses to crypto scams outside the United States, by age and income, showing a different distribution.
- Measurements of fraud losses on comparable non-crypto rails that show crypto's share is mostly substitution.
- A large-scale inclusion programme in which crypto, not mobile money, demonstrably moves unbanked adults into regular financial use.
- Panel data following retail investors over time, separating volatility drag, entry timing and measurement date in the BIS result.

## 9. What is declined

The paper does not use transaction-level or country-level microdata. The environment in which it was written cannot reach most data services, so it relies on published figures and simple models, with each assumption stated. A reader with access to Chainalysis's country data, the World Bank's corridor-level price data and national fraud statistics could replace each illustration with a corridor-by-corridor and country-by-country estimate.

It does not assess crypto's use by states to evade sanctions, which paper 24 notes in passing, or its use in ransomware. It does not estimate the value of censorship resistance or of open infrastructure. It does not treat taxation or consumer-protection law, which paper 22 touches. And it takes no position on whether capital controls or exchange-rate policies that crypto helps households avoid are good or bad policy.

## Related papers in this series

Paper 5 (What Money Is, for Builders) on what money must do; paper 6 (Stablecoins After the Rules) on issuer risk; paper 7 (Unit of Account and Its Failure) on dollarisation; paper 22 (Code, Law and Jurisdiction) on liability; paper 24 (Privacy on a Public Ledger) on chain analysis and illicit flows; paper 25 (The Physical Footprint) on energy.

## Appendix A. Computation

`code/29-who-crypto-serves/serve.py`, Python 3 and NumPy, seed 29; output in `output.txt`.

- **§1** the remittance cost stack from published figures; the ramp bound against two incumbent costs.
- **§2** the parallel-rate gain at Argentina's 29 September 2023 rates.
- **§3** real loss on local cash at 2024 inflation; probability of one-year bitcoin losses under a zero-drift lognormal at two volatilities (assumptions).
- **§4** mean reported losses per complaint and per ever-user from FBI IC3 2025 and Pew 2026; US adult population approximated at 260 million.
- **§5** maximum remittance saving at the SDG target; savings at three crypto shares; break-even against scam revenue.
- **§6** share of entrants under water at a common end date over seven-year geometric random walks (σ = 0.8, 600 paths per setting), with uniform and price-following entry (intensity ∝ exp(k × 90-day log return)), and the closed form for uniform entry.

## Claim status summary

| Claim | Status |
|---|---|
| Chainalysis 2025 and 2026 rankings; LatAm stablecoin shares; cross-border stablecoin value | reported [1]–[3] |
| US: 19% ever used crypto; 10% of those 50+ | reported [4] |
| Crypto use correlates with capital controls and corruption | reported [5] |
| Remittances $685bn (2024), $728.6bn (2025); cost 6.36%; SSA 8.46%; SDG 3% | reported [6]–[8], [22] |
| Banca d'Italia: chain leg ~0.4%; total 0.3–9%; no consistent advantage | reported [9] |
| Findex: ~80% with accounts; 1.3bn unbanked; 900m with phones | reported [10] |
| M-Pesa lifted ~2% of Kenyan households from extreme poverty | reported [11] |
| El Salvador: low sustained Chivo use; 20% of firms accept (while mandatory); acceptance voluntary from Jan 2025 | reported [12] |
| BIS: 73–81% of retail users likely lost money; entry follows price | reported [13], [14] |
| IC3 2025: $11.4bn crypto losses, 54% of all; 60+ bore 39% | reported [15]; ratios derived |
| Scam revenue ~$17bn (Chainalysis); $88–114bn regional scam losses (UNODC) | reported [16], [17] |
| Proposition 1: ramp bound; chain leg ~6% of average cost | derived from reported figures |
| Parallel-rate gain 128.6% (Argentina, Sept 2023) | derived from reported rates [19] |
| Cash real loss 54% (Argentina), 26% (Nigeria) in 2024; Argentine dollar holding lost 41% | derived from reported inflation [20], [21] and approximate official rates |
| Bitcoin one-year loss probabilities | modelled (assumed volatility) |
| ~$230 reported loss per US ever-user per year | derived (approximate population) |
| Proposition 2: rough ceiling on remittance saving ~$23–25bn, same order as scam revenue | derived from reported figures |
| Proposition 3: volatility drag gives a majority of losers only when drift < σ²/2; at bitcoin's 2015–22 drift, ~15% | derived; confirmed in simulation |
| Benefits concentrate where institutions fail; harms fall on different people | judgement |
| Benefits and harms should be compared in scale, not netted | judgement |

## References

[1] The Block (2025). India leads global crypto adoption, APAC emerges as fastest-growing market: Chainalysis. 4 September 2025. https://www.theblock.co/post/369420/india-leads-global-crypto-adoption-chainalysis

[2] Cryptonews (2025). Chainalysis 2025 Global Index: India and U.S. Top Crypto Adoption Rankings. https://cryptonews.com/news/chainalysis-2025-global-index-india-and-u-s-top-crypto-adoption-rankings/

[3] Chainalysis (2026). The 2026 Global Crypto Adoption Index. 23 September 2026. https://www.chainalysis.com/blog/2026-global-crypto-adoption-index/ ; figures as summarised in Crowdfund Insider, Brazil Tops Global Crypto Adoption as Latin America Grows During Bear Market. https://www.crowdfundinsider.com/2026/09/312875-brazil-tops-global-crypto-adoption-as-latin-america-grows-during-bear-market-research/

[4] Pew Research Center (2026). About 1 in 5 Americans have used crypto; Republicans' use has ticked up. 8 June 2026. https://www.pewresearch.org/short-reads/2026/06/08/about-1-in-5-americans-have-used-crypto-republicans-use-has-ticked-up/

[5] Alnasaa, M., Gueorguiev, N., Honda, J., Imamoglu, E., Mauro, P., Primus, K. and Rozhkov, D. (2022). Crypto, Corruption, and Capital Controls: Cross-Country Correlations. IMF Working Paper 2022/060. https://www.imf.org/en/publications/wp/issues/2022/03/25/crypto-corruption-and-capital-controls-cross-country-correlations-515676

[6] World Bank (2024). In 2024, remittance flows to low- and middle-income countries are expected to reach $685 billion. People Move blog. https://blogs.worldbank.org/en/peoplemove/in-2024--remittance-flows-to-low--and-middle-income-countries-ar

[7] World Bank. Remittance Prices Worldwide (update of 18 August 2025; sub-Saharan Africa figure from Issue 54, Q3 2025). https://remittanceprices.worldbank.org

[8] Schimmelpfennig, A. and Zhao, B. (2026). Stablecoins in Nigeria: A Growing Cross-Border Channel. IMF News, 16 June 2026. https://imf.org/en/news/articles/2026/06/16/stablecoins-in-nigeria

[9] Di Iorio, A., Di Stefano, E., Mascioli, M. and Trebeschi, G. (2026). Le stablecoin sono efficienti per le rimesse internazionali? Evidenze da un esercizio di mystery shopping della Banca d'Italia. Banca d'Italia, Mercati, infrastrutture, sistemi di pagamento No. 86, 30 July 2026. https://www.bancaditalia.it/pubblicazioni/mercati-infrastrutture-e-sistemi-di-pagamento/approfondimenti/2026-086/ ; English summary in CoinMarketCap Academy. https://coinmarketcap.com/academy/article/banca-ditalia-usdc-remittance-cost-study

[10] World Bank (2025). Mobile-phone technology powers saving surge in developing economies (Global Findex 2025). Press release, 16 July 2025. https://www.worldbank.org/en/news/press-release/2025/07/16/mobile-phone-technology-powers-saving-surge-in-developing-economies

[11] Suri, T. and Jack, W. (2016). The long-run poverty and gender impacts of mobile money. *Science* 354(6317): 1288–1292. https://doi.org/10.1126/science.aah5309

[12] Alvarez, F. E., Argente, D. and Van Patten, D. (2022). Are Cryptocurrencies Currencies? Bitcoin as Legal Tender in El Salvador. NBER Working Paper 29968; published in *Science* 382(6677), eadd2844, 22 December 2023. https://www.nber.org/papers/w29968

[13] Auer, R., Cornelli, G., Doerr, S., Frost, J. and Gambacorta, L. (2022). Crypto trading and Bitcoin prices: evidence from a new database of retail adoption. BIS Working Paper 1049, 14 November 2022. https://www.bis.org/publ/work1049.htm

[14] Cornelli, G., Doerr, S., Frost, J. and Gambacorta, L. (2023). Crypto shocks and retail losses. BIS Bulletin 69, 20 February 2023. https://www.bis.org/publ/bisbull69.htm

[15] Federal Bureau of Investigation, Internet Crime Complaint Center (2026). 2025 Internet Crime Report. Released 6 April 2026. https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf ; crypto figures as reported in The Block, 12 April 2026. https://www.theblock.co/post/397134

[16] Decrypt (2026). AI, Impersonations Drove Crypto Scam Losses to Record $17 Billion in 2025: Chainalysis. https://decrypt.co/354624/ai-impersonation-drove-crypto-scam-losses-record-17-billion-2025-chainalysis

[17] Decrypt (2026). Southeast Asian Scam Networks Cost Victims Up to $114B in a Year: UN. 23 July 2026, on the UN Office on Drugs and Crime's Transnational Organized Crime Threat Assessment, South-East Asia 2026, released 21 July 2026. https://decrypt.co/374140/southeast-asian-scam-networks-cost-victims-up-to-114b-in-a-year-un

[18] *Earmark and Tier* (2026). Tensor-money track of the first anthology of this project (held in the project's files, not published or reviewed outside the project), on proportional conversion costs; the result restates the transaction-cost literature. `anthology-2/tm-papers/earmark-and-tier.md`.

[19] Buenos Aires Herald (2023). 'Blue dollar' hits all-time high of AR$800. 29 September 2023. https://buenosairesherald.com/economics/blue-dollar-hits-all-time-high-of-ar800

[20] MercoPress (2025). INDEC announces Argentina's inflation in 2024 reached 117.8%. 15 January 2025. https://en.mercopress.com/2025/01/15/indec-announces-argentina-s-inflation-in-2024-reached-117.8

[21] Techpoint Africa (2025). Nigeria's December inflation rate ranks highest among Africa's top 10 economies. 16 January 2025. https://techpoint.africa/2025/01/16/nigerias-december-inflation-rate-ranks-highest-among-africas-top-10-economies/

[22] International Fund for Agricultural Development (2026). Remittances nearly doubled in a decade to reach US$729 billion in 2025, new IFAD report finds. Press release, 14 September 2026. https://www.ifad.org/en/w/news/remittances-nearly-doubled-in-a-decade-to-reach-us-729-billion-in-2025-new-ifad-report-finds

---

*v0.2 changes (8 December 2026): after a cold read and reference audit, Proposition 3's discussion now shows that at bitcoin's realised 2015–22 drift volatility alone gives about 15 per cent of entrants under water, so the BIS figure reflects entry timing and a trough, and that the price-following effect holds within one history but not pooled across histories; the abstract, §5.2, §6 and §7 follow. The claim that harmed people were not otherwise users was narrowed to what the data show; the age comparison labelled as mixing measures; Argentina's exchange-rate gap history corrected (closed in 2025, not after December 2023); a dollar holding's 2024 real loss in Argentina added; the remittance ceiling labelled rough and updated to 2025 volume [22]; the Banca d'Italia design, the Chainalysis observed-versus-projected scam figure and El Salvador's 2025 amendment corrected or added; sub-Saharan cost set to 8.46 per cent; the first-anthology description narrowed to the off-ramp leg; primary sources added for [3], [9], [15] and [17].*

*Corrected in place, 18 December 2026: a cross-reference to a list of seven questions in paper 1, which has no such list, removed with its labels; the abstract's bitcoin loss probability stated as conditional on zero drift, with the case at §4.6's drift added. See the errata.*
