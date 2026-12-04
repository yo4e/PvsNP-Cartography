"""Exact symbol-distance and affine-information-set controls over binary fields."""

import itertools
import json
from collections import Counter


MODULUS = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def multiply(left, right, k):
    result = 0
    while right:
        if right & 1:
            result ^= left
        right >>= 1
        left <<= 1
        if left & (1 << k):
            left ^= MODULUS[k]
    return result


def power(value, exponent, k):
    result = 1
    while exponent:
        if exponent & 1:
            result = multiply(result, value, k)
        value = multiply(value, value, k)
        exponent >>= 1
    return result


def anf_degree(values):
    coefficients = values.copy()
    size = len(values)
    require(size and not (size & (size - 1)), "ANF domain must be a cube")
    mask = 1
    while mask < size:
        for address in range(size):
            if address & mask:
                coefficients[address] ^= coefficients[address ^ mask]
        mask <<= 1
    return max((i.bit_count() for i, c in enumerate(coefficients) if c), default=-1)


def affine_basis(points, k):
    if len(points) != k + 1:
        return False
    span = {0}
    origin = points[0]
    for point in points[1:]:
        direction = point ^ origin
        span |= {x ^ direction for x in span}
    return len(span) == 1 << k


def fits_on_complement(rows, values, ignored):
    """Solve a shared binary evaluation matrix with field symbols as right sides."""
    pivots = {}
    for address, (row, value) in enumerate(zip(rows, values)):
        if address in ignored:
            continue
        while row:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = (row, value)
                break
            previous_row, previous_value = pivots[pivot]
            row ^= previous_row
            value ^= previous_value
        if row == 0 and value:
            return False
    return True


def exact_endpoint(k):
    size = 1 << k
    degree = k - 2
    powers = range(size)
    masks = [mask for mask in powers if mask.bit_count() <= degree]
    rows = [sum(1 << i for i, mask in enumerate(masks) if x & mask == mask)
            for x in powers]
    target = [power(x, size // 2 - 1, k) for x in powers]
    require(anf_degree(target) == k - 1, "target degree")
    inverse = [power(x, size - 2, k) for x in powers]
    require(inverse == [multiply(y, y, k) for y in target], "inverse relation")

    tried = Counter()
    feasible = Counter()
    for h in range(k + 2):
        for points in itertools.combinations(powers, h):
            tried[h] += 1
            fits = fits_on_complement(rows, target, set(points))
            require(fits == affine_basis(points, k), "minimum support classification")
            if fits:
                feasible[h] += 1
    require(min(feasible) == k + 1, "endpoint distance")
    return {"k": k, "K": size // 2, "candidate_degree": degree,
            "target_exponent": size // 2 - 1, "tried_by_allowed_errors": dict(tried),
            "feasible_by_allowed_errors": dict(feasible), "minimum_symbol_errors": min(feasible)}


def ordered_spaces(k, dimension):
    """One affine-coordinate ordering per distinct linear subspace."""
    spaces = {}
    for basis in itertools.combinations(range(1, 1 << k), dimension):
        ordered = [0]
        for direction in basis:
            if direction in ordered:
                break
            ordered += [x ^ direction for x in ordered]
        if len(ordered) == 1 << dimension:
            spaces.setdefault(tuple(sorted(ordered)), ordered)
    return spaces.values()


def information_sets(k, s):
    size = 1 << k
    cutoff = 1 << s
    addresses = range(size)
    monomials = [[power(x, exponent, k) for x in addresses] for exponent in range(cutoff)]
    dense = []
    for x in addresses:
        value = 0
        for exponent in range(cutoff):
            value ^= multiply((3 * exponent + 1) % size, monomials[exponent][x], k)
        dense.append(value)
    targets = monomials + [dense]
    degrees = [anf_degree(values) for values in targets]
    require(degrees[:-1] == [e.bit_count() for e in range(cutoff)], "field exponents")
    number_spaces = 0
    number_flats = 0
    for ordered in ordered_spaces(k, s):
        number_spaces += 1
        seen = set()
        for offset in addresses:
            if offset in seen:
                continue
            points = [offset ^ element for element in ordered]
            seen.update(points)
            number_flats += 1
            for values, degree in zip(targets, degrees):
                require(anf_degree([values[x] for x in points]) == degree, "flat changed degree")
    return {"k": k, "s": s, "named_targets": len(targets), "linear_spaces": number_spaces,
            "affine_information_sets": number_flats, "degree_comparisons": number_flats * len(targets)}


def noncode_examples(k):
    size = 1 << k
    cases = 0
    for d in range(1, k + 1):
        mask = (1 << d) - 1
        for translate in range(1 << d):
            word = [int(x & mask == translate) for x in range(size)]
            require(anf_degree(word) == d, "flat degree")
            require(sum(word) == size >> d, "attained distance to zero")
            require(0 < sum(word) < size - size // 2 + 1, "not below RS minimum weight")
            cases += 1
    return {"k": k, "coordinate_flat_indicators": cases}


def main():
    for k in MODULUS:
        size = 1 << k
        require(all(power(x, size - 1, k) == 1 for x in range(1, size)), "invalid field arithmetic")
    report = {
        "scope": "finite field symbol checks; all listed error subsets, not full recursive proof tuples",
        "half_rate_endpoints": [exact_endpoint(k) for k in (2, 3, 4)],
        "degree_on_all_flats_for_named_targets": [information_sets(4, 3), information_sets(5, 3)],
        "noncode_floor_witnesses": [noncode_examples(k) for k in MODULUS],
    }
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
