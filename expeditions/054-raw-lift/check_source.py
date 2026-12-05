"""Finite checks for source-degree.md. Python 3, standard library only."""
import json


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def subsets(mask):
    part = mask
    while True:
        yield part
        if not part:
            return
        part = (part - 1) & mask


def alpha_anf(table, m):
    """Pack the Boolean ANF in the same mask order as its truth table."""
    for bit in range(m):
        high = sum(1 << point for point in range(1 << m) if point & (1 << bit))
        table ^= (table << (1 << bit)) & high
    return table


def active_rows(final, m):
    rows = [0] * (m + 1)
    rows[m] = final
    for i in range(m, 0, -1):
        shift = 1 << (i - 1)
        row = rows[i]
        rows[i - 1] = sum(
            (((row >> x) ^ (row >> (x ^ shift))) & 1) << x
            for x in range(1 << m)
        )
    return rows


def xor_rows(rows, indices):
    result = 0
    for index in indices:
        result ^= rows[index]
    return result


def study(m):
    per_row = 1 << m
    b = (4 * m).bit_length()
    all_types = 1 << b
    weights = [i.bit_count() for i in range(per_row)]
    # Transform every possible alpha truth table, independently of the rows.
    degrees = []
    for table in range(1 << per_row):
        coeff = alpha_anf(table, m)
        degrees.append(max((w for j, w in enumerate(weights) if coeff >> j & 1), default=-1))
    active = range(m + 1)
    faces = [list(subsets(i)) for i in active]
    R = max(i + i.bit_count() for i in active)
    active_solutions = []
    examined = 0
    for final in range(1 << per_row):
        if final.bit_count() % 2 == 0:
            continue
        rows = active_rows(final, m)
        require(rows[0] == (1 << per_row) - 1, "unit row")
        beta_coeff = [xor_rows(rows, face) for face in faces]
        require([degrees[v] for v in beta_coeff] == list(active), "forced beta coefficients")
        degree = max(i.bit_count() + degrees[v] for i, v in enumerate(beta_coeff))
        require(degree == R, "extension degree")
        require([xor_rows(beta_coeff, face) for face in faces] == rows, "active inversion")
        require(degrees[xor_rows(rows, active)] + b == m + b, "zero-padding degree")
        for i, summed in enumerate(beta_coeff):
            cube_size = 1 << i
            cube_mask = (1 << cube_size) - 1
            for start in range(0, per_row, cube_size):
                require(((summed >> start) & cube_mask).bit_count() % 2 == 1, "mixed parity")
        if m <= 2:
            active_solutions.append(sum(v << (j * per_row) for j, v in enumerate(rows)))
        examined += 1

    heights = [max(j.bit_count() for j in active if i & j == i) for i in active]
    for i in active:
        masks = [j for j in active if i & j == i]
        for j in active:
            value = sum(1 for mask in masks if mask & j == mask) % 2
            require(value == (i == j), "active point-indicator")
    result = {"m": m, "J": all_types, "R": R, "active_witnesses": examined}
    if not active_solutions:
        return result

    # Build each punctured Reed–Muller space by actual monomial evaluations.
    # This route to the candidate sets does not use the beta extension lemma.
    sites = [x | (i << m) for i in active for x in range(per_row)]
    monomials = [[] for _ in range(R + 1)]
    for mask in range(1 << (m + b)):
        weight = mask.bit_count()
        if weight <= R:
            monomials[weight].append(sum(
                1 << position for position, site in enumerate(sites) if mask & site == mask
            ))
    exact = []
    space = {0}
    for layer in monomials:
        for word in layer:
            if word not in space:
                space.update([value ^ word for value in space])
        exact.append(min((value ^ w).bit_count() for value in space for w in active_solutions))
    result["exact_disagreements_by_degree"] = exact
    for d in range(R + 1):
        lower = max((1 << (m - i) for i in active if i + i.bit_count() > d), default=0)
        upper = sum(1 << (m - i) for i in active if i + heights[i] > d)
        require(lower <= exact[d] <= upper, "bounds on joint minimum")
    require(exact[R] == 0, "zero-error threshold")
    maxima = [i for i in active if i + i.bit_count() == R]
    if len(maxima) == 1:
        require(exact[R - 1] == (1 << (m - maxima[0])), "positive-error endpoint")
    return result


if __name__ == "__main__":
    print(json.dumps([study(m) for m in range(1, 5)], indent=2))
