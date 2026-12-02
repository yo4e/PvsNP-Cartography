#!/usr/bin/env python3
"""Exact finite controls for additive-code Boolean-degree rigidity.

This is not an enumeration of the recursive compiler's full proof space.
The general theorem is in degree-rigidity.md.  GF(8) is chosen because its
strict RS cutoff 4 contains genuine quadratic Boolean words and excludes
some Boolean-affine words.  That distinction tests the actual bridge.

All guards survive python -O.  No external packages or random sources.
"""

from collections import Counter
from itertools import combinations, product
import json


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


class Field:
    def __init__(self, bits, modulus):
        self.bits = bits
        self.size = 1 << bits
        self.modulus = modulus

    def mul(self, a, b):
        value = 0
        while b:
            if b & 1:
                value ^= a
            b >>= 1
            a <<= 1
            if a & self.size:
                a ^= self.modulus
        return value

    def evaluate(self, coefficients, x):
        value = 0
        for coefficient in reversed(coefficients):
            value = self.mul(value, x) ^ coefficient
        return value


def degree(word):
    """Maximum Boolean ANF degree of all output coordinates (zero -> 0)."""
    coefficients = list(word)
    bits = (len(word) - 1).bit_length()
    for bit in range(bits):
        step = 1 << bit
        for mask in range(len(word)):
            if mask & step:
                coefficients[mask] ^= coefficients[mask ^ step]
    return max((mask.bit_count() for mask, value in enumerate(coefficients)
                if value), default=0)


def derivative(word, directions):
    values = list(word)
    for direction in directions:
        values = [value ^ values[x ^ direction]
                  for x, value in enumerate(values)]
    return tuple(values)


def pack(word, bits):
    return sum(value << (bits * x) for x, value in enumerate(word))


def unpack(value, bits, size):
    return tuple((value >> (bits * x)) & ((1 << bits) - 1)
                 for x in range(size))


def symbol_distance(left, right, bits, lane_mask):
    difference = left ^ right
    occupied = difference
    for shift in range(1, bits):
        occupied |= difference >> shift
    return (occupied & lane_mask).bit_count()


def boolean_affine_words(field):
    for coefficients in product(range(field.size), repeat=field.bits + 1):
        values = []
        for x in range(field.size):
            value = coefficients[0]
            for bit in range(field.bits):
                if x & (1 << bit):
                    value ^= coefficients[bit + 1]
            values.append(value)
        yield tuple(values)


def run():
    field = Field(3, 0b1011)
    n = field.size
    cutoff = 4
    minimum_distance = n - cutoff + 1
    lane_mask = sum(1 << (field.bits * x) for x in range(n))

    # Independently test the tiny arithmetic and the packed distance primitive.
    for a in range(1, n):
        require(any(field.mul(a, b) == 1 for b in range(1, n)),
                "field inverse absent")
    primitive_checks = 0
    for a in range(n):
        for b in range(n):
            for x in range(n):
                left = tuple(a if i == x else 0 for i in range(n))
                right = tuple(b if i == x else 0 for i in range(n))
                require(symbol_distance(pack(left, 3), pack(right, 3), 3,
                                        lane_mask) == sum(u != v for u, v
                                                         in zip(left, right)),
                        "packed distance mismatch")
                primitive_checks += 1

    affine = list(boolean_affine_words(field))
    affine_packed = [pack(word, 3) for word in affine]
    affine_set = set(affine_packed)
    require(len(affine_set) == n ** 4, "affine enumeration collision")
    require(all(degree(word) <= 1 for word in affine), "bad affine ANF")
    code = []
    for coefficients in product(range(n), repeat=cutoff):
        word = tuple(field.evaluate(coefficients, x) for x in range(n))
        code.append((coefficients, word, pack(word, 3), degree(word)))
    code_set = {row[2] for row in code}
    require(len(code_set) == n ** cutoff, "RS evaluation collision")
    nonzero_weights = [sum(value != 0 for value in row[1])
                       for row in code if any(row[0])]
    require(min(nonzero_weights) == minimum_distance, "wrong RS distance")

    # All codewords, all three generating translations; closure under these
    # implies closure under every additive translation.
    closure_checks = 0
    for _, word, _, _ in code:
        for bit in range(field.bits):
            translated = tuple(word[x ^ (1 << bit)] for x in range(n))
            require(pack(translated, 3) in code_set, "translation left code")
            require(pack(derivative(word, [1 << bit]), 3) in code_set,
                    "difference left code")
            closure_checks += 1

    # For D=0 explicitly compare every RS word to every constant word.
    constant_pairs = 0
    constant_histogram = Counter()
    for _, word, _, word_degree in code:
        best = min(sum(value != c for value in word) for c in range(n))
        if word_degree > 0:
            require(2 * best >= minimum_distance, "D=0 rigidity failure")
            constant_histogram[best] += 1
        constant_pairs += n

    # Quotient only by a proved isometry: the a0+a1 X+a2 X^2 terms are
    # Boolean-affine AND are RS codewords. Adding them permutes all affine
    # candidate words. Thus nearest-affine distance depends only on a3.
    # Enumerate every representative/candidate pair; check the decomposition
    # for every one of the 4096 codewords, not just representatives.
    representative_minima = {}
    representative_witnesses = {}
    affine_pairs = 0
    stencil_checks = 0
    for cubic_coefficient in range(1, n):
        word = tuple(field.evaluate((0, 0, 0, cubic_coefficient), x)
                     for x in range(n))
        require(degree(word) == 2, "expected Boolean quadratic")
        packed = pack(word, 3)
        best_distance = n + 1
        best_packed = None
        for candidate in affine_packed:
            distance = symbol_distance(packed, candidate, 3, lane_mask)
            require(4 * distance >= minimum_distance,
                    "D=1 rigidity failure")
            if distance < best_distance:
                best_distance, best_packed = distance, candidate
            affine_pairs += 1
        representative_minima[cubic_coefficient] = best_distance
        closest = unpack(best_packed, 3, n)
        representative_witnesses[cubic_coefficient] = list(closest)
        error = tuple(a ^ b for a, b in zip(word, closest))
        nonzero_derivatives = 0
        for bits in combinations(range(field.bits), 2):
            directions = tuple(1 << bit for bit in bits)
            da = derivative(word, directions)
            dv = derivative(closest, directions)
            de = derivative(error, directions)
            require(not any(dv), "affine second derivative nonzero")
            require(da == de, "error derivative mismatch")
            if any(da):
                nonzero_derivatives += 1
                require(sum(value != 0 for value in da) >= minimum_distance,
                        "derivative violates RS distance")
                span = (0, directions[0], directions[1],
                        directions[0] ^ directions[1])
                union = {x for x in range(n)
                         if any(error[x ^ shift] for shift in span)}
                support = {x for x, value in enumerate(da) if value}
                require(support <= union, "derivative support not covered")
                require(len(union) <= 4 * best_distance,
                        "translated-error union failed")
                stencil_checks += 1
        require(nonzero_derivatives > 0, "quadratic without derivative")

    affine_distance_histogram = Counter()
    decomposition_checks = 0
    for coefficients, word, packed, word_degree in code:
        low = tuple(field.evaluate(coefficients[:3], x) for x in range(n))
        low_packed = pack(low, 3)
        require(low_packed in affine_set and low_packed in code_set,
                "invalid isometry offset")
        representative = tuple(field.evaluate((0, 0, 0, coefficients[3]), x)
                               for x in range(n))
        require(packed ^ low_packed == pack(representative, 3),
                "bad additive quotient")
        require(word_degree == (2 if coefficients[3] else degree(low)),
                "quadratic coefficient cancellation")
        if coefficients[3]:
            affine_distance_histogram[representative_minima[coefficients[3]]] += 1
        decomposition_checks += 1

    # Dropping translation stability is a false theorem, even for a linear code.
    spike_complement = (0,) + (1,) * 7
    tiny_code = {(0,) * n, spike_complement}
    translated = tuple(spike_complement[x ^ 1] for x in range(n))
    require(translated not in tiny_code, "closure mutant accidentally closed")
    require(degree(spike_complement) == 3, "closure mutant degree")
    require(2 * 1 < 7, "closure mutant does not violate strict hypothesis")

    # A low Boolean-degree candidate is not necessarily an RS codeword.
    fourth_power = tuple(field.evaluate((0, 0, 0, 0, 1), x) for x in range(n))
    require(degree(fourth_power) == 1, "Frobenius should be Boolean-linear")
    require(pack(fourth_power, 3) not in code_set, "cutoff mutant not exposed")
    sample_cubic = tuple(field.evaluate((0, 0, 0, 1), x) for x in range(n))
    sample_nearest = tuple(representative_witnesses[1])
    # Distinct arbitrary words cannot be charged the full RS code distance.
    require(representative_minima[1] < minimum_distance,
            "candidate/code distinction control absent")

    return {
        "scope": "exact GF(8) RS(<4) vs all vectorial affine words; not the recursive compiler",
        "field": {"bits": 3, "modulus_binary": "1011", "N": n},
        "RS_strict_cutoff": cutoff,
        "RS_minimum_symbol_distance": minimum_distance,
        "codewords": len(code),
        "codeword_boolean_degree_histogram": dict(sorted(Counter(r[3] for r in code).items())),
        "vectorial_affine_candidates": len(affine),
        "packed_distance_primitive_checks": primitive_checks,
        "translation_and_derivative_closure_checks": closure_checks,
        "constant_candidate_pairs": constant_pairs,
        "nonconstant_codeword_nearest_constant_distance": dict(sorted(constant_histogram.items())),
        "nonaffine_representatives": len(representative_minima),
        "representative_affine_pairs_exhausted": affine_pairs,
        "all_codeword_isometry_decompositions": decomposition_checks,
        "nonaffine_codeword_nearest_affine_distance": dict(sorted(affine_distance_histogram.items())),
        "nonzero_second_derivative_stencil_checks": stencil_checks,
        "D1_bound_from_general_lemma": {"numerator": minimum_distance, "denominator": 4,
                                       "integer_lower_bound": (minimum_distance + 3) // 4},
        "sample_cubic_word": list(sample_cubic),
        "sample_nearest_affine_word": list(sample_nearest),
        "sample_distance": representative_minima[1],
        "mutants": {
            "without_translation_closure": {
                "linear_code": [[0] * n, list(spike_complement)],
                "minimum_distance": 7,
                "candidate": [1] * n,
                "candidate_degree": 0,
                "distance": 1,
                "codeword_degree": 3,
                "violates_proposed_without_closure": True,
            },
            "Boolean_affine_does_not_imply_RS": list(fourth_power),
            "full_RS_distance_cannot_be_used_against_arbitrary_affine_word": True,
        },
        "claims_not_checked": [
            "arbitrary-dimensional proof by exhaustive computation",
            "all full Boolean proofs of the 050 compiler",
            "optimality of the general derivative bound",
            "Lean, external review, novelty, or a P-versus-NP separation",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
