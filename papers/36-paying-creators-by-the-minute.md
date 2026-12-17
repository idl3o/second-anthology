---
title: "Paying Creators by the Minute"
subtitle: "Micropayments, streaming money and the creator economy: what cheap settlement changed, and the three costs it did not touch"
series: "Second Anthology, Part VI: The Wider Field"
paper: 36
version: "v0.2"
date: 2026-12-09
status: "draft, reviewed"
license: "CC BY 4.0"
---

# Paying Creators by the Minute

*Second Anthology, Paper 36 · v0.2 · 9 December 2026*

## Abstract

For thirty years people have proposed paying writers, musicians and other creators in very small amounts for exactly what each reader or listener consumes: a few cents an article, a fraction of a cent a song, a stream of money that flows while you listen. Nick Szabo argued in 1999 that such micropayments fail because the *mental* cost of deciding whether each tiny purchase is worthwhile exceeds the cost of processing it. Andrew Odlyzko argued in 2003 that buyers prefer flat rates and that sellers earn more from bundles. The ventures that tried anyway closed or pivoted: Flattr, Coil, Blendle's pay-per-article service. Blockchains then cut the cost of settling a payment from about thirty cents on a card to a fraction of a cent, and protocols appeared that stream money second by second. This paper asks what that changed. It reaches three results. First, a payment priced per second is never settled per second. If a rail charges a fixed fee f and a proportional fee ρ, keeping fees below a share s of value means letting at least f/(s − ρ) accrue before each settlement, whatever the rate of payment. The rail therefore sets how much credit or prepayment the arrangement needs, not how finely it prices. That amount is about $4.23 on a US card, $0.35 on Ethereum's main chain, one or two cents on Base or the Lightning Network, and a quarter of a cent on Solana. For music at the going rate of about $0.004 a play, these mean settling every 59 hours, every 5 hours, every 8–17 minutes and every 2 minutes. A continuous money stream costs a transaction each time its recipient changes, and a 200-second song is worth so little that only the cheapest rail can afford one transaction per song. Second, a cheaper rail does not touch the economics of bundling. With zero marginal cost and varied tastes, a single subscription price captures 90–95 per cent of the value of a thousand-item catalogue in simulation, while the best per-item price captures 31–50 per cent. A mental cost per decision of a fifth of an item's average value cuts metered revenue by a further fifth; the bundle, which needs no per-item decisions, is unaffected by assumption. Third, paying creators "by the minute" out of each listener's own money is the *user-centric* payout rule by construction. When every listener pays the same, it differs from today's pooled pro-rata rule only through the correlation between how much people listen and what they listen to. France's national music centre (CNM) found the change would cut the top ten artists' income by 12.5–17.2 per cent and give artists below the ten-thousandth a few euros a year. The rule's clearest benefit is elsewhere. Under it, a fake listener can redirect at most its own subscription, so fraud cannot pay from accounts the fraudster funds. Under the pooled rule, at $0.004 a play, an account paying $11 a month breaks even at 2,750 plays, and a bot streaming around the clock earns about $52 gross against the $11 it pays. The money creators receive is still overwhelmingly paid through bundles and subscriptions: Spotify paid out more than $11 billion in 2025 and Patreon more than $2 billion a year. Crypto-native creator tokens rose and fell, with Zora's monthly fees down about 99 per cent in a year. Cheap settlement removed the oldest objection to micropayments and left the other three standing.

## Plain-language summary

People have long dreamed of paying creators tiny amounts for exactly what they read, watch or hear: a few cents per article, a sliver of a cent per song. It never caught on. One reason was that card fees made tiny payments impossible. Cryptocurrencies have now made very small payments cheap, and some can even send money continuously, second by second. Does that finally make "pay as you go" work for creators?

This paper says: only partly. Even with cheap payments, you still have to let a small bill build up before settling it, and how big that bill must be depends on the payment system, not on how finely you price. More importantly, three old problems remain. People dislike deciding, item by item, whether something is worth a cent. Sellers earn more, and buyers get more, from an all-you-can-eat bundle when copies cost nothing to make. And paying each creator from each listener's own money changes who gets paid much less than people hope, though it does make fake listening unprofitable. Most creator income still comes from subscriptions and memberships. Tiny payments have found niches, such as tips to podcasters and payments by software agents, but not the mainstream.

---

## 1. The question

The idea is older than the web. Hypertext visionaries of the 1960s onward imagined authors paid a small royalty whenever their text was read, and the web's protocol still reserves a status code, 402 Payment Required, "for future use" [27]. Each wave of technology has revived the idea: digital cash in the 1990s, browser tipping in the 2010s, blockchain payments and streaming protocols since. Each time the promise is the same: creators paid in proportion to what each person actually consumes, without subscriptions, advertising or the platforms that sit between audiences and artists.

The objections are as old. Nick Szabo's 1999 essay argued that "mental costs usually exceed, and often dwarf, the computation costs" of a micropayment [1]. Andrew Odlyzko's 2003 essay argued that "the obstacles to micropayment adoption have very little to do with technology," and that buyers' preference for flat rates and sellers' gains from bundling would confine micropayments to "a marginal role" [2].

This paper asks what cheap settlement changed. It has three parts. How often must a payment priced per second actually be settled on each rail, and what does that imply? Does a cheaper rail change the economics of bundling against metering? And if creators are paid from each listener's own spending, how does that differ from the pooled rule streaming services use today, both in who gets paid and in how fraud pays? It is an investigation: it derives the settlement and payout results, simulates the bundling comparison, and reads them against the record of ventures that tried.

One link to the first anthology is worth stating plainly. Its *Earmark and Tier* distinguishes money that is fully interchangeable from money that is *earmarked*, tied to a use, such as a gift card [5]. A creator payout rule decides whether a subscriber's payment is earmarked. Under the pooled rule it loses its identity in a common pot; under the user-centric rule it is tied to what that subscriber consumed. Section 4.3 shows what that earmark changes and what it does not.

## 2. Background

### 2.1 Three costs of a small payment

A small payment carries three kinds of cost. The first is the *processing* cost charged by the payment rail. A common US card processing price is 2.9 per cent plus 30 cents [28], so a payment below about $4 loses more than a tenth of its value to fees. The second is the *mental* cost: Szabo's three sources are uncertainty about what will be paid, the cost of observing whether a good is worth its price, and the cost of making the decision [1]. The third is the *coordination* cost of collecting from and paying out to many independent parties: verifying who is who, handling disputes, and paying taxes and complying with financial rules for each counterparty.

Blockchains attack the first cost directly. They do little for the second, and they move rather than remove the third.

### 2.2 What buyers and sellers prefer

Odlyzko gathered a century of evidence that buyers prefer flat rates even when metering would cost them less [2]. Local telephone service was the first instance. When AOL switched to flat-rate access in late 1996, the average subscriber's time online tripled within a year. He offers a rule of thumb: "switching from metered to flat-rate pricing increases usage by 50 to 200 percent." Behavioural research adds the *zero-price effect*. In experiments by Shampanier, Mazar and Ariely, cutting the prices of two chocolates by the same one cent, so that the cheaper became free, shifted most choosers to the free one. That is more than the price change alone predicts [4]. A price of zero is not just a small price, and the gap between free and a cent is a large one.

On the seller's side, Bakos and Brynjolfsson showed in 1999 that when goods cost nothing to copy, selling a large bundle at one price typically earns more than selling items separately. It also loses less of the value buyers would place on the goods [3]. The logic is the law of large numbers. A buyer's total valuation of a large bundle is more predictable than their valuation of any single item, so a single price can capture most of it. Odlyzko noted that office software bundles sell for about half the sum of their parts [2].

### 2.3 The ventures

The record of attempts is long and mostly ends in closure or pivot.

**Flattr** was founded in 2010 by Peter Sunde and Linus Olsson. Subscribers set a monthly budget, and a browser extension divided it among the sites they visited. It was acquired by Eyeo, the maker of Adblock Plus, in April 2017, and shut down in November 2023 [13].

**Coil** was a subscription of a few dollars a month that streamed money to websites in proportion to the time a subscriber spent on them, using the Interledger protocol. It announced on 2 February 2023 that it was ceasing operations [14]. The Web Monetization standard it championed continues under the Interledger Foundation, with a browser extension and, by mid-2026, a pay-per-article tool. Its wallet support is thin: one wallet provider was removed after it stopped processing transactions on 30 April 2026 [15].

**Blendle**, a Dutch news service, sold individual articles for cents from 2014 and launched in the United States in March 2016. It reached more than a million registered users, but by 2017 only about 150,000 had ever paid for an article, many using free credits. It moved to a subscription in the Netherlands in 2019, and in August 2023 its new owner, Cafeyn, ended pay-per-article in Germany and the United States, whose micropayment user bases its chief executive called "very limited." The reasoning was reported as "all-access bundles are what paying news consumers expect — not small, individual purchases." Blendle's cofounder had said earlier: "Quarters per article will not make a difference" [12].

**Brave**, a web browser, pays users in its BAT token for viewing ads and lets them pass tokens to creators. Users had contributed more than 36 million BAT to creators by January 2023. In early 2023 Brave required users to connect a custodial exchange account to earn tokens and retired its unbacked "virtual BAT" [16]. In November 2024 its automatic monthly split among visited sites, the Flattr-like feature, was announced as going away in favour of creator subscriptions [29].

The successes, by contrast, are bundles and memberships. Spotify paid out more than $11 billion to rights holders in 2025, nearly $70 billion since its founding [6]. Patreon had paid creators more than $10 billion since 2013 by August 2025. It runs at more than $2 billion a year across more than 25 million paid memberships [20]. Substack reported 5 million paid subscriptions in March 2025 and typically takes 10 per cent [21].

## 3. State of the art

### 3.1 Rails

Card fees for small merchants remain about 30 cents plus a percentage [28]. Blockchain rails are cheaper by orders of magnitude. Paper 28 of this series computed per-transfer costs in late 2026: about $0.035 on Ethereum's main chain, about $0.001 on Base (a layer 2) or $0.002 with a payment facilitator's fee, and about $0.00025 on Solana. The Lightning Network, which routes Bitcoin payments through channels of prepaid balances, charged a median of about 1 satoshi as a base fee per hop plus about 100–143 parts per million of the amount in mid-2026 [18]. A satoshi is a hundred-millionth of a bitcoin, about $0.00047 at December 2026 prices.

### 3.2 Streaming protocols

Two designs stream money. In *payment channels*, two parties lock funds and exchange signed balance updates off the chain, settling on the chain only at the end. Lightning and the 1990s scheme designs both work this way. In *flow protocols*, such as Superfluid and Sablier on Ethereum-compatible chains, a single transaction sets a flow rate, and the recipient's balance is computed as rate times elapsed time without further transactions. Superfluid requires the sender to lock a deposit, four hours of flow on the chains its documentation lists. Once the sender's balance runs out, the stream may be closed and what remains of the deposit goes to the closer, first to a designated liquidator for thirty minutes and then to anyone [17]. Sablier's published analysis of its streams from July 2023 to February 2026 counted 534,803 streams. Most were token vesting schedules. Stablecoin volume was about $43 million, of which about $5 million was in its recurring-payment product [19].

### 3.3 Value for value, tips and creator tokens

The most active crypto micropayment culture is in podcasting. Podcasting 2.0, an open extension of podcast feeds, lets a feed name Lightning recipients and lets apps stream satoshis per minute or send "boosts," tips with messages. By August 2024, the most recent figure found, the Fountain app said more than 15,000 shows had opted in to being paid this way [25]. The amounts are small: a reporter testing Fountain's promotional rewards earned 140 satoshis, about nine cents, in a few weeks [25].

A different crypto answer was to replace payment with speculation. Creators issue tokens that fans trade, and creators earn a share of trading fees. Zora's creator coins on Base charge a 1 per cent trading fee on custom pairs, of which 0.70 percentage points go to the creator. Zora's quarterly protocol revenue peaked at $5.64 million in the third quarter of 2025 and fell to $106,540 in the second quarter of 2026, a decline of about 98 per cent; its chief executive was replaced in September 2026 [22]. Its fees on Base were about $14,800 in August 2026 against $2.51 million in August 2025 [30]. In July 2026 Coinbase's chief executive conceded that content coins "didn't work," and Base restated its priorities as trading, payments and AI agents [23].

### 3.4 Machines as buyers

The newest buyers of small payments are software. Coinbase's x402 protocol revives the 402 status code for stablecoin payments. Paper 28 of this series reported about 213 million payments worth about $44 million by December 2026, a mean of 21 cents. Forkast reported more than 200 million transactions by June 2026, more than 95 per cent of them "protocol signaling" rather than purchases [26]. Cloudflare launched "pay per crawl" in July 2025 so that sites could charge AI crawlers. In July 2026 it announced that from 15 September 2026 it would block mixed-use crawlers from ad-supported pages by default. It also announced a "pay per use" model under which publishers are paid when their content is used, starting with two AI search partners [24]. Pay per use and a gateway for charging AI agents per request entered beta on 30 September 2026, still without published transaction or payout totals [31].

### 3.5 Payout rules

Streaming services pay rights holders from a pool. Under the *pro-rata* rule, each month's revenue share for rights holders is divided by each track's share of all plays. Industry estimates put the average at about $0.003–0.005 per play on Spotify in 2026 [8]. Since 1 April 2024, Spotify has paid nothing for tracks with fewer than 1,000 plays a year. Those tracks were more than 60 per cent of its catalogue and about 0.5 per cent of plays [7]. Under the *user-centric* rule, each subscriber's payment is divided among the tracks that subscriber played.

In January 2021 France's Centre national de la musique (CNM) published a study of the switch using Deezer data and a random sample of 100,000 Spotify users in France in the first half of 2019 [9]. It found the top ten artists' royalties would fall 17.2 per cent on Deezer's data and 12.5 per cent on Spotify's, their share falling from 9.3 to 7.7 per cent. Artists beyond the 10,000th would gain on average less than €10 a year [10]. The main shift was between genres, away from rap and hip hop toward rock and pop. Deezer instead adopted an "artist-centric" variant in France from October 2023. It counts plays by "professional" artists, those with at least 1,000 plays a month from at least 500 listeners, at double weight, and doubles again plays the listener actively searched for. It was expected to lift professional artists' payouts by about 10 per cent [11].

At the top, the distribution is long-tailed but deep. Spotify reported that in 2025 more than 1,500 artists earned more than $1 million and more than 13,800 earned more than $100,000. The 100,000th-highest earner received more than $7,300, against about $350 in 2015 [6].

## 4. Investigation

The computations are in `code/36-creator-payments/creators.py` (Appendix A). The environment in which the paper was written cannot reach chain data, so rail costs come from paper 28 and the published sources above.

### 4.1 Settlement: per-second pricing, batched payment

Let a buyer pay at rate r dollars per second, and let the rail charge a fixed fee f plus a proportional fee ρ per settlement. If the arrangement settles every T seconds, each settlement moves rT, and the fee is f + ρrT. The fee's share of value is f/(rT) + ρ.

**Proposition 1 (exposure floor).** Keeping the fee share at or below s requires T ≥ f/((s − ρ)r). The amount that accrues between settlements is then at least

  rT ≥ f / (s − ρ),

independent of the rate r.

The proof is the inequality itself. The amount f/(s − ρ) is the fee floor of paper 28, the smallest payment worth sending. Proposition 1 reads it differently. In any per-second arrangement, at its peak just before each settlement at least this much is owed or prepaid (about half of it on average), so someone extends that much credit or locks that much in advance. The proposition needs s > ρ: a proportional fee above the target share cannot be amortised. Pricing can be as fine as the parties like; settlement cannot.

**Table 1. Settlement intervals at s = 10 per cent**

| Rail | Minimum accrued | Music ($0.004 per 200-s play) | Podcast (10 sats/min, illustrative) | News ($0.25 per 4-min article) |
|---|---|---|---|---|
| US card ($0.30 + 2.9%) | $4.23 | 59 hours | 15 hours | 68 min |
| Ethereum main chain (~$0.035) | $0.35 | 4.9 hours | 74 min | 5.6 min |
| Base with facilitator (~$0.002) | $0.02 | 17 min | 4.2 min | 19 s |
| Lightning, 3 hops (1 sat + 143 ppm each) | $0.014 | 12 min | 3.0 min | 14 s |
| Base (~$0.001) | $0.01 | 8 min | 2.1 min | 10 s |
| Solana (~$0.00025) | $0.0025 | 2.1 min | 32 s | 2.4 s |

Two things stand out. Fast chains bring the settlement interval for music from days to minutes. A listener could pay per song, or per few songs, without a platform extending credit. And Lightning, despite its reputation for micropayments, has a higher floor than plain Base or Solana for small amounts, because its base fee is charged at every hop. The rail's floor is a quantity of money, not a quantity of time: a slow stream must wait longer to reach it.

**Corollary (switching).** A flow protocol charges a transaction each time a buyer starts, stops or redirects a stream. If attention dwells on one recipient for D seconds at rate r, the fixed fee per switch must be at most (s − ρ)·r·D. For a 200-second song at $0.004 a play, that is $0.0004. Only the Solana-class rail passes. For a 45-minute podcast episode at 10 satoshis a minute, it is about $0.02, and every fast rail passes. For a monthly patronage of $5, it is $0.50, and even a card passes.

Continuous money streams therefore fit relationships that last: payroll, vesting, patronage, a long episode. They fit poorly with attention that hops from one creator to the next every few minutes. For hopping attention, the efficient design is to meter off the chain and settle in batches across many creators at once. That is what a streaming service already does each month. Superfluid's four-hour deposit adds a small prepayment, about $0.29 for a music listener at the rate above, which is negligible for long streams.

### 4.2 Metering against bundling

The second part asks whether cheaper settlement changes the comparison between pricing each item and selling a bundle. Consider N items that cost nothing to supply and many buyers who value each item independently, either uniformly between 0 and 1 or with a skewed (lognormal) distribution of the same mean, 0.5. Under *metering*, the seller sets one price p per item, and a buyer takes an item if its value exceeds p plus a mental cost m per decision. Under *bundling*, the seller sets one price for all N items, and a buyer subscribes if the total value exceeds it, then consumes everything of positive value with no further decisions. The script finds each seller's best price and reports revenue and total welfare as shares of the *first best*, the total value of all items to all buyers.

**Table 2. Metering against bundling (shares of first best)**

| Valuations | N | m | Metered revenue | Metered welfare | Bundle revenue | Bundle welfare | Usage, bundle/metered |
|---|---|---|---|---|---|---|---|
| Uniform | 1 | 0 | 0.50 | 0.74 | 0.50 | 0.74 | 1.00 |
| Uniform | 10 | 0 | 0.50 | 0.75 | 0.69 | 0.91 | 1.75 |
| Uniform | 100 | 0 | 0.50 | 0.75 | 0.87 | 0.98 | 1.95 |
| Uniform | 1,000 | 0 | 0.50 | 0.75 | 0.95 | 0.99 | 1.98 |
| Uniform | 1,000 | 0.1 | 0.41 | 0.61 | 0.95 | 0.99 | 2.20 |
| Lognormal | 1,000 | 0 | 0.31 | 0.76 | 0.90 | 0.99 | 2.59 |
| Lognormal | 1,000 | 0.1 | 0.25 | 0.60 | 0.90 | 0.99 | 3.67 |

**Proposition 2 (bundling, after Bakos and Brynjolfsson).** With zero marginal cost and independent valuations, the bundle's revenue and welfare approach the first best as the catalogue grows. The best per-item price captures a fixed share that does not grow with N. A mental cost per decision lowers metered revenue and welfare; the bundle is unaffected, by assumption, because it involves one decision rather than one per item.

The first sentence is Bakos and Brynjolfsson's result [3]; the table shows its size. At a thousand items, a bundle captures 90–95 per cent of value as revenue and 99 per cent as total welfare. Metering captures 31–50 per cent as revenue and about 75 per cent as welfare. A mental cost of 0.1, a fifth of an item's average value, cuts metered revenue by about a fifth.

Under the bundle, buyers consume two to nearly four times as many items, partly by assumption, since subscribers are taken to consume every item they value at all. That is within or above Odlyzko's 50–200 per cent rule of thumb. The comparison is partly fixed by construction: under uniform values, the best per-item price of 0.5 excludes half of all item-buyer pairs, so the bundle roughly doubles use. The point is the direction, not the number.

Does metering win for niche tastes? The script tests buyers who value only k of N items at all, such as 5 of 100 or 10 of 1,000. Bundling still earned 1.24–1.38 times metered revenue in those niche cases without mental cost, and 1.37–1.53 times with a mental cost of 0.05 (1.65 and 1.83 for buyers valuing half the catalogue). In this setting, narrow tastes weaken the bundle's advantage but do not reverse it.

The case for micropayments is therefore not that they price better. When one seller can offer a large catalogue, the bundle wins on revenue, on welfare and on use. What a bundle requires is an aggregator: someone who holds rights to the catalogue, collects one price and divides it. Micropayments have a natural role where no aggregator exists. Examples are a reader paying many independent sites, a listener tipping a podcaster outside any platform, or a software agent buying one document from a site it will never visit again. That niche is defined by coordination, not by fees.

### 4.3 Paying from each listener's own money

Suppose listeners pay creators per minute directly, each from their own budget. Each listener's money then goes only to what that listener consumed. This is the user-centric rule by construction, whatever the technology. The third part asks what that rule changes relative to pro-rata.

Write each listener's monthly payment as c, the same for all n listeners, the rights holders' share as (1 − τ), listener i's plays as S_i, and the share of those plays going to creator j as w_ij. Under pro-rata, creator j receives (1 − τ)·n·c·(Σ_i S_i w_ij / Σ_i S_i). Under user-centric, creator j receives (1 − τ)·c·Σ_i w_ij. The difference is (1 − τ)·n·c·Cov(S_i, w_ij)/S̄, where S̄ is mean plays: proportional to the covariance, across listeners, between play volume and the share going to j.

**Proposition 3(a) (payout).** With equal payment per listener, if how much people listen is uncorrelated with what they listen to, the two rules pay every creator the same, and every difference between them comes from that correlation. With unequal payments (family, student and ad-funded tiers) a second channel appears: the correlation between plays per dollar and taste.

The script builds a toy market of 100,000 listeners and 20,000 artists with Zipf-distributed popularity, split into a "head" of 2,000 artists and a tail. Heavy listeners lean toward the head with a strength κ, which is calibrated so that the top ten artists' change matches CNM's 12.5 and 17.2 per cent. At those calibrations about 7 and 10 per cent of the pool changes hands (medians over five draws). Artists ranked beyond the 10,000th, all in the tail, gain 17–26 per cent in relative terms. In absolute terms, CNM's finding of a few euros a year beyond the 10,000th artist reflects how little those artists earn to begin with. Because the tilt is built as a function of volume, the toy illustrates the mechanism by construction; it does not test CNM's numbers. Moving to per-listener payment is a transfer between groups of listeners, from the tastes of heavy users to those of light users. It is not a transfer from stars to the long tail as such.

**Proposition 3(b) (fraud).** Under the user-centric rule, an account paying c can redirect at most (1 − τ)c < c to creators of its choosing, so fraud cannot pay from accounts the fraudster funds. Hijacked accounts, stolen cards and free trials remain a problem under either rule. Under pro-rata at an average rate q per play, an account paying c profits when it plays more than c/q times.

At q = $0.004 and c = $11, the break-even is 2,750 plays a month. A bot playing 200-second tracks around the clock makes 12,960 plays, earning about $51.84 gross against the $11 it pays. Spotify's 1,000-play threshold and Deezer's professional-artist weighting work partly as patches on the pro-rata rule's vulnerability [7][11]. Per-listener payment removes the vulnerability at its source. The part (b) result is exact for funded accounts. It needs only that each account's spending is capped at its own payment, which a per-listener stream enforces mechanically.

### 4.4 Where the money is

**Table 3. Scale of creator payment channels (most recent published figures)**

| Channel | Figure | Source |
|---|---|---|
| Spotify payouts to rights holders | >$11bn in 2025 | [6] |
| Patreon payouts | >$2bn a year; >$10bn cumulative (Aug 2025) | [20] |
| Substack | 5m paid subscriptions (Mar 2025) | [21] |
| Brave contributions to creators | >36m BAT cumulative (Jan 2023) | [16] |
| Sablier recurring-payment streams | ~$5m stablecoin volume, Jul 2023–Feb 2026 | [19] |
| Zora creator-coin protocol revenue | $5.64m (Q3 2025 peak) → $0.11m (Q2 2026); Base fees $14.8k (Aug 2026) | [22][30] |
| x402 payments (all uses) | ~213m payments, ~$44m (>95% "protocol signaling" by June) | paper 28; [26] |

The gap is three to four orders of magnitude. Crypto-native creator payment exists, but it is small next to the bundle and membership economy it was meant to replace.

## 5. The four lenses

### 5.1 Technical

Cheap rails solved the processing problem. A payment of a fraction of a cent can now be settled for a tenth of its value or less on several chains. What the technology does not do is make per-second settlement necessary. Proposition 1 shows that settlement is always batched, and its corollary shows that flows suit long relationships. The technically efficient design for hopping attention looks like a streaming service: metering off the chain, then periodic settlement across many recipients. The difference a chain can make is in who runs the meter and whether the settlement is verifiable.

The privacy cost is technical too. A stream of payments on a public ledger, one per song or per minute, records what a person listened to and when. That is a finer record of consumption than any streaming service publishes. Paper 24 of this series treats privacy on public ledgers; per-second creator payments on a transparent chain are among its worst cases.

### 5.2 Economic

The economics favour bundles when an aggregator can form one (Proposition 2). Micropayments win where aggregation fails: across independent sellers, for one-off purchases, for tips. Odlyzko's analysis stands, and two decades of closures are consistent with it.

The payout rule matters more for fraud than for fairness (Proposition 3). User-centric payment, which per-listener streaming implements by construction, makes fake plays unprofitable without thresholds. It moves a modest share of money between listener groups.

Creator tokens tried a third economics, in which creators are paid from fans' trading. That depends on trading volume, which depends on speculation. Zora's revenue fell 98 per cent from its peak, and its monthly fees about 99 per cent in a year, as interest faded. It is the same structure paper 35 identified in play-to-earn games: payment from a loop that needs new money coming in.

### 5.3 Institutional

Aggregators set the rules creators live under. Spotify's 1,000-play threshold reassigned the income of more than 60 per cent of tracks, about 0.5 per cent of plays, to everyone else [7]. Deezer's weighting reshaped payouts toward professional artists [11]. A protocol that paid per listener would make the payout rule part of the protocol rather than a platform decision. But somebody still has to decide what counts as a play, who counts as an artist, and how to handle the noise tracks and bot farms that both platforms cite.

Collecting money from millions of people for millions of creators also brings financial regulation: identity checks, tax reporting, and sanctions screening on each payout. Brave's 2023 requirement that users connect a regulated custodial account in order to earn shows the cost: the protocol's openness ended at the regulated on-ramp [16]. Web Monetization's wallet coverage, by mid-2026, depended on a handful of providers, one of which withdrew [15].

### 5.4 Human and ecological

Szabo's mental cost is a human fact, not a technical one, and the zero-price effect makes the step from free to a cent large [1][4]. Flat rates feel safe. Buyers pay more than metering would cost them in exchange for not watching a meter, and they use more as a result [2]. Agents remove this cost: a machine has no mental transaction cost, which is why the most plausible growth in small payments is in purchases by software (paper 28).

For creators, the relevant human question is how many can earn a living, and the evidence there is mixed rather than bleak. The 100,000th-highest earner on Spotify received $7,300 in 2025, twenty times the 2015 figure [6]. That is still not a living, and the long tail beyond it earns little under any payout rule. The ecological cost of payment rails is small at these volumes. Paper 25 treats the energy of consensus.

## 6. Synthesis

Micropayments faced four costs: processing, mental, bundling and coordination. Cheap blockchain settlement removed the first. Proposition 1 shows what remains of it: a minimum accrued amount set by the rail, now a cent or less on fast chains, so that a listener could settle every few minutes rather than every few days. The corollary shows that true streams suit relationships, not browsing.

The other three costs are untouched. Mental cost is a human constant that only automation removes. Bundling wins on revenue and welfare whenever an aggregator can form a catalogue (Proposition 2). Coordination, meaning collecting from many and paying many while following financial rules, is the job aggregators do, and protocols that do it inherit their burdens. Paying each creator from each listener's own money is the user-centric rule. It changes payouts only through the correlation between listening volume and taste, but it makes streaming fraud unprofitable by construction (Proposition 3).

The places where crypto micropayments have taken hold fit this account. Podcast tips cross platform boundaries and carry a message. Payments by software agents carry no mental cost. Payments to independent sites happen where no aggregator exists. The mainstream of creator income remains subscriptions and memberships.

## 7. The strongest case against

**"Mental costs vanish with good interfaces."** Pre-set budgets do reduce decisions: Flattr, Coil and Brave's automatic split all let users set a monthly amount that software divided by consumption. That is a good design, and it is exactly the user-centric rule of §4.3. But it removes the mental cost by removing the per-item decision: the buyer pays a subscription, and only the payout rule is new. The firms that offered it closed or dropped the feature, for reasons that included more than demand, but none reached scale [13][14][29].

**"Bundles are the problem: they let platforms take too much."** Platform take rates are a real issue. Spotify says it pays about two-thirds of its music revenue to rights holders, leaving about a third [32], and Patreon and Substack take a share. But Proposition 2 is about the bundle, not the platform. A cooperative or protocol could run a bundle with a lower take. The argument for micropayments over bundles needs a reason beyond the take rate, and the coordination niche is the strongest one.

**"User-centric payment is fairer, whatever the numbers."** CNM declined to judge fairness, saying it is "a matter of principle or commercial strategy" [9]. This paper's claim is narrower: the rule's measured redistribution is modest, while its effect on fraud is exact.

**"Streaming money changes payroll and patronage even if not music."** It does, at the margin, and the corollary predicts exactly that. Flows fit long relationships. Sablier's recurring-payment volume, about $5 million over two and a half years, shows the scale so far [19].

**"Per-listener payment is itself the problem: it exposes what people consume."** This is the strongest objection to the design §4.3 favours. On a public ledger, a payment per song or per minute is a public listening record (§5.1). A user-centric rule can be run by an aggregator off the chain, or with privacy-preserving payments (paper 24), without publishing each listener's stream. The fraud result needs per-account caps, not public settlement.

**"Agents will make micropayments mainstream."** Perhaps. x402's mean payment of 21 cents and its small screened volume suggest the market is young (paper 28). Most x402 traffic so far is test signaling [26], so the evidence is thin either way. If agents do buy content per item, they will do so as the buyers Szabo said humans could not be. That would be a different market from people paying creators.

## 8. What would change the conclusion

- A per-item or per-second payment service for creators that reached, without subsidy, payouts comparable to a mid-sized subscription platform (hundreds of millions of dollars a year) would contradict the reading of Table 3.
- Evidence that buyers with cheap, automatic budgets consume less than under flat rates would weaken the human lens.
- A real-data study finding that user-centric payment moved much more than a tenth of the pool would weaken Proposition 3(a)'s reading, though not its algebra.
- Published payment totals from pay-per-crawl or pay-per-use schemes at scale would strengthen the machine-buyer niche.

## 9. What is declined

The paper does not reconstruct on-chain flows for Lightning, Superfluid, Sablier or Zora, because the environment cannot reach chain data; it uses published totals. It does not assess video platforms' revenue sharing, advertising, or the economics of live tipping on Twitch and similar services. It does not treat the securities status of creator tokens or tax treatment of tips. The bundling simulation assumes independent valuations and a single seller; it does not model competition between bundles, which can lower prices without changing the comparison's direction.

## Related papers in this series

Paper 5 (*What Money Is, for Builders*) treats money's functions. Paper 11 (*Pricing Blockspace*) treats fees. Paper 24 (*Privacy on a Public Ledger*) treats what transparent payment records reveal. Paper 28 (*Machines That Pay*) treats agents as buyers and computes the fee floors used here. Paper 32 (*Owning the Digital*) treats royalties on tokens. Paper 35 (*Play, Ownership and Virtual Economies*) treats payment loops that depend on new money.

## Appendix A. Computation

`code/36-creator-payments/creators.py`, output in `output.txt`:

1. Proposition 1: minimum accrued amount f/(s − ρ) at s = 10 per cent for six rails; settlement interval T = f/((s − ρ)r) for four streams. Lightning: 3 hops, 1 sat base fee and 143 ppm each, at $47,300 per bitcoin.
2. Corollary: maximum fixed fee per switch (s − ρ)·r·D for a 200-second track, a 45-minute episode and a 30-day patronage; Superfluid four-hour deposit.
3. Proposition 2: N ∈ {1, 10, 100, 1,000} items, uniform or lognormal valuations with mean 0.5, mental cost m ∈ {0, 0.1}; best per-item and bundle prices by grid search; niche buyers valuing k of N items.
4. Proposition 3(a): 100,000 listeners, 20,000 artists, Zipf popularity, lognormal monthly plays (mean 600, illustrative); taste tilt toward a 2,000-artist head with strength κ, calibrated by bisection to CNM's top-ten changes; medians over five draws.
5. Proposition 3(b): fraud break-even c/q at q = $0.004 and c = $11.

## Claim status summary

| Claim | Status |
|---|---|
| Szabo (May 1999): mental costs dwarf computation costs | reported [1] |
| Odlyzko (2003): flat rate +50–200% usage; AOL 1996 tripling; bundles | reported [2] |
| Bundling of information goods approaches first best (Bakos–Brynjolfsson 1999) | reported [3] |
| Zero-price effect (Shampanier, Mazar, Ariely 2007) | reported [4] |
| Spotify: >$11bn 2025; >1,500 artists >$1m; >13,800 >$100k; 100,000th >$7,300 | reported [6] |
| Spotify 1,000-play threshold from 1 Apr 2024; >60% of tracks, ~0.5% of plays | reported [7] |
| Spotify per-play ~$0.003–0.005 (2026 estimate) | reported [8] |
| CNM (Jan 2021): top ten −17.2% (Deezer) / −12.5% (Spotify); beyond 10,000th < €10/yr | reported [9][10] |
| Deezer artist-centric (Oct 2023): 1,000 plays, 500 listeners, double weight | reported [11] |
| Blendle: ~150,000 of >1m ever paid; pay-per-article ended Aug 2023 | reported [12] |
| Flattr 2010–Nov 2023; Coil ceased operations (announced 2 Feb 2023) | reported [13][14] |
| Brave: >36m BAT to creators; custodial accounts required (2023); automatic split going away (Nov 2024) | reported [16][29] |
| Superfluid four-hour deposit; Lightning ~1 sat + 100–143 ppm | reported [17][18] |
| Sablier 534,803 streams, ~$43m stablecoin, ~$5m recurring | reported [19] |
| Patreon >$2bn/yr; Substack 5m paid | reported [20][21] |
| Zora revenue −98% (Q3 2025 → Q2 2026); Base fees −99% (Aug 2025 → Aug 2026); "didn't work" (Jul 2026) | reported [22][23][30] |
| Cloudflare default crawler blocking from 15 Sep 2026; pay per use in beta 30 Sep 2026, no totals | reported [24][31] |
| Accrued amount at each settlement ≥ f/(s − ρ), independent of rate (s > ρ) | derived (Prop. 1) |
| Settlement intervals for music: 59 h card → 2 min Solana | computed (Table 1) |
| Flows fit long relationships; per-song switching passes only Solana-class fees | derived (corollary) |
| Bundle captures 90–95% of value at N = 1,000; metering 31–50% | simulated (Prop. 2); bundle immunity to mental cost by assumption |
| Per-listener payment = user-centric; with equal payments, differs only via volume–taste covariance | derived (Prop. 3a) |
| CNM-calibrated toy: ~7–10% of pool moves | simulated, illustrative |
| User-centric makes fraud from funded accounts unprofitable; pro-rata break-even 2,750 plays/month | derived (Prop. 3b) |

## References

[1] N. Szabo (1999). Micropayments and mental transaction costs. May 1999. https://nakamotoinstitute.org/micropayments-and-mental-transaction-costs/

[2] A. Odlyzko (2003). The case against micropayments. Version of 13 April 2003 (extended from remarks at Financial Cryptography 2003). https://www-users.cse.umn.edu/~odlyzko/doc/case.against.micropayments.txt

[3] Y. Bakos and E. Brynjolfsson (1999). Bundling information goods: pricing, profits, and efficiency. *Management Science* 45(12), 1613–1630. https://doi.org/10.1287/mnsc.45.12.1613

[4] K. Shampanier, N. Mazar and D. Ariely (2007). Zero as a special price: the true value of free products. *Marketing Science* 26(6), 742–757. https://doi.org/10.1287/mksc.1060.0254

[5] S. Lavi (2026). Earmark and Tier: when one unit of account exists, the band a tariff leaves it in, and what a finite record can settle. First anthology, tensor-money papers, 7 December 2026. `anthology-2/tm-papers/earmark-and-tier.md`

[6] Spotify (2026). Loud & Clear 2026: music economics highlights. 11 March 2026. https://newsroom.spotify.com/2026-03-11/loud-and-clear-music-economics-highlights/

[7] Euronews (2024). Spotify has officially demonetised all songs with less than 1,000 streams. 8 April 2024. https://www.euronews.com/2024/04/08/spotify-has-officially-demonetised-all-songs-with-less-than-1000-streams

[8] TuneCore. How much does Spotify pay per stream? Accessed 9 December 2026. https://www.tunecore.com/how-much-does-spotify-pay

[9] Centre national de la musique (2021). Impact of online music streaming services adopting the UCPS (press release). 21 January 2021. https://cnm.fr/wp-content/uploads/2021/01/20210121_UCPS_CNM_Pressrelease.pdf

[10] Hypebot (2021). User-centric royalties will not lead to a significant shift in streaming payouts: new study. February 2021. https://www.hypebot.com/hypebot/2021/02/user-centric-royalties-will-not-lead-to-a-significant-shift-in-streaming-payouts-new-study.html

[11] Music Business Worldwide (2023). Popular artists to get "royalty boost" on Deezer as platform readies "artist-centric" model with Universal Music Group. September 2023. https://www.musicbusinessworldwide.com/popular-artists-to-get-royalty-boost-on-deezer-as-platform-strikes-artist-centric-agreement-with-universal-music-group

[12] Nieman Lab (2023). The poster child for micropayments for news is getting out of the micropayments business. August 2023. https://www.niemanlab.org/2023/08/the-poster-child-for-micropayments-for-news-is-getting-out-of-the-micropayments-business/

[13] Wikipedia. Flattr. https://en.wikipedia.org/wiki/Flattr

[14] Interledger Foundation (2023). Changes to the Web Monetization ecosystem. 2 February 2023. https://community.interledger.org/interledger/changes-to-the-web-monetization-ecosystem-discussion-post-1emc

[15] Interledger Foundation (2026). Web Monetization work in May–June 2026. https://community.interledger.org/interledger/web-monetization-work-in-may-june-2026-p29

[16] Brave (2023). Important changes to Brave Rewards. 13 January 2023. https://brave.com/blog/rewards-changes/

[17] Superfluid. Liquidations and TOGA (documentation). https://docs.superfluid.org/docs/protocol/advanced-topics/solvency/liquidations-and-toga

[18] Spark (2026). Lightning routing fees: is the fee market reaching equilibrium? 8 October 2026. https://www.spark.money/research/lightning-routing-fee-market-equilibrium

[19] Sablier (2026). Analyzing 500K+ vesting streams: patterns and insights. 19 February 2026. https://blog.sablier.com/analyzing-500k-vesting-streams-patterns-and-insights

[20] Axios (2025). Exclusive: Patreon crosses $10 billion creator payment milestone. 5 August 2025. https://www.axios.com/2025/08/05/patreon-10-billion-creator-economy-ai

[21] Wikipedia. Substack. https://en.wikipedia.org/wiki/Substack

[22] Mitrade / news wire (2026). Zora co-founder Dee Goens takes over as CEO after 98% revenue plunge (DefiLlama data). 10 September 2026. https://www.mitrade.com/insights/news/live-news/article-3-2073705-20260910

[23] Galaxy Research (2026). Coinbase capitulates on creator coins in Base team shakeup. 17 July 2026. https://galaxy.com/insights/research/coinbase-capitulates-on-creator-coins-in-base-team-shakeup

[24] TechCrunch (2026). Cloudflare's new policy pushes AI companies to pay for publishers' content. 1 July 2026. https://techcrunch.com/2026/07/01/cloudflares-new-policy-pushes-ai-companies-to-pay-for-publishers-content/

[25] Decrypt (2024). You can earn Bitcoin by listening to podcasts — here's how much. 12 August 2024. https://decrypt.co/244138/you-can-earn-bitcoin-listening-podcasts-how-much

[26] Forkast (2026). The x402 Foundation activated a 27-year-old internet code. 200 million transactions later, the real volume is still tiny. 4 August 2026. https://forkast.news/the-x402-foundation-activated-a-27-year-old-internet-code-200-million-transactions-later-the-real-volume-is-still-tiny/

[27] R. Fielding, M. Nottingham and J. Reschke (2022). HTTP Semantics, RFC 9110, §15.5.3 (402 Payment Required). https://www.rfc-editor.org/rfc/rfc9110#section-15.5.3

[28] Stripe. Pricing (US: 2.9% + 30¢ per successful card charge). Accessed 9 December 2026. https://stripe.com/pricing

[29] Brave Community (2024). PSA: current and upcoming changes to Rewards and Creators (update of 25 November 2024; community moderator post). https://community.brave.app/t/psa-current-and-upcoming-changes-to-rewards-and-creators/526984/11

[30] Programming Insider (2026). Zora CEO outlines token buyback, holder rewards and community incentive restart (DefiLlama fee data). 21 September 2026. https://programminginsider.com/zora-ceo-outlines-token-buyback-holder-rewards-and-community-incentive-restart-following-solana-bnb-and-robinhood-push/

[31] Search Engine Journal (2026). Cloudflare moves Monetization Gateway, Pay Per Use into beta. 1 October 2026. https://searchenginejournal.com/cloudflare-moves-monetization-gateway-pay-per-use-into-beta/591719

[32] Spotify for Artists. Royalties guide ("about two-thirds" of music revenue paid to rights holders). https://artists.spotify.com/royalties-guide

*v0.2 (9 December 2026), after a fresh-reviewer cold read and reference audit: Blendle quote reattributed; x402 figures attributed to paper 28, with Forkast's signaling share; unsourced Brave grants claim removed; Proposition 1 restated as a peak exposure with s > ρ; Proposition 3(a) scoped to equal payments with exact covariance form; niche-taste range corrected; assumptions behind the bundle and toy results labelled; Proposition 3(b) scoped to funded accounts; Lightning comparison and corollary fee test fixed; 402, card fee and Spotify share sourced; Zora, Cloudflare and Brave updated; privacy objection added.*
