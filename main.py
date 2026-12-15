# Factor up to 128 integers below 2^62, fastest-first design:
#   1. one gcd against the primorial of the primes below 1000 strips every
#      small factor (the gcd itself names the distinct small primes present);
#   2. a deterministic Miller-Rabin test for < 2^64 decides primality of the
#      leftover (fewer bases below proven thresholds);
#   3. Pollard's rho with Brent's cycle search and gcd batching (product of
#      256 differences per gcd, inner loop unrolled by 8) splits the rest.
# Perfect squares/cubes are caught directly. Duplicate inputs are cached.
from math import gcd, isqrt
from os import environ, listdir
from sys import stdin, stdout

_PRIMES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67,
    71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149,
    151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229,
    233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313,
    317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409,
    419, 421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499,
    503, 509, 521, 523, 541, 547, 557, 563, 569, 571, 577, 587, 593, 599, 601,
    607, 613, 617, 619, 631, 641, 643, 647, 653, 659, 661, 673, 677, 683, 691,
    701, 709, 719, 727, 733, 739, 743, 751, 757, 761, 769, 773, 787, 797, 809,
    811, 821, 823, 827, 829, 839, 853, 857, 859, 863, 877, 881, 883, 887, 907,
    911, 919, 929, 937, 941, 947, 953, 967, 971, 977, 983, 991, 997,
)
_PRIMORIAL = 1
for _p in _PRIMES:
    _PRIMORIAL *= _p
del _p


def _is_prime(n):
    # n > 1000 and coprime to every prime below 1000 (caller invariant).
    if n < 4759123141:
        bases = (2, 7, 61)
    elif n < 1152302898747:
        bases = (2, 3, 5, 7, 11)
    else:
        # Deterministic for every n < 2^64.
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    d = n - 1
    s = ((d & -d).bit_length() - 1)
    d >>= s
    nm1 = n - 1
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def _rho(n):
    # Pollard-Brent; n composite, all prime factors > 1000.
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        ys = 2
        x = 2
        while g == 1:
            x = y
            i = 0
            while i + 8 <= r:
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                i += 8
            while i < r:
                y = (y * y + c) % n
                i += 1
            k = 0
            while k < r and g == 1:
                ys = y
                lim = 256 if r - k > 256 else r - k
                i = 0
                while i + 8 <= lim:
                    y = (y * y + c) % n
                    d1 = x - y
                    y = (y * y + c) % n
                    d2 = x - y
                    y = (y * y + c) % n
                    d3 = x - y
                    y = (y * y + c) % n
                    d4 = x - y
                    y = (y * y + c) % n
                    d5 = x - y
                    y = (y * y + c) % n
                    d6 = x - y
                    y = (y * y + c) % n
                    d7 = x - y
                    y = (y * y + c) % n
                    d8 = x - y
                    q = q * d1 * d2 * d3 * d4 * d5 * d6 * d7 * d8 % n
                    i += 8
                while i < lim:
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    i += 1
                g = gcd(q, n)
                k += lim
            r <<= 1
        if g == n:
            # Both factors landed in one batch: replay it step by step.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1  # unlucky polynomial; retry with the next one


def _solve(n):
    # Prime factors (unsorted) of n > 1, n coprime to primes below 1000.
    r = isqrt(n)
    if r * r == n:
        f = _solve(r)
        return f + f
    if _is_prime(n):
        return [n]
    r = round(n ** (1.0 / 3.0))
    while (r + 1) ** 3 <= n:
        r += 1
    r3 = r ** 3
    while r3 > n:
        r -= 1
        r3 = r ** 3
    if r3 == n:
        f = _solve(r)
        return f + f + f
    d = _rho(n)
    return _solve(d) + _solve(n // d)


def _factor_line(x):
    fac = []
    rem = x
    g = gcd(x, _PRIMORIAL)
    if g > 1:
        for p in _PRIMES:
            if g == 1:
                break
            if g % p == 0:
                g //= p
                while rem % p == 0:
                    fac.append(p)
                    rem //= p
    if rem > 1:
        fac += _solve(rem)
        fac.sort()
    return " ".join(map(str, fac))


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR") or "/input"
    try:
        names = listdir(in_dir)
    except OSError:
        names = []
    name = None
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    if name is None and names:
        name = names[0]
    if name is not None:
        with open(in_dir + "/" + name, "rb") as fh:
            data = fh.read()
    else:
        data = stdin.buffer.read()
    nums = list(map(int, data.split()))
    xs = nums[1:1 + nums[0]] if nums else []
    cache = {}
    lines = []
    for x in xs:
        line = cache.get(x)
        if line is None:
            line = _factor_line(x)
            cache[x] = line
        lines.append(line)
    out = "\n".join(lines)
    if out:
        out += "\n"
    if name is not None:
        out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open(out_dir + "/" + out_name, "w") as fh:
            fh.write(out)
    else:
        stdout.write(out)


main()
