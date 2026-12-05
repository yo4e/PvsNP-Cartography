"""Exhaust small exact-or-zero inverses, then check explicit optimal masks."""
import json
import math
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
EXPEDITIONS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXPEDITIONS / "050-uniform-recursive-degree"))
sys.path.insert(0, str(EXPEDITIONS / "053-root-distance"))
from recursive_geometry import BinaryField, require
from field_check import anf_degree


def optimum(k):
    # ceil(sqrt(4*k)) with integer arithmetic.
    return math.isqrt(4 * k - 1) - 1


def check(k):
    field = BinaryField(k)
    points = range(field.bound)
    inverse = [field.inv(x) if x else 0 for x in points]
    minimum = optimum(k)
    w = min(range(2, k + 1), key=lambda j: j + (k + j - 1) // j)
    e = sum(1 << (i * k // w) for i in range(w))
    c = next(1 << i for i in range(k) if field.trace(1 << i))
    mask = [field.trace(field.mul(c, field.power(x, e))) for x in points]
    word = [inverse[x] if mask[x] else 0 for x in points]
    require(mask[0] == 0 and mask[1] == 1, "mask at zero and one")
    require(anf_degree(word) == minimum, "attaining example degree")
    result = {
        "k": k, "optimum": minimum, "exponent": e,
        "trace_coefficient": c, "attaining_support": sum(mask),
    }
    if k <= 4:
        histogram = Counter()
        # Each subset of F* determines exactly one eligible word.
        # Bit zero in 'support' denotes field element one.
        for support in range(1, 1 << (field.bound - 1)):
            values = [0] + [
                inverse[x] if support >> (x - 1) & 1 else 0 for x in range(1, field.bound)
            ]
            histogram[anf_degree(values)] += 1
        require(min(histogram) == minimum, "exhaustive minimum")
        require(sum(histogram.values()) == (1 << (field.bound - 1)) - 1, "mask count")
        result["all_nonempty_masks_by_degree"] = dict(sorted(histogram.items()))
    return result


if __name__ == "__main__":
    print(json.dumps([check(k) for k in range(2, 11)], indent=2))
