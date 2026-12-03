#!/usr/bin/env python3
"""Independent coefficient check of the complete padded source functions.

No dependency on check_obstruction.py.  Boolean ANFs are sets of integer
monomial masks.  Tiny complete truth tables are independently Mobius-
transformed; larger named cases use exact coefficient algebra and restrictions.
This is not a recursive verifier or exhaustive global low-degree search.
"""
import hashlib
import json
from fractions import Fraction


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def add(a, b):
    return a ^ b


def mul(a, b):
    out = set()
    for u in a:
        for v in b:
            t = u | v
            if t in out:
                out.remove(t)
            else:
                out.add(t)
    return out


def degree(p):
    return max((x.bit_count() for x in p), default=-1)


def evaluate(p, x):
    return sum((x & monomial) == monomial for monomial in p) % 2


def indicator(label, b, offset):
    out = {0}
    for j in range(b):
        bit = {1 << (offset + j)}
        out = mul(out, bit if (label >> j) & 1 else bit | {0})
    return out


def multiplex(rows, m, b):
    out = set()
    for label, row in enumerate(rows):
        out ^= mul(row, indicator(label, b, m))
    return out


def restrict_type(p, label, m):
    out = set()
    mask = (1 << m) - 1
    for monomial in p:
        tag = monomial >> m
        if tag & label == tag:
            lower = monomial & mask
            if lower in out:
                out.remove(lower)
            else:
                out.add(lower)
    return out


def truth_anf(table, n):
    a = list(table)
    require(len(a) == 1 << n, "wrong truth-table length")
    for j in range(n):
        for mask in range(1 << n):
            if mask & (1 << j):
                a[mask] ^= a[mask ^ (1 << j)]
    return {i for i, coefficient in enumerate(a) if coefficient}


def digest(p):
    raw = json.dumps(sorted(p), separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def build(r, m, phase):
    require(m >= 3 * r and r >= 1, "invalid source dimensions")
    require(0 <= phase < 1 << (3 * r), "invalid phase")
    clause_types = 6 * r * m + 9 * r - 5
    b = (clause_types - 1).bit_length()
    rows = [{1 << i} ^ ({0} if (phase >> i) & 1 else set())
            for i in range(3 * r)]
    products = []
    for block in range(3):
        product = rows[block * r].copy()
        for i in range(1, r):
            product = mul(product, rows[block * r + i])
            rows.append(product)
        products.append(product)
    abc = mul(mul(products[0], products[1]), products[2])
    approximate_rows = rows + [products[0]]
    satisfying_rows = rows + [products[0] ^ abc]
    require(len(approximate_rows) == 6 * r - 2, "active row count")
    p = multiplex(approximate_rows, m, b)
    w = multiplex(satisfying_rows, m, b)
    difference = mul(abc, indicator(len(rows), b, m))
    require(p ^ w == difference, "global difference polynomial")
    require(degree(p) == r + b, "full approximate degree including type bits")
    require(degree(w) == 3 * r + b, "named zero-padded witness degree")
    require(degree(difference) == 3 * r + b, "difference degree")
    require(degree(satisfying_rows[-1]) == 3 * r, "distinguished row degree")
    require((1 << (3 * r)) - 1 in satisfying_rows[-1], "top core coefficient")

    labels = sorted(set(range(len(rows) + 3)) | {(1 << b) - 1, (1 << b) // 2})
    for label in labels:
        expected_p = approximate_rows[label] if label < len(approximate_rows) else set()
        expected_w = satisfying_rows[label] if label < len(satisfying_rows) else set()
        require(restrict_type(p, label, m) == expected_p, "p type restriction")
        require(restrict_type(w, label, m) == expected_w, "w type restriction")

    complete_table = m + b <= 13
    disagreements = None
    if complete_table:
        pt = []
        wt = []
        for label in range(1 << b):
            pr = approximate_rows[label] if label < len(approximate_rows) else set()
            wr = satisfying_rows[label] if label < len(satisfying_rows) else set()
            for alpha in range(1 << m):
                pt.append(evaluate(pr, alpha))
                wt.append(evaluate(wr, alpha))
        require(truth_anf(pt, m + b) == p, "independent full-table p ANF")
        require(truth_anf(wt, m + b) == w, "independent full-table w ANF")
        disagreements = sum(a != b_ for a, b_ in zip(pt, wt))
        require(disagreements == 1 << (m - 3 * r), "full-domain disagreement count")
    delta = Fraction(1, (1 << (3 * r)) * (1 << b))
    return {
        "r": r, "alpha_dimension": m, "type_bits": b, "types": 1 << b,
        "nonpadding_clause_types": clause_types, "phase": phase,
        "active_variable_types": len(approximate_rows),
        "p_degree": degree(p), "named_w_degree": degree(w),
        "y_degree": degree(satisfying_rows[-1]),
        "p_coefficients": len(p), "w_coefficients": len(w),
        "p_coefficient_sha256": digest(p), "w_coefficient_sha256": digest(w),
        "named_pair_distance_numerator": delta.numerator,
        "named_pair_distance_denominator": delta.denominator,
        "delta_at_p_degree_by_written_theorem":
            {"numerator": delta.numerator, "denominator": delta.denominator}
            if r + b < 3 * r else None,
        "source_profile_interval_nonempty": r + b < 3 * r,
        "sampled_type_restrictions": len(labels),
        "full_truth_table_crosscheck": complete_table,
        "full_truth_table_points": (1 << (m + b)) if complete_table else 0,
        "observed_full_truth_table_disagreements": disagreements,
    }


def main():
    cases = [(1, 3, 0), (1, 3, 7), (1, 4, 5),
             (2, 6, 0), (2, 6, 63),
             (5, 15, 0), (6, 54, 0)]
    results = [build(*case) for case in cases]
    require(sum(c["source_profile_interval_nonempty"] for c in results) == 2,
            "named cases must reach the genuine whole-source degree interval")
    # Free padding supplies a real counterexample to reading the tiny pair
    # distances as Delta_d.  At r=1,m=3 the four active rows use only two
    # type bits. Repeat them periodically into all 32 types: the completed
    # satisfying function has degree 5, below the named candidate's degree 6.
    c0, c1, c2 = {1}, {2}, {4}
    tiny_rows = [c0, c1, c2, c0 ^ mul(mul(c0, c1), c2)]
    periodic_w = multiplex(tiny_rows, 3, 2)
    require(degree(periodic_w) == 5, "periodic satisfying completion degree")
    for label in range(32):
        require(restrict_type(periodic_w, label, 3) == tiny_rows[label % 4],
                "periodic padding completion")
    require(degree(periodic_w) <= results[0]["p_degree"],
            "small-case minimum Delta must be zero")
    out = {
        "suite": "independent_global_source_anf",
        "arithmetic": "exact Boolean coefficient sets and rational distances",
        "cases": results,
        "checks": {
            "global_type_degree_charged": True,
            "zero_padding_retained": True,
            "tiny_full_truth_tables_match_symbolic_coefficients": True,
            "valid_r5_and_counting_scale_r6_cases": True,
        },
        "excluded_interval_counterexample": {
            "r": 1, "alpha_dimension": 3, "type_bits": 5,
            "named_candidate_degree": 6,
            "periodic_padding_satisfying_degree": 5,
            "actual_Delta_6": 0,
            "named_pair_distance": "1/256",
            "reason": "Pair distance is not the all-witness minimum outside the proved interval."
        },
        "limits": [
            "No enumeration of arbitrary global polynomial candidates or satisfying padding.",
            "All-witness distance optimality uses the written parity proof.",
            "Large cases check exact coefficients, not an exponential truth table.",
            "No RS tree, gate compiler, full-proof minimum, Lean, or complexity separation is executed."
        ],
    }
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
