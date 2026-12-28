"""Arithmetic and projection checks. No search over all residuals."""
from itertools import combinations, combinations_with_replacement
import json


def require(ok):
    if not ok:
        raise ArithmeticError('failed boundary control')


def cost(a, e):
    return a*e.bit_count() + (e & -e).bit_length() - 2


def indices():
    tests = 0
    cases = 0
    folds = 0
    coef = 0
    for a in range(3, 11):
        for m in range(2*a+1, 2*a+10):
            for s in range(1, 11):
                if m == 2*a+1 and s % 2:
                    continue
                b = m+s
                q = 1 << b
                cap = a*(s+2)-1
                for c in (1, 2):
                    d = m-1-c
                    for inc in combinations_with_replacement([0]+[1<<i for i in range(b)], c):
                        j = (1<<d)-1 + sum(inc)
                        folds += j >= q
                        j = (j-1) % (q-1) + 1
                        e = q-1-j
                        require(e > 0 and cost(a, e) > cap)
                        tests += 1
                for i, j in combinations(range(a+1, m+1), 2):
                    e = q-(1 << (m+1)) + (1 << i) + (1 << j)
                    require(cost(a, e) > cap)
                    coef += 1
                require(cost(a, q-(1<<m)) > cap)
                cases += 1
    return dict(cases=cases, cut_terms=tests, cyclic_wraps=folds, high_pairs=coef)


def small():
    rows = []
    for a in range(3, 13):
        for m in range(max(8, 2*a+1), 2*a+13):
            for d in range(4, m):
                M = 1 << (m+1-d)
                K = 1 << (d-1)
                if d == 4:
                    for g in range(max(0, (M-8)//2), M) if M <= 256 else []:
                        p = M-1-g
                        if g >= M//2:
                            if 3*p <= 8+g:
                                require(3*g > 2*M)
                        else:
                            max_bad_sums = (8+g-p)//2
                            require(2*(g-1-max_bad_sums)>g and p>9)
                else:
                    deficit = 5 if d == 5 else 3*K//8
                    max_bad = (K+M-1)//(1+deficit)
                    min_good = M-1-max_bad
                    if d >= a+2:
                        require(min_good >= M//4)
                    else:
                        require(3*min_good > 2*M)
                rows.append((a, m, d))
    return dict(triples=len(rows), first=rows[0], last=rows[-1])


def gaps():
    for n in range(5, 34):
        K = 1 << (n-1)
        Z = 11 if n == 5 else 5*K//8
        require((Z+1)*Z > 4*(2*K-1))
        require(max((1 << t)-1+(1 << (n-t)) for t in range(3,n-1)) <= Z)
        require(K//2+2 <= Z)
        if n >= 6:
            require(3*(K//2-1) >= 11*K//8)
    minima = {}
    for j in (2, 3):
        n = 1 << j
        for K in (16,32,64,128):
            if j == 2 and K == 16:
                continue
            totals = []
            for mask in range(1 << (n-1)):
                G = {i for i in range(1,n) if mask & (1 << (i-1))}
                sums = {i ^ z for i, z in combinations(G, 2)}
                if (j == 2 and G) or (G & sums):
                    continue
                totals.append(sum(K if i in G else 11*K//8 if K >= 32 or i in sums
                                  else 20 for i in range(1,n)))
            require(min(totals) > n*K)
            minima[f'j{j}-K{K}'] = min(totals)
    return minima


def transfer():
    # Complement the theorem using the actual positive exponent costs.
    answer = []
    for a in (3,4,5):
        for s in (2,4):
            b = s+2*a+3
            cap = a*(s+2)
            exception = []
            for e in range(1,1 << b):
                lost = cost(a,e) <= cap and cost(a+1,e) >= (a+1)*(s+2)
                exact = e.bit_count() == s+2 and e%4 == 2
                require(lost == exact)
                if lost:
                    exception.append(e)
            answer.append([a,s,b,len(exception)])
    return answer


if __name__ == '__main__':
    print(json.dumps(dict(moments=indices(), small_span=small(), gaps=gaps(),
                          transfer=transfer()), indent=2, sort_keys=True))
