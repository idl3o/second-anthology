---
title: "Social Networks Without Owners"
subtitle: "Decentralised social protocols (ActivityPub, the AT Protocol, Nostr, Farcaster): identity, hosting, moderation and exit compared"
series: "Second Anthology, Part VI: The Wider Field"
paper: 33
version: "v0.2"
date: 2026-12-09
status: "draft, reviewed"
license: "CC BY 4.0"
---

# Social Networks Without Owners

*Second Anthology, Paper 33 · v0.2 · 9 December 2026*

## Abstract

Four protocols promise social networks that no single company owns: ActivityPub (the protocol of Mastodon and the "fediverse"), the AT Protocol (Bluesky), Nostr, and Farcaster. Each splits a social network into layers that a platform such as Twitter keeps in one company: identity, data hosting, distribution, indexing, the app, and moderation. This paper compares how each protocol divides those layers, who operates each one in practice, what a user can take with them when they leave, and how moderation works when no one owns the whole. It finds three things. First, the protocols decentralise the layers that are cheap to run and leave concentrated the layers that are expensive. On published figures, about 98,000 accounts that have posted sat on Bluesky's 4,283 independent data servers, against 41.4 million registered accounts at the end of 2025: about a quarter of 1 per cent, and under 1 per cent on any reasonable denominator. A full-network AT Protocol relay can be run for about $34 a month; Bluesky handled 9.97 million user reports in 2025, which at any plausible handling cost costs thousands of times more. Farcaster, whose founders' own client carried nearly all of its use, was sold with its protocol to Neynar in January 2026, its founders announcing they would return the $180 million they had raised, and sold again to Network School in October 2026; by late 2026 its monthly users numbered under 250,000. Second, federated moderation has a simple arithmetic: the reach of a server that hosts harmful content is the share of accounts on servers that do not block it. In a network shaped like Mastodon's, with the largest server at about a tenth of accounts, blocking by the ten largest servers cuts reach only to about 70 per cent; cutting it below 10 per cent needs either shared blocklists adopted by nine-tenths of the remaining servers by count or blocks by servers holding nine-tenths of accounts. Every server can enforce its own rules while the network still carries the content. Third, the protocols differ most in exit. A Bluesky user can move their identity and posts to another host without losing followers, and with a rotation key registered in advance and their own backup of their data can do so even if the old host refuses; a Mastodon user can redirect followers but leaves posts behind and needs the old server's cooperation; a Nostr user owns their identity outright as a key, with no way to recover it if the key is lost. The protocols make leaving possible. They have not, so far, made it common, and what keeps users together is still the expensive layers someone has to pay for.

## Plain-language summary

On Twitter or Facebook, one company runs everything: your account, your posts, who sees them, and what gets removed. Several newer systems try to split these jobs up so that no single company controls them all. Mastodon is a network of thousands of independent servers that talk to each other. Bluesky lets you keep your posts on any server you choose and move them later. Nostr lets your identity be a cryptographic key that no server can take away. Farcaster put identities on a blockchain. This paper compares them. It finds that the cheap jobs, such as storing your posts or passing messages along, really have been spread out, but the expensive jobs, such as building the feed everyone sees and dealing with millions of abuse reports, are still done mostly by one organisation in each network. In practice, well under one in a hundred Bluesky accounts is hosted by anyone other than Bluesky. Moderation works differently when no one owns the network: each server can block bad servers, but harmful content still reaches everyone on servers that do not. What these systems genuinely add is the ability to leave and take your identity and followers with you. Few people have used it yet.

---

## 1. The question

In 2019 Twitter's chief executive, Jack Dorsey, announced that the company would fund "a small independent team of up to five open source architects, engineers, and designers to develop an open and decentralized standard for social media" [1]. That project became Bluesky. By 2026 there were four main protocols with the same aim and different designs, and between them tens of millions of registered accounts. Each claims, in different words, to give users a social network that no one owns: one they can leave without losing their identity or audience, where no single company decides what may be said, and that survives the failure or sale of any one company.

This paper asks how far that claim holds. It is an investigation that compares the protocols on four questions: which layers of a social network each one decentralises, who actually operates those layers, what a user can take with them when they leave, and how moderation works without an owner. It relies on published measurements, company reports and protocol documentation, and adds three small results: a description of where hosting concentrates, an arithmetic of federated moderation, and an estimate of what the shared layers cost.

The first anthology's *Gluing the Gates* studied mechanisms built from other mechanisms and found that "every constituent can pass while the whole fails" [2]: local checks can all succeed while no consistent global outcome exists. Federated social networks are a plain case. Each server enforces its own rules, and can do so perfectly, while the network as a whole still carries content that most servers' rules forbid. Section 4.3 makes that precise.

## 2. Background

### 2.1 The layers of a social network

A platform such as Twitter does six jobs. It issues *identities* (accounts and handles). It *hosts* users' data (posts, follows, likes). It *distributes* that data, delivering posts to followers. It *indexes* the whole network to build timelines, search, counts and recommendations, which this paper calls the *view* layer. It provides the *app* through which people read and write. And it *moderates*: it sets rules, handles reports, removes content and suspends accounts. Decentralised protocols differ in which of these they separate and who may run each.

### 2.2 ActivityPub and the fediverse

ActivityPub, a World Wide Web Consortium recommendation since January 2018, is a federation protocol: independent servers, each with its own users, exchange posts and follows [3]. A user's identity is tied to their server's domain (alice@example.social). Each server hosts its users' data, delivers their posts to followers' servers, builds its own timelines and moderates its own users. Servers can *defederate*, refusing all traffic from another server, and many share blocklists of servers known for harassment or spam. Mastodon is the best-known software; others include Pixelfed (photos), Lemmy (forums) and Pleroma. Meta's Threads began federating with ActivityPub in 2024.

### 2.3 The AT Protocol and Bluesky

The AT Protocol, developed by Bluesky Social PBC, separates the layers further [4]. A user's identity is a *decentralised identifier* (DID), most often registered in the *PLC directory*, which maps it to a signing key and a current host, and can be shown as a domain-name handle. Data lives in a signed repository on a *personal data server* (PDS), which the user may choose and change. *Relays* crawl all PDSes and publish a single stream ("firehose") of every change. *AppViews* consume that stream to build timelines, threads and counts. Moderation is split: hosts and AppViews enforce baseline rules, and independent *labelers* publish labels that users can subscribe to; clients decide what to hide. Users choose among custom feeds built by anyone. Bluesky PBC runs the default PDSes, the main relay, the main AppView, the default labeler and the main app. Announced in September 2025, the PLC directory had by September 2026 moved to the Public Ledger of Credentials (PLC) Organization, a Swiss association with no owners, funded initially by Bluesky [5]. Bluesky's founding chief executive, Jay Graber, stepped down in March 2026; Toni Schneider became chief executive in July 2026 [22].

### 2.4 Nostr

Nostr ("notes and other stuff transmitted by relays"), proposed in 2020, is the most minimal design [6]. A user's identity is a public key; every post is an event signed with the matching private key. Users publish events to any *relays* they choose, and read from any relays they choose; relays are simple servers that store and forward events and may accept or refuse anyone. There is no global index, no federation between relays, and no protocol-level moderation beyond each relay's choice of what to store and each client's filters. Jack Dorsey, who left Bluesky's board in 2024, gave $10 million through his StartSmall foundation in July 2025 to a non-profit collective, "and Other Stuff," to develop Nostr software [7].

### 2.5 Farcaster

Farcaster, built by Merkle Manufactory from 2020, registers identities (FIDs) in a smart contract on OP Mainnet, an Ethereum rollup, with a custody address and a recovery address; users rent storage for their messages, which are replicated across a network of nodes (*hubs*, later the *Snapchain* network) [8]. Anyone could build a client, but Merkle's own client, Warpcast, renamed Farcaster in May 2025, carried nearly all of the network's use [9]. Merkle raised a $150 million Series A from Paradigm and a16z in 2024 at a reported $1 billion valuation [10].

### 2.6 Earlier papers in this series

Paper 4 (*One Person, One Key?*) and paper 34 (*Credentials You Carry*) treat identity. Paper 21 (*Ruling a Protocol*) found that governance by token votes carries no penalty for the voter. Paper 31 (*What Trust Is*) found that decentralised systems differ less in how many parties users trust than in how those parties are held to account. That last finding applies directly here.

## 3. State of the art

### 3.1 Use

**Table 1. Scale and hosting, late 2025 to late 2026.**

| Protocol | Accounts | Activity | Hosting concentration |
|---|---|---|---|
| AT Protocol (Bluesky) | 41.41m registered end 2025 [11]; ~47m Aug 2026 (estimate) [12] | MAU estimates 12–27m; DAU 1.5–3m (third-party, 2026) [12] | 98,337 ever-posting accounts on 4,283 independent PDSes (excl. bridge); top 10 hold 70% of these [13] |
| ActivityPub (Mastodon) | ~10.5m registered (Apr 2026) [14] | MAU under 1m (late 2025); peak ~2.6m (Nov 2022) [14] | 10,000+ servers; mastodon.social >1m registered (~10%) [14] |
| Farcaster | — | DAU peaked near 100,000 (2025); under 250,000 MAU, under 60,000 DAU (2026) [15] | One client carried nearly all use; sold to Neynar Jan 2026, then to Network School Oct 2026 [9][15][23] |
| Nostr | — | Estimates vary widely by tracker; one compilation reported about 3,700 daily active users (Oct 2025) [16] | No index; relays chosen per user |

Activity figures for these networks are estimates by outside trackers, and definitions differ. Table 1 is a picture of scale, not a league table.

### 3.2 Bluesky: decentralised in design, concentrated in operation

Bluesky's 2025 transparency report says there are "thousands" of PDSes and that "the majority" are hosted independently [11]. That is true of servers, not of accounts. An independent census of PDSes that counts accounts which have posted at least once lists 148,072 accounts on independent servers, of which 49,735 are on the bridge that connects Bluesky to the fediverse, leaving 98,337 [13]. The largest independent hosts are eurosky.social (20,750), certified.one (14,511) and tngl.sh (9,555); the top ten hold 70 per cent of independent accounts. The census counts accounts that have ever posted, so the comparison with the whole network is imperfect. Against 41.4 million registered accounts that is 0.24 per cent, a lower bound because many registered accounts never post; against the lowest monthly-activity estimate of 12 million it is 0.8 per cent, not a like-for-like upper bound because the census is not of monthly activity. On either figure, more than 99 in 100 accounts are hosted by Bluesky PBC.

The view layer is more concentrated still. A 2024 measurement study found a single AppView, operated by Bluesky, and called it and the main relay the network's main choke points [17]. It found 62 labelers announced, of which 36 issued labels; community labelers issued 88.7 per cent of labels in April 2024. Custom feeds were numerous (40,398 reachable) but three hosting services ran 95.8 per cent of them, one alone 85.9 per cent [17]. By 2026 the Blacksky project ran its own PDS, a full-network relay (atproto.africa), a full-network AppView, reported in January 2026 to cover about 42 million accounts and 18.5 billion records, and, from July 2026, a public beta app [18][24]; the Eurosky project offered hosting in Europe [19]. Bluesky's AppView still serves nearly all users.

### 3.3 Farcaster: decentralised identity, centralised everything else

Farcaster put identity on a public chain and replicated data across independent nodes, which made it, on paper, among the most decentralised designs. In practice one company built the dominant client, ran most of the infrastructure, set the storage prices and owned the brand. In October 2025 the Farcaster app reported 100,000 daily users, its peak [9]. On 21 January 2026 Neynar, a company that sold developer services on Farcaster, acquired the protocol, the clients and the token-launch platform Clanker from Merkle; Merkle announced it would return the roughly $180 million it had raised, including the 2024 Series A [9][15]. On 17 August 2026 Neynar said it was seeking a new home for Farcaster [15]. On 15 October 2026 Balaji Srinivasan's Network School acquired the app and protocol repositories, and introduced a "social smart contract" that users must accept to keep posting through its client [23]. Users who decline keep their identities, followers and history, and must use another client: a live test of the portability Section 4.4 discusses. Farcaster's protocol revenue, including Clanker, fell from about $27.9 million in the first quarter of 2026 to about $0.25 million in the third [15]. A fork of the data layer, Hypersnap, hosted on the Quilibrium network, was reported in April 2026 [9], showing that the data could be carried on without its original operator.

The network survived its owner's exit in one sense: identities on OP Mainnet and messages on the data network did not disappear. It did not survive in the sense that mattered to users: the place where nearly all of them used it changed hands twice in a year.

### 3.4 The fediverse: decentralised by default, small

The fediverse is the most decentralised network in operation: more than 10,000 Mastodon servers, run by individuals, non-profits, universities, companies and governments, each moderating its own users. It is also small, with fewer than a million monthly active Mastodon users in late 2025, against a peak of about 2.6 million after Twitter changed hands in November 2022 [14]. The largest server, mastodon.social, has more than a million registered accounts, about a tenth of the total. Threads' federation added a large, centrally run server to the network, and in June 2025 Threads added a fediverse feed and profile search [25]; the number of Threads accounts that turned federation on was small, about 10,000 of them federating with one large Mastodon server in January 2025 [26].

### 3.5 Moderation in practice

Bluesky's 2025 transparency report gives the scale of moderation on a network of this size: 9.97 million user reports filed by 1.24 million users, 2.45 million takedowns of accounts and content (including 2.08 million account takedowns), 16.49 million labels applied and 1,470 legal requests, up from 238 in 2024 [11]. It blocked access in Mississippi when that state's age-verification law took effect in August 2025, reopening to age-verified adults by December, and by the end of 2025 had age-verified about 365,000 accounts in the United Kingdom, the United States and Australia [11]. These are the jobs of an owner. On ActivityPub they fall on each server's administrators, mostly volunteers; on Nostr they fall on relay operators and on users' clients.

## 4. Investigation

### 4.1 Method

The investigation uses a numpy script (`code/33-social-protocols/social.py`, Appendix A). It (1) computes hosting shares from published figures (Table 1); (2) derives the reach of a server hosting harmful content under federated moderation and illustrates it on a network calibrated to Mastodon's shape (Proposition 1); (3) inventories what a user can take with them when leaving their host (Proposition 2, Table 3); and (4) compares the cost of the cheapest shared layer, the relay, with the cost of moderation (Proposition 3). Usage and hosting figures come from published reports and censuses; no network data are crawled here.

### 4.2 Where each layer sits

**Table 2. Who operates each layer, late 2026.**

| Layer | ActivityPub | AT Protocol | Nostr | Farcaster |
|---|---|---|---|---|
| Identity | Server's domain | DID in PLC directory (Swiss association) or a domain | Key pair, user-held | FID in a contract on OP Mainnet |
| Hosting | Each server | PDS of user's choice; >99% Bluesky PBC | Relays of user's choice | Replicated nodes (Snapchain) |
| Distribution | Server to server | Relays; main one Bluesky's, others exist ($34/month) | Relays | Node network |
| View (index) | Each server builds its own | AppView; Bluesky's serves nearly all users; Blacksky runs a full-network AppView (2026) | Each client assembles its own | Mostly the operator's (Network School since Oct 2026) |
| App | Many clients | Bluesky app dominant; others exist | Many clients | One client nearly all use |
| Moderation | Each server; defederation; shared blocklists | Host and AppView baseline; labelers; client filters | Relay choice; client filters | Operator's client; channel moderators |

**Observation 1.** Each protocol decentralises identity and hosting, which are cheap to run, and the AT Protocol and Nostr decentralise distribution too. The view layer, which needs the whole network's data and substantial computing, and moderation at scale, which needs staff, remain concentrated wherever the network is large. ActivityPub avoids a central view by giving each server only a partial view of the network, which is part of why discovery on Mastodon is hard. Nostr avoids it in the same way, and is smaller still.

### 4.3 The arithmetic of federated moderation

In a federated network, a server that hosts harmful content (spam, harassment, illegal material) reaches users on every server that federates with it. Each server decides independently whether to block it.

**Proposition 1 (reach is the share that does not block).** Let server i hold share w_i of accounts, and let b_i = 1 if server i blocks a given bad server. The bad server's reach is R = Σ w_i (1 − b_i). If the largest k servers block and each remaining server independently subscribes to a shared blocklist with probability q, then in expectation R = (1 − W_k)(1 − q), where W_k is the top k servers' share of accounts.

The proposition is an identity, and the simulation in the script only confirms it. Its value is in the numbers. On a network of 10,000 servers whose sizes follow a Zipf distribution calibrated so that the largest holds 10 per cent of accounts, as mastodon.social roughly does, the top ten servers hold 29 per cent and the top hundred 52 per cent. Then:

- if the ten largest servers block and no one else does, reach is about 71 per cent;
- if the hundred largest block, about 48 per cent;
- if the ten largest block and half the rest use a shared blocklist, about 35 per cent;
- cutting reach below 10 per cent needs a shared blocklist used by about nine-tenths of all remaining servers by count, or blocks by servers holding nine-tenths of accounts (on this distribution, the largest few thousand).

Two things follow. First, in federation, moderation of other servers is only as strong as its adoption. A rule that every server's administrator agrees with still leaves the content reaching whoever has not acted on it, which is *Gluing the Gates*' point in social form: every constituent passes, and the whole does not [2]. Shared blocklists are the fediverse's answer, and they work to the degree they are adopted, which moves the moderating power from each server to whoever maintains the most widely used list.

Second, the arithmetic explains why centralised moderation is efficient. On Bluesky, where more than 99 per cent of accounts are on one company's hosts and nearly all reading goes through one AppView, a single takedown reaches nearly everyone. The concentration that weakens the claim of decentralisation is what makes moderation work at scale.

### 4.4 What survives an exit

The protocols' strongest promise is that users can leave. Paper 31 called the ability to leave *exit accountability*: a party that misbehaves loses its users. Exit only disciplines an operator if leaving is cheap.

**Table 3. What a user takes when leaving their host.**

| Protocol | What moves | What it needs | What anchors identity |
|---|---|---|---|
| AT Protocol | DID kept; repository (posts, follows) moves to a new PDS; followers persist because their follow records point at the DID; direct messages do not move | Old PDS cooperates, or the user holds a pre-registered rotation key and their own backup of repository and media | PLC directory, or a domain |
| ActivityPub (Mastodon) | Followers redirected; follows, lists, blocks exported; posts stay behind (some other servers, such as GoToSocial, can import posts from an archive) | Old account still reachable to set the redirect; servers not blocking each other | The old server's domain |
| Nostr | Everything: the key is the identity and posts can be republished to any relay | The user keeps the private key; the base protocol has no key rotation or recovery (proposals such as NIP-41 unmerged) | Nothing outside the key |
| Farcaster | FID and its messages; any client can be used | The custody key or the recovery address | A contract on OP Mainnet |

Sources: [4][6][8][20][27][28].

**Proposition 2 (exit is as strong as the layer it depends on).** A user's ability to leave without losing identity or audience is bounded by the most centralised layer that the move depends on. On ActivityPub it is the old server's cooperation and domain: a server that shuts down without notice takes its users' identities with it. On the AT Protocol it is the PLC directory and the user's control of a rotation key; with such a key registered in advance and a backup of their data, a user can move even against a hostile host. Few users have done either. On Nostr it is the private key alone: the user can never be locked out by anyone else, and can never recover from losing the key. On Farcaster it is the OP Mainnet contract and the user's keys, and also, in practice, a client to go to, which for most users meant the one company that ran the dominant client. Network School's social contract of October 2026 is the test: users who decline it keep their identity and followers but must find another client.

The table shows real differences. The AT Protocol made portability a design goal and achieved the strongest form short of Nostr's, with a recovery path Nostr lacks. Mastodon's portability is partial: followers can be moved, but posts cannot, and the move needs the old account to remain reachable. Nostr gives the user total control at the price of total responsibility, which paper 4 and paper 31 found the least experienced users bear worst.

What the table does not show is use. Bluesky's independent hosts held about 98,000 posting accounts. If exit were common, the share would be larger. Users do not leave a host whose service is good, free and where everyone else is; the option disciplines the host only if the host believes users would use it.

### 4.5 What the shared layers cost

**Proposition 3 (the expensive layers do not decentralise cheaply; illustrative).** A full-network AT Protocol relay, without an archive, was run in 2025 on a $30-a-month server, about $34 with tax, or about $408 a year [21]. Bluesky handled 9.97 million reports in 2025, 0.24 per account [11]. At an assumed handling cost of $0.10 to $2.00 per report, covering automated triage and human review, moderation costs $1 million to $20 million a year, between about 2,400 and 49,000 times the relay. The AppView, which must index every post, like and follow on the network and serve tens of millions of timelines, sits between the two and was not costed publicly.

The handling costs are assumptions; Bluesky does not publish its moderation spending. The order of magnitude is not sensitive to them. The cheap layers of a social network, storing and forwarding signed data, have been decentralised because volunteers and small organisations can afford them. The expensive layers, building the shared view and moderating it, cost what a company costs, and in every large network one organisation pays for them. Farcaster is the case where the payer left: protocol revenue of about $32 million over three quarters of 2026, nearly all in the first and mostly from a token-launch business, against $180 million raised and returned [15].

### 4.6 Findings

1. More than 99 in 100 Bluesky accounts are hosted by Bluesky PBC; about 98,000 ever-posting accounts sit on 4,283 independent hosts, 70 per cent of them on ten (Table 1; computed from [11][13]).
2. In federated moderation, a bad server's reach is the share of accounts on servers that do not block it; on a Mastodon-shaped network, the ten largest servers blocking leaves about 70 per cent reach, and cutting it below 10 per cent needs near-universal blocklist adoption (Proposition 1; identity, illustrated).
3. Exit is strongest on Nostr (a key no one can revoke, and no recovery), then the AT Protocol (identity and posts move, followers persist; adversarial migration possible with a pre-registered rotation key and a backup), then Mastodon (followers move, posts stay, old server must cooperate) (Proposition 2, Table 3; from protocol documentation).
4. A full-network relay costs about $34 a month; moderation at Bluesky's 2025 report volume costs thousands of times more at any plausible handling cost (Proposition 3; illustrative).
5. Farcaster's dominant client and protocol were sold in January 2026 and again, to Network School, in October 2026; its founders announced they would return about $180 million (reported [9][15][23]).

### 4.7 Sensitivity

The independent-hosting share depends on the census's definition (accounts that posted at least once) and on the denominator; across registered accounts and the full range of activity estimates it stays between 0.2 and 0.8 per cent, though neither denominator matches the census's ever-posted definition exactly. Proposition 1's illustration depends on the server-size distribution: a flatter distribution makes blocks by the largest servers less effective and shared blocklists relatively more important; the identity itself holds for any distribution. Proposition 3 scales linearly with the assumed handling cost; even at one cent per report, moderation would cost about 240 times the relay.

## 5. The four lenses

### 5.1 Technical

The technical lens shows real achievements. The AT Protocol's signed repositories and DIDs make a user's data and identity independent of their host in a way no earlier large network managed; a relay that sees the whole network can be run by an individual; and labelers let anyone publish moderation judgements that others can choose to apply. ActivityPub is a stable, widely implemented standard that thousands of independent servers run. Nostr shows how little a protocol needs: signed events and dumb relays.

The limits are also technical. A global view of a large network, needed for search, counts, recommendations and spam detection, requires collecting and indexing everything, and that is costly at scale. The protocols that avoid a global view (ActivityPub, Nostr) give users a partial network; the one that embraces it (the AT Protocol) concentrates it in whoever can afford to build it. Bluesky's response is to make the view layer replaceable, so that competitors such as Blacksky can build their own from the same public firehose [18]. Replaceable is not the same as replaced.

### 5.2 Economic

Social networks have strong network effects: each user's value rises with the number of others, and users cluster where their contacts are. A protocol can lower the cost of leaving a company, but it cannot lower the cost of leaving one's contacts unless they leave too. The AT Protocol's design attacks this directly: because identity and follows are portable and the firehose is public, a rival app or AppView can show a user the same network. That turns the network effect into a property of the protocol rather than of the company, which is the strongest economic case for these designs.

Who pays remains the open question. Advertising, the business of centralised platforms, needs control of the view and the app. Bluesky has raised venture funding and has said it will not build an advertising business of the usual kind; the fediverse runs on donations and volunteers; Farcaster tried storage rent, subscriptions and a token-launch business, and its founders concluded they had not succeeded [15]. Proposition 3 shows the costs fall on the view and moderation layers. A protocol that decentralises everything except what costs money has not settled who pays for the network.

### 5.3 Institutional

Moderation is where the institutional lens matters most. Centralised platforms moderate under law: the EU's Digital Services Act, age-verification laws in the UK, Australia and US states, and court orders. Bluesky's 1,470 legal requests in 2025 and its Mississippi block show that a company running the main hosts and AppView is the party regulators address [11]. On ActivityPub, each server is in principle a separate service subject to its own country's law, which spreads both the burden and the accountability across thousands of mostly volunteer administrators who may not know their obligations. On Nostr there may be no one to address at all, which is either the design's purpose or its weakness depending on what is being said.

Paper 21 found that governance by tokens carries no penalty for voters. The social protocols mostly avoid token governance, with Farcaster's experiments the exception. Their governance is by the companies and foundations that maintain the reference software, standards bodies (the W3C for ActivityPub; the IETF, where AT Protocol drafts were submitted in 2025), and, for the PLC directory, a new Swiss association [5]. These are Ostrom-style institutions (paper 31) more than code. Farcaster under Network School is the exception that proves the point: the new owner governs its client by a contract users must accept.

### 5.4 Human and ecological

For users, these networks offered something concrete in 2022–2025: a place to go when Twitter changed under new ownership. The fediverse's peak of 2.6 million monthly users in November 2022 and Bluesky's growth to over 40 million registered accounts were driven by people leaving a platform whose owner they no longer trusted. That is exit at the scale of whole communities, and it worked because the destinations existed. Communities that are poorly served by central moderation, such as the Black users Blacksky was built for, have used the AT Protocol's layered moderation to set their own norms on shared infrastructure [18].

The cost is complexity. Choosing a server, a relay or a labeler is a decision most users would rather not make, and the defaults decide for them. The ecological footprint of these networks is small: they use ordinary servers, and Farcaster's identities sit on a proof-of-stake rollup.

## 6. Synthesis

The four protocols split a social network into layers and decentralise the cheap ones. Identity, hosting and distribution can be run by anyone, and in each protocol some people do. The expensive layers, the shared view of the network and moderation at scale, are run by one organisation wherever the network is large, because someone has to pay for them and only an organisation with revenue or funding can.

What the protocols change is not who runs the network today but what happens when the operator fails or turns against its users. On the AT Protocol, a user can take their identity and posts elsewhere without losing followers, and a rival can rebuild the view from the public firehose. On Nostr, no one can take a user's identity away. On ActivityPub, thousands of operators mean that no one failure takes down the network, though each failure can take down its own users. Farcaster shows the limit: its identities survived the sale of the company, but the place where its users met did not stay put.

Moderation without an owner follows an arithmetic. In federation, a harmful server reaches everyone whose server has not blocked it, so moderation of other servers is only as strong as its adoption, and the efficient answer is shared lists maintained by a few. In layered designs, users choose their moderators, and the default moderator governs everyone who does not choose. Either way, moderation concentrates in whoever does it for most people. The difference from a platform is that users who disagree can, in principle, choose otherwise and keep their network.

These networks do not have no owner. They have owners whose power is bounded by users' ability to leave with their identity and audience. That is a real change, and its strength is measured not by how many users have left but by how cheaply they could.

## 7. The strongest case against

**"Concentration is temporary; decentralisation takes time."** It may be. Email, the oldest federated network, concentrated over decades into a few large providers while remaining interoperable, which suggests concentration in operation and openness in protocol can be stable together. The paper's claim is about the present and about cost: the expensive layers concentrate because they are expensive.

**"Proposition 1 ignores that most harmful content is caught by its own server."** Most servers do moderate their own users, and Proposition 1 concerns only servers that host harmful content deliberately or negligently. Those are the cases federation must handle, and they are the ones blocklists exist for.

**"Bluesky's concentration does not matter because exit is credible."** Exit is credible technically, and the AT Protocol's adversarial-migration path is the strongest guarantee any large network offers. Whether it is credible economically depends on there being somewhere to go: a host, an AppView and an app that serve users as well. Blacksky and Eurosky are early steps.

**"Nostr solves everything by making the user sovereign."** It removes every operator's power over identity. It also removes every recovery path and every shared view, and it remains small. Sovereignty without a network is a key and an empty room.

## 8. What would change the conclusion

- An independent AppView serving a large share of AT Protocol users, or independent hosts holding more than a few per cent of accounts, would weaken Finding 1.
- Published moderation costs far below the assumed range, or moderation done at scale by many independent labelers that most users subscribe to, would weaken Proposition 3.
- A large-scale migration of users between hosts or apps on any of these protocols, keeping their audiences, would show exit in use rather than in principle.
- Key rotation and recovery added to Nostr's base protocol and widely adopted would change its row of Table 3.

## 9. What is declined

The paper does not crawl these networks: the environment it was written in cannot reach their data services, so hosting and usage figures come from published censuses, reports and third-party trackers, whose definitions differ. It does not compare content, culture or the experience of using each network. It does not cover Lens and other blockchain-based social protocols beyond Farcaster, private messaging protocols such as Matrix, or Threads beyond its federation. It does not assess the legal duties of fediverse administrators country by country.

## Related papers in this series

Paper 4 (*One Person, One Key?*) treats identity and Sybil resistance. Paper 21 (*Ruling a Protocol*) treats governance. Paper 31 (*What Trust Is*) inventories whom users trust and how each is held to account. Paper 34 (*Credentials You Carry*) treats portable identity credentials. Paper 36 (*Paying Creators by the Minute*) takes up how creators might be paid without advertising.

## Appendix A. Computation

`code/33-social-protocols/social.py`, output in `output.txt`:

1. Independent-host share = 98,337 / {41.41m, 47m registered; 12m, 27m MAU}; top-ten share of independent accounts.
2. Proposition 1: Zipf sizes over 10,000 servers with exponent solved so the largest is 10 per cent; reach = Σ w_i(1 − b_i) with the top k ∈ {0, 1, 10, 100} blocking and each other server blocking with probability q ∈ {0, 0.25, 0.5, 0.9}; median of 200 draws.
3. Proposition 2: portability inventory (Table 3).
4. Proposition 3: relay cost $34/month against reports × handling cost for $0.10, $0.50 and $2.00 per report; Farcaster revenue sum.

## Claim status summary

| Claim | Status |
|---|---|
| Dorsey's 2019 announcement of an open, decentralised standard | reported [1] |
| Bluesky 41.41m accounts end 2025; 9.97m reports; 2.45m removals; 16.49m labels; 1,470 legal requests; Mississippi block | reported [11] |
| 98,337 ever-posting accounts on 4,283 independent PDSes (excl. bridge); top 10 hold 70% | reported [13]; computed |
| Independent share 0.24% (lower bound) to 0.8% (not like-for-like) | computed |
| Single AppView (2024; Blacksky full-network AppView by 2026 [24]); 62 labelers announced, 36 active; feed hosting 95.8% in three services (2024) | reported [17] |
| PLC directory moved to the PLC Organization, a Swiss association (announced Sep 2025; in place by Sep 2026) | reported [5] |
| Mastodon ~10.5m registered, MAU under 1m, peak 2.6m; mastodon.social >1m | reported [14] |
| Farcaster sold to Neynar 21 Jan 2026 and to Network School 15 Oct 2026; ~$180m return announced; under 250k MAU | reported [9][15][23] |
| Dorsey $10m to "and Other Stuff" (Jul 2025) | reported [7] |
| Reach = share of accounts on servers not blocking; ~70% with top-10 blocks | identity; illustrated (Prop. 1) |
| Exit inventory by protocol | from documentation (Prop. 2) [4][6][8][20] |
| Relay ~$34/month; moderation 2,400–49,000× at assumed costs | reported [21]; illustrative (Prop. 3) |

## References

[1] Dorsey, J. (2019). Twitter is funding a small independent team… 11 December 2019. https://x.com/jack/status/1204766078468911106

[2] *Gluing the Gates* (2026). First anthology (Derivation of Value). `dov-papers/gluing-the-gates.md`.

[3] W3C (2018). ActivityPub. W3C Recommendation, 23 January 2018. https://www.w3.org/TR/activitypub/

[4] Kleppmann, M., Frazee, P., Gold, J., Graber, J., Holmgren, D., Ivy, D., Johnson, J., Newbold, B. and Volpert, J. (2024). Bluesky and the AT Protocol: usable decentralized social media. arXiv:2402.03239. https://arxiv.org/abs/2402.03239 (ACM CoNEXT 2024 DIN workshop, doi:10.1145/3694809.3700740)

[5] ContentBuffer (2026). Bluesky's PLC directory now has its own Swiss org. 28 September 2026. https://contentbuffer.com/news/blueskys-plc-directory-now-its-own-swiss-org-db5a99a3

[6] Nostr protocol. NIP-01: Basic protocol flow description. https://github.com/nostr-protocol/nips/blob/master/01.md

[7] Engadget (2025). Jack Dorsey backs an open-source development collective with $10 million. 17 July 2025. https://www.engadget.com/social-media/jack-dorsey-backs-an-open-source-development-collective-with-10-million-140052825.html

[8] Farcaster protocol specification. https://github.com/farcasterxyz/protocol

[9] Cherry (2026). Is Farcaster dead? What happened, with dates. https://cherry.fun/learn/blog/what-happened-to-farcaster/

[10] The Block (2024). Farcaster developer Merkle Manufactory raises $150 million. https://www.theblock.co/post/293498/farcaster-merkle-manufactory-150-million-funding

[11] Bluesky (2026). Bluesky 2025 transparency report. 29 January 2026. https://bsky.social/about/blog/01-29-2026-transparency-report-2025

[12] Skyscraper (2026). Bluesky MAU August 2026. 3 August 2026. https://getskyscraper.com/blog/bluesky-mau-monthly-active-users-august-2026

[13] Kuba Suder (mackuba). Bluesky handle directory: PDS list (retrieved 9 December 2026). https://blue.mackuba.eu/directory/pdses

[14] Poster.ly (2026). Mastodon guide: fediverse and stats; and VoxBooster (2026), Bluesky and the fediverse statistics. https://www.poster.ly/guides/mastodon-guide ; https://voxbooster.com/blog/bluesky-fediverse-statistics-2026/

[15] KuCoin News (2026). Farcaster changes hands again, highlighting centralization challenges in decentralized social. https://www.kucoin.com/news/flash/farcaster-changes-hands-again-highlighting-centralization-challenges-in-decentralized-social

[16] Glukhov, R. (2025). Nostr: decentralized social networking, user statistics and alternatives. 21 October 2025. https://glukhov.org/post/2025/10/nostr-overview-and-statistics

[17] Balduf, L., Sokoto, S., Ascigil, O., Tyson, G., Scheuermann, B., Korczyński, M., Castro, I. and Król, M. (2024). Looking AT the blue skies of Bluesky. *Proceedings of the ACM Internet Measurement Conference 2024*. https://arxiv.org/abs/2408.12449

[18] Wikipedia. Blacksky. https://en.wikipedia.org/wiki/Blacksky

[19] Nightflight (2026). Rethinking Bluesky's "decentralization": an assessment as of January 2026. https://plurality.leaflet.pub/3mfergx7i7c2b

[20] Fedi.Tips. Transferring your Mastodon account to another server. https://fedi.tips/transferring-your-mastodon-account-to-another-server/

[21] Newbold, B. (2025). A full-network relay for $34 a month. 27 August 2025. https://whtwnd.com/bnewbold.net/3lo7a2a4qxg2l

[22] Bluesky (2026). Toni Schneider named CEO. 10 July 2026. https://bsky.social/about/blog/07-10-2026-toni-schneider-ceo ; TechCrunch (2026), Bluesky CEO Jay Graber steps down, 9 March 2026, https://techcrunch.com/2026/03/09/bluesky-ceo-jay-graber-steps-down/

[23] The Block (2026). Network School acquires Farcaster from Neynar. 15 October 2026. https://www.theblock.co/news/ecosystems/2026-10-15-network-school-acquires-farcaster-from-neynar-418720

[24] LavX News (2026). Blacksky's AT Protocol fork: scaling social infrastructure with Rust and PostgreSQL. https://news.lavx.hu/article/blacksky-s-at-protocol-fork-scaling-social-infrastructure-with-rust-and-postgresql

[25] Meta (2025). It's now easier to see more fediverse content on Threads. June 2025. https://about.fb.com/news/2025/06/its-now-easier-see-more-fediverse-content-threads/

[26] Hachyderm (2025). Defederation from Threads. 9 January 2025. https://community.hachyderm.io/blog/2025/01/09/defederation-from-threads/

[27] AT Protocol. Account migration and account recovery guides. https://atproto.com/guides/account-migration ; https://atproto.com/guides/account-recovery

[28] Nostr NIPs, pull request 829 (NIP-41, key migration; unmerged). https://github.com/nostr-protocol/nips/pull/829

---

*Social Networks Without Owners, v0.2, 9 December 2026. Changes from v0.1 after a fresh-reviewer cold read: Farcaster's second sale, to Network School (15 Oct 2026), and its social contract added; Farcaster's DAU peak dated 2025 and the unsourced 90 per cent client share softened; Blacksky's full-network AppView (2026) added; PLC directory wording corrected (announced Sep 2025; PLC Organization); Threads figure replaced with a sourced one; Table 3 portability claims qualified (rotation key must be pre-registered with a data backup; followers persist rather than move; DMs stay; Mastodon, not all ActivityPub; NIP-41 unmerged); independent-hosting share labelled lower bound; PDS count 4,283 excluding the bridge; Bluesky leadership change noted.*
