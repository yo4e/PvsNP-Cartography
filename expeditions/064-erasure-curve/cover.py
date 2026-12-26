"""Sextic specialization tests and finite search. Python 3.11+, no dependencies."""
from functools import reduce
from itertools import zip_longest
from operator import xor
import json


def check(ok):
    if not ok:
        raise ArithmeticError("cover check failed")


def trim(p):
    while p and not p[-1]:
        p.pop()
    return p


def plus(*polys):
    return trim([reduce(xor, row) for row in zip_longest(*polys, fillvalue=0)])


class Field:
    """Polynomial basis, low bit constant. Outer polynomial lists are low first."""

    def __init__(self, b, modulus):
        self.b, self.modulus = b, modulus
        self.size = 1 << b

    def mul(self, x, y):
        out = 0
        while y:
            if y & 1:
                out ^= x
            y >>= 1
            x <<= 1
            if x >= self.size:
                x ^= self.modulus
        return out

    def sq(self, x):
        return self.mul(x, x)

    def inv(self, x):
        check(x)
        out = 1
        # Exponent 2^b - 2.
        for _ in range(1, self.b):
            out = self.sq(self.mul(out, x))
        return out

    def evaluate(self, p, x):
        v = 0
        for a in reversed(p):
            v = self.mul(v, x) ^ a
        return v

    def product(self, p, q):
        out = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                out[i+j] ^= self.mul(a, b)
        return trim(out)

    def square(self, p):
        return trim([y for a in p for y in (self.sq(a), 0)])

    def monic(self, p):
        if not p or p[-1] == 1:
            return p
        k = self.inv(p[-1])
        return [self.mul(a, k) for a in p]

    def rem(self, p, mod):
        check(mod[-1] == 1)
        p = p[:]
        while len(p) >= len(mod):
            d, c = len(p) - len(mod), p[-1]
            for i, a in enumerate(mod):
                if a:
                    p[d+i] ^= self.mul(a, c)
            trim(p)
        return p

    def gcd(self, p, q):
        while q:
            p, q = q, self.rem(p, self.monic(q))
        return self.monic(p)

    def frob(self, p, mod):
        for _ in range(self.b):
            p = self.rem(self.square(p), mod)
        return p

    def irreducible(self, p):
        mod = self.monic(p)
        # A reducible degree-n polynomial has an irreducible divisor
        # of some degree j <= n/2, hence a common root with X^(Q^j)+X.
        y = [0, 1]
        for _ in range((len(p)-1)//2):
            y = self.frob(y, mod)
            if self.gcd(mod, plus(y, [0, 1])) != [1]:
                return False
        return len(p) >= 2

    def roots(self, p):
        mod = self.monic(p)
        linear = self.gcd(mod, plus(self.frob([0, 1], mod), [0, 1]))
        return self.split(linear)

    def split(self, p, start=0):
        """Separate rational roots by absolute traces of basis multiples."""
        if len(p) < 2:
            return []
        if len(p) == 2:
            return [p[0]]
        for j in range(start, self.b):
            y = tr = [0, 1 << j]
            for _ in range(self.b - 1):
                y = self.rem(self.square(y), p)
                tr = plus(tr, y)
            g = self.gcd(p, tr)
            if 1 < len(g) < len(p):
                h = self.gcd(p, plus(tr, [1]))
                check(self.product(g, h) == p)
                return self.split(g, j+1) + self.split(h, j+1)
        raise ArithmeticError("failed trace separation")


def field(b):
    base = Field(1, 3)
    for m in range((1 << b) + 1, 2 << b, 2):
        if base.irreducible([(m >> j) & 1 for j in range(b+1)]):
            return Field(b, m)
    raise ArithmeticError("modulus not found")


def sextic(f, x):
    """Construct e as a polynomial in a via T and elementary symmetric sums."""
    w = f.sq(x)
    g = f.mul(w, f.sq(w) ^ 1)
    c = [x ^ f.sq(w), f.sq(w) ^ 1, f.sq(w)]
    d = [w ^ x, g, g]

    def T(y):
        t = f.square(y)
        return plus(f.square(t), f.product(c, t), f.product(d, y))

    p, q, s, k = T([1 ^ w, w]), T([1, w]), T([1]), T([1 ^ x])
    i = plus(s, k)
    e1 = e2 = e3 = []
    for y in (p, q, plus(p, q), s, i, plus(i, p), k, plus(k, q)):
        e3 = plus(e3, f.product(e2, y))
        e2 = plus(e2, f.product(e1, y))
        e1 = plus(e1, y)
    check(len(e3) <= 7)
    return e3


def record(f, x, a):
    m, sq = f.mul, f.sq
    w = sq(x)
    c = x ^ m(sq(w), sq(a) ^ a ^ 1) ^ a
    d = m(m(w, sq(w) ^ 1), sq(a) ^ a) ^ sq(x) ^ x

    def T(y):
        return sq(sq(y)) ^ m(c, sq(y)) ^ m(d, y)

    p, k, s, h = T(1 ^ m(a ^ 1, w)), T(1 ^ x), T(1), T(w)
    check(m(h, sq(h)) ^ m(s, sq(h)) ^ m(h, m(p, s) ^ sq(s) ^ sq(k) ^ m(k, s))
          ^ m(s, sq(s) ^ sq(p)) == 0)
    span = {0}
    for y in (p, k, s, h):
        span.update({u ^ y for u in span})
    if len(span) != 16 or d == 0:
        return None
    roots = sorted(f.roots([d, c, 0, 1]))
    check(all(T(y) == 0 and y for y in roots))
    return dict(b=f.b, modulus=f.modulus, x=x, a=a, c=c, d=d, roots=roots)


def specializations():
    f = field(7)
    check(f.modulus == 131)
    e = sextic(f, 13)
    check(len(e) == 7 and f.irreducible(e))
    out = [dict(b=7, modulus=131, x=13, e=e, irreducible=True)]
    for x, a, count in [(11, 29, 0), (2, 91, 1), (12, 21, 3)]:
        e = sextic(f, x)
        derivative = [e[1], 0, e[3], 0, e[5]]
        check(len(e) == 7 and not f.evaluate(e, a) and f.evaluate(derivative, a))
        row = record(f, x, a)
        check(row is not None)
        # Additional brute-force cubic check on every element.
        cubic = [row['d'], row['c'], 0, 1]
        check(row['roots'] == [y for y in range(128) if not f.evaluate(cubic, y)])
        check(len(row['roots']) == count)
        out.append(dict(**row, e=e, derivative=f.evaluate(derivative, a)))
    return out


def search(b):
    f = field(b)
    for x in range(2, f.size):
        e = sextic(f, x)
        if len(e) != 7:
            continue
        for a in f.roots(e):
            row = record(f, x, a)
            if row and len(row['roots']) == 3:
                return row
    raise ArithmeticError("no finite point found")


if __name__ == "__main__":
    results = dict(specializations=specializations(), finite=[search(b) for b in range(7, 34)])
    print(json.dumps(results, indent=2))
