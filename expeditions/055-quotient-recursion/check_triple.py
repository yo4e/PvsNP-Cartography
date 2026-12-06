"""Exact three-factor carry and heterogeneous Newton remainder controls."""
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(EXP / "049-accepting-seed-degree"), str(EXP / "050-uniform-recursive-degree")]
from check_linearized_degree import Field, add, divide, evaluate, multiply, require, trim, vanisher
from check_recursive_degree import euclidean_chunks


def product(polynomials, f):
    answer = [1]
    for p in polynomials:
        answer = multiply(answer, p, f)
    return answer


def jet(p, order):
    if order >= len(p):
        return [0]
    return trim([p[e] if e & order == order else 0 for e in range(order, len(p))])


def exact_divide(p, divisor, f):
    result, remainder = divide(p, divisor, f)
    require(remainder == [0], "inexact claimed division")
    return result


def scalar_newton(p, records, f):
    result, prefix, active = [0], [1], p
    for _, center, _, divisor, _ in records:
        value = evaluate(active, center, f)
        result = add(result, multiply(prefix, [value], f))
        active = exact_divide(add(active, [value]), divisor, f)
        prefix = multiply(prefix, divisor, f)
    return result


def jet_newton(p, records, f):
    result, prefix = [0], [1]
    used = []
    for _, center, _, divisor, _ in records:
        vanishing = sum(evaluate(previous, center, f) == 0 for previous in used)
        c = evaluate(jet(prefix, vanishing), center, f)
        require(c != 0, "zero first nonvanishing jet")
        restriction = multiply(jet(add(p, result), vanishing), [f.inverses[c]], f)
        coefficient = divide(restriction, divisor, f)[1]
        result = add(result, multiply(prefix, coefficient, f))
        prefix = multiply(prefix, divisor, f)
        used.append(divisor)
    return result


def run(k, width, modulus):
    f = Field(k, modulus)
    q = vanisher(range(1 << width), f)
    q_powers = [[1], q, multiply(q, q, f)]
    records = []
    # Largest dimensions first, as required by the Newton invariant.
    for dim in reversed(range(width)):
        n = 1 << dim
        for center in range(0, f.n, n):
            y = evaluate(q, center, f)
            divisor = vanisher(range(center, center + n), f)
            block = exact_divide(add(q, [y]), divisor, f)
            records.append((dim, center, y, divisor, block))

    ntriples = ncoeff = pole_visits = tested_general = 0
    orders = Counter()
    profiles = Counter()
    offgraph = 0
    for triple in itertools.combinations_with_replacement(records, 3):
        den = product([r[3] for r in triple], f)
        P = product([[r[2], 1] for r in triple], f)
        prefix_remainders = []
        for i in range(3):
            h = [0]
            for j in range(i + 1, 4):
                h = add(h, multiply(q_powers[j - i - 1], [P[j]], f))
            rem = scalar_newton(h, triple, f)
            require(divide(h, den, f)[1] == rem, "Newton residue")
            prefix_remainders.append(rem)
        numerators = []
        coeff = []
        for j in range(4):
            active = [P[j]]
            if j < 3:
                active = add(active, multiply(q, prefix_remainders[j], f))
            if j:
                active = add(active, prefix_remainders[j-1])
            numerators.append(active)
            coeff.append(exact_divide(active, den, f))
        require(coeff.pop() == [0], "leading Y power did not cancel")
        target = euclidean_chunks(product([r[4] for r in triple], f), q, f)
        target += [[0]] * (3-len(target))
        require(coeff == target, "full off-graph coefficient mismatch")
        per_point_orders = []
        for x in range(f.n):
            t = sum(evaluate(r[3], x, f) == 0 for r in triple)
            per_point_orders.append(t)
            if t:
                c = evaluate(jet(den, t), x, f)
                from_jet = [f.mul(evaluate(jet(n, t), x, f), f.inverses[c]) for n in numerators[:3]]
                require(from_jet == [evaluate(row, x, f) for row in target], "pole value")
                pole_visits += 1
                orders[t] += 1
        # A weight-heterogeneous polynomial need not be constant on any flat.
        # Include this to detect an invalid application of the scalar recurrence.
        probe = [0] * (3*(1 << width)+3)
        for j in [1,2,3,6,len(probe)-1]:
            probe[j] ^= 1 + j % (f.n-1)
        require(jet_newton(probe, triple, f) == divide(probe, den, f)[1], "general jet Newton")
        tested_general += 1
        profiles[(len({r[1:3] + (r[0],) for r in triple}), max(per_point_orders))] += 1
        ntriples += 1
        ncoeff += len(coeff)
        # Polynomial identity establishes the comparison on every rectangle point.
        offgraph += f.n*(f.n-1)
    return {"field_bits": k, "split_bits": width, "flat_triples": ntriples,
            "exact_coefficient_checks": ncoeff, "poles_evaluated": pole_visits,
            "visits_by_pole_order": dict(sorted(orders.items())),
            "distinct_flats_and_max_pole": [[*key,n] for key,n in sorted(profiles.items())],
            "arbitrary_numerator_remainders": tested_general,
            "off_graph_points_covered_by_polynomial_identities": offgraph}


if __name__ == "__main__":
    print(json.dumps([run(3,2,0b1011), run(4,3,0b10011)], indent=2))
