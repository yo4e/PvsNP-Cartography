#!/usr/bin/env python3
"""Exact controls for the affine derivative-chain source obstruction.

All active satisfying assignments are exhausted for 1 <= m <= 4.
Free source padding is retained in the statement and eliminated from this
enumeration only by its independent nonnegative contribution to distance.
No recursive verifier is executed. Checks remain active under python -O.
"""

from fractions import Fraction
import argparse
import itertools
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def degree(word, bits):
    values = [(word >> x) & 1 for x in range(1 << bits)]
    for j in range(bits):
        for x in range(1 << bits):
            if (x >> j) & 1:
                values[x] ^= values[x ^ (1 << j)]
    return max((x.bit_count() for x, value in enumerate(values) if value),
               default=-1)


def translate(word, shift, size):
    return sum(((word >> (x ^ shift)) & 1) << x for x in range(size))


def derivative(word, j, size):
    return word ^ translate(word, 1 << j, size)


def fraction(value):
    return [value.numerator, value.denominator]


def templates(m):
    """Each literal is (active variable type, alpha shift, failure sign)."""
    clauses = [((0, 0, 1),) * 3]  # f_0=1, repeated positive literal.
    odd = [v for v in itertools.product((0, 1), repeat=3) if sum(v) % 2]
    for i in range(1, m + 1):
        for forbidden in odd:
            reads = ((i, 0), (i, 1 << (i - 1)), (i - 1, 0))
            clauses.append(tuple((row, shift, 1 ^ bad)
                                 for (row, shift), bad in zip(reads, forbidden)))
    beta_bits = (len(clauses) - 1).bit_length()
    count = 1 << beta_bits
    tautology = ((0, 0, 1), (0, 0, 0), (0, 0, 1))
    clauses.extend([tautology] * (count - len(clauses)))
    return beta_bits, clauses


def literal_masks(rows, m):
    size = 1 << m
    full = (1 << size) - 1
    out = {}
    for i, row in enumerate(rows):
        out[(i, 0)] = row
        if i:
            out[(i, 1 << (i - 1))] = translate(row, 1 << (i - 1), size)
    return out, full


def clause_failures(rows, m, clauses):
    reads, full = literal_masks(rows, m)
    out = []
    for clause in clauses:
        bad = full
        for row, shift, sign in clause:
            bad &= reads[(row, shift)] ^ (full if sign else 0)
        out.append(bad.bit_count())
    return out


def explicit_address_failures(packed, m, clauses):
    """Independent per-site evaluation of q=(alpha,beta) XOR S(beta)."""
    by_type = []
    for beta, clause in enumerate(clauses):
        bad_count = 0
        for alpha in range(1 << m):
            site = alpha | (beta << m)
            bad = 1
            for row, shift, sign in clause:
                offset = shift | ((beta ^ row) << m)
                bad &= ((packed >> (site ^ offset)) & 1) ^ sign
            bad_count += bad
        by_type.append(bad_count)
    return by_type


def canonical_rows(m):
    return [sum(int((alpha & ((1 << i) - 1)) == (1 << i) - 1) << alpha
                for alpha in range(1 << m)) for i in range(m + 1)]


def run_case(m):
    size = 1 << m
    full = (1 << size) - 1
    beta_bits, clauses = templates(m)
    type_count = 1 << beta_bits
    canonical = canonical_rows(m)
    candidates = [canonical[:t + 1] + [0] * (m - t) for t in range(m + 1)]
    best = [None] * (m + 1)
    nearest_counts = [0] * (m + 1)
    model_count = 0
    pair_count = 0
    degree_checks = 0
    for last in range(1 << size):
        if last.bit_count() % 2 == 0:
            continue
        # Every model is determined by f_m; the only remaining condition is
        # D_1...D_m f_m=1, exactly odd truth-table parity.
        rows = [0] * (m + 1)
        rows[m] = last
        for i in range(m, 0, -1):
            rows[i - 1] = derivative(rows[i], i - 1, size)
        require(rows[0] == full, "odd top parity did not force f_0=1")
        require(not any(clause_failures(rows, m, clauses)),
                "enumerated affine model fails actual signed clauses")
        for i, row in enumerate(rows):
            require(row.bit_count() >= (1 << (m - i)), "row support lower bound failed")
            require(degree(row, m) == i, "active-row exact degree failed")
            degree_checks += 1
        for t, candidate in enumerate(candidates):
            distance = sum((u ^ v).bit_count() for u, v in zip(rows, candidate))
            expected = (1 << (m - t)) - 1
            require(distance >= expected, "all-model distance bound failed")
            if best[t] is None or distance < best[t]:
                best[t] = distance
                nearest_counts[t] = 1
            elif distance == best[t]:
                nearest_counts[t] += 1
            pair_count += 1
        model_count += 1
    require(model_count == 1 << (size - 1), "all-model enumeration count mismatch")
    records = []
    for t, rows in enumerate(candidates):
        packed = sum(row << (tag * size) for tag, row in enumerate(rows))
        expected_errors = (1 << (m - t)) - 1
        require(best[t] == expected_errors, "nearest satisfying assignment distance mismatch")
        actual_degree = degree(packed, m + beta_bits)
        require(actual_degree == t + beta_bits, "global source degree differs from t+beta_bits")
        counts = clause_failures(rows, m, clauses)
        require(counts == explicit_address_failures(packed, m, clauses),
                "row and explicit shared-XOR address evaluations disagree")
        expected_failures = 0 if t == m else 1 << (m - t)
        require(sum(counts) == expected_failures, "raw source failure count mismatch")
        require(sum(c > 0 for c in counts) == int(t < m),
                "boundary failure is not confined to one clause type")
        records.append({"t": t, "global_source_degree": actual_degree,
                        "minimum_errors_to_all_satisfying_active_rows": best[t],
                        "source_distance": fraction(Fraction(best[t], type_count * size)),
                        "nearest_active_models": nearest_counts[t],
                        "raw_source_failures": sum(counts),
                        "failing_clause_types": [i for i, count in enumerate(counts) if count]})
    # Mutant: orbit-XOR preserves homogeneous equations but annihilates the
    # forced constant row. Even-cardinality affine averaging is not a repair.
    orbit_xor = [0] * (m + 1)
    for shift in range(size):
        for i, row in enumerate(canonical):
            orbit_xor[i] ^= translate(row, shift, size)
    mutant = clause_failures(orbit_xor, m, clauses)
    require(orbit_xor[0] == 0 and mutant[0] == size,
            "orbit-XOR mutant did not expose the inhomogeneous unit failure")
    return {"alpha_bits": m, "beta_bits": beta_bits, "types": type_count,
            "assignment_sites_including_padding": type_count * size,
            "active_variable_types": m + 1,
            "free_variable_types": type_count - m - 1,
            "satisfying_active_models_exhausted": model_count,
            "candidate_model_distance_pairs": pair_count,
            "active_degree_checks": degree_checks,
            "candidates": records,
            "orbit_xor_unit_failures": mutant[0]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", type=Path)
    args = parser.parse_args()
    cases = [run_case(m) for m in range(1, 5)]
    result = {"schema": 1, "experiment": "affine derivative-chain source obstruction",
              "cases": cases,
              "total_satisfying_active_models": sum(c["satisfying_active_models_exhausted"] for c in cases),
              "total_candidate_model_distance_pairs": sum(c["candidate_model_distance_pairs"] for c in cases),
              "scope": {"all_active_models": "m=1,2,3,4; arbitrary odd-parity final truth table",
                        "padding": "not enumerated; any padding errors add nonnegative distance, zero padding attains minima",
                        "minimum_delta": "exact distance for named p_t; not an exhaustive minimization over every degree-d p",
                        "recursive_verifier_executed": False,
                        "general_proof": "constructive.md carries the arbitrary-m argument",
                        "randomness": None}}
    output = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.write:
        args.write.write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
