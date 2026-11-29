#!/usr/bin/env python3
"""Independent bounded q-adic/ANF audit of the shape-envelope construction.

k=6,a=1 is an algebra-only complete cube: no source soundness claim uses a=1.
The numeric Euclidean expansions and symbolic monic triangular expansions
are separate implementations. The general statement has a written proof.
"""

from collections import Counter
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from recursive_geometry import Geometry, dot, independent_basis, require


def trim(poly):
    result = list(poly)
    while len(result) > 1 and not result[-1]:
        result.pop()
    return result or [0]


def add(left, right):
    result = [0] * max(len(left), len(right))
    for poly in (left, right):
        for i, value in enumerate(poly):
            result[i] ^= value
    return trim(result)


def multiply(left, right, field):
    result = [0] * (len(left)+len(right)-1)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                if b:
                    result[i+j] ^= field.mul(a, b)
    return trim(result)


def evaluate(poly, point, field):
    answer = 0
    for coefficient in reversed(poly):
        answer = field.mul(answer, point) ^ coefficient
    return answer


def euclidean_chunks(poly, divisor, field):
    """Numeric q-adic expansion by successive exact monic divisions."""
    require(divisor[-1] == 1, "nonmonic divisor")
    active = trim(poly)
    chunks = []
    while active != [0]:
        remainder = list(active)
        quotient = [0] * max(1, len(active)-len(divisor)+1)
        for degree in range(len(active)-1, len(divisor)-2, -1):
            coefficient = remainder[degree]
            shift = degree-len(divisor)+1
            quotient[shift] = coefficient
            if coefficient:
                for i, value in enumerate(divisor):
                    remainder[shift+i] ^= field.mul(coefficient, value)
        chunks.append(trim(remainder[:len(divisor)-1]))
        active = trim(quotient)
    chunks = chunks or [[0]]
    rebuilt = [0]
    for chunk in reversed(chunks):
        rebuilt = add(multiply(rebuilt, divisor, field), chunk)
    require(rebuilt == trim(poly), "Euclidean reconstruction failed")
    return chunks


def triangular_columns(q, cutoff, field):
    """Change from X^e to monic X^i q(X)^j without Euclidean division."""
    width = len(q)-1
    powers = [[1]]
    for _ in range((cutoff-1)//width):
        powers.append(multiply(powers[-1], q, field))
    basis = [[0]*(degree % width)+powers[degree//width]
             for degree in range(cutoff)]
    columns = []
    for exponent in range(cutoff):
        active = [0]*exponent+[1]
        column = {}
        for degree in range(exponent, -1, -1):
            coefficient = active[degree]
            if coefficient:
                column[(degree % width, degree//width)] = coefficient
                for i, value in enumerate(basis[degree]):
                    active[i] ^= field.mul(coefficient, value)
        require(not any(active), "triangular elimination failed")
        columns.append(column)
    return columns


def joint_child(parent, columns, mode, field):
    answer = {}
    for powers, coefficient in parent.items():
        for (i, j), scalar in columns[powers[0]].items():
            key = (i, *powers[1:], j) if mode == "R" else (j, *powers[1:], i)
            answer[key] = answer.get(key, 0) ^ field.mul(coefficient, scalar)
    return {key: coefficient for key, coefficient in answer.items() if coefficient}


def joint_value(poly, point, parameters, field):
    values = (point, *parameters)
    cache = [{0: 1, 1: value} for value in values]
    answer = 0
    for powers, coefficient in poly.items():
        term = coefficient
        for index, exponent in enumerate(powers):
            if exponent not in cache[index]:
                cache[index][exponent] = field.power(values[index], exponent)
            term = field.mul(term, cache[index][exponent])
        answer ^= term
    return answer


def anf_degree(values):
    coefficients = list(values)
    k = (len(values)-1).bit_length()
    require(len(values) == 1 << k, "ANF cube is incomplete")
    for bit in range(k):
        for mask in range(1 << k):
            if mask >> bit & 1:
                coefficients[mask] ^= coefficients[mask ^ (1 << bit)]
    return max((mask.bit_count() for mask, value in enumerate(coefficients) if value), default=-1)


def all_tapes(geometry):
    answer = [("", ())]
    cursor = 0
    while cursor < len(answer):
        shape, fresh = answer[cursor]
        cursor += 1
        if geometry.plans[shape].is_leaf:
            continue
        for mode in "RC":
            for chunk in range(1 << (geometry.a if mode == "R" else geometry.a-1)):
                answer.append((shape+mode, (*fresh, chunk)))
    return answer


def main():
    geometry = Geometry(6, 1)
    field = geometry.field
    cutoff = 1 << (geometry.k-geometry.a)
    tapes = all_tapes(geometry)
    columns = {shape: triangular_columns(plan.qpolynomial(), 1 << (plan.d-geometry.a), field)
               for shape, plan in geometry.plans.items() if not plan.is_leaf}
    data = {}
    for shape, fresh in tapes:
        data[(shape, fresh)] = []
        for seed in range(1 << geometry.k):
            state = geometry.root(seed)
            path = []
            for mode, chunk in zip(shape, fresh):
                parent_shape = state.shape
                state, frozen = geometry.descend(state, mode, chunk)
                path.append((parent_shape, mode, frozen))
            data[(shape, fresh)].append((state, path))

    records = []
    scalar_comparisons = 0
    row_audits = 0
    ordinary_cutoffs = 0
    for exponent in range(cutoff):
        root = [field.power(geometry.theta, exponent-i) if i & exponent == i else 0
                for i in range(exponent+1)]
        joint = {"": {(i,): coefficient for i, coefficient in enumerate(root) if coefficient}}
        for shape in sorted(geometry.plans, key=len):
            if shape:
                joint[shape] = joint_child(joint[shape[:-1]], columns[shape[:-1]], shape[-1], field)
            require(all(sum(e.bit_count() for e in powers) <= exponent.bit_count()
                        for powers in joint[shape]), "joint weighted degree increased")
            require(all(powers[0] < 1 << (geometry.plans[shape].d-geometry.a)
                        for powers in joint[shape]), "joint ordinary degree cutoff failed")
        histogram = Counter()
        maximum = -1
        for shape, fresh in tapes:
            plan = geometry.plans[shape]
            offsets = range(1 << plan.d) if plan.is_leaf else range(1)
            rows = [[] for _ in offsets]
            for seed, (state, path) in enumerate(data[(shape, fresh)]):
                poly = root
                for parent_shape, mode, frozen in path:
                    chunks = euclidean_chunks(poly, geometry.plans[parent_shape].qpolynomial(), field)
                    if mode == "C":
                        poly = trim([evaluate(chunk, frozen, field) for chunk in chunks])
                    else:
                        poly = [0] * max(map(len, chunks))
                        power = 1
                        for chunk in chunks:
                            for i, coefficient in enumerate(chunk):
                                poly[i] ^= field.mul(coefficient, power)
                            power = field.mul(power, frozen)
                        poly = trim(poly)
                require(len(poly) <= 1 << (plan.d-geometry.a), "numeric cutoff failed")
                ordinary_cutoffs += 1
                for index, offset in enumerate(offsets):
                    point = geometry.point(state, offset)
                    numeric = evaluate(poly, point, field)
                    symbolic = joint_value(joint[shape], point, state.parameters, field)
                    require(numeric == symbolic, "numeric and joint recursive values disagree")
                    if not shape:
                        require(numeric == field.power(seed, exponent), "root translation failed")
                    rows[index].append(numeric)
                    scalar_comparisons += 1
            for row in rows:
                degree = anf_degree(row)
                require(degree <= exponent.bit_count(), "honest raw seed degree increased")
                histogram[degree] += 1
                maximum = max(maximum, degree)
                row_audits += 1
        require(maximum == exponent.bit_count(), "root did not attain its degree")
        records.append({"exponent": exponent, "root_binary_weight": exponent.bit_count(),
                        "maximum_raw_row_degree": maximum,
                        "row_degree_histogram": {str(d): count for d, count in sorted(histogram.items())}})

    # Actual source-legal varying-auxiliary counterexample: the vanisher stays fixed.
    control = Geometry(8, 3)
    plan = control.plans["R"]
    fixed_values, variable_values = [], []
    for seed in range(256):
        first, _ = control.descend(control.root(seed), "R", 0)
        low, high = seed & 7, seed >> 4
        beta = first.origin ^ dot(first.basis[3:], first.live >> 3)
        flag = int(high == 15)
        c0 = plan.auxiliary[0] ^ flag
        auxiliary = (c0, *plan.auxiliary[1:])
        require(len(independent_basis((*plan.envelope, *auxiliary))) == len(plan.envelope)+3,
                "varying auxiliary is not source-legal")
        row_basis = (*first.basis[:3], *auxiliary[1:], c0 ^ beta)
        require(len(independent_basis((beta, *row_basis))) == 7,
                "row origin and basis lost independence")
        point = beta ^ dot(row_basis, low | (4 << 3))
        variable_values.append(point ^ control.theta)
        fixed_values.append(low ^ plan.auxiliary[0] ^ control.theta)
    fixed_degree = anf_degree(fixed_values)
    variable_degree = anf_degree(variable_values)
    require((fixed_degree, variable_degree) == (1, 4), "varying-auxiliary control changed")

    return {
        "scope": "complete k6,a1 algebra-only cube; no a1 source soundness assertion",
        "root_dimension": geometry.k, "rate_parameter": geometry.a,
        "ambient_binary_dimension": field.bits, "maximum_depth": geometry.h,
        "root_strict_ordinary_degree_cutoff": cutoff,
        "shapes": sorted(geometry.plans), "shape_fresh_tapes": len(tapes),
        "root_monomials": len(records), "vector_ANF_rows_checked": row_audits,
        "numeric_joint_scalar_equalities": scalar_comparisons,
        "numeric_ordinary_cutoff_checks": ordinary_cutoffs,
        "monomial_results": records,
        "source_legal_varying_auxiliary_control": {
            "k": 8, "a": 3, "root_polynomial": "T(X)=X+theta",
            "shape": "RR", "c0_at_first_R_node": "4096 XOR product(z4,z5,z6,z7)",
            "fresh_row_chunks": [0, 4], "legal_seed_cases_checked": 256,
            "distinct_first_R_parent_nodes": 16,
            "root_degree": 1, "fixed_auxiliary_row_degree": fixed_degree,
            "variable_auxiliary_row_degree": variable_degree,
            "low_vanisher_changes": False,
        },
        "evidence_boundary": "Finite controls accompany a written induction; not a complexity lower bound or proof-assistant acceptance.",
    }


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
