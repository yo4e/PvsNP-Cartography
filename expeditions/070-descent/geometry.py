"""Direct exterior restriction and grid checks over small binary spaces."""
from itertools import combinations
from collections import Counter


def need(val, msg):
    if not val:
        raise ValueError(msg)


def parity(x):
    return x.bit_count() & 1


def restriction():
    # A homogeneous cubic on five bits is stored by 10 coefficient bits.
    # Test each restriction by evaluating on all 3-subcubes of a chosen
    # coordinate system for the half and summing. Compare with wedge.
    basis = [sum(1 << i for i in c) for c in combinations(range(5),3)]
    at = [sum(1 << j for j,m in enumerate(basis) if m & x == m)
          for x in range(32)]
    counts = Counter()
    for ell in range(1,32):
        pivot = ell & -ell
        dirs = [i ^ (pivot if i & ell else 0)
                for i in (1,2,4,8,16) if i != pivot]
        tests = []
        for shift in (0,pivot):
            rows = []
            for a,b,c in combinations(dirs,3):
                mask = 0
                for y in (0,a,b,c,a^b,a^c,b^c,a^b^c):
                    mask ^= at[shift ^ y]
                rows.append(mask)
            tests.append(rows)
        images = []
        for m in basis:
            image = 0
            for i in (1,2,4,8,16):
                if i & ell and not i & m:
                    image ^= 1 << (m | i)
            images.append(image)
        for f in range(1,1024):
            wedge = 0
            for j, image in enumerate(images):
                if f >> j & 1:
                    wedge ^= image
            for rows in tests:
                need(any(parity(f & row) for row in rows) == bool(wedge),
                     'wedge and restriction')
            counts[f] += int(not wedge)
    hist = sorted(Counter(counts.values()).items())
    need(max(counts.values()) == 7, 'normal bound')
    print('cubic top tests', 1023*31*2, 'bad-normal histogram', hist)
    # Five functions x0*x1, ..., x0*x5. The normal x1+x2 merges the
    # first two tops even though no one of the five loses degree.
    def bad(ell):
        return [i for i in range(2,64,2) if ell in (1,i,i|1)]
    need(bad(6) == [6] and all(bad(i) for i in range(1,64))
         and not bad(64), 'combination guard')
    print('five quadratic tops, 63 bad directions on 6 bits, normal 64 safe on 7')
    for r in (1,2,3):
        forbidden = 31*((1 << (r+2))-1)
        available = (1 << (r+10))-1
        need(forbidden < available,'dimension drop')
        print('r',r,'bad <=',forbidden,'available >=',available)


def masks():
    # Require exactly three occupied quarters for each pair of binary
    # tests, without a minimum number of occupied cells per quarter.
    tests = []
    for a in range(1,4):
        for b in range(1,4):
            parts = [0]*4
            for z in range(16):
                parts[2*parity(a & (z >> 2))+parity(b & z)] |= 1 << z
            tests.append(parts)
    survivors = {s for s in range(1 << 16)
                 if all(sum(bool(s & p) for p in row) == 3 for row in tests)}
    expected = set()
    for i in range(4):
        for j in range(4):
            both = (15 << (4*i)) | (0x1111 << j)
            expected.update([both, both ^ (1 << (4*i+j))])
    strong = {s for s in survivors
              if all((s & p).bit_count() != 1 for row in tests for p in row)}
    need(strong == expected and len(strong) == 32, 'strong quarter masks')
    need(len(survivors) == 368 and min(survivors-strong) == 279,
         'weak quarter masks')
    need(all(any((s & p) == s for p in expected) for s in survivors),
         'two-translate containment')
    print('extra two-cell condition', len(strong), 'first counterexample', 279)
    print('4x4 masks 65536, survivors', len(survivors), 'sizes',
          sorted(Counter(s.bit_count() for s in survivors).items()))


if __name__ == '__main__':
    restriction()
    masks()
