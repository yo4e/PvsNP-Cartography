#!/usr/bin/env python3
"""Finite closure and graph controls; no full PCP is executed.

The general orbit-meet argument is in source-structure.md. This program
checks the precise polarity and supplies explicit closure countermodels.
Only the Python standard library is used; checks survive python -O.
"""
import itertools
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def graph_clauses(row):
    a, b, c, y = row
    return ((1-y) | a, (1-y) | (1-b) | (1-c),
            (1-a) | b | y, (1-a) | c | y)


def aggregate(rows, operation):
    if operation == 'and':
        return tuple(int(all(column)) for column in zip(*rows))
    if operation == 'or':
        return tuple(int(any(column)) for column in zip(*rows))
    if operation == 'majority':
        return tuple(int(sum(column) >= 2) for column in zip(*rows))
    return tuple(sum(column) % 2 for column in zip(*rows))


def main():
    graph_models = []
    for row in itertools.product((0, 1), repeat=4):
        a, b, c, y = row
        target = y == (a & (1-(b & c)))
        require(bool(all(graph_clauses(row))) == target,
                ('graph mismatch', row))
        if target:
            graph_models.append(row)

    failures = {}
    for operation in ('and', 'or', 'majority', 'xor3'):
        arity = 3 if operation in ('majority', 'xor3') else 2
        for rows in itertools.combinations_with_replacement(graph_models, arity):
            out = aggregate(rows, operation)
            if out not in graph_models:
                failures[operation] = {'inputs': rows, 'output': out}
                break
        require(operation in failures, ('missing closure countermodel', operation))

    horn_checks = 0
    dual_horn_checks = 0
    for signs in itertools.product((0, 1), repeat=3):
        # The failure indicator is product(value_i + sign_i), so sign 1
        # denotes a positive literal in the clause.
        models = [row for row in itertools.product((0, 1), repeat=3)
                  if not all(a ^ b for a, b in zip(row, signs))]
        for pair in itertools.product(models, repeat=2):
            if sum(signs) <= 1:
                require(aggregate(pair, 'and') in models, ('Horn failure', signs, pair))
                horn_checks += 1
            if sum(signs) >= 2:
                require(aggregate(pair, 'or') in models, ('dual Horn failure', signs, pair))
                dual_horn_checks += 1

    opposite_models = [(0, 1), (1, 0)]
    for triples in itertools.product(opposite_models, repeat=3):
        require(aggregate(triples, 'majority') in opposite_models,
                'opposite relation not majority closed')
        require(aggregate(triples, 'xor3') in opposite_models,
                'opposite relation not affine closed')
    orbit_meet = aggregate(opposite_models, 'and')
    orbit_join = aggregate(opposite_models, 'or')
    require(orbit_meet not in opposite_models and orbit_join not in opposite_models,
            'orbit shortcut unexpectedly worked')
    require((1 ^ 1) == 0, 'even orbit erases the forced unit row')

    # p_y=a should fail just the second graph clause at a=b=c=1.
    approximant_failures = []
    for a, b, c in itertools.product((0, 1), repeat=3):
        bad = [i for i, value in enumerate(graph_clauses((a, b, c, a))) if not value]
        require(bad == ([1] if a == b == c == 1 else []),
                ('wrong approximant failure', a, b, c, bad))
        if bad:
            approximant_failures.append({'abc': [a, b, c], 'zero_based_clauses': bad})

    result = {
        'scope': 'finite Boolean closure and four-clause graph; not a recursive-verifier run',
        'graph_rows_checked': 16,
        'graph_models': len(graph_models),
        'horn_ordered_model_pairs_checked': horn_checks,
        'dual_horn_ordered_model_pairs_checked': dual_horn_checks,
        'graph_closure_counterexamples': failures,
        'opposite_relation_models': opposite_models,
        'opposite_ternary_inputs_checked': 8,
        'invalid_orbit_meet': orbit_meet,
        'invalid_orbit_join': orbit_join,
        'forced_one_row_even_orbit_xor': 0,
        'approximant_failures': approximant_failures,
        'randomness': None,
        'passed': True,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
