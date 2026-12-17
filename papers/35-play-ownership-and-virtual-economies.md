---
title: "Play, Ownership and Virtual Economies"
subtitle: "From EverQuest and EVE Online to Axie Infinity: what tokens changed in game economies, and why open exit made play-to-earn depend on growth"
series: "Second Anthology, Part VI: The Wider Field"
paper: 35
version: "v0.2"
date: 2026-12-09
status: "draft, reviewed"
license: "CC BY 4.0"
---

# Play, Ownership and Virtual Economies

*Second Anthology, Paper 35 · v0.2 · 9 December 2026*

## Abstract

Online games have had economies for a quarter of a century. In 2001 the economist Edward Castronova estimated that the fantasy world of EverQuest had a gross national product per head between Russia's and Bulgaria's; EVE Online has employed economists and published monthly economic reports for years; Blizzard opened a real-money auction house in Diablo III in 2012 and closed it in 2014 because it "ultimately undermines Diablo's core game play." Blockchain games promised something new: that players would own their items as tokens, trade them freely for money, and earn a living by playing. Axie Infinity was the test. Its daily players rose to about 2.7 million in 2021, mostly in the Philippines, many as "scholars" playing on borrowed teams; its developers warned in February 2022 that "the Axie economy requires drastic and decisive action now or we risk total and permanent economic collapse"; its reward token lost more than 99 per cent of its value; and by 2026 its daily players numbered about 5,500 on one tracker's count. A 2026 industry study found that about 93 per cent of blockchain game projects had effectively died after up to $15 billion of investment. This paper asks what tokens changed. Its investigation sets Axie's economy against a simple accounting. First, a game economy that lets players cash out is a closed loop of money unless money enters from outside the player group: in steady state, players as a group can take out at most what new entrants pay in, minus everything paid to the operator, so on average they recover less than they paid. Calibrated to Axie in October 2021, unburned reward tokens were worth at most about $2.5–10 million a day if all were sold, which would have needed at least 7,000 to 29,000 new $350 team purchases a day. Second, lifetime earnings above the net entry price, which is what "earning" means, require the paying base to grow: paying the Manila minimum wage of about $10.74 a day to teams that keep earning for 90 days requires growth of about 2.1 per cent a day, doubling every 33 days. Third, the economies that last either forbid cash exit, as EVE does, or fund it from outside revenue, and their operators earn from subscriptions and sales, not from new players' entry fees. Tokens gave players a record of ownership that outlives the game; they did not give the items value once the game's growth stopped. Ownership of an item and the value of an item turned out to be different things, and only the operator's game sustains the second.

## Plain-language summary

Video games have long had their own money and items, and players have long traded them, sometimes for real money. Blockchain games tried to make this official: items became tokens players owned, and playing could earn tokens worth real money. Axie Infinity, a game about breeding and battling cartoon creatures, was the biggest example, with millions of players in 2021, many in the Philippines earning money they needed. Then it collapsed. This paper explains why with simple arithmetic. If players can take money out of a game, and the game has no other income, the only money available to pay them is what new players bring in to buy creatures. So, unless someone outside the game puts money in, players as a whole can never earn more than new players spend, and earnings that look like a wage need a stream of new money that doubles about every month. When growth slowed, the money stopped. Games like EVE Online have rich economies that have lasted for over twenty years, helped by the fact that game money cannot legally be cashed out and the company earns from subscriptions. Owning a token proved to be different from owning something valuable: the token still exists, but its value depended on the game staying popular.

---

## 1. The question

In 2021 a new phrase entered the language of games and of development economics: *play-to-earn*. Axie Infinity, a game made by the Vietnamese studio Sky Mavis, let players battle and breed creatures called Axies, each a token on a blockchain, and earn a token called Smooth Love Potion (SLP) that could be sold for money. At its peak about 2.7 million people played daily [1], and in the Philippines the game became, for a few months, a source of income during pandemic lockdowns. Its whitepaper promised to "deliver property rights to all users of the internet, starting with gamers" [2]. A wave of blockchain games followed, financed by billions of dollars of venture capital.

By 2026 the wave had broken. This paper asks what tokens changed in game economies, using the long record of virtual economies before blockchains as a baseline and Axie as the main case. It asks three questions: what blockchain ownership gave players that earlier games did not, why the play-to-earn model failed, and what distinguishes virtual economies that last.

It is an investigation that sets one game's token economy against its design and against an accounting identity. The first anthology's *What the Burn Buys* asked what a token burn purchases for the system that performs it [3]. Axie's design relied on burns: SLP was to be consumed by breeding. Section 4 shows that a burn moves value only if someone outside the loop pays for what is burned.

## 2. Background

### 2.1 Virtual economies before blockchains

Online worlds developed economies as soon as they had persistent items. In 2001 Castronova surveyed players of EverQuest and estimated, from the prices at which players traded game currency and items for dollars on eBay, that the world of Norrath had a gross national product per head somewhere between Russia's and Bulgaria's [4]. Second Life, launched in 2003, sanctioned exchange between its Linden dollar and the US dollar. EVE Online, a space game launched in 2003 by the Icelandic studio CCP, built a single-shard economy in which players mine, manufacture, trade and destroy ships, and hired an economist, Eyjólfur Guðmundsson, who published a quarterly economic newsletter [5]; CCP now publishes monthly reports. EVE lets players buy a game-time item, PLEX, with money and sell it to other players for game currency (ISK), but players cannot legally sell ISK for money; doing so breaks the game's rules, because EVE is designed as a closed system [5].

The exception that proves the rule was Diablo III. Blizzard launched the game in 2012 with a real-money auction house in which players could sell items for cash, taking a fee. In September 2013 it announced that both the real-money and gold auction houses would close on 18 March 2014; its production director said the auction house "ultimately undermines Diablo's core game play: kill monsters to get cool loot" [6]. The best way to acquire items had become buying them, and the game became a market.

Players also earned money from games long before blockchains, outside the rules. *Gold farming*, playing to collect game currency and items for sale to other players for real money, became an industry in the 2000s. Richard Heeks estimated in 2008–2009 that about 400,000 people worked as gold farmers, earning on average about $145 a month, that 80 to 85 per cent of the work took place in China, and that the global market could easily be worth more than $1 billion a year, serving perhaps 5 to 10 million buyers [12]. Gold farming was the earlier play-to-earn: work in low-wage countries paid for by players in high-wage ones who wanted to skip the grind. It was funded from outside the game's loop, by buyers who valued their own time, which is the outside revenue Proposition 1 below requires. Operators fought it because it distorted their worlds; Axie made it the business model.

Vili Lehdonvirta and Castronova's textbook *Virtual Economies* (2014) set out the design discipline that grew from these experiences: an operator chooses which flows of value enter and leave a world, prices are signals to be managed, and real-money trade changes the purpose for which people play [13].

### 2.2 Faucets and sinks

Game economists describe currency with two flows: *faucets*, which create money (rewards for killing monsters, completing missions), and *sinks*, which destroy it (fees, taxes, repairs, items consumed). If faucets exceed sinks, the money supply grows and prices rise. EVE's monthly reports track both; in November 2025 players spent about 1,116 trillion ISK, up 15 per cent from a year before, and the ISK money supply grew about 5.5 per cent in the month and about 7.5 per cent over the year, by one analyst's reconstruction of CCP's data [7]. The operator tunes faucets and sinks to keep the economy healthy, as a central bank might, and can change the rules at will.

### 2.3 What blockchains added

Blockchain games put items, and sometimes currencies, on a public chain as tokens. Three things changed. Items could be traded outside the operator's marketplace and outside its rules. Ownership was recorded publicly, so that items would survive the operator's decisions, and in principle the game itself. And the game's currency could be listed on exchanges and sold for money, so that the exit the closed economies forbade became a design feature. Paper 32 (*Owning the Digital*) found that an NFT confers the token and depends on other layers for everything else; a game item is the plainest case, because its use exists only in the game.

### 2.4 Axie's design

In Axie, a player needed a team of three Axies to start; in October 2021 the cheapest team cost about $350 [8]. Players earned SLP by winning battles and completing daily quests. Breeding two Axies to make a new one cost SLP and AXS, Axie's governance token, with SLP burned in the process; each Axie could breed at most seven times [8]. New Axies were sold on Axie's marketplace, which took a 4.25 per cent fee for the community treasury [8]. The intended loop was that players would earn SLP, breeders would buy SLP to breed, and new Axies would be sold to new players. Because many players could not afford a team, owners lent teams to "scholars" who played and shared the earnings, often keeping 30 per cent or more and sometimes up to 75 per cent [1][8].

## 3. State of the art

### 3.1 Axie's rise and fall

**Table 1. Axie Infinity in figures.**

| Date | Figure | Source |
|---|---|---|
| 2021 peak | ~2.7m daily players | [1] |
| Oct 2021 | ~2.35m owners of Axies, 60–65% scholars (estimate); ~8.4m Axies; D30 retention 25–30%; ~55% of players in the Philippines | [8] |
| Oct 2021 | SLP minted ~100–200m a day, burned ~50–100m; mint/burn ~2.5 and rising | [8] |
| Sep 2021 | Scholar earnings fell below the Philippine minimum wage | [1] |
| Feb 2022 | Daily emissions cut by over 130m SLP (−56%): "drastic and decisive action now or we risk total and permanent economic collapse" | [9] |
| Feb 2022 | SLP at $0.01, down 94% from July 2021's $0.39 (later down >99%) | [1][9] |
| 23 Mar 2022 | Ronin bridge hacked for ~$620m; attributed to North Korea's Lazarus Group | [1] |
| Apr 2023 | ~250,000 average daily players | [1] |
| 2026 | ~5,500 daily active users (DappRadar, via Caladan) | [10] |

The figures tell a familiar story. The game grew very fast in mid-2021, its token prices peaked as growth peaked, the mint of SLP ran ahead of the burn, and earnings in local terms fell below the minimum wage by September 2021, before the wider crypto market fell. Sky Mavis cut emissions sharply in February 2022; the price briefly doubled and then fell further [9]. The Ronin bridge hack in March 2022, covered in paper 18, came after the economy had already broken.

### 3.2 A conventional comparison: Counter-Strike skins

Valve's Counter-Strike 2 has the largest real-money item market in conventional games. Cosmetic items ("skins") can be sold on Valve's Steam Community Market for credit that can be spent on Steam but not withdrawn to a bank; Valve charges about 15 per cent on such sales [15]. Third-party marketplaces, notably in China, let players sell skins for cash outside Valve's system [15]. One price tracker estimated the tradable stock at over $6 billion in October 2025 and about $7 billion by August 2026 [15]. On 23 October 2025 Valve changed the rules for exchanging skins, letting players trade five high-tier skins for a knife or gloves; prices of knives and gloves fell by up to 60–70 per cent and the market by almost a third within about 30 hours, an estimated loss of $1.7–2.5 billion, and Valve did not reverse the change [15].

The case shows two things the blockchain games also showed. A market in game items can be large and long-lived when the items are bought for their own sake and the operator's revenue does not depend on resale. And the operator's power over the rules is the dominant risk to the items' value, whatever the form of ownership.

### 3.3 The industry

A 2026 report by the crypto venture firm Caladan, as reported by CoinDesk, found that roughly 93 per cent of blockchain game projects were effectively dead after up to $15 billion of investment; funding to studios fell 93 per cent by 2025; tokens were down about 95 per cent from their peaks; more than 300 blockchain games had shut down; and only 12 per cent of gamers surveyed had tried a crypto game [10]. Games built on Axie's own network, Ronin, were among the 2026 closures: Pixiland abandoned its token in January 2026, and Forgotten Runiverse was taken offline "until further notice" later that month [11].

### 3.4 Diagnoses

Contemporary analysts identified the problem early. A detailed analysis of Axie's economy in late 2021 (data to 31 October) by the games consultancy Naavik concluded that "the value of new Axies and SLP is propped up by new players putting fresh money into the game," and warned that slowing growth in new players would bring a recession, because scholars cashing out SLP changed its owner without burning it, and a growing Axie population reduced demand for breeding [8]. Others compared the model to a pyramid. The paper's investigation turns that diagnosis into an identity that does not depend on the details of Axie's design.

## 4. Investigation

### 4.1 Method

The investigation uses a numpy script (`code/35-virtual-economies/games.py`, Appendix A). It (1) states the accounting of a game economy that lets players cash out and has no outside revenue (Proposition 1); (2) calibrates it to Axie's published figures for October 2021; (3) derives the growth needed to pay players a given daily amount (Proposition 2); and (4) compares closed and open economies. It uses published figures; it does not reconstruct Axie's on-chain flows, which the environment in which it was written cannot reach.

### 4.2 The accounting of an open-exit game

Consider a game in which players pay to enter (buying items from other players or the operator), earn tokens by playing, and sell those tokens or items for money. Suppose no money enters from outside the player group: no advertisers, subscriptions or sponsors paying players, no speculators buying tokens they never use, and no operator subsidies. Then every dollar a player takes out was paid in by another player.

**Proposition 1 (without outside money, players as a group recover less than they pay).** In a game economy with open exit and no money entering from outside the player group, the cash available to players per period equals the cash new entrants pay in, minus all payments to the operator (marketplace fees, breeding fees paid to the treasury, the operator's own sales). If the paying base is constant at N, with each unit staying on average 1/δ days and paying k to enter, then entrants pay in kδN a day; with operator take f, players as a group can take out at most k(1 − f)δ per unit per day, and over an average stay each recovers at most k(1 − f), less than they paid. Unsold holdings do not change this in a steady state with constant prices, because they are valued the same at entry and exit.

The proposition is an identity, and its force is in what it rules out. No arrangement of faucets, sinks, burns or breeding fees changes the total, because burning a token destroys it without bringing money in. *What the Burn Buys* asked what a burn purchases [3]; here the answer is that a burn raises the price of the remaining tokens only by making them scarcer, and the money that buys them must still come from someone. Within the loop, the only someone is the next player. Outside money did exist in Axie: speculators bought SLP and AXS, the treasury and venture funding paid staking rewards, and some people bought Axies to collect or play for fun. Each relaxes the proposition by the amount it brings in; Section 5.2 argues it was small relative to cash-out.

The proposition does not say individual players cannot profit. Early players, breeders and owners of scholar teams profited a great deal, because they sold to later players. It says that the average player cannot, and that every player's profit is another's loss plus the fees.

### 4.3 Calibration to Axie

In October 2021, Naavik estimated that 100 to 200 million SLP were minted a day and 50 to 100 million burned [8]. Much of the SLP not burned was sold for money, since scholars needed cash, though some was held. At prices between $0.05 and $0.10, the range of that autumn, unburned SLP was worth about $2.5 million to $10 million a day, or $0.9 billion to $3.7 billion a year, an upper bound on what was sold. At the central case (150 million minted, 60 million burned, $0.07), it was about $6.3 million a day, $3.15 per daily player.

That cash had to come from somewhere. Under Proposition 1, it came mostly from new team purchases, largely by managers who then lent the teams to scholars, and from speculators. At $350 a team, $6.3 million a day is 18,000 new teams a day; the full range is 7,000 to 29,000. These are floors, since part of each purchase paid players who were leaving and selling their teams rather than buying newly bred Axies. Scholar turnover (D30 retention of 25 to 30 per cent [8]) did not by itself bring in money; the money came when someone bought a team.

Paying players a living wage was further out of reach. The Philippines sets minimum wages by region; in Metro Manila it was 537 pesos a day from November 2018 to June 2022, about $10.74 at 50 pesos to the dollar. Paying that to two million daily players would take about $21.5 million a day, $7.8 billion a year, or about 61,000 new $350 teams a day. The scholars' earnings fell below the minimum wage in September 2021 [1] because the inflow did not reach that level.

The emissions cut of February 2022, more than 130 million SLP a day or 56 per cent of daily supply, implies a pre-cut mint of about 230 million a day, above Naavik's October range, consistent with its observation that the mint/burn ratio was rising [8][9]. Cutting emissions reduced the number of tokens chasing the inflow, which raised the price of each for a week; it did not raise the inflow, which was falling.

### 4.4 The growth requirement

**Proposition 2 (lifetime earnings above the net entry price require growth).** If paying units (teams) earn w per day in cash on average, and each new unit pays k(1 − f) net of the operator's take, then entrants per day must satisfy k(1 − f)E = wN. Writing E = (δ + g)N, where δ is the daily departure rate and g the daily growth rate of the paying base, gives g = w/(k(1 − f)) − δ, which is positive exactly when lifetime earnings w/δ exceed the net entry price k(1 − f), that is, when the average unit earns more than it paid. With an entry price of $350 and fees of 4.25 per cent:

- paying $3.15 a day (the October 2021 central case) to teams that earn for 90 days needs no growth (lifetime pay $284, below $335 net); the base can shrink by about 0.2 per cent a day;
- paying the Manila minimum wage of $10.74 a day to teams that earn for 90 days needs growth of about 2.1 per cent a day, doubling the base every 33 days, nearly two thousandfold in a year;
- for 180 days, the same wage needs 2.65 per cent a day, doubling every 27 days;
- for 30 days, the same wage needs no growth, because lifetime pay ($322) is below the net entry price: the team earns back less than it cost.

The relevant stay is how long a purchased team keeps earning, not how long a scholar stays; teams pass from one scholar to the next, so team lifetimes exceed scholars' D30 retention.

The proposition makes the play-to-earn promise exact. A game can pay players a little, less than they paid to enter spread over their stay, without growing. To let the average buyer earn back more than they paid, it must grow, and to pay a wage over months it must double its paying base every month or so. No game, and no economy, sustains that for long; Axie's daily players went from millions to hundreds of thousands within eighteen months of its peak [1].

The growth requirement disappears if the game has outside revenue. A game that people pay to play for enjoyment, or that advertisers or sponsors pay to reach players, can pay some players from that revenue indefinitely. Esports prize pools and streaming income are examples. That is the difference between a game economy and a closed loop of money, and Axie's design had very little outside revenue relative to what it paid.

### 4.5 Closed economies

EVE Online shows the alternative. Its currency can be bought with money through PLEX but cannot legally be sold for money [5]. The operator earns from subscriptions and PLEX sales, outside revenue in Proposition 1's terms, and players' activity inside the game creates and destroys ISK without any need for new players' money to pay old players. The money supply can grow, at about 7.5 per cent over the year to November 2025 [7], and the operator manages it through sinks and faucets. Players value ISK because they value what it buys in the game, not because they can cash it out.

The closed design has costs: players who spend years building assets cannot legally realise them, and grey markets in game currency exist. CCP itself has experimented beyond it: EVE Frontier, a separate game announced in 2024, is moving onto the Sui blockchain, a plan many EVE players opposed [16]. Axie, for its part, has since funded player rewards partly from its treasury, which is outside money in Proposition 1's terms and works only while the treasury lasts. But it removes the condition that broke Axie. Diablo III's experience shows the other side: opening a cash exit turned the game into a market and its designers into market makers, and Blizzard closed it [6].

### 4.6 Findings

1. In a game economy with open exit and no money entering from outside the player group, players as a group take out only what new entrants pay in, minus all payments to the operator; on average they recover less than they paid (Proposition 1; identity).
2. Calibrated to Axie in October 2021, unburned SLP was worth at most $2.5–10 million a day; selling it all would have required at least 7,000–29,000 new $350 teams a day (§4.3; calibrated to [8]).
3. Lifetime earnings above the net entry price require growth; paying the Manila minimum wage to teams that earn for 90 days requires about 2.1 per cent a day, doubling every 33 days (Proposition 2; derived).
4. Axie's daily players fell from about 2.7 million to about 250,000 by April 2023 and about 5,500 by 2026; about 93 per cent of blockchain game projects died after up to $15 billion of investment (reported [1][10]).
5. Durable virtual economies either forbid cash exit (EVE) or fund it from outside revenue (Second Life's land fees, Counter-Strike's buyers of cosmetics); Diablo III opened a real-money exchange and closed it (reported [5][6][7][15]).

### 4.7 Sensitivity

Proposition 1 holds for any fee level and any token design; outside revenue is the only escape, and adding it reduces the growth requirement in Proposition 2 by the outside revenue per player per day. The calibration depends on Naavik's estimates of mint and burn, which were themselves ranges; across the full range the conclusion that cash-out required thousands of new teams a day holds. Proposition 2's numbers depend on the average stay: longer stays raise the growth needed to pay a given wage, because each player draws on the inflow for longer. Entry prices that rise with demand, as Axie's did in mid-2021, reduce the number of entrants needed but raise what each loses if growth stops.

## 5. The four lenses

### 5.1 Technical

The technical lens shows that tokens did what tokens do. Axies are still on the Ronin chain; their owners still hold them; anyone can verify their history. Ownership in the ledger sense outlived the game's economy and, for other Ronin games such as Forgotten Runiverse, the game itself [11]. But the use of a game item exists only in the game's software, run by its operator. A token for a creature in a game that no one plays is a record without a referent, which is paper 32's finding in its purest form.

Interoperability, the idea that items could move between games, was promised and not delivered at scale. Each game must implement the item's appearance and behaviour, and there is little reason for one studio to support another's items. The chain makes items portable as records, not as objects.

### 5.2 Economic

The economic lens is Proposition 1's. A game that pays players in money is either funded from outside the loop or funded by later players. Axie had some outside revenue, for example from people who bought Axies to collect or to play for fun, but nowhere near enough to fund cash-out at its 2021 scale; Naavik found about 90 per cent of the treasury's revenue came from breeding fees, which are paid by players preparing Axies for sale to new players [8]. That is the loop.

Gold farming and Counter-Strike skins show where outside revenue comes from in game economies that do pay: players who value their time or their appearance more than the money they spend. In both, the buyers are not trying to earn back what they pay. In Axie, nearly everyone was trying to earn, and a market in which every participant expects to take out more than they put in cannot clear except by growth.

There is a broader lesson for token design. Much of the field's vocabulary, *sinks*, *burns*, *emissions*, *utility*, describes the movement of tokens within a system. None of it creates money. A token's price is supported by people willing to pay money for it, and inside a closed loop those people are the next entrants. Papers 3 and 8 made the same point about blockchains' own security budgets: issuance is paid for by holders through dilution, and fees are the only outside revenue.

### 5.3 Institutional

The institutional lens sees two things. First, the operator remained sovereign. Sky Mavis changed emission rates, breeding costs and reward rules repeatedly, as any game operator does, and these changes moved the value of players' tokens more than anything players did [8][9]. Token ownership did not give players control of the rules, and governance tokens did not change that in practice (paper 21).

Valve's skin market shows the point without tokens: a single rule change in October 2025 removed an estimated $1.7–2.5 billion of item value in a day and a half [15]. Ownership in the ledger sense does not protect against the owner of the rules.

Second, regulators treated game income as income. The Philippine Department of Finance said in August 2021 that, "regardless of how it is characterized, it's taxable, subject to income tax," and noted that Sky Mavis was not registered with the tax authority [14], and the scholar arrangement, in which owners lent assets to players who kept a share of earnings, resembled employment or sharecropping more than play. Paper 29 (*Who Crypto Serves*) found that crypto's clearest benefits reach people in places where local money has failed; Axie reached people in a place where work had failed during lockdowns, and paid them from the pockets of later entrants in the same and similar places.

### 5.4 Human and ecological

The human lens cannot leave out the scholars. For some months in 2021, Axie income helped families in the Philippines and elsewhere through lockdowns, and the people who joined early and left in time gained. Those who joined late, often by borrowing to buy teams or by signing scholarship agreements with heavy shares to owners, lost. Proposition 1 says that is not an accident of execution: in a closed loop, later entrants fund earlier ones.

There is also the question of play. Diablo III's designers concluded that a cash market undermined the game's core pleasure [6]. Players who play to earn are working, and a game designed to pay them is designed around a wage, not around fun. Caladan's finding that "gamers never showed up" [10] is a finding about that design: the people who came for earnings left when earnings fell, and the people who play for fun did not come.

The ecological lens notes that Ronin and most game chains use low-energy consensus; the footprint of these economies was small.

## 6. Synthesis

Virtual economies are old and can be rich and durable. What keeps them healthy is that the operator controls the flows of money and items, and that game money does not leave the game legally, so that the operator's revenue from subscriptions and sales funds the world. Blockchain games changed two things. They made items the players' tokens, which gave a permanent public record of ownership. And they opened an exit, letting game currency and items be sold for money freely.

The first change worked as advertised and turned out to matter less than expected, because an item's value depends on the game, and the game depends on its operator. The second change was decisive. An open exit turns a game economy into a loop of money in which players are paid by later players. Proposition 1 shows that, without outside revenue, players as a group recover less than they paid; Proposition 2 shows that paying them a wage requires the player base to double about every month. Axie's numbers fit both: cash-out in late 2021 needed thousands of new teams a day, wages needed tens of thousands, and when growth slowed, the token and the earnings fell together.

Ownership of an item and the value of an item are different things. Tokens secured the first. Only a game people want to play, funded from outside the loop, secures the second.

## 7. The strongest case against

**"Play-to-earn failed because of execution, not the model."** Axie made mistakes: emission rates too high, a bridge too weakly secured. But Proposition 1 does not depend on execution. Any design without outside revenue faces the same identity; better tuning changes how fast the loop runs, not where the money comes from.

**"Outside revenue exists: people buy items to play for fun."** Yes, and a game where that revenue is large relative to what players cash out can sustain some cash-out. That is a game with a market, like the trading of skins in some conventional games, not a game that pays a living. The test is the ratio, and in Axie's case breeding fees, paid within the loop, dominated [8].

**"EVE's closed economy is unfair to players who cannot realise their assets."** It may be. The paper does not argue closed economies are better for players in every respect; it argues they do not depend on growth to pay players, because they do not pay them in money at all.

**"Gold farming shows play-to-earn can work."** It does, in the sense that people were paid to play for years. But gold farmers were paid by buyers outside the loop, players with money who wanted to save time, and operators fought the practice because it damaged their games. That is consistent with Proposition 1: the money came from outside. Axie's design tried to make the players who played and the players who paid the same population, and when new payers stopped coming, the loop had no outside source.

**"Ownership still matters: players kept their Axies."** They kept the tokens, which is real. Whether that is worth much depends on the game. When a Ronin game went offline in 2026, its players' tokens survived and had nothing to do [11].

## 8. What would change the conclusion

- A blockchain game with open exit that sustained cash payments to players above their entry cost for several years without growth or outside revenue would contradict Proposition 1, and would need explaining.
- Evidence that Axie's outside revenue (purchases by collectors and players playing purely for fun) was comparable to its cash-out would weaken the calibration's reading.
- A game in which items moved between independently operated games at scale would weaken the technical lens's verdict on interoperability.

## 9. What is declined

The paper does not reconstruct Axie's on-chain flows, because the environment in which it was written cannot reach chain data; it relies on published estimates and states the procedure for checking them. It does not assess the many games that use tokens only for cosmetic items without cash-out, or conventional games' skin markets. It does not treat the Ronin hack in detail (paper 18) or the securities status of game tokens. It does not attempt a full welfare analysis of scholarships.

## Related papers in this series

Paper 3 (*Who Pays for Security*) and paper 8 (*Monetary Policy by Code*) treat issuance and fees. Paper 18 (*Crossing Between Chains*) covers the Ronin hack. Paper 21 (*Ruling a Protocol*) treats governance tokens. Paper 29 (*Who Crypto Serves*) treats who benefits. Paper 32 (*Owning the Digital*) treats what a token confers. Paper 36 (*Paying Creators by the Minute*) treats payments that do come from outside a loop: from audiences to creators.

## Appendix A. Computation

`code/35-virtual-economies/games.py`, output in `output.txt`:

1. Proposition 1: cash per player per day = k(1 − f)δ for k = $350, f = 4.25%, mean stays 30, 90 and 180 days.
2. Calibration: cash-out = p(M − B) for M ∈ {100, 150, 200}m, B ∈ {50, 60, 100}m SLP per day, p ∈ {$0.05, $0.07, $0.10}; entrants = cash-out / $350; minimum-wage requirement at 537 PHP / 50 PHP per USD.
3. Proposition 2: g = w/(k(1 − f)) − δ, positive iff w/δ > k(1 − f), for w ∈ {$1, $3.15, $10.74} and stays of 30, 90 and 180 days; doubling time ln 2 / ln(1 + g).
4. Closed versus open comparison from published figures.

## Claim status summary

| Claim | Status |
|---|---|
| Norrath GNP per head between Russia and Bulgaria (2001) | reported [4] |
| EVE closed system; economist; ISK cash-out against rules | reported [5] |
| Diablo III auction houses closed 18 Mar 2014; "undermines… core game play" | reported [6] |
| EVE money supply +5.5% (Nov 2025), ~+7.5% y/y; 1,116tn ISK spent | reported [7] |
| EVE Frontier moving to Sui (Oct 2025); player opposition | reported [16] |
| Axie: 2.7m peak daily players; ~250k (Apr 2023); Ronin hack ~$620m | reported [1] |
| Axie Oct 2021: mint 100–200m, burn 50–100m SLP/day; $350 entry; 4.25% fee; D30 25–30% | reported [8] |
| Feb 2022 emissions cut >130m SLP/day (−56%); "collapse" quote | reported [9] |
| ~93% of web3 games dead; up to $15bn; Axie ~5,500 DAU (2026) | reported [10] |
| Pixiland, Forgotten Runiverse 2026 | reported [11] |
| Gold farming ~400,000 workers, ~$145/month, >$1bn/yr (2008–09) | reported [12] |
| Philippine DOF: Axie earnings taxable (Aug 2021) | reported [14] |
| CS2 skins ~$6–7bn; 23 Oct 2025 rule change cut $1.7–2.5bn; Steam funds not withdrawable | reported [15] |
| Players recover ≤ k(1 − f) without money from outside the player group | identity (Prop. 1) |
| Unburned SLP ≤ $2.5–10m/day; ≥7,000–29,000 teams/day if all sold | calibrated |
| Lifetime pay > net entry needs growth; $10.74/day over 90 days needs ~2.1%/day | derived (Prop. 2) |

## References

[1] Wikipedia. Axie Infinity (citing Reuters, April 2023, and other sources). https://en.wikipedia.org/wiki/Axie_Infinity

[2] Sky Mavis. Axie Infinity whitepaper: introduction. https://whitepaper.axieinfinity.com/

[3] *What the Burn Buys* (2026). First anthology (Derivation of Value). `dov-papers/what-the-burn-buys.md`.

[4] Castronova, E. (2001). Virtual worlds: a first-hand account of market and society on the Cyberian frontier. CESifo Working Paper 618. https://ideas.repec.org/p/ces/ceswps/_618.html

[5] NPR Planet Money (2009). EVE Online's got a real economist. August 2009. https://www.npr.org/sections/money/2009/08/eve_onlines_got_a_real_economi.html

[6] GameSpot (2013). Diablo III auction houses closing March 2014. https://www.gamespot.com/articles/diablo-iii-auction-houses-closing-march-2014/1100-6414544/

[7] The Nosy Gamer (2025). EVE Online's November 2025 monthly economic report: what's up with the money supply? 8 December 2025. https://nosygamer.blogspot.com/2025/12/eve-onlines-november-2025-monthly.html

[8] Naavik / Deconstructor of Fun (2021). Axie Infinity: infinite opportunity or infinite peril? https://www.deconstructoroffun.com/blog/axie-infinity-deconstruction

[9] CoinDesk (2022). Axie Infinity reduces SLP emissions to prevent "collapse". 8 February 2022. https://www.coindesk.com/tech/2022/02/08/axie-infinity-reduces-slp-emissions-to-prevent-collapse

[10] Reynolds, S. (2026). More than 90% of web3 games failed after $15 billion boom as gamers never showed up: Caladan. CoinDesk, 23 April 2026. https://www.coindesk.com/markets/2026/04/23/more-than-90-of-web3-games-failed-after-usd15-billion-boom-as-gamers-never-showed-up-caladan

[11] BitPinas (2026). List of web3 game shutdowns in 2026. https://bitpinas.com/learn-how-to-guides/list-of-web3-game-shutdowns/

[12] Heeks, R. (2009). Understanding "gold farming": developing-country production for virtual gameworlds. *Information Technologies and International Development* 5(3), 95–97. https://pure.manchester.ac.uk/ws/portalfiles/portal/32551192/FULL_TEXT.PDF

[13] Lehdonvirta, V. and Castronova, E. (2014). *Virtual Economies: Design and Analysis*. MIT Press. https://research.aalto.fi/en/publications/virtual-economies-design-and-analysis/

[14] Manila Bulletin (2021). Axie Infinity earnings subject to tax: DOF. 23 August 2021. https://mb.com.ph/2021/08/23/axie-infinity-earnings-subject-to-tax-dof/

[15] VGTimes (2026). The CS2 skin economy: billions of dollars, million-dollar knives, and a $2 billion crash in 30 hours. https://vgtimes.com/articles/164703-cs2-skins-economy-billions.html

[16] Fenris (formerly CCP Games) (2025). EVE Frontier to launch on layer-1 blockchain Sui. 8 October 2025. https://fenris.com/news/2025/eve-frontier-to-launch-on-layer-1-blockchain-sui ; PC Gamer, EVE players are in revolt over CCP's blockchain plans, https://www.pcgamer.com/games/mmo/eve-players-are-in-revolt-over-ccp-s-blockchain-plans-none-of-us-want-this-crypto-slop/

---

*Play, Ownership and Virtual Economies, v0.2, 9 December 2026. Changes from v0.1 after a fresh-reviewer cold read: Proposition 1 restated for money from outside the player group (speculators, subsidies) and all payments to the operator; Proposition 2 restated as "lifetime earnings above the net entry price require growth", with its condition and the 30-day case; the relevant stay is a team's earning life, not a scholar's; calibration labelled an upper bound on cash-out and a floor on team purchases; Finding 5 no longer says Diablo III was the only cash exit; DOF quote corrected; Naavik dated late 2021; EVE PLEX wording and EVE Frontier added.*
