"""A direct product expansion in the seed field, separate from 066 interpolation."""
from collections import Counter

def need(ok):
    if not ok:
        raise ValueError('upper control failed')

def mul(a,b):
    # Carryless product followed by polynomial long division.
    t=0
    for j in range(11):
        if b>>j&1:
            t^=a<<j
    while t>=2048:
        t^=2053<<(t.bit_length()-12)
    return t

def frob(x):
    terms=[]
    for _ in range(11):
        terms.append(x)
        x=mul(x,x)
    need(x==terms[0])
    return terms

def tr(x):
    t=0
    for v in frob(x):
        t^=v
    need(t in (0,1))
    return t

def make():
    # Nonzero powers are reduced to 1..2047, preserving evaluation at zero.
    powers=[1]
    for _ in range(2046):
        powers.append(mul(2,powers[-1]))
    need(len(set(powers))==2047 and 0 not in powers and mul(powers[-1],2)==1)
    dual,=(a for a in range(1,2048)
           if all(tr(mul(a,1<<i))==int(i==0) for i in range(11)))
    L=[(0,1)]+[(1<<i,c) for i,c in enumerate(frob(dual))]
    Q=[(0,1)]+[(33<<i,1) for i in range(11)]
    poly={}
    for i,a in L:
        for j,b in Q:
            e=(i+j-1)%2047+1 if i+j else 0
            poly[e]=poly.get(e,0)^mul(a,b)
    need(poly.pop(0)==1)
    active={e:v for e,v in poly.items() if v}
    s=1
    for i,y in enumerate(powers):
        value=1
        for e,c in active.items():
            value^=mul(c,powers[i*e%2047])
        need(value==int((y&1)==0 and tr(mul(y,frob(y)[5]))==0))
        s+=value
    norm=(1<<22)+(1<<11)+1
    costs={e:(norm*e-1).bit_count() for e in active}
    top=sorted(e for e,c in costs.items() if c==max(costs.values()))
    flag=max((norm*e).bit_count() for e in active)
    need(s==496 and 4*(s-1)<=2047)
    need(max(costs.values())==13 and top==[1120,1184,1312,1568])
    need(flag==9 and len(active)==121)
    print('modulus 2053, dual multiplier',dual)
    print('support',s,'charged nonzero fibers',s-1,'out of 2047')
    print('inverse degree counts',sorted(Counter(costs.values()).items()))
    print('top exponents',top,'flag degree',flag)

if __name__=='__main__':
    make()
