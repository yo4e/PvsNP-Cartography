"""Exact bounded comparisons of weighted norm seeds and Boolean erasures.

Run from any directory with Python 3.10+; there are no third-party dependencies.
The JSON is deterministic.  Ordinary and ``python -O`` runs perform the same
checks because all guards use ``require``, not Python's removable assertions.

The large search is over *failure supports*, never over all field-valued
coefficient arrays.  For each support a linear system over GF(2^b) decides
inverse feasibility, and a separate binary system decides the zero flag.
All successful certificates are checked on the actual GF(2^(ab)) truth table.
"""

import itertools
import json
import math
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

sys.dont_write_bytecode = True
EXPEDITIONS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXPEDITIONS / "056-reciprocal-density"))
sys.path.insert(0, str(EXPEDITIONS / "057-coset-obstruction"))
from check_frontier import Field, anf_degree, require, trace_basis
from check_lift import subspaces
from check_unions import binary_solution, field_solution, power, xor


def cost(a, exponent):
    """wt_(ab)(n*exponent-1), for 1 <= exponent <= 2^b-1 and a >= 2."""
    require(a >= 2 and exponent >= 1, "outside weighted-cost domain")
    valuation = (exponent & -exponent).bit_length() - 1
    return a * exponent.bit_count() + valuation - 1


def coefficients(field, values):
    """Canonical polynomial, independently recovered from the entire table."""
    require(len(values) == field.size, "wrong table size")
    constant = values[0]
    result = {0: constant} if constant else {}
    for e in range(1, field.size):
        coefficient = xor(field.mul(values[y] ^ constant,
                                    power(field, y, (field.order-e) % field.order))
                          for y in range(1, field.size))
        if coefficient:
            result[e] = coefficient
    for x in range(field.size):
        require(xor(field.mul(c, power(field, x, e)) for e, c in result.items())
                == values[x], "Fourier coefficients fail evaluation")
    return result


def binary_rank(words):
    pivots = {}
    for word in words:
        while word:
            p = word.bit_length() - 1
            if p not in pivots:
                pivots[p] = word
                break
            word ^= pivots[p]
    return len(pivots)


@lru_cache(None)
def norm_coordinates(b, a):
    """Embed the small fixture in the big fixture by an explicit root."""
    small, big = Field(b), Field(a*b)
    kernel = big.order // small.order
    subfield = [0] + [big.exp[kernel*j] for j in range(small.order)]

    def eval_binary_polynomial(polynomial, x):
        value = 0
        for i in reversed(range(polynomial.bit_length())):
            value = big.mul(value, x) ^ ((polynomial >> i) & 1)
        return value

    root = min(x for x in subfield if eval_binary_polynomial(small.modulus, x) == 0)
    embedding = tuple(xor(power(big, root, i) for i in range(b) if y >> i & 1)
                      for y in range(small.size))
    require(len(set(embedding)) == small.size, "subfield embedding is not injective")
    for x in range(small.size):
        for y in range(small.size):
            require(embedding[x ^ y] == (embedding[x] ^ embedding[y]) and
                    embedding[small.mul(x, y)] == big.mul(embedding[x], embedding[y]),
                    "subfield embedding is not a field homomorphism")
    labels = {y: i for i, y in enumerate(embedding)}
    norms = tuple(labels[power(big, x, kernel)] for x in range(big.size))
    require(Counter(norms[1:]) == Counter({y: kernel for y in range(1, small.size)}),
            "norm fibers are not uniform")
    return big, embedding, norms, tuple(big.inv(x) for x in range(big.size)), root


def direct_lift(b, a, seed, flag=None):
    """Actual additive-cube Mobius degrees, not a spectral-degree prediction."""
    big, embedding, norms, inverse, root = norm_coordinates(b, a)
    word = [big.mul(embedding[seed[y]], inverse[x]) for x, y in enumerate(norms)]
    require(word[0] == 0, "inverse origin is not pinned")
    inverse_misses = sum(word[x] != inverse[x] for x in range(1, big.size))
    result = {"inverse_degree": anf_degree(word), "inverse_nonzero_misses": inverse_misses,
              "big_field_modulus": big.modulus, "embedding_root": root,
              "norm_fiber_size": big.order // ((1 << b)-1)}
    if flag is not None:
        zero = [flag[y] for y in norms]
        require(zero[0] == 1 and set(zero) <= {0, 1}, "invalid zero flag")
        joint = sum(word[x] != inverse[x] or zero[x] != 0 for x in range(1, big.size))
        result.update(flag_degree=anf_degree(zero), joint_nonzero_misses=joint)
    return result


class SeedModel:
    def __init__(self, b, a, degree):
        require(a >= 2 and 0 <= degree <= a*b, "unsupported norm model")
        self.b, self.a, self.D = b, a, degree
        self.f = Field(b)
        self.allowed = [e for e in range(1, self.f.size) if cost(a, e) <= degree]
        self.forbidden = [e for e in range(1, self.f.size) if e not in self.allowed]
        # Before the exact-inverse endpoint, the first row is moment 0 with RHS 1.
        self.moments = sorted((self.f.order-e) % self.f.order for e in self.forbidden)
        require(not self.moments or self.moments[0] == 0, "wrong syndrome target row")
        self.inverse_columns = {
            y: [power(self.f, y, m) for m in self.moments] for y in range(1, self.f.size)}
        self.flag_seed_cap = min(b, degree // a)
        self.flag_monomials = [m for m in range(self.f.size)
                               if m.bit_count() <= b-self.flag_seed_cap-1]
        self.flag_columns = {
            y: sum(1 << j for j, m in enumerate(self.flag_monomials) if y & m == m)
            for y in range(1, self.f.size)}

    def inverse_solution(self, support):
        if not self.moments:
            return [0] * len(support)
        if not support:
            return None
        return field_solution([self.inverse_columns[y] for y in support], self.f)

    def flag_solution(self, support):
        if not self.flag_monomials:
            return 0
        return binary_solution([self.flag_columns[y] for y in support])

    def words(self, support, corrections, flag_bits=None):
        seed = [0] + [1] * self.f.order
        for y, d in zip(support, corrections):
            seed[y] ^= d
        flag = None
        if flag_bits is not None:
            flag = [1] + [0] * self.f.order
            for j, y in enumerate(support):
                flag[y] = (flag_bits >> j) & 1
        return seed, flag

    def certify(self, support, corrections, flag_bits=None):
        seed, flag = self.words(support, corrections, flag_bits)
        spectral = coefficients(self.f, seed)
        require(0 not in spectral and set(spectral) <= set(self.allowed),
                "certificate violates weighted coefficient cap")
        predicted = max((cost(self.a, e) for e in spectral), default=-1)
        actual = direct_lift(self.b, self.a, seed, flag)
        require(predicted == actual["inverse_degree"] <= self.D, "weighted degree mismatch")
        misses = [y for y in range(1, self.f.size) if seed[y] != 1]
        require(actual["inverse_nonzero_misses"] == len(misses)*actual["norm_fiber_size"],
                "inverse whole-fiber error mismatch")
        result = {"failure_cover": list(support), "inverse_corrections": list(corrections),
                  "G_values": seed, "G_coefficients": [[e,c] for e,c in sorted(spectral.items())],
                  "seed_G_degree": anf_degree(seed), "inverse_miss_fibers": misses,
                  "direct_lift": actual}
        if flag is not None:
            require(anf_degree(flag) <= self.flag_seed_cap, "seed flag degree too large")
            require(actual["flag_degree"] == self.a*anf_degree(flag) <= self.D,
                    "flag lift degree mismatch")
            joint = [y for y in range(1,self.f.size) if seed[y] != 1 or flag[y]]
            require(actual["joint_nonzero_misses"] == len(joint)*actual["norm_fiber_size"],
                    "joint whole-fiber error mismatch")
            result.update(P_values=flag, seed_P_degree=anf_degree(flag),
                          joint_miss_fibers=joint)
        return result


def erasure_optimum(model):
    """All Boolean seeds, using cyclic orbits and an independent full-cube witness."""
    f, a, D = model.f, model.a, model.D
    seen, orbits, basis = set(), [], []
    for e in range(1, f.size):
        if e in seen:
            continue
        orbit, j = [], e
        while j not in seen:
            seen.add(j)
            orbit.append(j)
            j = 1 + ((2*j-1) % f.order)
        if max(cost(a, j) for j in orbit) <= D and a*e.bit_count() <= D:
            orbits.append(orbit)
            basis.extend(trace_basis(f, e, len(orbit), f.order))
    require(binary_rank(basis) == len(basis), "dependent Boolean trace basis")
    histogram, word, winner, best = Counter(), 0, 0, -1
    for index in range(1 << len(basis)):
        if index:
            word ^= basis[(index & -index).bit_length()-1]
        weight = word.bit_count()
        histogram[weight] += 1
        if weight > best:
            best, winner = weight, word
    support = [y for y in range(1, f.size) if not (winner >> f.log[y]) & 1]
    witness = model.certify(support, [1]*len(support), (1 << len(support))-1)
    require(len(witness["joint_miss_fibers"]) == f.order-best, "erasure optimum mismatch")
    return {"minimum_miss_fibers": f.order-best, "binary_dimension": len(basis),
            "seeds_enumerated": 1 << len(basis), "maximizer_count": histogram[best],
            "admitted_orbits": orbits, "correct_fiber_histogram": dict(sorted(histogram.items())),
            "witness": witness}


def exact_case(b, a, degree):
    model = SeedModel(b, a, degree)
    inverse = joint = None
    census, total_field_systems = [], 0
    for size in range(model.f.size):
        scanned, solved = 0, 0
        supports = [()] if size == 0 else (
            (1, *tail) for tail in itertools.combinations(range(2, model.f.size), size-1))
        possible = 1 if size == 0 else math.comb(model.f.order-1, size-1)
        for support in supports:
            scanned += 1
            flags = model.flag_solution(support)
            # After the inverse optimum is found, an impossible flag suffices to reject a cover.
            if flags is None and inverse is not None:
                continue
            correction = model.inverse_solution(support)
            solved += 1
            if correction is None:
                continue
            if inverse is None:
                inverse = model.certify(support, correction)
                require(len(inverse["inverse_miss_fibers"]) == size,
                        "minimum inverse cover has an unused point")
            if flags is not None:
                joint = model.certify(support, correction, flags)
                require(len(joint["joint_miss_fibers"]) == size,
                        "minimum joint cover has an unused point")
                break
        census.append({"cover_size": size, "normalized_covers_possible": possible,
                       "normalized_covers_scanned": scanned, "field_systems_solved": solved,
                       "complete_level": scanned == possible})
        total_field_systems += solved
        if joint is not None:
            break
    require(inverse is not None and joint is not None, "finite optimum absent")
    erasure = erasure_optimum(model)
    inverse_min = len(inverse["inverse_miss_fibers"])
    joint_min = len(joint["joint_miss_fibers"])
    require(inverse_min <= joint_min <= erasure["minimum_miss_fibers"], "optimum ordering")
    return {"b": b, "a": a, "k": a*b, "D": degree, "seed_modulus": model.f.modulus,
            "seed_generator": model.f.generator, "allowed_exponents": model.allowed,
            "flag_seed_degree_cap": model.flag_seed_cap,
            "minimum_inverse_miss_fibers": inverse_min,
            "minimum_joint_miss_fibers": joint_min,
            "minimum_erasure_miss_fibers": erasure["minimum_miss_fibers"],
            "inverse_witness": inverse, "joint_witness": joint, "erasure": erasure,
            "support_search": census, "field_systems_solved": total_field_systems}


def cost_controls():
    checked = 0
    for b in range(2, 9):
        for a in range(2, 6):
            norm = ((1 << (a*b))-1) // ((1 << b)-1)
            for e in range(1, 1 << b):
                require(cost(a, e) == (norm*e-1).bit_count(), "integer carry formula")
                checked += 1
    f = Field(3)
    identity_lift = [0] + [1]*f.order
    require(anf_degree(identity_lift) == 3, "a=1 origin counterexample failed")
    return {"integer_exponents_checked": checked,
            "a_equals_one_mutant": {"b":3, "G":"Y", "unpatched_cost":0,
                                     "actual_pinned_inverse_degree":anf_degree(identity_lift)}}


def independent_small_tables(cases):
    """Exhaust truth tables in GF(4), not supports or moment equations."""
    indexed = {(r["b"],r["a"],r["D"]):r for r in cases}
    records = []
    for a in (2, 3):
        flags = [[1] + [(bits >> j) & 1 for j in range(3)] for bits in range(8)]
        flags_info = [(flag, direct_lift(2,a,[0]*4,flag)["flag_degree"]) for flag in flags]
        inverse_min, joint_min, erasure_min = {}, {}, {}
        for values in itertools.product(range(4), repeat=3):
            seed = [0, *values]
            actual = direct_lift(2, a, seed)
            inverse_bad = {y for y in range(1,4) if seed[y] != 1}
            for D in range(1,2*a):
                if actual["inverse_degree"] > D:
                    continue
                inverse_min[D] = min(inverse_min.get(D, 3), len(inverse_bad))
                for flag, flag_degree in flags_info:
                    if flag_degree <= D:
                        bad = len(inverse_bad | {y for y in range(1,4) if flag[y]})
                        joint_min[D] = min(joint_min.get(D,3), bad)
                        if set(seed) <= {0,1} and flag == [1 ^ y for y in seed]:
                            erasure_min[D] = min(erasure_min.get(D,3), bad)
        for D in range(1,2*a):
            result = indexed[2,a,D]
            require((inverse_min[D],joint_min[D],erasure_min[D]) ==
                    (result["minimum_inverse_miss_fibers"], result["minimum_joint_miss_fibers"],
                     result["minimum_erasure_miss_fibers"]), "independent GF4 exhaustive mismatch")
        records.append({"b":2,"a":a,"G_truth_tables":64,"P_truth_tables":8,
                        "candidate_pairs":512,"degree_caps":list(range(1,2*a))})
    # A strict-gain case independently enumerated in its two-dimensional field code.
    f, best = Field(3), 7
    flags = [[1 ^ ((linear & y).bit_count() & 1) for y in range(8)] for linear in range(8)]
    for c1,c2 in itertools.product(range(8), repeat=2):
        seed = [f.mul(c1,y) ^ f.mul(c2,f.mul(y,y)) for y in range(8)]
        actual = direct_lift(3,2,seed)
        require(actual["inverse_degree"] <= 2, "independent two-term degree")
        for flag in flags:
            best = min(best, sum(seed[y] != 1 or flag[y] for y in range(1,8)))
    require(best == indexed[3,2,2]["minimum_joint_miss_fibers"] == 5,
            "strict-gain exhaustive coefficient check")
    records.append({"b":3,"a":2,"D":2,"field_coefficient_vectors":64,
                    "pinned_affine_flags":8,"candidate_pairs":512,"minimum_joint_misses":best})
    return records


def fixed_subspace_controls():
    records, total = [], 0
    for b,a in [(b,a) for b in (2,3,4) for a in (2,3)] + [(5,2)]:
        counts = Counter()
        for W in subspaces(b):
            if len(W) in (1,1 << b):
                continue
            dimension = (len(W)-1).bit_length()
            s = b-dimension
            expected = (a-1)*s+b-1
            support = sorted(W-{0})
            lower, endpoint = SeedModel(b,a,expected-1), SeedModel(b,a,expected)
            require(lower.inverse_solution(support) is None, "subspace lower bound violated")
            require(endpoint.inverse_solution(support) is not None and
                    endpoint.flag_solution(support) is not None, "subspace endpoint infeasible")
            seed = [int(y not in W) for y in range(1 << b)]
            spectrum = coefficients(endpoint.f,seed)
            require(max(cost(a,e) for e in spectrum) == expected and anf_degree(seed) == s,
                    "Boolean subspace endpoint wrong")
            counts[s] += 1
            total += 1
        records.append({"b":b,"a":a,"spaces_by_codimension":dict(sorted(counts.items()))})
    return {"proper_nonzero_subspaces_checked":total,
            "arbitrary_field_corrections_infeasible_below_exact_erasure_degree":True,
            "all_orientations":records}


def rotate_min(word, length):
    mask, answer = (1 << length)-1, word
    for _ in range(1,length):
        word = ((word << 1) & mask) | (word >> (length-1))
        answer = min(answer,word)
    return answer


def pinned_quadratic_flag_scan():
    """Bounded b=5,a=2,D=4 search; error cover equals the flag support.

    This does NOT scan covers which strictly contain the flag support.  The
    distinction matters for total flag weights 8 and 12.
    """
    model = SeedModel(5,2,4)
    f = model.f
    monomials = [m for m in range(1,f.size) if m.bit_count() <= 2]
    basis = [sum(1 << j for j,y in enumerate(f.exp) if y & m == m) for m in monomials]
    require(len(basis) == binary_rank(basis) == 15, "quadratic flag basis dimension")
    histogram, representatives, word = Counter(), Counter(), (1 << f.order)-1
    for index in range(1 << len(basis)):
        if index:
            word ^= basis[(index & -index).bit_length()-1]
        weight = 1+word.bit_count()
        histogram[weight] += 1
        if weight <= 16:
            representatives[rotate_min(word,f.order)] += 1
    by_weight = {}
    witness = None
    for word,multiplicity in sorted(representatives.items(),key=lambda item:(item[0].bit_count(),item[0])):
        require(multiplicity == 31, "unexpected scalar orbit size")
        support = [y for j,y in enumerate(f.exp) if word >> j & 1]
        flag = [1] + [int(y in support) for y in range(1,f.size)]
        require(anf_degree(flag) <= 2, "enumerated flag is not quadratic")
        weight = 1+len(support)
        row = by_weight.setdefault(weight,{"scalar_orbits":0,"flags":0,"inverse_feasible_orbits":0})
        row["scalar_orbits"] += 1
        row["flags"] += multiplicity
        correction = model.inverse_solution(support)
        if correction is not None:
            row["inverse_feasible_orbits"] += 1
            if witness is None:
                witness = model.certify(support,correction,(1 << len(support))-1)
    require(sum(row["flags"] for row in by_weight.values()) ==
            sum(v for w,v in histogram.items() if w <= 16), "flag orbit census mismatch")
    return {"b":5,"a":2,"k":10,"D":4,"seed_modulus":f.modulus,
            "allowed_exponents":model.allowed,"pinned_quadratic_flags_enumerated":1 << len(basis),
            "total_flag_weight_histogram":dict(sorted(histogram.items())),
            "exact_flag_support_search":dict(sorted(by_weight.items())),
            "maximum_allowed_nonzero_failure_fibers":15,
            "covers_strictly_larger_than_flag_support_searched":False,
            "witness":witness}


def main():
    cases = [exact_case(b,a,D) for b in (2,3,4) for a in (2,3) for D in range(1,a*b)]
    baseline = erasure_optimum(SeedModel(5,2,5))
    require(baseline["binary_dimension"] == 10 and baseline["minimum_miss_fibers"] == 11,
            "five-bit Boolean comparator changed")
    return {"scope":"Exact b=2,3,4 norm-seed optima; separate bounded b=5 flag-support scan.",
            "coefficient_field":"GF(2^b); projection from the ambient extension fixes 1 and preserves allowed exponents.",
            "degree_measure":"maximum Boolean ANF degree of all inverse output coordinates and the Boolean flag",
            "cost_controls":cost_controls(),"exact_cases":cases,
            "independent_exhaustions":independent_small_tables(cases),
            "fixed_subspace_controls":fixed_subspace_controls(),
            "quadratic_flag_scan":pinned_quadratic_flag_scan(),
            "five_bit_erasure_baseline":{"b":5,"a":2,"k":10,"D":5,
                                          "erasure":baseline}}


if __name__ == "__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
