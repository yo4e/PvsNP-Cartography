"""Exact checks for the nine-bit coefficient cases and ten-bit incidence bounds."""
from fractions import Fraction as F
from itertools import combinations, permutations

def check(x, reason):
    if not x:
        raise ArithmeticError(reason)

def translations(S):
    return {tuple(sorted((i + j) % 11 for i in S)) for j in range(11)}

def missed(P):
    return tuple(i for i in range(8) if i not in P and i+1 not in P)

def progression(S):
    return any((i+k-2*j)%11 == 0 for i,j,k in permutations(S))

for typ in ((0,1,4),(0,3,4)):
    active = set()
    for P in combinations(range(9),3):
        S = missed(P)
        if len(S)<3 or (len(S)==3 and not progression(S) and
                          (S in translations(typ) or
                           all(len(set(S)&set(t))<2 for t in translations(typ)))):
            active.add(P)
    endpoints = sorted(P for P in active if 0 in P)
    for P in endpoints:
        j = 3 if typ[1]==1 else 4
        check(j not in P and 8 not in P, "unexpected overlap")
        check(active.intersection(combinations(sorted(P+(j,)),3))=={P}, "extra row")
    print("shift",typ,"endpoint triples",endpoints)
all_end = [missed(P) for P in combinations(range(9),3) if 0 in P]
for S in all_end:
    check(len(S)>=3 and (len(S)>3 or progression(S) or S in
          translations((0,1,4)) | translations((0,3,4))), "missing type")

bounds = []
for r in range(4,12):
    N=1<<r
    max_h = 0 if r==4 else max(h for h in range(N)
             if h*(h-1-7*((1<<(r-5))-1)) <= 2*(N-1-h))
    probs = []
    for h in range(max_h+1):
        bonus = h*(h-1)//2*(2*F(21,64)*F(43,64)-F(105,256)) if r == 5 else 0
        probs.append(2*((N-1)*F(105,256)-h*F(21,256)+bonus)/N)
    bounds.append(min(probs))
    print(r,max_h,min(probs))
T=F(512)
for d in range(3):
    T=T*(T-1)/(2*((1<<(10-d))-1))
    print("t",d+1,T)
D=F(1023*1022*1020,1024**3)
U=2*(1-min(bounds)/D)+F(21483,6347715)
print("conditional upper using 21483 triangles",U)
check(U<F(455,1000)<F(463,1000)<T, "insufficient gap")
from math import ceil
lower = ceil((T-U)*6347715/15)
check(lower==3504, "directions")
print("minimum generic empty flats",lower)
