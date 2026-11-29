#!/usr/bin/env python3
"""Bounded actual-field controls for the public-envelope geometric variant.

The general invariant is proved separately. These selected seeds and fresh
tapes are not an exhaustive check of arbitrary depth, all nodes, or soundness.
"""

import argparse
import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True

from recursive_geometry import (Geometry, affine_evaluate, affine_is_constant,
                                dot, independent_basis, member, require)


def tapes(shape, a):
    widths = [a if mode == "R" else a-1 for mode in shape]
    total = sum(widths)
    packed = {0, (1 << total)-1}
    packed.update(1 << i for i in range(total))
    packed.update(((1 << total)-1) ^ (1 << i) for i in range(total))
    packed.add(sum(1 << i for i in range(0, total, 2)))
    packed.add(sum(1 << i for i in range(1, total, 2)))
    output = []
    for value in sorted(packed):
        chunks = []
        for width in widths:
            chunks.append(value & ((1 << width)-1))
            value >>= width
        output.append(tuple(chunks))
    return output


def seeds(k):
    if k <= 8:
        return list(range(1 << k))
    mask = (1 << k)-1
    result = {0, mask, sum(1 << i for i in range(0, k, 2)),
              sum(1 << i for i in range(1, k, 2))}
    result.update(1 << i for i in range(k))
    result.update(mask ^ (1 << i) for i in range(k))
    for j in range(4):
        digest = hashlib.sha256(f"geometry-seed-{k}-{j}".encode()).digest()
        result.add(int.from_bytes(digest, "big") & mask)
    return sorted(result)


def descend_numeric(geometry, seed, shape, tape):
    state = geometry.root(seed)
    for mode, chunk in zip(shape, tape):
        state, _ = geometry.descend(state, mode, chunk)
    return state


def descend_affine(geometry, shape, tape):
    state = geometry.affine_root()
    for mode, chunk in zip(shape, tape):
        state, _ = geometry.affine_descend(state, mode, chunk)
    return state


def case_checks(k, a):
    geometry = Geometry(k, a)
    sample_seeds = seeds(k)
    counts = {"shape_tapes": 0, "numeric_nodes": 0, "point_comparisons": 0,
              "leaf_offset_comparisons": 0, "parent_aliases": 0,
              "rectangle_aliases": 0, "parameter_comparisons": 0,
              "anchor_difference_comparisons": 0, "unused_leaf_label_completions": 0}
    plan_rows = []
    for shape, plan in sorted(geometry.plans.items(), key=lambda item: (len(item[0]), item[0])):
        require(len(plan.envelope) <= k+1+a*shape.count("R"), "envelope budget violated")
        if not plan.is_leaf:
            require(len(independent_basis((*plan.envelope, *plan.auxiliary))) ==
                    len(plan.envelope)+a, "public auxiliary independence failed")
            require(len(plan.prefix[:plan.low]) == plan.low, "low prefix includes variable last")
        plan_rows.append({"shape": shape or "root", "dimension": plan.d,
                          "envelope_dimension": len(plan.envelope),
                          "auxiliary": list(plan.auxiliary), "leaf": plan.is_leaf})
        for tape in tapes(shape, a):
            counts["shape_tapes"] += 1
            symbolic = descend_affine(geometry, shape, tape)
            require(len(symbolic.basis) == plan.d, "symbolic dimension mismatch")
            require(all(affine_is_constant(x) for x in symbolic.basis[:-1]),
                    "nonconstant direction in public prefix")
            if plan.is_leaf:
                offsets = list(range(1 << plan.d))
                ell = plan.d-a
                require(0 <= ell <= a and ell <= len(plan.prefix), "leaf anchor cutoff")
            else:
                offsets = sorted({0, (1 << plan.d)-1, *(1 << i for i in range(plan.d))})
            point_maps = [geometry.affine_point(symbolic, offset) for offset in offsets]
            for seed in sample_seeds:
                state = descend_numeric(geometry, seed, shape, tape)
                counts["numeric_nodes"] += 1
                require(state.origin == affine_evaluate(symbolic.origin, seed), "origin not affine")
                require(state.basis == tuple(affine_evaluate(x, seed) for x in symbolic.basis),
                        "full basis does not match affine invariant")
                require(len(independent_basis((*state.basis, state.origin))) == plan.d+1,
                        "origin is not independent of full node basis")
                require(all(member(x, plan.envelope) for x in (*state.basis, state.origin)),
                        "actual node escapes public envelope")
                require(state.parameters == tuple(affine_evaluate(x, seed)
                                                  for x in symbolic.parameters),
                        "frozen parameter is not jointly affine")
                counts["parameter_comparisons"] += len(state.parameters)
                actual_points = []
                for offset, affine_point in zip(offsets, point_maps):
                    actual = geometry.point(state, offset)
                    require(actual == affine_evaluate(affine_point, seed),
                            "fixed-offset field point is not affine")
                    counts["point_comparisons"] += 1
                    actual_points.append(actual)
                if plan.is_leaf:
                    counts["leaf_offset_comparisons"] += len(offsets)
                    require(len(set(actual_points)) == 1 << plan.d, "leaf points collide")
                    leaf_aux = geometry.leaf_auxiliary(state)
                    require(len(independent_basis((*state.basis, state.origin, *leaf_aux))) == plan.d+1+a,
                            "unused source leaf auxiliary labels are invalid")
                    counts["unused_leaf_label_completions"] += 1
                    for anchor in range(1 << ell):
                        require(actual_points[anchor] ^ actual_points[0] == dot(plan.prefix[:ell], anchor),
                                "leaf anchor difference depends on node labels")
                        counts["anchor_difference_comparisons"] += 1
                else:
                    row, frozen_row = geometry.descend(state, "R", 0)
                    parent_point = geometry.point(state)
                    require(geometry.point(row) == parent_point, "parent-copy point alias failed")
                    require(frozen_row == plan.q(parent_point), "parent-copy ordinate alias failed")
                    counts["parent_aliases"] += 1
                    for chunk in range(1 << (a-1)):
                        column, eta = geometry.descend(state, "C", chunk)
                        row, ordinate = geometry.descend(state, "R", chunk | (1 << (a-1)))
                        require(geometry.point(row) == eta, "rectangle abscissa alias failed")
                        require(geometry.point(column) == ordinate == plan.q(parent_point),
                                "rectangle ordinate alias failed")
                        counts["rectangle_aliases"] += 1
    require(max(len(shape) for shape in geometry.plans) == geometry.h, "depth bound not attained")
    if (k, a) == (8, 3):
        require(geometry.base.modulus == 0x11B and geometry.tower == [{"base_bits": 8, "trace_one": 32}],
                "Expedition041 field presentation differs")
        require(geometry.plans[""].auxiliary == (512, 1024, 2048) and
                geometry.plans["R"].auxiliary == (4096, 8192, 16384),
                "Expedition041 row auxiliaries differ")
    if (k, a) == (12, 4):
        require(geometry.target_bits == 25 and geometry.field.bits == 48,
                "forced larger ambient-field control missing")
    return {"k": k, "a": a, "source_gap_scope": "algebra-only" if a == 1 else "fixed-a geometry",
            "base_modulus": hex(geometry.base.modulus), "ambient_bits": geometry.field.bits,
            "ambient_degree_over_base": geometry.field.bits//k,
            "target_bits": geometry.target_bits, "max_depth": geometry.h,
            "tower": geometry.tower, "seed_count": len(sample_seeds),
            "seed_scope": "complete root cube" if k <= 8 else "specified deterministic sample",
            "tape_scope": "zero/full, unit/complement-unit, alternating packed chunks",
            "shapes": plan_rows, "counts": counts}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    cases = [(6, 1), (8, 3), (10, 3), (12, 4), (15, 3), (17, 4), (21, 3), (33, 3)]
    rows = [case_checks(k, a) for k, a in cases]
    totals = {key: sum(row["counts"][key] for row in rows) for key in rows[0]["counts"]}
    result = {"status": "pass", "arithmetic": "actual binary fields and certified quadratic towers",
              "evidence_scope": "bounded implementation controls; no general proof or soundness inference",
              "cases": rows, "totals": totals}
    text = json.dumps(result, indent=2, sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
