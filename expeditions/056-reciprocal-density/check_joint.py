"""Shared-error support tests for a pinned inverse and zero flag."""
import itertools
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "050-uniform-recursive-degree"))
from recursive_geometry import BinaryField, require, xor


def residual(word, basis):
    for bit in sorted(basis, reverse=True):
        if word & (1 << bit):
            word ^= basis[bit]
    return word


def span_basis(columns):
    basis = {}
    for column in columns:
        reduced = residual(column, basis)
        if reduced:
            basis[reduced.bit_length() - 1] = reduced
    return basis


def syndrome_minima(field, cap):
    n, size = field.bits, field.bound
    monomials = [m for m in range(size) if m.bit_count() < n - cap]
    columns = [sum(1 << i for i, m in enumerate(monomials) if x & m == m) for x in range(size)]
    inverses = [0] + [field.inv(x) for x in range(1, size)]
    targets = [xor(c for c, y in zip(columns, inverses) if y & (1 << i)) for i in range(n)]
    first_inverse = None
    for errors in range(size):
        for allowed in itertools.combinations(range(1, size), errors):
            basis = span_basis(columns[x] for x in allowed)
            if any(residual(t, basis) for t in targets):
                continue
            if first_inverse is None:
                first_inverse = errors
            if not residual(columns[0], basis):
                return first_inverse, errors
    raise RuntimeError("failed to find a covering support")


def linear_scan(field):
    n, size = field.bits, field.bound
    points = list(range(1, size))
    inverse = [field.inv(x) for x in points]
    flag_good_sets = [sum(1 << x for x in points if (x & b).bit_count() % 2) for b in range(size)]
    best_inverse = best_pair = 0
    for images in itertools.product(range(size), repeat=n):
        values = [0]
        for v in images:
            values += [old ^ v for old in values]
        good = sum(1 << x for x, r in zip(points, inverse) if values[x] == r)
        best_inverse = max(best_inverse, good.bit_count())
        best_pair = max(best_pair, max((good & f).bit_count() for f in flag_good_sets))
        # Least coordinate sends 1 to 1 in this polynomial basis.
        require(all(not ((1 ^ field.mul(x, values[x])) & 1) for x in points if good & (1 << x)),
                "free flag changed a correct reciprocal")
    return size - 1 - best_inverse, size - 1 - best_pair


def subgroup_controls(n):
    field = BinaryField(n)
    size = field.bound
    points = set(range(1, size))
    words_checked = 0
    for order in range(1, size):
        if (size - 1) % order:
            continue
        group = {x for x in points if field.power(x, order) == 1}
        pending = points.copy()
        while pending:
            a = min(pending)
            coset = {field.mul(a, x) for x in group}
            pending -= coset
            truth = [field.inv(x) if x and x not in coset else 0 for x in range(size)]
            coefficients = truth.copy()
            for j in range(n):
                for x in range(size):
                    if x & (1 << j):
                        coefficients[x] ^= coefficients[x ^ (1 << j)]
            erase_degree = max((x.bit_count() for x, v in enumerate(coefficients) if v), default=-1)
            for cap in range(n-1):
                exponents = [j for j in range(size) if j.bit_count() < n - cap]
                spectral = all(j == 1 or (j - 1) % order != 0 for j in exponents)
                checks = [sum(1 << i for i, j in enumerate(exponents) if x & j == j)
                          for x in range(size)]
                basis = span_basis(checks[x] for x in coset)
                targets = [xor(checks[x] for x in points if field.inv(x) & (1 << bit))
                           for bit in range(n)]
                feasible = all(not residual(t, basis) for t in targets)
                require(feasible == spectral == (erase_degree <= cap), "single coset obstruction")
                words_checked += 1
    return words_checked


def main():
    output = []
    for n in (2, 3, 4):
        field = BinaryField(n)
        rows = [syndrome_minima(field, cap) for cap in range(n)]
        direct = linear_scan(field)
        require(rows[1] == direct, "linear pair scan and parity checks differ")
        require(rows[n-2] == (n+1, n+1) and rows[n-1] == (0, 1), "precision endpoints")
        output.append({"field_bits": n, "pinned_min_misses_by_cap_inverse_and_joint": rows,
                       "direct_linear_pairs_checked": field.bound ** (n+1)})
    print(json.dumps({"distance_tables": output, "single_coset_caps": {n: subgroup_controls(n)
                      for n in range(2, 6)}}, indent=2))


if __name__ == "__main__":
    main()
