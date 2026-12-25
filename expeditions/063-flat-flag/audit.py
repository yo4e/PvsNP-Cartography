"""Independent sparse evaluation using polynomial long division and moment rows."""
from itertools import combinations
import json
from pathlib import Path


def require(ok):
    if not ok:
        raise ArithmeticError("certificate check failed")


def read(name):
    return json.loads(Path(__file__).with_name(name).read_text())


def times(x, y, mod):
    v = 0
    while y:
        v ^= x * (y & 1)
        x <<= 1
        y >>= 1
    while v.bit_length() >= mod.bit_length():
        v ^= mod << (v.bit_length() - mod.bit_length())
    return v


def test(b, mod, table, flag):
    q = 1 << b
    require(mod.bit_length() == b+1)
    # The explicit generator visits all nonzero residues in this quotient.
    a, group = 1, set()
    for _ in range(q - 1):
        group.add(a)
        a = times(a, 2, mod)
    require(a == 1 and group == set(range(1, q)))
    require(table[0] == 1 and 0 in flag and len(flag) == 16)
    require(all(x ^ y in flag for x in flag for y in flag))
    require(all(0 <= x < q and 0 <= y < q for x, y in table.items()))
    S = {x for x in table if table[x]}
    union = S | flag
    require(len(union) <= 32)
    require(all(any((u ^ x) not in union for x in union) for u in union if u))
    # Complement index derived from the ORIGINAL cost, with a direct
    # count of the low zero bits. Include the e=q-1 row and its 0^0.
    def cost(e):
        return 2*e.bit_count() + (e & -e).bit_length() - 2
    cap = 2*b - 7
    forbidden = {q-1-e for e in range(1, q) if cost(e) > cap}
    check_rows = {0, 31}
    check_rows.update(1 << j for j in range(b))
    check_rows.update((1 << i)+(1 << j) for i, j in combinations(range(b), 2))
    check_rows.update(1+(1 << i)+(1 << j) for i, j in combinations(range(1, b), 2))
    check_rows.update(7+(1 << i) for i in range(3, b))
    require(check_rows == forbidden)
    def moment(j):
        col = 0
        for x in S:
            v = table[x]
            for digit in reversed(range(j.bit_length())):
                if j >> digit & 1:
                    v = times(v, squares[x][digit], mod)
            col ^= v
        return col
    squares = {}
    for x in S:
        line = [x]
        for _ in range(1, b):
            line.append(times(line[-1], line[-1], mod))
        squares[x] = line
    require(all(moment(j) == 0 for j in forbidden))
    attaining = next(e for e in range(1, q) if cost(e) == cap and moment(q-1-e))
    # Any single changed value violates row zero. A two-position
    # equal perturbation preserves that row but breaks the linear one.
    x, y = sorted(S - {0})[:2]
    table[x] ^= 1
    require(moment(0) == 1)
    table[y] ^= 1
    require(moment(0) == 0 and moment(1) == x ^ y)
    table[x] ^= 1
    table[y] ^= 1
    return dict(b=b, s=b-5, tests=len(forbidden), cost=cap, exponent=attaining,
                coefficient=moment(q-1-attaining), flag_cost=2*(b-4),
                support=len(S), joint=len(union), joint_misses=(len(union)-1)*(q+1))


def audit():
    out = {}
    seeds = read('seeds.json')
    for name, row in seeds.items():
        out[name] = test(7, 131, dict(zip(row['points'], row['values'], strict=True)),
                         set(row['points'][:16]))
    for name, row in read('discover.json').items():
        table = dict(zip(row['union'], row['R'], strict=True))
        out['generated_' + name] = test(7, 131, table, set(row['flag']))
        if name in seeds:
            fixed = dict(zip(seeds[name]['points'], seeds[name]['values'], strict=True))
            require(fixed == table and row['flag'] == seeds[name]['points'][:16])
    for b, row in read('families.json').items():
        out[b] = test(int(b), int(row['modulus'], 16),
                      dict(zip(row['union'], row['values'], strict=True)), set(row['flag']))
    return out


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2, sort_keys=True))
