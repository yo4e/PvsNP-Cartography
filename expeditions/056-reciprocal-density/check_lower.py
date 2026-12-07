"""Finite checks of the leading-run density bound and minimum-degree spectra."""
import json
import math
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
EXP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXP / "050-uniform-recursive-degree"))
sys.path.insert(0, str(EXP / "053-root-distance"))
from recursive_geometry import BinaryField, require
from field_check import anf_degree


def density_bound(k, s):
    return s-3 + math.isqrt(4*(k-s+1)-1)+1


def check_small(k):
    f = BinaryField(k)
    points = range(f.bound)
    n = f.bound-1
    inverses = [0]+[f.inv(x) for x in range(1, f.bound)]
    best = Counter()
    for mask in range(1, 1 << n):
        word = [inverses[x] if x and mask & (1 << (x-1)) else 0 for x in points]
        D = anf_degree(word)
        hits = mask.bit_count()
        for s in range(1, k+1):
            if (n-hits)*(1 << s) <= n:
                require(D >= density_bound(k, s), "violation of conditional density bound")
        best[D] = max(best[D], hits)
    return {"k": k, "all_nonzero_supports": (1 << n)-1, "max_hits_by_exact_degree": dict(sorted(best.items()))}


def rotation_cost(j, k):
    # The exceptional exponent-one monomial must preserve u(0)=0. This
    # routine supplies only the orbit lower bound used in the argument.
    n = (1 << k)-1
    orbit = {(j << r) % n or n for r in range(k)}
    return max((v-1).bit_count() for v in orbit if v >= 2)


def spectrum(r, square):
    k = r*r if square else r*(r+1)
    f = BinaryField(k)
    n = f.bound-1
    D0 = density_bound(k, 1)
    subdegrees = [r] if square else [r, r+1]
    predicted_support = set()
    for width in subdegrees:
        e = n//((1 << width)-1)
        predicted_support.update((e << i) % n for i in range(width))
    eligible = {j for j in range(1, n+1) if rotation_cost(j, k) <= D0}
    require(eligible == predicted_support, "the endpoint admits a different orbit")

    def component_masks(width):
        # Independently construct a binary basis in the represented subfield.
        subfield = [x for x in range(f.bound) if f.power(x, 1 << width) == x]
        require(len(subfield) == 1 << width, "wrong subfield")
        independent, span = [], {0}
        for x in subfield:
            if x not in span:
                independent.append(x)
                span |= {a ^ x for a in span}
        norm = [f.power(x, n//((1 << width)-1)) for x in range(1, f.bound)]
        basis_tables = []
        for c in independent:
            table = 0
            for i, y in enumerate(norm):
                value, tr = f.mul(c, y), 0
                for _ in range(width):
                    tr ^= value
                    value = f.square(value)
                require(tr in (0,1), "relative trace did not give a bit")
                table |= tr << i
            basis_tables.append(table)
        return basis_tables

    words = {0}
    for width in subdegrees:
        for bitrow in component_masks(width):
            words |= {a ^ bitrow for a in words}
    counts = Counter(w.bit_count() for w in words)
    a = (1 << r)-1
    expected = Counter({0: 1, n*(1 << (r-1))//a: a})
    if not square:
        b = (1 << (r+1))-1
        expected[n*(1 << r)//b] += b
        expected[(n//(a*b))*(a*b-1)//2] += a*b
    require(counts == expected, "trace-norm support spectrum")
    require(len(words) == 1 << sum(subdegrees), "lost trace parameter")
    return {"k": k, "degree_limit": D0, "absolute_trace_orbit_lengths": subdegrees,
            "all_classified_masks_including_zero": len(words), "hits_on_nonzero_inputs": dict(sorted(counts.items())),
            "maximum_success": str(Fraction(max(counts), n))}


def check_bits():
    comparisons = 0
    for k in range(2, 16):
        n = (1 << k)-1
        for j in range(1, n+1):
            degree_floor = rotation_cost(j, k)
            for s in range(1, k+1):
                if j >= (1 << k)-(1 << (k-s)):
                    require(degree_floor >= density_bound(k, s), "leading-run bound on orbit")
                    comparisons += 1
    return {"all_exponents_k_from": 2, "all_exponents_k_through": 15,
            "leading_run_comparisons": comparisons}


if __name__ == "__main__":
    print(json.dumps({"exhaustive_words": [check_small(k) for k in (2, 3, 4)],
                      "orbit_checks": check_bits(),
                      "endpoint_spectra": [spectrum(r, square) for r, square in
                                           [(2, True), (2, False), (3, True), (3, False)]]},
                     indent=2, sort_keys=True))
