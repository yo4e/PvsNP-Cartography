"""Test norm pullbacks on every small failure subspace and fixed larger cases."""
from collections import Counter
from functools import reduce
from operator import xor
from pathlib import Path
import json
import sys

sys.dont_write_bytecode = True
EXP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXP / "056-reciprocal-density"))
from check_frontier import Field, anf_degree, require


def power(f, x, exponent):
    return f.exp[(f.log[x]*exponent) % f.order] if x else int(exponent == 0)


def subspaces(bits):
    all_spaces = current = {frozenset([0])}
    while current:
        following = {v.union(x ^ a for x in v) for v in current
                     for a in range(1 << bits) if a not in v}
        all_spaces = all_spaces.union(following)
        current = following
    return sorted(all_spaces, key=lambda v: (len(v), sorted(v)))


def trace(f, x, bits):
    result = 0
    for _ in range(bits):
        result ^= x
        x = f.mul(x, x)
    require(result in (0, 1), "subfield trace left binary field")
    return result


def case(k, b, all_orientations):
    f = Field(k)
    require(k % b == 0, "missing subfield")
    a = k//b
    M = f.order//((1 << b)-1)
    zeta = f.exp[M]
    basis = [power(f, zeta, j) for j in range(b)]
    elements = [reduce(xor, (basis[j] for j in range(b) if i >> j & 1), 0)
                for i in range(1 << b)]
    require(len(set(elements)) == 1 << b and all(power(f, y, 1 << b) == y for y in elements),
            "incorrect subfield coordinates")
    norms = [power(f, x, M) for x in range(f.size)]
    counts = Counter(norms[1:])
    require(set(counts) == set(elements[1:]) and set(counts.values()) == {M}, "norm not uniform")
    inverse = [f.inv(x) for x in range(f.size)]
    spaces = subspaces(b) if all_orientations else [frozenset(range(1 << (b-s))) for s in range(1,b)]
    by_codimension = Counter()
    disagreements_single_lift = 0
    missing_zero_patch = 0
    full_field_trace_zero = a % 2 == 0 and all(f.tr(y) == 0 for y in elements)
    for Wcoords in spaces:
        if len(Wcoords) in (1, 1 << b):
            continue
        s = b-(len(Wcoords)-1).bit_length()
        W = {elements[i] for i in Wcoords}
        mask = {y:int(y not in W) for y in elements}
        U = [inverse[x] if mask[norms[x]] else 0 for x in range(f.size)]
        P = [1 ^ mask[norms[x]] for x in range(f.size)]
        expected_u = (a-1)*s+b-1
        actual_u, actual_p = anf_degree(U), anf_degree(P)
        if a == 1:
            disagreements_single_lift += actual_u != expected_u
        else:
            require(actual_u == expected_u and actual_p == a*s, "exact norm degree")
        require(P == [1 ^ f.mul(x,y) for x,y in enumerate(U)], "inconsistent zero flag")
        misses = sum(U[x] != inverse[x] for x in range(1,f.size))
        require(misses == M*((1 << (b-s))-1), "wrong whole-symbol miss count")
        # Independent multiplicative Fourier coefficients of the smaller Boolean mask.
        coeff = {}
        for e in range(1,(1 << b)):
            value = reduce(xor, (power(f,y,((1 << b)-1-e) % ((1 << b)-1))
                                 for y in elements[1:] if mask[y]), 0)
            if value:
                coeff[e] = value
        require(all(e.bit_count() <= s for e in coeff), "seed spectral degree")
        top = ((1 << s)-1) << (b-s)
        require(top in coeff, "consecutive high exponent missing")
        if a > 1:
            require(max((M*e-1).bit_count() for e in coeff) == actual_u, "lifted spectrum degree")
        # First-success evaluation needs only a basis for W's annihilator.
        annihilators = [beta for beta in elements[1:] if all(trace(f,f.mul(beta,y),b) == 0 for y in W)]
        chosen, span = [], {0}
        for beta in annihilators:
            if beta not in span:
                chosen.append(beta)
                span |= {v ^ beta for v in list(span)}
        require(len(chosen) == s, "wrong dual-space rank")
        # This explicitly subtracts one from norm exponents, rather than evaluating an inverse gate.
        sample = range(f.size) if k <= 8 else (0, 1, 3, 17, f.size-1)
        for x in sample:
            result, pending = 0, 1
            for beta in chosen:
                g = trace(f,f.mul(beta,norms[x]),b)
                u = reduce(xor, (f.mul(power(f,beta,1 << j), power(f,x,M*(1 << j)-1))
                                  for j in range(b)),0)
                result ^= f.mul(pending,u)
                pending &= 1 ^ g
            if a == 1 and x == 0:
                missing_zero_patch += (result,pending) != (U[x],P[x])
            else:
                require((result,pending) == (U[x],P[x]), "compact first-success representation")
        by_codimension[s] += 1
    require(a != 1 or disagreements_single_lift, "identity-extension mutant did not discriminate")
    return {"k":k,"b":b,"extension_degree":a,"all_subspace_orientations":all_orientations,
            "tested_spaces_by_codimension":dict(sorted(by_codimension.items())),
            "absolute_trace_vanishes_on_subfield_when_extension_even":full_field_trace_zero,
            "identity_extension_counterexamples":disagreements_single_lift,
            "unpatched_zero_value_failures":missing_zero_patch}


def endpoint_control():
    f = Field(4)
    M = f.order//3
    U = [f.inv(x) for x in range(f.size)]
    P = [int(x == 0) for x in range(f.size)]
    require(anf_degree(U) == 3 and anf_degree(P) == 4, "s=b endpoint")
    return {"k":4,"b":2,"s":2,"misses":0,"U_degree":3,"P_degree":4}


def asymptotic_ledger():
    cases = []
    for u in (2,3,4,8,16,32):
        k,b,s = u**4,u**3,u**2
        D = (u-1)*s+b-1
        require(D == 2*u**3-u**2-1 and b*b == k*s, "balanced family formula")
        cases.append({"u":u,"k":k,"subfield_bits":b,"precision_s":s,
                      "exact_joint_degree":D,"log2_one_plus_coset_count":b-s})
    return cases


if __name__ == "__main__":
    print(json.dumps({"field_cases":[case(k,b,all_spaces) for k,b,all_spaces in
                                       ((4,2,True),(6,2,True),(6,3,True),(8,4,True),(12,4,False),(4,4,True))],
                      "zero_error_boundary":endpoint_control(),
                      "infinite_family_parameters":asymptotic_ledger()},indent=2,sort_keys=True))
