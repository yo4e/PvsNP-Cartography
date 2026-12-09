"""Exact finite joint inverse/flag feasibility on unions of multiplicative cosets."""
import itertools
import json
import math
import sys
from functools import reduce
from pathlib import Path

sys.dont_write_bytecode = True
PREVIOUS = Path(__file__).resolve().parents[1] / "056-reciprocal-density"
sys.path.insert(0, str(PREVIOUS))
from check_frontier import Field, admitted_orbits, anf_degree, enumerate_with_symmetries, require, trace_basis
from check_joint import residual, span_basis


def power(field, value, exponent):
    if not exponent:
        return 1
    return field.exp[field.log[value] * exponent % field.order] if value else 0


def xor(items):
    return reduce(int.__xor__, items, 0)


def field_solution(columns, field):
    """Column elimination with explicit coefficients in the original columns."""
    pivots = {}
    for i, column in enumerate(columns):
        active = list(column)
        combination = [0] * len(columns)
        combination[i] = 1
        for j in range(len(active)):
            coefficient = active[j]
            if not coefficient:
                continue
            if j in pivots:
                previous, representation = pivots[j]
                active = [a ^ field.mul(coefficient, b) for a, b in zip(active, previous)]
                combination = [a ^ field.mul(coefficient, b) for a, b in zip(combination, representation)]
            else:
                inverse = field.inv(coefficient)
                pivots[j] = ([field.mul(inverse, x) for x in active],
                             [field.mul(inverse, x) for x in combination])
                break
    target = [1] + [0] * (len(columns[0]) - 1)
    result = [0] * len(columns)
    for j in range(len(target)):
        coefficient = target[j]
        if not coefficient:
            continue
        if j not in pivots:
            return None
        previous, representation = pivots[j]
        target = [a ^ field.mul(coefficient, b) for a, b in zip(target, previous)]
        result = [a ^ field.mul(coefficient, b) for a, b in zip(result, representation)]
    require(all(xor(field.mul(result[i], columns[i][j]) for i in range(len(columns)))
                == int(j == 0) for j in range(len(columns[0]))), "field solution does not replay")
    return result


def binary_solution(columns):
    pivots = {}
    for i, column in enumerate(columns):
        active, representation = column, 1 << i
        while active:
            pivot = active.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = active, representation
                break
            previous, combination = pivots[pivot]
            active ^= previous
            representation ^= combination
    active, result = 1, 0
    while active:
        pivot = active.bit_length() - 1
        if pivot not in pivots:
            return None
        previous, combination = pivots[pivot]
        active ^= previous
        result ^= combination
    require(xor(c for i, c in enumerate(columns) if result >> i & 1) == 1, "binary solution")
    return result


class CosetModel:
    def __init__(self, k, subgroup_order, degree):
        self.field = Field(k)
        self.L = subgroup_order
        self.D = degree
        require(self.field.order % self.L == 0 and 0 <= degree <= k-2, "unsupported model")
        self.Q = self.field.order // self.L
        self.R = k-degree-1
        self.J0 = [j // self.L for j in range(0, self.field.size, self.L)
                   if j.bit_count() <= self.R]
        self.J1 = [(j-1) // self.L for j in range(1, self.field.size, self.L)
                   if j.bit_count() <= self.R]
        f = self.field
        # Coset i is generator^i H. Its quotient label is generator^(i L).
        self.flags = [sum(power(f, f.exp[i*self.L], m) << (k*j) for j,m in enumerate(self.J0))
                      for i in range(self.Q)]
        self.inverses = [[power(f, f.exp[i*self.L], m) for m in self.J1] for i in range(self.Q)]

    def erasure(self, support):
        return xor(self.flags[i] for i in support) == 1 and all(
            xor(self.inverses[i][j] for i in support) == int(j == 0)
            for j in range(len(self.J1)))

    def inverse_word(self, support, coefficients):
        f = self.field
        by_coset = dict(zip(support, coefficients))
        inverse = [0] + [f.inv(x) for x in range(1, f.size)]
        word = inverse.copy()
        for exponent, x in enumerate(f.exp):
            word[x] ^= f.mul(by_coset.get(exponent % self.Q, 0), inverse[x])
        require(anf_degree(word) <= self.D, "full cube inverse degree")
        return word, inverse

    def direct_words(self, support, coefficients, flags):
        f = self.field
        word, inverse = self.inverse_word(support, coefficients)
        by_coset = {coset: flags >> i & 1 for i, coset in enumerate(support)}
        flag = [1] + [0] * f.order
        for exponent, x in enumerate(f.exp):
            flag[x] = by_coset.get(exponent % self.Q, 0)
        degrees = [anf_degree(word), anf_degree(flag)]
        require(max(degrees) <= self.D, "full cube degree cap")
        misses = sum((word[x], flag[x]) != (inverse[x], int(x == 0)) for x in range(f.size))
        require(word[0] == 0 and flag[0] == 1, "pinned origin")
        return {"coset_indices": list(support), "inverse_corrections": coefficients,
                "flag_corrections": [flags >> i & 1 for i in range(len(support))],
                "actual_degrees": degrees, "joint_nonzero_misses": misses}

    def syndrome_check(self, support):
        f = self.field
        monomials = [j for j in range(f.size) if j.bit_count() <= self.R]
        columns = [sum(1 << i for i,m in enumerate(monomials) if x & m == m)
                   for x in range(f.size)]
        # Independent binary additive-coordinate parity checks on each output bit.
        values = [0] + [f.inv(x) for x in range(1,f.size)]
        targets = [xor(columns[x] for x in range(f.size) if values[x] >> bit & 1)
                   for bit in range(f.k)] + [columns[0]]
        sites = [x for j,x in enumerate(f.exp) if j % self.Q in support]
        span = span_basis(columns[x] for x in sites)
        return all(residual(target, span) == 0 for target in targets)


def all_erasure_masks(model):
    """Entire invariant mask space, as certified by the 056 cyclotomic criterion."""
    f = model.field
    orbits = [(e, r) for e, r in admitted_orbits(f.k, model.D) if e % model.L == 0]
    basis = [word for e, r in orbits for word in trace_basis(f, e, r, model.Q)]
    best, winner = -1, 0
    histogram = {}
    word = 0
    for index in range(1 << len(basis)):
        if index:
            word ^= basis[(index & -index).bit_length()-1]
        weight = word.bit_count()
        histogram[weight] = histogram.get(weight, 0) + 1
        if weight > best:
            best, winner = weight, word
    support = [i for i in range(model.Q) if not (winner >> i & 1)]
    require(model.erasure(support), "Fourier optimum fails reduced checks")
    direct = model.direct_words(support, [1]*len(support), (1 << len(support))-1)
    return {"binary_dimension": len(basis), "mask_count": 1 << len(basis),
            "orbit_leaders_and_sizes": orbits, "minimum_cosets": model.Q-best,
            "minimum_nonzero_misses": (model.Q-best)*model.L,
            "maximizer_count": histogram[best], "witness":direct}


def exhaustive(k, order, cap, maximum=5):
    model = CosetModel(k, order, cap)
    census = []
    witness = counterexample = None
    for count in range(1, min(maximum,model.Q)+1):
        records = {"t": count, "normalized_supports": math.comb(model.Q-1,count-1),
                   "inverse_feasible":0, "flag_feasible":0, "joint_feasible":0, "erasure":0}
        for tail in itertools.combinations(range(1,model.Q),count-1):
            support = (0,*tail)
            bits = binary_solution([model.flags[i] for i in support])
            coefficients = field_solution([model.inverses[i] for i in support], model.field)
            records["inverse_feasible"] += coefficients is not None
            records["flag_feasible"] += bits is not None
            records["joint_feasible"] += bits is not None and coefficients is not None
            records["erasure"] += model.erasure(support)
            if witness is None and bits is not None and coefficients is not None:
                witness = model.direct_words(support,coefficients,bits)
                require(witness["joint_nonzero_misses"] == order*count, "minimum support has an unused coset")
            if counterexample is None and bits is None and coefficients is not None:
                inverse_word, inverse = model.inverse_word(support, coefficients)
                counterexample = {"coset_indices": list(support),
                                  "inverse_corrections": coefficients,
                                  "inverse_actual_degree": anf_degree(inverse_word),
                                  "inverse_nonzero_misses": sum(a != b for a,b in zip(inverse_word,inverse))}
        census.append(records)
    require(witness is not None, "chosen case has no exact optimum in search")
    return {"k":k, "D":cap,"L":order,"Q":model.Q,"modulus":model.field.modulus,
            "generator":model.field.generator,"J0":model.J0,"J1":model.J1,
            "census":census, "joint_optimum":witness,
            "inverse_feasible_flag_impossible":counterexample,
            "erasure_optimum":all_erasure_masks(model)}


def cross_check():
    total = 0
    for k,order in [(4,3),(4,5),(6,7),(6,9)]:
        for cap in range(1,k-1):
            model = CosetModel(k,order,cap)
            for count in range(1,min(5,model.Q)+1):
                for tail in itertools.combinations(range(1,model.Q),count-1):
                    support=(0,*tail)
                    bits=binary_solution([model.flags[i] for i in support])
                    coeff=field_solution([model.inverses[i] for i in support],model.field)
                    require(model.syndrome_check(support) == (bits is not None and coeff is not None),
                            "full binary syndrome criterion differs")
                    total += 1
    return total


def family_checks():
    checked = []
    for h in range(2,11):
        k=2*h
        order=(1 << h)-1
        quotient=(1 << h)+1
        for cap in range(h,k-1):
            radius=k-cap-1
            A=1 << (k-cap-2)
            J0=[j//order for j in range(0,1 << k,order) if j.bit_count() <= radius]
            J1=[(j-1)//order for j in range(1,1 << k,order) if j.bit_count() <= radius]
            require(J0 == [0], "unexpected flag moment")
            require(sorted(A*m % quotient for m in J1) == list(range(A+1)), "Vandermonde exponents")
            checked.append({"k":k,"D":cap,"Q":quotient,"minimum_cosets":A+1})
    witnesses=[]
    for h,cap in [(3,3),(4,4),(4,5),(5,6),(6,6),(6,8)]:
        model=CosetModel(2*h,(1 << h)-1,cap)
        f=model.field
        A=1 << (2*h-cap-2)
        support=list(range(A+1))
        inverse_A=pow(A,-1,model.Q)
        nodes=[f.exp[i*model.L*inverse_A % f.order] for i in support]
        coefficients=[]
        for i,x in enumerate(nodes):
            value=1
            for j,y in enumerate(nodes):
                if j != i:
                    value=f.mul(value,f.mul(y,f.inv(x ^ y)))
            coefficients.append(value)
        require(all(xor(f.mul(c,power(f,f.exp[i*model.L],m)) for i,c in enumerate(coefficients))
                    == int(m == 0) for m in model.J1), "Lagrange coefficient syndrome")
        word=model.direct_words(support,coefficients,1)
        require(word["joint_nonzero_misses"] == (A+1)*model.L, "family support")
        witnesses.append({"k":2*h,"D":cap,**word})
    return {"all_integer_row_sets":checked,"full_cube_witnesses":witnesses}


if __name__ == "__main__":
    cases=[(6,9,3),(8,17,4),(8,15,4),(8,15,5),(10,31,6),(12,117,7)]
    censuses = [exhaustive(*case) for case in cases]
    global_erasure, _ = enumerate_with_symmetries(Field(8),4)
    comparison = next(case for case in censuses if (case["k"],case["L"],case["D"]) == (8,15,4))
    require(comparison["joint_optimum"]["joint_nonzero_misses"] == 75
            < global_erasure["minimum_misses_on_nonzero"] == 85, "global intermediate-degree comparison")
    print(json.dumps({"exact_censuses":censuses,
                      "global_erasure_comparison":global_erasure,
                      "independent_full_syndrome_comparisons":cross_check(),
                      "unit_circle_family":family_checks()},indent=2))
