"""Dense reference B for padded derivative chains versus separate digit substitution on every path."""
import itertools
import json
import sys
from collections import Counter
from functools import cache
from pathlib import Path

sys.dont_write_bytecode = True
EXP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXP / "049-accepting-seed-degree"))
sys.path.insert(0, str(EXP / "050-uniform-recursive-degree"))
from check_linearized_degree import add, divide, evaluate, multiply, trim, vanisher
from check_recursive_degree import all_tapes, euclidean_chunks
from recursive_geometry import Geometry, linearized_value, prime_divisors, require, subspace_polynomial


class Arithmetic:
    """Index tables for repeated independent polynomial evaluations in the actual 050 tower."""
    def __init__(self, field):
        self.bits = field.bits
        order = (1 << field.bits) - 1
        factors = prime_divisors(order)
        # Small field elements lie in a proper subfield of the chosen tower.
        start = 1 << field.base.bits
        generator = next(x for x in range(start, order+1)
                         if all(field.power(x, order // r) != 1 for r in factors))
        self.log = [0] * (order+1)
        exp = []
        x = 1
        for j in range(order):
            self.log[x] = j
            exp.append(x)
            x = field.mul(x, generator)
        require(x == 1 and len(set(exp)) == order, "incomplete multiplicative cycle")
        self.exp = exp + exp

    def mul(self, x, y):
        return self.exp[self.log[x] + self.log[y]] if x and y else 0

    def square(self, x):
        return self.mul(x, x)

    def power(self, x, exponent):
        if not exponent:
            return 1
        return self.exp[self.log[x]*exponent % (len(self.exp)//2)] if x else 0

    def inv(self, x):
        require(x != 0, "inverse of zero")
        return self.exp[len(self.exp)//2-self.log[x]]


def shift(p, a, f):
    out = [0]
    for c in reversed(p):
        out = add(multiply(out, [a, 1], f), [c])
    return out


def exact_quotient(p, divisor, f):
    result, remainder = divide(p, divisor, f)
    require(remainder == [0], "nonzero polynomial remainder")
    return result


def chain_quotient(m, f):
    b = (4*m).bit_length()
    J = 1 << b
    size = J << m
    H = vanisher(range(2*size), f)
    # Independent Lagrange construction from the honest source table.
    source = range(size)
    Z = vanisher(source, f)
    A = [0]
    for x in source:
        i = x >> m
        if i <= m and (x % (1 << m)) >> (m-i) == (1 << i)-1:
            A = add(A, exact_quotient(Z, [x, 1], f))
    A = multiply(A, [f.inv(Z[1])], f)
    for x in source:
        i = x >> m
        w = int(i <= m and (x % (1 << m)) >> (m-i) == (1 << i)-1)
        require(evaluate(A, x, f) == w, "source witness")

    # Factors are (physical-alpha shift, type target, forbidden Boolean bit).
    clauses = [[(0, 0, 0)]*3]
    for i in range(1, m+1):
        for triple in itertools.product((0, 1), repeat=3):
            if sum(triple) % 2:
                clauses.append(list(zip((0, 1 << (m-i), 0), (i, i, i-1), triple)))
    while len(clauses) < J:
        clauses.append([(0, 0, 0), (0, 0, 1), (0, 0, 0)])
    require(len(clauses) == J, "all clause types required")

    @cache
    def translated(offset):
        return shift(A, offset, f)

    numerator = [0]
    for beta, literals in enumerate(clauses):
        selector = exact_quotient(H, vanisher(range(beta << m, (beta+1) << m), f), f)
        term = selector
        for alpha_shift, target, forbidden_bit in literals:
            position = ((beta ^ target) << m) ^ alpha_shift
            term = multiply(term, add(translated(position), [1 ^ forbidden_bit]), f)
        numerator = add(numerator, term)
    a = translated(size)
    range_selector = exact_quotient(H, vanisher(range(size, 2*size), f), f)
    numerator = add(numerator, multiply(range_selector, add(multiply(a, a, f), a), f))
    B = exact_quotient(numerator, H, f)
    require(B != [0], "degenerate test quotient")
    return B, {"alpha_bits": m, "type_bits": b, "active_clause_types": 4*m+1,
               "padding_clause_types": J-4*m-1, "A_degree": len(A)-1, "B_degree": len(B)-1}


def run(m, k):
    geom = Geometry(k, 1)
    f = Arithmetic(geom.field)
    B, description = chain_quotient(m, f)
    root = shift(B, geom.theta, f)
    span = k-geom.a
    basis = tuple(1 << i for i in range(k))
    require(len(root) <= 1 << span, "B misses root ordinary cutoff")

    @cache
    def local_vanisher(start, end):
        master = subspace_polynomial(basis[:start], f)
        image = [linearized_value(master, b, f) for b in basis[start:end]]
        return subspace_polynomial(image, f)

    @cache
    def digit(start, end, x):
        return linearized_value(local_vanisher(start, end), x, f)

    # Coefficients of the unique expansion in products of DISTINCT flag digits.
    # Independently split at the largest present position by ordinary long division.
    def coefficients(p, width):
        if width == 0:
            require(len(p) == 1, "constant expected")
            return p
        half = 1 << (width-1)
        S = vanisher(range(half), f)
        hi, lo = divide(p, S, f)
        return coefficients(lo, width-1) + coefficients(hi, width-1)

    coeff = coefficients(root, span)

    @cache
    def digit_word(inputs):
        # Multiaffine Horner; consecutive entries differ in the low active digit.
        vals = coeff
        for value in inputs:
            vals = [vals[i] ^ f.mul(value, vals[i+1]) for i in range(0, len(vals), 2)]
        return vals[0]

    @cache
    def actual_node(shape, params):
        # Sole numerical reference: successive univariate Euclidean q-divisions.
        if not shape:
            return tuple(root)
        parent = shape[:-1]
        chunks = actual_chunks(parent, params[:-1])
        arg = params[-1]
        if shape[-1] == "C":
            return tuple(trim([evaluate(ch, arg, f) for ch in chunks]))
        result = [0]
        for ch in reversed(chunks):
            result = add(multiply(result, [arg], f), ch)
        return tuple(result)

    @cache
    def actual_chunks(shape, params):
        return euclidean_chunks(actual_node(shape, params), geom.plans[shape].qpolynomial(), f)

    @cache
    def reference_value(shape, params, x):
        return evaluate(actual_node(shape, params), x, f)

    counts = Counter()
    aliases = Counter()
    fills = Counter()
    for shape, tape in all_tapes(geom):
        for seed in range(1 << k):
            start, end = 0, span
            state = geom.root(seed)
            frozen = []
            for edge, chunk in zip(shape, tape):
                plan = geom.plans[state.shape]
                require(len(state.basis)-geom.a == end-start, "wrong active cutoff")
                mid = start+plan.low
                # Test the full active public basis even for mixed paths/variable final directions.
                for j in range(start, end):
                    require(state.basis[j-start] == digit(0, start, basis[j]), "flag transport")
                state, param = geom.descend(state, edge, chunk)
                if edge == "R":
                    frozen.append((mid, end, param))
                    end = mid
                else:
                    frozen.append((start, mid, param))
                    start = mid
            plan = geom.plans[shape]
            offsets = range(1 << plan.d) if plan.is_leaf else (0,)
            for offset in offsets:
                x = geom.point(state, offset)
                slots = [None]*span
                for l, u, arg in [*frozen, (start, end, x)]:
                    for j in range(l, u):
                        require(slots[j] is None, "overlapping digit indices")
                        slots[j] = digit(l, j, arg)
                        if l+1 <= j:
                            require(slots[j] == digit(l+1, j, digit(l, l+1, arg)),
                                    "additional cut changed digit")
                require(None not in slots, "dropped digit index")
                value = digit_word(tuple(slots))
                require(value == reference_value(shape, state.parameters, x), "path mismatch")
                if not shape:
                    require(value == evaluate(B, seed, f) < (1 << k), "physical base root")
                counts[shape or "root"] += 1
                fills[("leaf" if plan.is_leaf else "internal")] += 1
            # Check the numeric parent-copy and row/column rectangle aliases with the
            # actual digit-derived values already compared at every enumerated state.
            if not plan.is_leaf:
                px = geom.point(state)
                r, _ = geom.descend(state, "R", 0)
                require(reference_value(shape, state.parameters, px) ==
                        reference_value(r.shape, r.parameters, geom.point(r)), "parent-copy alias")
                aliases["parent-copy"] += 1
                c, _ = geom.descend(state, "C", 0)
                r, _ = geom.descend(state, "R", 1)
                require(reference_value(c.shape, c.parameters, geom.point(c)) ==
                        reference_value(r.shape, r.parameters, geom.point(r)), "rectangle alias")
                aliases["rectangle"] += 1
    return {**description, "field_bits": k, "tower_bits": f.bits, "RS_rate_exponent": geom.a,
            "arithmetic_only_field_margin": k-m-description["type_bits"], "all_shapes_tags_offsets_seeds": True,
            "evaluations_by_shape": dict(sorted(counts.items())), "site_visits": sum(counts.values()),
            "compared_unique_digit_vectors": digit_word.cache_info().currsize,
            "aliases": dict(aliases), "by_site_type": dict(fills)}


if __name__ == "__main__":
    print(json.dumps([run(1, 7), run(2, 9)], indent=2, sort_keys=True))
