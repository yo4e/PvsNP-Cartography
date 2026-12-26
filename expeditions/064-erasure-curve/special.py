"""Audit the geometric inputs from evaluations alone, over GF(128)."""
import json
from itertools import combinations
from pathlib import Path
from functools import reduce
from operator import xor

E = range(128)


def require(ok):
    if not ok:
        raise ArithmeticError("bad curve input")


def product(*args):
    value = 1
    for x in args:
        p = reduce(xor, (value << i for i in range(7) if (x >> i) & 1), 0)
        # X^7 = X+1.
        for j in range(12, 6, -1):
            if (p >> j) & 1:
                p ^= 131 << (j-7)
        value = p
    return value


def power(x, n):
    return product(*([x]*n))


def polynomial(f, x):
    total = 0
    for c in reversed(f):
        total = c ^ product(total, x)
    return total


def parameters(x, a):
    w = product(x, x)
    u = 1 ^ product(w, a ^ 1)
    z = 1 ^ product(w, a)
    c = x ^ product(w, w, product(a, a) ^ a ^ 1) ^ a
    d = product(w, product(w, w) ^ 1, product(a, a) ^ a) ^ product(x, x ^ 1)

    def T(y):
        return polynomial([0, d, c, 0, 1], y)

    p, q, s, i, k = map(T, (u, z, 1, x, x ^ 1))
    require(k == s ^ i and p ^ q == T(w))
    labels = [0, p, q, p ^ q, s, i, i ^ p, k, k ^ q]
    e = reduce(xor, (product(*triple) for triple in combinations(labels, 3)))
    return e, c, d, [p, q, s, i]


def rank(columns):
    pivots = {}
    for v in columns:
        v = list(v)
        for i, col in pivots.items():
            v = [a ^ product(v[i], b) for a, b in zip(v, col)]
        if any(v):
            j = next(i for i, a in enumerate(v) if a)
            inv = power(v[j], 126)
            pivots[j] = [product(inv, a) for a in v]
    return len(pivots)


def frobenius(f):
    # Columns A^(128i) mod f, obtained by repeated multiplication by A.
    top = power(f[-1], 126)
    v = [1] + [0]*5
    cols = []
    for i in range(6):
        cols.append(v)
        for _ in E:
            quotient = product(v[-1], top)
            v = [x ^ product(quotient, y) for x, y in zip([0] + v[:-1], f)]
    return rank(cols), rank([[x ^ int(i == j) for i, x in enumerate(v)]
                             for j, v in enumerate(cols)])


def main():
    require(all(product(power(a, 126), a) == 1 for a in E if a))
    rows = json.loads(Path('cover.json').read_text())['specializations']
    require([r['x'] for r in rows] == [13, 11, 2, 12])
    output = []
    for row in rows:
        x, f = row['x'], row['e']
        require(row['modulus'] == 131 and row['b'] == 7 and len(f) == 7 and f[-1])
        table = [parameters(x, a) for a in E]
        require(all(polynomial(f, a) == table[a][0] for a in E))
        if x == 13:
            u, v = frobenius(f)
            require((u, v) == (6, 5) and row['irreducible'])
            output.append(dict(x=x, rank=u, difference_rank=v))
            continue
        a = {11: 29, 2: 91, 12: 21}[x]
        e, c, d, basis = table[a]
        require(row['a'] == a and row['d'] == d and row['c'] == c and d and not e)
        der = reduce(xor, (product(f[i], power(a, i-1)) for i in (1, 3, 5)))
        require(der == row['derivative'] != 0)
        span = {0}
        for y in basis:
            span |= {y ^ z for z in span}
        require(len(span) == 16)
        roots = [t for t in E if product(t, t, t) ^ product(c, t) == d]
        require(roots == row['roots'] and len(roots) == {11: 0, 2: 1, 12: 3}[x])
        output.append(dict(x=x, a=a, roots=roots, derivative=der, basis=basis))
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
