"""Compare flag factors on actual recursive addresses with a monic-basis conversion."""
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "050-uniform-recursive-degree"))
from check_recursive_degree import all_tapes, euclidean_chunks, evaluate, joint_child, joint_value, multiply, triangular_columns
from recursive_geometry import BinaryField, Geometry, dot, linearized_value, require, subspace_polynomial


def check_product_carries():
    field = BinaryField(3)
    subspace = (0, 1, 2, 3)
    q = [1]
    for point in subspace:
        q = multiply(q, [point, 1], field)
    c = q[1]
    values = range(field.bound)
    nodes = {}
    for p in values:
        # Dividing a translated vanisher by X+p uses its product over other roots.
        lp = [1]
        for offset in subspace[1:]:
            lp = multiply(lp, [p ^ offset, 1], field)
        reduced = list(lp)
        reduced[0] ^= c
        chunks = euclidean_chunks(reduced, [p, 1], field)
        require(chunks[0] == [0], "repeated-pole quotient has a remainder")
        hp = [0]
        for item in reversed(chunks[1:]):
            hp = multiply(hp, [p, 1], field)
            hp[0] ^= item[0]
        nodes[p] = (lp, hp, evaluate(q, p, field))
    counts = Counter()
    for p, (lp, hp, qp) in nodes.items():
        for r, (lr, _, qr) in nodes.items():
            chunks = euclidean_chunks(multiply(lp, lr, field), q, field)
            for x in values:
                lpx = evaluate(lp, x, field)
                lrx = evaluate(lr, x, field)
                hpx = evaluate(hp, x, field)
                terms = [evaluate(row, x, field) for row in chunks]
                for y in values:
                    if p == r:
                        formula = field.mul(y ^ qp, hpx) ^ field.mul(c, lpx)
                    else:
                        top = field.mul(y ^ qr, lpx) ^ field.mul(y ^ qp, lrx)
                        formula = field.mul(top, field.inv(p ^ r))
                    require(formula == evaluate(terms, y, field), "singleton product carry")
                    case = "repeated" if p == r else "same_fiber" if qp == qr else "other_fiber"
                    counts[case] += 1
    return dict(sorted(counts.items()))


def run():
    geometry = Geometry(6, 1)
    field = geometry.field
    plans = geometry.plans
    columns = {
        shape: triangular_columns(plan.qpolynomial(), 1 << (plan.d - geometry.a), field)
        for shape, plan in plans.items() if not plan.is_leaf
    }

    @lru_cache(maxsize=None)
    def vanisher(shape, width):
        return subspace_polynomial(plans[shape].prefix[:width], field)

    @lru_cache(maxsize=None)
    def block(shape, low, high, argument):
        numerator = vanisher(shape, high)
        denominator = vanisher(shape, low)
        den = linearized_value(denominator, argument, field)
        if den:
            return field.mul(linearized_value(numerator, argument, field), field.inv(den))
        return field.mul(numerator[0], field.inv(denominator[0]))

    counts = Counter()
    cases = [(0, 0, 0), (0, 5, 3), (1, 4, 7), (2, 5, 10), (3, 5, 21), (0, 2, 1)]
    for low, high, shift in cases:
        center = geometry.theta ^ shift
        root = [1]
        # Direct product over big-flat points outside the small flat.
        for index in range(1 << low, 1 << high):
            root = multiply(root, [center ^ dot(plans[""].prefix[:high], index), 1], field)
        polys = {"": {(i,): value for i, value in enumerate(root) if value}}
        for shape in sorted(plans, key=len):
            if shape:
                parent = shape[:-1]
                polys[shape] = joint_child(polys[parent], columns[parent], shape[-1], field)
        for shape, fresh in all_tapes(geometry):
            for seed in range(1 << geometry.k):
                state = geometry.root(seed)
                factor = 1
                l, v, p = low, high, center
                for mode, chunk in zip(shape, fresh):
                    parent = state.shape
                    plan = plans[parent]
                    e = plan.low
                    state, frozen = geometry.descend(state, mode, chunk)
                    child_low = (min(l, e), min(v, e))
                    child_high = (max(l-e, 0), max(v-e, 0))
                    if mode == "R":
                        hval = block(parent+"C", *child_high, frozen ^ plan.q(p))
                        l, v = child_low
                    else:
                        hval = block(parent+"R", *child_low, frozen ^ p)
                        l, v = child_high
                        p = plan.q(p)
                    factor = field.mul(factor, hval)
                offsets = range(1 << plans[shape].d) if plans[shape].is_leaf else (0,)
                for offset in offsets:
                    x = geometry.point(state, offset)
                    actual = field.mul(factor, block(shape, l, v, x ^ p))
                    expected = joint_value(polys[shape], x, state.parameters, field)
                    require(actual == expected, "interval and rectangular polynomial disagree")
                    counts[shape or "root"] += 1

    # q(X)=X^2+X. At (0,1) the naive lift of X*X gives zero.
    def rectangle_at_zero_one(poly):
        chunks = euclidean_chunks(poly, [0, 1, 1], field)
        return evaluate([evaluate(row, 0, field) for row in chunks], 1, field)

    actual = rectangle_at_zero_one([0, 0, 1])
    naive = field.square(rectangle_at_zero_one([0, 1]))
    require((actual, naive) == (1, 0), "off-graph multiplication control")
    return {"k": geometry.k, "a": geometry.a, "field_bits": field.bits,
            "intervals_and_shifts": cases, "comparisons_by_shape": dict(sorted(counts.items())),
            "total": sum(counts.values()), "product_carry_cases_GF8": check_product_carries(), "multiplication_control": {"actual": actual, "naive": naive}}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
