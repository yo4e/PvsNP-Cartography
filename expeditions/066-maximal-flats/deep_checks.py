"""Check slice moments, terminal-label bookkeeping and the rank propagation."""
from collections import Counter
from itertools import combinations
import json


def need(ok):
    if not ok:
        raise RuntimeError("deep cut check failed")


def mul(x, y):
    # E = GF(2^9), modulo X^9 + X^4 + 1, low bit constant.
    z = 0
    while x:
        if x & 1:
            z ^= y
        y <<= 1
        if y & 512:
            y ^= 529
        x >>= 1
    return z


def rank(rows):
    piv = {}
    for x in rows:
        while x:
            p = x.bit_length()
            if p not in piv:
                piv[p] = x
                break
            x ^= piv[p]
    return len(piv)


def moments(k):
    r = k + 1
    sample = 1 << r
    # Pick origins outside V and both a punctured and a full test function.
    offset = 256
    values = []
    for c, d in [(offset ^ 3, 1), (7, 0), (17, 19)]:
        table = []
        J = []
        for i in range(r):
            v = 1 << i
            J.append(mul(d, v) ^ ((mul(c, v) ^ mul(d, mul(v, v))) << 9))
        need(rank(J) == r)
        for x in range(sample):
            y = x ^ offset
            f = c ^ mul(d, y)
            table.append(f | (mul(f, y) << 9))
        # Test all square-free coordinate subsets, including lower moments.
        for m in range(sample-1):
            got = 0
            for x in range(sample):
                if x & m == m:
                    got ^= table[x]
            wanted = J[(sample-1-m).bit_length()-1] if m.bit_count() == k else 0
            need(got == wanted)
        # All pairs of linear forms, with coordinate completions.
        # For the actual sums, tabulate products against the remaining k-2 bits.
        tail = [sum(1 << i for i in I) for I in combinations(range(r), k-2)]
        first = [[0]*len(tail) for _ in range(r)]
        second = [[[0]*len(tail) for _ in range(r)] for _ in range(r)]
        for x in range(sample):
            active = [i for i in range(r) if (x >> i) & 1]
            for z, m in enumerate(tail):
                if x & m == m:
                    for i in active:
                        for j in active:
                            second[i][j][z] ^= table[x]
        for ell in range(1, sample):
            for j in range(r):
                for z in range(len(tail)):
                    total = 0
                    for i in range(r):
                        if ell >> i & 1:
                            total ^= second[i][j][z]
                    first[j][z] = total
            # The zero forms are exactly zero and ell, as ell is nonzero on V.
            packed = [sum(x << (18*i) for i, x in enumerate(row)) for row in first]
            need(rank(packed) == r-1)
            total = 0
            for j, p in enumerate(packed):
                if ell >> j & 1:
                    total ^= p
            need(total == 0)
        values.append(sum(bool(x) for x in table))
    return dict(k=k, weights=values, first_forms=sample-1,
                tails=len(tail), kernel_dimension=1)


def labels():
    counts = Counter()
    min_total = {8: 10000, 16: 10000}
    for mask in range(1 << 15):
        good = [i for i in range(1, 16) if mask >> (i-1) & 1]
        other = {i ^ j for i, j in combinations(good, 2)}
        if not other.isdisjoint(good):
            continue
        g = len(good)
        counts[g] += 1
        # For k=2, for every subset of labels marked as punctured,
        # charge bad sums according to the strongest applicable bound.
        for holes in range(1 << g):
            marked = {x for i, x in enumerate(good) if holes >> i & 1}
            stronger = {x ^ y for x in marked for y in good if x != y}
            charged = 9*(15-g) + 8*g - len(marked) + len(other) + len(stronger)
            min_total[8] = min(min_total[8], charged)
        min_total[16] = min(min_total[16], 15*g + 20*(15-g))
    need(max(counts) == 8 and min_total[8] > 128 and min_total[16] > 256)
    return dict(sum_free_by_size=dict(counts), minimum_charged=min_total)


def propagation():
    output = []
    for n, floor, end in [(7, 11, 26), (8, 27, 60), (9, 61, 128)]:
        q = 1 << n
        gaps = [w*(q-w) - (q-1)*(w-2*floor)**2 for w in range(2*floor, end+1)]
        need(min(gaps) > 0)
        output.append([n, gaps[0], gaps[-1]])
    return output


if __name__ == '__main__':
    p = 1
    residues = set()
    for _ in range(511):
        residues.add(p)
        p = mul(p, 2)
    need(residues == set(range(1, 512)) and p == 1)
    print(json.dumps(dict(modulus=529, moments=[moments(k) for k in range(2, 7)],
                          labels=labels(), propagation=propagation()),
                     indent=2, sort_keys=True))
