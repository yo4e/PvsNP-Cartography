"""Direct tests for Expedition 062. Python 3.10+ standard library, deterministic.
The polynomial moduli and additive ANF method follow Expedition 061.
All comparisons are active under python -O.
"""
from collections import Counter
from itertools import combinations
from math import prod
import json


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


class Field:
    def __init__(self, b):
        self.b = b
        self.mod = {6: 67, 7: 131, 8: 283, 10: 1033, 12: 4105, 16: 65579}[b]
        self.q = 1 << b
        self.n = self.q - 1
        for g in range(2, self.q):
            p = [1]
            for _ in range(self.n):
                p.append(self.raw(p[-1], g))
                if p[-1] == 1:
                    break
            if len(p) == self.q and p[-1] == 1:
                break
        check(set(p[:-1]) == set(range(1, self.q)), "generator")
        self.p, self.g = p[:-1], g
        self.log = [0] * self.q
        for i, v in enumerate(self.p):
            self.log[v] = i

    def raw(self, x, y):
        out = 0
        while y:
            if y & 1:
                out ^= x
            y >>= 1
            x <<= 1
            if x >= self.q:
                x ^= self.mod
        return out

    def mul(self, x, y):
        return self.p[(self.log[x] + self.log[y]) % self.n] if x and y else 0

    def power(self, x, e):
        return self.p[(self.log[x]*e) % self.n] if x else int(e == 0)

    def tr(self, x):
        v = 0
        for _ in range(self.b):
            v ^= x
            x = self.mul(x, x)
        check(v in (0, 1), "trace")
        return v


def degree(table):
    data = list(table)
    for i in range(len(data).bit_length()-1):
        for j in range(len(data)):
            if j & (1 << i):
                data[j] ^= data[j ^ (1 << i)]
    return max((i.bit_count() for i, u in enumerate(data) if u), default=-1)


def vanisher(f, roots):
    data = [1]
    for z in roots:
        data = [f.mul(a, z) ^ b for a, b in zip(data+[0], [0]+data)]
    return data


def scalar_check(f, a, S):
    q, b = f.q, f.b
    s, M, A = b-2*a-1, 1 << (2*a+1), 1 << a
    check(0 in S and len(S) == M-A, "pin or count")
    # Expansion of the sum of single-point indicators.
    ps = [0]*(q-1)
    for x in S:
        u = 1
        for j in range(q-1):
            ps[j] ^= u
            u = f.mul(u, x)
    active = [q-1-j for j, v in enumerate(ps) if v]
    D = max(a*e.bit_count() + (e & -e).bit_length()-2 for e in active)
    check(max(active) == q-M+A and D == a*(s+2)-1, "weighted spectrum")
    check(degree([int(x in S) for x in range(q)]) == s+1, "seed ANF")
    P = vanisher(f, sorted(S))
    check(P[1] == ps[M-A-1] and not any(P[3::2]), "constant derivative")
    check(not any(P[M-A-M//2+1:-1]), "vanisher gap")
    for u in range(1, q):
        check(2*len(S)-sum((x ^ u) in S for x in S) >= M+2, "period bound")
    if s >= 2:
        check(q-2*M in active, "indicator term")
        r = a + 1
        for outer in range(2, r):
            actual = max(outer*e.bit_count()+(e & -e).bit_length()-2 for e in active)
            expected = max(outer*(s+1)+r-2, outer*(s-1)+2*r-1)
            check(actual == expected, "wider split")
    return D


def paired(f, coeff):
    def value(x):
        v = 0
        for i, c in enumerate(coeff, 1):
            v ^= f.mul(c, f.power(x, 1 << i))
            v ^= f.power(f.mul(c, x), 1 << (f.b-i))
        return v
    return [value(x) for x in range(f.q)]


def construct(f, a, coeff, L):
    r = a+1
    M = 1 << (2*a+1)
    K = {x for x, v in enumerate(L) if not v}
    check(len(K) == 2*M and coeff[-1], "radical")
    Q = {}
    for i, c in enumerate(coeff, 1):
        for k in range(r-i, r):
            e = (1 + (1 << i)) << k
            Q[e] = Q.get(e, 0) ^ f.power(c, 1 << k)
    # Compare as ordinary polynomials, even in the s=1 boundary case.
    lhs = Counter(Q)
    for e, c in Q.items():
        lhs[2*e] ^= f.mul(c, c)
    T = vanisher(f, sorted(K))
    lead = f.power(coeff[-1], 1 << r)
    rhs = {e+(1 << r): f.mul(lead, c) for e, c in enumerate(T) if c}
    check({i: c for i, c in lhs.items() if c} == rhs, "formal identity")
    S = set()
    for x in K:
        v = 0
        for e, c in Q.items():
            v ^= f.mul(c, f.power(x, e))
        check(v in (0, 1), "quadratic must be Boolean on K")
        if not v:
            S.add(x)
    return frozenset(S), scalar_check(f, a, S)


def grow(f, a, reverse):
    r = a+1
    if f.b == 2*r:
        return [0]*(r-1)+[1], [0]*f.q, []
    L = paired(f, [1])
    choices = []
    for k in range(1, r):
        K = [x for x, v in enumerate(L) if not v]
        check(len(K) == 1 << (2*k), "old kernel")
        candidates = range(1, f.q) if not reverse else range(f.q-1, 0, -1)
        c = next(t for t in candidates if all(f.tr(f.mul(z, f.power(t, -2))) == 0
                                               for z in K))
        choices.append(c)
        image = [f.mul(x, x ^ c) for x in range(f.q)]
        check(len(set(image)) == f.q//2 and set(K) <= set(image), "hyperplane")
        L = [f.power(L[x], f.q//2) ^ f.mul(c, L[x]) for x in image]
    # Recover linearized coefficients by summing over the field.
    coeff = []
    for i in range(1, r+1):
        c = 0
        for x in range(1, f.q):
            c ^= f.mul(L[x], f.power(x, -(1 << i)))
        coeff.append(c)
    check(L == paired(f, coeff), "paired coefficients")
    return coeff, L, choices


def ambient(f, S):
    # Find an actual embedding via a root of the seed modulus.
    g = Field(2*f.b)
    nu = f.q+1
    def evaluate(poly, x):
        v = 0
        for i in reversed(range(poly.bit_length())):
            v = g.raw(v, x) ^ ((poly >> i) & 1)
        return v
    root = next(x for x in g.p[::nu] if evaluate(f.mod, x) == 0)
    mapped = {evaluate(x, root) for x in S}
    check(len(mapped) == len(S), "embedding")
    U, F = [0], [1]
    misses = 0
    for x in range(1, g.q):
        y = g.power(x, nu)
        u = 0 if y in mapped else g.power(x, -1)
        U.append(u)
        F.append(int(y in mapped))
        misses += int(g.raw(x, u) != 1 or bool(F[-1]))
    d1, d2 = degree(U), degree(F)
    s = f.b-5
    check((d1, d2, misses) == (2*s+3, 2*s+2, (len(S)-1)*nu), "ambient ANF")
    return dict(modulus=g.mod, root=root, inverse=d1, flag=d2, joint_misses=misses)


def count(b, r):
    check(b % 2 == 0 and b > 2*r, "Schmidt range")
    return ((2**r-1) * prod(4**(b//2-i)-1 for i in range(r))
            // prod(4**(i+1)-1 for i in range(r)))


def planes():
    f = Field(8)
    seen, accepted, checked = set(), set(), 0
    for u, v in combinations(range(1, f.q), 2):
        if v > u ^ v:
            continue  # only the smallest two labels of the plane
        checked += 1
        coeff = [f.mul(u, f.power(v, 1 << i)) ^ f.mul(v, f.power(u, 1 << i))
                 for i in range(1, 5)]
        if coeff[-1]:
            continue
        L = [f.tr(f.mul(u, x))*v ^ f.tr(f.mul(v, x))*u for x in range(f.q)]
        check(L == paired(f, coeff[:3]), "plane coefficient")
        S, _ = construct(f, 2, coeff[:3], L)
        accepted.add(S)
        seen.add(tuple(coeff))
    check(checked == 10795 and len(seen) == len(accepted) == count(8, 3) == 595,
          "rank two count")
    return dict(planes=checked, maps=len(seen), distinct_supports=len(accepted))


def intervals():
    # Enumerate each exponent in the proof's truncated Laurent windows.
    cases = terms = 0
    for a in range(2, 9):
        for s in (2, 3, 4, 7):
            b = 2*a+1+s
            q, A, M = 1 << b, 1 << a, 1 << (2*a+1)
            for h in range(M+3*A+1):
                e = q-M+A-h
                w = e.bit_count()
                z = max(map(len, (format(e, '0%db' % b)*2).split('1')))
                if a*w+z <= a*(s+2):
                    check(not (0 < h < M//2 or M-A < h < M or M+A < h <= M+2*A
                               or h in (M+3*A, M//2+3*A//2)), (a, s, h))
                    if M//2 <= h <= M//2+A:
                        check(h in (M//2, M//2+A//2, M//2+A), (a, s, h))
                terms += 1
            cases += 1
    return dict(cases=cases, indices=terms)


def negative_controls():
    f = Field(7)
    # Coordinates k,x,y,z,w are bits 0,...,4, respectively.
    H = {i for i in range(128) if not i & 1 and
         ((i & 6 == 0) != (i & 24 == 24))}
    check(0 in H and len(H) == 24 and 1 not in H, "nonflat control")
    R = [int(i in H)*(1 ^ i) for i in range(128)]
    check(degree(R) == 4 and degree([f.mul(i, x) for i, x in enumerate(R)]) == 4,
          "top shift degree")
    active = []
    for e in range(1, 128):
        c = 0
        for i in H:
            c ^= f.mul(R[i], f.power(i, 127-e))
        if c:
            active.append(e)
    check(all(e % 2 for e in active if e.bit_count() == 4), "odd top")
    D = max(2*e.bit_count()+(e & -e).bit_length()-2 for e in active)
    check(D > 7, "unexpected improvement")
    # Contradict the false equality T=U on a punctured 4-space.
    punctured = [(1 ^ i) if i < 16 else 0 for i in range(128)]
    check(sum(bool(c) for c in punctured) == 15 and degree(punctured) == 4 and
          degree([f.mul(i, x) for i, x in enumerate(punctured)]) <= 4, "puncture")
    return dict(odd_top_support=len(H), odd_top_cost=D, cap=7, punctured_support=15)


def main():
    tests = []
    for b in (6, 8, 10, 12):
        f = Field(b)
        for a in range(2, b//2):
            s = b-2*a-1
            for rev in ([False] if s == 1 else [False, True]):
                c, L, choices = grow(f, a, rev)
                S, D = construct(f, a, c, L)
                row = dict(a=a, b=b, s=s, modulus=f.mod, generator=f.g, choices=choices,
                           coefficients=c, support=len(S), inverse=D)
                if a == 2 and b <= 8:
                    row["ambient"] = ambient(f, S)
                if s > 1:
                    row["formula_count"] = count(b, a+1)
                tests.append(row)
    print(json.dumps(dict(witnesses=tests, rank_two=planes(), windows=intervals(),
                          controls=negative_controls()),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
