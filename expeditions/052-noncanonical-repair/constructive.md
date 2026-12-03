# Exact repair is not automatic: an affine derivative-chain control

Date: 2026-12-03 JST. Role: constructive exploration followed by an internal
counterexample search. Status: written source-shaped obstruction and bounded
exact computation; novelty-unknown. This note rules out one proposed shortcut
to the robust converse. It does **not** refute a full proof with a small,
nonzero failure rate.

## 1. The tempting constructive shortcut

After Expedition 051, a plausible positive route was to repair an approximate
degree-d source assignment to some exact assignment of degree
`O(d+log k)`, then invoke Expedition 050's exact full-proof bridge. Closure
of an affine source relation under odd affine combinations might appear to
make such repair particularly favorable.

The family below has an affine set of satisfying assignments, polynomially
many fixed-XOR clause types, and arbitrarily accurate low-degree source
approximations. Nevertheless every exact assignment has much larger degree.
Thus a general positive answer to Issue #40 cannot be obtained by an
unconditional exact-repair step, even on affine source relations.

## 2. An explicit instance in the full structured template class

Take `m>=1` alpha coordinates, with `alpha in F2^m`. Set

    b = ceil(log2(4m+1)),       J=2^b,
    H0 = F2^m times F2^b.

The single source assignment is one Boolean function on **all** of H0.
At variable type i, `0<=i<=m`, write its restriction as `f_i(alpha)`.
The other `J-m-1` variable types are unconstrained padding. Require

    f_0(alpha)=1,
    f_i(alpha)+f_i(alpha+e_i)+f_(i-1)(alpha)=0,   1<=i<=m.       (1)

Coordinates are numbered 1 through m. Each equation is required at every
alpha. The unit occupies one clause type. Each parity equation occupies four
clause types, one forbidding each odd triple `001,010,100,111` of its three
displayed values. Any remaining clause types are tautologies. A unit or a
width-two clause is padded by repeated literals when necessary.

This is exactly the signed fixed-XOR address format: for a literal that
reads variable type i at alpha shift v in clause type beta, choose

    S(beta) = (v, beta+i),
    (alpha,beta)+S(beta) = (alpha+v,i).

Here addition is XOR. Signs and shifts depend only on beta. Clause types
and variable types use the same J-element address space but need not have
the same interpretation. The construction uses no alpha-dependent pin or
isolated selected source site. Padding remains part of the assignment
domain and of every relative-distance denominator.

**Scope boundary:** this is an explicit family in the structured source
template class accepted by the fixed compiler. No claim is made that it is
the output of a particular fixed machine-to-CSP reduction on a specified
input family. Any converse restricted further to such an image needs a
separate realization argument.

## 3. Every exact witness has high degree

Let `D_i f(alpha)=f(alpha)+f(alpha+e_i)`. Equation (1) says
`D_i f_i=f_(i-1)`. The coordinate derivatives commute, so

    D_1 D_2 ... D_i f_i = f_0 = 1.                           (2)

Each derivative lowers Boolean degree by at least one unless the function
becomes zero. Thus `deg f_i>=i`, and in particular every satisfying source
assignment w has

    deg w >= deg(w restricted to variable type m) >= m.     (3)

No witness is singled out in this argument. In fact (1) determines every
active row from the final row f_m, and its only remaining condition is
`D_1...D_m f_m=1`. On m bits this is exactly odd truth-table parity.
There are therefore `2^(2^m-1)` satisfying active-row assignments. Because
f_i is obtained by m-i derivatives of f_m, every such active row has
degree exactly i. This characterization is useful for finite exhaustive
controls; the degree lower bound (3) already follows directly from (2).

A concrete satisfying assignment is

    f_i(alpha) = alpha_1 ... alpha_i,                        (4)

where the empty product f_0 is one; set all padding values to zero. Hence
the source is satisfiable, and its minimum exact source degree satisfies
`m <= r_* <= m+b`. We do not assert equality at either endpoint for the
minimum over arbitrary padding.

## 4. A named approximation and its exact distance to all witnesses

For `0<=t<=m`, let p_t agree with (4) on variable types `0,...,t` and be
zero on every other variable type, including padding. In the global
alpha/beta coordinates it is

    p_t(alpha,beta) = sum_(i=0)^t 1_[beta=i] alpha_1...alpha_i.

Every beta-point indicator has degree b, so `deg p_t<=t+b`. Equality
holds: the coefficient of the alpha monomial `alpha_1...alpha_t` is
exactly `1_[beta=t]`, whose top beta coefficient is one. This also covers
t=0. Thus

    deg p_t = t+b.                                          (5)

For any Boolean function, `support(D_i f)` is covered by the support of f
and its translate. Therefore (1) implies

    wt(f_i) >= wt(f_(i-1))/2 >= 2^-i                         (6)

for every satisfying witness; weight is normalized by `2^m`. On every
type i>t the candidate p_t is zero. Its distance to any exact witness is
at least the sum of these compulsory weights, divided by J. Errors on
lower types or padding can only add to that distance. The concrete witness
(4), with zero padding, attains every lower bound simultaneously. Hence

    dist_H0(p_t,SAT) = (1/J) sum_(i=t+1)^m 2^-i
                    = (2^-t-2^-m)/J.                       (7)

This is an exact minimum over **all satisfying witnesses for this named
candidate**. It is not a minimization over every low-degree candidate.
Consequently, for d=t+b<m,

    0 < Delta_d <= (2^-t-2^-m)/J < 2^-t/J.                  (8)

The strict positivity follows from (3): a distance-zero degree-d candidate
would itself be a satisfying source assignment of degree below m.

The actual source-clause failures also have an exact count. For t<m, all
parity equations hold except the boundary equation i=t+1, whose residual
is `alpha_1...alpha_t`. At every one of its `2^(m-t)` nonzero alpha points,
exactly one of its four parity CNF clauses fails. Thus

    W(p_t)=2^(m-t),        W(p_t)/(J 2^m)=2^-t/J.             (9)

For t=m, both sides of (7) and the raw failure W are zero. The quantity
W in (9) is source-clause failure, not the recursive full-proof objective V.

## 5. Why the robust problem genuinely needs nonzero failure

Fix the constant field slack and rate exponents of Expedition 050. Then
`k=m+b+s0=Theta(m)`, and J is polynomial in k. Let `t=floor(sqrt(m))`.
Equations (5)--(8) give degree `d=Theta(sqrt(k))` and positive source error
at most `2^-Theta(sqrt(k))/poly(k)`. Meanwhile every exact source witness
has degree at least m.

For any fixed constants in `D(d,k)=O(d+log k)`, eventually D<m. The
exact-degree reverse bridge `r_*<=d_*` then excludes every perfectly
satisfying full degree-D proof. Nevertheless a proposed polynomial-loss
robust converse would only require

    V_D/N <= C(k) Delta_d,

which may be positive. Since C and `1/tau` are polynomial at the fixed
compiler rates, the displayed upper target lies below tau/2 for all
sufficiently large m. This family therefore prevents dismissing the
nonzero-error regime as always reducible to exact low-degree repair.

It also sharpens the meaning of "allow A to change". Under D<m, if the
actual supplied A were any RS_A codeword, its low-degree restriction
could not be a satisfying source assignment by (3). Expedition 051's
all-continuations fixed-A lower bound would then exceed tau. A hypothetical
degree-D lift meeting the much smaller target must therefore supply an
A root that is **not itself an RS_A codeword**. Choosing a different
admissible interpolating code polynomial alone cannot suffice here.

This argument does not rule out such a noncode low-degree root close to a
satisfying high-degree codeword, together with an appropriately shared
continuation. The existing degree-rigidity lower bound is exponentially
small in D and does not by itself contradict a polynomial-loss upper
bound at a freely chosen larger constant times d.

## 6. Failure of an affine-averaging repair

The solution set is affine over F2, and translation of alpha preserves
every constraint. An odd sum of satisfying assignments remains satisfying.
The whole translation group has even size `2^m`, however. XOR-summing all
translates sends the required constant row f_0=1 to zero and violates its
unit constraint at every alpha. An invariant orbit-XOR is therefore not
a satisfying low-degree repair. This is the characteristic-two obstruction
to that particular averaging step, not a proof that every averaging or
repair construction fails.

## 7. Finite controls and adversarial checks

`check_derivative_chain.py` exhausts every odd-parity final row for
m=1,2,3,4, yielding all active satisfying assignments, not a selected family
of canonical product witnesses. It checks actual signed CNF predicates,
the degree and support of every active row, and all named p_t distances.
The full shared XOR-address evaluation is separately compared with the
row-based predicate on every named candidate. Every source padding site
remains in the denominator. Free padding need not be enumerated because
it cannot decrease a candidate's error on active types and zero padding
attains the claimed optimum.

The code also checks the orbit-XOR mutant. All validation uses explicit
exceptions, so `python -O` does not disable it. The archived results are
`derivative-chain-results.json`. These finite calculations neither execute
the recursive RS compiler nor prove an all-proof failure lower bound; the
general conclusions rest on (1)--(9) and the cited written predecessor
bridges. No Lean acceptance, independent external review, novelty or
complexity-class separation is claimed.

Dependencies: the full structured source convention in
`../051-degree-rigidity/source-stability.md`, the exact bridge and gap
normalization in `../050-uniform-recursive-degree/full-degree-bridge.md`,
and `../051-degree-rigidity/fixed-root-obstruction.md`.
