"""Recompute finite-scalar.json by nonzero evaluation and Walsh sums.

Requires Python 3.10+ and NumPy. Does not call the C++ evaluator.
"""
from pathlib import Path
import json

import numpy as np


def check(condition):
    if not condition:
        raise ValueError("unexpected scalar spectrum or evaluation")


def field_order(poly):
    order = [1]
    for _ in range(127):
        x = 2 * order[-1]
        order.append(x if x < 128 else x ^ poly)
    check(order[-1] == 1 and sorted(order[:-1]) == list(range(1, 128)))
    return np.array(order[:-1], dtype=np.int32)


def allowed():
    # Recover the maximal representatives by filtering cyclic strings.
    out = set()
    for e in range(1, 128):
        s = f"{e:07b}"
        orbit = [s[i:] + s[:i] for i in range(7)]
        if all(2 * s.count("1") + 7 - len(t.rstrip("0")) <= 8 for t in orbit):
            out.add(int(max(orbit), 2))
    check(sorted(out) == [64, 72, 80, 84, 100])
    return sorted(out - {64})


def tables(poly, exponents):
    order = field_order(poly)
    # The field-element encoding used for output columns is additive.
    # The nonzero INPUTS, nonzero COEFFICIENTS are indexed by generator logs.
    def orbit_sum(e):
        idx = e * np.arange(127)[None, :] + np.arange(127)[:, None]
        tr = np.bitwise_xor.reduce([order[(idx << i) % 127] for i in range(7)])
        check(set(np.unique(tr)) == {0, 1})
        mat = np.zeros((128, 128), dtype=np.int16)
        mat[1:, order] = tr
        return mat
    return [orbit_sum(e) for e in exponents]


def walsh_weights(bits):
    # For each nonlinear polynomial, visit all 128 linear corrections.
    h = 1 - 2 * bits
    for i in range(7):
        v = h.reshape(-1, 2, 1 << i)
        a = v[:, 0, :].copy()
        v[:, 0, :] += v[:, 1, :]
        v[:, 1, :] = a - v[:, 1, :]
    # Residual includes the pinned 1, so it counts zeros of the trace sum.
    return ((128 + h) // 2).ravel()


def census():
    # Different modulus and order. Only the four nonlinear terms are
    # normalized. The all-linear case is counted without normalization.
    tabs = tables(0b10001001, allowed())
    hist = np.zeros(129, dtype=np.int64)
    hist[64], hist[128] = 127, 1
    for i, pivot in enumerate(tabs):
        suffix = pivot[1:2]
        # Stream one free coefficient if the suffix has three free terms.
        free = tabs[i + 1:]
        for t in free[:2]:
            suffix = (suffix[:, None, :] ^ t[None, :, :]).reshape(-1, 128)
        batches = (suffix ^ row for row in free[2]) if len(free) == 3 else [suffix]
        for batch in batches:
            hist += 127 * np.bincount(walsh_weights(batch), minlength=129)
    return {str(k): int(v) for k, v in enumerate(hist) if v}


def check_example(data):
    order = list(field_order(data["field_modulus"]))
    bits = np.full(128, 1, dtype=np.int16)
    for tab, c in zip(tables(data["field_modulus"], data["trace_exponents"]),
                      data["minimum_example_coefficients"], strict=True):
        if c:
            bits ^= tab[order.index(c) + 1]
    check(bits[0] == 1 and int(bits.sum()) == data["minimum"])
    control = np.bitwise_xor.reduce([t[1] for t in tables(131, [19, 21, 9, 1])])
    check(control[0] == 0 and int(control.sum()) == 28)


def main():
    data = json.loads(Path(__file__).with_name("finite-scalar.json").read_text())
    true = census()
    check(len(true) == 17 and true == data["pinned_support_histogram"])
    check(sum(true.values()) == 2**35 == data["pinned_count"])
    check((data["normalized_count"] - 1) * 127 + 1 == 2**35)
    check(min(map(int, true)) == data["minimum"] == 36)
    check(data["support_at_most_32"] == 0)
    check_example(data)
    print("Walsh replay matched all 17 bins and the pinned example.")


if __name__ == "__main__":
    main()
