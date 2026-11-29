# Discriminating finite controls

The general proofs are in recursive-geometry.md, leaf-predicate.md and
full-degree-bridge.md. The three archived suites test implementations and
failure modes, not arbitrary-depth soundness or complexity consequences.
All validation uses explicit `require` checks, retained by `python3 -O`.

## Actual fields and recursive geometry

`check_recursive_geometry.py` constructs certified finite fields and public
envelopes for eight parameter pairs, including mixed C-before-R paths,
depth five, and a fourfold ambient extension at k12,a4. Only k6 and k8
use complete seed cubes. Larger dimensions use deterministic samples;
every case uses a stated set of fresh tapes, not all tapes. The JSON
records each scope and every public shape plan.

It checks 95,196 actual nodes, 3,405,796 symbolic/numeric field points,
300,492 frozen parameters, 31,836 parent aliases, 141,624 rectangle aliases,
321,264 fixed leaf anchor differences, and 63,360 unused leaf-label
completions. Of the point comparisons, 3,068,032 cover every offset of a
tested leaf. The historical GF(256)/GF(65536) presentation and auxiliaries
agree exactly with Expedition 041. A larger field is a sufficient budget
for this construction, not evidence that every smaller-field method fails.

## Independent q-adic expansions and direct ANFs

`check_recursive_degree.py` treats k6,a1 as an **algebra-only** complete
cube. It never invokes source soundness at a=1. All 32 root monomials
below the strict ordinary cutoff 32, all 25 shape/fresh-tape combinations,
all 64 seeds and every terminal offset are included.

The numeric route repeatedly divides by the actual monic q, reconstructs
the polynomial and freezes actual parameters. The symbolic route instead
uses descending elimination in the monic basis X^i q(X)^j and retains all
previous parameters formally. They agree in 155,648 scalar evaluations;
51,200 numeric cutoff checks pass. Direct Möbius transforms of 2,432
vector-valued seed rows verify the degree bound and root equality.

These algebraic routes share field arithmetic, q plans and numeric
geometry descent. Their agreement does not independently certify those
shared components. The separate geometry proof/checker, physical aliases,
and historical fixture controls address them. An internal reviewer read
the root checker and replayed it successfully; this remains same-model
review, not external acceptance.

### A legal failure of arbitrary auxiliary selection

At k8,a3, use the normal fixed root auxiliaries. The first-R parent label
contains the four high original seed bits. At that parent choose

    c0'=4096 XOR z4*z5*z6*z7, c1'=8192, c2'=16384.

The tweak lies inside the existing envelope and preserves the auxiliary
coset and joint independence. It is constant within each parent node.
Along RR with fresh chunks (0,4), the honest extension of the linear
root polynomial T(X)=X+theta has row value

    theta XOR 4096 XOR (z0+2z1+4z2) XOR z4*z5*z6*z7.

All 256 seed cases verify its degree 4, versus degree 1 for fixed auxiliaries.
Both low vanishers remain fixed. This is an actual source-legal obstruction
to arbitrary basis selection; it is not a counterexample to the common
public-envelope construction.

## Exact leaf semantics and every intermediate bit gate

`check_leaf_predicate.py` independently implements GF(4), exhaustively
checks 6,144 arbitrary words/point orderings against direct polynomial
membership and two interpolation predicates, and retains a duplicate-
abscissa failure demonstrating why distinctness is needed.

In Expedition 041's shared k8,a3 RR fixture, all 114,688 new coefficient
entries equal direct Lagrange weights. All 3,328 predicate comparisons
agree, including 2,048 rejected single-cell corruptions. For one target
residual, all 40,453 gates are evaluated on the complete 256-seed cube.
Root powers 1,3,8,31 give honest gate peaks 4,5,4,8, respectively: each
attains r+3. Coefficient gates peak at 3 and final zero comparisons are
constant. The fixed topology is independent of the honest witness.

The finite gate/clause counts concern one deliberately literal residual
block, not a full compiled instance. They do not supply a new numerical
gamma or permit reuse of an old clause count M. Exact run commands,
hashes and immutable replay results are recorded in execution-evidence.md.
