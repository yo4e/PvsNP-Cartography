"""Two-factor carry identities for aligned translated low flats."""
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "050-uniform-recursive-degree"))
from check_recursive_degree import add, euclidean_chunks, evaluate, multiply
from recursive_geometry import BinaryField, require


def vanisher(points, field):
    result = [1]
    for point in sorted(points):
        result = multiply(result, [point, 1], field)
    return result


def divide_exact(poly, divisor, field):
    chunks = euclidean_chunks(poly, divisor, field)
    require(chunks[0] == [0], "claimed polynomial quotient has remainder")
    quotient = [0]
    for chunk in reversed(chunks[1:]):
        quotient = add(multiply(quotient, divisor, field), chunk)
    return quotient


def scale(poly, scalar, field):
    return multiply(poly, [scalar], field)


def prefix_flats(k, width, field):
    low = range(1 << width)
    records = []
    for dim in range(width):
        size = 1 << dim
        for center in range(0, 1 << k, size):
            flat = set(range(center, center+size))
            fiber = {center ^ u for u in low}
            records.append((center, size, flat, vanisher(flat, field), vanisher(fiber-flat, field)))
    return records


def run(k, width):
    field = BinaryField(k)
    q = vanisher(range(1 << width), field)
    Q = len(q)-1
    records = prefix_flats(k, width, field)
    counts = Counter()
    dims = Counter()
    points = range(field.bound)
    off_graph = 0
    for first, second in itertools.combinations_with_replacement(records, 2):
        p1, n1, G1, T1, C1 = first
        p2, n2, G2, T2, C2 = second
        c = evaluate(T2, p1, field)
        y1, y2 = evaluate(q, p1, field), evaluate(q, p2, field)
        require(bool(c) == G1.isdisjoint(G2), "nested/disjoint classification")
        require(n1 <= n2, "flats must be ordered by prefix length")
        if c:
            R = divide_exact(add(T2, [c]), T1, field)
            RC2 = multiply(R, C2, field)
            ci = field.inv(c)
            coeff0 = scale(add(scale(C1, y2, field), scale(RC2, y1, field)), ci, field)
            coeff1 = scale(add(C1, RC2), ci, field)
            kind = "disjoint_same_fiber" if y1 == y2 else "disjoint_other_fiber"
        else:
            require(G1 <= G2 and y1 == y2, "nested geometric premise")
            B = divide_exact(T2, T1, field)
            slope = field.mul(q[1], field.inv(T2[1]))
            M = divide_exact(add(add(q, [y2]), scale(T2, slope, field)),
                             multiply(T2, T2, field), field)
            coeff0 = multiply(B, add(scale(M, y2, field), scale(C2, slope, field)), field)
            coeff1 = multiply(B, M, field)
            kind = "equal" if G1 == G2 else "strictly_nested"
        expected = euclidean_chunks(multiply(C1, C2, field), q, field)
        require(len(expected) <= 2, "too many carry powers")
        if len(expected) == 1:
            expected.append([0])
        require([coeff0, coeff1] == expected, "q-adic coefficient mismatch")
        require(max(len(coeff0), len(coeff1)) <= Q, "low-variable degree cap")
        counts[kind] += 1
        dims[(n1, n2, kind)] += 1
        for x in points:
            target = [evaluate(component, x, field) for component in expected]
            const, linear = evaluate(coeff0, x, field), evaluate(coeff1, x, field)
            graph_y = evaluate(q, x, field)
            for y in points:
                require(const ^ field.mul(y, linear) == evaluate(target, y, field),
                        "rectangular evaluation")
                off_graph += y != graph_y
    return {"field_bits": k, "split_bits": width, "prefix_flats": len(records),
            "base_modulus": field.modulus, "unordered_pairs_with_replacement": sum(counts.values()),
            "pair_counts": dict(sorted(counts.items())),
            "by_flat_sizes": [[n1, n2, kind, count] for (n1, n2, kind), count in sorted(dims.items())],
            "off_graph_point_checks": off_graph}


if __name__ == "__main__":
    print(json.dumps([run(3, 2), run(4, 3)], indent=2, sort_keys=True))
