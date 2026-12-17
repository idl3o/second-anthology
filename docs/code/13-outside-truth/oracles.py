"""
Paper 13, The Problem of Outside Truth.

Part 1: tally a catalogue of oracle failures by which assumption broke.
Part 2: a constant-product manipulation model: what it costs to move a
        price by a factor k, and the largest borrow cap an asset can carry
        before some manipulation is profitable.

Amounts are as reported by the sources cited in the paper (USD millions,
nominal, at the time). "Measure" says what the amount is: they are not
all the same kind of number, so totals are shown per measure.
Run: python3 oracles.py > output.txt
"""
import math

# id, date, name, assumption broken, measure, amount ($m), note
CAT = [
    ("I1", "2019-06", "Synthetix sKRW", "A source error", "reversed", 0.0,
     "one of two APIs reported KRW 1000x; >$1bn notional profit reversed by the bot owner"),
    ("I2", "2020-02", "bZx (second attack)", "B market moved", "net taken", 0.645,
     "sUSD pushed above $2 on Kyber/Uniswap with a flash loan"),
    ("I3", "2020-10", "Harvest Finance", "B market moved", "net taken", 31.3,
     "$33.8m drained via Curve Y pool, $2.5m returned"),
    ("I4", "2020-11", "Compound DAI", "A one venue for the market", "liquidated", 88.4,
     "DAI ~30% above par on Coinbase Pro, the oracle's source"),
    ("I5", "2021-10", "Cream Finance", "B value moved", "net taken", 130.0,
     "yUSD price per share doubled by a direct transfer to the vault"),
    ("I6", "2022-04", "Inverse Finance", "B market moved", "net taken", 15.6,
     "INV TWAP on a thin SushiSwap pool pushed to ~$20,926"),
    ("I7", "2022-05", "Venus (LUNA)", "C pipeline", "net taken", 11.0,
     "feed held at its ~$0.10 floor while LUNA traded ~$0.01"),
    ("I8", "2022-10", "Mango Markets", "B market moved", "net taken", 47.0,
     "MNGO pumped on thin venues; $112.2m borrowed, $67m returned under a DAO vote"),
    ("I9", "2025-03", "Polymarket / UMA vote", "D reporters", "market size", 7.0,
     "token-holder vote resolved 'yes' before any agreement"),
    ("I10", "2025-04", "KiloEx", "C pipeline", "returned", 7.5,
     "price setter callable by anyone through a trusted forwarder"),
    ("I11", "2025-10", "Binance (USDe, wBETH, BNSOL)", "A one venue for the market", "compensated", 283.0,
     "collateral priced on Binance's own book; USDe < $0.66 there only"),
    ("I12", "2026-02", "Moonwell (cbETH)", "C pipeline", "bad debt", 1.78,
     "cbETH priced at ~$1.12: ETH/USD multiplication missing"),
    ("I13", "2026-07", "Bonzo Lend (Supra)", "C pipeline", "net taken", 9.0,
     "verifier accepted a price with a zeroed signature"),
    ("I14", "2026-08", "Moonwell (MAMO)", "B market moved", "net taken", 8.7,
     "price of thinly traded MAMO collateral inflated and borrowed against"),
    ("I15", "2026-08", "Tectonic", "B market moved", "net taken", 6.3,
     "TONIC ~100x in 20 min; ~$75m gross, ~$68.7m reversed by a Cronos rollback"),
    ("I16", "2025-09", "Battering RAM (research)", "E hardware", "none", 0.0,
     "$50 memory interposer reads SGX enclave plaintext; no loss recorded"),
]


def part1():
    print("PART 1. Catalogue of oracle failures, by assumption broken\n")
    print(f"{'id':<4} {'date':<8} {'case':<30} {'assumption':<28} {'measure':<12} {'$m':>7}")
    for r in CAT:
        print(f"{r[0]:<4} {r[1]:<8} {r[2]:<30} {r[3]:<28} {r[4]:<12} {r[5]:>7.2f}")
    print()
    cats = sorted({r[3] for r in CAT})
    for c in cats:
        rows = [r for r in CAT if r[3] == c]
        by = {}
        for r in rows:
            by[r[4]] = by.get(r[4], 0) + r[5]
        s = ", ".join(f"{m} {v:.1f}" for m, v in sorted(by.items()))
        print(f"{c:<28} cases {len(rows):2d}   amounts by measure ($m): {s}")
    taken = {}
    for r in CAT:
        if r[4] == "net taken":
            taken[r[3]] = taken.get(r[3], 0) + r[5]
    tot = sum(taken.values())
    print(f"\n'Net taken' only (same measure): total ${tot:.1f}m")
    for c, v in sorted(taken.items()):
        print(f"   {c:<28} ${v:6.1f}m  ({100*v/tot:4.1f}%)")
    ab = [r for r in CAT if r[3][0] in "AB"]
    print(f"\nCases where a market price or manipulable on-chain value was taken as the truth (A or B): {len(ab)} of {len(CAT)}")


# ---------------------------------------------------------------- part 2
def cost_to_move(y, k):
    """
    Constant-product pool with y dollars of the quote asset (and equal value
    of the token). Buying the token until its price is k times higher costs
    y*(sqrt(k)-1) dollars and yields tokens worth y*(1-1/sqrt(k)) at the old
    price. If the attacker later sells at the old price, the round-trip loss is
    y*(sqrt(k) + 1/sqrt(k) - 2). This is the attacker's cost of moving the price.
    """
    r = math.sqrt(k)
    return y * (r + 1 / r - 2)


def cost_atomic(y, k, f=0.003):
    """
    If the attacker buys and sells back in the same pool inside one transaction,
    the purchase is recovered except for fees: roughly f on the way in and f on
    the way out, on about y*(sqrt(k)-1) of value each way.
    """
    return 2 * f * y * (math.sqrt(k) - 1)


def best_attack(y, cap, ltv, cost=None):
    cost = cost or cost_to_move
    """
    The protocol lets anyone borrow up to `cap` dollars against the token, at
    loan-to-value `ltv`, using the pool's spot price. The attacker posts
    collateral worth V at the fair price, pumps the price by k so that
    ltv*k*V = cap, borrows cap, and walks away. Profit = cap - V - cost.
    Returns (profit, k) maximised over k on a grid.
    """
    best = (-1e18, None)
    k = 1.01
    while k < 1e8:
        V = cap / (ltv * k)
        p = cap - V - cost(y, k)
        if p > best[0]:
            best = (p, k)
        k *= 1.02
    return best


def safe_cap(y, ltv, cost=None):
    """Largest borrow cap with no profitable attack (bisection)."""
    lo, hi = 0.0, 100 * y
    for _ in range(60):
        mid = (lo + hi) / 2
        if best_attack(y, mid, ltv, cost)[0] > 0:
            hi = mid
        else:
            lo = mid
    return lo


def part2():
    print("\nPART 2. Manipulating a constant-product price source\n")
    y = 1.0
    print("Cost to multiply the price by k, per $1 of quote-side depth:")
    for k in (1.1, 1.5, 2, 5, 10, 100):
        print(f"   k={k:>6}: cost ${cost_to_move(y, k):.3f} per $1 of depth "
              f"(buy ${y*(math.sqrt(k)-1):.3f}, recover ${y*(1-1/math.sqrt(k)):.3f})")
    print("\nWithout a cap: borrowing power ltv*k*V grows like k, cost like sqrt(k).")
    for ltv in (0.5, 0.75):
        for V in (0.1, 1.0):
            # smallest k at which ltv*k*V - V - cost > 0, no cap
            k, found = 1.01, None
            while k < 1e8:
                if ltv * k * V - V - cost_to_move(y, k) > 0:
                    found = k
                    break
                k *= 1.01
            print(f"   ltv {ltv:.2f}, collateral ${V:.1f} per $1 depth: profitable from k ~ {found:.1f}")
    print("\nLargest borrow cap with no profitable attack, as a multiple of quote-side depth:")
    for ltv in (0.5, 0.65, 0.75, 0.9):
        c = safe_cap(y, ltv)
        p, k = best_attack(y, c * 1.05, ltv)
        print(f"   ltv {ltv:.2f}: cap <= {c:.3f} x depth  (5% above it, best attack pumps k ~ {k:.2f})")
    print("\nSame, if the attacker unwinds in the same pool within one transaction (0.30% fee each way):")
    for ltv in (0.5, 0.65, 0.75, 0.9):
        c = safe_cap(y, ltv, cost_atomic)
        print(f"   ltv {ltv:.2f}: cap <= {c:.4f} x depth")


if __name__ == "__main__":
    part1()
    part2()
