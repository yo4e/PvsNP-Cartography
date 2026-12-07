"""Exact finite support optima for one-sided reciprocals; Python standard library."""
import hashlib
import json
import math
from collections import Counter
from functools import reduce


FIXTURES = {
    2: (0x7, 2), 3: (0xB, 2), 4: (0x13, 2), 5: (0x25, 2), 6: (0x43, 2),
    7: (0x83, 2), 8: (0x11B, 3), 9: (0x203, 7), 10: (0x409, 2),
    11: (0x805, 2), 12: (0x1009, 3), 15: (0x8003, 2), 16: (0x1002B, 3),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Field:
    def __init__(self, k):
        self.k = k
        self.modulus, self.generator = FIXTURES[k]
        self.size = 1 << k
        self.order = self.size - 1
        self.exp = []
        self.log = [-1] * self.size
        element = 1
        for i in range(self.order):
            require(element and self.log[element] == -1, "generator repetition")
            self.log[element] = i
            self.exp.append(element)
            product = 0
            factor = element
            g = self.generator
            while g:
                if g & 1:
                    product ^= factor
                g >>= 1
                factor <<= 1
                if factor & self.size:
                    factor ^= self.modulus
            element = product
        require(element == 1, "invalid field fixture")
        trace_mask = 0
        for j in range(k):
            b = 1 << j
            t = 0
            for _ in range(k):
                t ^= b
                b = self.mul(b, b)
            require(t in (0, 1), "nonbinary trace")
            trace_mask |= t << j
        self.trace_mask = trace_mask

    def mul(self, a, b):
        return self.exp[(self.log[a]+self.log[b]) % self.order] if a and b else 0

    def tr(self, a):
        return (a & self.trace_mask).bit_count() & 1

    def inv(self, a):
        return self.exp[-self.log[a] % self.order] if a else 0


def anf_degree(values):
    coeff = values.copy()
    k = (len(values)-1).bit_length()
    for i in range(k):
        b = 1 << i
        for start in range(b, len(coeff), 2*b):
            for x in range(start, start+b):
                coeff[x] ^= coeff[x-b]
    return max((i.bit_count() for i, v in enumerate(coeff) if v), default=-1)


def admitted_orbits(k, degree):
    order = (1 << k)-1
    seen = set()
    allowed = []
    for e in range(1, order+1):
        if e in seen:
            continue
        group = []
        j = e
        while j not in seen:
            seen.add(j)
            group.append(j)
            j = 1 + (2*j-1) % order
        # Exponent one in the mask represents X^(2^k-1) in the zero-at-zero quotient.
        cost = max(k if x == 1 else (x-1).bit_count() for x in group)
        if cost <= degree:
            allowed.append((e, len(group)))
    return allowed


def trace_word(f, exponent, c_log, period):
    packed = bytearray((period+7)//8)
    for t in range(period):
        value = f.exp[(c_log + exponent*t) % f.order]
        packed[t//8] |= f.tr(value) << (t % 8)
    return int.from_bytes(packed, "little")


def trace_basis(f, e, dimension, period):
    words = []
    pivots = {}
    for j in range(f.k):
        w = trace_word(f, e, j, period)
        remainder = w
        while remainder:
            pivot = remainder.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = remainder
                words.append(w)
                break
            remainder ^= pivots[pivot]
    require(len(words) == dimension, "incorrect cyclotomic rank")
    return words


def enumerate_with_symmetries(f, degree):
    allowed = admitted_orbits(f.k, degree)
    require(allowed, "request must admit a nonzero mask")
    dimension = sum(r for _,r in allowed)
    period = f.order // reduce(math.gcd, (e for e,_ in allowed), f.order)
    repeats = f.order // period
    # A nonzero coefficient on a full, coprime orbit can be normalized to one by x -> a*x.
    normalized = next((e for e,r in allowed if r == f.k and math.gcd(e,f.order) == 1), None)
    base_words = []
    for e, r in allowed:
        block = trace_basis(f,e,r,period)
        if e != normalized:
            base_words.extend(block)
    sectors = [(0, 1)]
    if normalized is not None:
        sectors.append((trace_word(f,normalized,0,period), f.order))
    histogram = Counter()
    best = (-1, None)
    representatives = 0
    for initial, copies in sectors:
        word = initial
        for index in range(1 << len(base_words)):
            if index:
                word ^= base_words[(index & -index).bit_length()-1]
            weight = word.bit_count()*repeats
            histogram[weight] += copies
            if weight > best[0]:
                best = (weight, word)
            representatives += 1
    require(sum(histogram.values()) == 1 << dimension, "orbit multiplicity")
    weight, word = best
    # Verify the whole-field vectorial degree directly in additive coordinates.
    values = [0]*f.size
    for t,x in enumerate(f.exp):
        if word >> (t % period) & 1:
            values[x] = f.inv(x)
    actual_degree = anf_degree(values)
    require(actual_degree <= degree and sum(bool(x) for x in values) == weight, "winning word")
    support_bytes = word.to_bytes((period+7)//8, "little")
    result = {"k":f.k, "degree_cap":degree, "orbit_leaders_and_sizes":allowed,
              "dimension":dimension, "common_period":period, "normalized_orbit":normalized,
              "mask_words_accounted_including_zero":1 << dimension,
              "representatives_enumerated":representatives, "best_support":weight,
              "minimum_misses_on_nonzero":f.order-weight, "number_of_maximizers":histogram[weight],
              "winner_actual_degree":actual_degree,
              "period_support_sha256":hashlib.sha256(support_bytes).hexdigest()}
    return result, histogram


def independent_small(f):
    profiles = [Counter() for _ in range(f.k+1)]
    inverses = [f.inv(x) for x in range(f.size)]
    for mask in range(1 << f.order):
        degree = anf_degree([0]+[inverses[x] if mask >> (x-1)&1 else 0 for x in range(1,f.size)])
        for cap in range(max(0, degree),f.k+1):
            profiles[cap][mask.bit_count()] += 1
    for cap, counts in enumerate(profiles):
        allowed = admitted_orbits(f.k,cap)
        require(sum(counts.values()) == 1 << sum(r for _,r in allowed), "direct-mask dimension")
        if allowed:
            _, reference = enumerate_with_symmetries(f,cap)
            require(reference == counts, "direct-mask weight histogram")
    return {"k":f.k,"raw_masks":1 << f.order,
            "minimum_misses_by_degree_0_to_k":[f.order-max(c) for c in profiles]}


def endpoint_control(f, U):
    require(len(set(U)) == len(U) and all(0 < u < f.size for u in U), "invalid miss set")
    miss = set(U)
    values = [f.inv(x) if x not in miss else 0 for x in range(f.size)]
    degree = anf_degree(values)
    require(degree == f.k-2, "wrong constructed degree")
    for x in range(f.size):
        y = 0
        for u in U:
            if f.tr(f.mul(x,f.inv(u))):
                y ^= u
        require(x == y, "trace frame fails")
    return {"k":f.k,"degree":degree, "missing_nonzero_elements":sorted(U),
            "count":len(U),"trace_frame_inputs_verified":f.size}


def no_tight_even_clique(f):
    # At r=k+1, normalization puts 1 in the clique. Restrict to common neighbors.
    vertices = [x for x in range(2,f.size) if f.tr(x) == f.tr(f.inv(x)) == 1]
    adjacency = {x:sum(1 << y for y in vertices if y>x and
                       f.tr(f.mul(y,f.inv(x))) == f.tr(f.mul(x,f.inv(y))) == 1)
                 for x in vertices}
    nodes = 0
    def search(candidates, needed):
        nonlocal nodes
        nodes += 1
        if needed == 0:
            return True
        while candidates.bit_count() >= needed:
            bit = candidates & -candidates
            x = bit.bit_length()-1
            candidates ^= bit
            if search(candidates & adjacency[x],needed-1):
                return True
        return False
    found = search(sum(1 << x for x in vertices),f.k)
    require(not found, "lower endpoint is attained")
    return {"k":f.k,"neighbors_of_one":len(vertices),"search_nodes":nodes,"clique_exists":found}


def subgroup(f, r):
    require(f.order % r == 0, "no such subgroup")
    return [f.exp[t * (f.order//r)] for t in range(r)]


if __name__ == "__main__":
    fields = {k:Field(k) for k in FIXTURES}
    cases = [(4,2),(5,3),(6,3),(7,4),(8,4),(9,4),(11,5),(12,5),(15,6),(16,6)]
    minima = [enumerate_with_symmetries(fields[k],d)[0] for k,d in cases]
    endpoints = [endpoint_control(fields[k],subgroup(fields[k],r)) for k,r in ((4,5),(6,9),(10,11))]
    endpoints.append(endpoint_control(fields[8],[1,6,25,51,63,72,91,108,123,157,167,220,240]))
    endpoints.append(endpoint_control(fields[9],[1,2,219,257,258,259,271,278,287,340,418,478,502]))
    print(json.dumps({"fixtures":FIXTURES,"exact_coset_profiles":minima,
                      "all_raw_mask_checks":[independent_small(fields[k]) for k in (2,3,4)],
                      "endpoint_attainments":endpoints,
                      "excluded_even_cliques":[no_tight_even_clique(fields[k]) for k in (6,8)]},
                     indent=2))
