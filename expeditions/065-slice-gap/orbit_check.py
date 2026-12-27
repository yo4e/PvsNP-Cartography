"""Verify the explicit maximum-zero example separately from its C++ search."""
from collections import Counter
from pathlib import Path
import json


def check(ok):
    if not ok:
        raise ArithmeticError("failed orbit certificate")


def mul(x, y):
    ans = 0
    while y:
        if y & 1:
            ans ^= x
        x <<= 1
        if x >= 512:
            x ^= 529
        y >>= 1
    return ans


def trace(x):
    z = x
    for _ in range(8):
        z = mul(z, z) ^ x
    return z


def main():
    z = 1
    field = set()
    for _ in range(511):
        field.add(z)
        z = mul(z, 2)
    check(field == set(range(1, 512)) and z == 1)
    lines = Path('orbit.txt').read_text(encoding='utf-8').splitlines()
    coeffs = {int(e): int(c) for _, e, c in
              (line.split() for line in lines if line.startswith('term '))}
    check(all(0 <= j < 256 and 0 < c < 512 for j, c in coeffs.items()))
    H = {v for v in range(512) if not trace(v)}
    check(len(H) == 256)
    R = {}
    for y in H:
        val = 0
        for j in range(max(coeffs), -1, -1):
            val = mul(val, y) ^ coeffs.get(j, 0)
        if val:
            R[y] = val
    check(R[0] == 1 and len(R) == 176)
    moments = [0]*511
    for y, value in R.items():
        for j in range(511):
            moments[j] ^= value
            value = mul(value, y)
    active = [511-j for j, value in enumerate(moments) if value]
    cost = max(3*e.bit_count() + (e & -e).bit_length() - 2 for e in active)
    check(cost == 11)
    remain = H - {0}
    histogram = Counter()
    empty = []
    while remain:
        orbit = [min(remain)]
        while mul(orbit[-1], orbit[-1]) != orbit[0]:
            orbit.append(mul(orbit[-1], orbit[-1]))
        histogram[len(orbit), sum(y not in R for y in orbit)] += 1
        if len(orbit) == 9 and all(y not in R for y in orbit):
            empty.append(orbit[0])
        remain.difference_update(orbit)
    check(len(empty) == 6)
    output = dict(modulus=529, support=len(R), cost=cost, zero_nine_orbits=empty,
                  orbit_size_zeros_count=[[*k, v] for k, v in sorted(histogram.items())])
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
