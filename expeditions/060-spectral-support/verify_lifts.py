#!/usr/bin/env python3
"""Independent actual-field/ANF controls for Expedition 060.

No spectral-cost implementation or code from experiment.py is imported.
All inverse/flag degrees below are measured on the full ambient Boolean cube.
The exhaustive fixture permits arbitrary ambient-field-valued seeds.
"""
from collections import Counter
from itertools import product
import json
import random


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


class Field:
    def __init__(self, bits, modulus):
        self.bits, self.modulus, self.q = bits, modulus, 1 << bits

    def mul(self, x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x & self.q:
                x ^= self.modulus
        return z

    def power(self, x, n):
        z = 1
        while n:
            if n & 1:
                z = self.mul(z, x)
            x = self.mul(x, x)
            n >>= 1
        return z

    def evaluate(self, binary_polynomial, x):
        z = 0
        for i in range(binary_polynomial.bit_length() - 1, -1, -1):
            z = self.mul(z, x) ^ ((binary_polynomial >> i) & 1)
        return z


def rank(values):
    pivots = {}
    for value in values:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return len(pivots)


def anf_degree(values):
    coeff = list(values)
    size = len(coeff)
    bit = 1
    while bit < size:
        for x in range(size):
            if x & bit:
                coeff[x] ^= coeff[x ^ bit]
        bit <<= 1
    return max((i.bit_count() for i, c in enumerate(coeff) if c), default=0)


class Lift:
    def __init__(self, a, b, ambient_modulus, seed_modulus):
        self.a, self.b, self.q = a, b, 1 << b
        self.field = f = Field(a * b, ambient_modulus)
        # This also checks that the specified quotient has no nonzero zero-divisors.
        self.inverse = [0] + [f.power(x, f.q - 2) for x in range(1, f.q)]
        require(all(f.mul(x, self.inverse[x]) == 1 for x in range(1, f.q)),
                "ambient quotient is not a field")
        roots = [x for x in range(f.q) if f.evaluate(seed_modulus, x) == 0]
        require(bool(roots), "seed polynomial has no root in ambient field")
        self.root = alpha = roots[0]
        embedding = [f.evaluate(y, alpha) for y in range(self.q)]
        require(len(set(embedding)) == self.q, "embedding is not injective")
        self.embedding = embedding
        index = {value: i for i, value in enumerate(embedding)}
        exponent = (f.q - 1) // (self.q - 1)
        self.norm_index = [index[f.power(x, exponent)] for x in range(f.q)]
        fiber_counts = Counter(self.norm_index)
        require(fiber_counts[0] == 1, "origin fiber is wrong")
        require(all(fiber_counts[y] == exponent for y in range(1, self.q)),
                "nonzero norm fibers have wrong size")

    def inverse_word(self, seed):
        f = self.field
        return [f.mul(seed[y], self.inverse[x])
                for x, y in enumerate(self.norm_index)]

    def flag_word(self, seed):
        return [seed[y] ^ 1 for y in self.norm_index]


def projected_seed(seed, mask):
    return [(mask & v).bit_count() & 1 for v in seed]


def projection_controls(lift, seeds):
    f, q = lift.field, lift.q
    # Independent complete truth-table evaluation of every Boolean seed.
    boolean_degrees = {}
    flag_degrees = {}
    for pattern in range(1 << (q - 1)):
        h = [0] + [(pattern >> i) & 1 for i in range(q - 1)]
        boolean_degrees[tuple(h)] = anf_degree(lift.inverse_word(h))
        flag_degrees[tuple(h)] = anf_degree(lift.flag_word(h))
    seeds_count = projections = preserving = 0
    ranks, losses = Counter(), Counter()
    largest_loss = -1
    equality_witness = None
    for seed in seeds:
        seeds_count += 1
        r = rank(seed)
        ranks[r] += 1
        d = anf_degree(lift.inverse_word(seed))
        for mask in range(1, f.q):
            h = tuple(projected_seed(seed, mask))
            if not any(h):
                continue
            projections += 1
            hd = boolean_degrees[h]
            loss = hd - d
            losses[loss] += 1
            require(loss <= min(r, lift.b) - 1, "rank projection bound failed")
            if loss > largest_loss:
                largest_loss = loss
                equality_witness = {"seed": seed, "mask": mask, "rank": r,
                                    "inverse_degree": d, "projected_degree": hd}
            if mask & 1:
                preserving += 1
                require(all(h[y] == 1 for y in range(1, q) if seed[y] == 1),
                        "fixed projection lost an inverse success")
                require(flag_degrees[h] <= d + 1, "free-flag degree control failed")
    return {"seed_count": seeds_count, "nonzero_projection_count": projections,
            "success_preserving_projection_count": preserving,
            "output_rank_histogram": dict(sorted(ranks.items())),
            "projection_degree_loss_histogram": dict(sorted(losses.items())),
            "largest_loss_witness": equality_witness,
            "ambient_bits": f.bits, "ambient_modulus": f.modulus,
            "seed_bits": lift.b, "embedding_root": lift.root}


def three_flat_fixture(lift):
    q, embed = lift.q, lift.embedding
    bit = lambda y, m: (y & m).bit_count() & 1
    flats = [[(1 ^ bit(y, 14)) & (1 ^ bit(y, 22)) for y in range(q)],
             [bit(y, 7) & bit(y, 16) for y in range(q)],
             [bit(y, 5) & bit(y, 25) for y in range(q)]]
    seed = [embed[1 ^ flats[0][y] ^ (3 * flats[1][y]) ^ (9 * flats[2][y])]
            for y in range(q)]
    require(seed[0] == 0 and rank(seed) == 3, "padded witness pin/rank changed")
    word = lift.inverse_word(seed)
    deg = anf_degree(word)
    support = sum(v != 1 for v in seed)
    require(16 * support == 9 * q, "three-flat support density changed")
    require(deg >= lift.b - 1, "flat-component degree bound failed")
    return {"b": lift.b, "ambient_modulus": lift.field.modulus,
            "embedding_root": lift.root, "rank": 3,
            "seed_boolean_degree": anf_degree(seed),
            "actual_ambient_inverse_degree": deg,
            "nonzero_failed_fibers": support - 1,
            "nonzero_failed_addresses": sum(
                word[x] != lift.inverse[x]
                for x in range(1, lift.field.q)),
            "component_supports": [sum(flat) for flat in flats]}


def main():
    tiny = Lift(2, 2, 0x13, 0x7)
    exhaustive = projection_controls(tiny, ([0, *values] for values in product(range(16), repeat=3)))
    larger = Lift(2, 3, 0x43, 0xb)
    rng = random.Random(60017)
    sample = [[0] + [rng.randrange(64) for _ in range(7)] for _ in range(256)]
    for r in range(1, 7):
        for _ in range(12):
            basis = []
            while len(basis) < r:
                x = rng.randrange(1, 64)
                if rank(basis + [x]) > len(basis):
                    basis.append(x)
            sample.append([0] * 8)
            for i in range(1, 8):
                for basis_value in basis:
                    if rng.randrange(2):
                        sample[-1][i] ^= basis_value
    sampled = projection_controls(larger, sample)
    witness = three_flat_fixture(Lift(2, 5, 1033, 37))
    # x^12+x^6+x^4+x+1; every inverse is checked by Lift before use.
    padded = three_flat_fixture(Lift(2, 6, 4179, 67))
    require(witness["actual_ambient_inverse_degree"] == 4, "059 degree changed")
    require(padded["actual_ambient_inverse_degree"] == 7, "padded degree mismatch")
    # Equal amplitudes on parallel codimension-two flats merge into one hyperplane.
    guard = Lift(3, 3, 0x211, 0xb)
    a0 = [(1 ^ (y & 1)) & (1 ^ ((y >> 1) & 1)) for y in range(8)]
    a1 = [(1 ^ (y & 1)) & ((y >> 1) & 1) for y in range(8)]
    g = [1 ^ a0[y] ^ a1[y] for y in range(8)]
    guard_degree = anf_degree(guard.inverse_word(g))
    false_bound = (guard.a - 1) * 2 + guard.b - 2
    require(guard_degree == 4 and guard_degree < false_bound,
            "dependent-amplitude counterexample disappeared")
    # A field-valued product is not a product of two binary-valued forms.
    e32 = Lift(2, 5, 1033, 37)
    gold = [e32.field.power(v, 3) for v in e32.embedding]
    gold_degree = anf_degree(e32.inverse_word(gold))
    require(gold_degree == 3 and gold_degree < 2 * e32.a + e32.b - 3,
            "field-valued-factor counterexample disappeared")
    print(json.dumps({"scope": "Finite actual ambient ANF controls; not a general proof or global optimum search",
                      "exhaustive_GF4_to_GF16": exhaustive,
                      "sampled_GF8_to_GF64": sampled,
                      "random_seed": 60017,
                      "three_flat_actual_lifts": [witness, padded],
                      "dependent_amplitude_guard": {"a": 3, "b": 3, "product_count": 2,
                          "each_flat_codimension": 2, "output_rank": rank(g),
                          "actual_inverse_degree": guard_degree,
                          "false_independence_free_bound": false_bound},
                      "field_valued_factor_guard": {"a": 2, "b": 5,
                          "seed": "Y^3 = Y * Y^2", "actual_inverse_degree": gold_degree,
                          "false_one_binary_product_bound": 6}}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
