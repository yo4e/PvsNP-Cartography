# Finite controls and what each program measures

All four programs are standard-library Python and use explicit exceptions;
their checks survive python -O. Random sampling is not used. The general
statements have separate written proofs. None of these programs evaluates
the complete recursive verifier or enumerates every shared proof tuple.

| Program | Mathematical quantity actually checked | Important boundary |
| --- | --- | --- |
| check_obstruction.py | Explicit XOR-addressed source clauses; coordinate phases; product/gate ANFs; named source errors and failures. | General all-witness parity and all-proof rounding are written deductions. |
| check_derivative_chain.py | Every active SAT model of m=1..4 and exact nearest-witness distances for named candidates. | Does not minimize over all low-degree candidates. |
| check_source_closure.py | Horn/dual-Horn polarity closure and exact four-clause graph countermodels. | The arbitrary-size orbit theorem is a written proof. |
| check_global_anf.py | Complete padded source ANF coefficients using an independent representation, with tiny truth-table crosschecks. | Larger cases are coefficient computations, not complete truth tables. |

## Main source family

The source checker examines all 16 final-graph and eight AND-graph assignments,
278 bit-ANF/list-ANF comparisons, and 197,376 coordinate-function cases across
the named 3/4-bit cubes. It checks 90 family/phase cases: all phases for
(r,m)=(1,3),(1,4),(2,6), and explicitly named phases at (2,7),(3,9),(5,15).
For each it evaluates every encoded clause on every alpha point using exact
bit words. It retains free padding in the denominator and separately changes
a free row to test its lack of constraints.

The r=5,m=15 case has J=512, d=14<3r=15, and distance 1/16777216.
Smaller fixtures with r+b>=3r carry no claimed positive-Delta interval.
Each deleted graph clause has a concrete false-model witness; deleting
coordinate forcing admits the constant-zero satisfying assignment.

## Affine derivative chain

For m=1..4 the final row has arbitrary odd parity and determines every
other active row. Enumerating all such rows exhausts 32,906 active SAT
models and 164,380 named candidate/model distances. Zero free padding
attains the minima; other padding errors cannot lower them. Actual signs,
type-address XORs, global degree and the single failing boundary clause
are checked. Orbit XOR destroys the forced-one unit.

## Independent global representation

A separate coefficient-set implementation multiplexes complete source
functions, including beta indicator degree and zero padding. Five tiny cases
are crosschecked against complete truth-table Mobius transforms. Two further
cases use exact coefficient algebra:

| r,m,b | Approximate degree | Distinguished SAT row degree | Certified Delta at that degree |
| --- | ---: | ---: | ---: |
| 5,15,9 | 14 | 15 | 2^-24 |
| 6,54,11 | 17 | 18 | 2^-29 |

The positive Delta values use the written all-candidate/all-witness theorem;
the program checks its named upper witnesses and symbolic premises. These
finite fixtures are NOT asserted to meet C Delta<tau for arbitrary unknown
agreement constants. The asymptotic degree-factor consequence has its own
parameter proof.

The original output label exact_delta was corrected after review exposed
the tiny r=1,m=3 padding counterexample. It now emits named pair distance in
every case, a theorem-based Delta field only inside the proved interval,
and null elsewhere. An explicit periodic satisfying completion of degree
five certifies Delta_6=0 in that counterexample.

## Closure controls

All 16 graph assignments, 196 Horn and 196 dual-Horn ordered model pairs,
and all eight ternary inputs of the opposite-bit relation are checked.
Explicit graph countermodels rule out AND, OR, majority and ternary-XOR
closure. The antiperiodic example refutes an invariant orbit solution;
it does not by itself refute the existence of a degree-b solution.

Execution commands, interpreter, source/output digests and immutable replay
are recorded separately in execution-evidence.md and its JSON records.
Counts describe coverage, not proximity to a complexity-class separation.
