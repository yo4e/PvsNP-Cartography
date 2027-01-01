"""Thirteen-bit control. Polynomial-basis integers, low coefficient first."""
from collections import Counter

B, A, MOD = 13, 4, 0x201b
Q = 1 << B
M = Q - 1
NU = sum(Q**i for i in range(A))


def need(test, msg):
    if not test:
        raise ValueError(msg)


def multiply(x, y):
    out = 0
    while y:
        if y & 1:
            out ^= x
        y >>= 1
        x <<= 1
        if x >= Q:
            x ^= MOD
    return out


def trace(x):
    acc = 0
    for _ in range(B):
        acc ^= x
        x = multiply(x, x)
    need(acc in (0, 1), 'trace outside binary field')
    return acc


def evaluate():
    powers = [1]
    for _ in range(M-1):
        powers.append(multiply(powers[-1], 2))
    need(set(powers) == set(range(1, Q)) and multiply(powers[-1], 2) == 1,
         'incomplete multiplicative cycle')
    tr = [trace(y) for y in range(Q)]
    q = []
    for y in range(Q):
        z = y
        for _ in range(6):
            z = multiply(z, z)
        q.append(tr[multiply(z, y)])
    need(all(q[y] != q[y ^ 1] for y in range(Q)), 'toggle')
    word = [(1 ^ tr[y]) & (1 ^ q[y]) for y in range(Q)]
    need(word[0] == 1 and 4*(sum(word)-1) <= M, 'pin or budget')
    # One deliberately bad choice of a linear test.
    bad = sum(1 for y in range(Q) if not (tr[multiply(3, y)] or q[y]))
    need(bad == 2080 and 4*(bad-1) > M, 'negative control')
    anf = word.copy()
    for j in range(B):
        bit = 1 << j
        for i in range(Q):
            if i & bit:
                anf[i] ^= anf[i ^ bit]
    need(max(i.bit_count() for i, c in enumerate(anf) if c) == 3, 'ANF degree')
    # Complementary moments of the actual truth table. The binary word
    # implies c_{2e}=c_e^2, so one sum suffices per orbit, including M.
    marked = [i for i, y in enumerate(powers) if word[y]]
    coeff = {}
    for e in range(1, Q):
        if e in coeff:
            continue
        c = word[0] if e == M else 0
        for i in marked:
            c ^= powers[-e*i % M]
        t = e
        while t not in coeff:
            coeff[t] = c
            c = multiply(c, c)
            t = (2*t-1) % M + 1
        need(t == e and coeff[e] == c, 'rotation')
    # Independently multiply the trace polynomials, including the pin.
    active = set()
    for i in [0] + [1 << j for j in range(B)]:
        for k in [0] + [65 << j for j in range(B)]:
            if i+k:
                active.symmetric_difference_update({(i+k-1) % M + 1})
    need(len(coeff) == M and all(c == int(e in active) for e, c in coeff.items()),
         'moment and polynomial disagreement')
    cost = {e: (NU*e-1).bit_count() for e in active}
    flag = max((NU*e).bit_count() for e in active)
    need(all(c == A*e.bit_count()+(e & -e).bit_length()-2 for e, c in cost.items()),
         'weighted cost')
    need(sum(word) == 2016 and max(cost.values()) == 17 and flag == 12,
         'endpoint')
    print('modulus', hex(MOD), 'cycle', len(powers), 'ANF degree 3')
    print('trace multiplier 1 support', sum(word), 'charged', len(marked), 'of', M)
    print('trace multiplier 3 support', bad, 'over budget')
    print('positive coefficients checked', len(coeff), 'active', len(active))
    print('inverse degree counts', sorted(Counter(cost.values()).items()))
    print('degree 17 exponents', sorted(e for e, v in cost.items() if v == 17))
    print('flag degree', flag)


if __name__ == '__main__':
    evaluate()
