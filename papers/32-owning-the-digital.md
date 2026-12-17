---
title: "Owning the Digital"
subtitle: "NFTs, digital scarcity and provenance: what a token confers in law and in practice, and the 2021–2026 market record set against the claims made for it"
series: "Second Anthology, Part VI: The Wider Field"
paper: 32
version: "v0.2"
date: 2026-12-09
status: "draft, reviewed"
license: "CC BY 4.0"
---

# Owning the Digital

*Second Anthology, Paper 32 · v0.2 · 9 December 2026*

## Abstract

Non-fungible tokens were sold on four promises: that they let people own digital things, that they make digital things scarce, that they give creators a share of every resale, and that they prove where a work came from. This paper asks what a token actually confers and how those promises fared in the 2021–2026 market. It separates what a buyer holds into four layers: the token itself, the pointer from the token to the work, the licence to use the work, and the service that gives the work its use. Law now recognises the first layer as property in England and Wales (the Property (Digital Assets etc) Act 2025) and, for trademark purposes, as goods in the United States (*Yuga Labs v. Ripps*, 2025). The other three layers are where the promises weaken. By default a buyer receives no copyright; among top-selling collections studied, about a third of metadata sat on ordinary company servers; and when a company closes, as Nike's RTFKT did in January 2025, the service layer goes with it. The market record, from CryptoSlam's annual totals and CoinGecko's wash-trading study, shows reported sales of $15.7 billion in 2021, $23.7 billion in 2022, $8.7–8.8 billion in 2023 and 2024 and $5.6 billion in 2025, and a run rate of about $1.6 billion a year in November 2026. Wash trading was 67 per cent of reported volume on the largest marketplaces in January 2022 and 23 per cent in February 2023, so organic volume fell about threefold over that period where reported volume fell sevenfold. Three results follow. First, royalty income is bounded by the royalty rate times secondary volume: at November 2026 volume, even a universally paid 5 per cent royalty would yield about $1.5 million a week across all chains, 2 per cent of the $76 million creators earned in the peak week of April 2022, and the fall in volume alone, 15 to 30 times against 2022 averages, would have cut royalty income by that much had every marketplace kept enforcing royalties. Second, royalties were concentrated: a few hundred collections took four-fifths of $1.8 billion, and a power law fitted to Galaxy Digital's two figures predicts the largest earner's take within 1 per cent of Yuga Labs' reported $147.6 million, an entity-level figure that flatters the fit. Third, the promise of permanence depends on the weakest layer: on illustrative, assumed failure rates, the metadata of between 39 and 72 per cent of the top-selling NFTs studied would still resolve after 25 years, an upper bound on how many would still show their images. Tokens did what tokens can do: they record who holds an entry on a ledger, cheaply and verifiably. What people thought they were buying was mostly in the other layers.

## Plain-language summary

An NFT is an entry on a blockchain that says a particular wallet holds a particular token. People bought them believing they were buying digital art, collectibles or membership. This paper asks what they actually got. The answer is that the token is real property, and the law now says so, but the token usually does not include the copyright to the picture, often points to a file kept on a company's server, and depends on companies that may close. The market rose to about $24 billion of sales in 2022, though much of that was people trading with themselves to inflate volume, and fell to about $5.6 billion in 2025 and a pace of about $1.6 billion a year by late 2026. Creators were promised a cut of every resale. That worked while marketplaces enforced it, but once competing marketplaces made royalties optional, and trading fell, creators' income collapsed: even if every sale today paid a 5 per cent royalty, creators would earn about 2 per cent of what they earned in the best week of 2022. Most royalties went to a few hundred projects. What NFTs do well is record who owns a token, publicly and cheaply. What they promised beyond that depended on law, licences, servers and companies, which is to say on trust.

---

## 1. The question

In March 2021 Christie's sold a digital work by the artist Beeple, *Everydays: The First 5000 Days*, as an NFT for $69.3 million [1]. Within a year, sales of NFTs ran to billions of dollars a month. The case made for them had four parts. NFTs would let people *own* digital things, as they own books and paintings. They would make digital things *scarce*, ending the infinite copy. They would give creators a *royalty* on every resale, which the art market had never managed. And they would make *provenance* public: the chain of owners back to the artist, visible to anyone.

This paper asks what an NFT confers, in law and in practice, and how the four promises fared. It is an investigation. It sets the market's own data, from sales trackers, a wash-trading study and royalty research, against each claim, and it builds three small results from those data: a ceiling on royalty income, a description of how concentrated royalties were, and an illustrative estimate of how long the works themselves survive.

The first anthology's *One's Own Anchor* studied a narrow question in mechanism design: what a cryptographic record evidences beyond the thing it was anchored to. Its starting point was a projection that was "independent of its fellow, expensive to forge, and evidences nothing but its anchor" [2]. An NFT is a plain case of that pattern. The token is hard to forge and independent of other tokens, but what it evidences, without anything more, is its own minting and transfer: that a key signed a record. Whether that record carries a picture, a right or a membership depends on things outside the chain. The paper is about those things.

## 2. Background

### 2.1 What an NFT is, technically

An NFT is a token on a blockchain with a unique identifier. The most common standard, Ethereum's ERC-721 (2018), defines a contract that maps each token identifier to an owner's address and lets owners transfer tokens [3]. Each token may carry a *token URI*, a string that points to a metadata file, which in turn names an image or other media. The token, its owner and its transfer history live on the chain. The metadata and the media may live on the chain, on a content-addressed network such as IPFS (where a file is named by a hash of its contents and served by whoever chooses to store it), or on an ordinary web server.

### 2.2 Digital scarcity before NFTs

Scarcity of digital goods is older than blockchains. Software licences, game items and digital editions were all made scarce by a vendor who controlled the database. Paper 35 treats virtual economies such as EVE Online, where items have been scarce for two decades because the game's operator says so. What NFTs changed was who keeps the database: the record of who holds which item moved from a vendor's server to a public chain, so that items could be traded outside the vendor's control and their issuance checked by anyone. They did not make the underlying image scarce; anyone can copy the file. They made the *token* scarce.

### 2.3 Provenance and royalties in the art market

Provenance, the documented history of a work's ownership, is central to the art market's pricing and to its fight against forgery and looted art. It is kept in sales records, catalogues raisonnés and dealers' files, incompletely and often privately. Resale royalties for artists, the *droit de suite*, exist by law in the European Union and the United Kingdom, at rates that taper from 4 per cent down to 0.25 per cent, with a cap of €12,500 per sale, but not in the United States at the federal level. The art market has long argued that a resale right is costly to administer and drives sales to jurisdictions without one. NFT royalties were offered as a resale right enforced by code, paid automatically, everywhere.

### 2.4 Earlier papers in this series

Paper 1 asked when shared agreement needs a blockchain and found that the case is strongest where many parties who do not trust a single keeper need the same record. Paper 26 (*Tokens for Things*) found that a token's claim on an off-chain asset is only as good as the weakest link in the path from token to asset, and that loss along the path is the sum of each link's probability of failure times its loss. Paper 31 (*What Trust Is*) found that blockchains remove the need to trust anyone about validity and nothing else. All three apply here.

## 3. State of the art

### 3.1 The market record

**Table 1. NFT sales, all chains (CryptoSlam).**

| Period | Reported sales | Note |
|---|---|---|
| 2021 | $15.7bn | [4] |
| 2022 | $23.7bn | [4] |
| 2023 | $8.7bn | [4] |
| 2024 | $8.83bn | Ethereum and Bitcoin $3.1bn each, Solana $1.4bn [4] |
| 2025 | $5.6bn | 1.34bn tokens in existence; average sale $96 (2024: $124) [5] |
| Week to 28 Nov 2026 | $30.4m | 141,014 buyers; average sale $51.94 [6] |

Different trackers report different totals for the same years, because they cover different chains and filter wash trades differently; Table 1 uses one tracker throughout. The weekly figure for late November 2026 annualises to about $1.6 billion, 7 per cent of 2022's reported total and 28 per cent of 2025's. In 2025, about 58 million sales against 1.34 billion tokens in existence means that at most 4.4 per cent of tokens could have traded even once. The NFT market capitalisation tracked by CoinGecko was about $1.1 billion on 30 November 2026, down from about $1.6 billion a month earlier, during a month in which ether fell by about a quarter [7].

The record of particular projects followed the market. Nike bought the NFT studio RTFKT in December 2021 and announced on 2 December 2024 that it would wind it down in January 2025 [8]. A September 2023 study by the gambling-research site dappGambl of 73,257 collections found 69,795, about 95 per cent, with a market capitalisation of zero ether, and estimated that 23 million people held them [9]. That study measured last trades and floor listings, not considered valuations, and an illiquid collection may have a zero floor and still hold value for its owners; but the order of magnitude is not in doubt.

### 3.2 Wash trading

Wash trading, in which a trader buys from themselves to inflate volume, was common in NFT markets, encouraged by marketplaces that paid token rewards in proportion to volume. A CoinGecko study using Footprint Analytics data on the six largest marketplaces found $11.56 billion of wash trading in January 2022, 67.1 per cent of their reported volume, falling to $0.58 billion in February 2023, 23.4 per cent [10]. On individual marketplaces in February 2023, wash trades were 85 per cent of X2Y2's reported volume, 81 per cent of LooksRare's, 13 per cent of Blur's and 6 per cent of OpenSea's [10].

### 3.3 Royalties

Galaxy Digital Research estimated in October 2022 that Ethereum NFT creators had earned about $1.8 billion in royalties. The top ten projects took $489 million, 27 per cent; 482 collections took 80 per cent. Yuga Labs (Bored Ape Yacht Club and related collections) earned $147.6 million, Nike $91.6 million and Art Blocks $82 million [11]. Nansen's data, as reported, put creators' royalty earnings at a peak of about $76 million in one week of April 2022, falling to about $3.8 million a week by June 2022 [12]. The peak week was a spike, not a run rate.

Royalties in the ERC-721 standard are not enforced by the token contract. They were paid because marketplaces chose to collect them. Through 2022 rival marketplaces made them optional: X2Y2, then Magic Eden (the leading Solana marketplace) on 15 October 2022, and the automated market maker Sudoswap removed them [11]. OpenSea, which had enforced royalties of up to 10 per cent, built an on-chain *operator filter* to block trading on venues that did not pay. Under competition from Blur, launched in October 2022, it made fees optional on 17 February 2023, with a 0.5 per cent minimum, for collections without on-chain enforcement [23]; Blur set a matching 0.5 per cent minimum. Then, on 17 August 2023, OpenSea announced it would retire the filter, making creator fees optional for new collections after 31 August 2023 and for existing ones after 29 February 2024 [13]. Nansen reported in July 2023 that royalty earnings had fallen to their lowest in two years [24]. A response from creators and some platforms was to move royalty enforcement into the token itself, for example through standards that restrict transfers to approved marketplaces, which trades the token's free transferability for the creator's income.

### 3.4 The law

**Property.** The Law Commission of England and Wales concluded in June 2023 that crypto-tokens, including NFTs, can be objects of property rights but fit neither traditional category of personal property, things in possession and things in action. The Property (Digital Assets etc) Act 2025, which received Royal Assent on 2 December 2025, confirms that a thing is not excluded from personal property merely because it is neither, leaving the courts to develop a third category [14].

**Trademark.** In *Hermès International v. Rothschild*, a New York jury found in February 2023 that the artist Mason Rothschild's "MetaBirkins" NFTs infringed and diluted Hermès's Birkin trademark, awarding $133,000 [15]; Rothschild's appeal, argued in the Second Circuit in October 2024, was undecided at the time of writing [25]. In *Yuga Labs v. Ripps*, decided on 23 July 2025, the Ninth Circuit held that NFTs are goods under the Lanham Act and can carry trademark rights, rejected the defendants' First Amendment and fair-use defences, but reversed summary judgment on infringement, finding genuine disputes over likelihood of confusion, and remanded for trial [16]. The parties settled in April 2026 before a retrial [26].

**Copyright.** Buying an NFT does not transfer the copyright in the work it points to. As Miles Jennings and Chris Dixon of the venture firm a16z put it when proposing standard licences in August 2022, "without a license or assignment of the copyright from the NFT creator, the buyer cannot exercise any of the rights" to reproduce, adapt or publicly display the work [17]. Licences across projects varied from full commercial rights (Bored Ape Yacht Club's original terms) to personal display only, to CC0 public-domain dedications; a16z offered six standard variants [17].

**Securities.** The US Securities and Exchange Commission settled with Impact Theory in August 2023 ($6.1 million) and Stoner Cats in September 2023 ($1 million), treating NFT sales marketed on promises of future value as unregistered securities offerings [18]. Under new leadership in 2025 it closed its investigations of OpenSea (February 2025) and Yuga Labs (March 2025) without action [18]. A joint SEC–CFTC interpretation released on 17 March 2026 treats "digital collectibles" as not securities in themselves, with exceptions for fractionalised collectibles and collectibles sold with promises of managerial effort; the release sorts crypto assets into categories and does not single out NFTs [19][27]. The CLARITY Act's NFT provisions, including a safe harbour for NFT offers and transfers, remained unenacted after a Senate cloture vote on the bill failed on 15 September 2026 [28]. OpenSea's planned SEA token, due in the first quarter of 2026, was postponed in March 2026 [29].

### 3.5 Where the works are kept

A study of top-selling NFTs on OpenSea by Hamza Salem (2024) found the metadata URI pointing to IPFS for 38.8 per cent, to centralised servers such as Amazon Web Services or Google Cloud for 31.7 per cent, to the chain itself for 25.6 per cent, and uncertain for 3.9 per cent [20]. These are shares of metadata, not of images: on-chain metadata can still name an image stored elsewhere. IPFS content survives only as long as someone stores ("pins") it; a 2023 measurement study found much of IPFS's own infrastructure hosted in a few cloud providers [21]. On-chain storage is the only option whose survival is tied to the chain's.

## 4. Investigation

### 4.1 Method

The investigation uses a numpy script (`code/32-owning-the-digital/nft.py`, Appendix A). It (1) tabulates the market record from one tracker; (2) adjusts reported volume for wash trading at the two dates the CoinGecko study reports; (3) derives a ceiling on royalty income (Proposition 1); (4) fits a power law to Galaxy's two concentration figures and checks it against figures the fit did not use (Proposition 2); and (5) estimates, on stated assumptions, how many of the top-selling NFTs studied would still have resolvable metadata after 10 and 25 years (Proposition 3). Market figures come from published trackers and studies; no chain data are processed here.

The four claims are set against the evidence in §4.6.

### 4.2 Wash trading exaggerated both the boom and the bust

From the CoinGecko figures, reported volume on the six largest marketplaces was about $17.2 billion in January 2022 and $2.5 billion in February 2023, a sevenfold fall. Removing wash trades leaves organic volume of about $5.7 billion and $1.9 billion: a threefold fall. Wash trading inflated the peak far more than the trough, because the incentive programmes that rewarded it were strongest at the peak. The headline collapse was real but smaller than reported figures suggest; so was the boom.

The adjustment cannot be extended to later years from these data, because the study ends in February 2023 and CryptoSlam's totals apply their own wash filter. Comparisons across trackers are not like for like.

### 4.3 The royalty ceiling

A royalty is a share of secondary sales, so a creator's royalty income can be no larger than the rate times the volume of resales that pay it.

**Proposition 1 (royalty income is bounded by turnover).** Creator royalty income R in a period satisfies R ≤ r·p·V, where V is secondary sales volume, r the royalty rate and p the share of volume on which royalties are paid. At the week to 28 November 2026 volume of $30.4 million (all sales, primary and secondary, so an overstatement of V), a 5 per cent royalty paid on every sale (p = 1) yields at most $1.5 million a week, 2.0 per cent of the April 2022 peak of $76 million a week. Even a 10 per cent royalty paid universally yields 4 per cent. If half of volume pays, as on a market split between royalty-paying and optional venues, the ceiling halves to $0.76 million.

Turning the bound around, the April 2022 peak week implies secondary volume of at least $1.0–1.5 billion that week at realised royalty rates of 5–7.5 per cent, above April 2022's organic average of about $0.9 billion a week (DappRadar's $3.8 billion for the month [30]), which confirms that the $76 million week was a spike. By June 2022, actual royalties of $3.8 million a week were only 2.5 times today's universal-5-per-cent ceiling.

The proposition is arithmetic, but it settles a question the debate over optional royalties often blurred. Creators' royalty income fell for two multiplicative reasons, a fall in p as marketplaces made royalties optional and a fall in V as trading collapsed, and the second alone, at today's volume, would have cut income by roughly 15 to 30 times, against 2022's average week ($0.46 billion) or April 2022's organic week, even if every marketplace had kept enforcing royalties (by 33 to 50 times against the single peak week). Royalties are a tax on turnover. A market built on rapid resale pays them richly; a market where collectors hold pays little, however the royalty is enforced.

### 4.4 Who earned the royalties

**Proposition 2 (royalties followed a power law, with a short head).** A Zipf distribution, in which the k-th largest collection earns a share proportional to k^(−s), fits Galaxy's two figures exactly with s = 0.88 over about 1,400 royalty-earning collections. The fit predicts that the largest earner took 8.2 per cent of $1.8 billion, or $147 million, against Yuga Labs' reported $147.6 million, and that the second took $80 million, against the second-largest reported earner, Nike, at $91.6 million (13 per cent off); Art Blocks, at $82 million, ranks third.

Two cautions apply. A two-parameter curve fitted to two points always fits them; only figures it did not use test it. The top-earner check passes, but Galaxy's Yuga figure covers three collections (Bored Ape Yacht Club, Mutant Ape Yacht Club and Otherside), so the comparison is between an entity and a ranked collection, which flatters the fit; Nike's figure is also an entity's. And the fitted N of 1,400 is an artefact of forcing a single power law: dappGambl's census of over 73,000 collections and the many thousands that set royalties imply a far longer tail of collections earning very little. No single Zipf curve matches both of Galaxy's figures with tens of thousands of collections: at N = 10,000 or 50,000, putting 80 per cent in the top 482 needs s of about 1.1 or more, which gives the top ten 40 per cent or more, far above 27 per cent (the script's sensitivity table). A long tail consistent with both figures needs a flatter head than that and a sharp drop after about rank 500. Either way, the conclusion is robust: a few hundred collections earned four-fifths of all royalties. Under the fit, the median of about 1,400 earners took some $460,000 in total; counting every collection that set a royalty, the median was far lower.

That matters for the claim that NFT royalties would support artists broadly. They supported some, very well. Galaxy's own researcher warned at the time that royalties "may be dwindling" and that the total was concentrated [22]. The art market's resale right is criticised for paying mostly the estates of famous artists; NFT royalties showed the same shape, for the same reason: royalties follow resale volume, and resale volume follows fame.

### 4.5 What survives

**Proposition 3 (permanence is set by the weakest layer; illustrative).** Assume that on-chain metadata resolves for as long as the chain exists; that IPFS-hosted metadata becomes unreachable with an annual probability of 1–5 per cent (when no one pins it); that metadata on centralised servers becomes unreachable at 3–10 per cent a year (as companies close, change domains or stop paying for hosting); and that "uncertain" storage fails at 5–15 per cent a year. Applied to the storage shares in §3.5, the metadata of 61–86 per cent of the top-selling NFTs studied would still resolve after 10 years, and of 39–72 per cent after 25. Image hosting is a further layer, so the share that would still show its image is at most these figures.

The hazard rates are assumptions, not measurements; the paper found no published long-run survival study of NFT media. Their ranges are chosen to bracket plausible business-failure and link-rot rates, and the result should be read as the shape of the problem, not a forecast. The shape is the point. The token survives as long as its chain. The work it names survives as long as whoever stores it. Paper 38 (*Keeping Records for a Century*) takes up the economics of paying for storage that long.

### 4.6 The claims against the evidence

**Table 2. Four claims set against the record.**

| Claim | What the token does | What the record shows | Verdict |
|---|---|---|---|
| Ownership | Records which address holds the token; transfers it | Token is property (E&W Act 2025) and goods (Yuga v. Ripps 2025); copyright not included by default [14][16][17] | Holds for the token; not for the work |
| Scarcity | Fixes the number of tokens in a collection | 1.34bn tokens by 2025; ~95% of 73,257 collections at zero floor (2023) [5][9] | Holds per collection; collections are not scarce |
| Royalties | None by itself in ERC-721; marketplaces collected | Optional on main venues by Feb 2024; ceiling at today's volume ~2% of the peak week; 482 collections took 80% [11][13] | Failed as enforced by code; bounded by turnover anyway |
| Provenance | Public history of the token's transfers from its minting address | Strong for born-digital works minted by the artist; nothing about off-chain works or whether the minter had the right [1][20] | Holds for the token's chain of custody; not for authenticity of the minting |

**Observation 1.** Each claim holds at the token layer and weakens at every other. This is not a failure of the technology but a description of what it is: a ledger of who holds which entry. The promises that went beyond it were promises about licences, storage, services and markets, each of which depends on parties off the chain.

**Observation 2.** Provenance is the strongest of the four. For a work that was born digital and minted by its artist from a known address, the token's history is a complete, public, tamper-evident provenance record, better than the art market's. The weakness is at the start: the chain cannot say whether the person who minted a token had the right to, and minting other people's work was common enough that marketplaces built reporting and takedown processes for it.

### 4.7 Findings

1. Reported NFT sales were $15.7bn (2021), $23.7bn (2022), $8.7–8.8bn (2023–24), $5.6bn (2025) and an annualised ~$1.6bn in late November 2026 (Table 1; reported [4][5][6]).
2. Wash trading inflated the peak more than the trough: on the six largest marketplaces, reported volume fell sevenfold from January 2022 to February 2023, organic volume threefold (§4.2; computed from [10]).
3. Royalty income is bounded by rate times paying secondary volume; at November 2026 volume, universal 5 per cent royalties would pay about 2 per cent of the April 2022 peak week, and the fall in volume alone (15–30× against 2022 averages) would have cut royalty income that much under full enforcement (Proposition 1; derived).
4. A few hundred collections earned four-fifths of royalties; a Zipf fit to two published figures predicts the top earner within 1 per cent (an entity-level figure) and the second within 13 per cent (Proposition 2; fitted, weakly tested).
5. On illustrative, assumed failure rates, the metadata of 39–72 per cent of top-selling NFTs studied would still resolve after 25 years, an upper bound for their images (Proposition 3; illustrative).
6. Every promise holds at the token layer and weakens at the licence, storage and service layers (Table 2; judgement).

### 4.8 Sensitivity

Proposition 1 uses total weekly sales, including primary mints, as a stand-in for secondary volume, which overstates the ceiling; it also uses CryptoSlam's all-chain figure, which includes collections that never set royalties. Both biases make the ceiling generous. Proposition 2's fit depends on Galaxy's two figures, which measure royalties at transaction time and do not show what creators received after marketplace fees or price changes in the tokens paid. Proposition 3 scales with the hazard assumptions: halving every hazard raises the 25-year range to about 56–84 per cent; doubling it lowers it to about 29–56 per cent. In every case the on-chain quarter of metadata survives and the rest decays.

## 5. The four lenses

### 5.1 Technical

The technical lens shows that the token layer does exactly what it promises. ERC-721 gives each token a unique identifier, an owner and a transfer function; the chain records every transfer; anyone can check who holds a token and where it came from. What the standard does not do is bind the token to anything outside its contract. The token URI is a string. If it names a server, the server's operator decides what the URI returns. If it names an IPFS hash, the content is fixed but its availability is not. If the media are stored on the chain, as for the Art Blocks generative works, whose generating code is stored on Ethereum and rendered off it, the work is as durable as the chain and the ability to run the code.

Royalties show the limits of enforcement by code. A royalty can only be enforced by code that controls transfers, and controlling transfers is exactly what makes a token less free to move. The 2022–2024 history is a natural experiment: enforcement held while one marketplace dominated and chose to collect, and failed once competitors offered traders a cheaper route. *Requisite Richness*, a paper in the first anthology, would put it as a mismatch of variety: a royalty rule enforced at the marketplace is too poor to control traders who can route around the marketplace.

### 5.2 Economic

The economics of NFTs combine three things that are easy to confuse: the value of owning a token, the value of the right or experience it gives access to, and the value of trading it. In 2021–22 the third dominated. Volume was inflated by wash trading paid for by marketplace token rewards; prices were supported by expectations of resale; royalties were large because turnover was large. As turnover fell, all three fell together, and Proposition 1 shows that the royalty model could not have survived the fall in turnover even with perfect enforcement.

Scarcity in the NFT market was scarcity per collection, not scarcity of collections. Anyone could mint a new collection, and 1.34 billion tokens existed by 2025 [5]. A market in which supply of new varieties is unlimited and buyers are drawn by expected resale is a market in which most varieties go to zero; dappGambl's 95 per cent is what that structure predicts. The collections that kept value, a few generative art series and the earliest collections, did so through the things that sustain value in any collectible market: history, recognition and a community of holders.

### 5.3 Institutional

Law has caught up with the token layer faster than with the others. The English Act of 2025 and the Ninth Circuit's 2025 ruling settle that a token is property and can be a branded good. They do not settle what rights in the underlying work a buyer acquires, which depends on the licence; and licences were inconsistent, sometimes changed after sale, and often unclear about whether they passed to later buyers [17]. The a16z licences were an attempt at the institutional fix O'Neill (paper 31) would recognise: standard, public terms that make what the buyer gets checkable.

The securities question moved with US politics. In 2023 the SEC treated some NFT sales as unregistered offerings because of how they were marketed; in 2025–26 it closed investigations and, with the CFTC, treated collectibles as not securities in themselves [18][19]. The underlying point is stable: an NFT sold as a collectible is a collectible; one sold on promises of returns from the issuer's efforts can be an investment contract. The token is the same in both cases. The marketing differs.

### 5.4 Human and ecological

The human lens sees two groups. For artists working in digital media, NFTs created a market where there had been almost none. Some earned more from primary sales and royalties in 2021–22 than in their careers before, and generative art found collectors. For most buyers, NFTs were speculative assets bought near a peak; dappGambl's estimate of 23 million holders of collections at zero floor [9] is a measure of how many people bought a token that no one now bids for. Many of those buyers believed, reasonably given the marketing, that they owned the image; they owned the token.

The ecological lens notes that the 2021–22 boom happened on Ethereum under proof of work, so each mint and trade carried an energy cost that attracted criticism from artists. Ethereum's move to proof of stake in September 2022 cut that cost by more than 99 per cent (paper 25), and most NFT activity since has been on proof-of-stake chains, though Bitcoin Ordinals, on proof of work, made up about a third of 2024's sales [4].

## 6. Synthesis

An NFT is a ledger entry: a record, kept on a public chain, that a particular address holds a particular token. That record is now property in English law and a good under US trademark law. It is cheap to keep, impossible for anyone else to alter, and transparent in its history. Those properties are real, and for born-digital works minted by their artists they give a provenance record better than the physical art market has.

Everything else that NFTs were sold on lives in layers the ledger does not control. The *licence* decides whether the buyer may use the work; by default they may not. The *pointer* decides whether the token still names the work in years to come; for about a third of the top-selling NFTs studied, a company's server decides. The *service* decides whether the token does anything; when the company closes, it stops. And the *market* decides whether the token is worth anything; for 95 per cent of collections, by 2023, it was not.

Royalties are the clearest case of a promise that confused the layers. They were presented as a property of the token but were a policy of the marketplace, and when marketplaces competed the policy went. Even had it held, Proposition 1 shows that royalties are a share of turnover, and turnover fell by 15 to 30 times from 2022's levels. The lesson is not that the technology failed but that a token cannot carry more than its ledger records. The rest has to be carried by licences, storage and institutions, and the cost of those does not disappear because the token is on a chain.

## 7. The strongest case against

**"The crash proves nothing; every new asset class has a bubble."** True, and the paper does not argue that NFTs are worthless. It argues that what a token confers is narrower than what was claimed, which would be true at any price. The market record matters because it tested the royalty claim directly: royalties depended on turnover, and turnover fell.

**"On-chain art solves the storage problem."** For works whose media are on the chain, it does, and those are a quarter of the top-selling NFTs studied [20]. The other three-quarters were not, and storing large media on chain is expensive. On-chain storage is a choice some projects make, not a property of NFTs.

**"Royalties can be enforced by code."** They can, by restricting which contracts may transfer a token. That makes the token less transferable, which is part of what buyers valued, and it shifts power to whoever keeps the list of approved marketplaces. Enforcement by code is enforcement by a policy encoded in a contract, with someone choosing the policy.

**"NFTs created a market for digital artists that did not exist before."** This is the strongest case for them and the paper accepts it. For some artists the market was transformative. The paper's point is about the distribution: royalties followed a power law, and most collections went to zero.

## 8. What would change the conclusion

- A legal ruling or statute that an NFT carries rights in the underlying work by default would change Table 2's ownership verdict.
- A sustained recovery in secondary volume to 2022 levels, with royalties paid, would revive the royalty model and weaken Proposition 1's practical force (not its arithmetic).
- A long-run measurement of NFT media availability with failure rates well below the assumed ranges would weaken Proposition 3.
- Broader census data showing royalties spread across many thousands of creators, not a few hundred, would contradict Proposition 2.

## 9. What is declined

The paper does not measure on-chain royalty payments or media availability directly: the environment in which it was written cannot reach chain data services, so it relies on published trackers and studies, and its script can be rerun with live data by anyone with an indexer. It does not value any collection or advise on buying. It does not treat tokenised real-world assets (paper 26), gaming items (paper 35) or identity tokens (paper 34). It does not survey art-historical debates about whether NFT art is art.

## Related papers in this series

Paper 1 (*What a Blockchain Is For*) asks when a shared ledger is needed. Paper 25 (*The Physical Footprint*) covers energy. Paper 26 (*Tokens for Things*) traces the path from token to off-chain asset. Paper 31 (*What Trust Is*) finds where trust remains in "trustless" systems. Paper 35 (*Play, Ownership and Virtual Economies*) treats game items. Paper 38 (*Keeping Records for a Century*) takes up permanent storage.

## Appendix A. Computation

`code/32-owning-the-digital/nft.py`, output in `output.txt`:

1. Table 1 from CryptoSlam totals; annualised run rate from the week to 28 November 2026; 2025 sales count = $5.6bn / $96.
2. Wash adjustment: reported = wash / share; organic = reported − wash, for January 2022 and February 2023.
3. Proposition 1: R ≤ r·p·V for r ∈ {2.5, 5, 7.5, 10}% and p ∈ {1, 0.5, 0.2, 0.1}; implied peak-week secondary volume ≥ $76m / r; volume-fall ratios against 2022's average week, April 2022's organic week and the peak week.
4. Proposition 2: for each N on a log grid from 600 to 200,000, solve s so that the top 482 share is 80 per cent, and keep the N whose top-10 share is closest to 27 per cent; report shares and a sensitivity table.
5. Proposition 3: survival = on-chain share + Σ share_i·(1 − h_i)^T, with h_i at the low and high ends of the stated ranges.

## Claim status summary

| Claim | Status |
|---|---|
| Beeple sale $69.3m (March 2021) | reported [1] |
| Sales $15.7bn, $23.7bn, $8.7bn, $8.83bn (2021–24); $5.6bn, 1.34bn tokens, $96 average (2025) | reported [4][5] |
| Week to 28 Nov 2026: $30.4m, 141,014 buyers, $51.94 average | reported [6] |
| Wash trading 67.1% (Jan 2022), 23.4% (Feb 2023); organic fell 3× vs reported 7× | reported [10]; computed |
| Royalties $1.8bn; top 10 27%, 482 collections 80%; Yuga $147.6m | reported [11] |
| Peak royalties ~$76m in one week (Apr 2022); ~$3.8m/week by June 2022 | reported [12] |
| OpenSea creator fees optional (Aug 2023 / Feb 2024) | reported [13] |
| Royalty ceiling ~2% of the peak week at today's volume; volume fall 15–30× vs 2022 averages | derived (Prop. 1) |
| Zipf fit predicts top earner within 1% (entity-level), second within 13% | fitted (Prop. 2) |
| Metadata of 39–72% of top NFTs resolves after 25 years (upper bound for images) | illustrative (Prop. 3) |
| E&W Property (Digital Assets etc) Act 2025, Royal Assent 2 Dec 2025 | reported [14] |
| Yuga v. Ripps: NFTs are goods (9th Cir., 23 Jul 2025) | reported [16] |
| Buyer gets no copyright without licence or assignment | reported [17] |
| ~95% of 73,257 collections at zero market cap (Sept 2023) | reported [9] |
| Metadata URI: IPFS 38.8%, centralised 31.7%, on-chain 25.6% | reported [20] |

## References

[1] Christie's (2021). Beeple's opus: *Everydays: The First 5000 Days* sold for $69,346,250. https://www.christies.com/features/monumental-collage-by-beeple-is-first-purely-digital-artwork-nft-to-come-to-auction-11510-7.aspx

[2] *One's Own Anchor* (2026). First anthology (Derivation of Value). `dov-papers/ones-own-anchor.md`.

[3] Entriken, W., Shirley, D., Evans, J. and Sachs, N. (2018). ERC-721: Non-Fungible Token Standard. Ethereum Improvement Proposals. https://eips.ethereum.org/EIPS/eip-721

[4] Brave New Coin (2025). CryptoSlam reports $8.8 billion NFT sales in 2024. https://bravenewcoin.com/insights/cryptoslam-reports-8-8-billion-nft-sales-in-2024

[5] Cointelegraph via TradingView (2025). More NFTs, less money: supply rose to 1.3B as sales fell 37% in 2025 (CryptoSlam data; gives 2025 as $5.63bn against $8.9bn for 2024). https://www.tradingview.com/news/cointelegraph:2f18134cd094b:0-more-nfts-less-money-supply-rose-to-1-3b-as-sales-fell-37-in-2025/

[6] Wisevoter (2026). NFT sales dip 2.42% to $30.4 million weekly. 28 November 2026. https://wisevoter.com/world/2026/11/28/nft-sales-dip-2-42-percent-30-4-million-week

[7] Grailcap (2026). Digital art on Ethereum, November 2026. https://grailcap.substack.com/p/digital-art-on-ethereum-november

[8] Cointelegraph (2024). Nike-owned NFT wearables RTFKT to sunset in January. https://cointelegraph.com/news/nike-owned-nft-project-rtfkt-close-2025

[9] The Fader (2023). 95 percent of NFTs are worthless now, study finds. 21 September 2023 (reporting dappGambl, "Dead NFTs"). https://www.thefader.com/2023/09/21/95-percent-of-nfts-worthless-study-finds

[10] CoinGecko Research (2023). Total NFT wash trading, 2022–2023. https://www.coingecko.com/research/publications/nft-wash-trading-marketplaces

[11] The Block (2022). NFT royalties net projects $1.8 billion in revenue: Galaxy Digital Research. 21 October 2022. https://www.theblock.co/news/web3/2022-10-21-nft-royalties-have-generated-1-8-billion-with-nike-bayc-coming-out-top-galaxy-179004

[12] NFT News Today (2023). NFT royalty payments experience significant drop amidst changing landscape. 9 August 2023 (reporting Nansen). https://nftnewstoday.com/2023/08/09/nft-royalty-payments-experience-significant-drop-amidst-changing-landscape/

[13] The Block (2023). OpenSea disables royalty enforcement tool, makes creator fees optional. 17 August 2023. https://www.theblock.co/post/246095/opensea-disables-royalty-enforcement-tool-makes-creator-fees-optional

[14] Law Commission (2025). The Property (Digital Assets etc) Act 2025 has received Royal Assent. https://lawcom.gov.uk/news/the-property-digital-assets-etc-act-2025-has-received-royal-assent/

[15] The IP Press (2025). The MetaBirkin case and the future of IP in virtual fashion. 26 June 2025. https://www.theippress.com/2025/06/26/the-metabirkin-case-and-the-future-of-ip-in-virtual-fashion/

[16] *Yuga Labs, Inc. v. Ripps*, No. 24-879 (9th Cir. 23 July 2025). Summary: Crowell & Moring, https://www.crowell.com/en/insights/client-alerts/9th-circuit-marches-forward-to-the-future-finding-digital-assets-are-protected-under-trademark-law

[17] Jennings, M. and Dixon, C. (2022). The Can't Be Evil NFT licenses. a16z, 30 August 2022. https://a16zfrontier.com/posts/article/introducing-nft-licenses/

[18] Astraea Law (2025). NFT regulation 2025: after the SEC enforcement retreat. https://astraea.law/insights/nft-regulation-2025-sec-enforcement-retreat

[19] Croke Fairchild (2026). NFTs after CLARITY. 26 June 2026. https://crokefairchild.com/2026/06/nfts-after-clarity/

[20] Salem, H. (2024). Hidden risks: the centralization of NFT metadata and what it means for the market. arXiv:2408.13281. https://arxiv.org/abs/2408.13281

[21] Balduf, L., Korczyński, M., Ascigil, O., Keizer, N. V., Pavlou, G., Scheuermann, B. and Król, M. (2023). The cloud strikes back: investigating the decentralization of IPFS. *Proceedings of the ACM Internet Measurement Conference 2023*. https://dl.acm.org/doi/abs/10.1145/3618257.3624797

[22] CoinDesk (2022). NFT royalties may be "dwindling," Galaxy Digital researcher says. 24 October 2022. https://www.coindesk.com/web3/2022/10/24/nft-royalties-may-be-dwindling-galaxy-digital-researcher-says

[23] CoinDesk (2023). OpenSea goes zero-fee, makes creator royalties optional. 17 February 2023. https://www.coindesk.com/web3/2023/02/17/opensea-goes-zero-fee-creator-royalties-optional/

[24] The Block (2023). Earnings from NFT royalties hit two-year low: Nansen. https://www.theblock.co/post/237830/earnings-from-nft-royalties-hits-two-year-low-nansen

[25] The Fashion Law. Hermès v. Rothschild: a timeline of developments. https://www.thefashionlaw.com/hermes-v-rothschild-a-timeline-of-developments-in-a-case-over-trademarks-nfts/

[26] The Block (2026). Yuga Labs settles with appropriation artist Ryder Ripps. 8 April 2026. https://www.theblock.co/news/regulation/2026-04-08-bored-ape-yacht-club-yuga-labs-settles-appropriation-artist-ryder-ripps-trademark-396788

[27] SEC (2026). Press release 2026-30: SEC clarifies application of federal securities laws to crypto assets. 17 March 2026. https://www.sec.gov/newsroom/press-releases/2026-30-sec-clarifies-application-federal-securities-laws-crypto-assets

[28] DLA Piper (2026). Senate fails to advance the CLARITY Act. September 2026. https://www.dlapiper.com/en/insights/publications/2026/09/senate-fails-to-advance-the-clarity-act

[29] KuCoin News (2026). OpenSea delays SEA token launch. 16 March 2026. https://www.kucoin.com/news/flash/opensea-delays-sea-token-launch-new-timeline-unannounced

[30] Decrypt (2022). Moonbirds, Solana boost NFT market as April sales jump (DappRadar data). https://decrypt.co/99557/moonbirds-solana-boost-nft-market-april-sales-jump

---

*Owning the Digital, v0.2, 9 December 2026. Changes from v0.1 after a fresh-reviewer cold read: the $76m royalty week identified as a spike and the volume fall restated as 15–30× against 2022 averages (50× only against the peak week); Proposition 2's second-rank check corrected (Nike $91.6m, 13% off) and the tail argument reversed (a long tail needs a flatter head, not a steeper one); Proposition 3 restated for metadata, an upper bound for images; added OpenSea's February 2023 optional-fee step, the Yuga–Ripps settlement (April 2026), the pending Hermès appeal, the SEC–CFTC release's exceptions and date, the CLARITY citation and the postponed SEA token; [21] authors corrected; Bitcoin Ordinals noted.*
