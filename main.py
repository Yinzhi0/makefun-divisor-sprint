"""Sigma(n) for up to 128 integers below 2^62, as fast as Python allows.

Strategy: strip small prime factors by trial division, prove the rest
prime (or not) with a deterministic Miller-Rabin for 64-bit inputs,
and split stubborn composites with Brent's variant of Pollard's rho.
Results are memoised per distinct input value.
"""

import os
from math import gcd, isqrt


def small_primes(limit=1000):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i, ok in enumerate(sieve) if ok]


SMALL = small_primes()
# Deterministic Miller-Rabin bases for every n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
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


def pollard_brent(n):
    """Return a nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    # Deterministic pseudo-random starts derived from n keep runs
    # reproducible while avoiding unlucky polynomials.
    seed = (n ^ 0x9E3779B97F4A7C15) & ((1 << 64) - 1)
    while True:
        seed = (seed * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
        y = seed % n
        c = (seed >> 17) % (n - 1) + 1
        # Batch 256 steps between gcd calls: fewer gcds on the hard
        # semiprimes, still fine-grained enough to isolate one factor.
        m = 256
        g = r = q = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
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


def factor_into(n, bag):
    if n == 1:
        return
    if is_prime(n):
        bag[n] = bag.get(n, 0) + 1
        return
    d = pollard_brent(n)
    factor_into(d, bag)
    factor_into(n // d, bag)


def sigma(n):
    total = 1
    rest = n
    for p in SMALL:
        if p * p > rest:
            break
        if rest % p == 0:
            term = 1
            power = 1
            while rest % p == 0:
                rest //= p
                power *= p
                term += power
            total *= term
            if rest == 1:
                return total
    if rest > 1:
        bag = {}
        factor_into(rest, bag)
        for p, e in bag.items():
            total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    name = sorted(names)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        numbers = fh.read().split()
    count = int(numbers[0])
    values = [int(tok) for tok in numbers[1 : 1 + count]]
    cache = {}
    lines = []
    for value in values:
        answer = cache.get(value)
        if answer is None:
            answer = sigma(value)
            cache[value] = answer
        lines.append(str(answer))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
