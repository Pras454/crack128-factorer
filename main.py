import os
from math import gcd, isqrt


def _primes(limit):
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i:limit:i] = b"\x00" * ((limit - 1 - i * i) // i + 1)
    return [i for i in range(limit) if sieve[i]]


_SMALL = _primes(1000)
# Product of the primes below 1000: one gcd strips every small factor,
# far cheaper in C than 168 Python-level trial divisions per number.
_PRIMORIAL = 1
for _p in _SMALL:
    _PRIMORIAL *= _p

# Deterministic Miller-Rabin base sets by size. The seven-base set decides
# every n < 2^64; smaller n need fewer bases (smallest strong pseudoprimes
# to the first prime bases bound each tier).
_BASES_BIG = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _is_prime(n):
    # Caller guarantees n has no prime factor below 1000, or n is tiny.
    if n < 1000000:
        return n >= 2 and gcd(n, _PRIMORIAL) == 1 or n in _SMALL_SET
    if n < 25326001:
        bases = (2, 3, 5)
    elif n < 3215031751:
        bases = (2, 3, 5, 7)
    else:
        bases = _BASES_BIG
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


_SMALL_SET = frozenset(_SMALL)


def _brent(n, c):
    # Pollard rho with Brent cycle search; differences accumulate into q
    # and one gcd per 32 steps finds the factor.
    y = 2
    g = 1
    r = 1
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            lim = 32 if 32 < r - k else r - k
            q = 1
            for _ in range(lim):
                y = (y * y + c) % n
                q *= x - y
            g = gcd(q, n)
            k += 32
        r <<= 1
    if g == n:
        g = 1
        while g == 1:
            ys = (ys * ys + c) % n
            g = gcd(x - ys, n)
    return g


def _split(n, out):
    if n == 1:
        return
    if _is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        _split(r, out)
        _split(r, out)
        return
    c = 1
    d = _brent(n, c)
    while d == n:
        c += 1
        d = _brent(n, c)
    _split(d, out)
    _split(n // d, out)


def factor(n):
    out = []
    g = gcd(n, _PRIMORIAL)
    if g > 1:
        for p in _SMALL:
            if g == 1:
                break
            if g % p == 0:
                g //= p
                while n % p == 0:
                    out.append(p)
                    n //= p
        if n == 1:
            return out
    if n > 1:
        _split(n, out)
    out.sort()
    return out


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    nums = [int(tok) for tok in data[1:]]
    cache = {}
    lines = []
    for x in nums:
        line = cache.get(x)
        if line is None:
            line = " ".join(map(str, factor(x)))
            cache[x] = line
        lines.append(line)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_name = name.rsplit(".", 1)[0] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
