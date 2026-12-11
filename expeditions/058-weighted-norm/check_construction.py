"""Bounded hostile controls for weighted quadratic trace-product seeds."""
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
    return f.exp[f.log[x]*exponent % f.order] if x else int(exponent == 0)


def trace(f, x, b):
    out = 0
    for _ in range(b):
        out ^= x
        x = f.mul(x, x)
    require(out in (0, 1), "subfield trace is not binary")
    return out


def coordinates(f, b):
    require(f.k % b == 0, "not a subfield dimension")
    M = f.order//((1 << b)-1)
    zeta = f.exp[M]
    basis = [power(f, zeta, j) for j in range(b)]
    ys = [reduce(xor, (basis[j] for j in range(b) if mask >> j & 1), 0)
          for mask in range(1 << b)]
    require(len(set(ys)) == 1 << b, "subfield basis is dependent")
    require(all(power(f, y, 1 << b) == y for y in ys), "basis leaves subfield")
    return M, basis, ys


def spectral(f, values, ys):
    require(values[0] == 0, "seed origin not pinned")
    order = len(ys)-1
    return {e:c for e in range(1, len(ys))
            if (c := reduce(xor, (f.mul(values[y], power(f, y, order-e))
                                  for y in ys[1:]), 0))}


def weighted_degree(coeff, a):
    return max((a*e.bit_count()+(e & -e).bit_length()-2 for e in coeff), default=-1)


def quad_coefficient(f, betas, weights, p, q):
    result = 0
    for i, alpha in enumerate(weights):
        u, v = betas[2*i:2*i+2]
        pair = f.mul(power(f, u, 1 << p), power(f, v, 1 << q))
        pair ^= f.mul(power(f, u, 1 << q), power(f, v, 1 << p))
        result ^= f.mul(alpha, pair)
    return result


def seed(f, b, ys, betas, weights, linear=0):
    values, flags = {}, {}
    for y in ys:
        ls = [trace(f, f.mul(beta, y), b) for beta in betas]
        residual = 0
        for i, alpha in enumerate(weights):
            # The first affine product has value one at zero, later ones zero.
            product = ((1 ^ ls[0]) & (1 ^ ls[1])) if i == 0 else ls[2*i] & ls[2*i+1]
            residual ^= alpha if product else 0
        residual ^= f.mul(linear, y)
        values[y] = 1 ^ residual
        flags[y] = (1 ^ ls[0]) & (1 ^ ls[1])
    require(weights[0] == 1 and values[0] == 0, "first weight does not normalize origin")
    return values, flags


def full_case(k, b, r, weights=None):
    f = Field(k)
    M, basis, ys = coordinates(f, b)
    require(2*r <= b, "too many independent trace factors")
    betas = basis[:2*r]
    if weights is None:
        weights = [1]+[f.exp[i+1] for i in range(1, r)]
    vals, flags = seed(f, b, ys, betas, weights)
    coeff = spectral(f, vals, ys)
    for p in range(b):
        for q in range(p+1, b):
            require(coeff.get((1 << p)+(1 << q), 0)
                    == quad_coefficient(f, betas, weights, p, q), "quadratic coefficient identity")
    high = [(p,q) for p in range(b-r-1,b) for q in range(p+1,b)
            if coeff.get((1 << p)+(1 << q), 0)]
    require(high, "all high Moore pairings vanished")
    inverse = [f.inv(x) for x in range(f.size)]
    U = [f.mul(vals[power(f,x,M)], inverse[x]) for x in range(f.size)]
    P = [flags[power(f,x,M)] for x in range(f.size)]
    degree, flag_degree = anf_degree(U), anf_degree(P)
    a = k//b
    bound = 2*a+b-r-2
    require(degree == weighted_degree(coeff,a) and degree >= bound, "norm degree mismatch")
    require(U[0] == 0 and P[0] == 1, "joint origin mismatch")
    require(flag_degree == 2*a, "first product flag degree")
    seed_misses = sum(vals[y] != 1 or flags[y] != 0 for y in ys[1:])
    actual_misses = sum(U[x] != inverse[x] or P[x] for x in range(1,f.size))
    require(actual_misses == M*seed_misses, "norm miss count mismatch")
    return {"k":k,"b":b,"r":r,"modulus":f.modulus,"generator":f.generator,
            "betas":betas,"weights":weights,"nonzero_high_pairings":high,
            "lower_bound":bound,"inverse_degree":degree,"flag_degree":flag_degree,
            "seed_joint_misses":seed_misses,"seed_nonzero_size":len(ys)-1,
            "full_joint_misses":actual_misses,"full_nonzero_size":f.order}


def b5_all_weight_controls():
    f = Field(10)
    _, basis, ys = coordinates(f,5)
    high = [(2,3),(2,4),(3,4)]
    arrangements = {"rank_four":basis[:4],
                    "rank_three":[basis[0],basis[1],basis[0],basis[2]],
                    "repeated_pair":[basis[0],basis[1],basis[0],basis[1]]}
    records = {}
    for name, betas in arrangements.items():
        zeros = []
        for c in range(1,f.size):
            if not any(quad_coefficient(f,betas,[1,c],p,q) for p,q in high):
                zeros.append(c)
                require(not any(quad_coefficient(f,betas,[1,c],p,q)
                                for p in range(5) for q in range(p+1,5)), "overlap escaped quadratic cancellation")
        require(zeros == ([1] if name == "repeated_pair" else []), "unexpected high-coefficient zeros")
        records[name] = {"betas":betas,"weights_checked":f.order,"all_three_zero_at_weights":zeros}
    # Cancel only the top coefficient e=24; the other two cannot both disappear.
    b4 = arrangements["rank_four"]
    top1 = quad_coefficient(f,b4[:2],[1],3,4)
    top2 = quad_coefficient(f,b4[2:],[1],3,4)
    c = f.mul(top1,f.inv(top2))
    require(c not in (0,1), "tight witness degenerates to an erasure")
    sharp = full_case(10,5,2,[1,c])
    require(sharp["inverse_degree"] == 5 and sharp["seed_joint_misses"] == 13,
            "degree-five nonlinear-support witness failed")
    require(sharp["flag_degree"] == 4, "witness flag cap")
    return {"three_forbidden_exponents":[12,20,24],"all_weight_controls":records,
            "sharp_degree_five_case":sharp}


def scope_mutants():
    f = Field(10)
    M, _, ys = coordinates(f,5)
    results = []
    for e, label in [(1,"dependent products canceled plus affine term"),
                     (3,"arbitrary vectorial quadratic outside trace-product ansatz")]:
        vals = {y:power(f,y,e) for y in ys}
        coeff = spectral(f,vals,ys)
        require(coeff == {e:1}, "monomial coefficient recovery")
        U = [power(f,x,M*e-1) for x in range(f.size)]
        degree = anf_degree(U)
        require(degree == weighted_degree(coeff,2) and degree < 5, "scope mutant did not discriminate")
        require(sum(vals[y] == 1 for y in ys[1:]) == 1, "scope mutant is not low-success")
        results.append({"control":label,"seed_exponent":e,"inverse_degree":degree,
                        "nonzero_seed_successes":1,"seed_nonzero_size":31})
    # Every rank-one map has a nonzero Y^16 coefficient, for all 31 functionals.
    for beta in ys[1:]:
        vals = {y:trace(f,f.mul(beta,y),5) for y in ys}
        coeff = spectral(f,vals,ys)
        require(coeff.get(16) == power(f,beta,16) != 0, "rank-one obstruction failed")
    return {"invalid_scope_extensions":results,"rank_one_functionals_checked":31}


if __name__ == "__main__":
    out = {"evidence":"bounded exact checks, not an unrestricted quadratic optimum",
           "named_full_norm_cases":[full_case(8,4,1),full_case(8,4,2),full_case(12,6,3)],
           "b5_two_product_attempt":b5_all_weight_controls(),
           "hostile_controls":scope_mutants()}
    print(json.dumps(out,indent=2,sort_keys=True))
