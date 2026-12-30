"""Exhaust four-bit eight-subsets, then test one example per full-span row."""
from collections import Counter
from functools import reduce
from itertools import combinations
from operator import xor

def require(ok):
    if not ok:
        raise ValueError("failed eight-point check")

def total(xs):
    return reduce(xor, xs, 0)

def rank(xs):
    pivots = {}
    for v in xs:
        while v:
            i = v.bit_length()
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    return len(pivots)

def supports():
    counts = Counter()
    for pts in combinations(range(16), 8):
        if rank(z ^ pts[0] for z in pts) < 4:
            counts['three-flat'] += 1
            continue
        # All dependencies of the five binary affine tests.
        deps = [S for w in (4, 6, 8) for S in combinations(pts, w)
                if not total(S)]
        require(len(deps) == 7)
        if set().union(*deps) != set(pts):
            counts['zero forced'] += 1
            continue
        kinds = set()
        for P in deps:
            if len(P) != 4:
                continue
            V = {x ^ P[0] for x in P}
            q, *rest = sorted(set(pts) - set(P))
            for y in rest:
                r, s = sorted(set(rest) - {y})
                if q ^ y in V and r ^ s in V:
                    require(q ^ r not in V)
                    kinds.add('parallel' if q ^ y == r ^ s else 'unequal')
        expected = 'unequal' if total(pts) else 'parallel'
        require(kinds == {expected})
        counts[expected] += 1
    require(sum(counts.values()) == 12870)
    print('supports', sorted(counts.items()))

MOD = (1 << 11) + 5
def mul(a, b):
    z = 0
    while b:
        if b & 1:
            z ^= a
        a <<= 1
        if a >> 11:
            a ^= MOD
        b >>= 1
    return z

def beta(a, b):
    return mul(mul(a, b), a ^ b)

def degree(f):
    f = list(f)
    for i in (1, 2, 4, 8):
        for j in range(16):
            if j & i:
                f[j] ^= f[j ^ i]
    return max(j.bit_count() for j, v in enumerate(f) if v)

def check(field, f, dims):
    w = [j for j, z in enumerate(f) if z]
    require(len(w) == 8 and rank(j ^ w[0] for j in w) == 4)
    require(not total(f) and all(not total(f[j] for j in w if j & i)
                               for i in (1, 2, 4, 8)))
    cubes = [mul(v, mul(y, mul(y, y))) for y, v in zip(field, f)]
    require(not total(cubes) and degree(f) == 2 and degree(cubes) <= 3)
    comp = set()
    for test in range(2048):
        rows = tuple(sum(1 << j for j in range(4)
                         if i != j and (test & total(f[x] for x in w
                             if x & (1 << i) and x & (1 << j))).bit_count() % 2)
                     for i in range(4))
        if any(rows):
            comp.add(rows)
    ranks = Counter(map(rank, comp))
    got = rank(f), ranks[2], ranks[4]
    require(got == dims and len(comp) == (1 << got[0]) - 1)
    print('r, rank2, rank4', got, 'values', f)

def examples():
    v, inv = 1, {}
    for j in range(2047):
        inv[v] = j
        v = mul(v, 2)
    require(v == 1 and len(inv) == 2047)
    seq = sorted(inv, key=inv.get)
    def div(a, b):
        return seq[(inv[a] - inv[b]) % 2047] if a else 0
    base = next(b for b in combinations((1, 2, 4, 8, 16, 32, 64, 128), 4)
                if rank(beta(x, y) for x, y in combinations(b, 2)) == 6)
    field = [1024 ^ total(u for i, u in enumerate(base) if j >> i & 1)
             for j in range(16)]
    print('field modulus', MOD, 'basis', base, 'origin', field[0])
    a, b, q, s = base
    u, v, w = [beta(a, t) for t in (b, q, s)]
    for r in (2, 3):
        for z in range(1, 2048):
            d = div(u ^ mul(v, z), w)
            coeff = [1 ^ z ^ d, 1, z, d]
            if min(coeff) and rank(coeff) == r:
                break
        else:
            raise ValueError("missing parallel example")
        f = [0] * 16
        for j, c in zip([0, 2, 4, 8], coeff):
            f[j] = f[j ^ 1] = c
        check(field, f, (r, (1 << r) - 1, 0))
    for r in (2, 3):
        for z in range(1, 2048):
            c = div(beta(a, q) ^ mul(z, beta(b, s)), u) ^ 1 ^ z
            if rank([1, z]) == r-1 and rank([1, z, c]) == r:
                break
        else:
            raise ValueError("missing unequal example")
        f = [c, c ^ z, c ^ 1, c ^ 1 ^ z, 1, 1, 0, 0, z, 0, z, 0, 0, 0, 0, 0]
        check(field, f, (r, (1 << r) - 3, 2))

if __name__ == '__main__':
    supports()
    examples()
