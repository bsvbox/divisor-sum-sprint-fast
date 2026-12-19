import os
from math import gcd, isqrt

SMALL = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293,307,311,313,317,331,337,347,349,353,359,367,373,379,383,389,397,401,409,419,421,431,433,439,443,449,457,461,463,467,479,487,491,499,503,509,521,523,541,547,557,563,569,571,577,587,593,599,601,607,613,617,619,631,641,643,647,653,659,661,673,677,683,691,701,709,719,727,733,739,743,751,757,761,769,773,787,797,809,811,821,823,827,829,839,853,857,859,863,877,881,883,887,907,911,919,929,937,941,947,953,967,971,977,983,991,997)
BASES = (2,325,9375,28178,450775,9780504,1795265022)

def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
        if p * p > n:
            return True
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

def pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        m = 256
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1

def sigma(n):
    result = 1
    stack = [n]
    factors = {}
    while stack:
        x = stack.pop()
        if x == 1:
            continue
        # strip small factors first
        stripped = False
        for p in SMALL:
            if p * p > x:
                break
            if x % p == 0:
                e = 0
                while x % p == 0:
                    x //= p
                    e += 1
                factors[p] = factors.get(p, 0) + e
                stripped = True
        if x == 1:
            continue
        if is_prime(x):
            factors[x] = factors.get(x, 0) + 1
            continue
        r = isqrt(x)
        if r * r == x:
            stack.append(r)
            stack.append(r)
            continue
        d = pollard(x)
        stack.append(d)
        stack.append(x // d)
    for p, e in factors.items():
        result *= (pow(p, e + 1) - 1) // (p - 1)
    return result

def main():
    inp = os.listdir('/input')[0]
    with open('/input/' + inp, 'rb') as f:
        data = f.read().split()
    nums = list(map(int, data[1:]))
    cache = {}
    out = []
    for x in nums:
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        out.append(str(v))
    with open('/output/' + inp[:-3] + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')

main()
