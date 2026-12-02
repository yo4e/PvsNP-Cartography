# A fixed incorrect A root cannot be repaired by its continuation

Date: 2026-12-02 JST. Status: written, internally attacked deduction for the
specified public compiler; novelty-unknown. This is neither a lower bound on
the minimum over **all** A roots nor a refutation of Issue #40's general
converse. The finite control below is an algebraic source-shaped instance,
not a complete recursive Boolean compiler execution.

## 1. Fix the actual source predicates and degree margins

Use the structured Boolean source relation, field alignment and shared
queries of Expeditions 038, 049 and 050. Let `F=GF(2^k)`, `N=|F|`, let
`H0` be the assignment subspace, and write

    S=|H|=2|H0|,
    K_A=S,
    K_B=2^c_src S,
    N=2^s0 |H0|,  s0>=c_src+12.

The two RS codes have strict ordinary-degree cutoffs `K_A,K_B`. In the
notation of the source's equations (4)--(5), the outer residual is

    G_(A,B)(X)=Q_A(X)-Z_H(X)B(X),

where `Q_A` is the sum of the affine-selector clause terms and the
separate Boolean-range term. Source clause reads are fixed translations;
the range term reads `A(X+zeta)`. Source selector values on their selected
slices are nonzero scalars, not silently assumed to be one. This is the
normalization audited in Expedition 049.

Fix an **actual supplied A root** that is a polynomial of degree `<K_A`
and whose restriction to `H0` is not a satisfying Boolean assignment.
It may be the canonical interpolant of a nonsatisfying Boolean candidate,
but need not be canonical. The remaining proof cells, including every B
root, recursive auxiliary, gate and pin, are unrestricted unless a degree
condition is explicitly imposed later.

For every B-code polynomial P, `Q_A-Z_H P` is nonzero. Indeed, its
restriction to H equals `Q_A|H`, and the source selector/range identities
make this restriction zero exactly when `A|H0` is Boolean and satisfying.
This implication does not need the source instance itself to be NO.

The ordinary-degree margin holds even though A is nonsatisfying:

- every clause selector has degree `<S`, so its term has degree
  `<S+3K_A=4S`;
- the range selector has degree `S/2`, and its term has degree
  `<S/2+2K_A<3S`;
- `deg(Z_H P)<=S+K_B-1`.

Consequently the stated field slack makes every residual's degree `<N/4`.
For a canonical A of degree `<|H0|=S/2`, the sharper numerator bound
`deg Q_A<(5/2)S` holds, independently of whether the source assignment
satisfies its clauses. The Euclidean quotient construction is not needed
for the argument below.

For precise constants, let

    D_max=max(deg Q_A, S+K_B-1),
    g=1-D_max/N.

Here `D_max<N/4`, so `g>3/4`. The proof also works in an algebra-only
smaller-slack control with `D_max<N`, using its actual positive g.

## 2. Every continuation of this A has a failure floor

Let Pi be an arbitrary physical Boolean proof with that fixed A root.
All parent/rectangle aliases remain shared. Let `v_B:F->F` be its supplied
B word, and let P be a nearest codeword in `RS_B`. Write

    delta_B=dist_F(v_B,P),
    epsilon=V(Pi)/N.

`V` is the raw number of failed actual clause--seed occurrences, so epsilon
is a **sum** of clause failure probabilities. If there are M clauses, the
uniform-clause rejection probability is `epsilon/M`.

The correct outer field predicate on `(A,P)` rejects on at least g of
the field, by the nonzero-polynomial root bound. Replacing P by `v_B`
can change this predicate only where a B read disagrees. For the displayed
source residual there is one read, `B(z)`. More generally, if a variant has
`t_B` translated B-read occurrences, each preserves uniform seed measure,
and its rounded-codeword predicate retains the same lower rejection bound
g, a union bound gives

    epsilon_outer+t_B*delta_B>=g.                       (1)

This requires the actual translated read maps. A concentrated or
nonuniform query cannot silently be substituted into this coefficient.

The arbitrary-word B recursion estimate of Expedition 038 applies to
every supplied shared auxiliary proof:

    delta_B <= kappa_B * epsilon_RS,B,
    kappa_B=(2K_aB)^hB.

Here `aB=s0-c_src-1`, `K_aB=2^aB+3(1+c0)`, and c0 is the fixed
field-independent agreement constant used by Expedition 038. The maximum
depth hB is that of the actual fixed-rate B recursion.

Here `epsilon_RS,B` is the rejection probability of the original random
down verifier using the actual B tree. Enumerating all its fresh tapes in
the Boolean decision circuit can only increase the probability that some
predicate rejects.

To compare these correct field predicates with arbitrary supplied gates
and pins, let E be the set of public seeds where the correct combined
decision circuit rejects. At each seed in E either an ordinary
gate-equivalence/output clause fails or a supplied pin is wrong. The two
complementary clamp clauses charge each wrong pin cell twice. Therefore

    Pr(E) <= ordinary_failure_sum + pin_failure_sum/2
          <= epsilon.

It follows that both `epsilon_outer<=epsilon` and
`epsilon_RS,B<=epsilon`, even for deliberately dishonest gate and pin
rows. Substituting into (1) yields

    V(Pi)/N >= g/(1+t_B*kappa_B)
             > 3/[4*(1+t_B*kappa_B)].                 (2)

For the actual displayed outer residual, `t_B=1`. The factor is a union
bound over read occurrences; neither distinct-read independence nor an
efficient nearest-codeword algorithm is assumed.

This is an all-continuations statement for one fixed wrong A root. It is
stronger than observing that the Euclidean quotient has a nonzero
remainder. A noncanonical B, malformed recursive data, dishonest gates or
wrong pins cannot avoid (2) while keeping the same A root.

### Quantifier boundary

`V_D(x)` minimizes over A as well as all other degree-D rows. Equation (2)
does **not** bound that minimum. A different A root may encode a genuine
satisfying assignment, or may have a useful noncanonical approximation.
No lower bound on every full proof is inferred from this fixed-root result.
The mathematical decision it enables is narrower: a proposed robust
converse that keeps the canonical nonsatisfying `A_p` and repairs only B
or the verification auxiliaries cannot reach a raw failure budget below
(2). The A root must also be allowed to change.

## 3. Low-rank reciprocal: low Boolean degree, large RS distance

The common proposed repair sets

    B_rat(z)=Q_A(z)/Z_H(z)  for z outside H.

It cancels the outer residual off H. This observation is valid and must
not be dismissed using the degree of the **full-field** inverse function.

Because H is a binary linear subspace, `Z_H:F->F` is binary linear with
kernel H. Its image J has dimension

    a_A=k-log2 S=s0-1.

Define `inv_0:J->F` by inverse on nonzero elements and value zero at zero.
As a field-valued function of `a_A` binary coordinates it has degree at
most `a_A`. Thus the concrete full word

    B_rat(z)=Q_A(z)*inv_0(Z_H(z))                       (3)

has Boolean degree at most `deg_2 Q_A+a_A`, and is zero on H. For a
canonical degree-d source candidate the previously proved numerator bound
gives `deg_2 B_rat<=max(c_sel+3d,1+d)+a_A`. This is a safe sufficient
bound; no sharper same-polynomial product estimate is needed here.
The bound is on the raw B word, not on every Boolean gate of an inverse
implementation.

One cannot replace `a_A` by `a_A-1` merely by analogy with a subfield.
J need not be a field. On `J={0,1,u,1+u}`, the top ANF coefficient of
`inv_0` is `1+1/u+1/(1+u)`, which is generally nonzero.

Nevertheless B_rat is far from the B code. For every `P in RS_B`, each
off-H agreement of B_rat and P is a root of the nonzero polynomial
`Q_A-Z_H P`, so there are at most `D_max` such agreements. Arbitrary
choices for the B_rat values on H can add at most S agreements. Hence

    dist_F(B_rat,RS_B) >= 1-(D_max+S)/N
                        > 3/4-S/N.                   (4)

If desired take the maximum with zero when working in other parameter
regimes. The degree margin makes (4) positive in the actual 050 setting.
Equation (4) applies to **every** completion on H; the low Boolean degree
bound above concerns the particular zero completion (3).

Thus the obstruction to this repair is RS proximity and its shared
recursive checking, not a necessarily high-degree reciprocal. In the
source setting the B verifier must reject with probability at least the
right side of (4) divided by `kappa_B`, for every shared continuation.

## 4. Discriminating finite control and its limits

`check_fixed_root.py` uses `GF(16)` with modulus `X^4+X+1`, source
assignment domain `H0={0,1}`, `H={0,1,2,3}` and `zeta=2`. At each source
site it imposes the genuine unary clause `w(a)=1`, written as a repeated
three-literal positive clause. It retains the separate Boolean-range
selector term of the source formula. The satisfying assignment is all
ones; the canonical candidate is `A(X)=1+X`, whose restriction `(1,0)`
fails exactly one source clause.

The test enumerates **all 16^4 B-code polynomials of degree below 4**.
This is the source-shaped cutoff `K_B=S` with algebraic `c_src=0`; the
tiny field does not meet 050's large slack, so its actual integer
`D_max`, g and minimum residual rejection are reported. It compares the
canonical quotient with the reciprocal word, computes their exact ANF
degrees and exact distances to the whole finite B code, and checks
off-H cancellation, the root-count distance bound, and the rejection/
distance tradeoff. A bounded deterministic collection of arbitrary B
words is checked against its exact nearest codewords.

The experiment does not enumerate every field-valued B word, recursive
proof, gate tuple or pin tuple. It runs no recursive RS test and supplies
no Boolean clause count. Its purpose is to distinguish outer cancellation
from B-code proximity and to exercise the fixed-A polynomial argument;
the general shared-proof conclusion (2) depends on the written source
soundness and gate/pin charging above. Increasing this finite fixture is
not the next research target.

The recorded exact output gives the following counts, each out of 16
field seeds. The minimum B-code residual rejection is nine and attains
the integer root bound; the canonical quotient rejects at thirteen seeds.
The reciprocal reduces the outer failures to one but is nine symbols
away from its nearest B codeword. All 65,536 codewords and 261 bounded
arbitrary-word controls pass the stated checks. In particular, the
minimum `outer failures + nearest-codeword distance` over those controls
is nine. The inverse after Z_H has Boolean degree two on a rank-two image;
the numerator has degree two, the reciprocal word degree four, and the
canonical quotient degree one. These actual small-field degrees do not
claim that the reciprocal degree is asymptotically small for arbitrary
changing rate parameters.

## Dependencies and evidence boundary

- [BV14, Short PCPs with projection queries](https://eccc.weizmann.ac.il/report/2014/017/download/),
  Section 5, equations (4)--(5) and Claims 5.4--5.5: source residual and
  selector/range correctness. The deductions (2)--(4) are not attributed
  to the source as new source theorems.
- `../038-recursive-query-fibers/source-compiler.md`: strict root cutoffs,
  arbitrary-word recursive soundness, physical aliases, translated reads,
  enumeration and complementary pin charges.
- `../049-accepting-seed-degree/linearized-degree.md`: canonical
  interpolation and numerator degree, selector normalization, distinction
  between Boolean and ordinary degree.
- `../050-uniform-recursive-degree/full-degree-bridge.md` and companion
  geometry/leaf proofs: the fixed public compiler and actual failure
  objective used here.

No new Lean acceptance, external independent review, novelty promotion,
general robust converse or complexity separation is claimed.
