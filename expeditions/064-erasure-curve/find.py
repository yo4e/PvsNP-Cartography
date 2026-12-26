"""Find points in every small field by binary linear algebra. No lookup tables."""
import json


def check(condition):
    if not condition:
        raise ArithmeticError("failed search check")


def rem(x, f):
    while x.bit_length() >= f.bit_length():
        x ^= f << (x.bit_length() - f.bit_length())
    return x


def gcd(x, y):
    while y:
        x, y = y, rem(x, y)
    return x


def field(b):
    # A reducible degree-b modulus has a factor of degree <= floor(b/2).
    for f in range((1 << b) + 1, 2 << b, 2):
        x = 2
        for _ in range(b // 2):
            x = rem(sum(((x >> j) & 1) << (2*j) for j in range(b)), f)
            if gcd(x ^ 2, f) != 1:
                break
        else:
            return f
    raise ArithmeticError("no modulus")


def inverse_images(b, linear, target):
    """All binary preimages, keeping the corresponding source for each pivot."""
    pivots = {}
    kernel = [0]
    for j in range(b):
        x = 1 << j
        y = linear(x)
        while y:
            col = y.bit_length()
            if col not in pivots:
                pivots[col] = (x, y)
                break
            a, v = pivots[col]
            x ^= a
            y ^= v
        if not y:
            kernel += [x ^ old for old in kernel]
    x = 0
    while target:
        pivot = pivots.get(target.bit_length())
        if not pivot:
            return []
        a, v = pivot
        x ^= a
        target ^= v
    return sorted(x ^ old for old in kernel)


def point(b):
    f = field(b)

    def mul(a, v):
        total = 0
        while v:
            if v & 1:
                total ^= a
            a <<= 1
            v >>= 1
        return rem(total, f)

    def sq(a):
        return mul(a, a)

    def cube(a):
        return mul(sq(a), a)

    def inv(a):
        r = 1
        for _ in range(b - 1):
            r = sq(mul(r, a))
        check(mul(a, r) == 1)
        return r

    for z in range(2, 1 << b):
        w = sq(z)
        c = w ^ cube(z) ^ sq(w)
        d = mul(cube(z), z ^ w)

        def T(a):
            return sq(sq(a)) ^ mul(c, sq(a)) ^ mul(d, a)

        t = mul(1 ^ z ^ w, inv(cube(1 ^ z)))
        p, k, s = T(1), T(cube(z)), T(t)
        span = {0}
        for a in [p, k, s]:
            span |= {a ^ v for v in span}
        if len(span) != 8:
            continue
        B = mul(p, s) ^ sq(s) ^ sq(k) ^ mul(s, k)
        C = mul(s, sq(p ^ s))
        # g(r+s) = r^3 + (B+s^2)r + Bs+C. Multiply by r.
        P, Q = B ^ sq(s), mul(B, s) ^ C

        def linear(r):
            return sq(sq(r)) ^ mul(P, sq(r)) ^ mul(Q, r)

        for r in inverse_images(b, linear, 0):
            h = r ^ s
            if h in span:
                continue
            check(mul(h, mul(h, h ^ s) ^ B) == C)
            lifts = inverse_images(b, T, h)
            if lifts:
                check(len(lifts) == 4 and all(T(y) == h for y in lifts))
                return dict(b=b, modulus=f, z=z, y=lifts[0])
    raise ArithmeticError(f"no point for b={b}")


if __name__ == '__main__':
    print(json.dumps([point(b) for b in range(7, 25)], indent=2))
