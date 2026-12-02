# Degree rigidity from translation closure and code distance

Approved research session: December 2, 2026 JST. Predecessor checkpoint:
`7789df43ae3664d577f28e67d92bc258864bbd6b`.

Status: written scoped deductions, subjected to internal same-model
adversarial review; novelty-unknown. The general argument below is separate
from its bounded computational controls. No Lean acceptance, external
review, optimality or complexity-class separation is claimed.

## 1. A generic additive-code lemma

Let `G=F2^k`, `N=2^k`, and let W be a finite-dimensional vector space over
F2. A W-valued function has Boolean degree at most D when every coordinate
has ANF degree at most D. Equivalently, its W-valued ANF has no monomial
of degree greater than D. This definition is independent of the output
basis. We treat the zero function as degree zero for upper bounds.

Let `C subseteq W^G` be an F2-linear code that is closed under all input
translations. Assume that every nonzero codeword has support size at
least s, where `1<=s<=N`. No efficient encoder, decoder or membership
algorithm is assumed.

**Lemma.** If `0<=D<k`, `c in C` has Boolean degree greater than D, and
`v:G->W` has Boolean degree at most D, then

\[
 |\{z:c(z)\ne v(z)\}|
 \ \ge\ \left\lceil\frac{s}{2^{D+1}}\right\rceil.
 \tag{1}
\]

**Proof.** Choose a nonzero ANF coefficient of c on a monomial with more
than D variables. Choose D+1 distinct coordinate directions from that
monomial. Differentiation in these directions, with
`Delta_h f(z)=f(z+h)+f(z)`, gives a nonzero function `Delta_S c`.
In the ANF, each chosen variable is deleted; different surviving
monomials have different remainders and cannot cancel the chosen term.
Meanwhile `Delta_S v=0`.

Write `E={z:c(z)!=v(z)}`. If `Delta_S c(z)!=0`, at least one vertex of
the D+1 dimensional translated coordinate cube based at z belongs to E.
Consequently

\[
 |\operatorname{supp}(\Delta_S c)|\le 2^{D+1}|E|.
\]

Linearity and translation closure imply `Delta_S c in C`. It is nonzero,
so the distance assumption gives
`s<=|supp(Delta_S c)|<=2^(D+1)|E|`. Since |E| is an integer, (1)
follows. QED.

For D>=k every function already has Boolean degree at most D; the
high-degree hypothesis is impossible. We do not divide by a supposed
nonzero derivative in that range. Distinct coordinate directions are
essential: a repeated direction makes the derivative identically zero
in characteristic two, even for a high-degree function.

## 2. Reed--Solomon specialization and discrete threshold

Let `F=GF(2^k)`, use the entire field as evaluation domain, and take

\[
 \mathcal C_K=\{(A(z))_{z\in F}:A\in F[X],\ \deg A<K\},
 \qquad 1\le K\le N.
\]

Here the alphabet W is F regarded as a binary vector space. The code
is F2-linear and closed under translations of its field input. Every
nonzero polynomial of degree below K has at most K-1 roots, giving
`s=N-K+1` in (1). Thus if a codeword A has vectorial Boolean degree
greater than D, its symbol distance from every vectorial degree-D word
v is at least

\[
 \eta_D(K,N)
   :=\frac1N\left\lceil\frac{N-K+1}{2^{D+1}}\right\rceil
   \ \ge\ \frac{N-K+1}{N\,2^{D+1}}.
 \tag{2}
\]

Equivalently, `dist_F(A,v)<eta_D(K,N)` forces A to have Boolean degree
at most D. This is a bound from the derivative argument, not a claim
that the closest-word distance always attains it.

For a power-of-two cutoff `K=2^m` and `D<m`, both N and K are divisible
by `2^(D+1)`, so the discrete formula simplifies exactly to

\[
 \eta_D(2^m,N)
   =\left(1-\frac{2^m}{N}\right)2^{-D-1}+\frac1N.
 \tag{3}
\]

For D>=m, a polynomial of ordinary degree below `2^m` already has
Boolean degree at most m: each exponent below `2^m` has at most m
binary one-bits, and each Frobenius power is binary-linear. Hence the
high-degree hypothesis is again impossible.

The proof uses full-field **symbol** distance. A small error fraction
only on the assignment subspace H0 does not meet this premise. Nor may
one first project F-valued symbols to an arbitrary single output bit
and retain the RS symbol-distance parameter: such a projection can
discard nonzero symbols. Apply (2) to the actual F-valued words first.

## 3. Few actual clause failures force an exact low-degree assignment

Fix precisely the public compiler from Expedition 050. Retain the
field margin, strict root RS cutoffs, public envelope geometry, shared
row normalization, exact leaf predicate, outer arithmetic circuit,
gate-equivalence clauses and complementary pin clamps from its
[full-degree bridge](../050-uniform-recursive-degree/full-degree-bridge.md).
In particular

\[
 N=2^k,\qquad |H0|=2^{\ell_0},\qquad
 K_A=2^{\ell_0+1}=N/2^{a_A}.
\]

`K_A` in this note is the ordinary A-polynomial cutoff. It is different
from the agreement-loss constant denoted `K_a` in the predecessor.
Write

\[
 \kappa_A=(2K_{a_A})^{h_A},\qquad
 \kappa_B=(2K_{a_B})^{h_B},\qquad
 B_{\rm read}=1+t_A\kappa_A+t_B\kappa_B,
 \qquad \tau=\frac{3}{4B_{\rm read}}.
\]

The t counts include all outer root-read occurrences, as in Expedition
050. They are unchanged here. Let Pi be any single physically shared
Boolean proof tuple, with all used row degrees at most D. It may have
noncanonical roots, dishonest auxiliary rows, dishonest gates and wrong
pins. Put

\[
 \varepsilon=V(\Pi)/N,
\]

where V is the sum of the numbers of failed **actual clause-seed
occurrences**. This is a sum of clause failure probabilities, not the
uniform average over clauses.

**Proposition.** If `0<=D<k` and

\[
 \varepsilon<\min\left\{\tau,
       \frac{\eta_D(K_A,N)}{\kappa_A}\right\},
 \tag{4}
\]

then the source instance has a genuine Boolean satisfying assignment
of degree at most D.

**Proof.** The arbitrary-proof rounding argument of Expedition 050
charges wrong pins and gate/output failures before using the RS
estimate. Under `epsilon<tau`, it produces nearest F-code roots
`A*,B*` such that

\[
 \operatorname{dist}_F(v_A,A^*)\le\kappa_A\varepsilon,
 \qquad \deg_{\mathrm{ordinary}} A^*<K_A,
\]

and their rounded outer residual is the zero polynomial. The source
selector and range constraints therefore make `w=A*|H0` a genuine
Boolean satisfying source assignment. This step already quantifies
over arbitrary shared proofs and preserves every physical alias.

The degree-D assumption on the supplied A bit rows says exactly that
the F-valued word `v_A` has vectorial Boolean degree at most D. The
second strict inequality in (4) makes its distance from A* strictly
less than `eta_D(K_A,N)`. Equation (2) consequently forces the vectorial
Boolean degree of A* to be at most D. Restrict A* affinely to H0 and
apply a binary linear functional `lambda:F->F2` with `lambda(1)=1`.
On the Boolean-valued restriction this returns w. Neither operation
raises degree. Hence `deg_2 w<=D`. QED.

No canonical interpolation, honest gate values, unique nearest codeword
or efficient rounding is assumed. The result applies to every allowed
shared tuple, not just a generated family of witnesses.

For a satisfiable source instance x let

\[
 r_*(x)=\min_{w\in\operatorname{SAT}(x)}\deg_2 w,
 \qquad
 V_D(x)=\min_{\max_j\deg_2\Pi_j\le D}V(\Pi).
\]

Contraposition of (4), then minimization over all tuples, gives

\[
 r_*(x)>D\quad\Longrightarrow\quad
 \frac{V_D(x)}N\ge
  \min\left\{\tau,
       \frac{\eta_D(K_A,N)}{\kappa_A}\right\}.
 \tag{5}
\]

The weaker continuous version replaces eta by
`rho_A/2^(D+1)`, where `rho_A=(N-K_A+1)/N` is the RS distance bound.
It remains valid; (2) retains the available integer improvement.

The source degree condition is `D<r_*`, not merely `D<d_*`, where d_*
is the minimum degree of a complete perfect proof. A low-degree source
assignment can still require somewhat higher-degree auxiliary rows,
so those two hypotheses cannot be interchanged. Also, `r_*<=ell0`:
every source assignment has an ANF on ell0 coordinates. Thus (5) is
vacuous for `D>=ell0`, and (3) applies throughout its relevant range.
For a NO instance r_* is undefined; use the predecessor's NO gap
`epsilon>=tau` separately.

## 4. Compare with the elementary gap from a single false clause

There is another bound requiring no RS argument. Every literal in an
actual clause is a degree-D row evaluated after a fixed projection,
translation or clamp; these substitutions preserve degree. A width-at-
most-three clause-violation indicator therefore has degree at most 3D
on the k seed bits. If the whole tuple is not perfect, at least one
such indicator is nonzero. The elementary minimum-support property of
Boolean ANF polynomials gives that clause at least
`2^(k-min(3D,k))` failures.

For completeness, if its actual degree is t, take a nonzero ANF
monomial of maximum degree t. Differentiating in its t distinct
coordinate directions gives the constant one. Every resulting t-cube
therefore contains a nonzero value of the original indicator, and the
disjoint t-cubes partition the domain into `2^(k-t)` pieces. This proves
the stated support bound, including t=0.

Consequently, whenever `D<d_*`,

\[
 \frac{V_D(x)}N\ge 2^{-\min(3D,k)}.
 \tag{6}
\]

In particular `D<r_*` implies `D<d_*` by the predecessor's exact
lower bridge. Both (5) and (6) then apply, yielding

\[
 \boxed{
 \frac{V_D(x)}N\ge
 \max\left\{2^{-\min(3D,k)},
     \min\left(\tau,
        \frac{\eta_D(K_A,N)}{\kappa_A}\right)\right\}
 \quad(D<r_*(x)).
 }
 \tag{7}
\]

Here different clauses can read different proof rows, so the
same-polynomial translated-product cancellation used for the source
assignment bound does not automatically improve 3D. A source assignment
is one polynomial on its whole address domain; an arbitrary full proof
tuple need not have the same polynomial on three distinct row labels.

At fixed rate, kappa_A and tau^{-1} are polynomial in k. Away from the
tau cutoff the new RS term has scale `2^(-D)/poly(k)`, compared with the
single-clause scale `2^(-3D)`. For D=O(log k) the RS threshold is still
inverse-polynomial; at D of order k/log k it becomes subexponentially
small. These scales describe the implication, not a realized hard
source family or a counting-algorithm speedup.

For uniform sampling among M actual clauses, divide every raw bound
by M. Nonuniform clause reweighting requires its own charging proof.

## 5. Attacks and limits

**Translation closure cannot be dropped.** On a cube with N>=8, let
`c=1+1_{z=0}` and take the binary code `{0,c}`. Its nonzero distance is
N-1, and c has degree k. The constant v=1 differs from c at one point.
For D=0 this contradicts the would-be bound `ceil((N-1)/2)`; the code
is not closed under translations. This is a counterexample to that
weakened hypothesis, not to (1).

**Repeated differences give false reassurance.** `Delta_h Delta_h=0`
in characteristic two regardless of degree. The nonzero derivative
in the proof comes from distinct coordinate directions in a nonzero
high-degree ANF monomial.

**Strict endpoints remain strict.** Equations (2) and (4) force degree
only below their displayed thresholds. The complementary lower bounds
use >=. Rounding equality into the low-error branch would leave a gap.

**The source and full-field domains differ.** An isolated assignment
error can spread to constant field-symbol distance under canonical
interpolation. Source error is not an input to (2). Conversely, that
spreading calculation is not itself a lower bound on arbitrary tuples.

**A hard codeword is not an all-witness obstruction.** Equation (5)
needs every satisfying source assignment to have degree greater than
D. Showing that one chosen interpolant is difficult is insufficient.
The separate approximation-source granularity argument rules out the
initial proposed exponentially sparse degree-zero error in the
polynomial-type source shape. These results do not refute all possible
`D=O(d+log k)` robust converses with arbitrarily large fixed constants.

**No new complexity conclusion.** The proof uses finite differences,
translation-invariant code distance and the previously established
source-specific rounding. It supplies no new lower bound for general
circuits, no barrier escape, and no construction or efficient decoding
of a degree-D source assignment. The coefficient-description cost and
actual counting time remain separate obligations.
