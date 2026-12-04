"""Exact controls for the prescribed nearest-witness count."""

import json
from fractions import Fraction
from math import comb, isqrt


def require(condition, message):
    if not condition:
        raise ValueError(message)


def bit_table(m, predicate):
    return sum(1 << alpha for alpha in range(1 << m) if predicate(alpha))


def candidate(m, t):
    rows = [0] * (m + 1)
    for i in range(t + 1):
        mask = (1 << i) - 1
        rows[i] = bit_table(m, lambda alpha: alpha & mask == mask)
    last_mask = (1 << (m - 1)) | ((1 << t) - 1)
    rows[m] = bit_table(m, lambda alpha: alpha & last_mask == last_mask)
    return rows


def global_degree(rows, m, b):
    coefficients = [0] * (1 << (m + b))
    for beta, row in enumerate(rows):
        for alpha in range(1 << m):
            coefficients[beta << m | alpha] = (row >> alpha) & 1
    for i in range(m + b):
        step = 1 << i
        for mask in range(len(coefficients)):
            if mask & step:
                coefficients[mask] ^= coefficients[mask ^ step]
    return max(mask.bit_count() for mask, value in enumerate(coefficients) if value)


def disagreement(left, right):
    return sum((x ^ y).bit_count() for x, y in zip(left, right))


def classified_final_rows(m, t):
    top = 1 << (m - 1)
    mask = (1 << t) - 1
    reservoir = [prefix for prefix in range(top) if prefix & mask == mask]
    final_rows = set()
    for anchor in reservoir:
        choices = {1 << (anchor | top)}
        for prefix in reservoir:
            if prefix != anchor:
                pair = (1 << prefix) | (1 << (prefix | top))
                choices |= {word | pair for word in choices}
        final_rows.update(choices)
    return final_rows


def exact_models(m):
    dim = 1 << m
    all_ones = (1 << dim) - 1
    low_masks = [bit_table(m, lambda x: not x & (1 << i)) for i in range(m)]
    for last in range(1 << dim):
        if last.bit_count() % 2 == 0:
            continue
        rows = [0] * m + [last]
        for i in reversed(range(m)):
            step = 1 << i
            half = (rows[i + 1] ^ (rows[i + 1] >> step)) & low_masks[i]
            rows[i] = half | (half << step)
        require(rows[0] == all_ones, "odd parity did not produce the pinned row")
        yield rows


def exhaustive(m):
    b = (4 * m).bit_length()
    candidates = [candidate(m, t) for t in range(m - 1)]
    best = [1 << (m + b)] * len(candidates)
    nearest = [set() for _ in candidates]
    model_count = 0
    for rows in exact_models(m):
        model_count += 1
        for t, q in enumerate(candidates):
            distance = disagreement(q, rows)
            if distance < best[t]:
                best[t] = distance
                nearest[t] = {rows[-1]}
            elif distance == best[t]:
                nearest[t].add(rows[-1])
    results = []
    for t, q in enumerate(candidates):
        reservoir_size = 1 << (m - t - 1)
        degree = global_degree(q, m, b)
        expected = classified_final_rows(m, t)
        require(nearest[t] == expected, "nearest-set classification failed")
        require(len(expected) == reservoir_size << (reservoir_size - 1), "count mismatch")
        require(best[t] == 3 * reservoir_size - 3, "distance mismatch")
        require(degree == t + b + 1, "candidate degree mismatch")
        require(model_count == 1 << ((1 << m) - 1), "incomplete enumeration")
        results.append({
            "m": m, "t": t, "type_bits": b, "source_addresses": 1 << (m + b),
            "all_active_models": model_count, "global_candidate_degree": degree,
            "nearest_count": len(expected), "nearest_distance": str(Fraction(best[t], 1 << (m + b))),
            "nearest_set_checked_exactly": True,
        })
    return results


def capacity(m, d):
    t = isqrt(m)
    b = (4 * m).bit_length()
    field_slack = 24
    k = m + b + field_slack
    reservoir_size = 1 << (m - t - 1)
    log_nearest = reservoir_size - 1 + (m - t - 1)
    log_available = k * sum(comb(k, i) for i in range(d + 1))
    return {
        "m": m, "t": t, "k": k, "illustrative_field_slack": field_slack, "proof_degree": d,
        "floor_log2_of_log2_nearest_count": log_nearest.bit_length() - 1,
        "floor_log2_of_log2_candidate_word_count": log_available.bit_length() - 1,
        "strict_counting_obstruction": log_available < log_nearest,
    }


def main():
    small = [row for m in (2, 3, 4) for row in exhaustive(m)]
    counts = [capacity(m, d) for m, d in ((64, 20), (256, 60), (1024, 256), (1024, 512))]
    require(any(x["strict_counting_obstruction"] for x in counts), "missing positive control")
    require(any(not x["strict_counting_obstruction"] for x in counts), "missing vacuous control")
    print(json.dumps({"active_models": small, "exact_capacity_comparisons": counts},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
