# Newton remainders for a numerator that varies along the flats

This extends the local [triple carry calculation](triple-carry.md).
It can be used at one step with a nonconstant numerator. It is an
independent possible representation for future use. The full mixed-path
result in this expedition uses the separate transfer-matrix construction.

Let $T_i=Z_{p_i+W_i}$ with directions ordered by decreasing inclusion,
including repetition. For a polynomial A in X and formal parameters,
write $w(A)$ for the largest sum of the binary weights of the exponents
in any occurring monomial. Let $M_i=\prod_{j<i}T_j$ and $S_0=0$.
We construct $S_i=\operatorname{rem}_{M_{i+1}} A$. On the flat $G_i$,
each earlier $T_j$ is constant. Let t be the number of these constants
which vanish. The order-t Hasse coefficient of $M_i$ at any $x\in G_i$
is one common nonzero scalar c, the product of the earlier nonzero
values and the slopes of the vanishing factors. Here $M_1=c=1$ and
$t=0$ for the first step. Set

    r_i = rem_(T_i) [c^(-1) Hasse_X^[t](A-S_(i-1))],
    S_i = S_(i-1) + M_i r_i.

Indeed $M_i$ divides $A-S_{i-1}$. At every point on $G_i$, the
displayed t-jet divided by c equals the value of that exact quotient.
Taking the single-flat remainder interpolates these values. Hence
$M_i T_i$ divides $A-S_i$ while $\deg_X S_i<\deg_X(M_i T_i)$.
This proves the formula even with equal and partially overlapping
denominator multisets. Taking t ordinary formal derivatives instead
would lose information already at t=2 in characteristic two.

Hasse differentiation preserves or lowers the total binary filtration:
a surviving exponent n has the bits of t and $w_2(n-t)=w_2(n)-w_2(t)$.
Ordinary remainder modulo a single fixed affine vanisher $T_i$ preserves
the filtration as an upper bound by the monic filtered q-adic basis of
[050, §6](../050-uniform-recursive-degree/recursive-geometry.md). For an
affine constant in the divisor the same proof works since its terms have
binary weight at most one. Apply it separately to each coefficient of
the formal parameters, choosing a power-of-two cutoff above the largest
occurring X-degree. Since $w(M_i)\le i-1$, induction gives

    w(rem_(T_1 ... T_r) A) <= w(A) + r(r-1)/2.

There is also a local rational identity. Let $\widehat N(X,Y)$ be the
canonical rectangle of a numerator N, so $\deg_X\widehat N<Q$. Use the
same $P,H,D$ as in the triple note. The unique X-degree-below-Q
representative of $N(X)/D(X)$ modulo $q(X)-Y$, with coefficients in
the rational function field in Y, is

    [P(Y) Nhat(X,Y) + (Y+q(X)) rem_D(Nhat H)] / [D(X) P(Y)].

The numerator is divisible by D, and the resulting X-degree is less
than Q before the final scalar division by $P(Y)$. Substitution on the
graph gives the initial rational function. Extra high prefix factors in
a denominator pass to Y via their quotient flag. The single-step formula
has low formal weight for its numerator by the stated remainder bound.
In a canonical B summand before such a split there are at most four
vanisher factors in its denominator, including the selected-flat
division, and at most three affine numerator factors.

If a rational summand has a genuine pole at a frozen value, its
individual evaluation is undefined even when the sum over summands is
a polynomial. A continuation based on this alternative representation
must retain formal cancellations or justify a regularized sum through
every mixed path and physical alias. The one-step formula alone does
not establish that continuation. The finite triple suite checks the
jet/Newton remainders independently of that outstanding application.
