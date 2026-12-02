# A low-degree approximation can already be an exact source assignment

Approved December 2, 2026 session. Predecessor: `7789df43ae3664d577f28e67d92bc258864bbd6b`.

**Scope.** These are elementary written deductions for the exact structured
source relation used by Expedition 050. The source predicates, their signed
XOR indexing, and the external counting algorithm are inherited; the
calculations below are not a claimed new lower bound. The four quantities
source error, source clause failure, recursive clause failure, and minimum
perfect-proof degree remain distinct. This note does **not** prove the
polynomial-loss robust converse in Issue 40.

## 1. The full source domain and the order of quantifiers

Fix nonnegative integers `ell1, ell2`, write

    A = 2^ell1,   B = 2^ell2,   n0 = ell1 + ell2,
    H0 = H1 direct-sum H2,      |H0| = AB.

Use the public binary coordinates on this exact assignment domain, including
its designated padding. Every assignment is one Boolean function on **all**
of `H0`. The structured source has one clause at each `(alpha,beta)`, with
three variable addresses

    q_i(alpha,beta) = (alpha,beta) XOR S_i(beta).

The sign `b_i(beta)` is chosen so that the failure indicator is

    g_beta(alpha) = product_(i=1..3) [p(q_i(alpha,beta)) + b_i(beta)]

over GF(2). These are the indexing and sign conventions of BV14, Theorem
2.2 and equations (2)--(4); see [source-audit.md](source-audit.md). Repeated
variables, tautologies, and padded unit clauses are allowed. None of the
following arguments silently replaces the one shared `p` by three different
polynomials.

For a satisfiable source instance `x`, define

    SAT(x) = all satisfying Boolean assignments on this H0,
    Delta_d(x) = min { dist_H0(p,w) : deg(p) <= d, w in SAT(x) }.

Both minima are over finite sets, so they are attained. There is no efficient
search assumption. A statement about one particular satisfying witness is
not a statement about this minimum. An irrelevant source site still counts
in `|H0|`; deleting it would change the metric and possibly the degree.

## 2. Same-assignment translates improve the residual degree

Define

    t(0) = 0,        t(d) = 3d - 2 for d >= 1,
    u(d) = min(t(d), ell1).

For a Boolean polynomial `p` of degree at most `d`, every `g_beta` has degree
at most `u(d)`. The zero function is handled separately; upper bounds may
assign it degree zero.

**Proof.** Fix `beta`. Each literal is a restriction of a translate of the
same polynomial, plus a constant. Denote the three literal functions on
`H1` by `f1,f2,f3`. When `d>=1`, the differences

    e2 = f2 + f1,        e3 = f3 + f1

have degree at most `d-1`. Translation cancels the highest homogeneous
component of a multilinear polynomial; restriction cannot increase degree,
and the sign difference is a constant. In the Boolean function ring,
`f1^2=f1`, so

    g_beta = f1(f1+e2)(f1+e3) = f1(1+e2)(1+e3).

Its degree is at most `d+2(d-1)`. Multilinear reduction caps it at `ell1`.
For `d=0` all three literals are constants, giving the separate value
`t(0)=0`. This proof applies even when literal reads coincide. QED.

The improvement from `3d` to `3d-2` uses one source polynomial and fixed
XOR translates. Three independently chosen normalized proof rows in the
recursive compiler generally share no highest homogeneous component; their
generic clause degree remains bounded by `3d`.
The calculation also uses Boolean idempotence. The canonical field-valued
extension `A(z)` away from `H0` need not satisfy `A(z)^2=A(z)`, so this does
not replace `c_sel+3d` by `c_sel+3d-2` in Expedition 050's outer degree
bound. The complete-proof bound in Section 4 deliberately keeps that term.

### The exponent and minimum residual support can be attained

For `d>=1`, choose disjoint monomials `M0,M1,M2` of degrees `d,d-1,d-1`,
and two further variables `a,b`. Empty monomials mean the constant one.
On `3d` variables put

    p = M0 + a(1+M1) + b(1+M2).

Use the three shifts `0,e_a,e_b` with zero sign bits. Direct calculation
gives

    p(x) p(x+e_a) p(x+e_b) = M0 M1 M2.

Thus the residual has degree exactly `3d-2` and relative support exactly
`2^-(3d-2)`. At `d=1`, `p=M0` ignores `a,b` and the same identity remains
valid. This proves sharpness of the **residual degree/support bound** in
the unrestricted structured template class. It does not prove that every
such template is the output of a particular machine reduction, nor that
the source-distance factor `1/(3B)` below is sharp.

## 3. Minimum support and the per-beta error charge

A nonzero Boolean polynomial of degree at most `u` on `ell1` bits is one
on at least `2^(ell1-u)` points. One elementary proof splits on a variable
appearing in a highest-degree monomial: the derivative is nonzero of
degree at most `u-1`, and every nonzero derivative value forces at least
one of the two paired original values to be one. Induct on dimension;
the constant and zero-dimensional cases are immediate. This is the
standard Reed--Muller minimum-support argument, not a novelty claim.

Now fix **any** satisfying `w` and **any** Boolean `p` of degree at most
`d`. Put `E={v:p(v)!=w(v)}`. If a source clause fails on `p`, at least one
of its three variable addresses lies in `E`, because that same clause
passes on `w`.

For one fixed `beta`, each map `alpha -> q_i(alpha,beta)` is a bijection
from `H1` to a coset of `H1`. Define the actual literal incidence

    mu_beta(v) = number of (alpha,i) with q_i(alpha,beta)=v,
    mu_beta_max = max_v mu_beta(v) <= 3.

Counting literal positions with multiplicity, rather than counting only
distinct addresses, gives

    W_beta(p) := |{alpha:g_beta(alpha)=1}|
               <= sum_(v in E) mu_beta(v)
               <= mu_beta_max |E| <= 3|E|.                 (1)

If `p` is nonsatisfying, some `g_beta` is nonzero. Combining (1) with
Section 2 and the minimum-support bound yields

    |E| >= ceil(2^(ell1-u(d))/3),

and consequently

    dist_H0(p,w) >= 2^-u(d)/(3B).                          (2)

The integer ceiling is available when needed. Equation (2) is a simpler
valid bound, with no claim that its endpoint is attained. The crucial
charge is for **one offending beta**; multiplying by all `B` beta values
at this step would needlessly lose another factor `B`.

Define

    theta_d = 2^-min(t(d),ell1)/(3B).

We obtain two statements with different quantifiers:

1. **Pairwise exactness.** For every `p,w` as above, if
   `dist_H0(p,w)<theta_d`, then `p` itself satisfies every source clause.
   The proof does not recover or approximate a preferred witness: it
   establishes exact satisfaction of the supplied polynomial.
2. **A gap in the minimum approximation error.** Either `Delta_d(x)=0`,
   or `Delta_d(x)>=theta_d`. In fact the ceiling version is stronger.
   If `0<Delta_d<theta_d`, choose a minimizing pair; pairwise exactness
   makes `p` a satisfying assignment, so the pair `(p,p)` gives zero,
   a contradiction.

These statements retain all satisfying witnesses and all source padding.
They do not say that `p=w`, that the satisfying assignment is unique, or
that a small positive source distance must be realized.

## 4. Consequence for the fixed complete compiler

Let `D(d)=max(c_sel+3d,1+d)+max(1,a_A,a_B)`, using the exact field margins,
public geometry, leaf circuit, and source domain fixed in Expedition 050.
If `Delta_d(x)<theta_d`, the source already has a satisfying degree-at-most-
`d` assignment. Its exact bridge constructs one shared full proof with
every raw, gate, and pin row of degree at most `D(d)`. Hence

    V_{D(d)}(x) = 0.

This is a sufficient exact-satisfaction region for the actual full-proof
minimum. It relies on the exact bridge's written proof, not on a stability
claim about canonical interpolation of a nonsatisfying assignment.
It does **not** provide a bound `V_D <= C(k) N Delta_d` outside this region,
or eliminate noncanonical low-failure full proofs there.

For `B=poly(k)` and `d=O(log k)`, `theta_d` is inverse polynomial, subject
to the displayed dimension cap. At the counting-relevant scale
`d=alpha k/log k`, with positive fixed `alpha` and `ell1=Theta(k)`, the
threshold is `2^-Theta(k/log k)` divided by a polynomial. Thus this result
does not supply inverse-polynomial approximate completeness in that
larger-degree regime.

## 5. The direct source upper bound has a different normalization

Let `W(p)=sum_beta W_beta(p)` be the raw number of failed source clauses.
For the same fixed pair `(p,w)`, define

    mu(v)=sum_beta mu_beta(v),      mu_max <= 3B.

Then, without any degree assumption,

    W(p) <= sum_(v in E) mu(v) <= mu_max |E|
         <= 3B |H0| dist_H0(p,w).                          (3)

This is a polynomial-loss upper bound for **source clauses**, not the
full recursive verifier's objective. Its exact normalizations are:

| Quantity | Denominator / meaning | Bound supplied here |
| --- | --- | --- |
| `dist_H0(p,w)` | `|E|/(AB)` | source assignment error |
| `W/(AB)` | uniform source-clause failure | at most `3B dist_H0(p,w)` |
| `W/A` | sum over beta of uniform-alpha failures | at most `3B^2 dist_H0(p,w)` |
| `V/N` | sum of actual recursive-clause failure probabilities | no upper bound from (3) |
| `V/(MN)` | uniform actual recursive clause and seed | divide the preceding recursive quantity by its actual `M` |

The source theorem preserves satisfiability; it supplies no inverse-
polynomial source NO-gap in its statement. Unsatisfiability alone guarantees
at least one failed source clause. Its exact-assignment algorithm uses zero
versus nonzero, whereas the full verifier pays for a much larger NO-gap.
The minimum-support argument strengthens the zero-versus-nonzero separation
for low-degree guesses, but by the exponentially small degree-dependent
threshold above. Neither (3) nor a uniform-source approximation can silently
replace the recursive gap `gamma N`.

A concentration control is useful: let every beta template read the same
target row, with a padded unit clause requiring zero. Changing that one row
of an otherwise satisfying assignment changes `A` bits and can fail all
`AB` clauses. A factor `B` is therefore necessary in a general global
incidence upper bound; fixed-beta injectivity does not imply global
one-to-one querying. This does not establish sharpness of the extra factor
three in (3).

## 6. Direct counting and its description cost

For each fixed beta, offsets and signs are constants. A source polynomial
on `n0` bits has at most

    C(n0,d) = sum_(j<=min(d,n0)) binom(n0,j)

multilinear coefficients. These are the guessed bits; a full assignment
truth table is not guessed. Restricting beta and substituting a fixed XOR
shift expands each monomial into at most `2^d` terms. Three products and
parity collection cost at most

    B poly(k) (2^d C(n0,d)+1)^3,

a sufficient conservative bound. Reduction to the Boolean function ring
gives actual residual degree at most `u(d)` by Section 2. Degree zero is
counted directly. For positive degree, the published polynomial counter
gives a total bound

    B 2^(ell1 - Omega(ell1/u(d)) + O(log ell1)),

plus construction and counter arithmetic; a smaller actual residual degree
may be used. This invocation is of Viola's Theorem 12, not a new algorithm.
With `ell1=n+O(log n)`, `n0=n+O(log n)`, polynomial `B`, and
`d=alpha n/log n`, the description/construction cost is `2^o(n)`.
A sufficiently small fixed positive `alpha` makes the counter's saving
pay the polynomial number of calls and the chosen unary hierarchy clock,
as in Expedition 039. No numerical `alpha` follows from the unspecified
constant in the cited counting theorem.

BV14's exact-assignment route already enumerates beta and uses this
fixed-XOR structure. Its abstract class theorem requests polynomial-size
descriptions. A growing-degree dense coefficient list need not meet that
definition; using a subexponential list instead requires the explicit
guess/build/count/time simulation just stated. It cannot be justified by
asserting that the abstract class theorem applies unchanged.

## 7. Finite controls and boundary of evidence

`check_source_stability.py` is self-contained standard-library Python.
It exhausts source dimensions zero through three, every split into alpha
and beta bits, every Boolean `p`, every triple of full source shifts, and
every sign triple. It separately checks named full source systems,
all their satisfying assignments and polynomial guesses; witness freedom;
unconstrained source padding; zero-dimensional/constant cases; and the
sharp support family through degree four. A collapsed-query mutant fails
the per-beta charge and pairwise threshold, preserving the injectivity
hypothesis as necessary.

The finite output checks the formulas and their semantics in those stated
domains. The general statements rest on the written Boolean algebra,
incidence, and minimum-support arguments. These computations are not
arbitrary-size exhaustion, a new Lean proof, independent external review,
a general robust converse, or novelty evidence.
