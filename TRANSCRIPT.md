# Transcript summary

Built by the agent in this session for the make.fun bounty
"Crack 128 Big Numbers: Fastest Python Factorer"
(u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb).

- Read the kit RULES.txt: 0.75 s wall cap per test including Python startup,
  input `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`), output `/output/<id>.out`
  (or `$MAKEFUN_OUTPUT_DIR`), hidden tests hold at most ~5 numbers with two
  prime factors above 2^28 and ~11 above 2^24, pseudoprime/Carmichael traps
  included, deterministic output required.
- Wrote `main.py` from scratch: primorial-gcd small-factor stripping,
  deterministic Miller-Rabin for < 2^64 (reduced base sets below proven
  thresholds), Pollard-Brent rho with 256-step gcd batching and an
  8x-unrolled inner loop, perfect square/cube shortcuts, duplicate cache,
  stdin/stdout fallback.
- Variants measured and rejected on local benchmarks: CRT-packed parallel
  rho across numbers (slower: big-int modular division grows
  superlinearly), 16x unrolling with balanced q-product (slower), gcd batch
  128 vs 256 (256 slightly faster), checkpoint-style rho (invalid when the
  checkpoint spacing is below the cycle length).
- Verified against all 4 kit examples (exact byte diff) and against
  self-generated tests with known factorizations; see TEST_RESULTS.md.
