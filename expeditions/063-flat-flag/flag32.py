"""Check the canonical seven-bit cubic directly, including all affine planes."""
from collections import Counter
from itertools import combinations
import json


def check(ok):
    if not ok:
        raise ArithmeticError("bad canonical flag")


def indicator(n):
    a, b, c, d, e, f, z = [(n >> i) & 1 for i in range(7)]
    g = (1 ^ b) * ((1 ^ c ^ d) * (1 ^ e ^ f) ^ c*d)
    return g ^ z * (a*b ^ c*d ^ e*f)


def check_support():
    S = {x for x in range(128) if indicator(x)}
    shifts = Counter(len(S & {y ^ x for y in S}) for x in range(1, 128))
    check(len(S) == 32 and set(shifts) == {4, 8, 16})
    pivots = {}
    for mask in range(128):
        if mask.bit_count() > 2:
            continue
        row = sum(1 << x for x in S if mask & x == mask)
        while row:
            k = row.bit_length()
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    check(len(pivots) == 24)
    graph = {x: set() for x in range(1, 128)}
    planes = set()
    for a, b, c in combinations(sorted(S), 3):
        d = a ^ b ^ c
        if d in S:
            planes.add(tuple(sorted([a, b, c, d])))
            graph[a ^ b].update((a ^ c, b ^ c))
            graph[a ^ c].update((a ^ b, b ^ c))
            graph[b ^ c].update((a ^ b, a ^ c))
    linked = {1}
    while True:
        more = linked.union(*(graph[x] for x in linked))
        if more == linked:
            break
        linked = more
    check(len(linked) == 127)
    return dict(size=len(S), intersections=dict(shifts), quadratic_rank=len(pivots),
                planes=len(planes), linked=len(linked))


if __name__ == "__main__":
    print(json.dumps(check_support(), sort_keys=True, indent=2))
