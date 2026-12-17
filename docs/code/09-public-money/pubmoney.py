"""Paper 9, Public Money on Public Ledgers.
1. Design-space map of 18 live or proposed arrangements (Dec 2026), coded on six dimensions.
2. Holding-limit outflow model calibrated to the ECB's Oct 2025 run scenario.
3. Where the backing sits: deposits lost, and LCR headroom lost, per unit moved out of retail deposits.
numpy + math only; deterministic."""
import math, numpy as np
def hdr(s): print("\n"+"="*74+"\n"+s+"\n"+"="*74)

# ------------------------------------------------------------------ 1. map
hdr("1. Design-space map")
# issuer: CB (central bank), BANK, NONBANK ; ledger: CENTRAL, PERMISSIONED, PUBLIC
# access: RETAIL, WHOLESALE, INSTITUTIONAL ; limit: Y/N/TBD ; interest: Y/N
# sees: who can see an individual payment beyond the parties: PUBLIC, ISSUER+INT (issuer and intermediaries), INT (intermediaries only; CB pseudonymised), CB
# freeze: who can stop or reverse: ISSUER, INT, CB, LAW (court order via intermediary)
# status: LIVE, PILOT, LEGISLATING, DESIGN, PROTOTYPE, STOPPED, BANNED
M = [
 ("Sand Dollar (Bahamas)",   "CB","CENTRAL","RETAIL","Y","N","ISSUER+INT","INT","LIVE"),
 ("eNaira (Nigeria)",        "CB","PERMISSIONED","RETAIL","Y","N","ISSUER+INT","INT","LIVE"),
 ("JAM-DEX (Jamaica)",       "CB","CENTRAL","RETAIL","Y","N","ISSUER+INT","INT","LIVE"),
 ("e-CNY (China)",           "BANK","CENTRAL","RETAIL","Y","Y","ISSUER+INT","INT","PILOT"),
 ("e-rupee-R (India)",       "CB","PERMISSIONED","RETAIL","?","N","ISSUER+INT","INT","PILOT"),
 ("Digital euro",            "CB","CENTRAL","RETAIL","Y","N","INT","INT","LEGISLATING"),
 ("Digital pound",           "CB","CENTRAL","RETAIL","Y","N","INT","INT","DESIGN"),
 ("US retail CBDC",          "CB","-","RETAIL","-","-","-","-","BANNED"),
 ("Drex (Brazil)",           "CB","PERMISSIONED","WHOLESALE","N","N","ISSUER+INT","INT","STOPPED"),
 ("mBridge",                 "CB","PERMISSIONED","WHOLESALE","N","N","ISSUER+INT","CB","LIVE"),
 ("Project Agora",           "CB+BANK","PERMISSIONED","WHOLESALE","N","N","ISSUER+INT","INT","PROTOTYPE"),
 ("JPM Coin / JPMD",         "BANK","PUBLIC","INSTITUTIONAL","N","N","PUBLIC","ISSUER","LIVE"),
 ("USDT",                    "NONBANK","PUBLIC","RETAIL","N","N","PUBLIC","ISSUER","LIVE"),
 ("USDC",                    "NONBANK","PUBLIC","RETAIL","N","N","PUBLIC","ISSUER","LIVE"),
 ("MiCA e-money token",      "NONBANK","PUBLIC","RETAIL","N","N","PUBLIC","ISSUER","LIVE"),
 ("SoFiUSD (SoFi Bank)",     "BANK","PUBLIC","RETAIL","N","N","PUBLIC","ISSUER","LIVE"),
 ("EURI (Banking Circle)",   "BANK","PUBLIC","RETAIL","N","N","PUBLIC","ISSUER","LIVE"),
 ("UK systemic stablecoin",  "NONBANK","PUBLIC","RETAIL","N","N","PUBLIC","ISSUER","DESIGN"),
]
cols=["name","issuer","ledger","access","limit","interest","sees","freeze","status"]
for r in M: print("  " + " | ".join(f"{x:22s}" if i==0 else f"{x:12s}" for i,x in enumerate(r)))
active=[r for r in M if r[8] not in ("BANNED","STOPPED")]
print(f"\n{len(M)} arrangements; {len(active)} not stopped or banned")
from collections import Counter
xt=Counter((r[1],r[2]) for r in active)
print("issuer x ledger (active):", dict(xt))
print("central-bank liability on a public permissionless ledger:", sum(1 for r in active if "CB" in r[1] and r[2]=="PUBLIC"))
print("retail + public ledger arrangements and their issuers:", [(r[0],r[1]) for r in active if r[2]=="PUBLIC" and r[3]=="RETAIL"])
print("retail CB-liability CBDCs with a stated holding limit:", sum(1 for r in active if r[1]=="CB" and r[3]=="RETAIL" and r[4]=="Y"),
      "of", sum(1 for r in active if r[1]=="CB" and r[3]=="RETAIL" and r[4]!="?"), "that state a design (e-rupee: none published; e-CNY recoded as bank liability from Jan 2026)")
print("payment visible to the public:", [r[0] for r in active if r[6]=="PUBLIC"])
print("issuer can freeze:", [r[0] for r in active if r[7]=="ISSUER"])

# ------------------------------------------------------------------ 2. holding limit
hdr("2. Holding-limit outflow model (euro area)")
OUT_3000 = 699e9          # ECB bank-run scenario, EUR 3,000 limit (Oct 2025)
SHARE = 0.082             # = 8.2% of retail sight deposits
BASE = OUT_3000/SHARE
POP = 350e6               # euro-area residents (approx.)
mean_d = BASE/POP
target = OUT_3000/POP
print(f"implied retail sight deposits {BASE/1e12:.2f}tn; per resident mean {mean_d:,.0f}; E[min(d,3000)] target {target:,.0f}")
def Phi(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
def e_min_lognorm(L, mu, s):
    # E[min(X,L)] for lognormal
    if L<=0: return 0.0
    z=(math.log(L)-mu)/s
    return math.exp(mu+s*s/2)*Phi(z-s) + L*(1-Phi(z))
def fit(mean, target, L=3000, zero=0.0):
    # zero-inflated: share `zero` of residents hold ~0; rest lognormal with mean mean/(1-zero)
    m=mean/(1-zero)
    lo,hi=0.05,5.0
    for _ in range(200):
        s=(lo+hi)/2; mu=math.log(m)-s*s/2
        v=(1-zero)*e_min_lognorm(L,mu,s)
        if v>target: lo=s
        else: hi=s
    return mu,s
print(f"{'family':28s} {'sigma':>6s} " + " ".join(f"{L:>9,d}" for L in [500,1000,2000,3000,5000,10000,20000]))
fams=[]
for zero in [0.0,0.15,0.30]:
    mu,s=fit(mean_d,target,zero=zero)
    row=[(1-zero)*e_min_lognorm(L,mu,s)*POP/1e9 for L in [500,1000,2000,3000,5000,10000,20000]]
    fams.append(row)
    print(f"lognormal, {int(zero*100):2d}% hold ~nothing  {s:6.2f} " + " ".join(f"{x:8.0f}bn" for x in row))
print("(EUR bn of outflow if every resident fills the limit from deposits; calibrated to 699bn at 3,000)")
lo=[min(r[i] for r in fams) for i in range(7)]; hi=[max(r[i] for r in fams) for i in range(7)]
for L,a,b in zip([500,1000,2000,3000,5000,10000,20000],lo,hi):
    print(f"  limit {L:6,d}: {a:5.0f}-{b:5.0f}bn  = {100*a*1e9/BASE:4.1f}-{100*b*1e9/BASE:4.1f}% of retail sight deposits")

# ------------------------------------------------------------------ 3. where backing sits
hdr("2b. Two-point fit: ECB EUR 156bn (1.8%) at EUR 500 and 699bn at EUR 3,000")
OUT_500=156e9
best=None
for zi in range(0,60):
    z=zi/200
    mu,s_=fit(mean_d,target,zero=z)
    v=(1-z)*e_min_lognorm(500,mu,s_)*POP
    if best is None or abs(v-OUT_500)<abs(best[3]-OUT_500): best=(z,mu,s_,v)
z,mu,s_,v=best
print(f"best zero share {z:.3f}, sigma {s_:.3f}, fitted 500-limit outflow {v/1e9:.0f}bn (target 156)")
for L in [500,1000,2000,3000,5000,10000,20000]:
    o=(1-z)*e_min_lognorm(L,mu,s_)*POP
    print(f"  limit {L:6,d}: {o/1e9:6.0f}bn = {100*o/BASE:4.1f}% of retail sight deposits; x{o/OUT_3000:.2f} of ECB scenario")

hdr("3. Where the backing sits: per EUR 100 moved out of stable retail deposits")
rR, rRl, rW, rF = 0.05, 0.10, 0.40, 1.00   # LCR run-off: stable retail, less-stable retail, non-fin wholesale, financial
X=100.0
def path(name, cb_share, bank_dep_share, bills_from_bank, bills_from_nonfin, bills_from_fin, rr=rR, repo_bank=0.0):
    """shares of the backing: cb_share at central bank (CBDC or issuer CB account);
    bank_dep_share held as issuer deposits at banks (financial-customer run-off);
    bills bought from banks (bank sells HQLA), from non-financial sellers (redeposit as wholesale),
    from financial sellers (redeposit as financial)."""
    assert abs(cb_share+bank_dep_share+bills_from_bank+bills_from_nonfin+bills_from_fin+repo_bank-1)<1e-9
    # reverse repo with a bank: deposit extinguished, bank's Level-1 collateral encumbered (leaves HQLA), 0% secured run-off
    dD = -X*(cb_share+bills_from_bank+repo_bank) + 0.0
    dHQLA = -X*(cb_share+bills_from_bank+repo_bank) + 0.0
    dOut = -X*rr + X*(bank_dep_share*rF + bills_from_nonfin*rW + bills_from_fin*rF)
    head = dHQLA - dOut
    print(f"{name:44s} deposits {dD:7.1f}  HQLA {dHQLA:7.1f}  outflows {dOut:+7.1f}  headroom {head:+7.1f}")
    return head
h=[]
h.append(path("Unremunerated CBDC", 1,0,0,0,0))
h.append(path("Tokenised deposit (retail-held)", 0,0,0,0,0) if False else None)
print(f"{'Tokenised deposit (retail-held)':44s} deposits     0.0  HQLA     0.0  outflows    +0.0  headroom    +0.0")
h.append(path("Stablecoin, all reserves as bank deposits", 0,1,0,0,0))
h.append(path("MiCA significant EMT (60% dep, 40% bills fin)", 0,0.6,0,0,0.4))
h.append(path("MiCA significant EMT (60% dep, 40% bills nonfin)", 0,0.6,0,0.4,0))
h.append(path("UK systemic (30% BoE, 70% gilts from banks)", 0.3,0,0.7,0,0))
h.append(path("UK systemic (30% BoE, 70% gilts from nonfin)", 0.3,0,0,0.7,0))
h.append(path("USDC-like (13% dep, 87% bills/repo, fin)", 0,0.13,0,0,0.87))
h.append(path("USDC-like (13% dep, 87% reverse repo with banks)", 0,0.13,0,0,0,repo_bank=0.87))
h.append(path("USDC-like (13% dep, 87% bills from nonfin)", 0,0.13,0,0.87,0))
h.append(path("Bill-backed, bills from banks", 0,0,1,0,0))
h.append(path("Bill-backed, bills from non-financial sellers", 0,0,0,1,0))
print("\nless-stable retail (10% run-off) source deposits:")
path("Unremunerated CBDC", 1,0,0,0,0, rr=rRl)
path("Stablecoin, all reserves as bank deposits", 0,1,0,0,0, rr=rRl)
print(f"\nProposition check: CBDC headroom = -X(1-rR) = {-X*(1-rR)}; deposit-backed stablecoin = -X(rF-rR) = {-X*(rF-rR)}")

hdr("4. Euro-area scale: the ECB run scenario through each path")
for name,coef in [("CBDC",1-rR),("deposit-backed stablecoin",rF-rR),("bill-backed, non-fin sellers",rW-rR)]:
    print(f"  699bn via {name:30s}: LCR headroom lost {OUT_3000*coef/1e9:6.0f}bn")
