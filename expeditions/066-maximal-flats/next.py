"""Direct finite checks for the Boolean construction at b = s + 2a + 2."""
from collections import Counter
import json


def check(value):
    if not value:
        raise ArithmeticError("next-boundary check failed")


def tables(b):
    # Try monic polynomials with constant 1 in increasing bit order.
    q = 1 << b
    for modulus in range(q+1, 2*q, 2):
        exp, log = [], [-1]*q
        x = 1
        while log[x] == -1:
            log[x] = len(exp)
            exp.append(x)
            x <<= 1
            if x >= q:
                x ^= modulus
        if x == 1 and len(exp) == q-1:
            return modulus, exp, log
    raise ArithmeticError("no primitive polynomial")


def case(a, s):
    m = 2*a+2
    t = a+2
    b = m+s
    q = 1 << b
    n = q-1
    modulus, exp, log = tables(b)

    def mul(u, v):
        return exp[(log[u]+log[v]) % n] if u and v else 0

    def power(x, e):
        return exp[(log[x]*e) % n] if x else 0

    def frob(x, i):
        return power(x, 1 << (i % b))

    def trace(x):
        z = 0
        for _ in range(b):
            z = mul(z, z) ^ x
        check(z in (0, 1))
        return z

    tr = [trace(x) for x in range(q)]

    def evaluate(L, x):
        y = 0
        for i, c in enumerate(L):
            if c:
                y ^= mul(c, frob(x, i)) ^ frob(mul(c, x), -i)
        return y

    def radical(L):
        # Enumerate the zero set of the linear map by its columns.
        col = [evaluate(L, 1 << i) for i in range(b)]
        z = [0]
        for c in col:
            z += [v ^ c for v in z]
        return [x for x, v in enumerate(z) if not v]

    chain = []
    if s == 1:
        L = []
        K = list(range(q))
    elif s == 2:
        L = [0]*t + [1]
        K = radical(L)
        check(len(K) == q)
    else:
        L = [0, 1]
        K = radical(L)
        check(len(K) == 1 << (2-b % 2))
        for k in range(1, t):
            c = next(c for c in range(1, q)
                     if all(not tr[mul(power(c, -2), z)] for z in K))
            chain.append(c)
            old = L
            u = L + [0, 0]
            L = [0] + [mul(c, u[i-1] ^ mul(u[i], frob(c, i))) ^
                       frob(u[i], -1) ^ mul(frob(u[i+1], -1), frob(c, i))
                       for i in range(1, k+2)]
            for i in range(b):
                x = 1 << i
                y = evaluate(old, mul(x, x) ^ mul(c, x))
                check(evaluate(L, x) == frob(y, -1) ^ mul(c, y))
            K = radical(L)
            check(len(K) == 1 << (2*k+2-b % 2) and L[-1])

    def bit(x):
        if s == 1:
            return tr[power(x, (1 << (t-1)) + 1)]
        y = 0
        for i in range(1, t+1):
            z = mul(L[i], power(x, (1 << i) + 1))
            for j in range(i):
                y ^= frob(z, t-i+j)
        check(y in (0, 1))
        return y

    Z = [x for x in K if bit(x) == 0]
    functional = shift = None
    cuts = {}
    if b % 2:
        S = Z
        marked = set(Z)
        # The shift is a witness of balanced restriction on K.
        check(len(Z) * 2 == len(K))
        shift = next(w for w in K if all(x ^ w not in marked for x in Z))
        if s == 1:
            check(shift == 1)
    else:
        # Half counts for all nonzero restrictions of binary masks.
        sums = [0]*q
        for x in Z:
            sums[x] = 1
        for i in range(b):
            for x in range(q):
                if x & (1 << i):
                    u = x ^ (1 << i)
                    sums[u], sums[x] = sums[u]+sums[x], sums[u]-sums[x]
        counts = Counter((len(Z)+v)//2 for v in sums)
        copies = q // len(K)
        check(counts.pop(len(Z)) == copies)
        check(all(c % copies == 0 for c in counts.values()))
        cuts = {k: c//copies for k, c in counts.items()}
        check(sum(cuts.values()) == len(K)-1)
        check(set(cuts) == {1 << m, (1 << m) - (1 << (t-1))})
        # Keep the first coordinate hyperplane meeting the budget.
        functional = next(1 << i for i in range(b)
                          if len(Z)+sums[1 << i] <= 2 << m)
        S = [x for x in Z if not x & functional]
        check(2*len(S) == len(Z)+sums[functional])
        check(2*sum(not x & functional for x in K) == len(K))

    bits = [0]*q
    for x in S:
        bits[x] = 1
    for i in range(b):
        for x in range(q):
            if x & (1 << i):
                bits[x] ^= bits[x ^ (1 << i)]
    direct = max(x.bit_count() for x, bit_value in enumerate(bits) if bit_value)

    # Compute the positive canonical coefficients of the indicator of S.
    # Squaring rotates exponents, so one moment per cyclic orbit suffices.
    seen = set()
    nonzero = []
    terms = [log[x] for x in S if x]
    for i in range(1, q):
        if i in seen:
            continue
        c = int(i == n and 0 in S)
        for x in terms:
            c ^= exp[(-i*x) % n]
        j = i
        while j not in seen:
            seen.add(j)
            if c:
                nonzero.append(j)
            j = (j << 1) % n or n
    check(len(seen) == n and 0 in S and nonzero)
    degree = max(j.bit_count() for j in nonzero)
    cost = max(a*j.bit_count() + (j & -j).bit_length() - 2 for j in nonzero)
    check(len(S) <= 1 << m and degree == direct == s+1 and cost == a*(s+2))
    return dict(a=a, s=s, b=b, modulus=modulus, stages=chain,
                paired_coefficients=L[1:], kernel=len(K), zeros=len(Z),
                hyperplane_mask=functional, proper_cuts=cuts, shift=shift,
                support=len(S), degree=degree,
                cost=cost, nonconstant_terms=len(nonzero))


if __name__ == '__main__':
    print(json.dumps([case(a, s) for a in (3, 4) for s in range(1, 6)],
                     indent=2, sort_keys=True))
