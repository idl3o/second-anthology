"""Paper 14, Markets That Predict. numpy only; fixed seeds.
1. What a price is: equal-wealth risk-neutral traders (Manski) vs log utility (Wolfers-Zitzewitz).
2. Counting evidence: markets, events and dollars. Design effect of clustering; effective sample of dollar-weighted returns (1/HHI).
3. Reproducing the aggregation flip: equal-child vs equal-parent vs pooled-dollar longshot returns.
4. Calibration power: how many independent events to detect a recalibration slope of 1.1.
5. The insider's arithmetic (CFTC v. Van Dyke) and the LMSR subsidy bound."""
import numpy as np, math
def hdr(s): print("\n"+"="*74+"\n"+s+"\n"+"="*74)

# ---------------------------------------------------------------- 1
hdr("1. What a price is")
rng=np.random.default_rng(1401)
def eq_price_riskneutral(q, w):
    # yes-buyers (q>p) spend all wealth on yes; no-buyers on no. clear: sum_{q>p} w/p = sum_{q<p} w/(1-p)
    lo,hi=1e-6,1-1e-6
    for _ in range(100):
        p=(lo+hi)/2
        excess = w[q>p].sum()/p - w[q<p].sum()/(1-p)
        if excess>0: lo=p
        else: hi=p
    return p
print(f"{'belief distribution':34s} {'mean':>6s} {'median':>7s} {'RN price':>9s} {'log price':>9s}")
for name,ab in {"symmetric Beta(8,8)":(8,8),"skewed Beta(2,8)":(2,8),"skewed Beta(1.2,6)":(1.2,6),"bimodal 0.5Beta(2,20)+0.5Beta(20,2)":None}.items():
    if ab is None:
        q=np.concatenate([rng.beta(2,20,50000),rng.beta(20,2,50000)])
    else:
        q=rng.beta(ab[0],ab[1],100000)
    w=np.ones_like(q)
    p_rn=eq_price_riskneutral(q,w)
    p_log=np.average(q,weights=w)   # log utility, equal wealth: price = wealth-weighted mean belief
    print(f"{name:34s} {q.mean():6.3f} {np.median(q):7.3f} {p_rn:9.3f} {p_log:9.3f}")
# wealth correlated with belief
q=rng.beta(2,8,100000); w=np.exp(0.5*(q-q.mean())/q.std()); w/=w.mean()   # wealth rises ~65% per sd of belief
print(f"skewed Beta(2,8), wealth rising with belief: RN {eq_price_riskneutral(q,w):.3f}, log {np.average(q,weights=w):.3f}, mean belief {q.mean():.3f}")

# ---------------------------------------------------------------- 2
hdr("2. Counting evidence: markets, events, dollars")
for m,rho in [(2.13,0.0),(2.13,0.3),(5,0.3),(20,0.1),(20,0.3)]:
    deff=1+(m-1)*rho
    print(f"markets/event {m:5.2f}, intra-event corr {rho:.1f}: design effect {deff:5.2f}; 210,322 markets ~ {210322/deff:9,.0f} independent")
print("Yale study: 98,906 events, 210,322 markets ->", f"{210322/98906:.2f} markets per event")
# dollar concentration: lognormal spend per event; 1/HHI over 50 draws, and its population value n*exp(-sigma^2)
for sg in [1.5,2.0,2.5,3.0]:
    vals=[]; top=[]
    for seed in range(50):
        x=np.random.default_rng(1000+seed).lognormal(0,sg,98906); sh=x/x.sum()
        vals.append(1/(sh**2).sum()); top.append(np.sort(sh)[-989:].sum())
    vals=np.array(vals)
    print(f"event spend lognormal sigma {sg}: 1/HHI median {np.median(vals):8,.0f} (5-95%: {np.percentile(vals,5):7,.0f}-{np.percentile(vals,95):7,.0f}); population n*exp(-s^2) {98906*math.exp(-sg*sg):8,.0f}; top 1% hold {100*np.median(top):.0f}% of dollars")

# ---------------------------------------------------------------- 3
hdr("3. The aggregation flip, reproduced")
def simulate(n_events=20000, seed=11, kids_mean=2.13, spend_sigma=2.0, true_ret=-0.063):
    """Longshot markets priced U(0.01,0.10). True prob = p*(1+true_ret), so every contract's expected
    hold-to-resolution return is true_ret (calibrated to Cardozo & Rivero-Wildemauwe's equal-weighted -6.30%).
    Children of an event are mutually exclusive outcomes: one uniform draw per event, at most one child wins.
    Spending per event lognormal(0, spend_sigma), split equally across children."""
    r=np.random.default_rng(seed)
    kids=1+r.poisson(kids_mean-1,n_events)
    ev=np.repeat(np.arange(n_events),kids)
    p=r.uniform(0.01,0.10,ev.size); t=p*(1+true_ret)
    # cumulative intervals within event
    cum=np.cumsum(t); start=np.r_[0,np.cumsum(kids)[:-1]]
    base=np.repeat(cum[start]-t[start],kids)          # cumulative before event's first child
    lo=cum-t-base; hi=cum-base
    u=np.repeat(r.uniform(size=n_events),kids)
    win=((u>=lo)&(u<hi)).astype(float)
    ret=win/p-1
    spend=r.lognormal(0,spend_sigma,n_events)
    dollars=spend[ev]/kids[ev]
    child=ret.mean()
    parent=np.bincount(ev,weights=ret)/kids
    pooled=(dollars*ret).sum()/dollars.sum()
    return child, parent.mean(), pooled
print("every contract's true expected return: -6.3% (calibrated to the published equal-weighted estimate)")
print("published: equal-child -6.30% (95% CI width 4.16 pts); pooled -19.35% (CI -46.99 to +8.30, width 55.3 pts)")
for sg in [1.5,2.0,2.5]:
    res=np.array([simulate(seed=s_,spend_sigma=sg) for s_ in range(1,41)])
    sd=100*res.std(axis=0)
    print(f"spend sigma {sg}: sd over 40 seeds child {sd[0]:.1f}, parent {sd[1]:.1f}, pooled {sd[2]:.1f} pts -> 95% width child {3.92*sd[0]:.1f}, pooled {3.92*sd[2]:.1f}; pooled>0 in {100*(res[:,2]>0).mean():.0f}% of seeds; pooled <-19.35 in {100*(res[:,2]<-0.1935).mean():.0f}%")
print("first eight seeds at spend sigma 2.0:")
for seed in range(1,9):
    c,pp,pool=simulate(seed=seed)
    print(f"seed {seed}: equal-child {100*c:6.1f}%  equal-parent {100*pp:6.1f}%  pooled-dollar {100*pool:7.1f}%")

# ---------------------------------------------------------------- 4
hdr("4. Power: independent events needed to detect recalibration slope b")
def logit(x): return np.log(x/(1-x))
def fit_slope(p,y,iters=25):
    X=np.column_stack([np.ones_like(p),logit(p)]); beta=np.zeros(2)
    for _ in range(iters):
        eta=X@beta; mu=1/(1+np.exp(-eta)); W=mu*(1-mu)
        g=X.T@(y-mu); H=(X*W[:,None]).T@X
        beta+=np.linalg.solve(H,g)
    cov=np.linalg.inv(H); return beta[1], math.sqrt(cov[1,1])
r=np.random.default_rng(1402)
for b_true in [1.112,1.05]:
    for n in [500,2000,8000,32000]:
        rej=0; ses=[]
        for rep in range(200):
            p=np.clip(r.beta(0.6,0.6,n),0.01,0.99)
            truep=1/(1+np.exp(-b_true*logit(p)))
            y=(r.uniform(size=n)<truep).astype(float)
            b,se=fit_slope(p,y); ses.append(se)
            if abs(b-1)/se>1.96: rej+=1
        n80=n*(np.mean(ses)*(1.96+0.84)/(b_true-1))**2
        print(f"true slope {b_true}: n={n:6,d} independent events -> power {100*rej/200:5.1f}%  (mean se {np.mean(ses):.3f}; implied n for 80% power {n80:,.0f})")

# ---------------------------------------------------------------- 5
hdr("5. The insider's arithmetic and the market maker's bound")
shares=436_000; profit=404_000
cost=shares-profit
print(f"CFTC v. Van Dyke: {shares:,} shares, profit ${profit:,} -> if all from this contract: average cost {100*cost/shares:.1f} cents; stake ${cost:,}; payout x{shares/cost:.1f}; profit x{profit/cost:.1f}")
print("LMSR, binary: shares to move p0->p1 = b[logit p1 - logit p0]; cost = b ln((1-p0)/(1-p1)); sponsor's worst case from 50/50 = b ln 2")
def logit_(x): return math.log(x/(1-x))
for outcomes in [2,5,20]:
    for B in [1_000,100_000]:
        b=B/math.log(outcomes)
        line=f"LMSR outcomes={outcomes:2d}, subsidy ${B:>7,}: b={b:>9,.0f}"
        if outcomes==2:
            c1=b*math.log(0.5/0.4)
            q=b*(logit_(0.99)-logit_(0.07)); c=b*math.log(0.93/0.01)
            line+=f"; cost 50c->60c ${c1:,.0f}; 7c->99c: pays ${c:,.0f} for {q:,.0f} shares, profit if yes ${q-c:,.0f}"
        print(line)
