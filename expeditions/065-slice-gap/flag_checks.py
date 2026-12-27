"""Binary controls for the quadratic restrictions and cubic endpoint, no dependencies."""
from collections import Counter
from itertools import combinations
import json


def check(test):
    if not test:
        raise ArithmeticError("failed flag check")


def subsets(v):
    corners = [0]
    for b in v:
        corners.extend([j ^ b for j in corners])
    return corners


def reduce_word(word, rows):
    while word:
        top = word.bit_length() - 1
        if top not in rows:
            break
        word ^= rows[top]
    return word


def echelon(words):
    rows = {}
    for w in words:
        w = reduce_word(w, rows)
        if w:
            rows[w.bit_length()-1] = w
    return rows


def products(h, order):
    for r in range(order + 1):
        for c in combinations(range(h), r):
            yield sum(1 << i for i in c)


def bits(points):
    return sum(1 << i for i in points)


def indicator(m):
    return bits(i for i in range(256) if i & m == m)


def quad(x):
    return ((x & (x >> 1) & 0x15).bit_count() & 1)


def directions():
    # All dimension-four subspaces in eight bits, with least-bit pivots.
    for piv in combinations(range(8), 4):
        free = [(j, 1 << k) for j, p in enumerate(piv)
                for k in range(p+1, 8) if k not in piv]
        for mask in range(1 << len(free)):
            basis = [1 << i for i in piv]
            for t, (j, b) in enumerate(free):
                if mask >> t & 1:
                    basis[j] |= b
            yield basis


def quartets():
    zero = [x for x in range(256) if not quad(x)]
    Z = bits(zero)
    tiny = {j: echelon(indicator(m) & Z for m in products(8, j)) for j in (2, 3)}
    check([len(tiny[j]) for j in (2, 3)] == [36, 84])
    tested = Counter()
    seen = 0
    for basis in directions():
        seen += 1
        if any(quad(u ^ v) ^ quad(u) ^ quad(v) for u, v in combinations(basis, 2)):
            continue
        U = subsets(basis)
        radicals = [u for u in U if u and not u & 63]
        check(len(radicals) in (1, 3))
        for t in zero:
            # Use the unique coset representative clearing the pivot bits.
            if any(t & (y & -y) for y in basis):
                continue
            if any(quad(t ^ b) for b in basis):
                continue
            carrier = [t ^ v for v in U]
            mask = bits(carrier)
            check(mask & Z == mask)
            check(reduce_word(mask, tiny[2]) != 0)
            coords = [indicator(y & -y) & mask for y in basis]
            count = 0
            for F in subsets([mask] + coords):
                if reduce_word(F, tiny[3]) == 0:
                    count += 1
                    check(all(((F >> x) ^ (F >> (x ^ u))) & 1 == 0
                              for u in radicals for x in carrier))
            tested[(len(radicals), count)] += 1
    check(seen == 200787)
    check(tested == {(1, 1): 6480, (3, 8): 945})
    return dict(direction_spaces=seen, singular_affine_flats=sum(tested.values()),
                groups=[dict(radical_directions=r, cubic_restrictions=k, flats=t)
                        for (r,k),t in sorted(tested.items())])


def double_graph():
    # H2 is in disjoint pairs. Compute all P2 with H2 wedge P2 = 0.
    pairs = list(combinations(range(7), 2))
    masks = [(1 << i) + (1 << j) for i,j in pairs]
    summary = []
    for r in (1, 2, 3):
        H = [3 << (2*i) for i in range(r)]
        image = {}
        kernel = []
        for i, m in enumerate(masks):
            v = bits(m ^ j for j in H if not m & j)
            p = 1 << i
            while v and (v.bit_length() in image):
                w, q = image[v.bit_length()]
                v ^= w
                p ^= q
            if v:
                image[v.bit_length()] = v, p
            else:
                kernel.append(p)
        check(len(kernel) == {1: 11, 2: 5, 3: 1}[r])
        min_common = 7
        for p in subsets(kernel):
            forms = [0]*7
            for i, (j, k) in enumerate(pairs):
                if p >> i & 1:
                    forms[j] ^= 1 << k
                    forms[k] ^= 1 << j
            stacked = forms + [1 << i for i in range(2*r)]
            min_common = min(min_common, 7-len(echelon(stacked)))
        check(min_common > 0)
        summary.append(dict(rank=2*r, combinations=1 << len(kernel),
                            minimum_common_radical=min_common))
    return summary


def affine_tests():
    count = 0
    for a in range(3, 9):
        for s in range(2, 11, 2):
            b = s+2*a+1
            j = (1 << (2*a-1))-1
            for t in [j] + [j + (1 << i) for i in range(b)]:
                e = (1 << b)-1-t
                check(e > 0)
                cost = a*e.bit_count() + (e & -e).bit_length()-2
                check(cost > a*(s+2)-1)
                count += 1
    return count


if __name__ == '__main__':
    print(json.dumps(dict(four_flats=quartets(), wedge=double_graph(),
                          forbidden_moments=affine_tests()), indent=2, sort_keys=True))
