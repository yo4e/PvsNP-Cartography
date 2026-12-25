"""Finite cross-checks for the quartic coefficient rank restriction, b=7."""
import json
from collections import Counter
from itertools import combinations


def require(test):
    if not test:
        raise ArithmeticError("rank check failed")


def multiply(x, y):
    # Polynomial basis modulo z^7+z+1, low bit constant.
    result = 0
    while y:
        if y & 1:
            result ^= x
        x <<= 1
        if x & 128:
            x ^= 131
        y >>= 1
    return result


def power(x, n):
    result = 1
    while n:
        if n & 1:
            result = multiply(result, x)
        x = multiply(x, x)
        n >>= 1
    return result


def trace(x):
    result = 0
    for _ in range(7):
        result ^= x
        x = multiply(x, x)
    require(result in (0, 1))
    return result


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length()
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    return len(pivots)


def contraction(support, functional):
    rows = [0] * 7
    for x in support:
        if (x & functional).bit_count() % 2:
            for i in range(7):
                if x & (1 << i):
                    rows[i] ^= x
    return rank(rows)


def orbit(t):
    return sorted({(t << i) % 127 for i in range(7)})


def check():
    require({power(2, j) for j in range(127)} == set(range(1, 128)))
    bits = range(7)
    triples = {sum(1 << j for j in s) for s in combinations(bits, 3)}
    progressions = {sum(1 << ((i + j * h) % 7) for j in range(3))
                    for i in bits for h in range(1, 7)}
    require(len(progressions) == 21)
    require(triples - progressions == set(orbit(11) + orbit(13)))
    frob = [[power(x, 1 << j) for j in bits] for x in range(128)]

    def singular(a, b, j):
        return multiply(frob[a][1] ^ a, frob[b][j] ^ b) == \
            multiply(frob[b][1] ^ b, frob[a][j] ^ a)

    counts = Counter()
    for a in range(2, 128):
        for b in range(2, 128):
            if b == a or b == (a ^ 1):
                continue
            mask = int(singular(a, b, 3)) + 2 * int(singular(a, b, 5))
            counts[mask] += 1
    require([counts[i] for i in range(4)] == [15288, 168, 168, 0])

    cases = {}
    for t in (7, 11, 13, 19, 21):
        support = [x for x in range(128) if trace(power(x, 127 - t))]
        lines = []
        for j in triples:
            moment = 0
            for x in support:
                moment ^= power(x, j)
            require(moment in (0, 1))
            if moment:
                lines.append(j)
        require(sorted(lines) == orbit(t))
        if t in (11, 13):
            for i, j in combinations(bits, 2):
                pair = (1 << i) | (1 << j)
                require(sum((line & pair) == pair for line in lines) == 1)

        hist = Counter()
        for j in range(1, 128):
            r = contraction(support, j)
            if t in (11, 13):
                require((r == 6) == bool(j & 1))
            hist[r] += 1
        if t in (11, 13):
            require(hist == {2: 7, 4: 56, 6: 64})
        else:
            require(hist == {4: 63, 6: 64})
        cases[t] = {"moment_triples": sorted(lines), "rank_histogram": dict(hist)}

    return {"singular_mask_counts": [counts[i] for i in range(4)],
            "monomial_controls": cases}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
