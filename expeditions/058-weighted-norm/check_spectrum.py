"""Independent truth-table controls for arbitrary weighted norm lifts."""

import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
EXPEDITIONS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXPEDITIONS / "057-coset-obstruction"))
from check_lift import Field, anf_degree, power, require, subspaces


def add(values):
    result = 0
    for value in values:
        result ^= value
    return result


def embedding(field, bits):
    norm_exponent = field.order // ((1 << bits) - 1)
    generator = field.exp[norm_exponent]
    basis = [power(field, generator, i) for i in range(bits)]
    elements = [add(basis[i] for i in range(bits) if mask >> i & 1)
                for mask in range(1 << bits)]
    require(len(set(elements)) == 1 << bits, "subfield basis")
    require(all(power(field, y, 1 << bits) == y for y in elements), "subfield elements")
    norms = [power(field, x, norm_exponent) for x in range(field.size)]
    return elements, norms, norm_exponent


def evaluate(field, coefficients, y):
    return add(field.mul(c, power(field, y, exponent))
               for exponent, c in coefficients.items())


def interpolate(field, values):
    order = len(values) - 1
    require(values[0] == 0, "seed origin")
    coefficients = {}
    for exponent in range(1, order + 1):
        coefficient = add(field.mul(value, power(field, y, order - exponent))
                          for y, value in values.items() if y)
        if coefficient:
            coefficients[exponent] = coefficient
    return coefficients


def cost(a, b, exponent):
    if a == 1 and exponent == 1:
        return b
    trailing = (exponent & -exponent).bit_length() - 1
    return a * exponent.bit_count() + trailing - 1


def lifted(field, values, norms):
    return [0] + [field.mul(values[norms[x]], field.inv(x))
                  for x in range(1, field.size)]


def relative_trace(field, value, bits):
    return add(power(field, value, 1 << (bits * j)) for j in range(field.k // bits))


def spectral_cases(k, b):
    field = Field(k)
    a = k // b
    elements, norms, norm_exponent = embedding(field, b)
    randomizer = random.Random(58000 + 100 * k + b)
    coefficient_cases = [{}]
    coefficient_cases.extend({e: c} for e in range(1, 1 << b)
                             for c in (1, field.generator))
    coefficient_cases.extend({e: randomizer.randrange(1, field.size)
                              for e in range(1, 1 << b) if randomizer.randrange(3)}
                             for _ in range(12))
    trace_one = next(value for value in range(field.size)
                     if relative_trace(field, value, b) == 1)
    projection = [relative_trace(field, field.mul(trace_one, value), b)
                  for value in range(field.size)]
    require(all(projection[y] == y for y in elements), "E-linear projection fixes E")
    count = 0
    for coefficients in coefficient_cases:
        values = {y: evaluate(field, coefficients, y) for y in elements}
        require(interpolate(field, values) == coefficients, "Fourier interpolation")
        word = lifted(field, values, norms)
        degree = anf_degree(word)
        predicted = max((cost(a, b, e) for e in coefficients), default=-1)
        require(degree == predicted, "exact weighted spectral degree")
        exponents = {field.order if a == 1 and e == 1 else norm_exponent * e - 1: c
                     for e, c in coefficients.items()}
        require(word == [evaluate(field, exponents, x) for x in range(field.size)],
                "canonical polynomial and pinned origin")
        flag = [1 ^ (values[norm] & 1) for norm in norms]
        seed_degree = max((e.bit_count() for e in coefficients), default=0)
        require(anf_degree(flag) <= a * seed_degree, "projected flag degree")
        require(flag[0] == 1 and all(flag[x] == 0 for x in range(1, field.size)
                                    if values[norms[x]] == 1), "joint correctness")
        projected = {y: projection[value] for y, value in values.items()}
        projected_coefficients = {e: projection[c] for e, c in coefficients.items()
                                  if projection[c]}
        require(interpolate(field, projected) == projected_coefficients,
                "E-linear projection preserves spectral positions")
        require(anf_degree(lifted(field, projected, norms)) <= degree,
                "E-valued reduction preserves lifted degree")
        require(all(projected[y] == 1 for y, value in values.items() if value == 1),
                "E-valued reduction preserves successes")
        count += 1
    original = {y: y for y in elements}
    projected = {y: y & 1 for y in elements}
    original_degree = anf_degree(lifted(field, original, norms))
    projected_degree = anf_degree(lifted(field, projected, norms))
    if a > 1:
        require(original_degree == a - 1 and projected_degree == a + b - 2,
                "Boolean projection degree-increase control")
    else:
        require(original_degree == b, "identity norm requires origin patch")
    return {"k": k, "b": b, "a": a, "modulus": field.modulus,
            "coefficient_vectors_checked": count,
            "relative_trace_one_element": trace_one,
            "G_equals_Y_lift_degree": original_degree,
            "binary_projection_lift_degree": projected_degree}


def vanisher(field, roots):
    coefficients = [1]
    for root in roots:
        following = [0] * (len(coefficients) + 1)
        for index, coefficient in enumerate(coefficients):
            following[index] ^= field.mul(root, coefficient)
            following[index + 1] ^= coefficient
        coefficients = following
    return coefficients


def subspace_controls(k, b):
    field = Field(k)
    a = k // b
    elements, norms, _ = embedding(field, b)
    randomizer = random.Random(58100 + 100 * k + b)
    cases = Counter()
    for coordinates in subspaces(b):
        if len(coordinates) in (1, 1 << b):
            continue
        space = {elements[index] for index in coordinates}
        m = (len(space) - 1).bit_length()
        s = b - m
        polynomial = vanisher(field, space)
        require(polynomial[1] and all(not coefficient or index in {1 << j for j in range(m + 1)}
                                     for index, coefficient in enumerate(polynomial)),
                "linearized subspace vanisher")
        for draw in range(4):
            residual = {y: 0 for y in elements}
            residual[0] = 1
            for y in sorted(space - {0}):
                residual[y] = 1 if draw == 0 else randomizer.randrange(field.size)
            values = {y: 1 ^ residual[y] for y in elements}
            coefficients = interpolate(field, values)
            identity = add(field.mul(polynomial[1 << j],
                                     coefficients.get((1 << b) - (1 << j), 0))
                           for j in range(m + 1))
            require(identity == polynomial[1], "subspace coefficient identity")
            word = lifted(field, values, norms)
            degree = anf_degree(word)
            minimum = (a - 1) * s + b - 1
            require(degree >= minimum, "arbitrary amplitudes on a fixed subspace")
            if draw == 0:
                require(degree == minimum, "erasure attains the subspace lower bound")
                flag = [int(norm in space) for norm in norms]
                require(anf_degree(flag) == a * s, "attaining flag degree")
            cases[s] += 1
    return {"k": k, "b": b, "weighted_seeds_by_codimension": dict(cases)}


def minimum_weight_rigidity():
    results = []
    for b in range(2, 5):
        counts = Counter()
        for mask in range(1 << ((1 << b) - 1)):
            values = [1] + [(mask >> (x - 1)) & 1 for x in range(1, 1 << b)]
            degree = anf_degree(values)
            support = {x for x, value in enumerate(values) if value}
            for s in range(1, b):
                if degree <= s and len(support) <= 1 << (b - s):
                    require(len(support) == 1 << (b - s), "minimum flag weight")
                    require(all(x ^ y in support for x in support for y in support),
                            "minimum-weight flag support is a linear flat")
                    counts[s] += 1
        results.append({"b": b, "pinned_flags_checked": 1 << ((1 << b) - 1),
                        "minimum_weight_flags_by_degree": dict(counts)})
    return results


def averaging_control():
    field = Field(4)
    elements, norms, _ = embedding(field, 2)
    subgroup = [x for x in range(1, field.size) if norms[x] == 1]
    original = [field.inv(x) for x in range(field.size)]
    original[1] ^= 1
    averaged = [add(field.mul(h, original[field.mul(h, x)]) for h in subgroup)
                for x in range(field.size)]
    values = {0: 0}
    for x in range(1, field.size):
        value = field.mul(x, averaged[x])
        if norms[x] in values:
            require(values[norms[x]] == value, "averaged word descends through norm")
        values[norms[x]] = value
    require(set(values) == set(elements) and averaged == lifted(field, values, norms),
            "averaged word is an exact pinned norm lift")
    require(averaged[0] == 0 and all(averaged[x] == field.inv(x)
                                    for x in range(1, field.size) if x not in subgroup),
            "averaging preserves the full-cover guarantee")
    require(all(averaged[field.mul(h, x)] == field.mul(field.inv(h), averaged[x])
                for h in subgroup for x in range(field.size)), "multiplicative equivariance")
    before = anf_degree(original)
    after = anf_degree(averaged)
    require((before, after) == (4, 2), "averaging degree control")
    old_misses = sum(original[x] != field.inv(x) for x in range(1, field.size))
    new_misses = sum(averaged[x] != field.inv(x) for x in range(1, field.size))
    require((old_misses, new_misses) == (1, 5), "actual-support expansion control")
    return {"k": 4, "b": 2, "subgroup_size": len(subgroup),
            "original_degree": before, "averaged_degree": after,
            "original_nonzero_misses": old_misses, "averaged_nonzero_misses": new_misses,
            "charged_cover_cosets": 1}


def leading_exponent_bound():
    comparisons = 0
    for b in range(2, 13):
        for a in range(2, 9):
            for s in range(1, b):
                threshold = (1 << b) - (1 << (b - s))
                minimum = min(cost(a, b, exponent) for exponent in range(threshold, 1 << b))
                require(minimum == a * s + min(a, b - s) - 1,
                        "exact minimum cost above the root threshold")
                comparisons += 1
    return {"a_range": [2, 8], "b_range": [2, 12],
            "parameter_triples_checked": comparisons}


if __name__ == "__main__":
    print(json.dumps({"spectral_and_projection_controls": [spectral_cases(k, b) for k, b in
                                                          ((4, 2), (6, 2), (6, 3), (8, 4), (3, 3))],
                      "fixed_subspace_controls": [subspace_controls(k, b) for k, b in
                                                   ((4, 2), (6, 3), (8, 4))],
                      "minimum_weight_flag_rigidity": minimum_weight_rigidity(),
                      "root_threshold_cost_controls": leading_exponent_bound(),
                      "weighted_averaging_control": averaging_control()},
                     indent=2, sort_keys=True))
