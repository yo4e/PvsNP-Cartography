"""Integer controls for the two-factor reduction. No assertion elision under -O."""
from itertools import combinations, product
from collections import Counter
import json


def check(test, label):
    if not test:
        raise ArithmeticError(label)


def propagation():
    out = []
    for n, low, goal in [(6,8,20), (7,18,42), (8,42,92), (9,90,191),
                         (7,8,21), (8,22,51), (9,54,118), (10,118,250), (11,250,520)]:
        N = 1 << n
        w = next(v for v in range(2*low, N+1)
                 if v*(N-v) <= (N-1)*(v-2*low)**2)
        check(w == goal, "character count")
        out.append([n, low, w])
    sides = []
    for n,L,H,ws in [(7,8,9,[21,22]), (8,22,24,[51,52,53])]:
        N = 1 << n
        for w in ws:
            a = next(z for z in range(N)
                     if z*(w-2*L)**2 + (N-1-z)*(w-2*H)**2 >= w*(N-w))
            check(a >= (8 if n == 7 else 16), "few sides")
            sides.append([w,a])
    check(23*105-2*23-15*127 == 464, "odd weight")
    indices = [p for p in combinations(range(8), 4)
               if all(y-x > 1 for x,y in zip(p,p[1:]))]
    def extensions(triple):
        return [i for i in range(8) if tuple(sorted((*triple,i))) in indices]
    check([extensions(t) for t in [(2,4,7),(2,5,7),(1,4,6)]]
          == [[0],[0],[]], "eight-space eliminations")
    check(3*174>512 and 8*31+7*39>512 and 4*63+3*88>512, "cut weights")
    for g in range(17):
        check(g*14+(31-g)*18+max(g-1,0)*4>512, "sum labels")
    for j,bad in [(4,39),(3,88),(2,174)]:
        N,good = 1<<j, (512>>j)-2
        check(all(g*good+(N-1-g)*bad>512 for g in range(1<<(j-2))),
              "independent good labels")
    for g in range(32):
        p = 31-g
        for q in range(p+1):
            if 2*p+4*q>16+2*g or (g>=16 and q<p):
                continue
            deg = max(g-1-q, 2*g-32)
            check(2*deg>g, "five-flat connectivity")
            if 2*p+4*q<=18:
                check(q==p and (12*p>18 or p<=1), "five-flat tail")
    return dict(propagation=out, small_sides=sides, independent_indices=indices)


def mixed_grid():
    # Index one cell by i+4*j. Compare two descriptions of the entire survivor set.
    def dot(i,j):
        return (i&j).bit_count() & 1
    blocks = [[sum(1<<(i+4*j) for i,j in product(range(4), repeat=2)
                   if dot(i,x)==a and dot(j,y)==b)
               for a,b in product(range(2), repeat=2)]
              for x,y in product(range(1,4), repeat=2)]
    def valid(mask, row):
        sizes = [(mask & t).bit_count() for t in row]
        return sizes.count(0)==1 and 1 not in sizes
    actual = {mask for mask in range(1<<16)
              if all(valid(mask,row) for row in blocks)}
    target = set()
    for a,b in product(range(4), repeat=2):
        cross = sum(1<<(i+4*j) for i,j in product(range(4), repeat=2)
                    if i==a or j==b)
        target.update([cross,cross^(1<<(a+4*b))])
    check(actual==target and len(actual)==32, "mixed quarters")
    return dict(tested=1<<16, by_size=dict(Counter(m.bit_count() for m in actual)))


def price(e):
    return 3*e.bit_count()+(e & -e).bit_length()-2 if e else 0


def cuts():
    out = {}
    for j in (2,3,4):
        p=9-j
        count=wrap=0
        indices=set()
        for bits in product([0]+[1<<i for i in range(11)],repeat=j-1):
            raw=(1<<p)-1+sum(bits)
            exp=(raw-1)%2047+1
            wrap+=int(exp!=raw)
            count+=1
            indices.add(exp)
            check(exp<2047 and price(2047-exp)>12,"cut moment")
        out[j]=[count,wrap,len(indices)]
    free=0
    for e in range(2048):
        if e.bit_count()<=3:
            for t in (1,2):
                check(price((e+t-1)%2047+1)<=12,"free term")
                free+=1
    return dict(cuts=out,free=free)


def space():
    # On the trace-zero hyperplane the vanisher is Tr(Y).
    # Multiply all coordinate powers by 1+Tr(Y). This is a binary matrix
    # even when the unknown coefficients range over the extension field.
    pivots={}
    singles=[]
    for e in range(1024):
        column=0
        for k in [0]+[1<<i for i in range(11)]:
            u=e+k
            if u>2047:
                u-=2047
            if price(u)>12:
                column^=1<<u
        if not column:
            singles.append(e)
        while column:
            i=column.bit_length()-1
            if i not in pivots:
                pivots[i]=column
                break
            column^=pivots[i]
    allowed=[0]+[1<<i for i in range(8)]
    allowed.extend((1<<i)+(1<<j) for i,j in combinations(range(10),2) if i<=4)
    allowed.extend((1<<i)+(1<<j)+(1<<k) for i,j,k in combinations(range(10),3) if i<=1)
    check(singles==sorted(allowed) and len(pivots)+len(allowed)==1024,
          "kernel on trace hyperplane")
    check(len(allowed)==108,"basis size")
    ambient=[i for i in range(2048) if price(i)<=12]
    check(len(ambient)==413,"ambient dimension")
    check(sum(1 for i in ambient if i.bit_count()==4 and i%4==2)==84,
          "extra quartics")
    return dict(full=len(ambient), ten=len(allowed), rank=len(pivots),
                by_weight=dict(Counter(e.bit_count() for e in singles)))


def mult(x,y):
    z=0
    while y:
        if y & 1:
            z^=x
        y>>=1
        x<<=1
        if x&2048:
            x^=2053
    return z


def span(xs):
    w={0}
    for x in xs:
        w.update([y^x for y in w])
    return w


def degree(table):
    co=table[:]
    for i in range(len(co).bit_length()-1):
        for j in range(len(co)):
            if (j>>i)&1:
                co[j]^=co[j^(1<<i)]
    return max(i.bit_count() for i,c in enumerate(co) if c)


def local_attack():
    x=1
    cycle=set()
    for _ in range(2047):
        cycle.add(x)
        x=mult(x,2)
    check(x==1 and len(cycle)==2047,"field cycle")
    u,v,r,s=2,1025,4,8
    basis=[1,u,16,v,32,r,s]
    check(len(span(basis))==128,"ambient dimension")
    def term(t,b,c):
        denom=mult(b,c)
        inv=next(i for i in range(1,2048) if mult(i,denom)==1)
        return mult(mult(t^b,t^c),inv)
    vals=[]
    cubes=[]
    supp=[]
    for i in range(128):
        t=0
        for j,h in enumerate(basis):
            if (i>>j)&1:
                t^=h
        y=0
        if not i & (8+16+64):
            y^=term(t,u,r)
        if not i & (2+4+32):
            y^=term(t,v,s)
        vals.append(y)
        cubes.append(mult(mult(mult(t,t),t),y))
        if y:
            supp.append(t)
    weights=[sum(bool(y) for y in vals[i:i+32]) for i in range(0,128,32)]
    dims=len(span([t^supp[0] for t in supp])).bit_length()-1
    degs=[degree(vals),degree(cubes)]
    check(weights==[10,7,7,0] and dims==7 and degs==[4,5],"local counterexample")
    return dict(weights=weights, affine_dimension=dims, degrees=degs)


if __name__=="__main__":
    print(json.dumps(dict(space=space(), counts=propagation(), mixed=mixed_grid(),
                          moments=cuts(), attack=local_attack()),indent=2,sort_keys=True))
