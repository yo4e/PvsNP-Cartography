#!/usr/bin/env python3
"""Exact polynomial checks of selector removal for the aligned 052 clauses."""
import json
import sys
from functools import lru_cache
from pathlib import Path

sys.dont_write_bytecode = True
EXP = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(EXP / "049-accepting-seed-degree"), str(EXP / "052-noncanonical-repair")]
from check_linearized_degree import Field, add, divide, evaluate, multiply, require, trim, vanisher
from check_derivative_chain import templates


def product(items, field):
    value = [1]
    for item in items:
        value = multiply(value, item, field)
    return value


def composed(outer, inner, field):
    value = [0]
    for coefficient in reversed(outer):
        value = add(multiply(value, inner, field), [coefficient])
    return value


def slope(poly):
    return trim([poly[i] if i & 1 else 0 for i in range(1, len(poly))])


def quotient(num, den, field):
    q, r = divide(num, den, field)
    require(r == [0], "expected exact monic division")
    return q


def rev(bits, m):
    return sum((bits >> j & 1) << (m-1-j) for j in range(m))


def check_case(m, f):
    b, clauses = templates(m)
    n = 1 << m
    h = m + b
    source = range(1 << h)
    zs = vanisher(source, f)
    qm = vanisher(range(n), f)
    image = {evaluate(qm, x, f) for x in source}
    image_vanisher = vanisher(image, f)
    require(composed(image_vanisher, qm, f) == zs, "source flag split")
    flats = []
    a = [0]
    for i in range(m+1):
        center = i*n ^ rev((1 << i)-1, m)
        pts = [center ^ j for j in range(1 << (m-i))]
        zd = vanisher(pts, f)
        scale = f.mul(zd[1], f.inverses[zs[1]])
        a = add(a, multiply([scale], quotient(zs, zd, f), f))
        flats.append((center, pts, scale))
    for x in source:
        typ, alpha = divmod(x, n)
        expected = typ <= m and rev(alpha, m) & ((1 << typ)-1) == (1 << typ)-1
        require(evaluate(a, x, f) == int(expected), "canonical aligned witness")
    translated = lru_cache(None)(lambda s: composed(a, [s, 1], f))

    @lru_cache(None)
    def decomposition(tag, shift):
        tag_value = evaluate(qm, tag*n, f)
        t = add(qm, [tag_value])
        r, k = [0], [0]
        for center, pts, scale in flats:
            shifted_center = center ^ shift
            qcenter = evaluate(qm, shifted_center, f)
            low = multiply([scale], quotient(add(qm, [qcenter]), vanisher([x ^ shift for x in pts], f), f), f)
            high = quotient(image_vanisher, [qcenter ^ tag_value, 1], f)
            r = add(r, multiply(low, [high[0]], f))
            divided_high = trim(high[1:])
            k = add(k, multiply(low, composed(divided_high, t, f), f))
        require(add(r, multiply(t, k, f)) == translated(shift), "split translated root")
        return r, k

    stats = {"unit": 0, "parity": 0, "padding": 0, "nonzero_parity_residue_corrections": 0,
             "wrong_sign_nondivisible": 0}
    pooled = [0]
    zh = vanisher(range(2 << h), f)
    numerator = [0]
    for tag, clause in enumerate(clauses):
        t = add(qm, [evaluate(qm, tag*n, f)])
        require(t == vanisher(range(tag*n, (tag+1)*n), f), "wrong selector domain")
        rs, ks, literals = [], [], []
        for typ, shift, bit in clause:
            fixed = rev(shift, m) ^ ((tag ^ typ)*n)
            r, k = decomposition(tag, fixed)
            rs.append(add(r, [bit]))
            ks.append(k)
            literals.append(add(translated(fixed), [bit]))
        if tag == 0:
            require(rs == [[0]]*3, "unit does not hold on whole fiber")
            remterm = [0]
            stats["unit"] += 1
        elif tag <= 4*m:
            require(rs[2] == add(rs[0], rs[1]), "signed parity identity")
            remterm = multiply(slope(multiply(rs[0], rs[1], f)), [f.inverses[t[1]]], f)
            stats["parity"] += 1
            stats["nonzero_parity_residue_corrections"] += remterm != [0]
            mutant = product([add(rs[0], [1]), *rs[1:]], f)
            stats["wrong_sign_nondivisible"] += divide(mutant, t, f)[1] != [0]
            for r in rs:
                require(add(multiply(r, r, f), r) == multiply(t, multiply(slope(r), [f.inverses[t[1]]], f), f),
                        "canonical Boolean derivative identity")
        else:
            require(add(rs[0], rs[1]) == [1], "tautology complement")
            remterm = product([slope(rs[0]), rs[2], [f.inverses[t[1]]]], f)
            stats["padding"] += 1
        require(product(rs, f) == multiply(t, remterm, f), "singular residue correction")
        exact_numerator = product(literals, f)
        value = remterm
        for mask in range(1, 8):
            factors = [ks[i] if mask >> i & 1 else rs[i] for i in range(3)]
            value = add(value, product(factors + [t]*(mask.bit_count()-1), f))
        require(value == quotient(exact_numerator, t, f), "full clause quotient differs")
        numerator = add(numerator, multiply(quotient(zh, t, f), exact_numerator, f))
        pooled = add(pooled, value)

    zeta = 1 << h
    range_den = vanisher([x ^ zeta for x in source], f)
    arange = translated(zeta)
    range_num = add(multiply(arange, arange, f), arange)
    brange = multiply(slope(arange), [f.inverses[range_den[1]]], f)
    require(brange == quotient(range_num, range_den, f), "shifted range derivative quotient")
    numerator = add(numerator, multiply(quotient(zh, range_den, f), range_num, f))
    pooled = add(pooled, brange)
    require(quotient(numerator, zh, f) == pooled, "pooled B differs from individual selector removal")
    require(stats["nonzero_parity_residue_corrections"] and stats["wrong_sign_nondivisible"],
            "mutants failed to discriminate")
    return dict(m=m, source_size=len(source), selector_count=len(clauses)+1, Q_degree=len(numerator)-1,
                B_degree=len(pooled)-1, range_B_degree=len(brange)-1, **stats)


if __name__ == "__main__":
    field = Field(8, 0x11b)
    print(json.dumps({"field_bits": 8, "cases": [check_case(m, field) for m in (1, 2, 3)]},
                     indent=2, sort_keys=True))
