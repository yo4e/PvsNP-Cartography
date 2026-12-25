"""Quartic rank four, exactly two Frobenius orbits. Run beside rank_check.py."""
import json
from collections import Counter
from itertools import combinations
from rank_check import multiply, power, trace, rank, require

E = range(128)
NZ = range(1, 128)
ORBITS = (7, 11, 13, 19, 21)
MUL = [[multiply(x, y) for y in E] for x in E]
POW = [[power(x, n) for n in E] for x in E]
TR = [trace(x) for x in E]


def representatives():
    seen = set()
    bases = []
    for a, b, c in combinations(range(2, 128, 2), 3):
        if a ^ b == c:
            continue
        basis = (1, a, b, c)
        plane = [0]
        for x in basis:
            plane += [x ^ y for y in plane]
        require(len(set(plane)) == 16)
        if tuple(sorted(plane)) in seen:
            continue
        bases.append(basis)
        for h in NZ:
            seen.add(tuple(sorted(MUL[h][x] for x in plane)))
    require(len(bases) == 93 and len(seen) == 11811)
    return bases


def minors(basis, t):
    i, j, k = [1 << s for s in range(7) if (t >> s) & 1]

    def term(x, y, z):
        return MUL[POW[x][i]][MUL[POW[y][j]][POW[z][k]]]

    values = [0]
    for index in range(4):
        a, b, c = basis[:index] + basis[index + 1:]
        det = term(a, b, c) ^ term(b, c, a) ^ term(c, a, b)
        det ^= term(a, c, b) ^ term(b, a, c) ^ term(c, b, a)
        values += [v ^ det for v in values]
    require(any(values))
    return values[1:]


def cut_bound(t, u, z):
    # First form the seven binary coordinate contractions, then all their sums.
    rows = [[0] * 7 for _ in E]
    for y in NZ:
        if TR[POW[y][127-t] ^ MUL[z][POW[y][127-u]]]:
            bits = [i for i in range(7) if (y >> i) & 1]
            for i in bits:
                for j in bits:
                    rows[1 << i][j] ^= y
    hist = Counter()
    for j in NZ:
        bit = j & -j
        if j != bit:
            rows[j] = [x ^ y for x, y in zip(rows[bit], rows[j ^ bit])]
        hist[rank(rows[j])] += 1
    require(set(hist) <= {0, 2, 4, 6})
    for w in range(8, 129, 2):
        limits = {r: w - 2 * (r + 2) if r else w for r in hist}
        if min(limits.values()) < 0:
            continue
        if w*w + sum(hist[r] * limits[r]**2 for r in hist) >= 128*w:
            return w
    raise ArithmeticError("no candidate weight")


def check_pair(bases, t, u):
    # Index zero is the single surviving monomial case. Use 18 even for Fano.
    bounds = [18] + [cut_bound(t, u, z) for z in NZ]
    hist = Counter()
    exceptional = []
    for basis in bases:
        first = minors(basis, t)
        second = minors(basis, u)
        normalized = []
        for a, b in zip(first, second):
            require(a or b)
            normalized.append(MUL[b][POW[a][(-u * pow(t, -1, 127)) % 127]] if a else 0)
        for z in NZ:
            weights = [bounds[MUL[z][v]] for v in normalized]
            total = sum(weights)
            hist[total] += 1
            if total <= 256:
                # Equality forces exact weights, then all label counts must be integral.
                require(total == 256)
                numerators = [sum(w if (j & h).bit_count() % 2 else -w
                                  for j, w in enumerate(weights, 1))
                              for h in range(1, 16)]
                require(any(n % 8 for n in numerators))
                exceptional.append(dict(basis=basis, z=z, weights=weights,
                                        label_counts_times_eight=numerators))
    require(sum(hist.values()) == 11811)
    return dict(weight_bounds=dict(Counter(bounds[1:])), totals=dict(hist),
                equality_cases=exceptional)


def check():
    bases = representatives()
    return {f"{t},{u}": check_pair(bases, t, u) for t, u in combinations(ORBITS, 2)}


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True, indent=2))
