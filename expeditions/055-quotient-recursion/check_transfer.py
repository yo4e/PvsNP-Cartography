"""Test the bounded carry matrix, including the compact large-segment formula."""
from collections import Counter
import itertools
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "050-uniform-recursive-degree"))
sys.path.insert(0, str(ROOT / "054-raw-lift"))
from check_recursive_degree import add, euclidean_chunks, evaluate, multiply, trim
from check_inverse import combine, mask_tables
from recursive_geometry import BinaryField, linearized_value, require, subspace_polynomial, xor

WIDTH = 4


def scaled(poly, scalar, field):
    return trim([field.mul(c, scalar) for c in poly])


def monomial(degree):
    return [0] * degree + [1]


def from_roots(roots, field):
    poly = [1]
    for a in roots:
        poly = multiply(poly, [a, 1], field)
    return poly


def small_remainder(poly, divisor, field):
    """Used only with divisors of degree at most WIDTH."""
    rem = trim(poly)
    while len(rem) >= len(divisor) and rem != [0]:
        offset = len(rem) - len(divisor)
        rem = add(rem, [0] * offset + scaled(divisor, rem[-1], field))
    return rem


def hs(poly, root, order, field):
    """Coefficient of h^order in poly(root+h), using binomial parity."""
    return xor(field.mul(poly[i], field.power(root, i-order))
               for i in range(order, len(poly)) if i & order == order)


def interpolate(points, field):
    poly = [0]
    for x, value in points.items():
        basis = from_roots((y for y in points if y != x), field)
        factor = field.mul(value, field.inv(evaluate(basis, x, field)))
        poly = add(poly, scaled(basis, factor, field))
    return poly


class WideEntry:
    """Compact coefficients of the rectangle for T^incoming times full intervals."""

    def __init__(self, field, qlin, centers, incoming):
        require((1 << (len(qlin)-1)) > WIDTH, "use the small segment rule")
        require(0 < len(centers) <= WIDTH and 0 <= incoming <= WIDTH, "carry range")
        self.f = field
        self.qlin = qlin
        self.H = from_roots(centers, field)
        self.C = from_roots((self.q(a) for a in centers), field)
        self.Tpow = monomial(incoming)
        modulo = lambda poly: small_remainder(poly, self.H, field)
        qmod = [0]
        power = modulo([0, 1])
        for coefficient in qlin:
            qmod = add(qmod, scaled(power, coefficient, field))
            power = modulo(multiply(power, power, field))
        # Divided difference of C(Y) and C(q), computed by synthetic division.
        self.J = [[0] for _ in self.C]
        running = [0]
        for j in range(len(centers)-1, -1, -1):
            running = add(modulo(multiply(running, qmod, field)), [self.C[j+1]])
            self.J[j] = modulo(multiply(self.Tpow, running, field))
        poles = Counter(centers)
        self.patch = []
        for j in range(len(self.C)):
            values = {}
            for a, mu in poles.items():
                dn = hs(self.H, a, mu, field)
                require(dn != 0, "wrong pole multiplicity")
                values[a] = field.mul(self.numerator_jet(j, a, mu), field.inv(dn))
            self.patch.append(interpolate(values, field))

    def q(self, x):
        return linearized_value(self.qlin, x, self.f)

    def numerator_jet(self, j, x, mu):
        f = self.f
        value = f.mul(self.C[j], hs(self.Tpow, x, mu, f))
        if j:
            value ^= hs(self.J[j-1], x, mu, f)
        value ^= f.mul(self.q(x), hs(self.J[j], x, mu, f))
        for i, coefficient in enumerate(self.qlin):
            order = 1 << i
            if order <= mu:
                value ^= f.mul(coefficient, hs(self.J[j], x, mu-order, f))
        return value

    def value(self, j, x, inverse, zero):
        f = self.f
        return (f.mul(self.numerator_jet(j, x, 0), inverse)
                ^ f.mul(evaluate(self.patch[j], x, f), zero))


def dense_q(qlin):
    out = [0] * ((1 << (len(qlin)-1)) + 1)
    for bit, coefficient in enumerate(qlin):
        out[1 << bit] = coefficient
    return out


def dense_inputs(field, qlin, centers, incoming):
    q = dense_q(qlin)
    poly = monomial(incoming)
    for a in centers:
        # (q(T)+q(a))/(T+a) by the polynomial difference-of-powers identity.
        ratio = [0] * (len(q)-1)
        for bit, c in enumerate(qlin):
            n = 1 << bit
            for i in range(n):
                ratio[i] ^= field.mul(c, field.power(a, n-i-1))
        poly = multiply(poly, ratio, field)
    chunks = euclidean_chunks(poly, q, field)
    require(len(chunks) <= WIDTH+1, "bounded width exceeded")
    return chunks


def segment_checks():
    f = BinaryField(5)
    points = range(f.bound)
    masks, quotients, _ = mask_tables(f, 2)
    counters = Counter()
    for width in (1, 2, 3, 4):
        qlin = subspace_polynomial(tuple(1 << j for j in range(width)), f)
        for centers in [(), (0,), (1, 1), (1, 3, 17), (2, 2, 2),
                        (3, 3, 3, 3), (0, 0, 4, 4), (1, 5, 13, 28)]:
            for incoming in range(WIDTH+1):
                chunks = dense_inputs(f, qlin, centers, incoming)
                counters["degree_and_width_checks"] += 1
                if (1 << width) <= WIDTH:
                    for chunk in chunks:
                        require(len(chunk) <= (1 << width), "small segment coefficient")
                    if not centers and len(chunks) > 1:
                        counters["empty_segments_with_propagated_carry"] += 1
                    continue
                if not centers:
                    require(chunks == [monomial(incoming)], "empty wide segment")
                    continue
                entry = WideEntry(f, qlin, centers, incoming)
                for x in points:
                    den = evaluate(entry.H, x, f)
                    inv = f.inv(den) if den else 0
                    for j in range(len(centers)+1):
                        exact = evaluate(chunks[j], x, f) if j < len(chunks) else 0
                        require(entry.value(j, x, inv, int(den == 0)) == exact, "wrong exact entry")
                        counters["exact_coefficient_evaluations"] += 1
                        if not den:
                            counters["pole_evaluations"] += 1
                        for draw in ((0,), (1, 2), (4, 6), (15, 15)):
                            u, p = combine(masks, quotients, draw, den)
                            pred = entry.value(j, x, u, p)
                            require(pred == exact or (den and p), "unaccounted symbolic mask error")
                            counters["mask_evaluations"] += 1
                            counters["observed_faults"] += pred != exact
    require(counters["observed_faults"] and counters["empty_segments_with_propagated_carry"],
            "controls missed failures")
    return dict(counters)


def floor_checks():
    # Two width-three segments. Force a split at the middle and evaluate the
    # digit segments at independent inputs, so off-graph mistakes are visible.
    f = BinaryField(6)
    basis = tuple(1 << j for j in range(6))
    lower = subspace_polynomial(basis[:3], f)
    upper_basis = [linearized_value(lower, v, f) for v in basis[3:]]
    upper = subspace_polynomial(upper_basis, f)
    full = subspace_polynomial(basis, f)
    cases = [((0, 3), (5, 7, 21)), ((2, 2, 10), (4, 4, 4, 4)), ((1,), ()),
             ((), (0, 0, 0, 0)), ((1, 2, 3, 18), (5, 7))]
    calls = 0
    graph_changes = 0
    for low_centers, high_centers in cases:
        def polynomial(qlin, centers):
            chunks = dense_inputs(f, qlin, centers, 0)
            total = [0]
            for chunk in reversed(chunks):
                total = add(multiply(total, dense_q(qlin), f), chunk)
            return total
        low = polynomial(lower, low_centers)
        high = polynomial(upper, high_centers)
        top = [0]
        for coef in reversed(high):
            top = add(multiply(top, dense_q(lower), f), [coef])
        formal = multiply(low, top, f)
        # True top quotient, then recursively split its two lower digits.
        top_chunks = euclidean_chunks(formal, dense_q(full), f)
        expected = [euclidean_chunks(row, dense_q(lower), f) for row in top_chunks[1:]]
        low_chunks = dense_inputs(f, lower, low_centers, 0)
        upper_rows = [dense_inputs(f, upper, high_centers, e) for e in range(len(low_chunks))]
        for x, y, z in itertools.product((0, 1, 3, 9), (0, 4, 16), (0, 1, 33)):
            next_state = [0] * (WIDTH+1)
            for e, low_chunk in enumerate(low_chunks):
                for j, high_chunk in enumerate(upper_rows[e]):
                    next_state[j] ^= f.mul(evaluate(low_chunk, x, f), evaluate(high_chunk, y, f))
            wanted = [evaluate([evaluate(row, x, f) for row in digit], y, f) for digit in expected]
            result = evaluate(next_state[1:], z, f)
            require(result == evaluate(wanted, z, f), "floor or disjoint digit contraction")
            graph_changes += result != evaluate(next_state, z, f)
            calls += 1
    require(graph_changes, "floor mutant not detected")
    return {"off_and_on_graph_comparisons": calls, "unshifted_top_mutant_detected": graph_changes}


if __name__ == "__main__":
    print(json.dumps({"segments": segment_checks(), "top_floor": floor_checks()}, indent=2, sort_keys=True))
