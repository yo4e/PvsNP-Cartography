"""Finite checks for the affine-chain relaxation and shared, clamped reads."""

import json


def check(condition, message):
    if not condition:
        raise ValueError(message)


def table_from_values(values):
    return sum(int(value) << index for index, value in enumerate(values))


def anf(table, dimension):
    coefficients = [(table >> index) & 1 for index in range(1 << dimension)]
    for bit in range(dimension):
        direction = 1 << bit
        for index in range(1 << dimension):
            if index & direction:
                coefficients[index] ^= coefficients[index ^ direction]
    return table_from_values(coefficients)


def degree(table, dimension):
    coefficients = anf(table, dimension)
    return max((index.bit_count() for index in range(1 << dimension)
                if coefficients >> index & 1), default=-1)


def difference(table, direction, size):
    return table_from_values(((table >> index) ^ (table >> (index ^ direction))) & 1
                             for index in range(size))


def chain_relaxation(dimension):
    size = 1 << dimension
    whole = (1 << size) - 1
    models = []
    for final in range(1 << size):
        if final.bit_count() % 2 == 0:
            continue
        rows = [final]
        for index in reversed(range(dimension)):
            rows.append(difference(rows[-1], 1 << index, size))
        rows.reverse()
        check(rows[0] == whole, "final row did not give the compulsory unit")
        models.append(rows)

    all_degrees = [degree(table, dimension) for table in range(1 << size)]
    minima = []
    for d in range(dimension + 1):
        candidates = [table for table, row_degree in enumerate(all_degrees)
                      if row_degree <= d]
        nearest = [min((table ^ p).bit_count() for p in candidates)
                   for table in range(1 << size)]
        best = min(sum(nearest[row] for row in rows) for rows in models)
        denominator = size * (1 << (4 * dimension).bit_length())
        expected = (1 << (dimension - d)) - 1
        check(best == expected, "wrong independent-row relaxation optimum")
        minima.append({"degree": d, "minimum_disagreements": best,
                       "full_source_sites": denominator})
    return {"alpha_dimension": dimension, "all_active_models": len(models),
            "relaxed_optima": minima}


def translate(table, center, size):
    return table_from_values((table >> (index ^ center)) & 1 for index in range(size))


def truncate(table, center, d, dimension):
    size = 1 << dimension
    translated = translate(table, center, size)
    allowed = sum(1 << index for index in range(size) if index.bit_count() <= d)
    result = translate(anf(anf(translated, dimension) & allowed, dimension), center, size)
    check(degree(result, dimension) <= d, "truncation exceeds degree")
    for index in range(size):
        if (index ^ center).bit_count() <= d:
            check(((result ^ table) >> index) & 1 == 0, "ball agreement failed")
    return result


def shared_system(dimension):
    size = 1 << dimension
    last = size - 1
    root = table_from_values((index.bit_count() % 2) ^ (index == last)
                             for index in range(size))
    first_gate = table_from_values((root >> (index & ~1)) & (root >> (index ^ 1)) & 1
                                   for index in range(size))
    second_gate = table_from_values((first_gate >> (index | 2)) & (root >> last) & 1
                                    for index in range(size))
    pin = table_from_values(index & 1 for index in range(size))
    # Each literal contains a (physical row, absolute address), and its sign.
    def gate_clauses(z, x, y):
        return [[(z, False), (x, True)], [(z, False), (y, True)],
                [(z, True), (x, False), (y, False)]]

    systems = []
    for index in range(size):
        first = gate_clauses((1, index), (0, index & ~1), (0, index ^ 1))
        second = gate_clauses((2, index), (1, index | 2), (0, last))
        systems.append(first + second + [[((3, index | 1), True)],
                                          [((3, index & ~1), False)]])
    return [root, first_gate, second_gate, pin], systems


def failures(rows, systems):
    return sum(not any(bool((rows[row] >> address) & 1) == positive
                       for (row, address), positive in clause)
               for clauses in systems for clause in clauses)


def clamp_controls(dimension):
    size = 1 << dimension
    rows, systems = shared_system(dimension)
    check(failures(rows, systems) == 0, "fixture requires a perfect starting proof")
    occurrences = sum(len(clause) for clause in systems[0])
    outcomes = []
    for d in range(dimension + 1):
        counts = []
        for center in range(size):
            truncated = [truncate(row, center, d, dimension) for row in rows]
            counts.append(failures(truncated, systems))
        omitted = sum(i.bit_count() > d for i in range(size))
        bound = occurrences * size * omitted
        check(sum(counts) <= bound, "shared or clamped expectation bound failed")
        outcomes.append({"degree": d, "all_centers_sum_of_failures": sum(counts),
                         "all_centers_sum_upper_bound": bound,
                         "best_center_failures": min(counts),
                         "worst_center_failures": max(counts)})
    check(any(row["worst_center_failures"] > 0 for row in outcomes),
          "shared control never produced a violation")

    top = size - 1
    singleton = 1 << top
    bad_centers = [c for c in range(size)
                   if not (truncate(singleton, c, dimension - 1, dimension) >> top & 1)]
    check(bad_centers == [0], "full clamp should concentrate failure at center zero")
    return {"seed_dimension": dimension, "physical_rows": len(rows),
            "actual_clauses_per_seed": len(systems[0]),
            "literal_occurrences_per_seed": occurrences, "shared_fixture": outcomes,
            "fully_clamped_mutant": {"degree": dimension - 1,
                                     "failing_centers": bad_centers,
                                     "failed_seeds_at_center_zero": size,
                                     "all_centers": size}}


if __name__ == "__main__":
    results = {"method": "deterministic exhaustive finite controls",
               "independent_row_chain": [chain_relaxation(m) for m in range(1, 4)],
               "shared_and_clamped": [clamp_controls(k) for k in (3, 4, 5)]}
    print(json.dumps(results, indent=2, sort_keys=True))
