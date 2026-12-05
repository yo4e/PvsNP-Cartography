"""Exact reciprocal-mask and canonical interpolation controls."""
import itertools
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
EXPEDITIONS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXPEDITIONS / "050-uniform-recursive-degree"))
sys.path.insert(0, str(EXPEDITIONS / "053-root-distance"))
from recursive_geometry import BinaryField, require, xor
from field_check import anf_degree


def spaced_exponent(k, a):
    return sum(1 << j for j in range(0, k, a))


def rotations(k, e):
    modulus = (1 << k) - 1
    return [(e << j) % modulus for j in range(k)]


def mask_tables(field, a):
    e = spaced_exponent(field.bits, a)
    rotated = rotations(field.bits, e)
    h = e.bit_count()
    check_degrees = [h, h + a - 2]
    points = range(field.bound)
    x_e = [field.power(x, e) for x in points]
    inverse = [field.inv(x) if x else 0 for x in points]
    shifted = [[field.power(x, j-1) for x in points] for j in rotated]
    masks = []
    quotients = []
    for c in points:
        bits = [field.trace(field.mul(c, y)) for y in x_e]
        coeffs = [field.power(c, 1 << j) for j in range(field.bits)]
        values = [xor(field.mul(coef, power_row[x]) for coef, power_row in zip(coeffs, shifted))
                  for x in points]
        require(values == [inverse[x] if bits[x] else 0 for x in points],
                "trace expansion divided by x lost its zero value or rotation")
        require(anf_degree(bits) <= check_degrees[0], "mask degree")
        require(anf_degree(values) <= check_degrees[1], "masked reciprocal degree")
        masks.append(bits)
        quotients.append(values)
    for x in points:
        require(sum(bits[x] for bits in masks) == (field.bound // 2 if x else 0),
                "wrong single-draw probability")
    return masks, quotients, inverse


def combine(masks, quotients, draw, x):
    pending = 1
    answer = 0
    for c in draw:
        if pending:
            answer ^= quotients[c][x]
        pending &= 1 ^ masks[c][x]
    return answer, pending


def inverse_control(k, a, s, exhaustive):
    field = BinaryField(k)
    masks, quotients, exact = mask_tables(field, a)
    points = range(field.bound)
    h = spaced_exponent(k, a).bit_count()
    if exhaustive:
        draws = itertools.product(points, repeat=s)
    else:
        draws = [(0,) * s, tuple(1 << (i % k) for i in range(s)),
                 tuple((7 + 13*i) % field.bound for i in range(s))]
    failure_counts = [0] * field.bound
    repeated_counts = [0] * field.bound
    max_degree = [-1, -1]
    draw_count = 0
    for draw in draws:
        draw_count += 1
        words = [combine(masks, quotients, draw, x) for x in points]
        for x, pair in enumerate(words):
            miss = pair != (exact[x], int(x == 0))
            failure_counts[x] += miss
            if len(set(draw)) == 1:
                repeated_counts[x] += miss
            require(not miss or (x and pair == (0, 1)), "one-sided error")
        for index, bound in enumerate((s*h+a-2, s*h)):
            degree = anf_degree([pair[index] for pair in words])
            require(degree <= bound, "multi-mask degree")
            max_degree[index] = max(max_degree[index], degree)
    if exhaustive:
        require(failure_counts[0] == 0 and set(failure_counts[1:]) == {draw_count // (1 << s)},
                "independent mask failure probability")
        require(set(repeated_counts[1:]) == {field.bound // 2}, "reused mask must fail to amplify")
    return {"k": k, "a": a, "s": s, "base_modulus": field.modulus, "all_single_masks": field.bound,
            "draws_checked": draw_count, "all_draws": exhaustive,
            "max_degrees_U_P_in_checked_draws": max_degree,
            "misses_per_nonzero_input_if_exhaustive": failure_counts[1] if exhaustive else None}


def product(field, factors):
    value = 1
    for f in factors:
        value = field.mul(value, f)
    return value


def anchor_control():
    # All J=16 padded types of the m=2 source; s0=1 is an arithmetic-only fixture.
    k, m, a, s = 7, 2, 3, 2
    field = BinaryField(k)
    rows = range(m + 1)
    b = (4*m).bit_length()
    source_size = 1 << (m + b)
    source = set(range(source_size))
    points = range(field.bound)
    flats = [{(i << m) + x for x in range(1 << m) if x & ((1 << i) - 1) == (1 << i) - 1}
             for i in rows]
    z_source = [product(field, (x ^ p for p in source)) for x in points]
    owner = [int(any(x in flat for flat in flats)) for x in source]
    masks, quotients, _ = mask_tables(field, a)
    # A single draw is shared between all terms/addresses. These draws are controls.
    draws = [(1, 7), (9, 43), (0, 0), (17, 17), (19, 85)]
    exact = [0] * field.bound
    candidates = [[0] * field.bound for _ in draws]
    guaranteed = [[True] * field.bound for _ in draws]
    singularities = 0
    for flat in flats:
        origin = min(flat)
        other = source - flat
        # Independent exact quotient uses the product on H0 \ G, without division.
        d_flat = product(field, (origin ^ p for p in flat if p != origin))
        d_source = product(field, (origin ^ p for p in source if p != origin))
        constant = field.mul(d_flat, field.inv(d_source))
        for x in points:
            z_flat = product(field, (x ^ p for p in flat))
            target = field.mul(constant, product(field, (x ^ p for p in other)))
            exact[x] ^= target
            if x in source:
                require(target == int(x in flat), "honest source anchor component")
            if z_flat == 0:
                singularities += 1
                require(target == 1, "omitting P must destroy each removable value")
            for i, draw in enumerate(draws):
                u, pending = combine(masks, quotients, draw, z_flat)
                value = field.mul(field.mul(constant, z_source[x]), u) ^ pending
                if z_flat == 0 or pending == 0:
                    require(value == target, "approximate flat component on success")
                else:
                    guaranteed[i][x] = False
                candidates[i][x] ^= value
    require(exact[:source_size] == [int(x in set.union(*flats)) for x in range(source_size)],
            "canonical source assignment")
    require(sum(owner) == singularities, "singularity count")
    degrees = []
    distances = []
    for candidate, cover in zip(candidates, guaranteed):
        require(all(not good or candidate[x] == exact[x] for x, good in enumerate(cover)),
                "simultaneous field-symbol agreement on successful terms")
        degrees.append(anf_degree(candidate))
        require(degrees[-1] <= s * spaced_exponent(k, a).bit_count()+a-1, "anchor degree")
        distances.append(sum(h != v for h, v in zip(exact, candidate)))
    return {"k": k, "a": a, "s": s, "alpha_bits": m, "type_bits": b, "source_sites": source_size,
            "field_slack_for_arithmetic_fixture": 1, "full_field_sites": field.bound,
            "flat_sizes": [len(flat) for flat in flats], "singularities_checked": singularities,
            "honest_ANF_degree": anf_degree(exact), "named_shared_draws": draws,
            "candidate_ANF_degrees": degrees, "whole_field_symbol_disagreements": distances}


def exponent_control():
    count = 0
    for k in range(3, 81):
        for a in range(2, k):
            e = spaced_exponent(k, a)
            h = (k+a-1) // a
            require(e.bit_count() == h, "bad spacing")
            for j in rotations(k, e):
                require(j >= 3 and j.bit_count() == h and (j-1).bit_count() <= h+a-2,
                        "borrow crossed an oversized cyclic zero gap")
                count += 1
    return {"k_from": 3, "k_through": 80, "all_spacings_and_rotations_checked": count}


if __name__ == "__main__":
    print(json.dumps({"exponents": exponent_control(), "anchor": anchor_control(), "inverse": [
        inverse_control(*case) for case in [(3, 2, 3, True), (4, 2, 2, True), (5, 3, 2, True),
                                            (6, 2, 2, False), (7, 3, 3, False)]
    ]}, indent=2, sort_keys=True))
