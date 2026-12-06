"""An exact end-to-end transfer of every signed term of the m=1 chain's B."""
import itertools
import json
import sys
from collections import Counter
from functools import cache

sys.dont_write_bytecode = True
from check_tower_paths import (Arithmetic, Geometry, add, all_tapes, chain_quotient,
                              euclidean_chunks, evaluate, linearized_value, multiply,
                              require, shift, subspace_polynomial, trim)
from check_transfer import WIDTH, WideEntry, dense_inputs


def run():
    m, k = 1, 7
    geom = Geometry(k, 1)
    f = Arithmetic(geom.field)
    b = (4*m).bit_length()
    h, J = m+b, 1 << b
    boundary = h+1
    span = k-geom.a
    require(span == boundary+1, "fixture needs one nontrivial top quotient digit")
    B, description = chain_quotient(m, f)
    root = shift(B, geom.theta, f)
    basis = tuple(1 << i for i in range(k))

    @cache
    def lin(l, u):
        master = subspace_polynomial(basis[:l], f)
        return subspace_polynomial(tuple(linearized_value(master, d, f) for d in basis[l:u]), f)

    @cache
    def digit(l, u, x):
        return linearized_value(lin(l, u), x, f)

    # Independent sparse numerator. A block (lo, hi, center) represents
    # S_hi(X-center)/S_lo(X-center); constants have no block.
    def literal(offset, one):
        options = [(1, ())] if one else []
        for i in range(m+1):
            p = (i << m) ^ (((1 << i)-1) << (m-i)) ^ offset
            normalizer = f.mul(lin(0, m-i)[0], f.inv(lin(0, h)[0]))
            options.append((normalizer, ((m-i, h, p),)))
        return options

    terms = Counter()
    unsimplified = 0

    def expand(selector, options):
        nonlocal unsimplified
        for selection in itertools.product(*options):
            blocks = [selector]
            constant = 1
            for c, factors in selection:
                constant = f.mul(constant, c)
                blocks.extend(factors)
            key = tuple(sorted(blocks))
            terms[key] ^= constant
            unsimplified += 1

    clauses = [[(0, 0, 0)]*3]
    for i in range(1, m+1):
        for bad in ((0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)):
            clauses.append(list(zip((0, 1 << (m-i), 0), (i, i, i-1), bad)))
    clauses += [[(0, 0, 0), (0, 0, 1), (0, 0, 0)]] * (J-len(clauses))
    for beta, factors in enumerate(clauses):
        options = [literal(alpha ^ ((beta ^ row) << m), 1^bad) for alpha, row, bad in factors]
        expand((m, boundary, beta << m), options)
    range_offset = 1 << h
    range_options = literal(range_offset, 0)
    expand((h, boundary, range_offset), [range_options, range_options])
    expand((h, boundary, range_offset), [range_options])
    terms = [(coef, blocks) for blocks, coef in terms.items() if coef]
    counters = Counter()

    @cache
    def entry(l, u, centers, carry, x):
        q = lin(l, u)
        if centers and (1 << (u-l)) > WIDTH:
            wide = wide_entry(l, u, centers, carry)
            Hx = evaluate(wide.H, x, f)
            inv = f.inv(Hx) if Hx else 0
            counters["wide_at_pole" if not Hx else "wide_off_pole"] += 1
            return tuple(wide.value(j, x, inv, int(Hx == 0)) for j in range(len(centers)+1))
        if not centers and (1 << (u-l)) > WIDTH:
            return (f.power(x, carry),)
        counters["small_entries"] += 1
        return tuple(evaluate(chunk, x, f) for chunk in small_entry(l, u, centers, carry))

    @cache
    def wide_entry(l, u, centers, carry):
        return WideEntry(f, lin(l, u), centers, carry)

    @cache
    def small_entry(l, u, centers, carry):
        return dense_inputs(f, lin(l, u), centers, carry)

    @cache
    def segments(blocks, path_sizes):
        cuts = sorted({0, boundary, *(v for v in path_sizes if v <= boundary),
                       *(edge for lo, hi, p in blocks for edge in (lo, hi))})
        return [(l, u, tuple(sorted(digit(0, l, p) for lo, hi, p in blocks if lo <= l and hi >= u)))
                for l, u in zip(cuts, cuts[1:])]

    draw_counts = Counter()
    exponent = sum(1 << j for j in range(0, f.bits, 4))

    @cache
    def mask_pair(z, draw):
        if not z:
            return 0, 1
        ze = f.power(z, exponent)
        for c in draw:
            v, tr = f.mul(c, ze), 0
            for _ in range(f.bits):
                tr ^= v
                v = f.square(v)
            require(tr in (0, 1), "absolute trace not binary")
            if tr:
                return f.inv(z), 0
        return 0, 1

    @cache
    def test_entry(l, u, centers, carry, x, draw):
        exact = entry(l, u, centers, carry, x)
        if not centers or (1 << (u-l)) <= WIDTH:
            return exact, False
        wide = wide_entry(l, u, centers, carry)
        den = evaluate(wide.H, x, f)
        inv, zero = mask_pair(den, draw)
        predicted = tuple(wide.value(j, x, inv, zero) for j in range(len(centers)+1))
        missed = bool(den and zero)
        require(predicted == exact or missed, "unexplained entry error")
        if not den:
            require(predicted == exact, "wrong removable value in damaged draw")
            draw_counts["zero_denominator_entries"] += 1
        else:
            draw_counts["observed_missed_nonzero_entries"] += missed
        return predicted, missed

    @cache
    def contracted(path, draw=None):
        # Work in the translated original digits S_j(X+theta). On a physical
        # block starting at r its argument gets the public offset S_r(theta).
        cuts = tuple(u for _, u, _ in path)
        def argument(l):
            lo, _, at = next(block for block in path if block[0] <= l < block[1])
            return digit(lo, l, at) ^ digit(0, l, geom.theta)
        top = argument(boundary)
        seen_miss = False
        pooled = [0]*(WIDTH+1)
        for coefficient, blocks in terms:
            state = [coefficient]
            for l, u, centers in segments(blocks, cuts):
                x = argument(l)
                out = [0]*(WIDTH+1)
                for i, val in enumerate(state):
                    if val:
                        if draw is None:
                            row = entry(l, u, centers, i, x)
                        else:
                            row, miss = test_entry(l, u, centers, i, x, draw)
                            seen_miss |= miss
                        for j, c in enumerate(row):
                            out[j] ^= f.mul(val, c)
                state = out
            for i, val in enumerate(state):
                pooled[i] ^= val
        # The lower-digit remainder of the SUM is zero on every independent
        # (including off-graph) slot, although individual terms may have residue.
        if draw is not None:
            return evaluate(pooled[1:3], top, f), seen_miss
        require(pooled[0] == 0, "pooled numerator not divisible at the chosen boundary")
        require(pooled[3:] == [0, 0], "numerator beyond honest cutoff")
        counters["nonzero_quadratic_top_carry"] += bool(pooled[2])
        counters["would_change_if_top_shift_omitted"] += evaluate(pooled, top, f) != evaluate(pooled[1:], top, f)
        return evaluate(pooled[1:], top, f)

    @cache
    def ref_poly(shape, frozen):
        if not shape:
            return tuple(root)
        q = geom.plans[shape[:-1]].qpolynomial()
        chunks = euclidean_chunks(ref_poly(shape[:-1], frozen[:-1]), q, f)
        y = frozen[-1]
        if shape[-1] == "C":
            return tuple(trim([evaluate(row, y, f) for row in chunks]))
        p = [0]
        for row in reversed(chunks):
            p = add(multiply(p, [y], f), row)
        return tuple(p)

    visits = Counter()
    seeds = range(1 << k)
    root_visits = {}
    named_seeds = (0, 1, 3, 11, 37)
    paths_for_sample = {}
    for path, tape in all_tapes(geom):
        for seed in seeds:
            state = geom.root(seed)
            l, u = 0, span
            blocks = []
            for mode, chunk in zip(path, tape):
                split = l + geom.plans[state.shape].low
                state, frozen = geom.descend(state, mode, chunk)
                if mode == "R":
                    blocks.append((split, u, frozen))
                    u = split
                else:
                    blocks.append((l, split, frozen))
                    l = split
            plan = geom.plans[path]
            for off in range(1 << plan.d) if plan.is_leaf else (0,):
                x = geom.point(state, off)
                got = contracted(tuple(sorted([*blocks, (l, u, x)])))
                require(got == evaluate(ref_poly(path, state.parameters), x, f), "transfer versus dense B node")
                visits[path or "root"] += 1
                if off == 0:
                    root_visits[path, tape, seed] = got
                    if seed in named_seeds:
                        paths_for_sample[path, tape, seed] = tuple(sorted([*blocks, (l, u, x)]))
    alias_counts = Counter()
    for (path, tape, seed), val in root_visits.items():
        if not geom.plans[path].is_leaf:
            require(val == root_visits[path+"R", tape+(0,), seed], "realized parent-copy disagreement")
            require(root_visits[path+"C", tape+(0,), seed] == root_visits[path+"R", tape+(1,), seed],
                    "realized column/row rectangle disagreement")
            alias_counts["parent_copy"] += 1
            alias_counts["row_column"] += 1
    require(all(counters[key] for key in ("wide_at_pole", "wide_off_pole", "small_entries",
                                          "nonzero_quadratic_top_carry", "would_change_if_top_shift_omitted")),
            "lack of discriminating cases")
    exact_path_count = contracted.cache_info().currsize

    def canonical_key(path, tape, seed):
        # Zero-offset reads, one fresh bit on R and none on C at a=1.
        if not path:
            return path, tape, seed
        if path[-1] == "C":
            return path[:-1]+"R", tape[:-1]+(1,), seed
        if tape[-1] == 0:
            return canonical_key(path[:-1], tape[:-1], seed)
        return path, tape, seed

    diagnostics = []
    draws = ((0, 0), (geom.theta, geom.theta+5), (1, 3, geom.theta+13),
             (geom.theta+17, 2*geom.theta+7, 0x3B17))
    for draw in draws:
        stored = {}
        observed = Counter()
        for key in paths_for_sample:
            physical = canonical_key(*key)
            if physical not in stored:
                value, missed = contracted(paths_for_sample[physical], draw)
                if physical[0] == "":
                    value &= (1 << k)-1  # F-fixing linear coefficient projection at the root.
                stored[physical] = value, missed
            val, missed = stored[physical]
            wrong = val != root_visits[key]
            require(not wrong or missed, "unexplained stored-word disagreement")
            observed["physical_reads"] += 1
            observed["incorrect_reads"] += wrong
            observed["charged_reads"] += missed
            if key != physical:
                observed["alias_reads"] += 1
                observed["wrong_alias_reads"] += wrong
        for (path, tape, seed) in paths_for_sample:
            if not geom.plans[path].is_leaf:
                require(canonical_key(path,tape,seed) == canonical_key(path+"R",tape+(0,),seed),
                        "damaged parent copy used a separate word")
                require(canonical_key(path+"C",tape+(0,),seed) == canonical_key(path+"R",tape+(1,),seed),
                        "damaged row/column overlap used a separate word")
        diagnostics.append({"coefficients": draw, "unique_physical_cells": len(stored), **observed})
    require(draw_counts["zero_denominator_entries"] and draw_counts["observed_missed_nonzero_entries"]
            and sum(d["wrong_alias_reads"] for d in diagnostics) > 0,
            "damaged control must exercise poles, misses and aliased faults")
    return {**description, "field_bits": k, "tower_bits": f.bits, "a": geom.a, "field_slack": k-h,
            "all_path_shapes_tags_and_leaf_offsets": True, "all_root_seeds": len(seeds),
            "alias_comparisons": dict(alias_counts),
            "signed_term_selections": unsimplified, "pooled_nonzero_terms": len(terms),
            "visits_by_shape": dict(sorted(visits.items())), "total_visits": sum(visits.values()),
            "unique_path_argument_tuples": exact_path_count,
            "bounded_mask_runs": {"named_seeds": named_seeds, "offset": 0, "spacing": 4,
                                  "draws": diagnostics, "counters_over_cached_entries": dict(draw_counts)},
            "counters_over_unique_cached_inputs": dict(counters)}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
