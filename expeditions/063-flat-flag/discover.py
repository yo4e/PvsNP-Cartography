"""Construct pinned seven-bit residuals by interpolation on two-flat blocks."""

from collections import Counter
from functools import reduce
from itertools import combinations
import json
from operator import xor


def check(condition):
    if not condition:
        raise ArithmeticError("construction check failed")


def mul(x, y):
    out = 0
    while y:
        if y & 1:
            out ^= x
        x <<= 1
        if x & 128:
            x ^= 0x83
        y >>= 1
    return out


E = range(128)
M = [[mul(x, y) for y in E] for x in E]
P = [[1] for x in E]
for x in E:
    for _ in range(127):
        P[x].append(M[x][P[x][-1]])
    check(not x or P[x][-1] == 1)
trace = [reduce(xor, (P[x][1 << j] for j in range(7))) for x in E]


def divide(x, y):
    check(y != 0)
    return M[x][P[y][126]]


def planes():
    """Binary planes up to multiplication by a nonzero scalar."""
    seen = set()
    for z in range(1, 128):
        for x in range(1, z):
            y = x ^ z
            if x < y < z and (x, y, z) not in seen:
                for k in range(1, 128):
                    seen.add(tuple(sorted((M[k][x], M[k][y], M[k][z]))))
                yield (0, x, y, z)


def fibers(W, c):
    out = {}
    for x in E:
        if not trace[M[c][x]]:
            z = 1
            for w in W:
                z = M[z][x ^ w]
            out.setdefault(z, []).append(x)
    check(len(out) == 16 and all(len(v) == 4 for v in out.values()))
    return out


def candidates(block, counts):
    for points in combinations(sorted(set(block) - {0}), 8):
        counts["nine_sets"] += 1
        p = q = r = 0
        for z in points:
            r ^= M[z][q]
            q ^= M[z][p]
            p ^= z
        if r or not q:
            continue
        A = {}
        for z in (0,) + points:
            den = 1
            for t in (0,) + points:
                if t != z:
                    den = M[den][z ^ t]
            A[z] = divide(M[z][z] ^ M[p][z] ^ q, den)
        if not all(A.values()):
            continue
        counts["interpolants"] += 1
        for u, v in combinations(points, 2):
            if u ^ v not in A or u ^ v <= v:
                continue
            U = (0, u, v, u ^ v)
            rest = sorted(set(A) - set(U))
            groups = {}
            for z in rest:
                groups.setdefault(min(z ^ i for i in U), []).append(z)
            bins = sorted(groups.values(), key=lambda b: (len(b), b))
            if list(map(len, bins)) != [1, 2, 2]:
                continue
            counts["plane_choices"] += 1
            yield A, U, bins


def finish(block, A, U, s, x, B, counts, anchor):
    # Extend B on U by the three missing affine checks.
    coords = {0: 0}
    for j, z in enumerate((U[1], U[2], s, x)):
        coords.update({k ^ z: w | (1 << j) for k, w in coords.items()})
    check(len(coords) == 16)
    D = dict(B)
    D.update({z: 0 for z in U})
    for z, val in B.items():
        D[0] ^= val
        for i in (0, 1):
            if coords[z] >> i & 1:
                D[U[i + 1]] ^= val
                D[0] ^= val
    for f in (A, D):
        check(reduce(xor, f.values()) == 0)
        for j in range(4):
            check(reduce(xor, (f[z] for z in f if coords[z] >> j & 1), 0) == 0)
    # A common shift on U preserves the affine checks. Either erase
    # the first nonzero point there, or minimize weight over all shifts.
    flag = sorted(y for z in U for y in block[z])
    votes = {y: D[z] ^ divide(A[z], y) for z in U for y in block[z] if y}
    if anchor:
        shift = votes[flag[1]]
    else:
        score = Counter(votes.values())
        shift = min(score, key=lambda t: (-score[t], t))
    for z in U:
        D[z] ^= shift
    R = {y: divide(A[z] ^ M[y][D[z]], A[0]) for z in A for y in block[z]}
    support = sorted(y for y in R if R[y])
    union = sorted(set(flag) | set(support))
    check(R[0] == 1 and len(union) <= 32)
    check(all(u ^ v in flag for u in flag for v in flag))
    coeff = {e: reduce(xor, (M[R[y]][P[y][127-e]] for y in support))
             for e in range(1, 128)}
    cost = max(2 * e.bit_count() + (e & -e).bit_length() - 1
               for e in coeff if coeff[e])
    check(cost == 8)
    return dict(prefix=dict(counts), flag=flag, inverse_size=len(support),
                union_size=len(union), union=union, R=[R[y] for y in union],
                A=sorted(A.items()), B=sorted(D.items()))


def discover():
    counts = Counter()
    found = {}
    for W in planes():
        for c in range(1, 128):
            if any(trace[M[c][w]] for w in W):
                continue
            counts["orientations"] += 1
            block = fibers(W, c)
            for A, U, (one, pair, other) in candidates(block, counts):
                s = one[0]
                roots = {z: [divide(A[z], y) for y in block[z]]
                         for z in A if z not in U}
                for (i, j), (x, y) in ((pair, other), (other, pair)):
                    for left in reversed(roots[i]):
                        for right in reversed(roots[j]):
                            counts["pair_tests"] += 1
                            m = left ^ right
                            if m not in roots[s]:
                                continue
                            counts["matches"] += 1
                            B = {s: m, i: left, j: right}
                            if not found:
                                # One free choice. Use the third point
                                # of the remaining block in numeric order.
                                v = roots[x][2]
                                data = finish(block, A, U, s, x,
                                              {**B, x: v, y: m ^ v}, counts, True)
                                found["first"] = dict(W=W, c=c, **data)
                            for v in roots[x]:
                                if m ^ v not in roots[y]:
                                    continue
                                counts["five_blocks"] += 1
                                data = finish(block, A, U, s, x,
                                              {**B, x: v, y: m ^ v}, counts, False)
                                if "all_five" not in found:
                                    found["all_five"] = dict(W=W, c=c, **data)
                                if data["inverse_size"] <= 28:
                                    found["smaller"] = dict(W=W, c=c, **data)
                                    return found
    raise ArithmeticError("targets not found")


if __name__ == "__main__":
    print(json.dumps(discover(), indent=2, sort_keys=True))
