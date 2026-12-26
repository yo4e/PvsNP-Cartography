"""Compute the full kernel of the raw moment tests on a fixed H via interpolation."""
import json
from itertools import combinations


def require(test):
    if not test:
        raise ArithmeticError("unexpected dimension or kernel")


def experiment(a, b, modulus, basis):
    q = 1 << b
    h = 2*a + 2
    N = 1 << h
    limit = a*(b-2*a+1)-1

    def product(x, y):
        result = 0
        while x:
            if x & 1:
                result ^= y
            y <<= 1
            x >>= 1
            if y & q:
                y ^= modulus
        return result

    # Validate a complete primitive-power cycle, independently of the
    # small-field witness code. This certifies a field with q elements.
    logs = [-1]*q
    powers = []
    for generator in range(2, q):
        y = 1
        powers = []
        while y and (not powers or y != 1) and len(powers) < q:
            logs[y] = len(powers)
            powers.append(y)
            y = product(y, generator)
        if len(powers) == q-1 and y == 1:
            break
    require(set(powers) == set(range(1, q)) and y == 1)
    powers = powers * 2
    H = [0]
    for x in basis:
        H += [x ^ y for y in H]
    require(len(set(H)) == N and max(H) < q and len(basis) == h)

    # p_0 is zero (the pin is included). No folded exponent formula.
    sums = [0]*(q+N)
    for x in H[1:]:
        step = logs[x]
        for d in range(1, len(sums)):
            sums[d] ^= powers[(step*d) % (q-1)]

    # The actual cost is tested on e, the residual exponent on E.
    # Columns correspond to unrestricted polynomial coordinates on H.
    pivots, zeros = {}, set(range(N))
    forbidden = []
    tests = 0
    for e in range(1, q):
        cost = a*e.bit_count() + (e & -e).bit_length()-2
        if cost <= limit:
            continue
        tests += 1
        j = q - 1 - e
        forbidden.append(j)
        row = {i: sums[j+i] for i in range(N) if sums[j+i]}
        zeros.difference_update(row)
        while row:
            k = min(row)
            scale = logs[row[k]]
            if k not in pivots:
                pivots[k] = {i: (logs[x]-scale) % (q-1) for i, x in row.items()}
                break
            for i, ell in pivots[k].items():
                value = row.get(i, 0) ^ powers[scale+ell]
                if value:
                    row[i] = value
                else:
                    row.pop(i, None)

    allowed = {0} | {1 << i for i in range(h-1)}
    allowed |= {(1 << i) + (1 << j) for i, j in combinations(range(h), 2) if i <= a}
    allowed |= {1 + (1 << i) + (1 << j) for i, j in combinations(range(1, h), 2)}
    require(zeros == allowed == set(range(N)) - pivots.keys())
    # Separately interpolate each listed term on W-cosets. Check that
    # the projection to constant terms retains every raw cap constraint.
    projections = []
    if a >= 3:
        for directions in (basis[:a], basis[-a:]):
            W = [0]
            for v in directions:
                W += [x ^ v for x in W]
            blocks = {min(y ^ u for u in W) for y in H}
            require(len(blocks) == N//len(W))
            for e in allowed:
                moment = [0]*q
                for rep in blocks:
                    if not rep:
                        value = int(e == 0)
                    else:
                        # For Y in the block, the Lagrange weight at 0
                        # is the product of the other points divided by
                        # the product of all nonzero W elements.
                        total = sum(logs[rep ^ v] for v in W) - sum(logs[v] for v in W[1:])
                        value = 0
                        for v in W:
                            value ^= powers[(total + (e-1)*logs[rep ^ v]) % (q-1)]
                    if not value:
                        continue
                    for v in W:
                        y = rep ^ v
                        moment[0] ^= value
                        if y:
                            for j in forbidden:
                                if j:
                                    moment[j] ^= powers[(logs[value]+j*logs[y]) % (q-1)]
                require(all(moment[j] == 0 for j in forbidden))
            projections.append(directions)
    return dict(a=a, b=b, modulus=modulus, generator=generator, basis=basis,
                projection_bases=projections,
                H_size=N, tests=tests, limit=limit, rank=len(pivots),
                dimension=len(allowed), pin_free_dimension=len(allowed)-1)


if __name__ == '__main__':
    data = []
    for a, b, f in [(2, 7, 131), (2, 8, 283), (3, 9, 515), (3, 10, 1033), (3, 11, 2053)]:
        for mask in (0, (1 << (b-1)) | (1 << (2*a+2))):
            data.append(experiment(a, b, f, [(1 << j) ^ (mask if j % 3 else 0)
                                               for j in range(2*a+2)]))
    print(json.dumps(data, indent=2, sort_keys=True))
