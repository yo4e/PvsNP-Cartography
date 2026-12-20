"""Expedition 061. Direct ambient truth tables and interpolation tests.
Python standard library. Every check remains active under -O.
"""
import json
import random
from collections import Counter
from itertools import combinations


def require(value, why):
    if not value:
        raise ValueError(why)


class Field:
    def __init__(self, b):
        self.mod = {2:7, 3:11, 4:19, 5:37, 6:67, 7:131, 8:283,
                    10:1033, 12:4105, 14:16417, 16:65579}[b]
        self.b, self.q = b, 1 << b
        self.n = self.q - 1
        for g in range(2, self.q):
            powers = [1]
            for _ in range(self.n):
                powers.append(self.raw(powers[-1], g))
                if powers[-1] == 1:
                    break
            if len(powers) == self.q and powers[-1] == 1:
                break
        require(set(powers) == set(range(1, self.q)), "generator does not cover field")
        self.g, self.p = g, powers[:-1]
        self.log = [None]*self.q
        for i, x in enumerate(self.p):
            self.log[x] = i

    def raw(self, x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x & self.q:
                x ^= self.mod
        return z

    def mul(self, x, y):
        return self.p[(self.log[x]+self.log[y])%self.n] if x and y else 0

    def trace(self, x, h):
        t = 0
        for _ in range(h):
            t ^= x
            x = self.mul(x,x)
        require(t in (0,1), "trace")
        return t


def degree(values):
    a = list(values)
    stride = 1
    while stride < len(a):
        for start in range(stride, len(a), 2*stride):
            for j in range(start, start+stride):
                a[j] ^= a[j-stride]
        stride *= 2
    return max((i.bit_count() for i,v in enumerate(a) if v), default=-1)


def rank(nums):
    pivots = {}
    for n in nums:
        while n:
            k = n.bit_length()
            if k not in pivots:
                pivots[k] = n
                break
            n ^= pivots[k]
    return len(pivots)


def ambient(b):
    # a=2. Work entirely inside the ambient field, with no field isomorphism.
    f = Field(2*b)
    q, nu = 1 << b, (1 << b)+1
    seed = [0]+f.p[::nu]
    require(len(seed) == q and all(f.p[(q*f.log[y])%f.n] == y for y in seed[1:]),
            "embedded field")
    norm = [0]+[f.p[(nu*f.log[x])%f.n] for x in range(1,f.q)]
    require(Counter(norm) == Counter({y:nu if y else 1 for y in seed}), "fibers")
    # Choose b independent ambient coordinates on the seed subfield.
    basis = []
    for y in seed[1:]:
        if rank(basis+[y]) > len(basis):
            basis.append(y)
    require(len(basis) == b, "seed dimension")
    coordinates = {0:0}
    for i,y in enumerate(basis):
        coordinates.update({u^y: v^(1<<i) for u,v in list(coordinates.items())})
    require(set(coordinates) == set(seed), "coordinates")
    results = {}

    def check(name, G, flag, want, failures):
        require(G[0] == 0 and flag[0] == 1, "pins")
        inverse = [0]+[f.mul(G[norm[x]], f.p[-f.log[x]]) for x in range(1,f.q)]
        flags = [flag[t] for t in norm]
        actual = (degree(inverse),degree(flags))
        misses = sum(f.raw(x, inverse[x]) != 1 or flags[x] != 0
                     for x in range(1,f.q))
        require(actual == want and misses == failures*nu, (b,name,actual,misses))
        results[name] = dict(degrees=actual, joint_errors=misses,
                             seed_successes=q-1-failures)

    for s in range(1,b):
        R = {y:int(coordinates[y] < 1 << (b-s)) for y in seed}
        check("flat_s"+str(s), {y:1^R[y] for y in seed}, R,
              (b+s-1,2*s), (1<<(b-s))-1)
    h = b//2
    Q = {y:(f.trace(f.p[((1+(1<<h))*f.log[y])%f.n], b if b%2 else h)
             if y else 0) for y in seed}
    check("single_orbit", Q, {y:1^Q[y] for y in seed},
          (2+(b+1)//2,4), q//2-1-(0 if b%2 else 1<<(h-1)))
    return dict(b=b, modulus=f.mod, generator=f.g, results=results)


def window_checks(b, rng):
    f = Field(b)
    def rows_rank(rows):
        pivots = {}
        for row in rows:
            v = list(row)
            for i in range(len(v)):
                if not v[i]:
                    continue
                if i not in pivots:
                    inv = f.p[-f.log[v[i]]]
                    pivots[i] = [f.mul(z,inv) for z in v]
                    break
                v = [x ^ f.mul(y,v[i]) for x,y in zip(v,pivots[i])]
        return len(pivots)

    def basis():
        result = []
        while len(result) < b:
            x = rng.randrange(1,f.q)
            if rank(result+[x]) > len(result):
                result.append(x)
        return result

    counts = Counter()
    for d in range(2,b):
        # Each column is the full support of one Boolean component.
        for kind, pairs in [('triangle', ((0,1),(0,2),(1,2))),
                            ('cross', ((0,1),(2,3),(0,2)))]:
            if d-1+max(max(pair) for pair in pairs) > b:
                continue
            for _ in range(12):
                masks = basis()
                offset = rng.randrange(f.q)
                cols = [[],[],[]]
                for x in range(f.q):
                    bits = [((x & m).bit_count() ^ (offset>>i)) & 1
                            for i,m in enumerate(masks)]
                    if all(bits[:d-2]):
                        for column,(i,j) in zip(cols,pairs):
                            if bits[d-2+i] & bits[d-2+j]:
                                column.append(x)
                require(len(set().union(*cols)) == 1<<(b-d+1), "support")
                rows = []
                for positions in combinations(range(b-d-1,b),d):
                    e = sum(1<<i for i in positions)
                    row = []
                    for col in cols:
                        v = 0
                        for x in col:
                            if x:
                                v ^= f.p[(-e*f.log[x])%f.n]
                        row.append(v)
                    rows.append(row)
                # Direct multiplicative interpolation. No Moore matrices.
                require(rows_rank(rows) == 3, ("window",kind,b,d,cols))
                counts[kind+"_d"+str(d)] += 1
    return dict(b=b, modulus=f.mod, generator=f.g, full_column_rank=dict(counts))


if __name__ == '__main__':
    rng = random.Random(612020)
    print(json.dumps(dict(ambient=[ambient(b) for b in range(2,9)],
                          random_seed=612020,
                          interpolation=[window_checks(b,rng) for b in range(3,9)]),
                     indent=2,sort_keys=True))
