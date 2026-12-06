# Simultaneous carries at a flag split

Let $q=Z_U$ be the monic vanisher of the low prefix, $Q=|U|$, and take
$r\ge1$ translates $G_i=p_i+W_i$ of proper prefix subspaces of $U$.
Order the $W_i$ by **decreasing** dimension, breaking ties arbitrarily.
Centers may be in different fibers, and flats may coincide. Set $T_i=Z_{G_i}$,
$y_i=q(p_i)$, $D=\prod_i T_i$, $P(Y)=\prod_i(Y+y_i)$. The product of r
unnormalized low blocks is $P(q(X))/D(X)$. Assume it fits its parent
ordinary cutoff when used as a parent polynomial.

Write the following polynomial divided difference and ordinary remainder:

    H(X,Y) = [P(Y)+P(q(X))] / [Y+q(X)],
    S(X,Y) = rem_D H(X,Y).

The division defining H is formal in two independent variables before
specialization and has no pole. The unique rectangle of the product is

    G(X,Y) = [P(Y) + (Y+q(X)) S(X,Y)] / D(X).

Indeed $D$ divides $P(q)$, with each occurrence consumed once, even for
repeated factors. Reduction modulo D therefore makes the displayed
numerator zero. Its X-degree is strictly less than $Q+\deg D$, so the
quotient has X-degree strictly below Q. Substitution $Y=q(X)$ recovers
the starting polynomial. The monic q-adic basis supplies uniqueness.
The coefficient of $Y^r$ cancels, also forced by the parent's degree
strictly below $rQ$.

## A short remainder, with collisions allowed

Start at $B_1=H$. At step i set $b_i(Y)=B_i(p_i,Y)$ and
$B_{i+1}=(B_i-b_i)/T_i$. Every division is exact. For $u\in W_i$,
$q(X+u)=q(X)$ and every earlier $T_j$ is also invariant under this
translation. Inductively $B_i$ is invariant under $W_i$, so it has the
constant value $b_i$ on $G_i$. Invariance of each successive quotient
follows by translating its polynomial identity and cancelling the
nonzero divisor. Telescoping gives

    S(X,Y) = sum_(i=1)^r b_i(Y) product_(j<i) T_j(X).

Each term has X-degree below $\deg D$, and all $b_i$ have Y-degree at
most $r-1$. The constants and coefficients depend only on the public
flats. This works for arbitrary repetitions and mixed lower flag endpoints.
It includes three singleton factors, three different nested dimensions,
mixed disjoint/nested configurations, and repeated nonsingleton flats
without case-specific partial fractions.

If some denominators vanish at an evaluation point x, let t be their
count. The $t$th Hasse coefficient $[h^t]D(x+h)$ is the nonzero product
of their slopes and the remaining denominator values. The $t$th Hasse
coefficient of the numerator divided by that scalar equals $G(x,Y)$.
Only jets through order r are used. An affine-linearized polynomial
and its fixed-order positive jets have Boolean degrees at most one and
zero, respectively. For fixed r these formulas therefore have
pointwise predictors of degree $O_r(\sqrt{ks}+s)$ using the 054 masks
on the affine denominator values and their zero indicators, in an
ambient field of binary dimension $O(k)$. One per-input union bound of
$r2^{-s}$ covers all tests when a draw is shared across expressions.
Do not assign the value zero to an apparent 0/0.

The [executable](check_triple.py) computes all coefficients by these
Newton evaluations, compares them with independent ordinary q-adic long
division, and checks the Hasse values at every pole. It also tests the
general remainder recursion on nonconstant input numerators.
These are algebraic controls; parent cutoff conditions and 050 soundness
are separate from the finite checks. [Preceding two-factor case](../054-raw-lift/first-carry.md)
