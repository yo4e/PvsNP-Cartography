"""Independent finite checks of weighted deterministic reciprocal-mask selection."""
from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
EXP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXP / "050-uniform-recursive-degree"))
from recursive_geometry import BinaryField, require


@dataclass(frozen=True)
class Read:
    label: str
    origin: int
    columns: tuple
    roots: tuple
    multiplicity: int


def curve_polynomial(w, u, field, n):
    result = 0
    for i in reversed(range(n)):
        result = field.mul(result, u) ^ ((w >> i) & 1)
    return result


def coefficient_pool(field):
    n = field.bits
    small = BinaryField((2*n-1).bit_length())
    q = small.bound
    # Inverse of the trace-dual map by finite enumeration in these fixtures.
    # The general construction solves the nondegenerate n-by-n binary system.
    dual = {}
    for c in range(field.bound):
        label = sum(field.trace(field.mul(c, 1 << i)) << i for i in range(n))
        dual[label] = c
    require(len(dual) == field.bound, "singular trace pairing")
    coefficients = []
    for u in range(q):
        powers = [small.power(u, i) for i in range(n)]
        for v in range(q):
            label = sum(small.trace(small.mul(v, z)) << i for i, z in enumerate(powers))
            coefficients.append(dual[label])

    rows = [[field.trace(field.mul(c, w)) for c in range(field.bound)] for w in range(field.bound)]
    hit_counts = []
    for w in range(1, field.bound):
        values = [curve_polynomial(w, u, small, n) for u in range(q)]
        hits = sum(rows[w][c] for c in coefficients)
        require(hits == (q - values.count(0))*q//2, "curve root-count balance")
        require(4*hits >= q*q and values.count(0) <= n-1, "pair family bound")
        hit_counts.append(hits)
        for index, c in enumerate(coefficients):
            u, v = divmod(index, q)
            require(rows[w][c] == small.trace(small.mul(v, values[u])), "pairing mismatch")
    return coefficients, rows, min(hit_counts), q


def basis(columns):
    pivots = {}
    for column in columns:
        x = column
        while x:
            pivot = x.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = x
                break
            x ^= pivots[pivot]
    return pivots


def in_span(x, pivots):
    while x:
        pivot = x.bit_length()-1
        if pivot not in pivots:
            return False
        x ^= pivots[pivot]
    return True


def affine(read, z):
    result = read.origin
    for i, col in enumerate(read.columns):
        if z >> i & 1:
            result ^= col
    return result


def increment(terms, mask):
    if mask in terms:
        terms.remove(mask)
    else:
        terms.add(mask)


def truth_to_anf(values):
    a = list(values)
    k = (len(values)-1).bit_length()
    for bit in range(k):
        for x in range(len(values)):
            if x & (1 << bit):
                a[x] ^= a[x ^ (1 << bit)]
    return frozenset(i for i, nonzero in enumerate(a) if nonzero)


def anf_product(a, b):
    terms = set()
    for u in a:
        for v in b:
            increment(terms, u | v)
    return frozenset(terms)


@lru_cache(None)
def anf_count(terms, variables):
    """Shannon recursion on the actual GF(2) polynomial, independently of read scores."""
    if not terms:
        return 0
    if terms == frozenset({0}):
        return 1 << variables
    bit = 1 << (variables-1)
    low = frozenset(t for t in terms if not t & bit)
    high = frozenset(t ^ bit for t in terms if t & bit)
    return anf_count(low, variables-1) + anf_count(low ^ high, variables-1)


def fixture(field):
    highest = 1 << (field.bits-1)
    rows = (1, 2, 4, 8, 16, highest ^ 3)
    same = (0, 3, 3, 5)
    return [
        Read("primary", 0, rows, same, 2),
        Read("same physical expression in another clause", 0, rows, same, 7),
        Read("clamped read", 1, (0, 0, 4, 8, 0, 0), (1, 5, 17), 5),
        Read("correlated rank-two columns", 6, (1, 1, 2, 3, 0, 0), (0, 7, 7), 3),
        Read("translated read", highest, (4, 2, 1, 0, 0, 0), (0, highest+3), 6),
        Read("constant nonpole", 4, (0,)*6, (1,), 2),
        Read("constant pole", 3, (0,)*6, (3, 3, 3), 4)
    ]


def run(n, a):
    field = BinaryField(n)
    reads = fixture(field)
    k = len(reads[0].columns)
    seeds = range(1 << k)
    family, traces, hit_min, q = coefficient_pool(field)
    # Removing duplicate c is valid only for the minimization, not for the
    # promised average measure. Keep the multiset for the independent check.
    candidates = sorted(set(family))
    exponent = sum(1 << j for j in range(0,n,a))
    words, poles, polynomials = [], [], []
    for read in reads:
        image = [affine(read, z) for z in seeds]
        den = []
        for x in image:
            h = 1
            for root in read.roots:
                h = field.mul(h, x ^ root)
            den.append(h)
        pivots = basis(read.columns)
        pole_count = sum(in_span(root ^ read.origin, pivots) for root in set(read.roots)) << (k-len(pivots))
        require(pole_count == den.count(0), "affine pole subtraction")
        w = [field.power(y, exponent) for y in den]
        require(w.count(0) == pole_count, "positive-power zero handling")
        masks = {c: truth_to_anf([1 ^ traces[v][c] for v in w]) for c in candidates}
        limit = len(read.roots) * exponent.bit_count()
        require(all(all(i.bit_count() <= limit for i in monomials) for monomials in masks.values()),
                "single-query degree")
        words.append(w)
        poles.append(pole_count)
        polynomials.append(masks)

    def total(rows):
        return sum(read.multiplicity*x for read,x in zip(reads, rows))

    baseline = total([len(seeds)-p for p in poles])
    prefix_polys = [frozenset({0}) for _ in reads]
    prefix = []
    trace_log = []
    remaining = baseline
    checks = 0
    for _ in range(n):
        if not remaining:
            break
        by_c = {}
        for c in candidates:
            score_parts = []
            for i, read in enumerate(reads):
                trial = anf_product(prefix_polys[i], polynomials[i][c])
                bound = (len(prefix)+1)*len(read.roots)*exponent.bit_count()
                require(all(m.bit_count() <= bound for m in trial), "prefix degree")
                cost = anf_count(trial,k) - poles[i]
                direct = sum(w != 0 and not any(traces[w][t] for t in [*prefix,c]) for w in words[i])
                require(cost == direct, "ANF count minus poles disagrees with physical occurrences")
                score_parts.append(cost)
                checks += 1
            by_c[c] = total(score_parts)
        require(4*sum(by_c[c] for c in family) <= 3*remaining*len(family), "weighted family average")
        c = min(candidates, key=lambda x: (by_c[x], x))
        current = by_c[c]
        require(4*current <= 3*remaining, "greedy contraction")
        trace_log.append({"c": c, "before": remaining, "after": current})
        prefix.append(c)
        prefix_polys = [anf_product(p, masks[c]) for p,masks in zip(prefix_polys,polynomials)]
        remaining = current
    require(remaining == 0, "fixture failed to finish")
    require(poles[0] == poles[1] and total(poles) > len(seeds), "missing aliases or nontrivial poles")
    require(poles[-1] == len(seeds) and poles[-2] == 0, "constant clamping ignored")
    return {"field_bits": n, "seed_bits": k, "spacing": a, "small_field_size": q,
            "pair_multiset": len(family), "distinct_coefficients": len(candidates),
            "minimum_detecting_pairs": hit_min, "nonzero_targets": field.bound-1,
            "opportunity_fiber_ranks": [len(basis(r.columns)) for r in reads],
            "poles_per_opportunity": poles, "weighted_poles": total(poles),
            "weighted_initial_nonpoles": baseline, "greedy_rounds": trace_log,
            "all_candidate_opportunity_scores_checked": checks}


if __name__ == "__main__":
    print(json.dumps([run(5,2), run(7,3)], indent=2))
