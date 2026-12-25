"""A second, restricted search using matched moments in three parallel slices."""
from itertools import chain
from pathlib import Path
import json
from discover import M, P, divide, check

# First nine six-dimensional bases from the exploratory C++ search.
BASES = [(40,88,44,38,108,36), (80,14,114,24,20,96), (48,56,28,68,42,108),
         (16,74,24,76,116,10), (28,62,48,12,26,100), (86,44,8,70,58,18),
         (84,38,66,76,118,74), (8,34,20,86,22,78), (48,118,78,82,12,58)]


def norm(v):
    for a in v:
        if a:
            row = M[divide(1, a)]
            return bytes(row[x] for x in v)
    return bytes(v)


def add(x, y, h):
    row = M[h]
    return bytes(a ^ row[b] for a, b in zip(x, y))


def frames(points, offset, weight, col):
    for mask in range(256):
        if mask.bit_count() != weight:
            continue
        xs = [points[offset + i] for i in range(8) if mask >> i & 1]
        a, b = xs[:2]
        base = add(col[a], col[b], 1)
        yield xs, [add(add(col[c], col[a], 1), base, divide(c ^ a, b ^ a))
                   for c in xs[2:]]


def common(left, right):
    # Reduce the concatenation, carrying the contribution of the left slice.
    pivots = {}
    for j, x in enumerate(chain(left, right)):
        y = x if j < len(left) else bytes(9)
        for i in range(9):
            if not x[i]:
                continue
            if i not in pivots:
                pivots[i] = (norm(x), add(bytes(9), y, divide(1, x[i])))
                break
            a, b = pivots[i]
            y = add(y, b, x[i])
            x = add(x, a, x[i])
        else:
            if any(y):
                yield norm(y)


def solve(xs):
    rows = [bytes(P[x][127-e] for x in xs) + b'\0' for e in range(1, 128)
            if 2 * e.bit_count() + (e & -e).bit_length() - 1 > 8]
    rows += [bytes(int(j == k) for j in range(32)) + bytes([int(k == 0)])
             for k in (0, 15)]
    pivots = {}
    for v in rows:
        for i in range(32):
            if not v[i]:
                continue
            if i not in pivots:
                pivots[i] = norm(v)
                break
            v = add(v, pivots[i], v[i])
        else:
            if v[-1]:
                return None
    out = [0]*32
    for i in sorted(pivots, reverse=True):
        v = pivots[i]
        out[i] = v[-1]
        for j in range(i+1, 32):
            out[i] ^= M[v[j]][out[j]]
    return out


def search():
    pairs = candidates = 0
    for basis in BASES:
        pts = [0]
        for a in basis:
            pts += [y ^ a for y in pts]
        check(len(set(pts)) == 64)
        cols = {}
        for j, x in enumerate(pts):
            v = [(j >> k) & 1 for k in range(4)]
            cols[x] = bytes(v + [x*t for t in v] + [P[x][7]])
        left, right, low, high = [list(frames(pts, o, w, cols))
                                  for o, w in [(16, 5), (32, 5), (48, 3), (56, 3)]]
        for a, av in left:
            for b, bv in right:
                pairs += 1
                for v in common(av, bv):
                    i = next(k for k in range(9) if v[k])
                    def project(x):
                        return norm(add(x, v, x[i]))
                    index = {}
                    for c, cv in low:
                        index.setdefault(project(cv[0]), []).append(c)
                    for d, dv in high:
                        for c in index.get(project(dv[0]), []):
                            candidates += 1
                            xs = pts[:16] + a + b + c + d
                            result = solve(xs)
                            if result:
                                return dict(pairs=pairs, candidates=candidates, basis=basis,
                                            seed=dict(points=xs, values=result))
    raise ArithmeticError("expected a pinned match")


if __name__ == "__main__":
    record = search()
    check(record["seed"] == json.loads(Path(__file__).with_name("seeds.json").read_text())["split"])
    print(json.dumps(record, indent=2, sort_keys=True))
