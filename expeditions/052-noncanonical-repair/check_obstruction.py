#!/usr/bin/env python3
"""Exact finite controls for obstruction.md; standard library only.

The source relation is evaluated, not the recursive proof verifier. Generic
all-witness and all-proof conclusions use the written proofs, not enumeration.
"""
import json


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def masks(m):
    n = 1 << m
    low = []
    weights = [0] * (m + 1)
    for j in range(m):
        low.append(sum(1 << x for x in range(n) if not ((x >> j) & 1)))
    for x in range(n):
        weights[x.bit_count()] |= 1 << x
    return low, weights


def translated(word, shift, low):
    for j in range(len(low)):
        if (shift >> j) & 1:
            step = 1 << j
            word = ((word & low[j]) << step) | ((word >> step) & low[j])
    return word


def anf(word, low):
    for j, mask in enumerate(low):
        word ^= (word & mask) << (1 << j)
    return word


def degree(coefficients, weights):
    for d in range(len(weights) - 1, -1, -1):
        if coefficients & weights[d]:
            return d
    return 0  # upper-bound convention for the zero function


def padded(*literals):
    return tuple(literals) + (literals[-1],) * (3 - len(literals))


def literal(row, positive=True, shift=0):
    return row, shift, positive


def family(r, m):
    require(r >= 1 and m >= 3 * r, "bad family parameters")
    clauses = []
    for i in range(3 * r):
        for j in range(m):
            u, v = literal(i), literal(i, shift=1 << j)
            nu, nv = literal(i, False), literal(i, False, 1 << j)
            clauses.extend((padded(u, v), padded(nu, nv)) if i == j else
                           (padded(nu, v), padded(u, nv)))
    coordinate_count = len(clauses)
    next_row = 3 * r
    chains, products = [], []
    for group in range(3):
        previous = group * r
        for i in range(group * r + 1, (group + 1) * r):
            z = next_row
            next_row += 1
            clauses.extend((
                padded(literal(previous, False), literal(i, False), literal(z)),
                padded(literal(previous), literal(z, False)),
                padded(literal(i), literal(z, False)),
            ))
            chains.append((z, previous, i))
            previous = z
        products.append(previous)
    a, b, c = products
    y = next_row
    next_row += 1
    final_start = len(clauses)
    clauses.extend((
        padded(literal(y, False), literal(a)),
        padded(literal(y, False), literal(b, False), literal(c, False)),
        padded(literal(a, False), literal(b), literal(y)),
        padded(literal(a, False), literal(c), literal(y)),
    ))
    real_count = len(clauses)
    require(real_count == 6 * r * m + 9 * r - 5, "clause count")
    require(next_row == 6 * r - 2, "row count")
    type_bits = (real_count - 1).bit_length()
    types = 1 << type_bits
    while len(clauses) < types:
        clauses.append(padded(literal(0), literal(0, False), literal(0)))
    encoded = []
    for beta, clause in enumerate(clauses):
        encoded.append(tuple((shift | ((beta ^ row) << m), positive)
                             for row, shift, positive in clause))
    return {"r": r, "m": m, "b": type_bits, "J": types,
            "active_rows": next_row, "real_clauses": real_count,
            "coordinate_clauses": coordinate_count,
            "chains": chains, "products": products, "y": y,
            "final_start": final_start, "clauses": clauses,
            "encoded": encoded}


def failures(rows, beta, clause, m, low):
    full = (1 << (1 << m)) - 1
    satisfied = 0
    for offset, positive in clause:
        row = beta ^ (offset >> m)
        shift = offset & ((1 << m) - 1)
        value = translated(rows[row], shift, low)
        satisfied |= value if positive else value ^ full
    return satisfied ^ full


def assignment(f, phase, low):
    m, r = f["m"], f["r"]
    full = (1 << (1 << m)) - 1
    rows = [0] * f["J"]
    for i in range(3 * r):
        rows[i] = low[i] ^ full
        if (phase >> i) & 1:
            rows[i] ^= full
    for z, u, v in f["chains"]:
        rows[z] = rows[u] & rows[v]
    a, b, c = (rows[i] for i in f["products"])
    rows[f["y"]] = a & ((b & c) ^ full)
    return rows


def primitive_controls():
    gate_rows = []
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                for y in (0, 1):
                    clauses = (not y or a, not y or not b or not c,
                               not a or b or y, not a or c or y)
                    expected = y == (a & (1 ^ (b & c)))
                    require(all(clauses) == expected, "cubic gate graph")
                    gate_rows.append((a, b, c, y, clauses, expected))
    deleted = []
    for omitted in range(4):
        bad = [list(row[:4]) for row in gate_rows
               if all(row[4][i] for i in range(4) if i != omitted) and not row[5]]
        require(bool(bad), "gate clause unexpectedly redundant")
        deleted.append({"omitted_clause": omitted, "counterexamples": bad})
    and_rows = 0
    for u in (0, 1):
        for v in (0, 1):
            for z in (0, 1):
                accepted = (not u or not v or z) and (u or not z) and (v or not z)
                require(bool(accepted) == (z == (u & v)), "AND graph")
                and_rows += 1
    anf_checks = 0
    for m in range(4):
        low, _ = masks(m)
        for word in range(1 << (1 << m)):
            values = [(word >> x) & 1 for x in range(1 << m)]
            for j in range(m):
                for x in range(1 << m):
                    if (x >> j) & 1:
                        values[x] ^= values[x ^ (1 << j)]
            reference = sum(v << x for x, v in enumerate(values))
            require(anf(word, low) == reference, "bit ANF against list ANF")
            anf_checks += 1
    return {"cubic_gate_assignments": len(gate_rows), "and_gate_assignments": and_rows,
            "anf_reference_checks": anf_checks, "deleted_gate_clause_mutants": deleted}


def exhaustive_coordinate_controls():
    records = []
    for m in (3, 4):
        low, _ = masks(m)
        f = family(1, m)
        full = (1 << (1 << m)) - 1
        total = 0
        counts = []
        for i in range(3):
            accepted = []
            subset = range(2 * i * m, 2 * (i + 1) * m)
            for word in range(full + 1):
                rows = [0] * f["J"]
                rows[i] = word
                total += 1
                if all(failures(rows, beta, f["encoded"][beta], m, low) == 0
                       for beta in subset):
                    accepted.append(word)
            require(set(accepted) == {low[i], low[i] ^ full}, "coordinate phase classification")
            counts.append(len(accepted))
        records.append({"m": m, "all_boolean_words_per_coordinate": full + 1,
                        "coordinate_word_cases": total, "accepted_per_coordinate": counts})
    return records


def family_control(r, m, phases, exhaustive_phases):
    f = family(r, m)
    low, weights = masks(m)
    full = (1 << (1 << m)) - 1
    top = (1 << (3 * r)) - 1
    b_top = ((1 << r) - 1) << r
    totals = {"source_clause_seed_occurrences": 0, "address_checks": 0}
    probes = sorted({0, (1 << m) - 1, *(1 << j for j in range(m))})
    for beta, (clause, encoded) in enumerate(zip(f["clauses"], f["encoded"])):
        for (row, shift, positive), (offset, enc_positive) in zip(clause, encoded):
            require(positive == enc_positive, "literal sign")
            for alpha in probes:
                actual = (alpha | (beta << m)) ^ offset
                require(actual == ((alpha ^ shift) | (row << m)), "XOR source address")
                totals["address_checks"] += 1
    phase_records = []
    for phase in phases:
        rows = assignment(f, phase, low)
        p = list(rows)
        p[f["y"]] = rows[f["products"][0]]
        error = sum((a ^ b).bit_count() for a, b in zip(rows, p))
        wanted = 1 << (m - 3 * r)
        require(error == wanted, "source error count")
        w_anf = [anf(word, low) for word in rows[:f["active_rows"]]]
        p_anf = [anf(word, low) for word in p[:f["active_rows"]]]
        w_degrees = [degree(a, weights) for a in w_anf]
        p_degrees = [degree(a, weights) for a in p_anf]
        require(w_degrees[f["y"]] == 3 * r, "all-phase y degree")
        require(max(w_degrees) == 3 * r, "witness row degree upper bound")
        require(max(p_degrees) == r, "approximate row degree")
        w_top_rows = [i for i, a in enumerate(w_anf) if (a >> top) & 1]
        p_top_rows = [i for i, a in enumerate(p_anf) if (a >> b_top) & 1]
        require(w_top_rows == [f["y"]], "full source top coefficient has one type")
        require(p_top_rows == [f["products"][1]], "approximate top coefficient has one type")
        failed_types = []
        for beta, clause in enumerate(f["encoded"]):
            require(failures(rows, beta, clause, m, low) == 0, "constructed assignment not SAT")
            fp = failures(p, beta, clause, m, low)
            totals["source_clause_seed_occurrences"] += 2 * (1 << m)
            if fp:
                failed_types.append([beta, fp.bit_count()])
        require(failed_types == [[f["final_start"] + 1, wanted]], "approximation source failures")
        # Free padding is genuinely unconstrained, even if it has high degree.
        free_completion = list(rows)
        free_completion[f["active_rows"]] = 1
        require(all(failures(free_completion, beta, clause, m, low) == 0
                    for beta, clause in enumerate(f["encoded"])), "padding freedom")
        # Every dummy fiber has exactly one constructed error and odd y+p parity.
        errors = rows[f["y"]] ^ p[f["y"]]
        fiber_mask = (1 << (1 << (3 * r))) - 1
        for dummy in range(1 << (m - 3 * r)):
            fiber = (errors >> (dummy << (3 * r))) & fiber_mask
            require(fiber.bit_count() == 1, "dummy-fiber error")
        phase_records.append({"phase": phase, "error_sites": error,
                              "failed_clause_types": failed_types,
                              "witness_global_degree_zero_padding": 3 * r + f["b"],
                              "approximation_global_degree": r + f["b"]})
    # Removing all coordinate clauses admits an all-zero satisfying assignment.
    zero_rows = [0] * f["J"]
    require(all(failures(zero_rows, beta, f["encoded"][beta], m, low) == 0
                for beta in range(f["coordinate_clauses"], f["J"])), "zero mutant")
    require(any(failures(zero_rows, beta, f["encoded"][beta], m, low)
                for beta in range(f["coordinate_clauses"])), "zero satisfies original unexpectedly")
    return {"r": r, "m": m, "type_bits": f["b"], "types": f["J"],
            "active_rows": f["active_rows"], "real_clause_types": f["real_clauses"],
            "all_phase_vectors_exhausted": exhaustive_phases,
            "phase_count": len(phases), "phases": phase_records,
            "named_pair_distance_numerator": 1,
            "named_pair_distance_denominator": f["J"] * (1 << (3 * r)),
            "exact_Delta_interval": [r + f["b"], 3 * r - 1]
                if r + f["b"] < 3 * r else None,
            "coordinate_deletion_admits_zero_degree_SAT": True, **totals}


def main():
    fixtures = [
        (1, 3, list(range(8)), True),
        (1, 4, list(range(8)), True),
        (2, 6, list(range(64)), True),
        (2, 7, [0, 21, 63], False),
        (3, 9, [0, 1, 170, 511], False),
        (5, 15, [0, 1, (1 << 15) - 1], False),
    ]
    result = {
        "scope": "Exact structured-source controls; no recursive proof enumeration or Lean run",
        "randomness": "none",
        "primitive_controls": primitive_controls(),
        "coordinate_classification": exhaustive_coordinate_controls(),
        "families": [family_control(*fixture) for fixture in fixtures],
        "general_claim_basis": "Written phase, ANF-parity, and inherited all-proof rigidity arguments",
        "limitations": [
            "Only named finite phase vectors are enumerated; arbitrary phases use the written proof",
            "Exact Delta over all polynomials follows from the written parity lower bound, not polynomial enumeration",
            "Full-proof V_D is bounded by Expedition 051, not directly evaluated here",
            "Membership in a fixed machine-reduction image is not established",
            "No novelty, independent external acceptance, or complexity-class separation claim",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
