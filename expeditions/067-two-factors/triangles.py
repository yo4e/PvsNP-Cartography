"""Count exceptional extension triangles over 11 bits, normalized to 1 in W."""
from itertools import combinations

Q = 1 << 11
M = Q - 1
log = [-1] * Q
power = []
x = 1
for k in range(M):
    if x == 0 or log[x] >= 0:
        raise ValueError("bad cycle")
    log[x] = k
    power.append(x)
    x <<= 1
    if x & Q:
        x ^= Q + 5
if x != 1:
    raise ValueError("bad return")

# A three-direction W containing 1 has pivot columns 0, i, j.
# If x,p,q span W, solve beta(x,y)=beta(p,q) via y=x*z.
# Keep either root, since z and z+1 give the same y mod W.
root = [-1] * Q
for z in range(2, Q):
    root[z ^ power[2 * log[z] % M]] = log[z]

def extensions(b, c, b_pivot, c_pivot):
    out = []
    for p, q, choices in ((b,c,(1,)), (1,c,(b,b^1)),
                          (1,b,(c,c^1,c^b,c^b^1))):
        rhs = log[p] + log[q] + log[p ^ q]
        for x in choices:
            l = log[x]
            r = root[power[(rhs - 3*l) % M]]
            if r == -1:
                continue
            y = power[(l + r) % M]
            if y & c_pivot:
                y ^= c
            if y & b_pivot:
                y ^= b
            y &= ~1
            if y == 0 or y in out:
                raise ValueError("zero or repeated extension")
            out.append(y)
    return out

spaces = triangles = 0
for i in range(1, 10):
    for j in range(i + 1, 11):
        for b in range(1 << i, 2 << i, 2):
            for c in range(1 << j, 2 << j, 2):
                if c & (1 << i):
                    continue
                cols = extensions(b, c, 1 << i, 1 << j)
                triangles += sum(a ^ b0 ^ c0 == 0
                                 for a, b0, c0 in combinations(cols, 3))
                spaces += 1
print("normalized spaces", spaces)
print("normalized triangles", triangles)
print("triangles in one hyperplane", triangles * 63 // 7)
