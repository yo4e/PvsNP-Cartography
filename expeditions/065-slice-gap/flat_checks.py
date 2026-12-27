"""Finite checks for the affine four-flat exclusion and small Walsh endpoints."""
from collections import Counter
from itertools import combinations
import json


def require(ok):
    if not ok:
        raise ArithmeticError("flat check failed")


def field_product(x, y):
    # X^9 + X + 1, least significant bit constant
    out = 0
    while x:
        if x & 1:
            out ^= y
        x >>= 1
        y <<= 1
        if y >= 512:
            y ^= 515
    return out


def crossings():
    # Verify the field modulus by inverses of every nonzero residue.
    inv = {x: next(y for y in range(1, 512) if field_product(x, y) == 1)
           for x in range(1, 512)}
    U = range(16)
    planes = sorted({tuple(sorted([0, x, y, x ^ y])) for x, y in combinations(U[1:], 2)})
    require(len(planes) == 35)
    hist = Counter()
    pairs = 0
    for P, Q in combinations(planes, 2):
        if len(set(P) & set(Q)) > 1:
            continue
        pairs += 1
        # M is projection onto Q. The two eigenvalues have been
        # normalized to 0 and 1 on this one sample four-space.
        parts = {x ^ y: (x, y) for x in P for y in Q}
        require(set(parts) == set(U))
        slopes = Counter(field_product(inv[u], parts[u][1]) for u in U[1:])
        require(set(slopes.values()) <= {1, 3})
        j = sum(n == 3 for n in slopes.values())
        require(2 <= j <= 3)
        hist[j] += 1
        # The affine-pair example F(u) = x*y has exactly seven zeros.
        # Its pair (y^2,y) is affine and F(u)=y^2+uy.
        image = {y: (field_product(y, y), y) for y in Q}
        F = {u: image[y][0] ^ field_product(u, image[y][1])
             for u, (x, y) in parts.items()}
        Z = {u for u in U if F[u] == 0}
        require(Z == set(P) | set(Q) and len(Z) == 7)
        ordered = [sum(u ^ v in Z for v in Z) for u in U[1:]]
        require(sum(ordered) == 42 and ordered.count(4) == 6)
        require({i for i, n in enumerate(ordered, 1) if n == 4} == Z - {0})
    require(pairs == 280)
    return dict(planes=len(planes), eigenplane_counts=dict(hist), crossings=pairs)


def labels():
    survive = Counter()
    last = Counter()
    for mask in range(1 << 15):
        G = {a for a in range(1, 16) if mask & (1 << (a-1))}
        g = len(G)
        if g < 4 or g > 11:
            continue
        sums = {x ^ y for x, y in combinations(G, 2)}
        T = sums - G
        if 15 - g + 2*len(T) - g > 8:
            continue
        span = {0}
        for a in G:
            span |= {y ^ a for y in span}
        seen = {min(G)}
        while True:
            new = seen | {y for x in seen for y in G if x ^ y in G}
            if new == seen:
                break
            seen = new
        require(seen == G)
        case = f'g={g},span={len(span)},bad_sums={len(T)}'
        survive[case] += 1
        # After the common-sigma deduction, at most one ninth root.
        if 15 - g + 5*len(T) > 9:
            continue
        require(g == 7 and len(span) == 8 and not T)
        last[case] += 1
    require(sum(last.values()) == 15)
    return dict(masks=1 << 15, after_incidence=dict(survive), after_connectivity=dict(last))


def walsh_cases(h, w, lower):
    # Nonzero frequency values have the parity of w. Vector sum
    # zero is arranged for odd w by translation. For a nonzero
    # vector sum, exactly half have the other residue modulo four.
    q = 1 << h
    spread = w - 2*lower
    values = list(range(-spread, spread+1, 2))
    zero_sum = [x for x in values if (w-x) % 4 == 0]
    require(len(zero_sum) <= 4)
    other = [x for x in values if (w-x) % 4 == 2]
    if w % 2 == 0:
        energy = (q//2-1) * max(x*x for x in zero_sum) + (q//2) * max(x*x for x in other)
        require(energy < w*(q-w))
    possibilities = []

    def visit(j, count, energy, total, row):
        if j == len(zero_sum)-1:
            options = [count]
        else:
            options = range(count+1)
        x = zero_sum[j]
        for n in options:
            left = energy - n*x*x
            if left < 0:
                break
            n_total = total + n*x
            if j < len(zero_sum)-1:
                visit(j+1, count-n, left, n_total, row+[n])
            elif left == 0 and n_total in (0, q):
                possibilities.append(row+[n])

    visit(0, q-1, w*(q-w), w, [])
    require(possibilities)
    output = dict(dimension=h, weight=w, values=zero_sum, multiplicities=possibilities)
    if h == 6:
        small = 0 if w == 24 else 1
        require(all(row[zero_sum.index(small)] == 3 for row in possibilities))
        require([x for x in [-3, -1, 1, 3] if (560-16*x) % 128 == 0] == [3])
        output['required_exceptional_character_sum'] = 3
    else:
        # q(a) in seven.md is zero precisely on f(a)=w modulo 8.
        signs = [1 if (w-x) % 8 == 0 else -1 for x in zero_sum]
        corr = sorted(w+sum(n*x*s for n, x, s in zip(row, zero_sum, signs))
                      for row in possibilities)
        # The nonzero Walsh values of a quadratic in dimension seven
        # have amplitude 2^(7-r/2) on a 2^r affine support.
        maximum = max((1 << (7-r//2)) * min(1 << r, w-lower)
                      for r in (0, 2, 4, 6))
        require(all(abs(c) > maximum for c in corr))
        output.update(correlations=corr, magnitude_upper=maximum)
    return output


def energy():
    result = []
    for h, lower, end in [(6, 10, 23), (7, 26, 57), (8, 58, 124), (8, 60, 128)]:
        q = 1 << h
        gaps = [w*(q-w) - (q-1)*(w-2*lower)**2 for w in range(2*lower, end+1)]
        require(min(gaps) > 0)
        result.append(dict(dimension=h, slice_min=lower, weights=[2*lower, end],
                           minimum_energy_gap=min(gaps)))
    return result


if __name__ == '__main__':
    rows = [walsh_cases(h, w, k) for h, w, k in
            [(6, 24, 10), (6, 25, 10), (7, 58, 26), (7, 59, 26)]]
    print(json.dumps(dict(crossings=crossings(), labels=labels(), walsh=rows,
                          energy=energy()), indent=2, sort_keys=True))
