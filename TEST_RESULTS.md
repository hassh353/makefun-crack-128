# Test results

Local machine: Python 3.12.3 (grader uses 3.13), shared CPU; times are
whole-process wall time including interpreter startup (null program
`python3 -P -s -c pass`: min 25.5 ms). Cap per test: 750 ms.

## Kit examples (exact diff vs reference, 7 runs each)

| case | result | min | median |
|---|---|---|---|
| ex1-brief | PASS (byte-identical) | 43.6 ms | 45.0 ms |
| ex2-edges | PASS (byte-identical) | 79.4 ms | 82.1 ms |
| p1-practice | PASS (byte-identical) | 82.5 ms | 85.7 ms |
| p2-full | PASS (byte-identical) | 74.4 ms | 77.5 ms |

Run via `MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR` pointing at a temp dir
holding the example `.in`; stdin fallback also checked on ex1-brief
(output `2 2 2 3 3 5` / `999999937` / `1000000007 1000000009`).

## Self-generated benchmarks (known factorizations, output verified exactly)

- **Realistic hard 128** (seed 42): 5 semiprimes ~2^31 x 2^31, 11
  semiprimes ~2^27 x 2^35, 112 mixed (smooth numbers, large primes up to
  2^62, small-prime x large-prime, triple mid-size primes, prime squares,
  small factors x large prime), shuffled. PASS, min 281.0 ms /
  median 289.0 ms over 5 runs — well under the 750 ms cap.
- **128 semiprimes ~2^31 x 2^31** (far beyond the hidden-test mix):
  PASS, 2868.1 ms for the single run (~22 ms per hardest number).
- **Fuzz 2..1999** against brute-force factorization: PASS (37.0 ms;
  N exceeds the spec's 128, logic check only).

## Revision 2026-12-15 (cube-root cache in `_solve`)

`r ** 3` was computed twice in a row (the `while r ** 3 > n` guard and
the following `if r ** 3 == n`); it is now cached in `r3` and refreshed
only when `r` decrements — same `r`, same comparisons, one exponentiation
saved per non-square composite. Re-ran all 4 kit examples via stdin
(7 runs each, byte-identical diff vs reference): ex1-brief PASS
min 42.4 ms / median 44.2 ms, ex2-edges PASS 79.0 / 81.3 ms,
p1-practice PASS 82.9 / 87.5 ms, p2-full PASS 73.7 / 76.6 ms
(pre-edit same-session baseline: 42.7/44.9, 79.3/80.8, 82.7/85.5,
73.3/76.4 ms — differences within run-to-run noise, no measured
speedup claimed). Perfect-cube sanity via stdin also PASS:
1009^3, 1000003^3, 999983^3 each returned their prime thrice.
