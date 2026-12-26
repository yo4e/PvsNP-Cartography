"""Verify nine-block witnesses without enumerating the ambient cube.

Usage: python3 -B check.py points.json   (four erasures)
       python3 -B check.py cover.json    (five erasures, finite rows only)
All field encodings use polynomial coefficients, least significant bit first.
The modulus includes the leading monic term.
"""
from collections import Counter
from functools import reduce
from itertools import combinations
import json
from operator import xor
from pathlib import Path
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def remainder(a, b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def gcd(a, b):
    while b:
        a, b = b, remainder(a, b)
    return a


def span(*basis):
    values = [0]
    for v in basis:
        values += [x ^ v for x in values]
    require(len(set(values)) == len(values), "dependent basis")
    return values


def check_quadratic(table, coordinates):
    # Subset transform on the 16 labels. Omitted entries are zero.
    coeff = [table.get(j, 0) for j in coordinates]
    for bit in (1, 2, 4, 8):
        for j in range(16):
            if j & bit:
                coeff[j] ^= coeff[j ^ bit]
    require(all(not a or j.bit_count() <= 2 for j, a in enumerate(coeff)),
            "nonquadratic block coefficient")


def forbidden(b):
    # Let t count the trailing ones, followed by a zero. Any extra
    # positions cost 2 each. The forbidden threshold is strictly below 6.
    for t in range(6):
        for count in range(1 + (5 - t) // 2):
            for bits in combinations(range(t + 1, b), count):
                yield ((1 << t) - 1) + sum(1 << i for i in bits)


def verify(row, five=False):
    b, modulus = row['b'], row['modulus']
    require(type(b) is int and b >= 7, "wrong dimension")
    n = 1 << b
    require(type(modulus) is int and n < modulus < 2 * n, "bad modulus")
    fields = ('x', 'a', 'c', 'd') if five else ('z', 'y')
    data = [row[name] for name in fields]
    if five:
        require(len(row['roots']) == 3, "L must have three roots")
        data.extend(row['roots'])
    require(all(type(v) is int and 0 <= v < n for v in data), "bad field input")

    def mul(a, r):
        product = 0
        while r:
            bit = r & -r
            product ^= a << (bit.bit_length() - 1)
            r ^= bit
        return remainder(product, modulus)

    # Each irreducible factor of degree i divides X^(2^i)+X.
    # Reducibility implies a factor of degree at most floor(b/2).
    f = 2
    for _ in range(b // 2):
        f = mul(f, f)
        require(gcd(f ^ 2, modulus) == 1, "reducible modulus")

    def div(a, r):
        require(r != 0, "division by zero")
        v = r
        for _ in range(b - 2):
            v = mul(mul(v, v), r)
        quotient = mul(a, mul(v, v))
        require(mul(quotient, r) == a, "division failed")
        return quotient

    def product(factors):
        return reduce(mul, factors, 1)

    if five:
        x, a = row['x'], row['a']
        w = mul(x, x)
        v, u, z = x ^ 1, 1 ^ mul(a ^ 1, w), 1 ^ mul(a, w)
        y = u ^ z
        W = span(*row['roots'][:2])
        require(sorted(W[1:]) == sorted(row['roots']), "wrong L roots")
    else:
        z, y = row['z'], row['y']
        W = span(z, mul(z, z))
        u, v = 1, mul(z, mul(z, z))

    def T(r):
        return product(r ^ w for w in W)

    c = reduce(xor, (mul(a, r) for a, r in combinations(W, 2)))
    d = product(W[1:])
    t = div(T(u), mul(u, mul(v, v) ^ mul(v, u) ^ mul(u, u) ^ c))
    if five:
        aa, ww = mul(a, a) ^ a, mul(w, w)
        require(c == row['c'] == x ^ mul(ww, aa ^ 1) ^ a, "wrong c")
        require(d == row['d'] == mul(w, mul(ww ^ 1, aa)) ^ mul(x, v), "wrong d")
        require(t == 1, "wrong normalization")
    else:
        x = t ^ v
    p, k, s, h = map(T, (u, v, t, y))
    q, i = h ^ p, s ^ k
    K = span(p, q, s, i)
    S = [0, p, q, h, s, i, i ^ p, k, k ^ q]
    require(len(set(S)) == 9 and set(S) <= set(K), "bad labels")
    e1, e2, e3 = (reduce(xor, map(product, combinations(S, r))) for r in (1, 2, 3))
    require(e3 == 0 and e2 != 0, "bad elementary coefficients")

    A = {a: div(mul(a, a ^ e1) ^ e2, product(a ^ r for r in S if r != a))
         for a in S}
    require(all(A.values()), "vanishing numerator")
    B = {a: div(A[a], r) for a, r in ((s, t), (i, x), (i ^ p, x ^ u), (k, v))}
    B[k ^ q] = B[s] ^ B[k]
    B[0], B[p], B[q], B[h] = 0, B[k], B[i], B[i ^ p] ^ B[k]
    require(B[i] ^ B[i ^ p] == B[s], "first pair failed")
    check_quadratic(A, K)

    # Construct preimages directly in the six-space. All other seed
    # values are zero. Q denotes the set where the Boolean flag is one.
    H = span(W[1], W[2], u, v, t, y)
    blocks = {r: T(r) for r in H}
    require(Counter(blocks.values()) == {label: 4 for label in K}, "bad fibers")
    Q = {r for r, a in blocks.items() if a in S[:4]}
    require(Q == set(span(W[1], W[2], u, y)), "bad flag")
    erased = [t, x, x ^ u, v]
    if five:
        require(B[k ^ q] == div(A[k ^ q], v ^ z), "second pair failed")
        erased.append(v ^ z)
        # At each nonzero flag point precisely one common shift erases
        # that point. Optimize only this shift for these fixed data.
        shifts = {r: B[blocks[r]] ^ div(A[blocks[r]], r) for r in Q if r}
        counts = Counter(shifts.values())
        on_W = {shifts[r] for r in W[1:]}
        shift = min(counts, key=lambda j: (-counts[j], j not in on_W, j))
        for label in S[:4]:
            B[label] ^= shift
    check_quadratic(B, K)
    R = {r: div(A[a] ^ mul(r, B[a]), A[0]) for r, a in blocks.items() if a in A}
    require(len(R) == 36 and R[0] == 1 and 0 in Q, "wrong support or pin")
    require(all(r not in Q and R[r] == 0 for r in erased), "erasure failed")
    support = {r for r in R if R[r]}
    union = support | Q
    require(len(union) in (31, 32), "joint budget")
    if five:
        require(len(union) == 31 and len(support) == 31 - counts[shift], "shift failed")

    # Evaluate sparse moments on the actual seed positions. An empty
    # product has value 1, including at the origin.
    powers = {}
    for r in union:
        row_powers = [r]
        for _ in range(1, b):
            row_powers.append(mul(row_powers[-1], row_powers[-1]))
        powers[r] = row_powers

    def moment(j, domain, values=None):
        bits = [i for i in range(b) if (j >> i) & 1]
        result = 0
        for r in domain:
            term = 1 if values is None else values[r]
            for bit in bits:
                term = mul(term, powers[r][bit])
            result ^= term
        return result

    tests = list(forbidden(b))
    require(len(set(tests)) == len(tests) == b * b, "moment census")
    for j in tests:
        e = n - 1 - j
        require(2 * e.bit_count() + (e & -e).bit_length() - 2 > 2 * b - 7,
                "wrong forbidden exponent")
        require(moment(j, support, R) == 0, f"forbidden inverse moment {j}")
    coefficient = moment(27, support, R)
    require(coefficient == div(d, A[0]) != 0, "missing inverse top coefficient")
    e = n - 1 - 27
    degree = 2 * e.bit_count() + (e & -e).bit_length() - 2
    require(degree == 2 * b - 7, "wrong inverse degree")

    # A four-dimensional flag gives degree b-4. Check every higher
    # coefficient independently and witness equality at j=15.
    for weight in range(4):
        for positions in combinations(range(b), weight):
            j = sum(1 << r for r in positions)
            require(moment(j, Q) == 0, f"forbidden flag moment {j}")
    flag_top = moment(15, Q)
    require(flag_top != 0, "missing flag top coefficient")
    misses = (len(union) - 1) * (n + 1)
    require((misses << (b - 5)) <= n * n - 1, "excess joint error")
    result = dict(b=b, R_size=len(support), Q_size=len(Q), union_size=len(union),
                  joint_misses=misses, nonzero_inputs=n * n - 1,
                  inverse_forbidden=len(tests), M27=coefficient, Q15=flag_top,
                  inverse_degree=degree, flag_degree=2 * (b - 4))
    if five:
        result.update(shift=shift, erased_in_flag=sorted(Q - support))
    return result


if __name__ == '__main__':
    records = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    five = isinstance(records, dict)
    if five:
        records = records['finite']
    require(type(records) is list, "expected a list")
    results = [verify(row, five) for row in records]
    dims = [item['b'] for item in results]
    require(dims and dims == sorted(set(dims)), "dimension census")
    print(json.dumps(results, indent=2, sort_keys=True))
