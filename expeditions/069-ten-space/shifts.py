"""Exhaust the small cyclic configurations in the separate quartic extension."""
from itertools import combinations
from math import gcd
from fractions import Fraction as Q

def need(test):
    if not test:
        raise ArithmeticError("shift guard")

def scan(n):
    full=(1<<n)-1
    runs={sum(1<<((i+j*s)%n) for j in range(4))
          for i in range(n) for s in range(1,n) if gcd(s,n)==1}
    need(all(p.bit_count()==4 for p in runs))
    bad=[]
    count=0
    for mask in combinations(range(n),4):
        points=sum(1<<i for i in mask)
        hits=points|((points>>1)|((points&1)<<(n-1)))
        gaps=full^hits
        need(any(gaps>>i&1 and gaps>>((i+1)%n)&1 for i in range(n)))
        if hits.bit_count()==8:
            continue
        count+=1
        if not any((p&hits)==0 for p in runs):
            bad.append(mask)
    known=set()
    if n==15:
        for p in [(0,1,5,10),(0,1,6,11)]:
            for i in range(n):
                known.add(tuple(sorted((x+i)%n for x in p)))
    need(set(bad)==known)
    print(n,'adjacent',count,'missing unit-step AP4 test',len(bad))

if __name__=='__main__':
    for n in range(13,17):
        scan(n)
    need((67-1027*64)%32767==32767-127)
    need(gcd(127,32767)==1)
    for density,exception in ((Q(1,7),Q(1,64)),(Q(2,15),Q(1,16))):
        margin=(1-exception)/4-2*density*(1-density)
        need(margin>0)
        print('density',density,'exception',exception,'margin',margin)
    floor=min((2-Q(1,2**j)-Q(1,2**k))/2
              for j in range(8) for k in range(8) if j+k>=4)
    need(floor==Q(15,32))
    gap=(1-Q(2,32768))*floor/2-Q(52,225)
    need(gap>0)
    print('restricted shift margin',gap)
