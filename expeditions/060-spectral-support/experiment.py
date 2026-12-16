#!/usr/bin/env python3
"""Exact controls for output-span, product-count, and padding mechanisms.

Standard-library Python 3.10+. No prior expedition checker is imported.
These finite checks support the separately written arguments; they do not
infer a general statement from a list of successful cases. Every require
remains active under python -O. All random samples use a fixed local seed.
"""
from collections import Counter
from functools import lru_cache, reduce
from itertools import product
import json
import random


FIXTURES = {
    2: (0x7, 2), 3: (0xB, 2), 4: (0x13, 2), 5: (0x25, 2),
    6: (0x43, 2), 7: (0x83, 2), 8: (0x11B, 3), 9: (0x203, 7),
    10: (0x409, 2), 11: (0x805, 2), 12: (0x1009, 3),
    15: (0x8003, 2), 16: (0x1002B, 3),
}
RANDOM_SEED = 6002026


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def xor(values):
    return reduce(int.__xor__, values, 0)


def binary_basis(values):
    pivots = {}
    result = []
    for original in values:
        value = original
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                result.append(original)
                break
    return result


def rank(values):
    return len(binary_basis(values))


def span(basis):
    values = [0]
    for value in basis:
        values += [x ^ value for x in values]
    return values


class Field:
    def __init__(self, bits):
        self.b = bits
        self.q = 1 << bits
        self.order = self.q - 1
        self.modulus, self.generator = FIXTURES[bits]
        self.exp, self.log = [], [-1] * self.q
        value = 1
        for index in range(self.order):
            require(value != 0 and self.log[value] == -1, "nonprimitive field fixture")
            self.exp.append(value)
            self.log[value] = index
            value = self.raw_mul(value, self.generator)
        require(value == 1, "generator cycle did not close")
        self.trace_mask = sum(self.trace(1 << i) << i for i in range(bits))

    def raw_mul(self, left, right):
        value = 0
        while right:
            if right & 1:
                value ^= left
            right >>= 1
            left <<= 1
            if left & self.q:
                left ^= self.modulus
        return value

    def mul(self, left, right):
        return self.exp[(self.log[left] + self.log[right]) % self.order] if left and right else 0

    def power(self, value, exponent):
        if not exponent:
            return 1
        return self.exp[(self.log[value] * exponent) % self.order] if value else 0

    def inverse(self, value):
        require(value != 0, "zero reciprocal")
        return self.power(value, self.order - 1)

    def trace(self, value):
        answer = xor(self.power(value, 1 << i) for i in range(self.b))
        require(answer in (0, 1), "nonbinary trace")
        return answer

    def evaluate(self, polynomial, value):
        return xor(self.mul(c, self.power(value, e)) for e, c in polynomial.items())

    def multiply_polynomials(self, first, second):
        answer = {}
        for e, c in first.items():
            for d, v in second.items():
                exponent = 1 + ((e + d - 1) % self.order) if e + d else 0
                answer[exponent] = answer.get(exponent, 0) ^ self.mul(c, v)
        return {e: c for e, c in answer.items() if c}

    @lru_cache(None)
    def linear_form(self, mask):
        # Solve for beta in parity(mask & y) = Tr(beta*y). This uses the
        # trace pairing on basis inputs, then independently checks all y.
        rows = [sum(self.trace(self.mul(1 << i, 1 << j)) << j for j in range(self.b))
                | (((mask >> i) & 1) << self.b) for i in range(self.b)]
        for column in range(self.b):
            candidates = [i for i in range(column, self.b) if rows[i] >> column & 1]
            require(candidates, "singular trace pairing")
            pivot = candidates[0]
            rows[column], rows[pivot] = rows[pivot], rows[column]
            for i in range(self.b):
                if i != column and rows[i] >> column & 1:
                    rows[i] ^= rows[column]
        beta = sum((rows[i] >> self.b) << i for i in range(self.b))
        polynomial = {1 << i: self.power(beta, 1 << i) for i in range(self.b)} if beta else {}
        require(all((self.mul(beta, y) & self.trace_mask).bit_count() % 2
                    == (mask & y).bit_count() % 2 for y in range(self.q)),
                "trace form does not match binary coordinates")
        return polynomial


@lru_cache(None)
def field(bits):
    return Field(bits)


@lru_cache(None)
def embedding(seed_bits, output_bits):
    small, big = field(seed_bits), field(output_bits)
    require(output_bits % seed_bits == 0, "nonextension field")
    if seed_bits == output_bits:
        return tuple(range(small.q))

    def evaluate_modulus(x):
        result = 0
        for i in reversed(range(small.modulus.bit_length())):
            result = big.mul(result, x) ^ ((small.modulus >> i) & 1)
        return result

    step = big.order // small.order
    roots = [big.exp[step * j] for j in range(small.order) if not evaluate_modulus(big.exp[step * j])]
    require(len(roots) == seed_bits, "wrong embedded seed roots")
    root = min(roots)
    result = tuple(xor(big.power(root, i) for i in range(seed_bits) if y >> i & 1)
                   for y in range(small.q))
    require(len(set(result)) == small.q, "noninjective field embedding")
    for x in range(small.q):
        for y in range(small.q):
            require(result[x ^ y] == result[x] ^ result[y] and
                    result[small.mul(x, y)] == big.mul(result[x], result[y]),
                    "field embedding operation mismatch")
    return result


def coefficients(small, big, embedded, values):
    """Full multiplicative interpolation, independent of product expansion."""
    require(len(values) == small.q, "incorrect truth-table length")
    answer = {0: values[0]} if values[0] else {}
    shifted = [values[y] ^ values[0] for y in small.exp]
    for exponent in range(1, small.q):
        step = small.order - exponent
        coefficient = xor(big.mul(v, embedded[small.exp[(j * step) % small.order]])
                          for j, v in enumerate(shifted) if v)
        if coefficient:
            answer[exponent] = coefficient
    return answer


def anf(values):
    result = list(values)
    bits = (len(values) - 1).bit_length()
    for bit in range(bits):
        for mask in range(len(values)):
            if mask >> bit & 1:
                result[mask] ^= result[mask ^ (1 << bit)]
    return result


def degree(values):
    return max((m.bit_count() for m, c in enumerate(anf(values)) if c), default=-1)


def exponent_cost(exponent, a):
    require(a >= 2 and exponent > 0, "outside weighted spectrum domain")
    return a * exponent.bit_count() + (exponent & -exponent).bit_length() - 2


def weighted_cost(polynomial, a):
    require(not polynomial.get(0, 0), "un-pinned seed polynomial")
    return max((exponent_cost(e, a) for e, c in polynomial.items() if c), default=-1)


def orbit(exponent, bits):
    result, value, mask = [], exponent, (1 << bits) - 1
    while value not in result:
        result.append(value)
        value = ((value << 1) & mask) | (value >> (bits - 1))
    return result


def vanisher(f, basis):
    polynomial = {1: 1}
    for point in basis:
        value = f.evaluate(polynomial, point)
        require(value != 0, "dependent vanisher basis")
        squared = f.multiply_polynomials(polynomial, polynomial)
        for e, c in polynomial.items():
            squared[e] = squared.get(e, 0) ^ f.mul(value, c)
        polynomial = {e: c for e, c in squared.items() if c}
    return polynomial


def recurrence_checks(small, big, polynomial, values):
    basis = binary_basis(values)
    r = len(basis)
    if not r:
        return 0
    # The annihilator may have degree q_F when the output span is all F;
    # canonical reduction then loses its two leading terms. The recurrence
    # control uses the unreduced linearized coefficients, built afresh.
    linear = {0: 1}
    for point in basis:
        value = xor(big.mul(c, big.power(point, 1 << j)) for j, c in linear.items())
        require(value != 0, "dependent output basis")
        next_linear = {j + 1: big.mul(c, c) for j, c in linear.items()}
        for j, c in linear.items():
            next_linear[j] = next_linear.get(j, 0) ^ big.mul(value, c)
        linear = {j: c for j, c in next_linear.items() if c}
    require(linear.get(0) and linear.get(r), "vanisher endpoints")
    count, seen = 0, set()
    for exponent in range(1, small.q):
        if exponent in seen:
            continue
        cycle = orbit(exponent, small.b)
        seen.update(cycle)
        if not any(polynomial.get(e, 0) for e in cycle):
            continue
        for i, e in enumerate(cycle):
            value = xor(big.mul(c, big.power(polynomial.get(cycle[(i - j) % len(cycle)], 0), 1 << j))
                        for j, c in linear.items())
            require(value == 0, "output-annihilator coefficient recurrence")
            require(any(polynomial.get(cycle[(i + j) % len(cycle)], 0) for j in range(r)),
                    "active orbit has r consecutive zero coefficients")
            count += 1
    return count


def projection_exhaustion():
    small, big = field(2), field(4)
    embedded = embedding(2, 4)
    scalar_cost = {}
    for word in range(1 << 3):
        values = [0] + [(word >> j) & 1 for j in range(3)]
        scalar_cost[word] = weighted_cost(coefficients(small, big, embedded, values), 2)
    checked, nonzero, recurrence_count = 0, 0, 0
    ranks, max_gain = Counter(), {}
    examples = {}
    for tail in product(range(big.q), repeat=3):
        values = [0, *tail]
        r = rank(values)
        ranks[r] += 1
        polynomial = coefficients(small, big, embedded, values)
        base_cost = weighted_cost(polynomial, 2)
        recurrence_count += recurrence_checks(small, big, polynomial, values)
        for functional in range(1, big.q):
            checked += 1
            word = sum(((value & functional).bit_count() & 1) << j for j, value in enumerate(tail))
            if not word:
                continue
            nonzero += 1
            gain = scalar_cost[word] - base_cost
            require(gain <= min(r,small.b) - 1, "rank-sensitive projection bound failed")
            if gain > max_gain.get(r, -100):
                max_gain[r] = gain
                examples[r] = {"G_values":values,"functional_mask":functional,
                               "inverse_cost":base_cost,"projected_inverse_cost":scalar_cost[word]}
    # Extra ambient-output fixtures cover r>b by more than one dimension.
    small3, big6 = field(3), field(6)
    embedded36 = embedding(3, 6)
    ambient = []
    for values in ([0,1,2,4,8,16,32,3], [0,1,2,4,8,16,3,7]):
        polynomial = coefficients(small3,big6,embedded36,values)
        r = rank(values)
        base_cost = weighted_cost(polynomial,2)
        recurrence_count += recurrence_checks(small3,big6,polynomial,values)
        gain_max = -100
        for functional in range(1,big6.q):
            projected = [(x & functional).bit_count() & 1 for x in values]
            if not any(projected):
                continue
            gain = weighted_cost(coefficients(small3,big6,embedded36,projected),2)-base_cost
            require(gain <= min(r,small3.b)-1, "larger ambient rank projection bound")
            gain_max = max(gain_max,gain)
        ambient.append({"G_values":values,"output_span_dimension":r,
                        "inverse_cost":base_cost,"maximum_projection_gain":gain_max})
    return {"input_bits":2,"output_bits":4,"pinned_tables":big.q**3,
            "functional_checks":checked,"nonzero_projection_checks":nonzero,
            "output_rank_histogram":dict(sorted(ranks.items())),"max_gain_by_rank":max_gain,
            "max_gain_examples":examples,"active_recurrence_positions_checked":recurrence_count,
            "additional_ambient_fixtures":ambient}


def linearized_sharpness():
    cases = []
    for b in range(2,9):
        f = field(b)
        for r in range(1,b+1):
            for multiplier in ([1] if r==b else [1,2]):
                basis = [f.mul(multiplier,1<<j) for j in range(b-r)]
                L = vanisher(f,basis)
                witness_input = next(y for y in range(f.q) if f.evaluate(L,y))
                scale = f.inverse(f.evaluate(L,witness_input))
                G = {e:f.mul(scale,c) for e,c in L.items()}
                values = [f.evaluate(G,y) for y in range(f.q)]
                require(rank(values)==r and values[witness_input]==1 and values[0]==0,
                        "linearized sharpness rank or pin")
                require({y for y,v in enumerate(values) if not v}==set(span(basis)),
                        "linearized sharpness kernel")
                require(coefficients(f,f,tuple(range(f.q)),values)==G,"vanisher interpolation")
                projected = [v&1 for v in values]
                P = coefficients(f,f,tuple(range(f.q)),projected)
                require(degree(values)==degree(projected)==1,"linearized maps not linear")
                costs = []
                for a in (2,3):
                    first,second=weighted_cost(G,a),weighted_cost(P,a)
                    require(first==a+b-r-1 and second==a+b-2 and second-first==r-1,
                            "projection loss not sharp")
                    costs.append({"a":a,"G_cost":first,"projected_cost":second,"gain":second-first})
                cases.append({"b":b,"r":r,"kernel_basis":basis,"output_scale":scale,
                              "successful_seed_values":sum(v==1 for v in values),"costs":costs})
    return {"cases_checked":len(cases),"scope":"representative kernels in b=2..8; every rank1..b",
            "cases":cases}


def solve_two_weights(f, rows):
    """All solutions of A+alpha*B+beta*C=0; require rank(1,alpha,beta)=3."""
    rows = [list(row) for row in rows]
    pivots = []
    for column in range(2):
        start = len(pivots)
        candidates = [i for i in range(start,len(rows)) if rows[i][column]]
        if not candidates:
            continue
        row = candidates[0]
        rows[start],rows[row]=rows[row],rows[start]
        inverse=f.inverse(rows[start][column])
        rows[start]=[f.mul(v,inverse) for v in rows[start]]
        for i in range(len(rows)):
            if i!=start and rows[i][column]:
                v=rows[i][column]
                rows[i]=[x^f.mul(v,y) for x,y in zip(rows[i],rows[start])]
        pivots.append(column)
    if any(not row[0] and not row[1] and row[2] for row in rows):
        return None,"inconsistent field equations",len(pivots)
    base=[0,0]
    for row,column in zip(rows,pivots):
        base[column]=row[2]
    directions=[]
    for free in sorted(set(range(2))-set(pivots)):
        v=[0,0];v[free]=1
        for row,column in zip(rows,pivots):
            v[column]=row[free]
        directions.append(v)
    if len(directions)==2:
        return [2,4],"all weights permitted",0
    parameters=range(f.q) if directions else range(1)
    for parameter in parameters:
        candidate=[x^f.mul(parameter,y) for x,y in zip(base,directions[0])] if directions else base
        if rank([1,*candidate])==3:
            return candidate,"independent weights found",len(pivots)
    return None,"all field solutions have dependent weights",len(pivots)


def padded_shape():
    cases=[]
    masks=[14,22,7,16,5,25]
    for b in range(5,11):
        f=field(b)
        forms=[f.linear_form(mask) for mask in masks]
        A=f.multiply_polynomials({0:1,**forms[0]},{0:1,**forms[1]})
        B=f.multiply_polynomials(forms[2],forms[3])
        C=f.multiply_polynomials(forms[4],forms[5])
        first=dict(A);first.pop(0,None)  # G = 1+A+alpha B+beta C.
        positions=set(first)|set(B)|set(C)
        excluded=[]
        for D in range(0,b+2):
            forbidden=[e for e in sorted(positions) if exponent_cost(e,2)>D]
            weights,reason,system_rank=solve_two_weights(f,[(B.get(e,0),C.get(e,0),first.get(e,0)) for e in forbidden])
            if weights is not None:
                best_degree,best_weights=D,[1,*weights]
                break
            excluded.append({"D":D,"field_rank":system_rank,"reason":reason})
        else:
            raise RuntimeError("known padded weights were not feasible")
        variants=[]
        for label,weights in [("unchanged_weights",[1,3,9]),("all_independent_weights_optimum",best_weights)]:
            canonical={e:first.get(e,0)^f.mul(weights[1],B.get(e,0))^f.mul(weights[2],C.get(e,0)) for e in positions}
            canonical={e:c for e,c in canonical.items() if c}
            components=[]
            for y in range(f.q):
                ls=[(mask&y).bit_count()&1 for mask in masks]
                components.append(((1^ls[0])*(1^ls[1]),ls[2]*ls[3],ls[4]*ls[5]))
            values=[1^xor(f.mul(w,c) for w,c in zip(weights,row)) for row in components]
            require(values[0]==0 and rank(values)==3 and degree(values)==2,"padded geometry rank or pin")
            require(coefficients(f,f,tuple(range(f.q)),values)==canonical,"padded canonical interpolation")
            require(sum(v!=1 for v in values)==18*(1<<(b-5)),"padded residual support")
            actual=weighted_cost(canonical,2)
            require(actual>=b-1,"flat-component output-rank bound")
            if label=="all_independent_weights_optimum":
                require(actual==best_degree,"weight optimization degree")
            variants.append({"label":label,"weights":weights,"inverse_cost_a2":actual,
                             "output_span_dimension":rank(values),"seed_degree":degree(values),
                             "nonzero_missed_seed_values":sum(v!=1 for v in values[1:]),
                             "successful_seed_values":sum(v==1 for v in values),
                             "canonical_coefficients":[[e,c] for e,c in sorted(canonical.items())]})
        scalar_seed=dict(A);scalar_seed.pop(0,None)
        require(weighted_cost(scalar_seed,2)==b+1,"flat component spectral cost")
        cases.append({"b":b,"seed_modulus":f.modulus,"factor_masks":masks,
                      "factor_span_dimension":rank(masks),"residual_support_density":"9/16",
                      "flat_component_inverse_cost_a2":weighted_cost(scalar_seed,2),
                      "rank_three_lower_bound_a2":b-1,"variants":variants,
                      "all_weight_search_excluded_caps":excluded})
    return {"scope":"fixed coordinate padding and every independent output-weight pair in GF(2^b); not every orientation or ambient-field weight pair",
            "cases":cases}


def product_count_attacks():
    rng=random.Random(RANDOM_SEED)
    trials=nonzero=vanished=independent_factors=dependent_factors=dependent_weights=0
    interpolation_checks=0
    equality_examples=[]
    configurations=[(b,b,a) for b in range(2,9) for a in (2,3)]
    configurations += [(b,a*b,a) for b in range(2,6) for a in (2,3)]
    for b,output_bits,a in configurations:
        small,big=field(b),field(output_bits)
        embedded=embedding(b,output_bits)
        for t in sorted({1,2,3,4,5,b+1}):
            for trial in range(8):
                local_rank=min(b,max(1,t)) if trial%2 else b
                pairs=[(rng.randrange(1<<local_rank),rng.randrange(2),
                        rng.randrange(1<<local_rank),rng.randrange(2)) for _ in range(t)]
                weights=[rng.randrange(big.q) if trial%3 else 1 for _ in range(t)]
                if t>=2 and trial==7:
                    pairs[-1]=pairs[0];weights[-1]=weights[0]
                affine=[rng.randrange(big.q) for _ in range(b)]
                polynomial={1<<j:c for j,c in enumerate(affine) if c}
                for (m,c,n,d),weight in zip(pairs,weights):
                    left={**small.linear_form(m)};right={**small.linear_form(n)}
                    if c:left[0]=1
                    if d:right[0]=1
                    term=small.multiply_polynomials(left,right)
                    for e,v in term.items():
                        polynomial[e]=polynomial.get(e,0)^big.mul(weight,embedded[v])
                polynomial={e:c for e,c in polynomial.items() if e and c} # pin G(0)=0
                origin=xor(big.mul(w,c*d) for (_,c,_,d),w in zip(pairs,weights))
                values=[]
                for y in range(small.q):
                    value=xor(big.mul(c,big.power(embedded[y],1<<j)) for j,c in enumerate(affine)) ^ origin
                    for (m,c,n,d),weight in zip(pairs,weights):
                        product_bit=(((m&y).bit_count()&1)^c)*(((n&y).bit_count()&1)^d)
                        value ^= big.mul(weight,product_bit)
                    values.append(value)
                require(values[0]==0 and degree(values)<=2,"product seed degree or pin")
                require(all(big.evaluate(polynomial,embedded[y])==values[y] for y in range(small.q)),
                        "product expansion does not match values")
                if trial==0 and t in (1,3):
                    require(coefficients(small,big,embedded,values)==polynomial,"product interpolation")
                    interpolation_checks+=1
                active=sum(bool(w) for w in weights)
                d=rank([mask for pair,w in zip(pairs,weights) if w for mask in (pair[0],pair[2])])
                trials+=1
                independent_factors += d==2*active
                dependent_factors += d<2*active
                dependent_weights += rank(weights)<active
                quadratic=any(e.bit_count()==2 and c for e,c in polynomial.items())
                if not quadratic:
                    vanished+=1
                    continue
                nonzero+=1
                actual=weighted_cost(polynomial,a)
                lower=2*a+b-active-2
                require(actual>=lower,"general dependent-product bound failed")
                if actual==lower and len(equality_examples)<12:
                    equality_examples.append({"b":b,"output_bits":output_bits,"a":a,
                                              "nonzero_weighted_products":active,"factor_span":d,
                                              "output_weight_span":rank(weights),"inverse_cost":actual})
    # Removing the nonzero-quadratic hypothesis would make the bound false.
    # Equal weighted copies of the same product cancel; an affine Y remains.
    mutant={"b":5,"a":2,"products":2,"same_product":"l_1*l_2 twice with weight1",
            "remaining_seed":"Y","actual_inverse_cost":1,"unguarded_claimed_lower_bound":5,
            "quadratic_part_nonzero":False}
    require(weighted_cost({1:1},2)==1<2*2+5-2-2,"quadratic-cancellation guard mutant")
    return {"random_seed":RANDOM_SEED,"trials":trials,"nonzero_quadratic_trials":nonzero,
            "quadratic_part_vanished":vanished,"dependent_factor_trials":dependent_factors,
            "independent_factor_trials":independent_factors,"dependent_amplitude_trials":dependent_weights,
            "full_interpolation_checks":interpolation_checks,"equality_examples":equality_examples,
            "nonzero_quadratic_guard_mutant":mutant}


def gap_minimum():
    cases=[]
    exponent_checks=0
    for b in range(2,13):
        for a in (2,3,4):
            for s in range(1,b+1):
                start=(1<<b)-(1<<(b-s))
                candidates=[]
                for e in range(start,1<<b):
                    exponent_checks+=1
                    candidates.append((max(exponent_cost(x,a) for x in orbit(e,b)),e))
                actual,witness=min(candidates)
                length=b-s+1
                predicted=a*(s-1)-2+min(a*t+(length+t-1)//t for t in range(1,length+1))
                require(actual==predicted,"prefix/gap minimum formula")
                cases.append({"a":a,"b":b,"s":s,"minimum_boolean_orbit_cost":actual,
                              "attaining_exponent":witness})
    return {"max_b":12,"a_values":[2,3,4],"parameter_cases":len(cases),
            "exponents_checked_with_parameter_multiplicity":exponent_checks,"cases":cases}


def quadratic_bent_family():
    """Known trace/norm quadratics: few products grow with seed dimension.

    A quadratic with nondegenerate polar form in 2h variables has a
    decomposition into h binary products plus an affine part. Here that
    decomposition is actually reconstructed and evaluated, not inferred
    solely from the rank. No novelty claim is attached to this family.
    """
    cases=[]
    for h in range(1,5):
        b=2*h
        f=field(b)
        subfield=[c for c in range(f.q) if f.power(c,1<<h)==c]
        require(len(subfield)==1<<h,"nested norm subfield size")
        for c in subfield[1:]:
            values=[]
            for y in range(f.q):
                norm=f.power(y,(1<<h)+1)
                value=xor(f.power(f.mul(c,norm),1<<j) for j in range(h))
                require(value in (0,1),"trace/norm value not Boolean")
                values.append(value)
            expected={((1<<h)+1)<<j:f.power(c,1<<j) for j in range(h)}
            canonical=coefficients(f,f,tuple(range(f.q)),values)
            require(canonical==expected,"trace/norm canonical polynomial")
            require(values[0]==0 and rank(values)==1 and degree(values)==2,"trace/norm pin or degree")
            successes=sum(values)
            require(successes==(1<<(2*h-1))+(1<<(h-1)),"trace/norm success count")

            def polar(x,y):
                return values[x^y]^values[x]^values[y]

            matrix=[sum(polar(1<<i,1<<j)<<j for j in range(b)) for i in range(b)]
            require(rank(matrix)==b,"trace/norm polar form is degenerate")
            remaining=[1<<i for i in range(b)]
            basis=[]
            while remaining:
                u=remaining.pop(0)
                candidates=[j for j,v in enumerate(remaining) if polar(u,v)]
                require(candidates,"missing symplectic pair")
                v=remaining.pop(candidates[0])
                remaining=[z^(u if polar(z,v) else 0)^(v if polar(z,u) else 0) for z in remaining]
                basis.extend([u,v])
            require(rank(basis)==b,"dependent symplectic coordinates")
            coordinates={xor(basis[i] for i in range(b) if mask>>i&1):mask for mask in range(f.q)}
            dual_masks=[sum(((coordinates[1<<j]>>i)&1)<<j for j in range(b)) for i in range(b)]
            affine=[values[v] for v in basis]
            for y in range(f.q):
                bits=[(mask&y).bit_count()&1 for mask in dual_masks]
                reconstructed=xor(bits[2*j]*bits[2*j+1] for j in range(h))^xor(v*z for v,z in zip(affine,bits))
                require(reconstructed==values[y],"trace/norm product decomposition")
            costs=[]
            for a in (2,3):
                actual=weighted_cost(canonical,a)
                require(actual==2*a+h-2==2*a+b-h-2,"product-count sharpness")
                costs.append({"a":a,"inverse_cost":actual,"flag_cost":2*a,
                              "joint_cost":max(actual,2*a),"product_bound":2*a+b-h-2})
            cases.append({"h":h,"b":b,"seed_modulus":f.modulus,"trace_weight":c,
                          "successful_seed_values":successes,"missed_nonzero_seed_values":f.order-successes,
                          "polar_rank":rank(matrix),"binary_products":h,"output_span_dimension":1,
                          "factor_masks":dual_masks,"affine_coefficients":affine,"costs":costs})
    return {"scope":"known quadratic trace/norm family, all nonzero subfield weights for h=1..4",
            "cases_checked":len(cases),"cases":cases}


def direct_lifts(padding):
    results=[]
    for row in padding["cases"]:
        b=row["b"]
        if b not in (5,6):
            continue
        small,big=field(b),field(2*b)
        embedded=embedding(b,2*b)
        labels={v:y for y,v in enumerate(embedded)}
        fiber=big.order//small.order
        norms=[labels[big.power(x,fiber)] for x in range(big.q)]
        inverses=[0]+[big.inverse(x) for x in range(1,big.q)]
        flag=[(1^((14&y).bit_count()&1))*(1^((22&y).bit_count()&1)) for y in range(small.q)]
        for variant in row["variants"]:
            canonical=dict(variant["canonical_coefficients"])
            seed=[small.evaluate(canonical,y) for y in range(small.q)]
            U=[big.mul(embedded[seed[y]],inverses[x]) for x,y in enumerate(norms)]
            P=[flag[y] for y in norms]
            actual_degree=degree(U)
            misses=sum(U[x]!=inverses[x] or P[x] for x in range(1,big.q))
            require(actual_degree==variant["inverse_cost_a2"] and degree(P)==4,"direct norm degree")
            require(misses==fiber*variant["nonzero_missed_seed_values"],"direct norm errors")
            results.append({"b":b,"a":2,"variant":variant["label"],"ambient_modulus":big.modulus,
                            "inputs_evaluated":big.q,"inverse_degree":actual_degree,"flag_degree":degree(P),
                            "joint_nonzero_misses":misses})
    return results


def main():
    projection=projection_exhaustion()
    sharpness=linearized_sharpness()
    padding=padded_shape()
    attacks=product_count_attacks()
    gaps=gap_minimum()
    bent=quadratic_bent_family()
    lifts=direct_lifts(padding)
    fixtures=[]
    for bits in sorted({2,3,4,5,6,7,8,9,10,12,15}):
        f=field(bits)
        checks=[(x,y) for x in range(f.q) for y in range(f.q)] if bits<=4 else [
            ((17*j+1)%f.q,(31*j+7)%f.q) for j in range(128)]
        require(all(f.mul(x,y)==f.raw_mul(x,y) for x,y in checks),"field table/raw multiplication")
        fixtures.append({"bits":bits,"modulus":f.modulus,"generator":f.generator,
                         "multiplication_controls":len(checks)})
    print(json.dumps({"scope":"finite exact controls and fixed-layout weight optima; no asymptotic inference or Lean claim",
                      "field_fixtures":fixtures,"projection_exhaustion":projection,
                      "linearized_projection_sharpness":sharpness,"coordinate_padding":padding,
                      "dependent_product_attacks":attacks,"prefix_gap_minimum":gaps,
                      "known_quadratic_bent_family":bent,
                      "direct_norm_lifts":lifts},indent=2,sort_keys=True))


if __name__=="__main__":
    main()
