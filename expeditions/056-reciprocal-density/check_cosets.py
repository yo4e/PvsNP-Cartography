"""Verify two-coset syndrome criterion and an explicit non-erasure pair."""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "050-uniform-recursive-degree"))
from recursive_geometry import BinaryField, require, xor
from check_joint import span_basis, residual
from check_unrestricted import degree


def partition(field, order):
    nonzero = set(range(1, field.bound))
    group = {x for x in nonzero if field.power(x, order) == 1}
    require(len(group) == order, "subgroup size")
    pending = nonzero.copy()
    result = []
    while pending:
        a = min(pending)
        sites = {field.mul(a, h) for h in group}
        result.append((a, sites))
        pending -= sites
    return result


def reduced(field, order, a, cap):
    rows = [j for j in range(field.bound) if j.bit_count() < field.bits - cap]
    if any(j and j % order == 0 for j in rows):
        return False
    root = field.power(a, order)
    values = {field.power(root, (j-1)//order) for j in rows if j > 1 and (j-1) % order == 0}
    return len(values) <= 1 and 1 not in values


def validate(n):
    field = BinaryField(n)
    size = field.bound
    inverses = [0] + [field.inv(x) for x in range(1, size)]
    count = 0
    for order in range(2, size-1):
        if (size-1) % order:
            continue
        cosets = partition(field, order)
        for cap in range(1, n-1):
            rows = [j for j in range(size) if j.bit_count() < n-cap]
            columns = [sum(1 << i for i,j in enumerate(rows) if x & j == j) for x in range(size)]
            targets = [xor(col for col, y in zip(columns, inverses) if y & (1 << i)) for i in range(n)]
            targets.append(columns[0])
            for a, sites in cosets[1:]:
                support = sites | cosets[0][1]
                basis = span_basis(columns[x] for x in support)
                feasible = all(residual(t, basis) == 0 for t in targets)
                require(feasible == reduced(field, order, a, cap), "two-coset criterion")
                count += 1
    return count


def example():
    f = BinaryField(8)
    order = 5
    cosets = partition(f, order)
    a, second = next((a, sites) for a, sites in cosets[1:] if f.power(f.power(a, order), 17) == 1)
    first = cosets[0][1]
    root = f.power(a, order)
    common = f.power(root, 3)
    c2 = f.inv(1 ^ common)
    c1 = 1 ^ c2
    inverse = [0] + [f.inv(x) for x in range(1, f.bound)]
    word = [v ^ f.mul(c1 if x in first else c2 if x in second else 0, v)
            for x,v in enumerate(inverse)]
    flag = [int(x == 0 or x in first) for x in range(f.bound)]
    misses = {x for x in range(f.bound) if (word[x],flag[x]) != (inverse[x], int(x == 0))}
    require(degree(word) <= 6 and degree(flag) <= 6, "joint degrees")
    require(misses == first | second and all(word[x] not in (0,inverse[x]) for x in misses),
            "expected ten incorrect nonzero inverse outputs")
    return {"modulus":f.modulus, "second_coset_representative":a, "coefficients":[c1,c2],
            "joint_degrees":[degree(word),degree(flag)], "misses":sorted(misses)}


if __name__ == "__main__":
    print(json.dumps({"all_two_coset_caps_checked":{n:validate(n) for n in range(2,7)},
                      "GF256":example()}, indent=2))
