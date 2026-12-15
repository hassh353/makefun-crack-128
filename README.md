# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/hassh353/makefun-crack-128/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/hassh353/makefun-crack-128/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Factors up to 128 integers (each below 2^62) into primes, in non-decreasing
order with multiplicity, as fast as possible in pure Python 3.13 stdlib.

## Algorithm

1. **Small factors in one gcd.** A single `gcd(x, P)` against the primorial
   `P` of the primes below 1000 reveals exactly which small primes divide
   `x`; they are divided out with multiplicity. A large prime costs one gcd
   instead of 168 trial divisions.
2. **Deterministic Miller-Rabin** for the leftover, using the 7-base set
   proven for all `n < 2^64` (fewer bases below proven thresholds), so
   strong pseudoprimes and Carmichael numbers are judged correctly.
3. **Pollard's rho with Brent's cycle search** splits composite leftovers:
   differences are accumulated into a product and one gcd is taken per 256
   steps, the inner loop is unrolled by 8, and a batch that catches both
   factors is replayed step by step. Perfect squares and cubes are caught
   directly with `isqrt` / integer-corrected cube root. Duplicate inputs
   are answered from a cache. The polynomial and start point are fixed, so
   repeated runs write identical bytes.

## Run

The grader runs `python3 -P -s main.py`; the program reads the single file
in `$MAKEFUN_INPUT_DIR` (fallback `/input`) and writes the matching `.out`
file to `$MAKEFUN_OUTPUT_DIR` (fallback `/output`). With no input file it
falls back to stdin/stdout for local testing:

```sh
printf '3\n360\n999999937\n1000000016000000063\n' | python3 -P -s main.py
```
