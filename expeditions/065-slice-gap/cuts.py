"""Controls on strict masks and a full-span, aperiodic flag at equality."""
from itertools import combinations
import json
from flat_checks import walsh_cases


def check(ok):
    if not ok:
        raise ArithmeticError("cut control failed")


def degree(S, h):
    table = [int(x in S) for x in range(1 << h)]
    for j in range(h):
        for x in range(1 << h):
            if x & (1 << j):
                table[x] ^= table[x ^ (1 << j)]
    return max(x.bit_count() for x, bit in enumerate(table) if bit)


def span(S):
    pivots = {}
    for x in sorted(S):
        while x:
            j = x.bit_length()
            if j in pivots:
                x ^= pivots[j]
            else:
                pivots[j] = x
                break
    return len(pivots)


def masks():
    bins = [(i, j) for i in range(1, 8) for j in range(1, 8)]
    marks = [{(r, s) for r, s in bins
              if (r & i).bit_count() % 2 and (s & j).bit_count() % 2}
             for i, j in bins]
    check(all(len(A) == 16 for A in marks))
    pairs = [len(A | B) for A, B in combinations(marks, 2)]
    check(len(pairs) == 1176 and min(pairs) == 24)
    return dict(bins=len(bins), pairs=len(pairs), least_union=min(pairs))


def equality():
    # a=3, s=6. The low six bits are x, the next six y, the top bit z.
    v = 1 << 12
    X = set(range(64))
    Y = {v | (y << 6) for y in range(64)}
    S = X | Y
    check(len(S) == 128 and 0 in S and span(S) == 13 and degree(S, 13) == 7)
    periods = [u for u in S if all(x ^ u in S for x in S)]
    check(periods == [0])
    shifted = {x ^ v for x in S}
    t = len(S & shifted)
    D = {x for x in S ^ shifted if x < v}
    check(t == 2 and len(D) == 126 and degree(D, 12) == 6 and span(D) == 12)
    A = {x for x in S if x & 64}
    check(0 not in A and len(A) == 32)
    other = {x ^ v ^ 64 ^ 1 for x in A}
    rest = S - A
    check(other & rest == {1} and not other & A and degree(A | other, 13) == 7)
    new = S ^ (A | other)
    cover = rest | other
    check(0 in new and len(new) == 126 and degree(new, 13) <= 7)
    check(len(cover) == 127 and new <= cover)
    return dict(weight=len(S), degree=degree(S, 13), span=span(S),
                nonzero_periods=len(periods)-1, overlap=t, quotient_weight=len(D),
                cut=len(A), new_flag=len(new), new_cover_bound=len(cover))


def halves():
    # Test all powers occurring after multiplying Y^15 by two affine tests.
    powers = [0] + [1 << i for i in range(9)]
    indices = {(15 + u + v - 1) % 511 + 1 for u in powers for v in powers}
    costs = [3*e.bit_count() + (e & -e).bit_length() - 2
             for e in (511-j for j in indices)]
    check(min(costs) > 11)
    ranges = [(7, 20, 45), (8, 20, 46), (9, 48, 105)]
    gaps = []
    for h, low, last in ranges:
        q = 1 << h
        d = min(w*(q-w) - (q-1)*(w-2*low)**2 for w in range(2*low, last+1))
        check(d > 0)
        gaps.append(d)
    lower = [min(walsh_cases(7, w, 20)['correlations']) for w in (46, 47)]
    check(lower == [608, 568])
    # h=8, w=47. Enumerate n5,n7, derive n3 by energy and n1 by count.
    survivors = []
    for n5 in range(256):
        for n7 in range(256-n5):
            n3 = (47*209-255)//8 - 3*n5 - 6*n7
            n1 = 255 - n3 - n5 - n7
            if min(n1, n3) >= 0 and 47-n1+3*n3-5*n5+7*n7 in (0, 256):
                survivors.append([n1, n3, n5, n7])
    check(not survivors)
    return dict(moment_indices=len(indices), least_cost=min(costs), energy_gaps=gaps,
                least_correlations=lower, dimension_eight_at_47=survivors)


if __name__ == '__main__':
    print(json.dumps(dict(strict=masks(), endpoint=equality(), half_tests=halves()), sort_keys=True, indent=2))
