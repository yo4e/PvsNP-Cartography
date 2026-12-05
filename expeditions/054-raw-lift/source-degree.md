# Exact source degree of the derivative chain with free padding

Use the binary type labels of [052](../052-noncanonical-repair/constructive.md):
active labels are the integers $0,\ldots,m$ with their ordinary binary
encodings among $J=2^b$ labels. Write $h(i)$ for popcount and
$j\preceq i$ for bitwise containment. The active equations are
$f_0=1$ and $\partial_i f_i=f_{i-1}$. Derivatives of the odd-parity final
row imply that $f_i$ depends only on the first $i$ alpha bits, has degree
$i$, and has top coefficient one on their product. The nonzero highest
derivative is also enough for the lower arguments below. All distances
include the padded $J2^m$ sites.

## Every active witness has the same least extension degree

Define

    R = max_{0 <= i <= m} (i + h(i)).

For each fixed satisfying active tuple, the minimum Boolean degree over
its allowed padding is exactly R. In particular the 050 minimum source
degree is $r_*=R$.

For the lower bound fix i. Differentiate the full assignment in the first
i alpha directions and the h(i) beta directions in the support of i.
Evaluate with all remaining beta bits zero. The beta sum visits precisely
the labels j contained in i. All are active. Each term with j<i has alpha
degree below i and vanishes upon the alpha differentiation. The sole
survivor at j=i contributes one, independently of the fixed remaining
alpha bits. This mixed derivative is one for *every* extension.

For the upper bound write the beta ANF as
$\sum_S g_S(\alpha)\prod_{u\in S}\beta_u$, identifying a subset with its
integer mask. For $S\le m$ use $g_S=\sum_{j\preceq S}f_j$; for $S>m$
use zero. Boolean Möbius inversion recovers every active row because
the active labels form a down-set (a set containing every submask of each of its members).
The subset-sum formula is the classical [binary Möbius transform, Carlet, Theorem 1, p. 50](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=50).
In $g_S$, the term $f_S$ has degree
S and every other summand has smaller degree. The extension therefore
has degree exactly R. With **fixed zero padding**, the coefficient at the
mask with all b bits set is the sum of all active rows. Its degree is m.
Thus with that padding every satisfying active tuple has degree exactly
m+b. Which padding is fixed matters when decoding a prescribed witness.

## Mixed-cube bounds on the optimum source error

For any $0\le d<R$ and any $i\le m$ with $i+h(i)>d$, the mixed
derivative above must vanish for a degree-d candidate. Its disagreement
with every genuine witness has odd parity on each mixed cube. The
$2^{m-i}$ choices of the remaining alpha bits give disjoint cubes at
that i, hence

    Delta_d >= max_{i : i+h(i)>d} 2^(-i)/J.

Bounds at different i use overlapping beta faces and cannot be added
without another argument. The per-row bound in [053](../053-root-distance/shared-lift.md)
still applies independently where its stated hypotheses hold.

For an upper bound define $H_i=\max_{i\preceq S\le m}h(S)$.
The beta monomial expansion with coefficient one on exactly the masks
$i\preceq S\le m$ represents the indicator of label i on active labels,
and has degree $H_i$ on the full type cube. Möbius inversion on the
down-set forces all these active coefficients, so this is the least
possible extension degree for that one indicator. In the canonical
witness $f_i=\alpha_1\cdots\alpha_i$, keep precisely the terms
$f_i\,\mathbf 1_i(\beta)$ for which $i+H_i\le d$, using those extended
indicators. Take the padding of the satisfying assignment equal to the
candidate on all inactive labels. Their disagreements are confined to the
discarded active rows, on which the candidate is zero. Thus

    Delta_d <= (1/J) sum_{i : i+H_i>d} 2^(-i).

In general this upper bound does not identify the best approximate
witness. One positive-error endpoint *is* exact. Suppose R has a unique
maximizing index i0. A strict active superset of i0 would have both a
greater index and a greater popcount, so none exists. At d=R-1 the
only term with $i+H_i>d$ has i=i0: for any contributing mask S,
$i+h(S)\le S+h(S)\le R$, with equality only at $S=i=i0$.
The mixed-cube lower and indicator upper bounds coincide:

    Delta_(R-1) = 2^(-i0)/J    when the maximizer is unique.

For example, $m=2^a-1$ has $i0=m$, $R=m+a$, and exactly one
source disagreement suffices over the full padded domain. Tied maxima
can occur, for example m=4. The formula for R and the two inequalities
also cover ties. Finally $\Delta_d=0$ exactly when $d\ge R$.

These statements concern the structured source and do not produce a full
proof continuation. The necessary perfect-proof lower bound follows from
050's existing $r_*\le d_*$ bridge. The formulas use the actual binary
type encoding. Arbitrarily relabeling the types need not preserve their
Boolean degree. The adjacent executable checks active tuples and small
distance minima; the mixed derivative and constructive interpolation supply
the general proofs.
