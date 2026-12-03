# A factor-three degree cost for a uniform approximate-source lift

December 3, 2026 JST, approved nightly session. Research roles: explorer
and skeptic. The root branch proposed the final cubic gate; the skeptical
branch supplied the translation constraints, padding, complete quantifiers,
and finite controls. This is exchanged, same-model work, not independent
external review. Status: written scoped deduction; novelty-unknown.

## 1. Scope and question

Fix the full shared-proof compiler of Expedition 050 and its hypotheses,
including the constant field margin, public recursive geometry, exact leaf
predicate, and actual gate/pin clauses. The source interface is the class
of Boolean 3CNFs on `H0=F2^m x F2^b`, with one clause at each `(alpha,beta)`
and reads `(alpha,beta) XOR S_i(beta)` and signs depending only on beta.
The number of types is `J=2^b=poly(k)`, where `k=m+b+s0` and `s0` is the
fixed field margin from 050.

This is precisely the **syntactic structured-source interface** of BV14
Theorem 2.2, which was reopened at its printed pp. 6--7. The paper provides
a machine-to-source reduction; it does not state that every formula with
this syntax is in the image of one fixed reduction. We prove the result
for the explicit template family below. We do not claim that these are
the outputs of that particular machine reduction. Consequently the result
constrains a converse uniform over this source interface; an image-only
converse would require a further realization argument.

Primary source: [Ben-Sasson--Viola, TR14-017](https://eccc.weizmann.ac.il/report/2014/017/download/).
The family and the deductions below are separately supplied here.

Use the existing meanings

    Delta_d = min_{w in SAT, deg p<=d} dist_H0(p,w),
    V_D = min_{all shared raw/gate/pin tuples of degree<=D} V(Pi).

`V/N` is the sum of actual clause-failure probabilities; it is not the
uniform-clause average `V/(MN)`. We investigate the proposed bound

    V_D/N <= C(k) Delta_d

with polynomial `C`. The result forces its leading degree factor to be
at least three on this family. It does **not** rule out every
`D=O(d+log k)` bound.

## 2. A public structured family with all satisfying witnesses controlled

Choose integers `r>=1` and `m>=3r`. The first `3r` alpha coordinates are
active; the remaining coordinates are dummy coordinates that still belong
to the full assignment domain. Introduce the following active variable
rows, each a function on all `F2^m`:

* `c_0,...,c_(3r-1)`;
* for each of the three disjoint r-coordinate blocks, a binary AND chain
  computing that block's product, with `r-1` new rows;
* one final row `y`.

There are `6r-2` active rows. Denote the three products by `a,b,c`.
The same symbol b in the type-bit count is unrelated to the product named
`b`; in displayed Boolean identities the latter is a row value.

### Coordinate constraints

For every active index `i<3r` and every `j<m`, require

    c_i(alpha)+c_i(alpha+e_j) = 1 if i=j, and 0 otherwise.

Each equation is two width-two clauses. For equality use
`(not u or v) AND (u or not v)`; for inequality use
`(u or v) AND (not u or not v)`. Repeating one literal pads each clause
to width three without changing its meaning.

Every solution necessarily has

    c_i(alpha)=alpha_i+epsilon_i,  epsilon_i in F2.       (1)

Indeed `c_i(alpha)+alpha_i` has zero derivative in **every** coordinate
direction; walking along cube edges makes it constant. The equations in
dummy directions are retained. Conversely every choice of the `3r` phases
epsilon satisfies these constraints.

### AND rows and the cubic final gate

An AND equation `z=u v` is imposed by

    (not u or not v or z), (u or not z), (v or not z).

The chains force

    a=product_{i<r}(alpha_i+epsilon_i),
    b=product_{r<=i<2r}(alpha_i+epsilon_i),
    c=product_{2r<=i<3r}(alpha_i+epsilon_i).

The final gate is imposed directly by four clauses:

    (not y or a),
    (not y or not b or not c),
    (not a or b or y),
    (not a or c or y).                                  (2)

These are equivalent on Boolean values to

    y=a AND (NOT b OR NOT c)=a+a b c.                   (3)

For `a=0`, the first clause forces `y=0`. For `a=1,y=0`, the last
two clauses force `b=c=1`; for `a=1,y=1`, the second clause forbids
`b=c=1`. These are exactly (3). No extra row for `bc` is introduced:
that would introduce a degree-2r intermediate which the approximation
would also need to account for.

### Counts, type labels, and padding

The number of non-padding clause types is

    L = 6rm + 9(r-1) + 4 = 6rm+9r-5.

Take `b=ceil(log2 L)` and `J=2^b`. Assign distinct row labels
`gamma<6r-2` to active variables and distinct clause labels `beta<L`
to the above clauses. These two sets of labels need not be disjoint;
variable and clause labels have different roles. Remaining clauses are
tautologies, and the remaining variable rows are free padding.

A read of variable row gamma at `alpha+s` is represented by

    S_i(beta)=(s,beta XOR gamma).

Then `(alpha,beta) XOR S_i(beta)=(alpha+s,gamma)`, exactly as required.
Signs and shifts are public lookup tables of polynomial size. Each map
in alpha is injective; no isolated alpha pin or non-XOR address is used.
The construction has polynomial public description and preparation cost
in m. The assignment and proof truth tables remain exponential.

Equations (1)--(3) classify **all active parts of all satisfying
assignments**: arbitrary coordinate phases, then forced AND and y rows.
All free padding rows may be arbitrary Boolean functions. The formula
is satisfiable for every phase choice and every padding completion.

## 3. Exact approximate-source distance and all-witness degree

For every satisfying assignment, the y row in (3) has ANF coefficient
one on the monomial containing all `3r` active coordinates. The lower
degree term a cannot cancel it. Hence

    r_* := min_{w in SAT} deg_2 w >= 3r.                (4)

This uses an affine restriction to the y type. Free padding cannot
reduce the restricted degree, and no preferred phase vector is assumed.

Now choose any phase vector, set all free padding rows to zero, and
form p by retaining every active row except replacing y by a. Every
retained coordinate/AND row has degree at most r in alpha. The type
indicator has degree at most b, so the single global source polynomial
has

    deg_2 p <= r+b.                                    (5)

This explicitly pays the type-index degree. Rowwise degree r alone is
not the degree used by Delta_d.

The difference from the satisfying assignment is confined to the y row
and is exactly `abc`. It is one at one active-coordinate setting and at
every dummy-coordinate setting. Therefore

    dist_H0(p,w) = 2^(-3r)/J.                           (6)

In fact p fails only the second final-gate clause in (2), at the same
active setting. Thus its raw source failure count is exactly
`2^(m-3r)`, and its uniform source-clause failure is also (6). This is a
source calculation, not a computation of the recursive V_D objective.

For the matching lower bound, let w be **any** satisfying assignment
and p be **any** global polynomial of degree `d<3r`. Restrict to the y
row and fix any values of the dummy coordinates. On the remaining 3r
cube, w_y+p has top ANF coefficient one. Equivalently, its XOR sum on
that entire cube is one. It must therefore disagree at least once on
each dummy fiber. Counting all `2^(m-3r)` fibers gives the lower bound
in (6), irrespective of errors on other rows. Together with (5),

    Delta_d = 2^(-3r)/J  whenever r+b <= d < 3r.         (7)

The interval is nonempty for all sufficiently large r under the
polynomial choices of m below. For `d<r+b` we retain the lower bound
but do not assert equality; for `d>=3r` this argument gives no exact
approximation profile.

## 4. Consequence for ALL shared proofs of the actual compiler

Apply the exact 050 compiler to this structured formula. Its polynomial
type count is admitted by the selector and query construction. Put

    N=2^k, k=m+b+s0, rho_A=1-K_A/N>0,
    kappa_A=(2 K_(a_A))^(h_A),
    tau=3/[4(1+t_A kappa_A+t_B kappa_B)].

The field-rate exponents and s0 are fixed constants. Thus kappa_A and
tau^{-1} are polynomial in k, with the actual compiler constants.
Expedition 051's arbitrary-proof rigidity bound, with (4), gives

    V_D/N >= min(tau, rho_A 2^(-D-1)/kappa_A)
                                                        if D<3r. (8)

This quantifies over every allowed A root, B root, auxiliary row, gate
row and pin row. It imports the written all-proof rounding proof; it
does not assume a canonical root or honest continuation.

Suppose C(k)>0 and a claimed robust lift gives `V_D/N <= C(k) Delta_d`. Set
`d=r+b` and assume the meaningful small-error condition

    C(k) 2^(-3r)/J < tau.                               (9)

If `D<3r`, equations (7)--(9) imply

    D >= 3r - log2(2 C(k) kappa_A/(rho_A J)).             (10)

Indeed the tau branch of the minimum cannot be at most the proposed
upper bound, so its other branch must be. If D is already at least
3r there is nothing to prove. Both cases give the unconditional form
under (9)

    D >= 3r - max(0,log2(2 C(k) kappa_A/(rho_A J))).       (11)

For polynomial C and fixed rates, this is

    D >= 3d - O(log k).                                 (12)

For example, take `m=q r ceil(log2(r+1))` for any fixed integer `q>=3`. Then
`J=O(r^2 log r)`, `b=O(log r)`, `k=Theta(r log r)`, and
`d=r+b=Theta(k/log k)`, with leading ratio `d log2(k)/k` tending to
`1/q`. Thus q can put the example at arbitrarily small fixed positive
coefficients of this degree scale. No numerically safe counting constant
is inferred. Condition (9) holds eventually because its left
side is exponentially small in r times a polynomial and tau^{-1} is
polynomial. Consequently, for every fixed epsilon>0 and fixed A,
no uniform polynomial-loss lift over this interface can have

    D <= (3-epsilon)d + A log k

on all members of this family. This is an asymptotic consequence of the
written construction and (8), not a finite-search extrapolation.

The coefficient description of a degree-d source guess still costs
`sum_{j<=d} binom(m+b,j)` bits. At the displayed counting scale this is
subexponential in k, but it is not a polynomial-size description by
default. The result supplies no faster counting algorithm or hierarchy
consequence. The public template itself does have polynomial size.

## 5. What this settles and what it does not

The family establishes a required **leading degree factor three** for
a robust lift uniform over the structured-source template interface.
It makes an all-witness statement and then an all-proof statement;
changing A cannot evade (8) below that degree threshold.

The unrestricted `D=O(d+log k)` question remains open because its hidden
constant can be three or larger. This argument neither constructs a
low-failure tuple at degree `3d+O(log k)` nor rules one out. It also does
not settle a converse restricted to the image of a particular machine
reduction, prove a complexity-class separation, or establish novelty.

There is a useful reason not to overextend the previous bound. Write
`u(d)=min(3d-2,m)` for d>=1 and retain 051's source threshold
`theta_d=2^(-u(d))/(3J)`. In the relevant range D<r_*<k, the entire
051 displayed lower bound is at most `2^-D`: its eta term is at most
`2^(-D-1)+1/N<=2^-D`, kappa_A>=1, and the generic clause term is at
most `2^-D`. Once `D>=u(d)+ceil(log2(3J))`, this lower bound is at most
theta_d and hence at most every positive Delta_d. Thus that bound alone
cannot refute a freely chosen `3d+O(log k)` degree budget. The explicit
family above determines the leading-constant obstruction while retaining
this open frontier.

## 6. Evidence and adversarial scope

The companion `check_obstruction.py` checks the four-clause truth table,
translation addressing, all phase choices in named small families,
padding fibers, ANF degrees and exact source error/failure counts. It
also exhausts all Boolean coordinate functions in a named small cube
to confirm the phase classification, and preserves mutants that delete
essential constraints. It does not enumerate all recursive proof tuples;
their bound is (8), imported from 051 with its hypotheses unchanged.

All-witness degree, exact Delta_d, scalable dummy padding and the leading
factor bound have written arguments above. Finite calculations are
controls on their implementation and semantics. No Lean run, second
kernel, external mathematical acceptance or novelty certification is
claimed.
