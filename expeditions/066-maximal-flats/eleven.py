"""Third split, a=3, s=2. Direct field arithmetic and full coefficient check."""
import json


def check(ok):
    if not ok:
        raise ArithmeticError('eleven-bit check failed')


def double(x):
    return (x << 1) ^ (2053 if x & 1024 else 0)


def mul(x, y):
    result = 0
    while y:
        if y & 1:
            result ^= x
        x = double(x)
        y >>= 1
    return result


def quadratic(x):
    y = x
    for _ in range(5):
        y = mul(y, y)
    y = mul(y, x)
    result = 0
    for _ in range(11):
        result ^= y
        y = mul(y, y)
    check(result in (0, 1))
    return result


def evaluate():
    powers = [1]
    for _ in range(2046):
        powers.append(double(powers[-1]))
    check(set(powers) == set(range(1, 2048)) and double(powers[-1]) == 1)
    zeros = {x for x in range(2048) if not quadratic(x)}
    marked = {x for x in zeros if not x & 1}
    check(len(zeros) == 1024 and 0 in marked and len(marked) == 496)
    # Sum x^j on the entire support for 0<=j<2047, including 0^0=1.
    moments = [1]+[0]*2046
    for i, x in enumerate(powers):
        if x in marked:
            for j in range(2047):
                moments[j] ^= powers[i*j % 2047]
    active = {2047-j: c for j, c in enumerate(moments) if c}
    # Evaluate the recovered polynomial at all field points.
    for i, x in enumerate(powers):
        value = 1
        for e, c in active.items():
            value ^= mul(c, powers[i*e % 2047])
        check(value == (x in marked))
    coeff = [int(x in marked) for x in range(2048)]
    for i in range(11):
        for x in range(2048):
            if x & (1 << i):
                coeff[x] ^= coeff[x ^ (1 << i)]
    degree = max(x.bit_count() for x, c in enumerate(coeff) if c)
    check(degree == max(e.bit_count() for e in active) == 3)
    costs = {e: 3*e.bit_count() + (e & -e).bit_length()-2 for e in active}
    check(max(costs.values()) == 13)
    return dict(modulus=2053, mask=1, support=len(marked), trace_zeros=len(zeros),
                positive_terms=len(active), degree=degree, inverse_cost=13,
                joint_cost=max(3*degree, max(costs.values())),
                at_13=sorted(e for e, c in costs.items() if c == 13))


if __name__ == '__main__':
    print(json.dumps(evaluate(), indent=2, sort_keys=True))
