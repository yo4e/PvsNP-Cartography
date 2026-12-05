#!/usr/bin/env python3
"""Finite field controls for the raw B row and the removable singularities."""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "049-accepting-seed-degree"))
from check_linearized_degree import Field, add, degree, divide, evaluate, multiply, require, trim, vanisher


def derivative(polynomial):
    return trim([polynomial[i] if i % 2 else 0 for i in range(1, len(polynomial))])


def translate(polynomial, shift, field):
    out = [0]
    for coefficient in reversed(polynomial):
        out = add(multiply(out, [shift, 1], field), [coefficient])
    return out


def flat_term(field, source, flat):
    """Normalized selector of a nonempty affine flat inside the source."""
    numerator = vanisher(source, field)
    denominator = vanisher(flat, field)
    quotient, remainder = divide(numerator, denominator, field)
    require(remainder == [0], "flat does not divide source vanisher")
    u1, t1 = numerator[1], denominator[1]
    u2 = numerator[2] if len(numerator) > 2 else 0
    t2 = denominator[2] if len(denominator) > 2 else 0
    scale = field.mul(t1, field.inverses[u1])
    exact = multiply(quotient, [scale], field)
    fallback = field.mul(scale, field.mul(field.mul(u2, t1) ^ field.mul(u1, t2),
                                          field.inverses[field.mul(t1, t1)]))
    for x in range(field.n):
        u = evaluate(numerator, x, field)
        t = evaluate(denominator, x, field)
        inv = field.inverses[t]
        value = field.mul(scale, field.mul(u, inv)) if t else 1
        off_derivative = field.mul(u1, inv) ^ field.mul(field.mul(u, t1), field.mul(inv, inv))
        slope = field.mul(scale, off_derivative) if t else fallback
        require(value == evaluate(exact, x, field), "selector evaluation")
        require(slope == evaluate(derivative(exact), x, field), "removable derivative")
    return exact, fallback


def public_fixture(field):
    """Two different three-literal constraints, plus the translated Boolean range check."""
    source = list(range(4))
    constraint = list(range(8))
    z = vanisher(constraint, field)
    slices = ([0, 1], [2, 3], [4, 5, 6, 7])
    selectors = [divide(z, vanisher(sl, field), field)[0] for sl in slices]
    # Each (shift, bit) denotes the factor A(X+shift)+bit.
    clauses = ([(0, 0), (1, 0), (2, 0)], [(0, 0), (1, 1), (2, 0)])
    return source, constraint, z, selectors, clauses


def exact_numerator(a, selectors, clauses, field):
    total = [0]
    for selector, literals in zip(selectors, clauses):
        term = selector
        for shift, bit in literals:
            term = multiply(term, add(translate(a, shift, field), [bit]), field)
        total = add(total, term)
    value = translate(a, 4, field)
    range_factor = add(multiply(value, value, field), value)
    return add(total, multiply(selectors[-1], range_factor, field))


def value_and_slope(x, values, slopes, selectors, clauses, field):
    q, dq = 0, 0
    for selector, literals in zip(selectors, clauses):
        term = evaluate(selector, x, field)
        dt = evaluate(derivative(selector), x, field)
        for shift, bit in literals:
            val = values[x ^ shift] ^ bit
            dt = field.mul(dt, val) ^ field.mul(term, slopes[x ^ shift])
            term = field.mul(term, val)
        q ^= term
        dq ^= dt
    a = values[x ^ 4]
    r = field.mul(a, a) ^ a
    sel = evaluate(selectors[-1], x, field)
    q ^= field.mul(sel, r)
    dq ^= field.mul(evaluate(derivative(selectors[-1]), x, field), r)
    dq ^= field.mul(sel, slopes[x ^ 4])
    return q, dq


def check():
    field = Field(6, 0x43)
    source, constraint, z, selectors, clauses = public_fixture(field)
    # Include points, translated lines, and the whole source.
    flats = [[p] for p in source] + [[a, b] for a in source for b in source if a < b] + [source]
    flat_results = [flat_term(field, source, flat) for flat in flats]
    terms = [p for p, _ in flat_results[:len(source)]]
    zvalues = [evaluate(z, x, field) for x in range(field.n)]
    inv = [field.inverses[v] for v in zvalues]
    in_h = [int(v == 0) for v in zvalues]
    require(degree(inv) <= 3 and degree(in_h) == 3, "rank-three public tables")
    verified, trials, omit_derivative, zero_fill = 0, 0, 0, 0
    trials_with_outer_failure = 0
    shifts = {0, 1, 2, 4}
    for mask in range(1 << len(source)):
        a = [0]
        for i, term in enumerate(terms):
            if (mask >> i) & 1:
                a = add(a, term)
        q = exact_numerator(a, selectors, clauses, field)
        b, rem = divide(q, z, field)
        if rem != [0]:
            continue
        verified += 1
        honest_a = [evaluate(a, x, field) for x in range(field.n)]
        honest_slope = [evaluate(derivative(a), x, field) for x in range(field.n)]
        honest_b = [evaluate(b, x, field) for x in range(field.n)]
        zero_fill += sum(honest_b[x] != 0 for x in constraint)
        zero_slopes = [0] * field.n
        for x in constraint:
            _, dq = value_and_slope(x, honest_a, zero_slopes, selectors, clauses, field)
            omit_derivative += field.mul(dq, field.inverses[z[1]]) != honest_b[x]
        # Independently compute a field word and a derivative word, including
        # single damaged address in either or both. No derivatives of damaged words are used.
        for position in [None, *range(field.n)]:
            for change in ([0] if position is None else [1, 2, 3]):
                values, slopes = honest_a.copy(), honest_slope.copy()
                if change & 1:
                    values[position] ^= 1
                if change & 2:
                    slopes[position] ^= 3
                translated = set() if position is None else {position ^ s for s in shifts}
                residual_failures = set()
                for x in range(field.n):
                    vq, vdq = value_and_slope(x, values, slopes, selectors, clauses, field)
                    estimate = field.mul(inv[x], vq) ^ field.mul(in_h[x], field.mul(vdq, field.inverses[z[1]]))
                    if x not in translated:
                        require(estimate == honest_b[x], "B mismatch outside translated defect")
                    if vq ^ field.mul(zvalues[x], estimate):
                        residual_failures.add(x)
                require(residual_failures <= translated.intersection(constraint), "outer defect leaked")
                trials_with_outer_failure += bool(residual_failures)
                trials += 1
    require(verified > 1 and trials_with_outer_failure > 0, "nondiscriminating fixture")
    require(min(omit_derivative, zero_fill) > 0, "incorrect singular-fiber controls survived")
    return {"field_size": field.n, "flat_value_derivative_checks": len(flats),
            "nonzero_derivative_fallback_flats": sum(bool(v) for _, v in flat_results),
            "satisfying_witnesses": verified, "outer_trials": trials,
            "trials_with_nonzero_outer_failure": trials_with_outer_failure,
            "wrong_B_cells_from_omitted_Aprime": omit_derivative, "wrong_B_cells_from_zero_fill": zero_fill}


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True))
