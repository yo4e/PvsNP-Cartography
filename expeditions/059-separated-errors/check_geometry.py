#!/usr/bin/env python3
"""Independent small truth-table replay of the three-flat witness and attack.

No imports from the search or older expedition checkers. Exact GF(32)
polynomial-basis arithmetic, additive Mobius transform, and linear algebra.
This checker does not perform the exhaustive optimum search.
"""
import json
from collections import Counter
from functools import reduce
from itertools import combinations


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def mul(a, b):
    value = 0
    while b:
        if b & 1:
            value ^= a
        b >>= 1
        a <<= 1
        if a & 32:
            a ^= 37
    return value


def power(a, e):
    value = 1
    while e:
        if e & 1:
            value = mul(value, a)
        a = mul(a, a)
        e >>= 1
    return value


def xor(values):
    return reduce(int.__xor__, values, 0)


def rank(vectors):
    basis = {}
    for value in vectors:
        while value:
            pivot = value.bit_length() - 1
            if pivot in basis:
                value ^= basis[pivot]
            else:
                basis[pivot] = value
                break
    return len(basis)


def anf(values):
    result = list(values)
    for bit in range(5):
        for x in range(32):
            if x & (1 << bit):
                result[x] ^= result[x ^ (1 << bit)]
    return result


def degree(values):
    return max((m.bit_count() for m, c in enumerate(anf(values)) if c), default=-1)


def coefficients(values):
    # The Lagrange delta at y is 1+(Y+y)^31. In characteristic two all
    # binomial coefficients in row31 are one; the constant is values[0].
    return [values[0]] + [
        xor(mul(values[y], power(y, 31-e)) for y in range(32))
        for e in range(1, 32)
    ]


def scalar_words(values):
    return sorted({sum((((value & mask).bit_count() & 1) << y)
                       for y, value in enumerate(values))
                   for mask in range(32)})


def scalar_weights(values):
    return dict(sorted(Counter(word.bit_count() for word in scalar_words(values)
                               if word).items()))


def dot(mask, y):
    return (mask & y).bit_count() & 1


def support(values):
    return [y for y, value in enumerate(values) if value]


def affine_span_dimension(points):
    return rank([x ^ points[0] for x in points]) if points else -1


def weighted_degree(coeffs, a):
    return max((a*e.bit_count() + ((e & -e).bit_length()-1) - 1
                for e, c in enumerate(coeffs) if e and c), default=-1)


def main():
    # This is also a local field check: every nonzero label has a reciprocal.
    require(all(power(x,31) == 1 for x in range(1,32)), 'field reciprocal check')
    flat_a = [(1 ^ dot(14,y)) * (1 ^ dot(22,y)) for y in range(32)]
    flat_b = [dot(7,y) * dot(16,y) for y in range(32)]
    flat_c = [dot(5,y) * dot(25,y) for y in range(32)]
    flats = [set(support(v)) for v in [flat_a,flat_b,flat_c]]
    residual = [flat_a[y] ^ mul(3,flat_b[y]) ^ mul(9,flat_c[y]) for y in range(32)]
    seed = [1 ^ r for r in residual]
    expected_exponents = [1,2,3,4,5,6,8,9,10,17,18]
    expected_coefficients = [15,9,14,29,22,5,27,3,31,3,11]
    canonical = coefficients(seed)
    require([e for e,c in enumerate(canonical) if c] == expected_exponents,
            'canonical support mismatch')
    require([canonical[e] for e in expected_exponents] == expected_coefficients,
            'canonical coefficients mismatch')
    require(all(xor(mul(c,power(y,e)) for e,c in enumerate(canonical)) == seed[y]
                for y in range(32)), 'interpolation mismatch')
    require(seed[0] == 0 and flat_a[0] == 1, 'origin pins')
    require([len(f) for f in flats] == [8,8,8], 'flat weights')
    require([len(flats[i]&flats[j]) for i,j in combinations(range(3),2)] == [2,2,2],
            'pair intersections')
    require(not set.intersection(*flats), 'triple intersection')
    require(set(support(residual)) == set.union(*flats), 'amplitude cancellation')
    require(rank([1,3,9]) == 3, 'independent amplitudes')
    form_masks = [14,22,7,16,5,25]
    relations = [[i+1 for i in range(6) if bits >> i & 1]
                 for bits in range(1,64)
                 if xor(form_masks[i] for i in range(6) if bits >> i & 1) == 0]
    require(rank(form_masks) == 5 and relations == [[1,3,4,6]], 'factor relation')
    successes = [y for y in range(1,32) if seed[y] == 1]
    inverse_errors = [y for y in range(1,32) if seed[y] != 1]
    flag_errors = [y for y in range(1,32) if flat_a[y]]
    require(len(successes) == 14 and len(inverse_errors) == 17, 'seed success count')
    require(set(flag_errors) <= set(inverse_errors), 'new flag error')
    require(degree(seed) == degree(flat_a) == 2, 'seed degree')
    require(weighted_degree(canonical,2) == 4, 'reciprocal spectrum degree')
    require(scalar_weights(residual) == {8:3,12:4}, 'residual scalar weights')
    main_result = {
        'field_modulus_integer':37,
        'factor_masks':form_masks,
        'factor_rank':rank(form_masks),
        'factor_relations_one_based':relations,
        'amplitudes':[1,3,9],
        'flat_supports':[sorted(f) for f in flats],
        'pair_intersection_sizes':[len(flats[i]&flats[j]) for i,j in combinations(range(3),2)],
        'triple_intersection_size':len(set.intersection(*flats)),
        'residual_support_size':len(support(residual)),
        'residual_values':residual,
        'residual_image_span_dimension':rank(residual),
        'distinct_nonzero_scalar_weight_histogram':scalar_weights(residual),
        'canonical_seed_exponents':expected_exponents,
        'canonical_seed_coefficients':expected_coefficients,
        'seed_anf':[[m,c] for m,c in enumerate(anf(seed)) if c],
        'flag_anf':[[m,c] for m,c in enumerate(anf(flat_a)) if c],
        'seed_degree':degree(seed),
        'flag_seed_degree':degree(flat_a),
        'reciprocal_degree_from_spectrum':weighted_degree(canonical,2),
        'flag_lift_degree_from_spectrum':2*degree(flat_a),
        'successful_nonzero_labels':successes,
        'inverse_error_count':len(inverse_errors),
        'flag_error_count':len(flag_errors),
        'inverse_only_error_count':len(set(inverse_errors)-set(flag_errors)),
        'joint_error_count_in_GF1024_from_fiber_size':33*len(inverse_errors),
    }
    # H=(x1*x2,x3*x4,x1*x3), with x1 the low bit and independent output
    # labels 1,2,4. Translation by3 pins H at1 at the origin.
    h = [((x&1)*((x>>1)&1)) ^
         (2*((x>>2)&1)*((x>>3)&1)) ^
         (4*(x&1)*((x>>2)&1)) for x in range(32)]
    pinned = [h[x^3] for x in range(32)]
    points = support(h)
    require(len(points) == 16, 'counterexample support')
    require(rank(h) == 3, 'counterexample output span')
    require(affine_span_dimension(points) == 5, 'counterexample affine span')
    require(scalar_weights(h) == {8:5,12:2}, 'counterexample scalar weights')
    require(pinned[0] == 1 and degree(pinned) == 2, 'translated counterexample pin')
    require(scalar_weights(pinned) == scalar_weights(h), 'translation weights')
    affinely_independent = [3,7,11,19,5,12]
    require(set(affinely_independent) <= set(points) and
            affine_span_dimension(affinely_independent) == 5, 'explicit span witness')
    pinned_coefficients = coefficients(pinned)
    forbidden_quadratic = [[e,pinned_coefficients[e]] for e in [12,20,24]
                           if pinned_coefficients[e]]
    require(forbidden_quadratic, 'counterexample unexpectedly meets spectral cap')
    attack_result = {
        'support_size':len(points),
        'support_labels':points,
        'support_affine_span_dimension':affine_span_dimension(points),
        'affinely_independent_supported_points':affinely_independent,
        'output_span_dimension':rank(h),
        'distinct_nonzero_scalar_weight_histogram':scalar_weights(h),
        'translation_label':3,
        'translated_origin_value':pinned[0],
        'translated_degree':degree(pinned),
        'translated_forbidden_quadratic_coefficients':forbidden_quadratic,
    }
    print(json.dumps({'scope':'Exact32-point witness geometry; not the optimum search or a general classification',
                      'three_flat_witness':main_result,
                      'failed_classification_counterexample':attack_result},
                     indent=2,sort_keys=True))


if __name__ == '__main__':
    main()
