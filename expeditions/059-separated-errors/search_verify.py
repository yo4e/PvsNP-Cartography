"""Independently replay 059's witnesses in the complete GF(1024) cube.

Python 3.10+, standard library only. Uses polynomial-basis multiplication,
not the C++ elimination tables or its predicted degree. All guards remain
active with python -O. The exhaustive exclusion is in the two C++ searches;
this checker does not relabel its finite witness checks as another search.
"""
from collections import Counter
import json
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPONENTS = [1, 2, 3, 4, 5, 6, 8, 9, 10, 17, 18]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def mul(x, y, modulus):
    result = 0
    top = 1 << (modulus.bit_length() - 1)
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
        if x & top:
            x ^= modulus
    return result


def power(x, exponent, modulus):
    result = 1
    while exponent:
        if exponent & 1:
            result = mul(result, x, modulus)
        exponent >>= 1
        x = mul(x, x, modulus)
    return result


def xor(values):
    result = 0
    for value in values:
        result ^= value
    return result


def anf(values):
    result = list(values)
    for bit in range((len(values) - 1).bit_length()):
        for mask in range(len(values)):
            if mask >> bit & 1:
                result[mask] ^= result[mask ^ (1 << bit)]
    return result


def degree(values):
    return max((i.bit_count() for i, c in enumerate(anf(values)) if c), default=-1)


def poly_eval(coefficients, x, modulus):
    return xor(mul(c, power(x, e, modulus), modulus) for e, c in coefficients)


def orbit_min(mask):
    candidates = []
    for _ in range(31):
        candidates.append(mask)
        mask = (mask >> 1) | ((mask & 1) << 30)
    return min(candidates)


def census():
    powers = [power(2, j, 37) for j in range(31)]
    require(set(powers) == set(range(1, 32)), "GF32 generator")
    monomials = [m for m in range(1, 32) if m.bit_count() <= 2]
    words = [sum(1 << j for j, y in enumerate(powers) if y & m == m) for m in monomials]
    histogram, orbits = Counter(), Counter()
    # Direct coefficient enumeration, independent of the C++ Gray order.
    for coefficients in range(1 << 15):
        mask = ((1 << 31) - 1) ^ xor(words[j] for j in range(15) if coefficients >> j & 1)
        weight = 1 + mask.bit_count()
        histogram[weight] += 1
        if weight <= 16:
            orbits[orbit_min(mask)] += 1
    require(all(n == 31 for n in orbits.values()), "orbit multiplicity")
    require(histogram == {8:155,12:5208,16:18259,20:8680,24:465,32:1}, "flag histogram")
    require(len(orbits) == 762, "flag orbit count")
    return powers, histogram, orbits


def embedding_and_norm():
    # Find a root of z^5+z^2+1 inside the 32-element subfield of GF1024.
    roots = [x for x in range(1024) if power(x, 32, 1033) == x and
             power(x, 5, 1033) ^ power(x, 2, 1033) ^ 1 == 0]
    require(len(roots) == 5, "seed modulus roots")
    root = min(roots)
    embedding = [xor(power(root, j, 1033) for j in range(5) if y >> j & 1) for y in range(32)]
    require(len(set(embedding)) == 32, "injective embedding")
    for x in range(32):
        for y in range(32):
            require(embedding[x ^ y] == embedding[x] ^ embedding[y], "additive embedding")
            require(embedding[mul(x, y, 37)] == mul(embedding[x], embedding[y], 1033), "multiplicative embedding")
    labels = {x:y for y,x in enumerate(embedding)}
    norms = [labels[power(x, 33, 1033)] for x in range(1024)]
    require(Counter(norms[1:]) == Counter({y:33 for y in range(1,32)}), "norm fiber sizes")
    inverse = [0] + [power(x, 1022, 1033) for x in range(1, 1024)]
    return root, embedding, norms, inverse


def check_lift(coefficients, flag, embedding, norms, inverse):
    seed = [poly_eval(coefficients, y, 37) for y in range(32)]
    require(seed[0] == 0 and flag[0] == 1, "pins")
    U = [mul(embedding[seed[y]], inverse[x], 1033) for x, y in enumerate(norms)]
    P = [flag[y] for y in norms]
    inverse_misses = [y for y in range(1, 32) if seed[y] != 1]
    joint_misses = [y for y in range(1, 32) if seed[y] != 1 or flag[y]]
    inverse_errors = sum(U[x] != inverse[x] for x in range(1,1024))
    joint_errors = sum(U[x] != inverse[x] or P[x] for x in range(1,1024))
    require(inverse_errors == 33 * len(inverse_misses), "inverse misses")
    require(joint_errors == 33 * len(joint_misses), "joint misses")
    return {"G_coefficients":[list(pair) for pair in coefficients], "G_values":seed,
            "Q_values":flag, "Q_anf_monomials":[i for i,c in enumerate(anf(flag)) if c],
            "seed_G_degree":degree(seed), "seed_Q_degree":degree(flag),
            "inverse_degree":degree(U), "flag_degree":degree(P),
            "inverse_miss_fibers":inverse_misses, "joint_miss_fibers":joint_misses,
            "inverse_nonzero_misses":inverse_errors, "joint_nonzero_misses":joint_errors}


def main():
    powers, histogram, orbits = census()
    root, embedding, norms, inverse = embedding_and_norm()
    reports = []
    first_witness = None
    checked = 0
    for target, filename in [(16,"finite-cover-results.json"),(15,"finite-cover-target15.json"),(14,"finite-cover-target14.json")]:
        data = json.loads((HERE / filename).read_text())
        require(data["success_target"] == target, "result target")
        require({int(k):v for k,v in data["flag_histogram"].items()} == histogram, "result histogram")
        require(set(row["flag_log_mask"] for row in data["orbits"]) == set(orbits), "result orbit enumeration")
        candidate_total = feasible_total = rejected_total = 0
        for row in data["orbits"]:
            mask = row["flag_log_mask"]
            weight = 1 + mask.bit_count()
            expected = comb(32 - weight, target)
            require(row["weight"] == weight and row["covers"] == expected, "orbit cover count")
            require(row["covers"] == row["rejected"] + row["feasible"], "orbit accounting")
            candidate_total += expected
            feasible_total += row["feasible"]
            rejected_total += row["rejected"]
            if row["feasible"]:
                require(target == 14, "unexpected improved witness; revise conclusion")
                coefficients = list(zip(EXPONENTS, row["witness_coefficients"]))
                flag = [1] + [0] * 31
                for j,y in enumerate(powers):
                    flag[y] = mask >> j & 1
                witness = check_lift(coefficients, flag, embedding, norms, inverse)
                require(witness["inverse_degree"] == 4 and witness["flag_degree"] == 4, "witness degrees")
                require(len(witness["inverse_miss_fibers"]) == len(witness["joint_miss_fibers"]) == 17, "witness success count")
                checked += 1
                if first_witness is None:
                    first_witness = witness
        require(data["totals"]["candidate_covers"] == candidate_total and
                data["totals"]["feasible_covers"] == feasible_total and
                data["totals"]["rejected_covers"] == rejected_total, "total accounting")
        require(target == 14 or feasible_total == 0, "exclusion report changed")
        reports.append({"success_target":target,"candidate_cover_incidences":candidate_total,
                        "feasible_cover_incidences":feasible_total})
    require(first_witness is not None and checked == 173, "positive witness coverage")
    # Independently derived by the theory branch after seeing this witness.
    # The factorization explains the positive example, not the exclusion.
    linear = lambda mask, y: (mask & y).bit_count() & 1
    factors = [[(1 ^ linear(14,y)) * (1 ^ linear(22,y)) for y in range(32)],
               [linear(7,y) * linear(16,y) for y in range(32)],
               [linear(5,y) * linear(25,y) for y in range(32)]]
    factor_weights = [1,3,9]
    residual = [xor(factor_weights[i] * factors[i][y] for i in range(3)) for y in range(32)]
    require(residual == [1 ^ g for g in first_witness["G_values"]], "three-product factorization")
    require(factors[0] == first_witness["Q_values"], "factorization flag")
    supports = [{y for y,v in enumerate(row) if v} for row in factors]
    require([len(s) for s in supports] == [8,8,8], "factor support sizes")
    intersections = [len(supports[i] & supports[j]) for i in range(3) for j in range(i+1,3)]
    require(intersections == [2,2,2] and len(set.intersection(*supports)) == 0, "factor intersections")
    require(len(set.union(*supports)) == 18 and sum(bool(v) for v in residual) == 18, "residual union")
    compatible_flag = [1 ^ (v & 1) for v in first_witness["G_values"]]
    compatible = check_lift(first_witness["G_coefficients"],compatible_flag,embedding,norms,inverse)
    require(compatible["flag_degree"] <= 4 and len(compatible["joint_miss_fibers"]) == 17,
            "binary-projected compatible flag")
    old = json.loads((HERE.parent / "058-weighted-norm/weighted-results.json").read_text())
    old_witness = old["five_bit_erasure_baseline"]["erasure"]["witness"]
    upper = check_lift(old_witness["G_coefficients"], old_witness["P_values"],embedding,norms,inverse)
    require(upper["inverse_degree"] == 5 and upper["flag_degree"] == 4 and len(upper["joint_miss_fibers"]) == 11,
            "degree-five upper bound")
    print(json.dumps({"status":"finite exact computation; not Lean verified",
                      "seed_modulus":37,"ambient_modulus":1033,"embedding_root":root,
                      "flag_histogram":dict(sorted(histogram.items())),"scalar_orbits":len(orbits),
                      "cover_accounting":reports,"degree_four_witnesses_replayed":checked,
                      "degree_four_witness":first_witness,"compatible_projection_flag":compatible,
                      "three_product_factorization":{"linear_masks":[14,22,7,16,5,25],
                                                       "weights":factor_weights,"support_sizes":[8,8,8],
                                                       "pair_intersections":intersections,
                                                       "triple_intersection":0,"union_size":18},
                      "degree_five_erasure_upper_bound":upper},indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
