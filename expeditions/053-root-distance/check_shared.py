"""Test centered interpolation against the existing GF(128) physical clause verifier."""
import json
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "040-recursive-verifier"))
from clause_compiler import BitCircuit, FULL, PhysicalCNF, PUBLIC, SEEDS, permute_seed
from recursive_rs import honest_cells


def require(condition, message):
    if not condition:
        raise ValueError(message)


def mobius(bits):
    for index, high in enumerate(PUBLIC):
        bits ^= (bits << (1 << index)) & high
    return bits


@lru_cache(maxsize=None)
def truncate(bits, center, degree):
    translated = permute_seed(bits, center)
    coeff = mobius(translated)
    allowed = sum(1 << x for x in SEEDS if x.bit_count() <= degree)
    result = permute_seed(mobius(coeff & allowed), center)
    require((translated ^ permute_seed(result, center)) & allowed == 0, "interpolation")
    require(mobius(result) & (FULL ^ allowed) == 0, "absolute-coordinate degree")
    return result


def walsh(values):
    result = list(values)
    step = 1
    while step < len(result):
        for start in range(0, len(result), 2 * step):
            for i in range(start, start + step):
                a, b = result[i], result[i + step]
                result[i], result[i + step] = a + b, a - b
        step *= 2
    return result


def verify_weighted_centers():
    counts = [0] * 128
    for seed in SEEDS:
        for address in (seed, seed ^ 19, seed & 37, (seed & 66) | 5, 9):
            counts[address] += 1
    records = []
    for degree in (0, 1, 3, 5, 7):
        out = [int(y.bit_count() > degree) for y in SEEDS]
        products = [a*b for a,b in zip(walsh(counts), walsh(out))]
        scores = [sum(counts[y] * out[y ^ c] for y in SEEDS) for c in SEEDS]
        require(walsh(products) == [128*s for s in scores], "weighted convolution")
        require(sum(scores) == sum(counts)*sum(out), "first moment for arbitrary addresses")
        records.append({"degree": degree, "min_cost": min(scores), "max_cost": max(scores),
                        "cost_at_zero": scores[0], "first_best_center": scores.index(min(scores))})
    return records


def verify_recursive_fixture():
    circuit = BitCircuit().compile(no=False)
    layout = PhysicalCNF(circuit)
    proof = layout.pack_assignment(circuit.evaluate([x ^ 1 for x in SEEDS], honest_cells([0, 1])))
    require(layout.failures(proof) == 0, "honest physical assignment")
    # Translated wires have uniform addresses. The two clamped pin signs
    # together read each physical pin cell twice, including the repeated fibers.
    multiplicity = Counter(layout.read[abs(w)][0] for clause in layout.templates for w in clause)
    for wire in circuit.public:
        multiplicity[layout.read[wire][0]] += 2
    reads = sum(multiplicity.values())
    cases = []
    for degree, center in [(0, 0), (1, 83), (2, 0), (2, 83), (3, 83), (4, 0), (7, 0)]:
        approx = [truncate(bits, center, degree) for bits in proof]
        changed = [(a ^ b).bit_count() for a,b in zip(proof, approx)]
        charged = sum(multiplicity[tag] * n for tag,n in enumerate(changed))
        outside = sum(y.bit_count() > degree for y in SEEDS)
        actual = layout.failures(approx)
        require(actual <= charged <= reads * outside, "literal-to-clause accounting")
        require(max(changed) <= outside, "uniform row/cell cover")
        if degree in (0, 1):
            require(actual > 0, "expected real failures on low-degree control")
        if degree == 7:
            require(actual == charged == 0, "complete interpolation")
        cases.append({"degree": degree, "center": center, "outside_ball_sites": outside,
                      "changed_physical_rows": sum(n > 0 for n in changed),
                      "actual_failed_clause_seed_pairs": actual,
                      "changed_literal_seed_occurrences": charged, "tail_upper_pairs": reads * outside})
    return {"field_size": 128, "physical_rows": len(proof), "clauses_per_seed": layout.template_count,
            "literal_reads_per_seed": reads, "cases": cases}


if __name__ == "__main__":
    print(json.dumps({"weighted_read_control": verify_weighted_centers(),
                      "historical_040_yes_fixture": verify_recursive_fixture()},
                     indent=2, sort_keys=True))
