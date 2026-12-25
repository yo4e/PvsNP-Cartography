"""Direct additive truth tables. No spectrum test, interpolation or search imports."""
from collections import Counter
import json
from pathlib import Path


def check(ok):
    if not ok:
        raise ArithmeticError("ambient control failed")


def product(a, b):
    # Carryless product, then polynomial division by X^7+X+1.
    r = 0
    for j in range(7):
        if b & (1 << j):
            r ^= a << j
    while r >= 128:
        r ^= 0x83 << (r.bit_length() - 8)
    return r


T = [[product(a, b) for b in range(128)] for a in range(128)]


def times(x, y):
    # Low seven bits encode 1, high seven encode u with u^2 = 1+u.
    a, b = x & 127, x >> 7
    c, d = y & 127, y >> 7
    ac = T[a][c]
    return (ac ^ T[b][d]) | ((T[a ^ b][c ^ d] ^ ac) << 7)


def power(x, exponent):
    r = 1
    for bit in bin(exponent)[2:]:
        r = times(r, r)
        if bit == '1':
            r = times(r, x)
    return r


def anf(table):
    t = table.copy()
    step = 1
    while step < len(t):
        for lo in range(0, len(t), 2 * step):
            for j in range(lo, lo + step):
                t[j + step] ^= t[j]
        step *= 2
    return t


def degree(table):
    return max(i.bit_count() for i, v in enumerate(anf(table)) if v)


def span_size(seq):
    span = {0}
    for v in seq:
        span |= {x ^ v for x in span}
    return len(span)


def evaluate(row, norms, inverses):
    points, values = row['points'], row['values']
    check(len(set(points)) == len(points) == len(values))
    check(all(0 <= x < 128 for x in points + values))
    flag = set(points[:16])
    check(0 in flag and span_size(flag) == 16)
    r = [0] * 128
    for p, v in zip(points, values):
        r[p] = v
    check(r[0] == 1)
    supp = {y for y, v in enumerate(r) if v}
    union = supp | flag
    check(len(union) <= 32)
    check(all(any(y ^ u not in union for y in union) for u in range(1, 128)))
    # Evaluate the actual quotient, independently checking field products.
    u = [times(inverses[x], 1 ^ r[n]) for x, n in enumerate(norms)]
    h = [int(n in flag) for n in norms]
    check(u[0] == 0 and h[0] == 1)
    miss = Counter()
    for x in range(1, len(u)):
        wrong = times(u[x], x) != 1
        check(wrong == (norms[x] in supp))
        miss[int(wrong), h[x]] += 1
    check(sum(miss.values()) == 16383)
    check(16383 - miss[0, 0] == 129 * (len(union) - 1) <= 16383 // 4)
    check((degree(r), degree(u), degree(h)) == (4, 7, 6))
    top = [v for j, v in enumerate(anf(r)) if j.bit_count() == 4]
    check(span_size(top) == 128)
    # A free perturbation can remove ALL flag-only errors without
    # changing the charged support. Test all 128 choices directly.
    hist = Counter()
    for c in range(128):
        t = [v ^ (T[c][j] if j in flag else 0) for j, v in enumerate(r)]
        check({j for j, v in enumerate(t) if v} | flag == union)
        hist[sum(bool(v) for v in t)] += 1
    check(max(hist) == len(union) and sum(hist.values()) == 128)
    return dict(seed_support_including_pin=[len(supp), len(flag), len(union)],
                nonzero_inputs=dict(correct=miss[0, 0], inverse_only=miss[1, 0],
                                    flag_only=miss[0, 1], both=miss[1, 1],
                                    joint_errors=16383-miss[0, 0]),
                degrees_R_U_flag=[degree(r), degree(u), degree(h)],
                top_rank=7, perturbed_inverse_support_histogram=dict(hist))


def run():
    check(all(len(set(row)) == 128 for row in T[1:]))
    norms = [power(x, 129) for x in range(16384)]
    inverses = [power(x, 16382) for x in range(16384)]
    check(Counter(norms) == {0: 1, **{i: 129 for i in range(1, 128)}})
    check(all(times(x, inverses[x]) == 1 for x in range(1, 16384)))
    data = json.loads(Path(__file__).with_name('seeds.json').read_text())
    return {k: evaluate(v, norms, inverses) for k, v in data.items()}


if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, indent=2))
