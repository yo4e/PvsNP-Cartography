"""Compute evaluation ranks with explicit field elimination for selected empty flats."""
import json
from checks import check, mult, price
from itertools import combinations
from functools import reduce
from operator import xor


def power(x,n):
    z=1
    while n:
        if n&1:
            z=mult(z,x)
        x=mult(x,x)
        n>>=1
    return z


def trace(x):
    s=0
    for _ in range(11):
        s^=x
        x=mult(x,x)
    check(s in (0,1),"trace")
    return s


def rank(rows):
    pivots={}
    for row in rows:
        for i in range(len(row)):
            if not row[i]:
                continue
            if i not in pivots:
                inv=power(row[i],2046)
                pivots[i]=[mult(v,inv) for v in row]
                check(pivots[i][i]==1,"normalization")
                break
            row=[a^mult(row[i],b) for a,b in zip(row,pivots[i])]
    return len(pivots)


def test_section(D,U,H,basis):
    # Evaluate canonical powers pointwise. Use all coordinate tests for A and B.
    # Indexed points of D need not be in the same order as U.
    def evaluation(x):
        seq=[1]
        for _ in range(max(basis)):
            seq.append(mult(seq[-1],x))
        return [seq[k] for k in basis]
    rows=[evaluation(x) for x in D]
    a=rank(rows)
    rows.append(evaluation(0))
    b=rank(rows)
    generators=[]
    built={0}
    for u in sorted(U):
        if u not in built:
            generators.append(u)
            built.update([x^u for x in built])
    # Use the same coordinates on the six parallel basis slices.
    points=[0]
    for t in generators:
        points += [p^t for p in points]
    d=len(generators)
    steps=[]
    for t in H:
        if t in built:
            continue
        built.update([x^t for x in built])
        block=[u^D[0]^t for u in points]
        plain=[evaluation(x) for x in block]
        cubes=[power(x,3) for x in block]
        times_cube=[[mult(y,v) for v in vals] for y,vals in zip(cubes,plain)]
        for masks,values in (([2**i+2**j for i,j in combinations(range(d),2)],plain),
                             ([2**i for i in range(d)],times_cube)):
            for mask in masks:
                chosen=[vs for i,vs in enumerate(values) if i&mask==mask]
                rows.append([reduce(xor,col) for col in zip(*chosen)])
        steps.append(t)
    check(len(steps)==6,"label basis")
    return a,b,rank(rows),steps


def run():
    result=[]
    for h in (10,11):
        d=h-6
        H=[x for x in range(2048) if h==11 or trace(x)==0]
        check(len(H)==1<<h,"ambient")
        # On the hyperplane test the actual supported extension, not the table.
        if h==10:
            basis=[e for e in range(1024)
                   if price(e)<=12 and all(price(e+(1<<i))<=12 for i in range(11))]
        else:
            basis=[e for e in range(2048) if price(e)<=12]
        check(len(basis)==(108 if h==10 else 413),"basis")
        for idx in (0,1,2):
            U={0}
            for u in H[1+idx*41:]:
                if u not in U:
                    U=U|{y^u for y in U}
                if len(U)==1<<d:
                    break
            check(len(U)==1<<d,"dimension")
            translate=next(x for x in reversed(H) if x not in U)
            D=sorted(y^translate for y in U)
            a,b,c,steps=test_section(D,U,H,basis)
            check(c-b==6*(7 if h==10 else 12),'moment rank')
            check((a,b)==((1<<d)-1,1<<d),"empty flat and pin")
            result.append(dict(h=h, sample=idx, flat=D, ranks=[a,b,c], label_basis=steps,
                               remaining=[len(basis)-b,len(basis)-c]))
    return result


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
