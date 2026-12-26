"""Finite specialization tests. Run with python3 [-O] residue.py."""
import json

MOD = 131  # X^7+X+1; bit j represents X^j.
E = range(128)


def require(test):
    if not test:
        raise ValueError("certificate failed")


def rem(a, b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def mul(a, b):
    raw = 0
    for j in range(7):
        if (a >> j) & 1:
            raw ^= b << j
    return rem(raw, MOD)


def sq(a):
    return mul(a, a)


def prod(items):
    ans = 1
    for x in items:
        ans = mul(ans, x)
    return ans


def check(z):
    w = [0, z, sq(z), z ^ sq(z)]
    require(len(set(w)) == 4)

    def T(y):
        return prod(y ^ a for a in w)

    c = sq(z) ^ mul(z, sq(z)) ^ sq(sq(z))
    d = prod(w[1:])
    require(d and all(T(y) == sq(sq(y)) ^ mul(c, sq(y)) ^ mul(d, y)
                      for y in E))
    v = mul(z, sq(z))
    p, k = T(1), T(v)
    D = sq(v) ^ v ^ 1 ^ c
    require(D != 0)
    t, = [a for a in E if mul(a, D) == p]
    s = T(t)
    B = mul(p, s) ^ sq(s) ^ sq(k) ^ mul(s, k)
    C = mul(s, sq(p ^ s))

    def g(h):
        return mul(h ^ s, sq(h)) ^ mul(B, h) ^ C

    roots = [h for h in E if g(h) == 0]
    derivative = [sq(h) ^ B for h in roots]
    require(all(derivative))
    lambdas = [sq(b) ^ mul(a, b) for a, b in zip(w[1:], w[2:] + w[1:2])]
    require(all(lambdas))
    misses = []
    for a, lam in zip(w[1:], lambdas):
        def first(y):
            return sq(y) ^ mul(a, y)

        def second(r):
            return sq(r) ^ mul(lam, r)

        require(all(second(first(y)) == T(y) for y in E))
        image = {second(r) for r in E}
        misses.append([h for h in roots if h not in image])
    ys = [y for y in E if g(T(y)) == 0]
    if z == 2:
        require(not roots)
    if z == 3:
        require(roots == [23, 88, 99] and all(misses))
    if z == 12:
        h = T(53)
        require(g(h) == 0 and mul(d, sq(h) ^ B))
        span = {0}
        for a in [p, k, s, h]:
            span = span | {b ^ a for b in span}
        require(len(span) == 16)
        q, i = h ^ p, s ^ k
        labels = [0, p, q, h, s, i, i ^ p, k, k ^ q]
        require(len(set(labels)) == 9)
        e1 = e2 = e3 = 0
        for a in labels:
            e3 ^= mul(e2, a)
            e2 ^= mul(e1, a)
            e1 ^= a
        numerators = [sq(a) ^ mul(e1, a) ^ e2 for a in labels]
        require(e3 == 0 and all(numerators))
        print(json.dumps(dict(z=z, y=53, h=h, derivative=mul(d, sq(h) ^ B),
                              span=sorted(span), labels=labels, e=[e1, e2, e3],
                              numerators=numerators), sort_keys=True))
    return dict(z=z, w=w[1:], c=c, d=d, v=v, p=p, k=k, D=D, t=t, s=s, B=B,
                C=C, roots=roots, derivative=derivative, lambdas=lambdas,
                misses=misses, ys=ys)


if __name__ == "__main__":
    require(all(rem(MOD, f) for f in range(2, 16)))
    for z in (2, 3, 12):
        print(json.dumps(check(z), sort_keys=True))
