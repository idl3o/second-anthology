"""
G2 companion code: "What a Bot Is For" (The Second Anthology).

Synthetic bots of known construction, scored by five families of metric:
  D  description length (compressed size of the bot's program and data)
  B  behavioural complexity (entropy of inter-event times; entropy rate of the action stream)
  S  sensing (mutual information with the world; interventional sensitivity)
  K  capability (net value captured per opportunity, against a human field)
  H  distinguishability (a trained detector's bot probability)

Experiments:
  E1  metric table for canonical agents, in a calm and a volatile world
  E2  random bot zoo: which metric tracks capability (Spearman correlations)
  E3  capability-detectability frontier as a bot slows to human speed
  E4  detection error against the number of observed opportunities (asymptotics)
  E5  a Sybil farm of human-like accounts: detection from joint structure

numpy only. Run:  python3 -I bots.py > output.txt
"""
import inspect
import zlib
import numpy as np

T = 21600.0          # seconds observed per account (6 hours)
L = 30.0             # an opportunity expires after L seconds if nobody takes it
FIELD_MEAN = 12.0    # the human field takes an open opportunity after Exp(12 s)
MEMPOOL = 2.0        # a field transaction is visible as pending MEMPOOL s before it lands
FEE = 0.05           # cost of any action, in units of one opportunity's value
WINDOW = 30.0        # reaction window used by features and by sensing measures

# human behaviour (synthetic, stated assumptions)
H_BG_MED, H_BG_SIG = 400.0, 1.3      # background inter-event times: lognormal, median 400 s
H_NOTICE = 0.3                       # a human notices a given opportunity with prob 0.3
H_LAT_MED, H_LAT_SIG = 6.0, 0.5      # human reaction latency: lognormal, median 6 s


# ---------------------------------------------------------------- world
def make_world(seed, rate=1 / 120.0, T=T):
    """Opportunity open times, the field's capture time for each, and a copy with no opportunities."""
    rng = np.random.default_rng(seed)
    n = rng.poisson(rate * T)
    opens = np.sort(rng.uniform(0, T - L, n))
    field = opens + rng.exponential(FIELD_MEAN, n)
    return {"opens": opens, "field": field, "T": T, "rate": rate}


def empty_world(w):
    return {"opens": np.array([]), "field": np.array([]), "T": w["T"], "rate": 0.0}


def renewal_lognormal(rng, med, sig, T):
    out, t = [], rng.uniform(0, med)
    while t < T:
        out.append(t)
        t += med * np.exp(sig * rng.standard_normal())
    return np.array(out)


# ---------------------------------------------------------------- agents
# Each agent is a function (world, rng, **params) -> sorted action times.
# Its "program" is its source code; its description length D is the compressed
# size of source + parameters + any stored data.

def human(w, rng):
    bg = renewal_lognormal(rng, H_BG_MED, H_BG_SIG, w["T"])
    notice = rng.random(len(w["opens"])) < H_NOTICE
    lat = H_LAT_MED * np.exp(H_LAT_SIG * rng.standard_normal(len(w["opens"])))
    react = w["opens"][notice] + lat[notice]
    return np.sort(np.concatenate([bg, react]))


def timer(w, rng, period=60.0):
    return np.arange(rng.uniform(0, period), w["T"], period)


def poisson(w, rng, rate=1 / 60.0):
    n = rng.poisson(rate * w["T"])
    return np.sort(rng.uniform(0, w["T"], n))


def replay(w, rng, trace=None):
    # replays a stored human trace recorded in some other world
    return trace.copy()


def reactive(w, rng, latency=0.3, jitter=0.1, reliability=1.0, false_rate=0.0, camo=0.0):
    bg_rng = np.random.default_rng(rng.integers(1 << 32))  # own stream: same in every world
    fa_rng = np.random.default_rng(rng.integers(1 << 32))
    n = len(w["opens"])
    see = rng.random(n) < reliability
    lat = latency * np.exp(jitter * rng.standard_normal(n))
    acts = [w["opens"][see] + lat[see]]
    if false_rate > 0:
        acts.append(fa_rng.uniform(0, w["T"], fa_rng.poisson(false_rate * w["T"])))
    if camo > 0:  # human-like background activity, thinned by camo
        bg = renewal_lognormal(bg_rng, H_BG_MED, H_BG_SIG, w["T"])
        acts.append(bg[bg_rng.random(len(bg)) < camo])
    return np.sort(np.concatenate(acts))


def copier(w, rng, latency=0.5, camo=0.0):
    # watches pending field transactions and copies each one with a faster send:
    # it never looks at the opportunity itself
    bg_rng = np.random.default_rng(rng.integers(1 << 32))
    live = w["field"] < w["opens"] + L          # the field only trades opportunities still open
    seen = np.maximum(w["opens"], w["field"] - MEMPOOL)[live]   # a field trade is pending from submission
    acts = [seen + latency]
    if camo > 0:
        bg = renewal_lognormal(bg_rng, H_BG_MED, H_BG_SIG, w["T"])
        acts.append(bg[bg_rng.random(len(bg)) < camo])
    a = np.concatenate(acts)
    return np.sort(a[(a >= 0) & (a < w["T"])])


def description_length(fn, params):
    src = "\n".join(line.split("#")[0].rstrip() for line in inspect.getsource(fn).splitlines()
                    if line.split("#")[0].strip())
    blob = src.encode() + repr(sorted((k, v) for k, v in params.items() if k != "trace")).encode()
    if "trace" in params and params["trace"] is not None:
        blob += np.asarray(params["trace"], dtype=np.float32).tobytes()
    return len(zlib.compress(blob, 9))


# ---------------------------------------------------------------- metrics
LOGBINS = np.logspace(-1, 5, 25)


def iet_entropy(a):
    d = np.diff(a)
    if len(d) < 2:
        return 0.0
    h, _ = np.histogram(np.clip(d, 0.1, 1e5 - 1), LOGBINS)
    p = h[h > 0] / h.sum()
    return float(-(p * np.log2(p)).sum())


def binned(a, T):
    x = np.zeros(int(T), dtype=np.uint8)
    idx = a[(a >= 0) & (a < T)].astype(int)
    x[idx] = 1
    return x


def block_entropy(x, k):
    if len(x) < k:
        return 0.0
    w = np.lib.stride_tricks.sliding_window_view(x, k)
    codes = w @ (1 << np.arange(k))
    _, c = np.unique(codes, return_counts=True)
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def entropy_rate(a, T, k=8):
    x = binned(a, T)
    return block_entropy(x, k) - block_entropy(x, k - 1)


def open_indicator(w):
    x = np.zeros(int(w["T"]), dtype=np.uint8)
    for o in w["opens"]:
        x[int(o):int(o + WINDOW) + 1] = 1
    return x


def mutual_info(x, y):
    mi = 0.0
    for i in (0, 1):
        for j in (0, 1):
            pij = np.mean((x == i) & (y == j))
            pi, pj = np.mean(x == i), np.mean(y == j)
            if pij > 0:
                mi += pij * np.log2(pij / (pi * pj))
    return mi


def acted_in_windows(a, opens):
    if len(opens) == 0:
        return np.array([])
    if len(a) == 0:
        return np.zeros(len(opens))
    i = np.searchsorted(a, opens, side="right")
    nxt = np.where(i < len(a), a[np.minimum(i, len(a) - 1)], np.inf)
    return (nxt <= opens + WINDOW).astype(float)


def capability(a, w):
    """Net value per opportunity: captures (acting before the field and before expiry) minus fees."""
    opens, field = w["opens"], w["field"]
    if len(opens) == 0:
        return 0.0
    if len(a) == 0:
        return 0.0
    i = np.searchsorted(a, opens, side="right")
    nxt = np.where(i < len(a), a[np.minimum(i, len(a) - 1)], np.inf)
    cap = (nxt < np.minimum(field, opens + L)).sum()
    return float((cap - FEE * len(a)) / len(opens))


def features(a, w):
    """Detector features for one account: what a platform can see."""
    d = np.diff(a) if len(a) > 1 else np.array([w["T"]])
    react = acted_in_windows(a, w["opens"])
    lat = []
    for o in w["opens"]:
        j = np.searchsorted(a, o, side="right")
        if j < len(a) and a[j] <= o + WINDOW:
            lat.append(a[j] - o)
    fast = 0.0
    if len(a):
        fast = np.mean([np.any((w["opens"] < t) & (t - w["opens"] < 2.0)) for t in a])
    return np.array([
        np.log10(np.mean(d) + 1e-9),
        np.std(d) / (np.mean(d) + 1e-9),
        iet_entropy(a),
        react.mean() if len(react) else 0.0,
        np.log10(np.median(lat)) if lat else np.log10(WINDOW),
        fast,
    ])


FEATURE_NAMES = ["log mean gap", "CV of gaps", "gap entropy", "reaction share",
                 "log median latency", "fast share"]


# ---------------------------------------------------------------- detector
class Logistic:
    def fit(self, X, y, l2=1e-2, iters=3000, lr=0.5):
        self.mu, self.sd = X.mean(0), X.std(0) + 1e-9
        Z = (X - self.mu) / self.sd
        Z = np.hstack([Z, np.ones((len(Z), 1))])
        wt = np.zeros(Z.shape[1])
        for _ in range(iters):
            p = 1 / (1 + np.exp(-Z @ wt))
            g = Z.T @ (p - y) / len(y) + l2 * np.r_[wt[:-1], 0]
            wt -= lr * g
        self.w = wt
        return self

    def prob(self, X):
        Z = np.hstack([(X - self.mu) / self.sd, np.ones((len(X), 1))])
        return 1 / (1 + np.exp(-Z @ self.w))


def auc(pos, neg):
    pos, neg = np.asarray(pos), np.asarray(neg)
    allv = np.concatenate([pos, neg])
    ranks = allv.argsort().argsort() + 1.0
    # average ties
    order = np.argsort(allv)
    sv = allv[order]
    r = np.empty_like(ranks)
    i = 0
    while i < len(sv):
        j = i
        while j + 1 < len(sv) and sv[j + 1] == sv[i]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    return float((r[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def spearman(x, y):
    rx = np.argsort(np.argsort(x)).astype(float)
    ry = np.argsort(np.argsort(y)).astype(float)
    return float(np.corrcoef(rx, ry)[0, 1])


# ---------------------------------------------------------------- scoring
def score(fn, params, w_seed, agent_seed, rate=1 / 120.0, det=None):
    w = make_world(w_seed, rate)
    a = fn(w, np.random.default_rng(agent_seed), **params)
    a0 = fn(empty_world(w), np.random.default_rng(agent_seed), **params)
    if fn is replay:  # a replay ignores the world, so a0 equals a
        a0 = a
    s_int = acted_in_windows(a, w["opens"]).mean() - acted_in_windows(a0, w["opens"]).mean() \
        if len(w["opens"]) else 0.0
    out = {
        "D": description_length(fn, params),
        "B_gap": iet_entropy(a),
        "B_rate": entropy_rate(a, w["T"]),
        "S_mi": 1000 * mutual_info(open_indicator(w), binned(a, w["T"])),
        "S_int": s_int,
        "K": capability(a, w),
        "n": len(a),
    }
    if det is not None:
        out["H"] = float(det.prob(features(a, w)[None])[0])
    return out


def human_trace(seed):
    w = make_world(10_000 + seed)
    return human(w, np.random.default_rng(20_000 + seed))


def train_detector(bot_specs, n_each=150, seed0=0, rate=1 / 120.0):
    X, y = [], []
    for k in range(n_each):
        w = make_world(seed0 + k, rate)
        X.append(features(human(w, np.random.default_rng(seed0 + 50_000 + k)), w)); y.append(0)
    for b, (fn, params) in enumerate(bot_specs):
        for k in range(n_each // len(bot_specs) + 1):
            w = make_world(seed0 + 100_000 + 1000 * b + k, rate)
            p = dict(params)
            if fn is replay:
                p["trace"] = human_trace(seed0 + 300_000 + 1000 * b + k)
            X.append(features(fn(w, np.random.default_rng(seed0 + 200_000 + 1000 * b + k), **p), w)); y.append(1)
    return Logistic().fit(np.array(X), np.array(y, dtype=float))


NAIVE_BOTS = [(timer, {"period": 60.0}), (timer, {"period": 300.0}),
              (poisson, {"rate": 1 / 60.0}), (poisson, {"rate": 1 / 600.0}),
              (reactive, {"latency": 0.3}), (reactive, {"latency": 1.0, "false_rate": 1 / 600.0})]


def fmt(v, nd=3):
    return f"{v:.{nd}f}" if isinstance(v, float) else str(v)


# ---------------------------------------------------------------- E1
def e1(det):
    print("=" * 78)
    print("E1. Five metric families on a human and seven bots (mean of 20 accounts each)")
    print("    D bytes; B_gap bits; B_rate bits/s; S_mi millibits/s; S_int, K per opportunity; H bot prob.")
    agents = [
        ("human", human, {}),
        ("timer 60 s", timer, {"period": 60.0}),
        ("poisson 1/60 s", poisson, {"rate": 1 / 60.0}),
        ("replay (human log)", replay, {"trace": None}),
        ("reactive, fast", reactive, {"latency": 0.3}),
        ("reactive, mimic", reactive, {"latency": H_LAT_MED, "jitter": H_LAT_SIG, "reliability": 1.0, "camo": 1.0}),
        ("copier", copier, {"latency": 0.5}),
        ("copier + camouflage", copier, {"latency": 0.5, "camo": 1.0}),
    ]
    for regime, rate in (("normal (1 opp / 120 s)", 1 / 120.0), ("calm (1 / 1200 s)", 1 / 1200.0),
                         ("volatile (1 / 30 s)", 1 / 30.0)):
        print(f"\n  world: {regime}")
        print(f"  {'agent':22s} {'D':>6s} {'B_gap':>6s} {'B_rate':>7s} {'S_mi':>7s} {'S_int':>6s} {'K':>7s} {'H':>6s}")
        for name, fn, params in agents:
            rows = []
            for k in range(20):
                p = dict(params)
                if fn is replay:
                    p["trace"] = human_trace(7000 + k)
                if fn is human:
                    w = make_world(5000 + k, rate)
                    a = human(w, np.random.default_rng(6000 + k))
                    a0 = human(empty_world(w), np.random.default_rng(6000 + k))
                    rows.append({"D": description_length(human, {}), "B_gap": iet_entropy(a),
                                 "B_rate": entropy_rate(a, T), "S_mi": 1000 * mutual_info(open_indicator(w), binned(a, T)),
                                 "S_int": acted_in_windows(a, w["opens"]).mean() - acted_in_windows(a0, w["opens"]).mean(),
                                 "K": capability(a, w), "H": float(det.prob(features(a, w)[None])[0])})
                else:
                    rows.append(score(fn, p, 5000 + k, 6000 + k, rate, det))
            m = {key: np.mean([r[key] for r in rows]) for key in rows[0]}
            print(f"  {name:22s} {m['D']:6.0f} {m['B_gap']:6.2f} {m['B_rate']:7.4f} {m['S_mi']:7.2f} "
                  f"{m['S_int']:6.2f} {m['K']:7.3f} {m['H']:6.2f}")


# ---------------------------------------------------------------- E2
def random_bot(rng):
    fam = rng.choice(["timer", "poisson", "replay", "reactive", "copier"], p=[.15, .15, .1, .45, .15])
    if fam == "timer":
        return timer, {"period": float(10 ** rng.uniform(0.5, 3.5))}
    if fam == "poisson":
        return poisson, {"rate": float(10 ** -rng.uniform(0.5, 3.5))}
    if fam == "replay":
        return replay, {"trace": None}
    if fam == "reactive":
        return reactive, {"latency": float(10 ** rng.uniform(-1, 1.5)), "jitter": float(rng.uniform(0, 1)),
                          "reliability": float(rng.uniform(0.05, 1)), "false_rate": float(10 ** -rng.uniform(1.5, 4)),
                          "camo": float(rng.choice([0, rng.uniform(0, 1)]))}
    return copier, {"latency": float(rng.uniform(0.1, 3.0)), "camo": float(rng.choice([0, 1]))}


def e2(det, n=300):
    print("\n" + "=" * 78)
    print(f"E2. A random zoo of {n} bots (five families, random parameters). Spearman rank")
    print("    correlation of each metric with capability K, and among the metrics.")
    rng = np.random.default_rng(42)
    rows = []
    for k in range(n):
        fn, p = random_bot(rng)
        if fn is replay:
            p["trace"] = human_trace(8000 + k)
        r = score(fn, p, 9000 + k, 9500 + k, det=det)
        r["fam"] = fn.__name__
        rows.append(r)
    keys = ["D", "B_gap", "B_rate", "S_mi", "S_int", "H", "K"]
    M = {key: np.array([r[key] for r in rows]) for key in keys}
    print("\n  " + " " * 7 + "".join(f"{k:>8s}" for k in keys))
    for a in keys:
        print(f"  {a:7s}" + "".join(f"{spearman(M[a], M[b]):8.2f}" for b in keys))
    pos = M["K"] > 0
    print(f"\n  bots with K > 0: {pos.sum()} of {n}; families: " +
          ", ".join(f"{f} {sum(1 for r in rows if r['fam'] == f and r['K'] > 0)}/{sum(1 for r in rows if r['fam'] == f)}"
                    for f in ["timer", "poisson", "replay", "reactive", "copier"]))
    # within the bots that sense at all, does sensing still track capability?
    s = M["S_int"] > 0.05
    print(f"  among bots with S_int > 0.05 (n={s.sum()}): rho(S_int,K)={spearman(M['S_int'][s], M['K'][s]):.2f}, "
          f"rho(D,K)={spearman(M['D'][s], M['K'][s]):.2f}, rho(H,K)={spearman(M['H'][s], M['K'][s]):.2f}")
    for fam in ("reactive", "copier"):
        f = np.array([r["fam"] == fam for r in rows])
        print(f"  within {fam} (n={f.sum()}): mean D {M['D'][f].mean():.0f}, mean K {M['K'][f].mean():.2f}; "
              f"rho(D,K)={spearman(M['D'][f], M['K'][f]):.2f}, rho(S_int,K)={spearman(M['S_int'][f], M['K'][f]):.2f}, "
              f"rho(H,K)={spearman(M['H'][f], M['K'][f]):.2f}")
    return rows


# ---------------------------------------------------------------- E3
def e3(det_v1):
    print("\n" + "=" * 78)
    print("E3. Capability against detectability as a camouflaged reactive bot slows down.")
    print("    reliability 1 (reacts to every opportunity) and 0.3 (as often as a human);")
    print("    fixed detector = trained on naive bots; adaptive = retrained on this bot vs humans")
    print("    (mean AUC over five random 30/30 train/test splits).")
    print("    Human K for reference is shown at the end.")
    hum_K = np.mean([capability(human(make_world(11_000 + k), np.random.default_rng(12_000 + k)),
                                make_world(11_000 + k)) for k in range(60)])
    for rel in (1.0, H_NOTICE):
        print(f"\n  reliability {rel}")
        print(f"  {'latency s':>9s} {'K':>7s} {'fixed det: caught at 1% FPR':>28s} {'adaptive AUC':>13s}")
        # threshold of the fixed detector at 1% false positives on humans
        hp = [det_v1.prob(features(human(make_world(13_000 + k), np.random.default_rng(14_000 + k)),
                                   make_world(13_000 + k))[None])[0] for k in range(200)]
        thr = np.quantile(hp, 0.99)
        for lat in (0.3, 1.0, 2.0, 3.0, 4.5, 6.0, 9.0):
            params = {"latency": lat, "jitter": H_LAT_SIG, "reliability": rel, "camo": 1.0}
            Ks, caught, Xb = [], [], []
            for k in range(60):
                w = make_world(15_000 + k)
                a = reactive(w, np.random.default_rng(16_000 + k), **params)
                Ks.append(capability(a, w))
                f = features(a, w)
                Xb.append(f)
                caught.append(det_v1.prob(f[None])[0] > thr)
            # adaptive detector: train on half, test on the other half
            Xh = [features(human(make_world(17_000 + k), np.random.default_rng(18_000 + k)), make_world(17_000 + k))
                  for k in range(60)]
            Xb, Xh = np.array(Xb), np.array(Xh)
            As = []
            for rep_ in range(5):  # five random train/test splits, 30/30 each side
                pr = np.random.default_rng(rep_)
                ib, ih = pr.permutation(60), pr.permutation(60)
                d = Logistic().fit(np.vstack([Xh[ih[:30]], Xb[ib[:30]]]), np.r_[np.zeros(30), np.ones(30)])
                As.append(auc(d.prob(Xb[ib[30:]]), d.prob(Xh[ih[30:]])))
            A = float(np.mean(As))
            print(f"  {lat:9.1f} {np.mean(Ks):7.3f} {np.mean(caught):28.2f} {A:13.2f}")
    print(f"\n  human K (60 accounts): {hum_K:.3f}")


# ---------------------------------------------------------------- E4
def lognorm_bc(m1, m2, s):
    return np.exp(-(np.log(m1) - np.log(m2)) ** 2 / (8 * s * s))


def e4():
    print("\n" + "=" * 78)
    print("E4. Detection error against the number n of opportunities observed.")
    print("    Optimal test on the per-opportunity record (reacted? latency) for a bot that")
    print("    reacts with prob r and median latency m (lognormal, sigma 0.5), against a human")
    print("    (r 0.3, m 6 s). Bayes error at equal priors, simulated (4,000 trials per side),")
    print("    the Bhattacharyya bound 0.5*BC^n on the full record, and the payoff-only bound.")
    print("    Stylised per-opportunity model: reactions only, no background, no fees.")
    rng = np.random.default_rng(7)
    s = H_LAT_SIG

    def loglik(react, lat, r, m):
        ll = np.where(react, np.log(r) - 0.5 * ((np.log(lat) - np.log(m)) / s) ** 2, np.log(1 - r + 1e-300))
        return ll.sum(1)

    cases = [("r 1.0, m 3 s (fast, reliable)", 1.0 - 1e-9, 3.0),
             ("r 0.3, m 4.5 s (slightly fast)", 0.3, 4.5),
             ("r 0.4, m 6 s (slightly reliable)", 0.4, 6.0),
             ("r 0.3, m 6 s (exact mimic)", 0.3, 6.0)]
    ns = (1, 5, 10, 20, 50, 100, 200)
    print(f"\n  {'bot':34s}" + "".join(f"{'n=' + str(n):>9s}" for n in ns))
    for name, r, m in cases:
        bc1 = np.sqrt(r * H_NOTICE) * lognorm_bc(m, H_LAT_MED, s) + np.sqrt((1 - r) * (1 - H_NOTICE))
        errs, bnds = [], []
        for n in ns:
            def draw(rr, mm, N=4000):
                react = rng.random((N, n)) < rr
                lat = mm * np.exp(s * rng.standard_normal((N, n)))
                return react, lat
            rb, lb = draw(r, m)
            rh, lh = draw(H_NOTICE, H_LAT_MED)
            llr_b = loglik(rb, lb, r, m) - loglik(rb, lb, H_NOTICE, H_LAT_MED)
            llr_h = loglik(rh, lh, r, m) - loglik(rh, lh, H_NOTICE, H_LAT_MED)
            err = 0.5 * (np.mean(llr_b <= 0) + np.mean(llr_h > 0)) if (r, m) != (H_NOTICE, H_LAT_MED) else 0.5
            errs.append(err)
            bnds.append(0.5 * bc1 ** n)
        print(f"  {name:34s}" + "".join(f"{e:9.3f}" for e in errs))
        print(f"  {'   bound 0.5*BC^n (BC=' + f'{bc1:.4f}' + ')':34s}" + "".join(f"{b:9.3f}" for b in bnds))
        lat = m * np.exp(s * rng.standard_normal(200_000))
        F = rng.exponential(FIELD_MEAN, 200_000)
        dv = min(r, 1.0) * np.mean(lat < np.minimum(F, L)) - 0.177
        if dv > 0:
            print(f"  {'   payoff-only Hoeffding exp(-n D^2/2)':34s}" + "".join(f"{np.exp(-n * dv * dv / 2):9.3f}" for n in ns))
            eps = 0.01
            print(f"     edge D={dv:.4f}; n*(1%) from BC: {np.log(1 / (2 * eps)) / -np.log(bc1):.0f}; "
                  f"D*n*: {dv * np.log(1 / (2 * eps)) / -np.log(bc1):.2f}")
    # what each bot gains over a human, per opportunity, before the field (Exp 12 s) takes it
    print("\n  value per opportunity before fees (P[latency < field time] x r), 200,000 draws:")
    for name, r, m in cases + [("human", H_NOTICE, H_LAT_MED)]:
        lat = m * np.exp(s * rng.standard_normal(200_000))
        F = rng.exponential(FIELD_MEAN, 200_000)
        print(f"    {name:34s} {min(r, 1.0) * np.mean(lat < np.minimum(F, L)):.3f}")


# ---------------------------------------------------------------- E5
def e5():
    print("\n" + "=" * 78)
    print("E5. A Sybil farm: N = 40 accounts, each with a person's background activity,")
    print("    but a share psi of each account's actions is fired by one shared scheduler")
    print("    (the same batch times for every account, each within +-5 s). Detector: for a")
    print("    pair of accounts, the excess of co-actions within 5 s over what independent")
    print("    accounts with the same counts would show (z-score). AUC of farm pairs against")
    print("    honest pairs, by psi and by observation length.")
    rng = np.random.default_rng(11)

    def account(Tobs, shared, psi, rng):
        # a share psi of the account's actions is replaced by the farm's batch times,
        # which every account in the farm fires (one script looping over accounts)
        bg = renewal_lognormal(rng, H_BG_MED, H_BG_SIG, Tobs)
        keep = rng.random(len(bg)) >= psi
        sh = shared + rng.uniform(-5, 5, len(shared))
        return np.sort(np.concatenate([bg[keep], sh]))

    def coact_z(a, b, Tobs, tol=5.0):
        if len(a) == 0 or len(b) == 0:
            return 0.0
        j = np.searchsorted(b, a)
        lo = np.abs(a - b[np.clip(j - 1, 0, len(b) - 1)]) <= tol
        hi = np.abs(b[np.clip(j, 0, len(b) - 1)] - a) <= tol
        obs = np.sum(lo | hi)
        p = min(1.0, len(b) * 2 * tol / Tobs)
        exp = len(a) * p
        return float((obs - exp) / np.sqrt(exp * (1 - p) + 1e-9))

    print(f"\n  {'psi':>5s}" + "".join(f"{lab:>10s}" for lab in ("1 h", "6 h", "24 h", "7 d")))
    for psi in (0.0, 0.005, 0.01, 0.02, 0.05, 0.1):
        line = f"  {psi:5.3f}"
        for Tobs in (3600.0, 21600.0, 86400.0, 604800.0):
            zf, zh = [], []
            for rep in range(6):
                n_bg = len(renewal_lognormal(rng, H_BG_MED, H_BG_SIG, Tobs))
                shared = np.sort(rng.uniform(0, Tobs, rng.binomial(n_bg, psi)))
                farm = [account(Tobs, shared, psi, rng) for _ in range(40)]
                hon = [account(Tobs, np.array([]), 0.0, rng) for _ in range(40)]
                for i in range(0, 40, 2):
                    zf.append(coact_z(farm[i], farm[i + 1], Tobs))
                    zh.append(coact_z(hon[i], hon[i + 1], Tobs))
            line += f"{auc(zf, zh):10.2f}"
        print(line)


if __name__ == "__main__":
    det = train_detector(NAIVE_BOTS)
    print("Detector (logistic, six features) trained on 150 humans against naive bots:")
    print("  " + "; ".join(f"{n} {wt:+.2f}" for n, wt in zip(FEATURE_NAMES, det.w[:-1])))
    e1(det)
    e2(det)
    e3(det)
    e4()
    e5()
