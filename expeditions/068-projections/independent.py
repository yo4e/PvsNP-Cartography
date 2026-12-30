"""Different census by slopes on the quotient by <1,x>."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

def check(ok):
    if not ok:
        raise ValueError("slope check failed")

def twice(x):
    return (x << 1) ^ (2053 if x >= 1024 else 0)

def cycle():
    v = 1
    powers = []
    for _ in range(2047):
        powers.append(v)
        v = twice(v)
    check(v == 1 and len(set(powers)) == 2047)
    return powers

exp = cycle()
log = {v:i for i, v in enumerate(exp)}
# At x outside GF(2), first eliminate the column 1, then divide
# by x^2+x. The first shift is zero and the second shift is one.
def ratio(i, x):
    return exp[(log[x ^ exp[(log[x] << i) % 2047]] - log[x ^ twice_x[x]]) % 2047]

twice_x = {x: exp[2*log[x] % 2047] for x in range(1,2048)}
xs = range(2,2048,2)
rows = {i:{x:ratio(i,x) for x in xs} for i in range(2,11)}
def plane(x, y, z):
    s = [0, 1]
    for v in (x, y, z):
        s += [a ^ v for a in s]
    return tuple(sorted(s))

def singular(i, j):
    u, v = rows[i], rows[j]
    counts = Counter()
    for x in xs:
        top = 1 << (x.bit_length()-1)
        buckets = defaultdict(list)
        for y in xs:
            if y & top:
                continue
            a, b = u[y] ^ u[x], v[y] ^ v[x]
            check(a or b)
            slope = ((log[b] - log[a]) % 2047 if a and b
                     else 2047 if a else 2048)
            buckets[slope].append(y)
        for group in buckets.values():
            if len(group) == 1:
                continue
            check(len(group) == 3 and group[0] ^ group[1] == group[2])
            counts[plane(x,group[0],group[1])] += 1
    check(set(counts.values()) == {7})
    return set(counts)

def canon(indices):
    return min(tuple(sorted((i-j)%11 for i in indices)) for j in indices)

def tests():
    result = defaultdict(list)
    for I in combinations(range(11), 4):
        m = sum(1 << k for k in I)
        if m != min(sum(1 << ((i+t)%11) for i in I) for t in range(11)):
            continue
        holes = canon([i for i in range(11) if i not in I and (i+1)%11 not in I])
        if len(holes) == 3:
            continue
        if any(all((a+k*step)%11 in holes for k in range(4))
               for a in holes for step in range(1,11)):
            continue
        check(len(holes)==4 and holes[:2]==(0,1))
        result[holes].append(m)
    return result

def main():
    spaces = set()
    report = (Path(__file__).parent / 'spaces.txt').read_text().splitlines()
    for key, masks in sorted(tests().items()):
        got = singular(*key[2:])
        check(not spaces.intersection(got))
        spaces.update(got)
        label = ' '.join(map(str,sorted(masks)))
        check(f'classes {len(got)//15} adjacent masks {label}' in report)
        for m in masks:
            line, = (s for s in report if s.startswith(f'witness {m} '))
            check(plane(*map(int,line.split()[3:])) in got)
        print(''.join(map(str,key)),label,len(got))
    check(len(spaces)==21120)
    print('disjoint union',len(spaces))

if __name__ == '__main__':
    main()
