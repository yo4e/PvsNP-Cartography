"""Binary evaluation spaces, graph constraints and local failure examples."""

def need(ok):
    if not ok:
        raise ValueError('geometry check failed')

def rank(rows):
    pivots={}
    for x in rows:
        while x:
            k=x.bit_length()
            if k not in pivots:
                pivots[k]=x
                break
            x^=pivots[k]
    return len(pivots)

def vec(fn):
    return sum(1<<i for i in range(512) if fn(i))

def parity(x):
    return x.bit_count()&1

def monomials(degree):
    return [vec(lambda i:i&m==m) for m in range(512) if m.bit_count()<=degree]

def graph():
    ones=(1<<512)-1
    cubic=monomials(3)
    affine=monomials(1)
    for r in (3,4):
        p=vec(lambda i:parity(i & (i>>1) & ((1<<(2*r))-1) & 85) ^ (i>>8))
        need(p.bit_count()==256)
        graph_zeros=ones^p
        dim=len(cubic)-rank(v&graph_zeros for v in cubic)
        factors=[p&l for l in affine]
        need(rank(cubic+factors)==len(cubic))
        need(dim==rank(factors)==10)
        print('graph polar rank',2*r,'vanishing cubic dimension',dim)

def collinear():
    # The selector b is a 512-entry binary table. For each component
    # z of Vx+v, degree <=2 of bz is tested against monomials of
    # degree <=6 (orthogonality on nine bits).
    tests=monomials(6)
    ones=(1<<512)-1
    for r in (8,9):
        for translated in (False,True):
            coords=[vec(lambda x:x&(1<<j)) for j in range(r)]
            if translated:
                coords.append(ones)
            visible=0
            for z in coords:
                visible|=z
            nullity=512-rank(z&m for z in coords for m in tests)
            holes=512-visible.bit_count()
            affine_dim=rank(v&visible for v in monomials(1))
            need(nullity==holes+affine_dim and affine_dim==10)
            print('slope rank',r,'offset outside',translated,'nullity',nullity,'invisible',holes)

def controls():
    # Low-rank counterexample to recovering the selected half by weight alone.
    mask=vec(lambda x:(x&3)==3 if x&256 else (x&12)==12)
    top=vec(lambda x:x&256 and bool((x&3)==3)^bool((x&12)==12))
    need(rank(monomials(2)+[mask^top])==46)
    need(rank(monomials(2)+[mask])==47)
    split=[(mask&vec(lambda x:x>>8==b)).bit_count() for b in (0,1)]
    need(split==[64,64])
    print('rank-four split at 128',split)
    # At w=256 a=64 a 128 quarter is possible, with ambiguous polar rank.
    count=0
    for r in (0,2):
        polars=[0,3,3 if r==0 else 12,0 if r==0 else 15]
        need(not (polars[1]^polars[2]^polars[3]))
        weights=[]
        table=[]
        for j,form in enumerate(polars):
            values=[parity(x & (x>>1) & form & 5)^int(j==3 and x&16!=0)
                    for x in range(256)]
            weights.append(sum(values))
            table.extend(values)
        for i in range(10):
            for x in range(1024):
                if x>>i&1:
                    table[x]^=table[x^(1<<i)]
        need(max(x.bit_count() for x,b in enumerate(table) if b)==3)
        need(weights==[0,64,64,128])
        count+=1
        print('quarter weights',weights,'last rank',0 if r==0 else 4)
    need(count==2)

if __name__=='__main__':
    graph()
    collinear()
    controls()
