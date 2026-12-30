"""Finite arithmetic and adversarial boundary cases for 068."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, gcd
from pathlib import Path
from collections import Counter
from functools import reduce
from operator import xor

def need(ok):
    if not ok:
        raise ValueError('check failed')

def propagate(n, l):
    m = 1 << n
    return next(t for t in range(2*l,m+1)
                if t*(m-t) <= (m-1)*(t-2*l)**2)

def ceilq(a,b):
    return (a+b-1)//b

def flat_checks():
    for n, start in [(6,8),(7,8)]:
        need(propagate(n,start)==n+14)
        l=[20]
        for k in range(n+1,n+5):
            l.append(propagate(k,l[-1]))
        need(l==([20,46,100,212,440] if n==6 else [20,47,104,222,463]))
        print('flat bounds from',n,l)
    z = [a for a in range(16) if bool((a&3)==3)==bool((a&12)==12)]
    planes = [p for p in combinations(z,4) if reduce(xor,p)==0]
    need(len(z)==10 and len(planes)==15 and
         Counter(x for p in planes for x in p)==Counter({x:6 for x in z}))
    print('zero labels',z,'planes',len(planes))
    l = {6:6,7:20,8:47,9:104,10:222}
    for n in (10,11):
        w = [(1<<(n-3))-(1<<(n-3-i)) for i in range(1,5)]
        t = [w[0]+ceilq(15*l[n-1],8),
             w[1]+3*l[n-2]+ceilq(15*l[n-4],6),
             w[2]+3*l[n-2],w[3]+3*l[n-2],
             w[2]+ceilq(49*l[n-2],16),w[3]+ceilq(225*l[n-2],64)]
        need(t==([259,252,253,261,256,286] if n==10 else [545,554,536,552,543,606]))
        print('KT flat costs',n,t)

def norms():
    for w in [256,260,264]:
        A=Q(68,w)
        for a,b in [(0,222),(64,259),(96,252),(112,253),(120,261)]:
            need(512-2*b<=A*(w-2*a))
        X=w*(2048-w)
        p=Q(2047*(w-256)**2,X)
        c=Q(5,2)
        gap=(1-p)*(c-A)**2-(Q(512*1536,X)-2*c*Q(1536,2048-w)+c*c)
        need(gap>0)
        print('squared norm gap',w,gap)
    need(268*31>512*16 and 268*15<=512*8)
    # Negative control. The same inequality no longer excludes 268.
    w=268
    X=w*(2048-w)
    need((1-Q(2047*12**2,X))*(c-Q(68,w))**2
         < Q(512*1536,X)-2*c*Q(1536,2048-w)+c*c)
    print('268 survives norm test alone')
    need(2016*512>2*292*1756 and gcd(120,2047)==1)

def frontier():
    l = {5:6,6:20,7:46}
    lower = [w+212+ceilq((512-w)*l[9-t],1<<(9-t))
             for t,w in enumerate((192,224,240),2)]
    need(lower==[519,526,503])
    need(128+7*212//4==499 and 224+ceilq(49*100,16)==531)
    need(512*16//31==264)
    print('cubic cut totals',499,*lower,531)

def pair(m):
    s={i for i in range(11) if m>>i&1}
    a,=(i for i in s if (i+1)%11 in s)
    return {(i-a)%11 for i in s}-{0,1}

def possible(s):
    for t in range(2,6):
        l=len(s&{t,t+1})
        r=len(s&{11-t,12-t})
        if sorted([l,r])==[0,1]:
            return False
    return True

def patterns():
    lines=(Path(__file__).parent/'spaces.txt').read_text().splitlines()
    allowed=[]
    for line in lines:
        if not line.startswith('classes '):
            continue
        group=[pair(int(x)) for x in line.split()[4:]]
        for i in range(1,len(group)+1):
            for sub in combinations(group,i):
                s=set.union(*sub)
                need(len(s)==2*i)
                need(any(s<={(a+j*k)%11 for k in range(5)}
                         for a in range(11) for j in range(1,11)))
                allowed.append(s)
    survivors=[sorted(s) for s in allowed if possible(s)]
    need(len(allowed)==13 and survivors==[[3,5,7,9]])
    print('active row patterns',len(allowed),'after symmetry',survivors)
    # A union across incompatible rows need not be rejected by the support test.
    need(possible(pair(83)|pair(201)))
    print('unsupported cross-row union 83 + 201 survives support test')

def blocks():
    hist=Counter()
    for mask in range(1<<16):
        if mask.bit_count()!=4:
            continue
        p=[i for i in range(16) if mask>>i&1]
        r=len({a^b for a in p for b in p})
        hist[r]+=1
    need(hist=={4:140,7:1680})
    need(all(comb(2*(32-g)-g,2)>31 for g in (16,17)))
    need(2*18-32==4 and 31*16-2+30==524)
    print('four-label difference sets',sorted(hist.items()))

if __name__=='__main__':
    flat_checks()
    norms()
    patterns()
    blocks()
    frontier()
