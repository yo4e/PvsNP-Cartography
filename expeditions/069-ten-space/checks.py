"""Finite arithmetic for the ten-space argument. No floating-point decisions."""
from fractions import Fraction
from math import comb
from itertools import combinations_with_replacement

def need(condition):
    if not condition:
        raise ValueError('failed numerical guard')

def ceil(a,b):
    return (a+b-1)//b

def first(n,L):
    N=1<<n
    return next(w for w in range(2*L,N+1)
                if w*(N-w) <= (N-1)*(w-2*L)**2)

def flat():
    raw=[first(n,l) for n,l in [(7,20),(7,21),(8,48),(9,105)]]
    need(raw[0]==46 and raw[1]>=48 and raw[2:]==[104,222])
    print('first permitted by characters',raw)
    for n,w,zmax in ((6,20,4),(8,104,8)):
        N=1<<n
        E=w*(N-w)
        deficit=(N-1)*zmax**2-E
        need(deficit<(N//2)*(zmax**2-(zmax-2)**2))
        if n==8:
            need(deficit//(64-16)<N//4)
        need(E%zmax**2==0)
        lost=N-1-E//zmax**2
        need(0<lost<N//(1<<(zmax//2)))
        for a in range(0,w+1,zmax//2):
            need(comb(a,zmax//2)%2==(a//(zmax//2))%2)
        print('endpoint',w,'squares',E,'deficit',deficit,'complement',lost)
    need(first(7,8)>=18 and 2*18>34 and 3*14>34)
    need(128+ceil(3*105,2)>256)

def price():
    L={4:0,5:6,6:20,7:48,8:105,9:222}
    costs={}
    for n in (9,10):
        half=1<<(n-1)
        a=half//4
        rows=[(a,a+ceil(7*L[n-1],4))]
        for r in (2,3,4):
            a=half//2-(half>>(r+1))
            rows.append((a,a+L[n-1]+ceil((half-a)*L[n-1-r],half>>r)))
        a=half*7//16
        rows.append((a,a+ceil(49*L[n-2],16)))
        costs[n]=rows
        print(n,'projected and total',rows)
    need([b for a,b in costs[10]]==[517,534,536,513,546])
    need([b for a,b in costs[9]]==[248,251,244,225,259])
    need([m for m in range(5,12) if 512*2**(m-1)//(2**m-1)>=264]==[5])
    need(512*16//31==264)
    return costs[9]

def quadratic(n):
    half=1<<(n-1)
    return {half:None,**{half+sign*(half>>r):2*r
                         for r in range(n//2+1) for sign in (-1,1)}}

def cuts(rows):
    q=quadratic(8)
    need(264 not in quadratic(9))
    print('quadratic weights',sorted(q))
    for w in (256,264):
        possible=[]
        for a,_ in rows[:4]:
            if w==256 and a<112: # handled by correlation directly
                continue
            for b,c in combinations_with_replacement(sorted(q),2):
                if a+b+c!=w:
                    continue
                ranks=[q[x] for x in (a,b,c)]
                need(None not in ranks)
                polar_ok=2*max(ranks)<=sum(ranks)
                possible.append((a,b,c,polar_ok))
                if w==264:
                    need(not polar_ok)
                elif a>=112:
                    need(b==0)
        print('quarter partitions and rank triangle',w,possible)
    need(rows[-1][1]>256)
    need(8**2*1023<264**2)
    ratios=[Fraction(512-2*b,256-2*a) for a,b in rows[:2]+rows[-1:]]
    need(max(ratios)<Fraction(1,4)<Fraction(512,768))
    print('256 signed ratio bounds',*[str(x) for x in ratios])
    # At total 128 the two-positive split has insufficient combined rank.
    low=[(x,y) for x,y in combinations_with_replacement(sorted(q),2)
         if x+y==128 and x>0]
    need(low==[(64,64)] and 2*q[64]<6)
    need(min(x+y for x in q for y in q if x+y>128)==136)
    for k in range(8,11):
        budget=256*2**(k-1)-128*(2**k-1)
        bad=budget//8+2**(k-8)
        need(bad<2**(k-3))
        print('K dimension',k,'excess',budget,'bad at most',bad,'failure cost',2**(k-3))
    need(min(x for x in quadratic(10) if x>512)==528)

if __name__=='__main__':
    flat()
    cuts(price())
