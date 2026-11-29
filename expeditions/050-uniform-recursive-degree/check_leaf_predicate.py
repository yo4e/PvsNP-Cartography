#!/usr/bin/env python3
"""Finite controls for a public, low-degree recursive RS leaf predicate.

The arbitrary-word GF(4) checks use independent arithmetic. The larger checks
reuse Expedition 041's actual shared-cell GF(2^16) oracle and canonical honest
extensions. Boolean gate truth tables are evaluated explicitly; no gate is
simplified using an honest witness. Written proofs, not this finite run,
justify the general claims in leaf-predicate.md.
"""

import argparse
from collections import Counter
from functools import reduce
from importlib import util
from itertools import permutations, product
import json
from operator import xor
from pathlib import Path
import sys

sys.dont_write_bytecode = True


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def load(name, path):
    spec = util.spec_from_file_location(name, path)
    module = util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def anf(values):
    coefficients = list(values)
    n = len(coefficients)
    require(n > 0 and n & (n - 1) == 0, "noncube truth table")
    step = 1
    while step < n:
        for base in range(0, n, 2 * step):
            for j in range(step):
                coefficients[base + step + j] ^= coefficients[base + j]
        step <<= 1
    return coefficients


def degree(values):
    return max((mask.bit_count() for mask, c in enumerate(anf(values)) if c), default=-1)


def vanisher(points, mul):
    p = [1]
    for point in points:
        q = [0] * (len(p) + 1)
        for j, c in enumerate(p):
            q[j] ^= mul(point, c)
            q[j + 1] ^= c
        p = q
    return p


def linearized_weights(t, anchors, coefficients, mul, inv):
    """Only inverse here is that of the fixed public derivative coefficient."""
    scalar = inv(coefficients[0])
    answer = []
    for u in anchors:
        y, h, value = t ^ u, 1, 0
        for j, coefficient in enumerate(coefficients):
            value ^= mul(coefficient, h)
            if j + 1 < len(coefficients):
                h = mul(mul(h, h), y)
        answer.append(mul(scalar, value))
    return answer


def independent_small_field():
    def mul(a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            b >>= 1
            a <<= 1
            if a & 4:
                a ^= 7  # x^2+x+1
        return result

    def inv(a):
        require(a != 0, "independent zero inverse")
        return next(b for b in range(1, 4) if mul(a, b) == 1)

    def determinant_passes(points, values):
        # Expansion along the unique y column of each 3x3 minor.
        return all((mul(values[0], points[1] ^ t)
                    ^ mul(values[1], points[0] ^ t)
                    ^ mul(value, points[0] ^ points[1])) == 0
                   for t, value in zip(points[2:], values[2:]))

    def direct_membership(points, values):
        # Exhaustive polynomial coefficients are independent of interpolation.
        return any(all((a ^ mul(b, x)) == y for x, y in zip(points, values))
                   for a, b in product(range(4), repeat=2))

    cases, accepted, coefficient_cases = 0, 0, 0
    for points in permutations(range(4)):
        u = points[0] ^ points[1]
        require(u != 0, "duplicate anchors")
        coeff = [u, 1]  # Z_{0,u}(T)=u*T+T^2.
        weights = [linearized_weights(t ^ points[0], [0, u], coeff, mul, inv)
                   for t in points[2:]]
        for t, row in zip(points[2:], weights):
            direct_row = [mul(t ^ points[1], inv(u)),
                          mul(t ^ points[0], inv(u))]
            require(row == direct_row, "small-field weight mismatch")
            coefficient_cases += 1
        for values in product(range(4), repeat=4):
            direct = direct_membership(points, values)
            determinant = determinant_passes(points, values)
            frobenius = all(reduce(xor, (mul(c, y) for c, y in zip(row, values[:2])), 0)
                            == actual for row, actual in zip(weights, values[2:]))
            require(direct == determinant == frobenius, "arbitrary-word semantic mismatch")
            cases += 1
            accepted += direct

    bad_points, bad_values = (0, 0, 1, 2), (0, 0, 0, 1)
    require(determinant_passes(bad_points, bad_values)
            and not direct_membership(bad_points, bad_values),
            "duplicate-abscissa negative control failed")
    return {"field": "GF(4), modulus x^2+x+1", "distinct_point_orderings": 24,
            "supplied_words_per_ordering": 256, "arbitrary_word_comparisons": cases,
            "accepted_words_counting_orderings": accepted,
            "linearized_weight_rows_compared": coefficient_cases,
            "duplicate_abscissa_counterexample": {"points": bad_points,
                                                   "values": bad_values,
                                                   "determinant_accepts": True,
                                                   "degree_less_than_2_word": False}}


class BooleanCircuit:
    """A public XOR/AND topology, run in parallel on the full seed cube.

    A wire is its truth-table integer. All operations still emit and count
    gates even when two wires happen to agree on the honest witness.
    """

    def __init__(self, seed_bits, field_bits, mul):
        self.k, self.m, self.mul = seed_bits, field_bits, mul
        self.n = 1 << self.k
        self.ones = (1 << self.n) - 1
        self.seeds = [sum(((z >> j) & 1) << z for z in range(self.n))
                      for j in range(self.k)]
        self.degree_cache = {0: -1, self.ones: 0}
        self.degree_histogram = Counter()
        self.kind_histogram = Counter()
        self.phase_histogram = {}
        self.phase = "public"
        self.bit_product_constants = [[mul(1 << i, 1 << j) for j in range(self.m)]
                                      for i in range(self.m)]

    def bit_degree(self, truth):
        if truth not in self.degree_cache:
            self.degree_cache[truth] = degree([(truth >> z) & 1 for z in range(self.n)])
        return self.degree_cache[truth]

    def emit(self, kind, truth):
        d = self.bit_degree(truth)
        self.degree_histogram[d] += 1
        self.kind_histogram[kind] += 1
        self.phase_histogram.setdefault(self.phase, Counter())[d] += 1
        return truth

    def xor(self, left, right):
        return self.emit("XOR", left ^ right)

    def conjunction(self, left, right):
        return self.emit("AND", left & right)

    def constant(self, x):
        return tuple(self.ones if x & (1 << i) else 0 for i in range(self.m))

    def word(self, values):
        require(len(values) == self.n, "wrong proof truth table length")
        return tuple(sum(((value >> bit) & 1) << z for z, value in enumerate(values))
                     for bit in range(self.m))

    def decode(self, word):
        return [sum(((truth >> z) & 1) << bit for bit, truth in enumerate(word))
                for z in range(self.n)]

    def add(self, left, right):
        return tuple(self.xor(a, b) for a, b in zip(left, right))

    def affine_word(self, values):
        coefficients = anf(values)
        require(all(not c or mask.bit_count() <= 1 for mask, c in enumerate(coefficients)),
                "nonaffine actual public coordinate")
        answer = []
        for bit in range(self.m):
            wire = self.ones if coefficients[0] & (1 << bit) else 0
            for j in range(self.k):
                if coefficients[1 << j] & (1 << bit):
                    wire = self.xor(wire, self.seeds[j])
            answer.append(wire)
        result = tuple(answer)
        require(self.decode(result) == values, "affine public matrix mismatch")
        return result

    def linear(self, word, columns):
        # The columns are a fixed public F_2-linear map.
        answer = [0] * self.m
        for i, column in enumerate(columns):
            for j in range(self.m):
                if column & (1 << j):
                    answer[j] = self.xor(answer[j], word[i])
        return tuple(answer)

    def square(self, word):
        return self.linear(word, [self.mul(1 << i, 1 << i) for i in range(self.m)])

    def scale(self, word, scalar):
        return self.linear(word, [self.mul(scalar, 1 << i) for i in range(self.m)])

    def multiply(self, left, right):
        # No use is made of the concrete honest truth values to choose gates.
        answer = [0] * self.m
        for i in range(self.m):
            for j in range(self.m):
                term = self.conjunction(left[i], right[j])
                column = self.bit_product_constants[i][j]
                for bit in range(self.m):
                    if column & (1 << bit):
                        answer[bit] = self.xor(answer[bit], term)
        return tuple(answer)

    def coefficient(self, t, u, coefficients, normalizer):
        y = self.add(t, self.constant(u))
        h, result = self.constant(1), self.constant(0)
        for j, coefficient in enumerate(coefficients):
            result = self.add(result, self.scale(h, coefficient))
            if j + 1 < len(coefficients):
                h = self.multiply(self.square(h), y)
        return self.scale(result, normalizer)

    def zero_test(self, word):
        result = self.ones
        for wire in word:
            result = self.conjunction(result, self.xor(self.ones, wire))
        return result

    def summary(self):
        def hist(counter):
            return {str(k): v for k, v in sorted(counter.items())}
        # Four clauses for XOR, three for AND, and one final output unit.
        ordinary = 4 * self.kind_histogram["XOR"] + 3 * self.kind_histogram["AND"] + 1
        return {"gate_count": sum(self.kind_histogram.values()),
                "gates_by_kind": dict(sorted(self.kind_histogram.items())),
                "honest_gate_degree_histogram": hist(self.degree_histogram),
                "phase_degree_histograms": {p: hist(h) for p, h in self.phase_histogram.items()},
                "ordinary_clause_count_for_this_block": ordinary,
                "seed_pin_clause_occurrences_for_this_block": 2 * self.k,
                "scope": "one target residual, not the whole leaf or source verifier"}


def actual_fixture(repo):
    rs = load("predicate_actual_two_level_oracle",
              repo / "expeditions/041-two-level-distance/two_level_oracle.py")
    p, q, size, cutoff, target, ell = 3, 5, 64, 8, 32, 3
    slots, points = [], []
    for z in range(256):
        u, v = z & 15, z >> 4
        beta, basis = rs.OUTER_COORDS[v]
        j = (u >> 3) | (p << 1)
        start = (u & 7) | (q << 3)
        delta, directions = rs.row_coordinates(beta, basis, rs.INNER_AUX, j)
        require(directions[:ell] == (1, 2, 4), "nonfixed actual anchor prefix")
        slots.append(tuple(rs.inner_cell(v, j, start ^ h) for h in range(size)))
        points.append(tuple(delta ^ rs.vector(directions, start ^ h) for h in range(size)))
        require(len(set(slots[-1])) == size and len(set(points[-1])) == size,
                "noninjective actual leaf")
        require(all((points[-1][i] ^ points[-1][0]) == i for i in range(cutoff)),
                "relative-offset anchor space mismatch")
    point_degrees = [degree([points[z][h] for z in range(256)]) for h in range(size)]
    require(max(point_degrees) <= 1, "actual queried point map not affine")
    polynomial = vanisher(range(cutoff), rs.mul)
    require(all(not c or (i > 0 and i & (i - 1) == 0)
                for i, c in enumerate(polynomial)), "vanisher not linearized")
    coefficients = [polynomial[1 << j] for j in range(ell + 1)]
    require(coefficients[0] != 0, "vanisher derivative zero")
    normalizer = rs.inv(coefficients[0])
    require(rs.mul(coefficients[0], normalizer) == 1, "public normalizer wrong")

    # Direct product Lagrange weights are a separate implementation and use
    # the actual translated relative order, not a precomputed accept flag.
    reference_weights, new_weights, weight_cases = [], [], 0
    for z in range(256):
        reference = rs.check_weights(points[z], cutoff)
        proposed = [linearized_weights(points[z][h] ^ points[z][0], range(cutoff),
                                       coefficients, rs.mul, rs.inv)
                    for h in range(cutoff, size)]
        require(proposed == reference, "actual field weight mismatch")
        reference_weights.append(reference)
        new_weights.append(proposed)
        weight_cases += (size - cutoff) * cutoff

    def passes(values, weights):
        return all(reduce(xor, (rs.mul(c, y) for c, y in zip(row, values[:cutoff])), 0)
                   == actual for row, actual in zip(weights, values[cutoff:]))

    audits, comparisons, rejected_controls = [], 0, 0
    for exponent in (1, 3, 8, 31):
        cells = rs.legal_extension(exponent)
        words = [[cells[address] for address in row] for row in slots]
        r = exponent.bit_count()
        raw_degrees = [degree([words[z][h] for z in range(256)]) for h in range(size)]
        require(max(raw_degrees) <= r, "actual honest raw degree exceeds root degree")
        for z, word in enumerate(words):
            require(passes(word, reference_weights[z]) and passes(word, new_weights[z]),
                    "honest actual leaf rejected")
            comparisons += 1
            for position in (0, target):
                altered = list(word)
                altered[position] ^= 1
                old, new = passes(altered, reference_weights[z]), passes(altered, new_weights[z])
                require(old == new == False, "single-cell false word was not rejected")
                comparisons += 1
                rejected_controls += 1

        circuit = BooleanCircuit(8, 16, rs.mul)
        t_values = [points[z][target] ^ points[z][0] for z in range(256)]
        t = circuit.affine_word(t_values)
        coefficient_words = []
        for i in range(cutoff):
            result = circuit.coefficient(t, i, coefficients, normalizer)
            expected = [new_weights[z][target - cutoff][i] for z in range(256)]
            require(circuit.decode(result) == expected, "bit-level coefficient mismatch")
            coefficient_words.append(result)
        coefficient_gate_peak = max(circuit.degree_histogram)
        require(coefficient_gate_peak <= ell, "coefficient gate degree bound failed")
        circuit.phase = "proof_products_and_residual"
        residual = circuit.word([words[z][target] for z in range(256)])
        for i, coefficient in enumerate(coefficient_words):
            answer = circuit.word([words[z][i] for z in range(256)])
            residual = circuit.add(residual, circuit.multiply(coefficient, answer))
        require(all(truth == 0 for truth in residual), "honest residual not identically zero")
        circuit.phase = "zero_comparison"
        accepted = circuit.zero_test(residual)
        require(accepted == circuit.ones, "honest output not identically true")
        total_peak = max(circuit.degree_histogram)
        require(total_peak <= max(1, r + ell), "honest Boolean gate degree bound failed")
        require(max(circuit.phase_histogram["zero_comparison"]) <= 0,
                "completed residual comparison not constant on honest proof")
        audits.append({"root_monomial_exponent": exponent, "root_degree": r,
                       "maximum_actual_raw_read_degree": max(raw_degrees),
                       "coefficient_gate_peak": coefficient_gate_peak,
                       "honest_gate_peak": total_peak, "proved_bound": r + ell,
                       **circuit.summary()})

    # A non-code random-looking word checks the same public coefficient formula
    # without assuming it is a sparse perturbation of an honest word.
    for z in range(256):
        arbitrary = [((z + 17) * (h + 31) * 2053 + h * h * 73) & 65535
                     for h in range(size)]
        require(passes(arbitrary, reference_weights[z]) == passes(arbitrary, new_weights[z]),
                "arbitrary actual word mismatch")
        comparisons += 1
    require(len({audit["gate_count"] for audit in audits}) == 1,
            "circuit gate topology depends on the honest proof")
    return {"source_fixture": "Expedition 041, actual shared-cell k=8,a=3 oracle",
            "field": "GF(2^16)=GF(256)[theta]/(theta^2+theta+0x20)",
            "fixed_RR_tape_fresh_labels": [p, q], "seed_count": 256,
            "leaf_size": size, "strict_univariate_cutoff": cutoff,
            "anchor_subspace_dimension": ell,
            "anchor_values_relative_to_slot_zero": list(range(cutoff)),
            "linearized_coefficients_in_ascending_Frobenius_order": coefficients,
            "public_derivative_inverse": normalizer,
            "point_map_maximum_degree": max(point_degrees),
            "field_weight_entries_compared": weight_cases,
            "actual_word_predicate_comparisons": comparisons,
            "rejected_single_cell_controls": rejected_controls,
            "audited_target_relative_offset": target, "honest_gate_audits": audits}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {"status": "pass", "evidence_class": "finite exact controls, not the general proof",
              "independent_arbitrary_word_semantics": independent_small_field(),
              "actual_recursive_fixture": actual_fixture(args.repo_root)}
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered)
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
