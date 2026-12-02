#!/usr/bin/env python3
"""Exact finite controls for the fixed-XOR source stability deduction.

Self-contained standard library; checks remain active under Python -O.
The written proof, not finite exhaustion, carries the arbitrary-size claim.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def degree(mask, n):
    coefficients = [(mask >> x) & 1 for x in range(1 << n)]
    for bit in range(n):
        for x in range(1 << n):
            if (x >> bit) & 1:
                coefficients[x] ^= coefficients[x ^ (1 << bit)]
    return max((x.bit_count() for x, value in enumerate(coefficients) if value),
               default=-1)


def degree_budget(d):
    return 0 if d == 0 else 3 * d - 2


def restricted_shift(mask, c, alpha_bits):
    return sum(((mask >> (alpha ^ c)) & 1) << alpha
               for alpha in range(1 << alpha_bits))


def fraction(value):
    return [value.numerator, value.denominator]


def exhaustive_templates():
    """Every p, source shift triple, sign triple, and split for n <= 3."""
    summaries = []
    total_triples = 0
    total_differences = 0
    for n in range(4):
        domain = 1 << n
        all_degrees = [degree(mask, n) for mask in range(1 << domain)]
        for alpha_bits in range(n + 1):
            alpha_count = 1 << alpha_bits
            full = (1 << alpha_count) - 1
            local_degrees = [degree(mask, alpha_bits)
                             for mask in range(1 << alpha_count)]
            triples = 0
            differences = 0
            nonzero = 0
            for p, actual_d in enumerate(all_degrees):
                d = max(0, actual_d)
                cap = min(degree_budget(d), alpha_bits)
                min_support = 1 << (alpha_bits - cap)
                options = [restricted_shift(p, c, alpha_bits) ^ (full if sign else 0)
                           for c in range(domain) for sign in range(2)]
                for f1 in options:
                    for f2 in options:
                        if d >= 1:
                            require(local_degrees[f1 ^ f2] <= d - 1,
                                    "same-p finite difference exceeded degree d-1")
                            differences += 1
                        first_product = f1 & f2
                        for f3 in options:
                            g = first_product & f3
                            require(g == (f1 & (full ^ f1 ^ f2) &
                                          (full ^ f1 ^ f3)),
                                    "Boolean product identity failed")
                            require(local_degrees[g] <= cap,
                                    "residual exceeded 3d-2/dimension bound")
                            if g:
                                require(g.bit_count() >= min_support,
                                        "nonzero residual violated minimum support")
                                nonzero += 1
                            triples += 1
            expected = (1 << domain) * (2 * domain) ** 3
            require(triples == expected, "exhaustive template coverage mismatch")
            summaries.append({"source_bits": n, "alpha_bits": alpha_bits,
                              "beta_bits": n - alpha_bits,
                              "polynomials": 1 << domain,
                              "shift_sign_triples": triples,
                              "nonzero_residuals": nonzero,
                              "finite_difference_pairs": differences})
            total_triples += triples
            total_differences += differences
    return {"splits": summaries, "total_shift_sign_triples": total_triples,
            "total_finite_difference_pairs": total_differences}


def sharp_residuals():
    records = []
    for d in range(1, 5):
        n = 3 * d
        m0 = (1 << d) - 1
        m1 = ((1 << (d - 1)) - 1) << d
        m2 = ((1 << (d - 1)) - 1) << (2 * d - 1)
        a = 1 << (3 * d - 2)
        b = 1 << (3 * d - 1)

        def mono(x, support):
            return int(x & support == support)

        p = sum((mono(x, m0) ^
                 (int(bool(x & a)) & (1 ^ mono(x, m1))) ^
                 (int(bool(x & b)) & (1 ^ mono(x, m2)))) << x
                for x in range(1 << n))
        g = (p & restricted_shift(p, a, n) & restricted_shift(p, b, n))
        monomial = sum(mono(x, m0 | m1 | m2) << x for x in range(1 << n))
        require(g == monomial, "sharp family residual is not its stated monomial")
        require(degree(p, n) == d, "sharp family source degree changed")
        require(degree(g, n) == 3 * d - 2, "sharp family residual degree changed")
        require(g.bit_count() == 4, "sharp family minimum support changed")
        records.append({"source_degree": d, "source_bits": n,
                        "residual_degree": degree(g, n),
                        "residual_support": g.bit_count(),
                        "domain_size": 1 << n,
                        "relative_support": fraction(Fraction(g.bit_count(), 1 << n))})
    return records


def evaluate_source(p, alpha_bits, beta_bits, clauses):
    by_beta = []
    for beta, clause in enumerate(clauses):
        bad = 0
        for alpha in range(1 << alpha_bits):
            site = alpha | (beta << alpha_bits)
            failure = 1
            for shift, sign in clause:
                failure &= ((p >> (site ^ shift)) & 1) ^ sign
            bad += failure
        by_beta.append(bad)
    require(len(by_beta) == 1 << beta_bits, "wrong number of beta clauses")
    return by_beta


def analyze_source(name, alpha_bits, beta_bits, clauses):
    n = alpha_bits + beta_bits
    domain = 1 << n
    alpha_count = 1 << alpha_bits
    beta_count = 1 << beta_bits
    all_masks = range(1 << domain)
    source_degrees = [max(0, degree(p, n)) for p in all_masks]
    failures = [evaluate_source(p, alpha_bits, beta_bits, clauses) for p in all_masks]
    satisfying = [p for p in all_masks if sum(failures[p]) == 0]
    require(satisfying, "named source unexpectedly unsatisfiable")
    incidence = [[0] * domain for _ in range(beta_count)]
    for beta, clause in enumerate(clauses):
        for alpha in range(alpha_count):
            for shift, _sign in clause:
                incidence[beta][(alpha | beta << alpha_bits) ^ shift] += 1
    mu_beta = [max(row) for row in incidence]
    mu = max(sum(row[v] for row in incidence) for v in range(domain))
    require(max(mu_beta) <= 3, "per-beta injection bound failed")
    require(mu <= 3 * beta_count, "global occurrence bound failed")
    pairs = 0
    nearest = []
    for p in all_masks:
        d = source_degrees[p]
        cap = min(degree_budget(d), alpha_bits)
        theta = Fraction(1, 3 * beta_count * (1 << cap))
        best = domain + 1
        for w in satisfying:
            errors = (p ^ w).bit_count()
            best = min(best, errors)
            bad_total = sum(failures[p])
            require(bad_total <= mu * errors, "global actual-incidence charge failed")
            for beta, bad in enumerate(failures[p]):
                require(bad <= mu_beta[beta] * errors, "per-beta error charge failed")
            if Fraction(errors, domain) < theta:
                require(bad_total == 0, "pairwise exactness threshold failed")
            if bad_total:
                minimum_errors = ((1 << (alpha_bits - cap)) + 2) // 3
                require(errors >= minimum_errors, "integer support threshold failed")
            pairs += 1
        nearest.append(best)
    minima = []
    for d in range(n + 1):
        delta = Fraction(min(nearest[p] for p in all_masks if source_degrees[p] <= d), domain)
        theta = Fraction(1, 3 * beta_count * (1 << min(degree_budget(d), alpha_bits)))
        require(delta == 0 or delta >= theta, "minimum over all witnesses has no gap")
        minima.append({"degree_cap": d, "Delta": fraction(delta),
                       "theta": fraction(theta)})
    return {"name": name, "alpha_bits": alpha_bits, "beta_bits": beta_bits,
            "source_sites": domain, "satisfying_assignments": len(satisfying),
            "checked_p_w_pairs": pairs, "max_per_beta_incidence": max(mu_beta),
            "max_global_incidence": mu, "minima": minima}


def named_sources():
    sources = []
    # Signs equal the required value for padded unit clauses.
    sources.append(analyze_source("one_site_unit", 0, 0, [[(0, 1)] * 3]))
    sources.append(analyze_source("beta_only_quadratic", 0, 2,
                                  [[(0, int(beta == 3))] * 3 for beta in range(4)]))
    sources.append(analyze_source("unique_beta_coordinate", 2, 1,
                                  [[(0, beta)] * 3 for beta in range(2)]))
    sources.append(analyze_source("unique_quadratic_beta_padding", 1, 2,
                                  [[(0, int(beta == 3))] * 3 for beta in range(4)]))
    sources.append(analyze_source("unused_source_row_many_witnesses", 2, 1,
                                  [[(beta << 2, 0)] * 3 for beta in range(2)]))
    sources.append(analyze_source("tautology_all_witnesses", 1, 1,
                                  [[(0, 0), (0, 1), (1, 0)] for _ in range(2)]))
    sources.append(analyze_source("shifted_three_literal_constraints", 2, 1,
                                  [[(0, 0), (1, 0), (4, 0)],
                                   [(0, 1), (2, 1), (4, 1)]]))
    return sources


def concentration_and_mutant():
    alpha_bits, beta_bits = 2, 2
    domain = 1 << (alpha_bits + beta_bits)
    p = (1 << domain) - 1
    w = p ^ ((1 << (1 << alpha_bits)) - 1)
    clauses = [[(beta << alpha_bits, 0)] * 3 for beta in range(1 << beta_bits)]
    errors = (p ^ w).bit_count()
    bad = sum(evaluate_source(p, alpha_bits, beta_bits, clauses))
    require(sum(evaluate_source(w, alpha_bits, beta_bits, clauses)) == 0,
            "concentration reference is not satisfying")
    require(bad == domain and errors == 1 << alpha_bits,
            "global beta concentration control changed")

    # Illegal mutant: all alpha values query the same site 0, not alpha XOR c.
    mutant_domain = 4
    mutant_p = (1 << mutant_domain) - 1  # Constant one, degree zero.
    mutant_w = mutant_p ^ 1             # Only the queried site is changed.
    def mutant_failures(word):
        return sum(((word >> 0) & 1) ** 3 for _alpha in range(mutant_domain))
    mutant_bad = mutant_failures(mutant_p)
    mutant_errors = (mutant_p ^ mutant_w).bit_count()
    require(mutant_failures(mutant_w) == 0, "mutant reference is not satisfying")
    require(degree(mutant_p, 2) == 0, "mutant guess is not constant")
    require(mutant_bad > 3 * mutant_errors, "mutant did not break incidence bound")
    require(Fraction(mutant_errors, mutant_domain) < Fraction(1, 3),
            "mutant did not break the proposed pairwise exactness threshold")
    freedom_clauses = [[(beta << 2, 0)] * 3 for beta in range(2)]
    complicated_reference = 1 << 7
    require(degree(complicated_reference, 3) == 3,
            "selected witness should have degree three")
    require(sum(evaluate_source(complicated_reference, 2, 1, freedom_clauses)) == 0,
            "selected complicated witness should be satisfying")
    require(sum(evaluate_source(0, 2, 1, freedom_clauses)) == 0,
            "a constant satisfying witness should remain available")
    return {
        "valid_global_concentration": {
            "source_sites": domain, "beta_count": 1 << beta_bits,
            "error_sites": errors, "failed_source_clauses": bad,
            "failure_to_error_count_ratio": fraction(Fraction(bad, errors)),
            "relative_source_error": fraction(Fraction(errors, domain))},
        "satisfying_witness_freedom": {
            "source_sites": 8, "selected_witness_degree": 3,
            "constant_zero_is_satisfying": True,
            "distance_to_selected_witness": [1, 8], "Delta_zero": [0, 1]},
        "invalid_collapsed_query": {
            "source_sites": mutant_domain, "guess_degree": 0,
            "error_sites": mutant_errors, "failed_clauses": mutant_bad,
            "claimed_per_beta_bound": 3 * mutant_errors,
            "error": fraction(Fraction(mutant_errors, mutant_domain)),
            "invalid_threshold": [1, 3], "rejected_as_non_translation": True}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {
        "schema": "051-source-stability-v1",
        "scope": "finite controls; arbitrary-size conclusions require the written proof",
        "exhaustive_templates": exhaustive_templates(),
        "sharp_same_polynomial_residuals": sharp_residuals(),
        "named_full_sources": named_sources(),
        "concentration_and_injectivity": concentration_and_mutant(),
        "status": "PASS"}
    serialized = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(serialized, encoding="utf-8")
    else:
        print(serialized, end="")


if __name__ == "__main__":
    main()
