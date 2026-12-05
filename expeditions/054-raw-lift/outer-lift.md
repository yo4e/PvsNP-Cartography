# A shared approximate B root, including the singular fiber

Keep the canonical A of the all-ones anchor and the actual outer residual of
050. The companion [root construction](canonical-root.md) supplies a joint
pointwise approximation to A and its **ordinary formal derivative** A'.
This suffices to build B on all of F and to assign the outer gate rows.
The derivative and the tables below are used to specify the proof rows.
They add no queries, gates, or clauses to the verifier.

## One draw controls both the value and the derivative

Write U=Z_(H0), T=Z_(G_i) for a single affine-flat summand of A. Write
u1, u2 and t1, t2 for the coefficients of h and h² in U(x+h)−U(x)
and T(x+h)−T(x), respectively. These coefficients are constant in x,
since the vanishers are affine linearized. Missing coefficients are zero
and u1,t1 are nonzero. The summand is A_i=C U/T with C=t1/u1. Off
T=0 its formal derivative is

    A_i' = C [u1 / T + U t1 / T²].

At a point x in G_i, U(x)=T(x)=0. Expand U(x+h)/T(x+h) after
cancelling h. Its coefficient of h gives the removable value

    a_i = C (u2 t1 + u1 t2)/t1².

This also covers a singleton G_i, where t2=0. Let R_i and P_i be
the approximate inverse and zero-indicator for T from the companion
(the word called U_i there is called R_i here). Use the **same**
coefficients for both approximations and supply the following predictor
for the honest derivative:

    W = sum_i [ C_i (u1 R_i(T) + U t1_i R_i(T)²) + a_i P_i(T) ].

At zero denominators the inverse predicts zero and the indicator is
one for every draw. At nonzero denominators a successful mask gives
the true inverse and a zero indicator. Thus the value and derivative
of A_i are both correct outside one and the same mask-failure event.
With s masks, a-bit spacing and h=ceil(k/a), put

    D = sh+a−1,       p=(m+1) 2^(-s).

Each of v_A and W has Boolean degree at most D. A field square is
binary linear. For each fixed x, the probability that either disagrees
with its respective target at x is at most p. W is built as a separate
auxiliary expression; differentiating the univariate representative of a
possibly damaged v_A would not give this conclusion.

## Compute B at every field point

Write the numerator in BV14 eq. (4) as Q_A=sum_j S_j F_j. A clause
factor F_j is the product of three translated literal values A(x+u)+b.
The range factor is A(x+zeta)²+A(x+zeta). Each S_j is the appropriate
unnormalized public affine selector. Let c be the largest clause-selector
codimension; the range selector has codimension one. Put

    D0=max(c+3D,1+D),       g=k−dim H=s0−1.

Define q by evaluating Q on v_A. Define q1 by the product rule,
using W for each translated derivative. In the range factor the
derivative of a square is zero, so that factor's derivative predictor
is W(x+zeta). Derivatives of selectors are public. In 049 the selector
of codimension j is written as a linear combination of powers
T^(2^l−1), l≤j, of an affine linearized polynomial T. Differentiating
reduces the positive exponent to 2^l−2 and introduces the constant T'.
Its Boolean degree is at most j−1 (and a constant selector differentiates
to zero). Therefore q and q1 both have degree at most D0, also at
repeated or coincident reads.

The canonical satisfying A has ordinary degree below |H0|. Its honest
quotient B=Q_A/Z_H is the polynomial of the original compiler with its
original strict B cutoff. At x in H, formal differentiation of the
identity Q_A=Z_H B gives Q'_A(x)=Z'_H B(x). Write d_H=Z'_H≠0.
As a function on F, Z_H is a binary linear map with kernel H and
image of dimension g. A table on the g image bits has Boolean degree
at most g in any binary encoding. Use the two public functions
J(x)=1/Z_H(x) off H, zero on H, and E(x)=1_[x in H]. Set

    v_B(x) = J(x) q(x) + d_H^(-1) E(x) q1(x).

It follows that deg(v_B)≤D0+g. All read addresses of A in Q and its
derivative are public translations. Write t_out for the number of these
addresses per seed, counting multiplicities of the underlying A reads
and including the range read; q1 reuses the same good value/derivative
pair at each address. Whenever those pairs are right, q=Q_A, q1=Q'_A,
and v_B=B at that field point. Thus at **every** fixed seed the probability
of a wrong B symbol is at most t_out p. This probability statement precedes
the choice of one draw. Choosing a draw for several costs simultaneously
uses a sum of those costs and averaging, rather than selecting different
draws for different rows.

## Actual outer rows and the remaining boundary

The outer residual computed on the supplied roots is zero off H for every
draw. On H it equals q and hence vanishes whenever its translated input
pairs are correct. In the fixed circuit set pins to their public bits.
Give the 049 arithmetic gates for Q, Z_H v_B, and their difference their
true values on the supplied raw inputs. Their degrees are bounded by
max(1,D0+g+1) using the specified bilinear multipliers, Frobenius maps,
and XOR sums. For the part that checks this residual equals zero,
supply the constant intermediate bits obtained on an all-zero residual.
All its gate equivalences and its accepting output unit are satisfied
on each zero-residual seed. This choice avoids paying the degree of a
long conjunction at the other seeds. Any final conjunction with RS is
outside this outer predicate.

If M_out bounds the number of these actual outer clause occurrences
per seed, their raw failure sum divided by N has expectation at most
M_out (|H|/N) t_out p. This estimate counts occurrences, even if multiple
clauses fail at a seed. The B symbol distance has expectation at most
t_out p, and the A symbol distance at most p. For example the sum of
all three nonnegative costs has expectation at most
[1+t_out+M_out(|H|/N)t_out]p. One common draw achieves that bound.
With polynomial public size and fixed rates, taking s=t+O(log k) with
enough logarithmic slack makes this sum at most the positive lower
bound on Delta_d in 053 when t=floor(sqrt(m)), d=t+b+1. The proven
outer degree bound is O(k^(3/4)) in this regime.

The A and B proximity tests read additional, physically shared rectangle
and leaf rows. An approximate raw B word, even one close to the true
codeword, does not by itself supply those rows. Consequently the outer
failure bound alone gives no upper bound on the full objective V_D/N.

## Evidence and sources

The [finite control](check_outer.py) reuses the field and polynomial
primitives from 049. Over GF(64) it compares analytic flat values and
slopes with exact formal polynomials, including singular fibers, then
constructs exact quotients by division for every satisfying assignment of
a two-clause-type fixture with a translated range check. Deliberate value
and derivative faults at single addresses exercise the read union. Zero
filling B on H, and omitting derivatives of translated A, both fail
against the exact quotient. The fixture tests the algebra of the outer
predicate; it does not implement the recursive verifier or its large
field margin.

[Ben-Sasson and Viola, §5, eqs. (2)–(5) and Claims 5.4–5.5](https://eccc.weizmann.ac.il/report/2014/017/download/) ·
[049 selector identity and outer Boolean circuit](../049-accepting-seed-degree/linearized-degree.md) ·
[050 compiler and rounding](../050-uniform-recursive-degree/full-degree-bridge.md)
