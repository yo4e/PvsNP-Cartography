#!/usr/bin/env python3
"""Exact small source-shaped ACSP control; not a full recursive verifier.

The field has deliberately smaller slack than Expedition 050. Every B-code
polynomial is enumerated, but arbitrary B words are only sampled/perturbed.
All checks remain active under python -O. No third-party dependencies.
"""

import argparse
import json
import random
from pathlib import Path


Q = 16
MODULUS = 0b10011
H0 = (0, 1)
H = (0, 1, 2, 3)
ZETA = 2
K_B = 4
NIBBLE_LSBS = sum(1 << (4 * i) for i in range(Q))


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def multiply(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & Q:
            a ^= MODULUS
    return result


MUL = tuple(tuple(multiply(a, b) for b in range(Q)) for a in range(Q))
INV = (0,) + tuple(next(b for b in range(1, Q) if MUL[a][b] == 1)
                   for a in range(1, Q))


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    out = [0] * max(len(p), len(q))
    for i, value in enumerate(p):
        out[i] ^= value
    for i, value in enumerate(q):
        out[i] ^= value
    return trim(out)


def product(p, q):
    if not p or not q:
        return []
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] ^= MUL[a][b]
    return trim(out)


def divide(p, q):
    require(bool(q), "zero polynomial divisor")
    remainder = trim(p)
    quotient = [0] * max(0, len(remainder) - len(q) + 1)
    while len(remainder) >= len(q):
        shift = len(remainder) - len(q)
        coefficient = MUL[remainder[-1]][INV[q[-1]]]
        quotient[shift] ^= coefficient
        for i, value in enumerate(q):
            remainder[shift + i] ^= MUL[coefficient][value]
        remainder = trim(remainder)
    return trim(quotient), remainder


def evaluate(p, x):
    result = 0
    for value in reversed(p):
        result = MUL[result][x] ^ value
    return result


def vanisher(domain):
    result = [1]
    for point in domain:
        result = product(result, [point, 1])
    return result


def pack(values):
    return sum(value << (4 * i) for i, value in enumerate(values))


def unpack(word):
    return [(word >> (4 * i)) & 15 for i in range(Q)]


def distance_count(left, right):
    difference = left ^ right
    difference |= difference >> 1
    difference |= difference >> 2
    return (difference & NIBBLE_LSBS).bit_count()


def anf_degree(values):
    coefficients = list(values)
    for bit in range(4):
        for mask in range(Q):
            if mask & (1 << bit):
                coefficients[mask] ^= coefficients[mask ^ (1 << bit)]
    return max((mask.bit_count() for mask, value in enumerate(coefficients)
                if value), default=-1)


def coefficients_from_index(index):
    return [(index >> (4 * j)) & 15 for j in range(K_B)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    # Exercise the concrete field independently of polynomial identities.
    for a in range(Q):
        for b in range(Q):
            require(MUL[a][b] == MUL[b][a], "field commutativity")
            for c in range(Q):
                require(MUL[a][b ^ c] == (MUL[a][b] ^ MUL[a][c]),
                        "field distributivity")
                require(MUL[MUL[a][b]][c] == MUL[a][MUL[b][c]],
                        "field associativity")
    for a in range(1, Q):
        require(MUL[a][INV[a]] == 1, "inverse")

    z_h = vanisher(H)
    selector_clause, rem_c = divide(z_h, vanisher(H0))
    selector_range, rem_r = divide(z_h, vanisher(tuple(x ^ ZETA for x in H0)))
    require(not rem_c and not rem_r, "affine selector division")
    require(all((evaluate(z_h, x) == 0) == (x in H) for x in range(Q)),
            "vanisher zero set")

    # The actual source is the unary positive clause at each a in H0,
    # repeated three times. A=1+X gives candidate source values (1,0).
    candidate_a = [1, 1]
    clause_factor = add(candidate_a, [1])
    clause_term = product(selector_clause,
                          product(product(clause_factor, clause_factor),
                                  clause_factor))
    shifted_a = [1 ^ ZETA, 1]
    range_term = product(selector_range,
                         add(product(shifted_a, shifted_a), shifted_a))
    numerator = add(clause_term, range_term)
    quotient, remainder = divide(numerator, z_h)
    require(product(z_h, quotient) != numerator, "candidate must fail")
    require(add(product(z_h, quotient), remainder) == numerator,
            "Euclidean quotient identity")
    require(bool(remainder) and len(remainder) < len(z_h),
            "nonzero proper remainder")
    source_values = [evaluate(candidate_a, a) for a in H0]
    require(source_values == [1, 0], "actual candidate source restriction")
    require([x for x in H if evaluate(numerator, x)] == [1],
            "exactly one failed source clause and no range violations")
    # For the genuine satisfying source assignment A=1, both displayed
    # terms vanish identically; B=0 is an admissible accepting quotient.
    require(evaluate([1], 0) == evaluate([1], 1) == 1,
            "genuine satisfying assignment")
    honest_clause_factor = add([1], [1])
    honest_range_factor = add(product([1], [1]), [1])
    require(not honest_clause_factor and not honest_range_factor,
            "honest source residual vanishes identically")

    z_values = [evaluate(z_h, x) for x in range(Q)]
    q_values = [evaluate(numerator, x) for x in range(Q)]
    image = sorted(set(z_values))
    require(len(image) == Q // len(H), "linear vanisher image rank")
    require(all(evaluate(z_h, a ^ b) ==
                (evaluate(z_h, a) ^ evaluate(z_h, b))
                for a in range(Q) for b in range(Q)),
            "binary linearity of vanisher")
    inv_values = [INV[value] for value in z_values]
    rat_values = [MUL[qv][iv] for qv, iv in zip(q_values, inv_values)]
    rat_word = pack(rat_values)
    quotient_word = pack(evaluate(quotient, x) for x in range(Q))

    def residual_failures(word):
        values = unpack(word)
        return sum(q_values[x] != MUL[z_values[x]][values[x]]
                   for x in range(Q))

    require(all(q_values[x] == MUL[z_values[x]][rat_values[x]]
                for x in range(Q) if x not in H), "off-H cancellation")
    require(residual_failures(rat_word) == 1,
            "rational repair keeps exactly the source-site failure")
    rank = len(image).bit_length() - 1
    require(anf_degree(inv_values) <= rank, "constant-rank inverse bound")
    require(anf_degree(rat_values) <= anf_degree(q_values) + rank,
            "rational raw-row degree bound")

    # Enumerate the whole B code, not only selected coefficients. Index
    # digits correspond to polynomial coefficients, constant first.
    codewords = [0]
    monomial = [1] * Q
    for _ in range(K_B):
        scaled = [pack(MUL[a][value] for value in monomial) for a in range(Q)]
        codewords = [word ^ scaled[a] for a in range(Q) for word in codewords]
        monomial = [MUL[value][x] for x, value in enumerate(monomial)]
    require(len(codewords) == Q ** K_B and len(set(codewords)) == len(codewords),
            "all distinct degree-below-K_B codewords")
    for index in (0, 1, 15, 16, 271, 4096, len(codewords) - 1):
        polynomial = coefficients_from_index(index)
        require(codewords[index] == pack(evaluate(polynomial, x) for x in range(Q)),
                "enumeration coefficient-index convention")

    d_max = max(len(numerator) - 1, len(H) + K_B - 1)
    require(d_max < Q, "positive algebraic root-count margin")
    root_bound_failures = Q - d_max
    min_code_failures = Q + 1
    min_rat_distance = Q + 1
    nearest_rat_index = None
    residual_witness_index = None
    rat_failures = residual_failures(rat_word)
    for index, word in enumerate(codewords):
        failures = residual_failures(word)
        dist = distance_count(rat_word, word)
        require(dist == sum(a != b for a, b in zip(rat_values, unpack(word))),
                "packed symbol count versus direct scalar comparison")
        require(failures >= root_bound_failures, "all-code residual root bound")
        require(dist >= Q - d_max - len(H), "all-code rational-distance bound")
        require(rat_failures + dist >= failures,
                "all-code residual change charging")
        if failures < min_code_failures:
            min_code_failures = failures
            residual_witness_index = index
        if dist < min_rat_distance:
            min_rat_distance = dist
            nearest_rat_index = index

    # Arbitrary-word controls are deliberately bounded. Include every
    # nonzero one-cell change of B_rat and seeded full-field words.
    rng = random.Random(20261202)
    candidate_words = {0, pack([1] * Q), rat_word, quotient_word,
                       codewords[nearest_rat_index]}
    for site in range(Q):
        for difference in range(1, Q):
            candidate_words.add(rat_word ^ (difference << (4 * site)))
    for _ in range(16):
        candidate_words.add(pack(rng.randrange(Q) for _ in range(Q)))
    min_tradeoff = 2 * Q + 1
    for word in sorted(candidate_words):
        nearest_distance = min(distance_count(word, candidate)
                               for candidate in codewords)
        tradeoff = residual_failures(word) + nearest_distance
        require(tradeoff >= min_code_failures,
                "actual outer failure plus exact B-code distance")
        min_tradeoff = min(min_tradeoff, tradeoff)

    nearest_polynomial = coefficients_from_index(nearest_rat_index)
    nearest_values = [evaluate(nearest_polynomial, x) for x in range(Q)]
    require(distance_count(rat_word, pack(nearest_values)) == min_rat_distance,
            "nearest-codeword witness replay")
    require(min_rat_distance > 0, "off-H cancellation does not make an RS word")

    result = {
        "schema": "fixed-root-acsp-control-v1",
        "scope": {
            "kind": "source-shaped algebraic control with smaller field slack",
            "full_050_compiler": False,
            "recursive_verifier_executed": False,
            "all_boolean_gate_tuples_enumerated": False,
            "all_field_valued_B_words_enumerated": False,
            "all_B_codewords_enumerated": True,
            "ordinary_degree_zero_polynomial_sentinel": -1,
            "boolean_degree_zero_word_sentinel": -1,
        },
        "field": {"size": Q, "modulus_binary": bin(MODULUS)},
        "source": {
            "H0": list(H0), "H": list(H), "zeta": ZETA,
            "constraint": "w(a)=1 at every a in H0, repeated three-literal clause",
            "satisfying_source_assignment": [1, 1],
            "candidate_A_coefficients": candidate_a,
            "candidate_source_assignment": source_values,
            "source_failure_sites": [1],
            "B_strict_cutoff": K_B,
        },
        "polynomials_ascending_coefficients": {
            "Z_H": z_h,
            "clause_selector": selector_clause,
            "range_selector": selector_range,
            "Q_A": numerator,
            "canonical_quotient": quotient,
            "nonzero_remainder": remainder,
        },
        "degree_and_rank": {
            "D_max": d_max,
            "source_050_quarter_field_margin_holds": d_max < Q / 4,
            "Z_H_image": image,
            "Z_H_binary_rank": rank,
            "Q_A_boolean_degree": anf_degree(q_values),
            "inverse_after_Z_H_boolean_degree": anf_degree(inv_values),
            "B_rat_boolean_degree": anf_degree(rat_values),
            "canonical_quotient_boolean_degree": anf_degree(unpack(quotient_word)),
        },
        "exact_counts": {
            "B_codewords": len(codewords),
            "root_bound_minimum_code_residual_failures": root_bound_failures,
            "actual_minimum_code_residual_failures": min_code_failures,
            "minimum_residual_witness_coefficients": coefficients_from_index(residual_witness_index),
            "canonical_quotient_residual_failures": residual_failures(quotient_word),
            "rational_word_residual_failures": rat_failures,
            "rational_word_distance_to_B_code": min_rat_distance,
            "nearest_rational_codeword_coefficients": nearest_polynomial,
            "arbitrary_B_control_words": len(candidate_words),
            "minimum_outer_failure_plus_code_distance_in_controls": min_tradeoff,
        },
        "rational_word_values": rat_values,
        "all_checks_passed": True,
    }
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered)
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
