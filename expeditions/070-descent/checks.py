"""Deterministic, bounded controls for the restrictions and price estimates."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd


def need(test, name):
    if not test:
        raise ArithmeticError(name)


def ceil(a, b):
    return -(-a // b)


def floor_from(n, lower):
    m = 1 << n
    t = 2*lower
    while t*(m-t) > (m-1)*(t-2*lower)**2:
        t += 1
    return t


def chain(n, start, count, expected):
    out = [start]
    for v in range(n+1, n+count+1):
        out.append(floor_from(v, out[-1]))
    need(out == expected, 'character chain')
    print('from dimension', n, out)


def short_support():
    for t in range(2, 15, 2):
        need(comb(t, 2) > (1 << (t//2-1))-1, 'pair bound')
    # Enumerate symmetric enumerators satisfying the moment conditions.
    for n, target in [(18, -576), (20, -1280)]:
        possible = []
        for a6 in range((1 << (n//2-1))):
            for a8 in range((1 << (n//2-1))-a6):
                middle = (1 << (n//2))-2-2*(a6+a8)
                if n == 18 and middle:
                    continue
                counts = {0:1, n:1, 6:a6, n-6:a6, 8:a8, n-8:a8}
                if n == 20:
                    counts[10] = middle
                if all(sum(c*comb(i,j) for i,c in counts.items())
                       == comb(n,j)*(1 << (n//2-j)) for j in (0,2,4)):
                    possible.append(counts)
        table, = possible
        # Krawtchouk polynomials via signed binomials rather than division.
        k = 1 if n == 18 else 2
        value = sum(c*(-1)**(i//2+j)*comb(i,j)*comb(n-i,k-j)
                    for i,c in table.items() for j in range(k+1))
        need(value == target and value < 0, 'signed sum')
        print('length', n, sorted(table.items()), 'signed sum', value)
    chain(9, 22, 1, [22, 51])
    deficit = 1023*49 - 51*(1024-51)
    upper = 51**2-49+deficit
    need(deficit == 504 and upper == 3056 and upper < 4*1024
         and 51*50 > 2*1023 and floor_from(11,22) >= 52, 'shift count')
    print('51 excluded by deficit', deficit, 'intersection numerator <=', upper)
    chain(10, 52, 3, [52, 115, 246, 514])
    chain(7, 9, 5, [9, 23, 53, 117, 249, 520])
    chain(8, 20, 3, [20, 47, 104, 223])
    need([floor_from(n,l) for n,l in [(6,8),(7,18),(8,42)]] == [20,42,92],
         'slice floors')


def twelve():
    for n, L, B, target in [(11,104,47,[266,278,294,302,256,286,301]),
                             (12,223,104,[561,583,615,631,543,606,639])]:
        def wt(t):
            return (1 << (n-4))-(1 << (n-4-t))
        row = [wt(1)+ceil(31*L,16)]
        row.extend(wt(t)+ceil(7*L,4) for t in range(2,5))
        row.extend(wt(t)+ceil(((1 << t)-1)**2*B, 1 << (2*t-2)) for t in range(3,6))
        need(row == target, 'projection coverage')
        print('scalar coverage', n, row)
    c = Q(5, 2)
    gaps = {}
    for w in range(256,265,2):
        X = w*(4096-w)
        p = Q(4095*(w-256)**2, X)
        gap = (1-p)*(c-Q(66,w))**2 - ((512-2*c*w)*3584/X+c**2)
        need(0 <= p < 1 and gap > 0, 'projection gap')
        gaps[w] = str(gap)
    print('correlation gaps', gaps)


def prices():
    cases = 0
    for a in range(4, 25):
        h = 2*a+4
        for d in range(5,h-1):
            N, K = 1 << (h-d), 1 << (d-1)
            delta = {5:2, 6:7, 7:24, 8:46}.get(d, K//2-6)
            p = (K+2*(N-1))//(delta+2)
            g = N-1-p
            if d == 5:
                need(N//2-5 > N//4 and 3*ceil(3*N-11,4)>2*N, 'small graph')
            elif N == 4:
                need(g >= 1, 'single good label')
            else:
                need(3*g > 2*N or (N == 8 and g >= 5), 'graph density')
            need((K+2)//(K-4) == 1, 'at most one exception')
            if d >= 9:
                M = 1 << d
                need(comb(M//32+1,2) > M//4-1 and comb(M//8+1,2)>M//2-1
                     and (M-1)*M//32 < comb(M//4+1,2), 'quadratic zeros')
            cases += 1
        for j in range(2, 2*a):
            k, m = 2*a+2-j, 1 << j
            K = 1 << (k+1)
            if m >= 16:
                need(9*m*K//8-3*K//2+2>m*K and K//4 >= 4, 'many labels')
            elif m == 8:
                need(3*(K-2)+4*87*K//64>m*K and 4*(K-2)+3*(3*K//2-2)>m*K,
                     'eight labels')
            else:
                need(3*87*K//64>m*K, 'four labels')
            for r in range(2,k+2):
                I = K >> r
                need(min(2*(K-I)-2,2*(K-I)-4+max(0,I-2),2*K-8) >= 3*K//2-2,
                     'two translates')
    need(4*62+3*88 == 512 and 4*62+3*94 == 530, 'tight count')
    print('hyperplane cases', cases, 'a 4..24, eight-label control 512 -> 530')
    for k in range(3,45):
        K = 1 << (k+1)
        if k >= 6:
            need(3*(K//2-2) >= 87*K//64, 'gap propagation')


def cut():
    tests = 0
    for a,s in product(range(3,21), range(2,19,2)):
        b, p = 2*a+3+s, 2*a+1
        for bit in [0]+[1 << i for i in range(b)]:
            e = (1 << b)-1-((1 << p)-1+bit)
            need(e>0 and a*e.bit_count()+(e & -e).bit_length()-1>a*(s+2)+1,
                 'cut exponent')
            tests += 1
    print('forbidden complementary exponents',tests)
    for b in range(13,100,2):
        need(gcd(2*b,b+1) == 2 and (b+1) % b == 1, 'field extension')
    need(12 % 13 != 1, 'copied Frobenius')
    for t,h in [(3,20),(4,25),(5,30)]:
        need(h-1-2*t>3*(t+1), 'four-row bound')
    for t,h in [(4,17),(5,22)]:
        need(h-t>2*(t+1) and h-t>4*(t-1), 'terminal gaps')
    q = Q(13,98)
    first = Q(63,256)-Q(12,49)
    second = Q(127,128)*Q(63,256)-2*q*(1-q)
    need(first>0 and second>0,'terminal margins')
    print('terminal difference margins',first,second)


if __name__ == '__main__':
    short_support()
    twelve()
    prices()
    cut()
