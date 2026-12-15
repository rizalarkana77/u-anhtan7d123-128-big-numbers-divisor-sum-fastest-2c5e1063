# SPDX-License-Identifier: MIT
"""Sum of positive divisors sigma(X) for up to 128 integers below 2^62.

Factorisation: trial division by all primes below 1000, deterministic
Miller-Rabin for 64-bit integers, and Pollard's rho with Brent's cycle
search (batched gcd) for the hard composite remainder. Results are
cached per distinct X, so repeated inputs are free.
"""
import os
from math import gcd
from random import Random

# Primes below 1000, sieved once at start-up (168 primes, microseconds).
_sieve = bytearray(b"\x01") * 1000
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * len(_sieve[_i * _i :: _i])
SMALL = [i for i in range(2, 1000) if _sieve[i]]

# Deterministic Miller-Rabin bases for n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
_rng = Random(0x5EED)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """One nontrivial factor of composite n (Brent + batched gcd)."""
    if n % 2 == 0:
        return 2
    while True:
        y = _rng.randrange(1, n)
        c = _rng.randrange(1, n)
        m, g, r = 128, 1, 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    fac = {}
    n = x
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            fac[p] = fac.get(p, 0) + 1
            n //= p
        if n == 1:
            break
    if n > 1:
        factor(n, fac)
    total = 1
    for p, e in fac.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    names = os.listdir("/input")
    src = "/input/" + names[0]
    with open(src, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    count, xs = nums[0], nums[1 : 1 + nums[0]]
    cache = {}
    lines = []
    for x in xs:
        v = cache.get(x)
        if v is None:
            v = cache[x] = sigma(x)
        lines.append(str(v))
    os.makedirs("/output", exist_ok=True)
    out = "/output/" + names[0].rsplit(".", 1)[0] + ".out"
    with open(out, "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
