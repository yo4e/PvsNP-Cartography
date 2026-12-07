"""Finite controls for variable spacings, their degree certificate and the flat shortcut."""
from collections import Counter
from itertools import product
from math import isqrt
from pathlib import Path
import json
import sys

sys.dont_write_bytecode = True
EXP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXP / "050-uniform-recursive-degree"))
sys.path.insert(0, str(EXP / "053-root-distance"))
from recursive_geometry import BinaryField, require, xor
from field_check import anf_degree


def ceildiv(p, q):
    return (p+q-1)//q


def score(r, weights):
    partial = 0
    bound = 0
    for w in weights:
        partial += w
        bound = max(bound, partial+ceildiv(r, w)-2)
    return bound


def balanced_schedule(r, s):
    # ceil(sqrt(r/(2j))) from the greatest integer whose square is smaller.
    return [max(2, isqrt((r-1)//(2*j))+1) for j in range(s, 0, -1)]


def schedule_at_budget(r, s, d):
    partial = 0
    weights = []
    for _ in range(s):
        budget = d+2-partial
        # Test the increasing weights only up to the lower minimizing pair.
        # All larger weights use at least as much degree and prefix budget.
        left, right = 2, isqrt(r-1)+1
        while left < right:
            w = (left+right)//2
            if w+ceildiv(r, w) <= budget:
                right = w
            else:
                left = w+1
        if left >= r or left+ceildiv(r, left) > budget:
            return None
        weights.append(left)
        partial += left
    return weights


def optimize(r, s):
    lo, hi = 0, score(r, [2]*s)
    while lo < hi:
        d = (lo+hi)//2
        if schedule_at_budget(r, s, d) is None:
            lo = d+1
        else:
            hi = d
    weights = schedule_at_budget(r, s, lo)
    require(weights and score(r, weights) == lo, "optimization result")
    return lo, weights


def field_fixture(r, weights):
    f = BinaryField(r)
    n = f.bound
    inverse = [f.inv(x) if x else 0 for x in range(n)]
    stage = []
    for w in weights:
        exponent = sum(1 << (j*r//w) for j in range(w))
        powers = [f.power(x, exponent) for x in range(n)]
        g = [[f.trace(f.mul(c, z)) for z in powers] for c in range(n)]
        u = [[inverse[x] if bit else 0 for x, bit in enumerate(row)] for row in g]
        require(all(anf_degree(row) <= w for row in g), "single mask degree")
        require(all(anf_degree(row) <= w+ceildiv(r, w)-2 for row in u), "single reciprocal degree")
        stage.append((g, u))
    fail = [0]*n
    maxima = [-1, -1]
    draws = 0
    for coeffs in product(range(n),repeat=len(weights)):
        pending = [1]*n
        word = [0]*n
        for c, (mask, partial) in zip(coeffs, stage):
            for x in range(n):
                if pending[x]:
                    word[x] ^= partial[c][x]
                    pending[x] ^= mask[c][x]
        maxima[0] = max(maxima[0], anf_degree(word))
        maxima[1] = max(maxima[1], anf_degree(pending))
        for x in range(n):
            require((word[x],pending[x]) in ((inverse[x],int(x == 0)), (0,1)), "one-sided pair")
            fail[x] += (word[x],pending[x]) != (inverse[x],int(x == 0))
        draws += 1
    require(fail == [0]+[draws>>len(weights)]*(n-1), "pointwise exact miss probability")
    require(maxima[0] <= score(r, weights) and maxima[1] <= sum(weights), "aggregate degrees")
    return dict(r=r, weights=weights, draws=draws, max_degrees_U_P=maxima,
                misses_per_nonzero_input=fail[1], certificate=score(r, weights))


def flat_fixture(r):
    f = BinaryField(r)
    inverse = [f.inv(x) if x else 0 for x in range(f.bound)]
    spaces = {frozenset([0])}
    here = spaces.copy()
    while here:
        following = {v.union(x^a for x in v) for v in here for a in range(f.bound) if a not in v}
        spaces.update(following)
        here = following
    counts = Counter()
    for w in spaces:
        if len(w) == f.bound:
            continue
        word = [0 if x in w else inverse[x] for x in range(f.bound)]
        predicted = r if xor(inverse[x] for x in w) else r-1
        require(anf_degree(word) == predicted, "full degree dichotomy on flat complements")
        counts[predicted] += 1
        for a in set(range(f.bound))-w:
            require(xor(inverse[x^a] for x in w) != 0, "nonlinear coset sum vanished")
    return {"r":r, "all_proper_binary_subspaces":sum(counts.values()), "by_actual_degree":dict(counts)}


def subgroup_checks():
    cases = []
    for a in range(2, 11):
        subgroup_order = 3**a
        r = 2*3**(a-1)
        # Since r has only prime factors 2,3 these two proper-divisor checks suffice.
        require(pow(2,r,subgroup_order) == 1 and pow(2,r//2,subgroup_order) == subgroup_order-1
                and pow(2,r//3,subgroup_order) != 1, "wrong multiplicative order")
        witness = (1 << (r//2))+2
        require(witness % subgroup_order == 1 and witness.bit_count() == 2, "weight-two exponent")
        details = {"a":a,"r":r,"erased_nonzero_inputs":subgroup_order}
        if a <= 3:
            index = ((1 << r)-1)//subgroup_order
            least = min((j*subgroup_order+1).bit_count() for j in range(1,index))
            require(least == 2, "wrong exact exponent-weight minimum")
            details["exponents_scanned"] = index-1
        if a == 2:
            f = BinaryField(r)
            word = [f.inv(x) if x and f.power(x,subgroup_order) != 1 else 0 for x in range(f.bound)]
            require(sum(y == 0 for y in word[1:]) == subgroup_order and anf_degree(word) == r-2,
                    "actual subgroup erasure table")
            details["exact_field_table_size"] = f.bound
        cases.append(details)
    return cases


def run():
    brute = 0
    for r in range(3,13):
        for s in range(1,5):
            exact = min(score(r, weights) for weights in product(range(2,r), repeat=s))
            require(exact == optimize(r,s)[0], "greedy/bisection missed optimum")
            brute += 1
    comparison = []
    for r, s in ((128,8),(512,16),(4096,64),(65536,256),(1048576,1024)):
        d, weights = optimize(r,s)
        equal = min(s*w+ceildiv(r,w)-2 for w in range(2,r))
        energy = (d+2)**2 >= 2*r*s + sum(w*w for w in weights)
        require(energy and d <= score(r, balanced_schedule(r,s)) and d < equal, "asymptotic controls")
        comparison.append({"r":r,"s":s,"variable_certificate":d,"equal_weight_certificate":equal,
                           "explicit_schedule_certificate":score(r,balanced_schedule(r,s))})
    return {"score_optima_bruteforced":brute,"schedule_examples":comparison,
            "joint_finite_fields":[field_fixture(4,[2,3]),field_fixture(5,[2,3])],
            "flat_complements":[flat_fixture(r) for r in range(2,6)],
            "infinite_family_fixtures":subgroup_checks()}


if __name__ == "__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
