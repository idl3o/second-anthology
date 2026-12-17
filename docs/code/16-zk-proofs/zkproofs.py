"""Paper 16, Proofs Without Disclosure: investigation script.
Sections:
 1. Implied annual decline factors from published proving benchmarks.
 2. Per-block cost and energy of proving Ethereum L1; the latency constraint.
 3. Provable vs conjectured FRI security: queries, extension degree, proof size.
 4. Trusted-setup failure: participants vs shared-code term.
 5. L1 verification cost: native hash-based proof vs wrapped pairing proof.
numpy only. All inputs are published figures or stated assumptions."""
import numpy as np
from datetime import date

def yrs(a, b):
    return (b - a).days / 365.25

print("=" * 72)
print("1. Implied annual decline factors from published benchmarks")
print("=" * 72)
# (label, start date, end date, start value, end value, unit, source)
claims = [
    ("Ethproofs single-GPU block proof", date(2025, 1, 28), date(2025, 12, 6), 960.0, 60.0, "s", "Ethproofs review 6 Dec 2025: 16 min -> <60 s"),
    ("EF latency headline", date(2025, 1, 28), date(2025, 12, 18), 960.0, 16.0, "s", "EF 18 Dec 2025: 16 min -> 16 s"),
    ("EF cost headline (x45)", date(2025, 1, 28), date(2025, 12, 18), 45.0, 1.0, "rel", "EF 18 Dec 2025"),
    ("Ethproofs latency (x5)", date(2025, 1, 28), date(2025, 12, 6), 5.0, 1.0, "rel", "Ethproofs review"),
    ("Ethproofs cost (x15)", date(2025, 1, 28), date(2025, 12, 6), 15.0, 1.0, "rel", "Ethproofs review"),
    ("Ethproofs $/proof 1.69 -> 0.01", date(2025, 1, 28), date(2025, 12, 6), 1.69, 0.01, "$", "Ethproofs review (method changed)"),
    ("Single GPU, Dec 2025 -> zkDTVM Dec 2026", date(2025, 12, 6), date(2026, 12, 5), 60.0, 4.29, "s", "Ethproofs review; AntChain 5 Dec 2026 (avg of 10,000 blocks)"),
    ("Zcash shielded spend", date(2016, 10, 28), date(2018, 10, 28), 37.0, 2.3, "s", "ECC 2018: Sprout 37 s -> Sapling 2.3 s"),
]
print(f"{'claim':38s} {'total x':>8s} {'years':>6s} {'per year x':>10s}")
for lab, a, b, v0, v1, u, src in claims:
    tot = v0 / v1
    t = yrs(a, b)
    ann = tot ** (1 / t)
    print(f"{lab:38s} {tot:8.1f} {t:6.2f} {ann:10.1f}")
print("Note: the 28 Jan 2025 start date is Ethproofs' launch; the EF and Ethproofs")
print("headlines do not state baselines, so the start date is an assumption.")

# GPU-seconds per block (hardware-normalised work), clusters
print("\nGPU-seconds per mainnet block (work, not latency):")
pts = [
    ("SP1 Hypercube, 20 May 2025", 160, "RTX 4090", 10.3),   # average latency
    ("SP1 Hypercube, 18 Nov 2025", 16, "RTX 5090", 10.0),    # 95.4% < 10 s; 10 s is an upper bound
    ("Ethproofs single GPU, Dec 2025", 1, "RTX 5090", 60.0),
    ("AntChain zkDTVM, 5 Dec 2026 (avg)", 1, "RTX 5090", 4.29),
]
for lab, n, hw, t in pts:
    print(f"  {lab:34s} {n:4d} x {hw}  latency {t:5.1f} s  -> {n*t:7.0f} GPU-s")
print("  Cluster work fell >= 10x in six months (and 4090 -> 5090 is ~1.3-2x of it).")
print("  Parallel clusters spend 2-3x more GPU-s per block than one GPU: latency costs work.")

print()
print("=" * 72)
print("2. Per-block cost and energy of proving Ethereum L1")
print("=" * 72)
BLOCKS_PER_YEAR = 365.25 * 24 * 3600 / 12      # every slot filled (upper bound)
PRICE = (0.37, 0.47)                            # $/GPU-hour, Ethproofs 5090 index
TDP_KW = 0.575                                  # RTX 5090 board power
print(f"blocks per year (12 s slots, all filled): {BLOCKS_PER_YEAR:,.0f}")
for G in (4.29, 60.0, 160.0):
    c_lo, c_hi = [G / 3600 * p for p in PRICE]
    e = G / 3600 * TDP_KW
    print(f"  G = {G:5.0f} GPU-s/block: cost ${c_lo:.4f}-{c_hi:.4f}/block, "
          f"${c_lo*BLOCKS_PER_YEAR/1e3:,.0f}k-{c_hi*BLOCKS_PER_YEAR/1e3:,.0f}k/yr; "
          f"energy {e*1000:.1f} Wh/block, {e*BLOCKS_PER_YEAR/1e3:,.1f} MWh/yr (GPU board only)")
POS = {"CCRI 2022": 2600.0, "CCAF 2026": 7870.0}   # MWh/yr, post-Merge Ethereum
for G in (4.29, 60.0, 160.0):
    e_yr = G / 3600 * TDP_KW * BLOCKS_PER_YEAR / 1e3
    for k in (1, 5):
        shares = ", ".join(f"{100*k*e_yr/v:5.2f}% of {lab}" for lab, v in POS.items())
        print(f"  G={G:6.2f}, k={k}: {k*e_yr:7.1f} MWh/yr = {shares}")

print("\nLatency constraint (Proposition 1): N = W g L / T GPUs; L_max = (P/p) T / (W g)")
CAP_GPUS = int(10.0 // 0.575)  # 10 kW cap, GPU board power only (optimistic)
print(f"  10 kW cap admits at most {CAP_GPUS} RTX 5090 boards (GPU power alone)")
CAL = {"Nov 2025 (16 GPUs, <=10 s)": 160.0, "Dec 2026 (1 GPU, 4.29 s avg)": 4.29}
for lab, G in CAL.items():
    for used in (20.0, 30.0):
        print(f"  {lab}: {G} GPU-s over {used:.0f} Mgas used -> g = {G/used:.3f} GPU-s/Mgas")
for lab, G in CAL.items():
    g = G / 25.0
    print(f"\n  Calibration {lab}, central g = {g:.3f} GPU-s/Mgas")
    print(f"  {'limit Mgas':>10s} {'W=1':>7s} {'W=3':>7s} {'W=10':>7s}   (GPUs for a full block in 10 s)")
    for L in (45, 60, 150, 600, 680):
        row = [L * g * W / 10.0 for W in (1, 3, 10)]
        print(f"  {L:10d} " + " ".join(f"{x:7.1f}" for x in row))
    for W in (1, 3, 10):
        print(f"  L_max inside 10 kW, W={W:2d}: {CAP_GPUS*10.0/(g*W):7.0f} Mgas")
g = 160.0 / 25.0
print("\n  Nov 2025 calibration: years until a full block fits in 10 kW, if g falls f-fold")
print("  a year while the limit grows 1x / 2x / 3x a year from 60 Mgas:")
for W in (1, 3):
    Lmax0 = CAP_GPUS * 10.0 / (g * W)
    for f in (2.0, 5.0, 15.0):
        cells = []
        for grow in (1.0, 2.0, 3.0):
            if f <= grow:
                cells.append("never")
            else:
                t = np.log(60.0 / Lmax0) / np.log(f / grow)
                cells.append(f"{max(t,0):.1f} yr")
        print(f"    W={W}, f={f:4.0f}: Lmax0 {Lmax0:4.0f} Mgas -> " + ", ".join(cells))
print("  Realised: single-GPU work fell ~14x between Dec 2025 and Dec 2026 (section 1).")

print()
print("=" * 72)
print("3. Provable vs conjectured FRI security")
print("=" * 72)
def bits_unique(rho):   return -np.log2((1 + rho) / 2)
def bits_johnson(rho):  return 0.5 * np.log2(1 / rho)
def bits_capacity(rho): return np.log2(1 / rho)
print(f"{'rate':>6s} {'unique':>8s} {'Johnson':>8s} {'capacity':>9s}   bits per query (eta -> 0)")
for r in (1/2, 1/4, 1/8, 1/16):
    print(f"{r:6.4f} {bits_unique(r):8.3f} {bits_johnson(r):8.3f} {bits_capacity(r):9.3f}")
print("\nQueries for 128 bits (query phase only), with grinding of z bits:")
print(f"{'rate':>6s} {'z':>3s} {'unique':>7s} {'Johnson':>8s} {'capacity':>9s} {'J/C':>5s}")
for r in (1/2, 1/4, 1/8, 1/16):
    for z in (0, 16, 20):
        qu, qj, qc = [int(np.ceil((128 - z) / f(r))) for f in (bits_unique, bits_johnson, bits_capacity)]
        print(f"{r:6.4f} {z:3d} {qu:7d} {qj:8d} {qc:9d} {qj/qc:5.2f}")

# BCIKS Johnson-range commit-phase error, as usually quoted:
#   eps_C = (m + 1/2)^7 / (3 rho^{3/2}) * n^2 / |F|,  delta = 1 - sqrt(rho) * (1 + 1/(2m)),  m >= 3
def eps_commit(m, rho, n, logF, coeff=3.0):
    return np.log2((m + 0.5) ** 7 / (coeff * rho ** 1.5)) + 2 * np.log2(n) - logF
def eps_commit_linear(m, rho, n, logF, coeff=3.0):
    # Illustrative: BCHKS 2025 (ePrint 2025/2055) cut the Johnson-range exceptional set
    # from O(n^2) to O(n). Its constants are not reproduced here; we keep BCIKS's
    # m-dependence and replace n^2 by n. Treat as indicative only.
    return np.log2((m + 0.5) ** 7 / (coeff * rho ** 1.5)) + np.log2(n) - logF
def delta_m(m, rho):
    return 1 - np.sqrt(rho) * (1 + 1 / (2 * m))
LOGP = np.log2(2**31 - 2**24 + 1)   # KoalaBear prime
print(f"\nCommit-phase (proximity-gap) bits under the BCIKS Johnson bound, KoalaBear^e, rate 1/2, m=3:")
print(f"{'log2 n':>7s} " + " ".join(f"{'e='+str(e):>7s}" for e in (4, 5, 6, 8)))
for logn in (20, 22, 24):
    row = [-eps_commit(3, 0.5, 2**logn, e * LOGP) for e in (4, 5, 6, 8)]
    print(f"{logn:7d} " + " ".join(f"{x:7.1f}" for x in row))
    row = [-eps_commit_linear(3, 0.5, 2**logn, e * LOGP) for e in (4, 5, 6, 8)]
    print(f"{'(O(n))':>7s} " + " ".join(f"{x:7.1f}" for x in row))
print("  (coefficient 2 instead of 3 changes each entry by 0.6 bits; batching L functions")
print("   multiplies the error by ~L, costing log2 L bits)")

def best_regime(e, rho, logn, z=16, lam=128, eps=None):
    eps = eps or eps_commit
    logF = e * LOGP
    opts = []
    cu = logF - logn
    if cu >= lam:
        opts.append(("unique", int(np.ceil((lam - z) / bits_unique(rho))), cu, None))
    for m in range(3, 2000):
        cb = -eps(m, rho, 2**logn, logF)
        d = delta_m(m, rho)
        if cb < lam or d <= (1 - rho) / 2:
            continue
        q = int(np.ceil((lam - z) / -np.log2(1 - d)))
        opts.append(("Johnson", q, cb, m))
    return min(opts, key=lambda o: o[1]) if opts else None

print("\nJoint optimum over regimes (z = 16 grinding, target 128 bits):")
print("  unique-decoding regime: commit error ~ n/|F| (BCIKS)")
print("  Johnson regime: BCIKS error above, m chosen to minimise queries, delta > (1-rho)/2")
QBEST = {}
for rho, logn in ((0.5, 22), (0.25, 23)):
    for e in (4, 5, 6, 8):
        best = best_regime(e, rho, logn)
        if best is None:
            print(f"  rate {rho}, e={e}: field {e*LOGP:.0f} bits: no regime reaches 128 bits")
            continue
        QBEST[(rho, e)] = best[1]
        extra = f", m={best[3]}" if best[3] else ""
        print(f"  rate {rho}, e={e}: field {e*LOGP:.0f} bits: best = {best[0]}{extra}, {best[1]} queries, commit {best[2]:.0f} bits")
    for e in (4, 5, 6, 8):
        b2 = best_regime(e, rho, logn, eps=eps_commit_linear)
        if b2:
            extra = f", m={b2[3]}" if b2[3] else ""
            print(f"    [O(n) Johnson variant] rate {rho}, e={e}: best = {b2[0]}{extra}, {b2[1]} queries, commit {b2[2]:.0f} bits")
        else:
            print(f"    [O(n) Johnson variant] rate {rho}, e={e}: no regime reaches 128 bits")
    qc = int(np.ceil((128 - 16) / bits_capacity(rho)))
    QBEST[(rho, "cap")] = qc
    print(f"  rate {rho}: conjectured (capacity) regime, field large enough: {qc} queries")
print("\nIllustrative proof size (bytes) for a FRI proof, by query count:")
def proof_size(q, logn=22, cols=300, e=4, arity=4, final_log=5, digest=32, trees=3):
    # initial openings: base-field column values + one Merkle path per tree per query
    init = q * (cols * 4 + trees * logn * digest)
    # FRI rounds: each opens `arity` extension elements + a Merkle path at shrinking depth
    rounds, size_rounds, depth = 0, 0, logn
    while depth > final_log:
        depth -= int(np.log2(arity))
        size_rounds += q * (arity * e * 4 + depth * digest)
        rounds += 1
    commits = (trees + rounds) * digest + (2 ** final_log) * e * 4
    return init + size_rounds + commits
for lab, q, e, ln in (("conjectured (capacity), rate 1/2", QBEST[(0.5, "cap")], 4, 22),
                      ("proven, rate 1/2, e=5", QBEST[(0.5, 5)], 5, 22),
                      ("proven, rate 1/2, e=8", QBEST[(0.5, 8)], 8, 22),
                      ("proven, rate 1/4, e=8", QBEST[(0.25, 8)], 8, 23)):
    for cols, shift, tag in ((300, 0, "large layer"), (100, -2, "recursion layer")):
        sz = proof_size(q, e=e, logn=ln + shift, cols=cols)
        print(f"  {lab:32s} q={q:4d} {tag:15s}: {sz/1024:6.0f} KiB")
print("  (no Merkle path sharing; real systems dedupe ~20-40%. Read ratios, not levels.)")
print("  EF targets: <= 600 KiB at 100-bit (M2), <= 300 KiB at 128-bit (M3)")

print()
print("=" * 72)
print("4. Trusted-setup failure: participants vs shared-code term")
print("=" * 72)
print("P(fail) = s + (1 - s) * p^N; p = chance a participant is compromised or colludes,")
print("s = chance of a flaw common to all contributions (scheme, client code, verifier).")
print(f"{'N':>8s} {'p=0.5':>12s} {'p=0.9':>12s} {'p=0.99':>12s}   (s = 0)")
for N in (1, 6, 90, 1000, 141416):
    print(f"{N:8d} " + " ".join(f"{p**N:12.3e}" for p in (0.5, 0.9, 0.99)))
for s in (1e-3, 1e-2):
    for N in (6, 90, 141416):
        print(f"  s={s:.0e}, p=0.9, N={N:6d}: P(fail) = {s + (1-s)*0.9**N:.3e}")
for p in (0.5, 0.9, 0.99):
    for s in (1e-3, 1e-2):
        Nstar = np.log(s) / np.log(p)
        print(f"  N beyond which the shared term is >= the collusion term (p={p}, s={s:.0e}): {Nstar:7.0f}")

print()
print("=" * 72)
print("5. L1 verification: native hash-based proof vs wrapped pairing proof")
print("=" * 72)
PAIR_BASE, PAIR_PER = 45000, 34000      # EIP-1108 BN254 pairing check
groth = PAIR_BASE + 4 * PAIR_PER
print(f"Groth16 pairing check (4 pairings, EIP-1108): {groth:,} gas; proof 256 bytes (uncompressed BN254)")
for kib in (100, 300, 600):
    by = kib * 1024
    print(f"  {kib:3d} KiB native proof as calldata: {by*16/1e6:5.2f}M gas at 16/byte, "
          f"{by*40/1e6:5.2f}M at the EIP-7623 floor of 40/byte (data alone, before hashing)")
print(f"  ratio of 300 KiB calldata (16/byte) to the Groth16 check: {300*1024*16/groth:.0f}x")
