# Internal attack — approximate-source repair and the degree factor

December 3, 2026 JST. Role: skeptic. Shared model family and exchanged
findings with the authoring branches; this is not independent external
acceptance. Reviewed mathematical files: the new obstruction, the affine
derivative-chain control, and the source-symmetry note, with the specific
050/051 predecessor bounds they invoke. Novelty remains unknown.

## Verdict and exact scope

The three-product family supports the stated **template-class** result:
every satisfying witness has source degree at least 3r; the minimum
degree-d approximation error is exactly `2^(-3r)/J` for
`r+log2 J <= d < 3r`; and the inherited all-proof bound makes a uniform
polynomial-loss robust lift require `D>=3d-O(log k)` on its padded family.

The general `D=O(d+log k)` converse is not refuted. A degree factor three
or larger remains possible. An additional restriction to the exact image
of a specified machine reduction is also unresolved: syntax alone is not
a realization theorem. These are substantive limits, not presentation
qualifications to remove later.

The affine chain independently refutes unconditional exact repair to
`O(d+log k)` degree. It does not refute the desired positive-error lift.
The Horn/dual-Horn orbit quotient is a valid exact closed subcase.

## Attempts to break the main construction

### 1. Wrong cubic gate or a hidden degree-2r intermediate

For the proposed four-clause graph, split first on a and then on y.
If a=0, y=0. If a=1,y=0, the final two clauses force b=c=1.
If a=1,y=1, the second clause forbids b=c=1. Thus the graph is exactly
`y=a(1+bc)`, with no additional variable. Its highest term is abc,
not a quadratic term. The separate executable checks all 16 assignments
and gives a counterexample after deleting each individual clause.

Introducing a new bc row would change the approximation problem: that
row has degree 2r and may contribute much larger approximation error.
The direct four-clause graph deliberately avoids that change.

**Finding:** no defect found in the retained graph; the tempting
intermediate-row substitution is outside the claimed construction.

### 2. A hard selected witness does not control all witnesses

Every coordinate row satisfies derivatives in all m directions. Subtracting
its named alpha coordinate leaves a function with every first derivative
zero, hence one global constant phase. All AND rows and y are then forced.
The top 3r-coordinate coefficient of y is one for every phase vector.
No choice of free padding can change a restriction to the y type.

Deleting the coordinate constraints admits the all-zero satisfying
assignment, even though a chosen high-degree assignment might still be
described. The checker preserves this failed mutant.

**Finding:** all-witness coverage holds under the displayed equations;
isolated-witness hardness is not substituted for it.

### 3. Dummy coordinates might carry hidden phase freedom

If derivative equations were imposed only in the active directions,
coordinate phases could depend on the dummy coordinates. The actual
construction includes all m directions. The count is consequently
`6rm`, not merely `18r^2`, for the coordinate clause types.

The affine restriction/parity argument works on every dummy fiber and
keeps its normalization. Taking `m=q r ceil(log2(r+1))`, fixed q>=3,
puts d at `Theta(k/log k)`. This avoids relying solely on an example
whose required output degree is already near the universal degree cap k.

**Finding:** repaired at construction time; dummy constraints and their
polynomial costs are present.

### 4. Source row degree is not global assignment degree

Each type indicator has degree `b=log2 J`; the approximant's degree
bound is r+b, not r. With the displayed zero padding, the B-block
top alpha monomial occurs in precisely one type, certifying the global
degree r+b. Similarly the named satisfying witness has degree 3r+b.
The all-witness lower bound only claims `r_*>=3r`, leaving possible
padding improvements alone.

The finite cases r=1,2,3 have `r+b>=3r` and cannot instantiate the
exact-Delta interval. Their result records say null. The r=5,m=15
case has b=9 and the valid interval d=14. The asymptotic argument uses
large r where b=O(log r), not those small cases.

There is an explicit reason for this guard. At r=1,m=3,J=32, the four
active variable types occupy labels 0 through 3. Repeat their satisfying
values into all padding types according to the low two beta bits. The
resulting satisfying function has global degree five, while the named
zero-padded approximation has degree six and differs from its named
witness on 1/256 of the source. Hence the true `Delta_6=0` in that
small instance. The root's separately written `check_global_anf.py`
preserves this completion. A named pair's positive distance cannot be
reported as positive Delta outside the proved interval.

**Finding:** type cost, small-parameter guard, and minimum-versus-named
witness distinction are all retained.

### 5. Exact Delta must minimize over both p and w

For any satisfying w, fixing the y type and dummy coordinates leaves a
3r-bit function with odd parity. Every restricted polynomial p of degree
less than 3r has even parity. Hence w+p is nonzero on each active cube,
giving at least one disagreement on each dummy fiber. This lower bound
does not assume the named approximation, canonical phases or zero padding.
The displayed approximation attains it when d>=r+b. Thus both minima
in Delta have the required order.

**Finding:** no quantifier reversal found. The result does not extend the
equality past d>=3r or below r+b without another argument.

### 6. Arbitrary A roots, gates, and aliases

The main lower bound invokes 051's arbitrary-proof rounding and degree
rigidity, not its separate fixed-root lemma. Its premise is the all-source
degree bound `D<r_*`, here ensured by D<3r. No raw root is fixed or assumed
canonical; malformed recursive rows, dishonest gates and wrong pins are
included in the inherited objective. The root RS margin and public
compiler are unchanged.

**Finding:** the step is an all-proof lower bound conditional on the
already written 050/051 results. No new recursive verifier exhaustion or
formal acceptance is supplied by the source checker.

### 7. The tau branch and the sign of the logarithm

To infer the displayed logarithmic degree bound, the proposed upper
`C Delta_d` must be strictly below tau. This holds eventually for the
padded family and polynomial C, but is an explicit finite premise.
If D>=3r the rigidity premise need not hold; combining cases gives

    D >= 3r - max(0, log2(2 C kappa_A/(rho_A J))).

Dropping the max without additionally assuming its logarithm nonnegative
would assert a stronger bound than the argument proves. Integer rounding
may be added but is not needed for the asymptotic leading factor.

**Finding:** both branches and the strict budget condition are retained.

### 8. Why this cannot be sold as the full converse's refutation

The old degree-rigidity lower bound is at most `2^-D` in its useful range.
Every positive Delta_d is at least the old source threshold
`theta_d=2^(-u(d))/(3J)`. Therefore, once
`D>=u(d)+ceil(log2(3J))`, that lower bound alone lies below every positive
Delta_d. A free `O(d+log k)` constant can enter this range.

The explicit family forces the leading factor up to three. It does not
force it beyond every constant. General robust repair is still open.

**Finding:** genuine restricted obstruction; general refutation rejected.

## Companion branches checked

### Affine derivative chain

The recurrence `D_i f_i=f_(i-1)` implies
`D_1...D_i f_i=1`; every exact witness has degree at least m at its last
row. For a named truncated product candidate p_t, all high rows are zero,
and support doubling under derivatives yields the lower distance
`(2^-t-2^-m)/J` to every satisfying witness. The product witness attains it.
This proves a minimum over witnesses for this named candidate, and only
an upper bound on Delta_{t+b}; the note correctly makes that distinction.

For t of order sqrt(m), every exact witness has degree much greater than
any fixed multiple of d=t+b. No zero-failure repair of the proposed degree
is possible. Positive failure is nevertheless permitted by Issue #40.
If a prospective low-degree proof achieved its tiny target with an A
root that was itself an RS codeword, its restriction could not be a SAT
source witness; 051's fixed-root floor would contradict the target.
Thus this family requires an actually noncode A word, not just a different
admissible A polynomial. The fixed-root lemma covers both non-Boolean
restrictions and Boolean nonsatisfying restrictions, so no omitted range
case invalidates this conclusion.

### Source symmetry and closed subcases

Every alpha translation permutes the clauses of a fixed type. If SAT is
closed under AND or OR, the corresponding orbit operation stays in SAT
and is invariant under all alpha translations. Its result depends only
on beta, has degree at most b, and corresponds to the stated J-variable
quotient. The Horn forward-chaining algorithm is separately restricted
to a syntactically Horn quotient; closure alone is not advertised as an
efficient oracle for arbitrary quotient satisfiability.

The antiperiodic two-point relation has no invariant solution despite
being affine and majority-closed. It correctly kills an even-orbit
averaging argument, not every possible low-degree construction. The
affine chain supplies the distinct large-degree obstruction.

### Degree and counting ledger

The separate `degree-cost.md` retains the raw-versus-uniform clause
normalization, the strict tau premise and both D branches. Its dense
coefficient count is a length of a nondeterministic guess, not the time
to enumerate every possible list. The generic clause substitution bound
near 9d is explicitly an upper bound, not an asserted realized degree
or lower bound. Its q-dependent padded scaling leaves the imported
counting algorithm's unknown constants unevaluated. No issue was found
in those quantified uses; no matching degree-3d repair is supplied.

## Evidence boundary

`check_obstruction.py` uses explicit exceptions, exact integers and
deterministic data. It tests actual source clauses via encoded XOR offsets,
not merely the defining gate identities. Its bit-parallel masks cover all
alpha values in each named finite case. Its ANF primitive is compared with
a separate list-based transform on every Boolean function through three
bits. Normal and optimized runs are compared with the stored JSON.

These checks support the finite claims and the encoding. The general
claims rest on the written algebra and the named predecessor theorems.
No finite enumeration proves the asymptotic statement by itself, and
same-model agreement is not external validation. No new Lean, CI or
novelty acceptance is asserted here.
