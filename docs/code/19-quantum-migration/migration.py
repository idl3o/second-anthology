"""
Paper 19, The Quantum Migration: exposure and the cost of migrating, in bytes.

All inputs are stated and sourced in the paper. Nothing here reads the chain.
Run: python3 migration.py > output.txt
"""
UTXOS = 164_079_624          # Blockchain.com via CryptoSlate, 22 Nov 2026
BLOCK_VB = 1_000_000         # 4,000,000 weight units = 1,000,000 virtual bytes
BLOCKS_PER_DAY = 144

# --- Part 1: published estimates of exposed BTC ------------------------------
EST = [
    ("Project Eleven via Chaincode Labs (Jan 2025)", "all exposed public keys", 6_262_905),
    ("Coinbase advisory board (Jun 2026)", "P2PK", 1_700_000),
    ("Coinbase advisory board (Jun 2026)", "address reuse", 5_000_000),
    ("CoinShares (Feb 2026)", "P2PK", 1_600_000),
    ("CoinShares (Feb 2026)", "P2PK in outputs large enough to move markets", 10_200),
    ("Chaincode Labs (May 2025)", "P2TR (key in output)", 146_715),
]

# --- Part 2: virtual bytes to move one UTXO into a new output type -----------
IN_VB = {"P2PKH": 148, "P2WPKH": 68, "P2TR key path": 57.5, "P2PK": 114}
OUT_P2MR_VB = 43     # 8 value + 1 length + 34-byte witness-v2 program
TX_OVERHEAD_VB = 10.5


def days_to_migrate(utxos, vb_per_utxo, share):
    blocks = utxos * vb_per_utxo / (BLOCK_VB * share)
    return blocks / BLOCKS_PER_DAY


# --- Part 3: spending after migration ----------------------------------------
# witness bytes for one spend: signature + public key + 39 bytes of leaf-script and
# control-block overhead, which is what BIP-360 depth-1 adds to a 64-byte signature and
# 32-byte key (135 - 96). No post-quantum opcode exists yet: these are illustrative.
# The non-witness part of an input is 41 bytes.
SCHEMES = [
    ("Schnorr, P2TR key path (today)", 64 + 2, None),
    ("Schnorr, P2MR depth-1 leaf (BIP-360)", 135, None),
    ("Falcon-512 (padded), in a P2MR leaf", 666 + 897+ 39, "FN-DSA draft"),
    ("ML-DSA-44, in a P2MR leaf", 2420 + 1312+ 39, "FIPS 204"),
    ("SLH-DSA limited-use 128 (SP 800-230 draft), P2MR leaf", 3856 + 32+ 39, "SP 800-230 IPD"),
    ("SLH-DSA-SHA2-128s, in a P2MR leaf", 7856 + 32+ 39, "FIPS 205"),
]
NONWIT_IN = 41


def main():
    print("PART 1. Published estimates of exposed BTC (not additive across sources)")
    for src, what, btc in EST:
        print(f"   {src:<46} {what:<46} {btc:>10,} BTC  ({100*btc/20_000_000:5.2f}% of ~20m)")

    print("\nPART 2. Days of block space to move every UTXO once (one input, one P2MR output each)")
    print(f"   UTXO set: {UTXOS:,}")
    for t, v in IN_VB.items():
        per = v + OUT_P2MR_VB + TX_OVERHEAD_VB
        row = "  ".join(f"{int(100*s):>3}%: {days_to_migrate(UTXOS, per, s):6.0f} d"
                        for s in (1.0, 0.5, 0.25, 0.1))
        print(f"   if every UTXO were {t:<14} ({per:6.1f} vB each)   {row}")
    # batched: many inputs to one output, so output and overhead amortise away
    per = IN_VB["P2WPKH"] + 2
    print(f"   batched P2WPKH consolidation (~{per} vB per UTXO):          " +
          "  ".join(f"{int(100*s):>3}%: {days_to_migrate(UTXOS, per, s):6.0f} d" for s in (1.0, 0.5, 0.25, 0.1)))

    print("\nPART 3. Spending after migration: one input")
    base = None
    for name, wit, std in SCHEMES:
        weight = 4 * NONWIT_IN + wit
        vb = weight / 4
        per_block = 4_000_000 // weight
        base = base or per_block
        fee5 = vb * 5
        print(f"   {name:<56} witness {wit:6d} B  {vb:7.1f} vB  "
              f"{per_block:6d} inputs/block ({per_block/base:5.3f}x today)  fee at 5 sat/vB {fee5:7.0f} sat")

    print("\nPART 4. Hourglass-style rate limit on P2PK")
    for btc in (1_700_000, 1_600_000, 17_000):
        blocks = btc / 1.0
        print(f"   {btc:>9,} BTC at 1 BTC per block: {blocks:,.0f} blocks = {blocks/BLOCKS_PER_DAY/365.25:5.1f} years")


if __name__ == "__main__":
    main()
