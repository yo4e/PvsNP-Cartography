"""Finite controls for joint-symbol, arbitrary-output approximation to inversion."""
import itertools
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
EXPEDITIONS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXPEDITIONS / "050-uniform-recursive-degree"))
from recursive_geometry import BinaryField, xor


def require(condition, message):
    if not condition:
        raise ValueError(message)


def degree(values):
    table = list(values)
    for bit in range((len(table) - 1).bit_length()):
        for index in range(len(table)):
            if index & (1 << bit):
                table[index] ^= table[index ^ (1 << bit)]
    return max((i.bit_count() for i, v in enumerate(table) if v), default=-1)


def subspaces(n, h):
    level = {frozenset([0])}
    for _ in range(h):
        level = {space | frozenset(a ^ x for x in space)
                 for space in level for a in range(1, 1 << n) if a not in space}
    return level


def coordinates(space):
    points = [0]
    span = {0}
    for value in sorted(space):
        if value not in span:
            points.extend([x ^ value for x in points])
            span = set(points)
    return points


def fix_on_affine_basis(values, shift):
    """Solve the affine parity checks after translating basis {0,e_1,...,e_h}."""
    h = (len(values) - 1).bit_length()
    corrected = values.copy()
    totals = []
    for i in range(h):
        correction = xor(v for x, v in enumerate(values) if (x ^ shift) & (1 << i))
        corrected[shift ^ (1 << i)] ^= correction
        totals.append(correction)
    corrected[shift] ^= xor(values) ^ xor(totals)
    require(degree(corrected) <= h - 2, "coordinate Möbius degree after correction")
    return corrected


def run(n):
    field = BinaryField(n)
    size = field.bound
    inverse = [0] + [field.inv(x) for x in range(1, size)]
    require(all(xor(v for x, v in enumerate(inverse) if field.trace(field.mul(x, b))) == b
                for b in range(size)), "trace syndrome identity")
    full = fix_on_affine_basis(inverse, 3)
    require(full[0] == 0 and sum(v != w for v, w in zip(full, inverse)) == n + 1,
            "pinned full-field endpoint")
    for x in range(1, size):
        misses = sum(field.mul(c, full[field.mul(c, x)]) != inverse[x] for c in range(1, size))
        require(misses == n + 1, "rescaled pointwise optimum")
    cosets = 0
    for h in range(2, n):
        for space in subspaces(n, h):
            coord = coordinates(space)
            unused = set(range(size)) - space
            while unused:
                a = min(unused)
                sites = [a ^ x for x in coord]
                unused.difference_update(sites)
                word = [inverse[x] for x in sites]
                require(xor(word) != 0, "sum on off-zero flat")
                for linear in range(1, 1 << h):
                    for parity in (0, 1):
                        require(xor(v for i, v in enumerate(word)
                                    if (i & linear).bit_count() % 2 == parity) != 0,
                                "complementary hyperplane obstruction")
                patched = fix_on_affine_basis(word, 0)
                require(sum(u != v for u, v in zip(patched, word)) == h + 1,
                        "exact local endpoint")
                cosets += 1
    record = {"n": n, "pinned_endpoint_misses": n + 1, "off_zero_cosets_checked": cosets}
    if n in (2, 3):
        words = itertools.product(range(size), repeat=n if n == 3 else 0)
        minimum = size
        checked = 0
        for linear in words:
            for constant in range(size):
                candidate = [constant ^ xor(v for j, v in enumerate(linear) if (x >> j) & 1)
                             for x in range(size)]
                minimum = min(minimum, sum(v != w for v, w in zip(inverse, candidate)))
                checked += 1
        require(minimum == n + 1, "independent exhaustive unrestricted distance")
        record.update(exhaustive_words=checked, exhaustive_minimum=minimum)
    return record


if __name__ == "__main__":
    print(json.dumps([run(n) for n in range(2, 6)], indent=2))
