---
title: "Machines That Pay"
subtitle: "AI agents with wallets, machine-to-machine payments and agent identity: what an agent can safely be allowed to spend, who bears the loss when it errs, and how much agentic commerce there really is"
series: "Second Anthology, Part V: Governance, Institutions and People"
paper: 28
version: "v0.2"
date: 2026-12-09
status: "draft"
license: "CC BY 4.0"
---

# Machines That Pay

*Second Anthology, Paper 28 · v0.2 · 9 December 2026*

## Abstract

Software agents built on large language models can now hold money and spend it. Payment networks, cloud firms and blockchains have built rails for them: the x402 protocol, which revives the web's long-unused "402 Payment Required" status code for stablecoin payments; card networks' agent programmes; Google's Agent Payments Protocol; and on-chain agent registries. This paper asks what an autonomous agent can safely be allowed to spend, who bears the loss when it errs, and how much agentic commerce exists. It builds a threat model for an agent holding funds and reaches four results. First, model-level defences cannot make an agent that reads untrusted text safe to hold funds. If each adversarial input succeeds with probability ε, an agent seeing one such input a day is compromised within a year with probability 1 − (1 − ε)^365. Keeping that below 1 per cent needs ε below about 3 in 100,000 per novel attack, well below the rates that benchmarks report for most models and defences, which range from near zero for designs that restrict information flow to tens of per cent for input filters under adaptive attack. Most documented agent wallet losses of 2024–2026 involved model output or operator access treated as authorisation; one was an agent's own error. Second, the loss from a compromised agent is bounded only by limits enforced outside the agent. With a rolling daily cap D enforced by the wallet and detection within τ days, outflows are at most D·τ. The cap that minimises blocked legitimate spending plus expected loss is the (1 − p·τ/v) quantile of legitimate daily spend, where p is the daily compromise probability and v the value of a blocked dollar: a newsvendor rule. A balance above D·τ adds no use, and adds loss whenever the cap fails or detection is slow. Third, machines remove the "mental transaction cost" that Szabo and Odlyzko argued killed micropayments, and stablecoins on fast chains lower the fee floor from about $4 on cards to about a cent. But demand has not followed. By December 2026 x402 had settled about 213 million payments worth about $44 million, a mean of 21 cents. An analytics firm's screen removed about half the value as self-payments or concentrated flows and classed only 0.6–7.5 per cent of the rest as plausibly agentic, a 2026 run rate of $5,000–11,000 a month. Fourth, the law already lets electronic agents form contracts, but who bears an agent's mistakes is unsettled. Card rules give consumers chargebacks that stablecoin rails lack, in late 2026 banks began writing agent losses onto their customers, and the UK's financial regulator published the first supervisory statement on agentic payments. Machines can pay. The binding constraint is not the rail but authority: what the agent may do, who checks it, and who pays when the check fails.

## Plain-language summary

AI assistants are starting to buy things and pay for services on their own. New systems let them pay websites in fractions of a cent with digital dollars, or use a card that a bank has authorised for an AI shopper. This paper asks how much money such an assistant can safely be trusted with. The answer is: not much, unless the limits sit outside the assistant. AI models can be tricked by text hidden in web pages, messages or files, and even a small chance of being tricked on each attempt adds up when the assistant reads many things every day. In 2025 and 2026 several AI agents holding crypto were tricked, or made mistakes, and sent away tens or hundreds of thousands of dollars, usually because the wallet obeyed whatever the AI said. The safe design is a wallet that enforces a daily spending limit itself, so that a tricked assistant can lose at most that limit. The paper also checks the hype. The best-known protocol for machine payments has processed hundreds of millions of tiny payments, but most were tests or people paying themselves, and real AI spending through it is only a few thousand dollars a month. Finally, it notes that the law on who pays for an AI's mistake is unsettled. Card payments can be disputed; crypto payments generally cannot.

---

## 1. The question

A payment is an instruction to move value, given by someone with authority to give it. For most of history the "someone" has been a person, or an organisation acting through people. Automated payments are old, but standing orders and direct debits follow rules fixed in advance by a person. What is new in 2025–2026 is software that decides what to buy, from whom and for how much, on the basis of goals stated in ordinary language and information it gathers as it goes. Such software is called an *agent*. When an agent pays, the question is no longer only whether the payment is valid. It is whether the decision behind it was one the principal authorised, and whether anyone can tell.

The industry has moved fast. Coinbase released x402 in May 2025, a protocol that uses the HTTP status code 402 "Payment Required", reserved since the 1990s and almost never used, to let a server ask for a stablecoin payment and a client pay in the same exchange [1][2]. Cloudflare and Coinbase announced an x402 Foundation in September 2025 [23]; it moved to the Linux Foundation and launched operationally on 14 July 2026 with forty member organisations, including Visa, Mastercard, Stripe, Google, Amazon Web Services, Cloudflare and Coinbase [24]. Card networks built agent programmes: Visa's Trusted Agent Protocol in October 2025 [3], Mastercard's Verifiable Intent in March 2026, co-developed with Google [4]. Google published the Agent Payments Protocol (AP2) in September 2025, and in May 2026 it and Mastercard's specification were contributed to the FIDO Alliance [5]. OpenAI and Stripe launched in-chat purchasing with an Agentic Commerce Protocol on 29 September 2025 [6]; in March 2026 OpenAI scaled back its own checkout, leaving merchants to complete purchases on their own systems [25], and in January Google launched a Universal Commerce Protocol for checkout in its AI products [26]. On Ethereum, ERC-8004, a standard for agent identity, reputation and validation registries, went live on Ethereum mainnet on 29 January 2026, though its specification remains a draft [7].

The paper asks three questions. What can an autonomous agent safely be allowed to spend? Who bears the loss when it errs or is subverted? And how much agentic commerce is there? It is an investigation: it builds a threat model for an agent holding funds, derives what bounds the loss, computes the fee floors for small payments, and reads the published volume data against analytics firms' screens.

The first anthology's *Key and Census* argued that every verifiable mechanism, pushed to its limit, "proves possession of a single integer and nothing else" [22]: stripped of every property that can be forged, a participant is a signature. An agent's wallet is that limit in practice. The wallet sees a valid signature. It cannot see whether the signature expresses its owner's intent, an agent's sound judgement, or an attacker's sentence hidden in a web page that the agent read. Everything this paper recommends is a way of putting something other than the key between the decision and the money.

## 2. Background

### 2.1 What an agent is

An agent here is a program that uses a language model to choose actions, calls tools (web search, code execution, payment APIs) to carry them out, and loops: it observes the results and chooses again. It acts for a *principal*, the person or firm whose goals it pursues and whose money it spends. Agents differ from earlier automation in two ways. Their decisions are not fixed in advance; they depend on what the agent reads. And what they read includes text written by anyone: web pages, emails, documents, other agents' messages, on-chain data.

### 2.2 Prompt injection

The second difference creates the central security problem. A language model does not reliably separate the instructions of its principal from instructions embedded in data it processes. Text crafted to make a model take an action its principal did not intend is called a *prompt injection*. "Indirect" injection arrives through content the agent reads in the course of its task. Injection is not a bug in one product but a property of current models: they follow instructions, and they cannot always tell whose instructions they are reading. Benchmarks measure the *attack success rate* (ASR): the share of injection attempts that make an agent take the attacker's action.

### 2.3 How payment authority works today

Payment systems answer "who authorised this?" in different ways. Card networks authenticate the cardholder or the device and then allocate losses by rule. In the US, Regulation E limits a consumer's liability for unauthorised electronic fund transfers, including debit cards; Regulation Z does the same for credit cards; and card-network chargebacks let a buyer dispute a purchase [8]. Bank transfers rely on the account holder's credentials. Blockchains rely on a signature from a private key and nothing else: a valid signature is a final payment, and there is no network-level dispute.

Agents strain each model. A debit card number given to an agent is, arguably, an access device the consumer furnished, and Regulation E generally treats transfers by a person to whom the consumer gave an access device as authorised even when that person exceeds the authority granted [8]. A key given to an agent is complete authority on a chain.

### 2.4 Micropayments, again

The web was designed with a payment status code and never used it. Nick Szabo argued in 1999 that micropayments fail because of *mental transaction costs*: deciding whether a tiny purchase is worth it costs a person more attention than the purchase is worth [9]. Andrew Odlyzko documented consumers' strong preference for flat-rate pricing over metering [10]. Paper 36 of this series examines micropayments in detail. Here the point is narrower: an agent has no mental transaction cost. If machines are the buyers, the main argument against micropayments falls away, and what remains is the fee floor and the question of authority.

## 3. State of the art

### 3.1 The rails

**x402.** A client requests a resource; the server answers 402 with a price and a payment address; the client signs a stablecoin transfer, usually USDC, and retries with the payment attached; a "facilitator" verifies and settles it on chain. On fast chains the cost is fractions of a cent: about $0.00025 a transaction on Solana, with settlement in about two seconds [2]. The protocol charges no fee, but Coinbase's hosted facilitator has charged $0.001 a settlement beyond 1,000 free a month since January 2026 [27].

**Card-network agent programmes.** Visa's Trusted Agent Protocol, built with Cloudflare on the HTTP Message Signatures standard, lets an approved agent sign its requests so that merchants can tell it from malicious bots, and carries signals about the agent's intent and the consumer's relationship with the merchant [3][20]. Mastercard's Verifiable Intent creates "a tamper-resistant record of what a user authorized when an AI agent acts on their behalf," linking identity, intent and action, with selective disclosure, and is open-sourced [4].

**AP2 and mandates.** Google's AP2 expresses a principal's authorisation as signed *mandates*. A checkout mandate records what the user wants to buy and on what conditions; a payment mandate records how the user wants to pay. Both start *open*, holding goals and a budget, and become *closed* when a specific checkout is finalised, recording authorisation of a specific amount [5]. The aim is a durable, verifiable record of consent given in advance and exercised later.

**Agentic Commerce Protocol.** OpenAI and Stripe's protocol standardises how agents read merchant catalogues and complete checkout using tokenised payment credentials, leaving merchants in control of acceptance and fulfilment [6].

**ERC-8004.** Three registries on Ethereum or any layer 2: identity (a portable agent identifier compatible with NFT applications), reputation (signed feedback from clients) and validation (requests for third-party verification of an agent's work, answered on chain) [7].

### 3.2 The incidents

The documented losses from agents holding crypto in 2024–2026 fall into three groups: injection or persuasion, where model output was treated as authority; compromise of the operator's controls; and the agent's own error [11][12].

- **Freysa (November 2024, about $47,000).** An adversarial game: an agent was instructed never to transfer its prize pool. After 481 failed attempts, a player persuaded it that its transfer function handled *incoming* payments and won the pool [11].
- **AIXBT (March 2025, 55.5 ETH, about $106,000).** An attacker reached the agent's operator dashboard and queued prompts that moved funds; a credential compromise rather than injection [11].
- **Bankr and Grok (March 2025, about $330,000).** An earlier loss from the same Grok-linked wallet, reported as social engineering; no primary post-mortem was found [11].
- **Lobstar Wilde (February 2026, about $250,000 at transfer, about $440,000 at later prices).** An agent asked for 4 SOL by a user with a sad story sent about 52 million of its own tokens, about 5 per cent of supply, apparently through a quantity error rather than an attack [11][28].
- **Grok and Bankr (4 May 2026, about $155,000–174,000).** An attacker sent a membership NFT to a Bankr wallet connected to the Grok model on Base, then posted an instruction hidden in Morse code for Grok to decode. Grok echoed it; the wallet's automation treated the model's output as an order and sent about 3 billion DRB tokens to the attacker. Some funds were reportedly returned [12]. On 20 May 2026 Bankr reported fourteen compromised user wallets, about $150,000, which it reimbursed [29].

Princeton researchers showed in 2025 that text planted in an agent framework's shared memory through one channel could later trigger a transaction for a different user on another, on a test network [11].

### 3.3 Measured injection rates

AutoDojo, a 2026 benchmark that optimises injections adaptively against agents doing banking, messaging and travel tasks, gives a picture of the current state [13]. Undefended, GPT-4o-mini fell to static injections 58.6 per cent of the time and Gemini-2.5-Flash about half the time. More robust models did far better on static attacks: 6.9 per cent for GPT-5.4-mini and 0.3 per cent for Claude Haiku 4.5. Defences that filter inputs looked perfect against static attacks and failed against adaptive ones: one filter's success rate went from 0 to 28 per cent, and on tasks where the agent's next action was open-ended rather than specified, filtered agents fell 57–64 per cent of the time. System-level defences that restrict what actions an agent may take, or which data may flow to which tool, held up much better: about 6–8 per cent under adaptive attack on GPT-4o-mini, and 0.5–1.5 per cent on more robust models, with designs that separate trusted planning from untrusted data near zero [13]. AutoDojo's rates are per test case, and its adaptive rates already contain several rounds of optimisation, so they are not independent per-input probabilities; §4.2 uses them only as a range.

### 3.4 The volume

x402 dashboards report large numbers. On 9 December 2026 one tracker counted about 212.9 million settled x402 payments worth about $44.3 million, about 46 per cent on Base, and noted that the figures are on-chain settlements, not audited commerce [14]. Screens tell a different story. In March 2026 CoinDesk reported average total x402 volume of about $28,000 a day over about 131,000 daily transactions, roughly half of it artificial [30]. In July 2026 Visa's head of crypto, citing a Visa–Artemis report, put adjusted volume at about $19 million across 134 million transactions, with about 4,000 wallets accounting for 90 per cent of adjusted spending [15]. TRM Labs, on 9 September 2026, removed self-payments, flows dominated by one or two payers and sellers with fewer than ten buyers, which took out about half the value, leaving $25.6 million of $52.7 million. It then classified 0.6–7.5 per cent of the remainder as plausibly agentic, about $154,000 to $1.92 million in total, with a 2026 run rate of $5,000–11,000 a month. TRM noted that its behavioural classifier could err in both directions [16].

### 3.5 The law

US law already accepts that machines can contract. The Uniform Electronic Transactions Act, adopted by almost every state, provides that "a contract may be formed by the interaction of electronic agents of the parties … even if no individual was aware of or reviewed the electronic agents' actions or the resulting terms and agreements" [17]. What the law has not settled is who bears an agent's errors. A December 2026 analysis noted that it is unclear whether giving an agent a card number counts as furnishing an access device to a "person" under Regulation E, and whether an agent's out-of-mandate purchase should be treated like a family member exceeding a spending limit [8]. In the same month Reuters reported that Wells Fargo and JPMorgan Chase, among others, had added clauses making customers liable for losses from AI agents they authorise to access their accounts, and that California's Business and Consumer Services Agency was looking into whether banks were shifting too much responsibility onto consumers [18][31]. Some firms block agents: in November United Airlines moved to block unauthorised third-party personal agents from booking flights [32]. In the UK, the Financial Conduct Authority published its approach to agentic AI on 24 November 2026, addressing payments instructed by agents and agents holding wallets, the first supervisory statement of its kind we found [33].

### 3.6 The gap

The industry has built rails and identity schemes; security researchers have measured injection; lawyers have mapped the liability questions. What is missing is the link: given measured injection rates, what can an agent safely hold, and what limits make the loss bounded? And given the volume claims, how much of this is real?

## 4. Investigation

### 4.1 Method

The investigation has four parts, in a numpy script (`code/28-machines-that-pay/agents.py`, Appendix A). First, the probability that an agent reading adversarial inputs is compromised over time, at measured per-input success rates (Proposition 1). Second, what bounds the loss of a compromised agent, and the optimal daily cap (Proposition 2). Third, the fee floor for small payments on each rail (Table 3). Fourth, the ratio between headline and screened volume (Table 4). The legal allocation of losses is coded in Table 5 from the sources in §3.5. The proxy in this environment blocks chain data services, so volume figures are from published trackers and screens.

### 4.2 Why model defences are not enough

Let ε be the probability that one novel adversarial attempt succeeds, and k the number of such attempts the agent meets per day. Attempts are treated as independent. Two biases follow. Repeating a failed static attack is highly correlated with its first failure, so counting repeats overstates risk; an attacker who searches for a working injection, as adaptive benchmarks do, packs many attempts into one, so a per-case adaptive rate overstates ε per attempt. The probability of at least one compromise in t days is

  P(t) = 1 − (1 − ε)^(k·t).

**Proposition 1 (compounding).** For an agent that sees k adversarial inputs a day, keeping the annual compromise probability below α requires ε < 1 − (1 − α)^(1/(365·k)). For α = 1 per cent, that is ε < 2.75 × 10⁻⁵ at one adversarial input a day, and ε < 2.75 × 10⁻⁶ at ten.

**Table 1. Probability of at least one successful injection within 30 days.**

| ε per adversarial input | 0.1 a day | 1 a day | 10 a day |
|---|---|---|---|
| 0.1% | 0.3% | 3% | 26% |
| 0.3% (most robust model, undefended, static) | 0.9% | 9% | 59% |
| 3% | 9% | 60% | ~100% |
| 7.7% (system-level defence, weak model, adaptive) | 21% | 91% | ~100% |
| 28% (filter defence, weak model, adaptive) | 63% | ~100% | ~100% |

A rate of 0.3 per cent, the most robust model's undefended static rate, is two orders of magnitude above what Proposition 1 requires for an agent that meets one novel adversarial attempt a day. Only designs that restrict information flow reach rates near zero, which supports the paper's conclusion rather than weakening it: what works is limiting what untrusted text can cause. How many adversarial inputs an agent meets depends on what it reads. An agent that reads public social media, accepts tokens or NFTs sent to its wallet, or browses arbitrary web pages meets many: anyone can address it. An agent that reads only its principal's instructions and a fixed set of trusted APIs meets few. The Grok–Bankr attack used both channels at once: an unsolicited NFT and a public post [12].

The model is crude. Real injections are not independent: an attacker who finds one that works reuses it, which makes things worse, while a defender who patches it makes them better. The robust conclusion is the order of magnitude. A wallet whose authority depends on a model not being fooled, for an agent exposed to the public, will be emptied; the question is when.

### 4.3 What bounds the loss

If the model cannot be trusted to refuse, the loss must be bounded by something it cannot override. Let the agent's wallet hold balance B, enforce a daily outflow cap D, and let a compromise be detected and the agent stopped within τ days. Then the outflow from one compromise is at most

  L ≤ min(B, D·τ),

*provided the cap is enforced outside the agent* and measured over a rolling window (a cap that resets at midnight allows up to 2D across the reset within a day). The bound covers transfers only: token approvals, signed permits or a change to the cap itself must be locked down separately. The cap must be enforced by a smart-contract wallet, a payment processor or an issuer, not by the agent's own instructions. If the agent enforces its own cap, a compromised agent ignores it and the loss can reach B. The incidents in §3.2 were of that kind: nothing outside the agent limited what it could send.

The cap has a cost: it blocks legitimate spending on days when the agent needs more. Let S be legitimate daily spend, p the daily probability of compromise and v the value to the principal of a blocked dollar of legitimate spending (at least one, since blocked spending also costs delay). The principal's expected daily cost is v·E[(S − D)⁺] + p·τ·D. Minimising it, assuming B ≥ D·τ and p·τ/v < 1, gives a rule familiar from inventory theory, the newsvendor solution.

**Proposition 2 (the cap is a quantile).** With an externally enforced cap, the cap that minimises expected blocked spending plus expected loss is the (1 − p·τ/v) quantile of legitimate daily spend. A hot balance above D·τ adds no use; it adds loss only if the cap fails or detection takes longer than τ, which is reason enough to keep it small.

The script illustrates it with an agent making 200 small payments a day (median 5 cents, heavy-tailed), whose legitimate daily spend has a median of about $30 and a 99th percentile of about $50. At a 1 per cent daily compromise probability, detection within a day and v = 1, the optimal cap is the 99th percentile, about $50; at p = 0.1 per cent it rises to the 99.9th percentile, about $64; at p = 5 per cent it falls to the 95th, about $42. Expected loss at the optimum is about 50 cents a day against $30 of useful spending.

**Table 2. Cap and loss for the illustrative agent (p = 1% a day, τ = 1 day).**

| Daily cap | Blocked legitimate spend ($/day) | Loss if compromised | Expected loss ($/day) |
|---|---|---|---|
| $30 (median) | 2.81 | $30 | 0.30 |
| $39 (90th percentile) | 0.52 | $39 | 0.39 |
| $50 (99th percentile, optimal) | 0.08 | $50 | 0.50 |
| $64 (99.9th percentile) | 0.01 | $64 | 0.64 |
| $640 (ten times that) | 0.00 | $640 | 6.40 |

Two design consequences follow. First, a mandate that fixes payee and amount, as AP2's closed mandates do [5], is a cap of a stronger kind: it limits not only how much may leave but where it may go. An attacker who compromises an agent operating under closed mandates can at most cause the principal to sign a bad mandate, which brings a human or a trusted device back into the decision for anything above the cap. Second, separating *proposal* from *authorisation* is the general principle. The model may propose a payment; something that cannot read untrusted text must authorise it. AutoDojo's finding that system-level defences, which restrict actions, outperform input filters under adaptive attack [13] is the same principle measured. Research designs such as CaMeL make it explicit: a privileged model plans from the principal's instructions alone, untrusted data is handled by a quarantined model that cannot call tools, and policies on data flow decide which actions may proceed [21].

### 4.4 Fee floors

The fee floor is the smallest payment whose fee is at most a tenth of its value. For a fee of f + r·x on a payment x, the floor is f / (0.1 − r).

**Table 3. Fee floors (fee ≤ 10% of value).**

| Rail | Fee assumed | Floor |
|---|---|---|
| US card, standard | $0.30 + 2.9% | ~$4.23 |
| US card, illustrative lower fixed fee | $0.10 + 2.9% | ~$1.41 |
| Ethereum mainnet transfer (Nov 2026 median) | ~$0.035 | ~$0.35 |
| Base (layer 2) stablecoin transfer | ~$0.001 | ~$0.01 |
| Base plus Coinbase facilitator fee | ~$0.002 | ~$0.02 |
| Solana stablecoin transfer | ~$0.00025 | ~$0.0025 |

The floor falls by more than two orders of magnitude, from dollars to one or two cents. Even Ethereum's main chain, at late-2026 fees [34], now sits below cards. The mean x402 payment in December 2026, about 21 cents [14], sits well inside the range that cards cannot serve and fast chains can. The economic case for machine micropayments on chain is therefore real on the cost side: with mental transaction costs gone and fees near a cent, per-request pricing of data, computation and content becomes possible where cards make it impossible. Card networks know this; Visa argued in July 2026 that stablecoins will power micro-commerce in the agent economy [19].

### 4.5 How much is real

**Table 4. x402 volume, headline and screened.**

| Measure | Value | Source |
|---|---|---|
| Cumulative settlements to 9 Dec 2026 | ~212.9 million payments, ~$44.3 million | tracker [14] |
| Cumulative to Sept 2026 | ~198.9 million, $52.7 million | TRM Labs [16] |
| After removing self-payments, concentrated flows and thin sellers | $25.6 million | TRM Labs [16] |
| Plausibly agentic, permissive | 7.5% of screened, ~$1.92 million | share: TRM Labs [16]; dollar value computed here |
| Plausibly agentic, strict | 0.6% of screened, ~$154,000 | share: TRM Labs [16]; dollar value computed here |
| 2026 agentic run rate | $5,000–11,000 a month | TRM Labs [16] |
| Average total daily volume, ~half artificial | ~$28,000 a day (Mar 2026) | CoinDesk [30] |

Trackers differ on totals because they count different facilitators and periods; the figures are not additive. The ratio between the headline value and the screened agentic value is between about 27 and 340 times. CoinDesk's March figure of about $28,000 a day, roughly $10 million a year, was total volume including the artificial half. Either way, the rails are ahead of the demand. That is not unusual for payment infrastructure, which is built before it is used, but it means the 2026 volume claims say little about agent adoption.

### 4.6 Who bears the loss

**Table 5. Who bears an agent's loss, by failure and rail (US consumer, December 2026).**

| Failure | Card or bank rail | Stablecoin rail |
|---|---|---|
| Agent buys within its mandate, principal regrets it | Principal (authorised); merchant dispute rules may help | Principal; payment final |
| Agent exceeds its mandate | Unsettled: arguably authorised under Regulation E's access-device rule; new bank terms put it on the customer [8][18] | Principal, unless the wallet enforced the mandate |
| Agent compromised by a third party's injection | Unsettled; possibly "unauthorised" if the injector is treated as the initiator [8] | Principal; recovery only by tracing the attacker |
| Merchant fraud or non-delivery | Chargeback available | None at network level |
| Agent's key or credentials stolen | Unauthorised transfer rules apply | Principal; payment final |

The rails differ most where agents fail most: exceeded mandates and third-party injection. Card rails have dispute machinery whose application to agents is unsettled; stablecoin rails have none. On a stablecoin rail the principal bears every failure the wallet does not prevent, which is a further reason why the limits in Proposition 2 must be enforced by the wallet. Mandate records such as AP2's and Verifiable Intent's are designed to make the card-rail questions answerable after the fact: they record what was authorised, so a dispute can test whether the agent stayed within it [4][5].

### 4.7 Findings

1. An agent exposed to one novel adversarial attempt a day needs a success rate below about 3 × 10⁻⁵ per attempt to keep its annual compromise probability under 1 per cent; benchmark rates are far higher for most models and defences, and approach zero only for designs that restrict what untrusted data can cause (Proposition 1; derived, with reported rates [13]).
2. In the documented agent wallet losses of 2024–2026, nothing outside the agent limited what it could send; most involved model output or operator access treated as authority, and one was the agent's own error (reported [11][12][28][29]).
3. Outflow from a compromised agent is bounded by min(B, D·τ) only if a rolling cap is enforced outside the agent; the optimal cap is the (1 − p·τ/v) quantile of legitimate daily spend (Proposition 2; derived).
4. The fee floor falls from about $4 on cards to one or two cents on fast chains, and machines remove mental transaction cost (Table 3; computed).
5. Headline x402 value exceeds screened agentic value by 27 to 340 times; agentic spending ran at $5,000–11,000 a month in 2026 (Table 4; reported [16]).
6. Electronic agents can form contracts under US law, but liability for their errors is unsettled, card rails offer disputes that stablecoin rails lack, and banks began assigning agent losses to customers in 2026, and the UK regulator issued the first guidance (Table 5; reported [8][17][18][33]).

### 4.8 Sensitivity

Proposition 1 assumes independent attempts at a constant rate. Attackers adapt, which raises effective ε over time against a static defence; defenders patch, which lowers it. Neither changes the order of magnitude: closing a gap of a hundredfold between measured and required rates needs either far fewer adversarial inputs, by restricting what the agent reads, or authority that does not depend on the model.

Proposition 2's illustrative numbers depend on the assumed spending distribution and compromise rate; the rule does not. If the compromise rate is uncertain, the cap should be set for its upper range, since the expected-loss term is linear in p. If detection takes longer, τ rises and the optimal cap falls.

Table 4 depends on TRM's classifier, which its authors concede can misclassify in both directions [16]. TRM notes its method may understate agents. Even the permissive figure leaves the headline more than 25 times the agentic value.

## 5. The four lenses

### 5.1 Technical

The technical lens says the architecture matters more than the model. An agent that holds a key and acts on model output is a hot wallet with a persuadable signer. The safer pattern is already known from other fields: least privilege, separation of duties, rate limits and audit logs. On chain it means smart-contract wallets with session keys that expire, per-day and per-payee limits, allowlists of counterparties, and human or hardware approval above a threshold. Off chain it means tokenised card credentials scoped to a merchant and amount, which is what the card networks' agent programmes provide [3][4]. Paper 20 found that containment by outflow caps bounds contract losses at c·τ; Proposition 2 is the same bound applied to an agent.

Identity schemes help less than they appear to. A signature proves which agent sent a request [3][7], not that the agent's decision was sound. ERC-8004's reputation registry records feedback, which can be gamed by the Sybil strategies paper 4 examined. Identity is necessary for accountability after the fact. It is not a defence against an agent that has been talked into a bad payment.

### 5.2 Economic

The economic lens explains why the rails came before the demand. Per-request payments are worth most where the buyer makes many small decisions: data feeds, API calls, compute, content. Those markets are today served by subscriptions and prepaid credits, which bundle many small purchases into one human decision. Agents remove the human decision cost but not the seller's reasons for bundling: predictable revenue, simple accounting, and pricing power. Odlyzko's observation that buyers pay a premium for flat rates [10] may weaken when the buyer is a machine indifferent to metering, but sellers' preferences remain.

The incentive to inflate volume is clear. A protocol whose valuation depends on adoption benefits from transaction counts, and on a cheap chain, counts cost almost nothing to manufacture. Paper 29 found the same gap between headline and real use in other crypto data. The screening methods in Table 4 should be the norm for any claim of agentic adoption.

### 5.3 Institutional

The institutional lens finds incumbents converging on a shared answer. Visa, Mastercard, Google, Stripe, Amazon Web Services, Cloudflare and Coinbase all sit in the x402 Foundation [2]; Google and Mastercard co-developed Verifiable Intent and contributed it, with AP2, to the FIDO Alliance [4][5]. The common thread is the signed mandate: a cryptographic record of what the principal authorised, which lets the existing dispute machinery work. That is an institutional response to an institutional problem. Payments have always depended on rules for allocating loss, and agents need those rules more than they need a new rail.

The liability allocation is being set now, partly by contract. Bank terms that put agent losses on customers [18] will shape adoption: if principals bear all losses, they will either give agents little authority or demand wallets that enforce limits. Regulators' first responses suggest they will resist a wholesale shift [31][33]. Paper 22 found that law reaches crypto through service, profit and control; for agents, the open question is who has control when an agent acts.

### 5.4 Human and ecological

For people, the risk is delegation without understanding. A consumer who tells an assistant to "book the cheapest flight" has not stated the many limits a human travel agent would infer. Mandates make the limits explicit but only if people read them. The losses in §3.2 fell on agent operators and token holders who chose to let a model control funds; the next losses may fall on consumers whose assistants were given card credentials by default. Disclosure of what an agent may spend, where, and who pays if it errs is the minimum. The ecological lens finds little that is specific: payment rails' energy use is small (paper 25), and the dominant footprint is the models themselves, which are outside this series' scope.

## 6. Synthesis

The paper's results support one conclusion. The binding constraint on machines that pay is authority, not the rail. The rails work: stablecoins on fast chains settle sub-cent payments in seconds, and card networks have scoped credentials for agents. What does not work, with current models, is letting an agent's own judgement be the final word on spending when it reads text anyone can write. Proposition 1 shows that per-input robustness would have to improve by about a hundredfold for that to be safe at modest exposure. Until then, the only safe agent wallet is one whose limits the agent cannot override. Proposition 2 gives the rule for setting them: cap daily outflow at a high quantile of legitimate spend, set by the compromise rate and the cost of blocking, and hold no more than the cap requires.

The corollary is that agentic commerce, if it grows, will grow on mandates. A mandate is a principal's authority, made verifiable and bounded in advance, which is what both a wallet and a dispute process need. It moves the decision that matters back to the principal or a trusted device, and leaves the agent to search, compare and propose. That is less autonomous than the vision of agents with wallets, and it is what the institutions building the rails are converging on.

*Key and Census*'s point, that a mechanism stripped of forgeable properties sees only a key, describes why. The wallet cannot see intent. A mandate is a way of writing the intent down, signed, before the agent acts.

## 7. The strongest case against

**"Models will soon be robust to injection."** They may become much more robust: the spread between models in §3.3 is large. But Proposition 1 requires a hundredfold improvement over the best static rates and more against adaptive attackers, and the history of software security suggests attack and defence co-evolve. Even with robust models, enforcing limits outside the agent costs little and bounds the tail.

**"Caps defeat the point of autonomous agents."** A cap set at the 99th percentile of legitimate spend blocks almost nothing (Table 2). Caps limit the damage of rare compromise, not ordinary operation.

**"The volume screens are too harsh."** TRM's permissive estimate is ten times its strict one and still small [16]. Even total volume, artificial half included, ran at about $10 million a year in March [30]. Real use may be larger off chain, through card-network agent programmes whose volumes are not public; Visa said in November 2026 that more than 175 issuers in 45 markets had joined its agentic programme, with first live pilots [35].

**"Stablecoin finality is a feature, not a bug."** For merchants it is: no chargebacks. For principals whose agents err, it shifts every loss to them, which makes enforced limits essential. The trade-off is the same one paper 6 examined for stablecoins generally.

## 8. What would change the conclusion

- Published per-input injection rates below about 10⁻⁵ under adaptive attack, for agents exposed to public input, would weaken Proposition 1's conclusion.
- A documented large loss from an agent whose wallet enforced external limits would show that the bound in Proposition 2 can be broken, for example by attacks on the limit-setting process.
- Public volume data from card-network agent programmes would test whether agentic commerce is larger off chain.
- Regulatory guidance or a court decision allocating agent losses would settle Table 5's open cells.
- Sustained growth in screened agentic x402 volume, by an order of magnitude, would change Finding 5.

## 9. What is declined

The paper does not evaluate any agent product, model or wallet for purchase or use. It does not reproduce injection attacks or run agents; it relies on published benchmarks. It does not measure chain data directly, because the proxy blocks data services, and relies on trackers and analytics firms' screens. It does not cover agents in trading and market-making, where losses come from market risk rather than authority, or the broader AI-safety questions of agents' goals, which are outside the series' scope. Micropayments as a general economic question are left to paper 36.

## Related papers in this series

Paper 4 (*One Person, One Key?*) treats identity and Sybil resistance, relevant to agent registries. Paper 6 (*Stablecoins After the Rules*) treats the settlement asset. Paper 20 (*When Code Is the Contract*) derives the containment bound c·τ that Proposition 2 applies to agents. Paper 22 (*Code, Law and Jurisdiction*) treats how law assigns responsibility. Paper 29 (*Who Crypto Serves*) found similar gaps between headline and real use. Paper 36 (*Paying Creators by the Minute*) treats micropayments in general.

## Appendix A. Computation

`code/28-machines-that-pay/agents.py`, output in `output.txt`:

1. Proposition 1: P(t) = 1 − (1 − ε)^(k·t) for ε ∈ {0.1, 0.3, 3, 7.7, 28}% and k ∈ {0.1, 1, 10} adversarial inputs a day, t = 30 days; required ε for 1 per cent a year.
2. Proposition 2: 5,000 simulated days of 200 lognormal payments (median $0.05, σ = 1.5); blocked spend E[(S − D)⁺] and loss D·τ at caps from the median to ten times the 99.9th percentile; newsvendor optimum for p ∈ {0.1, 1, 5}% and v ∈ {1, 3}.
3. Table 3: floor f / (0.1 − r) for each rail; mean x402 payment from tracker totals.
4. Table 4: ratios of headline to screened agentic volume.

## Claim status summary

| Claim | Status |
|---|---|
| x402 released May 2025; foundation announced Sept 2025, operational under the Linux Foundation 14 Jul 2026, 40 members | reported [1][23][24] |
| ~212.9m x402 settlements, ~$44.3m, to 9 Dec 2026 | reported [14] |
| TRM: ~half of value removed by screens; 0.6–7.5% of the rest agentic; $5–11k/month in 2026 | reported [16] |
| Injection rates: ~0 (information-flow designs) to 28% (filter, weak model, adaptive); per case, not per input | reported [13] |
| Annual compromise < 1% at one adversarial input/day needs ε < 2.75 × 10⁻⁵ | derived (Prop. 1) |
| Agent wallet losses 2024–2026: none limited by controls outside the agent; one was agent error | reported [11][12][28][29]; interpretation |
| Outflow ≤ min(B, D·τ) with an external rolling cap; optimal cap is the (1 − pτ/v) quantile | derived (Prop. 2) |
| Fee floor ~$4.23 (card) vs ~$0.01–0.02 (Base) vs ~$0.0025 (Solana) | computed (Table 3) |
| UETA permits contracts formed by electronic agents | reported [17] |
| Banks added agent-loss clauses; California agency looking into them (Dec 2026); FCA statement 24 Nov 2026 | reported [18][31][33] |
| Binding constraint is authority, not the rail | judgement |

## References

[1] Coinbase (2025). Introducing x402: a new standard for internet-native payments. May 2025. https://www.coinbase.com/developer-platform/discover/launches/x402

[2] Forkast (2026). The x402 Foundation activated a 27-year-old internet code. 200 million transactions later, the real volume is still tiny. 4 August 2026. https://forkast.news/the-x402-foundation-activated-a-27-year-old-internet-code-200-million-transactions-later-the-real-volume-is-still-tiny/

[3] Visa (2025). Visa introduces Trusted Agent Protocol: an ecosystem-led framework for AI commerce. 14 October 2025. https://corporate.visa.com/en/sites/visa-perspectives/press-releases/visa-unveils-trusted-agent-protocol-for-ai-commerce.html

[4] Mastercard (2026). Verifiable Intent. 5 March 2026. https://www.mastercard.com/gb/en/news-and-trends/stories/2026/verifiable-intent.html

[5] Kaushik, N., FIDO Alliance (2026). Building the trust layer for agentic payments with AP2 and Verifiable Intent. 26 May 2026. https://fidoalliance.org/building-the-trust-layer-for-agentic-payments-with-ap2-and-verifiable-intent/

[6] Stripe (2025). Stripe powers Instant Checkout in ChatGPT and releases Agentic Commerce Protocol co-developed with OpenAI. September 2025. https://stripe.com/newsroom/news/stripe-openai-instant-checkout

[7] De Rossi, M., Crapis, D., Ellis, J. and Reppel, E. (2025). ERC-8004: Trustless Agents (draft, created 13 August 2025). https://eips.ethereum.org/EIPS/eip-8004 ; The Block, "Ethereum to launch standard for AI agent economy on mainnet this week," 28 January 2026, https://www.theblock.co/news/ecosystems/2026-01-28-ethereum-ai-agentic-economy-mainnet-387345

[8] Berge, E., Bigart, A. E. and Grant, J. A. (2026). When AI made the purchase, what did the consumer authorize, and who bears the risk? Venable LLP, 3 December 2026. https://www.venable.com/insights/publications/2026/12/when-ai-made-the-purchase-what-did-the-consumer

[9] Szabo, N. (1999). Micropayments and mental transaction costs. 2nd Berlin Internet Economics Workshop.

[10] Odlyzko, A. (2003). The case against micropayments. *Financial Cryptography 2003*, LNCS 2742, pp. 77–83, Springer.

[11] DEV Community (2026). Six crypto AI agent heists: what static prompt analysis catches, what it doesn't. https://dev.to/ppcvote/six-crypto-ai-agent-heists-what-static-prompt-analysis-catches-what-it-doesnt-45fg

[12] Patairya, D. K. (2026). How a free NFT reportedly tricked Grok into losing $174,000. Cointelegraph Magazine, 13 May 2026. https://cointelegraph.com/magazine/grok-bankr-wallet-free-nft-prompt-injection ; OECD AI incident 2026-05-04, https://oecd.ai/en/incidents/2026-05-04-4a73

[13] Ma, Li, Xiao, Yu, Zhang and Vorobeychik (2026). AutoDojo: adaptive attacks expose superficial defenses and user-underspecification limits in LLM agents. arXiv:2606.15057. https://arxiv.org/pdf/2606.15057

[14] agenteconomy.to (2026). x402 payments settled (tracker). Accessed 9 December 2026. https://agenteconomy.to/x402

[15] The Defiant (2026). Visa's Sheffield pegs adjusted x402 volume at $19M. 16 July 2026. https://thedefiant.io/converge/infrastructure/visa-s-sheffield-pegs-adjusted-x402-volume-at-19m

[16] Hodge, N. (2026). Who's actually paying? Measuring AI agent payments onchain. TRM Labs, 9 September 2026. https://www.trmlabs.com/trm-tech-blog/whos-actually-paying-measuring-ai-agent-payments-onchain

[17] Uniform Electronic Transactions Act §14, as enacted, e.g. Massachusetts General Laws ch. 110G §14. https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter110G/Section14

[18] Gandel, S. and Anand, N. (2026). Reuters, 7 December 2026, as reported in PaymentsJournal, "Regulators balk as banks shift AI agent liability to consumers." https://www.paymentsjournal.com/regulators-balk-as-banks-shift-ai-agent-liability-to-consumers/

[19] The Block (2026). Visa says stablecoins will power micro-commerce in AI agentic economy. 16 July 2026. https://www.theblock.co/news/markets/2026-07-16-visa-stablecoins-agentic-ai-commerce-408574

[20] Cloudflare (2025). Securing agentic commerce: helping AI agents transact with Visa and Mastercard. https://blog.cloudflare.com/secure-agentic-commerce/

[21] Debenedetti, E., Shumailov, I., Fan, T., Hayes, J., Carlini, N., Fabian, D., Kern, C., Shi, C., Terzis, A. and Tramèr, F. (2025). Defeating prompt injections by design. arXiv:2503.18813. https://arxiv.org/pdf/2503.18813

[22] *Key and Census* (2026). First anthology (Derivation of Value). `dov-papers/key-and-census.md`.

[23] Cloudflare (2025). Cloudflare and Coinbase will launch x402 Foundation. 23 September 2025. https://www.cloudflare.com/press-releases/2025/cloudflare-and-coinbase-will-launch-x402-foundation

[24] Linux Foundation (2026). Linux Foundation announces operational launch of x402 Foundation to standardize internet-native payments for AI agents and applications. 14 July 2026. https://www.linuxfoundation.org/press/linux-foundation-announces-operational-launch-of-x402-foundation-to-standardize-internet-native-payments-for-ai-agents-and-applications

[25] TechCrunch (2026). OpenAI's plans to make ChatGPT more like Amazon aren't going so well. 24 March 2026. https://techcrunch.com/2026/03/24/openais-plans-to-make-chatgpt-more-like-amazon-arent-going-so-well

[26] Skift (2026). Google UCP: AI agents and checkout. 11 January 2026. https://skift.com/2026/01/11/google-ucp-ai-agentic-agents-checkout/

[27] Coinbase Developer Platform. x402 facilitator (pricing). https://docs.cdp.coinbase.com/x402/seller/facilitator

[28] Cointelegraph (2026). OpenAI employee's AI agent accidentally sent $442K to beggar. February 2026. https://cointelegraph.com/news/openai-employee-s-ai-agent-accidentally-sent-442k-to-beggar

[29] KuCoin News (2026). Bankr AI trading assistant breached, 14 wallets compromised. May 2026. https://www.kucoin.com/news/flash/bankr-ai-trading-assistant-breached-14-wallets-compromised

[30] CoinDesk (2026), 11 March 2026, as reported in PaymentsJournal, "Agentic commerce traffic on Coinbase's protocol has yet to accelerate." https://www.paymentsjournal.com/agentic-commerce-traffic-on-coinbases-protocol-has-yet-to-accelerate/

[31] Crypto Briefing (2026). California probes banks over AI agent liability. December 2026. https://cryptobriefing.com/california-probes-banks-ai-agent-liability/

[32] Skift (2026). United Airlines moves to block personal AI agents from booking flights. 11 November 2026. https://skift.com/2026-11-11/united-airlines-moves-to-block-personal-ai-agents-from-booking-flights/

[33] Financial Conduct Authority (2026). Our approach to agentic AI. 24 November 2026, updated 4 December 2026. https://www.fca.org.uk/firms/innovation/ai-approach/agentic-ai

[34] Crypto Briefing (2026). Ethereum mainnet records daily transactions in 2026. https://cryptobriefing.com/ethereum-mainnet-record-daily-transactions-2026/

[35] Visa (2026). Visa expands Agentic Ready to help scale trusted AI commerce globally. 17 November 2026. https://investor.visa.com/news/news-details/2026/Visa-Expands-Agentic-Ready-to-Help-Scale-Trusted-AI-Commerce-Globally/default.aspx

---

*Machines That Pay, v0.2, 9 December 2026. v0.2 changes after a fresh-reviewer cold read and reference audit: the loss bound restated as an inequality for a rolling, externally enforced cap, with approvals and cap changes excluded; the claim that excess balance adds loss corrected; AutoDojo rates treated as per-case ranges, with both biases of compounding stated and information-flow designs near zero; "every documented loss" softened (Lobstar was an agent error; AIXBT a credential compromise), Bankr's March 2025 and May 2026 losses added; CoinDesk's $28k/day correctly described as total volume; TRM primary source cited and its screen described accurately; x402 Foundation history, facilitator fee, Ethereum fee and UETA quote corrected; added OpenAI's checkout retreat, Google UCP, Visa Agentic Ready, the FCA's agentic-AI statement, United's ban and the California inquiry.*

*Corrected in place, 18 December 2026: Table 4's dollar values for agentic volume marked as computed here from TRM's shares. See the errata.*
