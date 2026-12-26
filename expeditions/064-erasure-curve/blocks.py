"""Test the block identities on a monomial basis of the full capped space."""
from functools import reduce
from operator import xor
import json


def require(ok):
    if not ok:
        raise ArithmeticError("block identity failed")


def audit(a, b, modulus, basis):
    D = 2*a-2
    q, M = 1 << b, 1 << D
    cap = a*(b-2*a+1)-1

    def mul(x, y):
        z = 0
        for i in range(b-1, -1, -1):
            z <<= 1
            if z >= q:
                z ^= modulus
            if y >> i & 1:
                z ^= x
        return z

    W = [0]
    for u in basis:
        W += [y ^ u for y in W]
    require(len(W) == len(set(W)) == M)
    # T evaluated as a product and expanded as a polynomial.
    T = [1]
    for w in W:
        T = [mul(w, x) ^ y for x, y in zip(T + [0], [0] + T)]
    tail = [(i, v) for i, v in enumerate(T[:-1]) if v]
    require(T[-1] == 1 and T[1] and all(i.bit_count() == 1 for i, _ in tail))
    K = sorted({reduce(mul, (y ^ w for w in W), 1) for y in range(q)})
    require(len(K) == q//M)
    # All b ambient coordinate indicators restricted to K span its dual.
    checks = [list(range(len(K)))]
    checks += [[j for j, z in enumerate(K) if z >> i & 1] for i in range(b)]
    remainder = [[1] + [0]*(M-1) for z in K]
    allowed = 0
    failures = []
    for e in range(q):
        # Each row is Y^e modulo T(Y)+z, coefficient of 1 first.
        A = [row[0] for row in remainder]
        zA = [mul(z, v) for z, v in zip(K, A)]
        errors = 0
        for group in checks:
            errors += sum(bool(reduce(xor, (remainder[j][i] for j in group), 0))
                          for i in range(M))
            errors += bool(reduce(xor, (zA[j] for j in group), 0))
        errors += bool(reduce(xor, (reduce(mul, [z]*7, v) for z, v in zip(K, A)), 0))
        if not e or a*e.bit_count() + (e & -e).bit_length()-2 <= cap:
            require(not errors)
            allowed += 1
        elif errors:
            failures.append(e)
        for j, z in enumerate(K):
            c = remainder[j].pop()
            remainder[j].insert(0, mul(c, z))
            if c:
                for i, v in tail:
                    remainder[j][i] ^= mul(c, v)
    require(failures)
    return dict(a=a, b=b, modulus=modulus, W_basis=basis, labels=len(K),
                allowed=allowed, identities_failed=0,
                excluded_with_failed_identity=len(failures), first_excluded_failure=failures[0])


if __name__ == '__main__':
    rows = [audit(2, 7, 131, [1, 2]), audit(2, 7, 131, [11, 103]),
            audit(3, 9, 515, [1, 2, 4, 8]), audit(3, 9, 515, [5, 12, 114, 305])]
    print(json.dumps(rows, indent=2, sort_keys=True))
