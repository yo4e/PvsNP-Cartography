"""Search the nine-block construction in additional odd dimensions (fixed planes)."""
from itertools import product
from functools import reduce
from operator import xor
import json
import random


def check(ok):
    if not ok:
        raise ArithmeticError("failed family check")


def search(b, modulus):
    n = 1 << b
    order = n - 1
    exp, log = [], [-1] * n
    v = 1
    for j in range(order):
        check(log[v] == -1)
        exp.append(v)
        log[v] = j
        v <<= 1
        if v >= n:
            v ^= modulus
    check(v == 1)

    def mul(x, y):
        return exp[(log[x] + log[y]) % order] if x and y else 0

    def div(x, y):
        check(y)
        return exp[(log[x] - log[y]) % order] if x else 0

    def power(x, j):
        return exp[(log[x] * j) % order] if x else int(j == 0)

    # The image of the linearized polynomial with kernel {0,1,2,3}.
    bins = {}
    for y in range(n):
        z = reduce(mul, (y ^ u for u in range(4)), 1)
        bins.setdefault(z, []).append(y)
    check(len(bins) == n//4 and all(len(c) == 4 for c in bins.values()))
    image = sorted(bins)
    gen = random.Random(63000 + b)
    counts = dict(draws=0, admissible=0, triples=0)
    for _ in range(200000):
        counts['draws'] += 1
        p, q, s = (gen.choice(image) for _ in range(3))
        u = p ^ q
        if not p or not q or not u or s in (0, p, q, u):
            continue
        # Try the half trace of d/s^2. The e3 check below also rejects
        # the trace-one case, where i^2 + s*i = d has no solution.
        d = div(power(u, 3) ^ mul(power(u, 2) ^ mul(p, q), s)
                ^ mul(u, power(s, 2)) ^ power(s, 3), u)
        z = div(d, power(s, 2))
        i = mul(s, reduce(xor, (power(z, 1 << j) for j in range(0, b, 2))))
        k = i ^ s
        if i not in bins:
            continue
        pieces = (0, p, q, u, s, i, i ^ p, k, k ^ q)
        if len(set(pieces)) != 9:
            continue
        e1 = e2 = e3 = 0
        for x in pieces:
            e3 ^= mul(e2, x)
            e2 ^= mul(e1, x)
            e1 ^= x
        if e3 or not e2:
            continue
        A = {x: div(power(x, 2) ^ mul(e1, x) ^ e2,
                    reduce(mul, (x ^ y for y in pieces if x != y), 1)) for x in pieces}
        if not all(A.values()):
            continue
        counts['admissible'] += 1
        roots = {x: [div(A[x], y) for y in bins[x]] for x in pieces[4:]}
        for l, r in product(roots[i], roots[i ^ p]):
            counts['triples'] += 1
            h = l ^ r
            if h not in roots[s]:
                continue
            t = roots[k][0]
            # Last four values of B cancel its constant, p, and q moments.
            B = {s: h, i: l, i ^ p: r, k: t, k ^ q: h ^ t,
                 0: r ^ t, p: r, q: h ^ t, u: 0}
            flag = sorted(y for x in pieces[:4] for y in bins[x])
            R = {y: div(A[x] ^ mul(y, B[x]), A[0]) for x in pieces for y in bins[x]}
            S = sorted(y for y in R if R[y])
            union = sorted(set(S) | set(flag))
            check(R[0] == 1 and len(union) <= 32 and len(flag) == 16)
            check(all(x ^ y in flag for x in flag for y in flag))
            # Audit every forbidden moment in the whole seed field.
            tests = 0
            for j in range(order):
                if 2 * j.bit_count() - ((j+1) & -(j+1)).bit_length() + 1 < 6:
                    tests += 1
                    check(not reduce(xor, (mul(R[y], power(y, j)) for y in S)))
            return dict(modulus=hex(modulus), search_prefix=counts, pqsi=[p, q, s, i],
                        flag=flag, union=union, values=[R[y] for y in union],
                        forbidden_moments=tests)
    raise ArithmeticError(f"no hit in {b} bits")


if __name__ == '__main__':
    print(json.dumps({b: search(b, f) for b, f in
                      [(9, 0x211), (11, 0x805), (13, 0x201b), (15, 0x8003)]},
                     indent=2, sort_keys=True))
