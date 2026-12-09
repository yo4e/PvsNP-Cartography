"""Exhaustive bounded controls for the multiplicative-coset flag obstruction."""

import itertools
import json
import math
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
PREVIOUS = Path(__file__).resolve().parents[1] / "056-reciprocal-density"
sys.path.insert(0, str(PREVIOUS))
from check_frontier import Field, anf_degree


def require(condition, message):
    if not condition:
        raise ValueError(message)


def binary_masks(k):
    size = 1 << k
    variable_masks = [sum(1 << x for x in range(size) if x & (1 << i))
                      for i in range(k)]
    weight_masks = [sum(1 << x for x in range(size) if x.bit_count() == d)
                    for d in range(k + 1)]
    return variable_masks, weight_masks


def packed_degree(word, masks):
    variables, weights = masks
    for i, mask in enumerate(variables):
        word ^= (word << (1 << i)) & mask
    return next((d for d in range(len(weights) - 1, -1, -1)
                 if word & weights[d]), -1)


def quotient_shifts(support, order):
    full = (1 << order) - 1
    return [((support << i) | (support >> (order - i))) & full
            for i in range(order)]


def intersection_counts(support, order, count):
    shifts = quotient_shifts(support, order)
    full = (1 << order) - 1
    sizes = Counter()
    for selected in itertools.combinations(shifts, count):
        intersection = full
        for translate in selected:
            intersection &= translate
        sizes[intersection.bit_count()] += 1
    return sizes


def check_flag_moments(field, support, order, degree):
    subgroup_size = field.order // order
    for m in range(order):
        if (m * subgroup_size).bit_count() > field.k - degree - 1:
            continue
        value = 0
        for i in range(order):
            if support >> i & 1:
                value ^= field.exp[(i * subgroup_size * m) % field.order]
        require(value == int(m == 0), "reduced flag moment")


def enumerate_flags(k):
    field = Field(k)
    masks = binary_masks(k)
    results = []
    for order in range(3, 16, 2):
        if field.order % order:
            continue
        cells = [0] * order
        for i, x in enumerate(field.exp):
            cells[i % order] |= 1 << x
        word = 1
        support = 0
        histogram = Counter()
        below_half = 0
        products = 0
        for number in range(1 << order):
            if number:
                changed = (number & -number).bit_length() - 1
                word ^= cells[changed]
                support ^= 1 << changed
            degree = packed_degree(word, masks)
            histogram[degree] += 1
            if number < 32:
                values = [(word >> x) & 1 for x in range(field.size)]
                require(degree == anf_degree(values), "independent ANF degree")
            if degree >= k / 2:
                continue
            below_half += 1
            size = support.bit_count()
            require(size % 2 == 1, "odd quotient support")
            check_flag_moments(field, support, order, degree)
            if degree == 0:
                require(support == (1 << order) - 1, "constant pinned flag")
                continue
            limit = min((k - 1) // degree, order)
            for r in range(2, limit + 1):
                counts = intersection_counts(support, order, r)
                require(all(value > 0 and value % 2 for value in counts),
                        "odd intersection of distinct translates")
                require(sum(counts.values()) == math.comb(order, r),
                        "all distinct translate choices accounted")
                require(sum(value * count for value, count in counts.items())
                        == order * math.comb(size, r), "intersection incidence count")
                require(size ** r - size + 1 >= order ** (r - 1),
                        "ordered-tuple lower bound")
                products += sum(counts.values())
        results.append({"quotient_order": order,
                        "subgroup_size": field.order // order,
                        "pinned_invariant_flags": 1 << order,
                        "degree_histogram": dict(sorted(histogram.items())),
                        "flags_below_half_degree": below_half,
                        "distinct_translate_products_checked": products})
    return {"k": k, "modulus": field.modulus, "quotients": results}


def sharp_pair_controls():
    results = []
    for k in (3, 6, 9):
        field = Field(k)
        order = 7
        subgroup_size = field.order // order
        support = 0
        values = [1] * field.size
        for i, x in enumerate(field.exp):
            norm = field.exp[(i * subgroup_size) % field.order]
            trace = norm ^ field.mul(norm, norm)
            trace ^= field.mul(field.mul(norm, norm), field.mul(norm, norm))
            require(trace in (0, 1), "relative trace is binary")
            values[x] = 1 ^ trace
            if i < order and values[x]:
                support |= 1 << i
        degree = anf_degree(values)
        pairs = intersection_counts(support, order, 2)
        triples = intersection_counts(support, order, 3)
        require(degree == k // 3 and support.bit_count() == 3, "norm-trace flag")
        require(pairs == Counter({1: 21}), "sharp pair bound")
        require(triples[0] > 0 and 3 * degree == k, "strict degree cutoff attack")
        results.append({"k": k, "degree": degree, "quotient_order": order,
                        "subgroup_size": subgroup_size,
                        "quotient_support_indices": [i for i in range(order)
                                                     if support >> i & 1],
                        "pair_intersection_histogram": dict(pairs),
                        "triple_intersection_histogram": dict(triples)})
    return results


def cover_density_attack():
    field = Field(6)
    order = 7
    subgroup = [field.exp[i] for i in range(0, field.order, order)]
    original = [1 ^ field.tr(x) for x in range(field.size)]
    averaged = []
    for x in range(field.size):
        value = 0
        for h in subgroup:
            value ^= original[field.mul(h, x)]
        averaged.append(value)
    cover = {i % order for i, x in enumerate(field.exp) if original[x]}
    require(anf_degree(original) == 1 and averaged == [1] * field.size,
            "averaging may expand the actual point support")
    require(len(cover) == order, "original support needs the full coset cover")
    return {"k": 6, "subgroup_size": len(subgroup), "quotient_order": order,
            "original_nonzero_support": sum(original[1:]),
            "averaged_nonzero_support": sum(averaged[1:]),
            "cover_cosets": len(cover),
            "interpretation": "The density assumption is on the complete coset cover."}


def degree_half_boundary():
    field = Field(4)
    values = [1] + [int(field.exp[(field.log[x] * 5) % field.order] == 1)
                    for x in range(1, field.size)]
    require(anf_degree(values) == 2 and sum(values[1:]) == 5,
            "one-coset half-degree flag")
    return {"k": 4, "degree": 2, "quotient_order": 3,
            "subgroup_size": 5, "cosets_in_support": 1,
            "interpretation": "At 2D=k, two quotient translates may be disjoint."}


if __name__ == "__main__":
    results = {"exhaustive_pinned_quotient_tables": [enumerate_flags(k)
                                                    for k in range(2, 11)],
               "sharp_pair_and_strict_cutoff_controls": sharp_pair_controls(),
               "cover_density_counterexample": cover_density_attack(),
               "half_degree_boundary": degree_half_boundary()}
    print(json.dumps(results, indent=2, sort_keys=True))
