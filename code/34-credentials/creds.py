"""Paper 34, Credentials You Carry: investigation script (numpy only).
1. Prop 1: anonymity set left by each disclosure (uniform Poisson model, calibrated against Golle 2006).
2. Prop 2: linkability under batch issuance (reuse collisions; issuer collusion).
3. Prop 3: lending bound for unlinkable age proofs under a per-credential rate limit."""
import numpy as np

print("=" * 72); print("1. Prop 1: anonymity set by disclosure"); print("=" * 72)
# Calibration: US 2000, Golle: {sex, ZIP, full DOB} unique for 63%
us_pop = 281.4e6; zips = 33_000   # ZCTAs in Census 2000 (approx.)
years = 80
V = 2 * zips * 365 * years
lam = us_pop / V
print(f"  US 2000 uniform model: cells {V:.3g}, mean per cell {lam:.3f}, P(unique) = e^-lam = {np.exp(-lam):.0%} (Golle measured 63%; Sweeney 87%)")
# heterogeneity: ZIP sizes lognormal; P(unique) averaged over people
rng = np.random.default_rng(34)
for sig in (0.0, 1.0, 1.5, 2.0):
    z = rng.lognormal(0, sig, zips); z = z / z.sum() * us_pop      # people per ZIP
    lam_z = z / (2 * 365 * years)
    p_unique = (z * np.exp(-lam_z)).sum() / us_pop
    print(f"    ZIP-size dispersion sigma={sig:.1f}: P(unique) = {p_unique:.0%}")
print("  -> uniform model overstates uniqueness; heterogeneity in ZIP size brings it toward Golle's 63%")
# Germany ladder (adults); median anonymity set ~ people per cell
de_adults = 62e6; postcodes = 8_200   # adults aged 18-80 (~62m; all adults ~70m)
ladder = [("over 18 (1 bit)", 1), ("age in years", 63), ("birth year + month", 63 * 12),
          ("full birth date", 63 * 365), ("full birth date + sex", 63 * 365 * 2),
          ("birth date + sex + postcode", 63 * 365 * 2 * postcodes)]
print("  Germany, ~62m adults aged 18-80, uniform model: expected people sharing the disclosed values")
for lab, cells in ladder:
    m = de_adults / cells
    print(f"    {lab:30s}: ~{m:,.1f}   P(unique)={np.exp(-m) if m < 50 else 0:.2f}")

print(); print("=" * 72); print("2. Prop 2: linkability under batch issuance"); print("=" * 72)
print("  If n presentations draw from a batch of B single-use credentials, reusing when exhausted:")
for u_month in (10, 30, 100):
    for B in (10, 30, 50, 100):
        n = u_month
        # strict single use: link only if n > B; with random reuse after exhaustion, expected linkable pairs:
        if n <= B:
            pairs = 0.0
        else:
            # reuse uniformly: extra presentations each share a credential with existing ones
            # expected pairs sharing a credential when n draws spread evenly over B: B*C(n/B,2)
            q, r = divmod(n, B)   # r copies used q+1 times, B-r used q times (integer even reuse)
            pairs = r * (q + 1) * q / 2 + (B - r) * q * (q - 1) / 2
        print(f"    {u_month:3d} presentations/month, batch {B:3d}: linkable pairs to colluding verifiers ~{pairs:,.0f}; fresh batch needed every {B/u_month*30:.0f} days")
print("  Issuer + verifier collusion: issuer knows every credential in the batch -> links all n presentations (batching does not help).")
print("  Secure-element key slots: if each single-use credential needs its own hardware key, B is bounded by slots.")

print(); print("=" * 72); print("3. Prop 3: lending an unlinkable age proof"); print("=" * 72)
for B in (10, 30, 50):
    for use in (2, 5, 10):   # proofs each borrower needs per month
        print(f"    batch {B:3d}/month, borrower needs {use:2d} proofs/month: one adult's batch covers up to {B//use} people in total, holder included")
print("  Binding all of a wallet's keys together stops pooling but links presentations: unlinkability and holder binding trade off.")
