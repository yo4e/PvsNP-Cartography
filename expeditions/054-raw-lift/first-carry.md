# A first product in the B rectangle

For the honest selected witness, the selector S_j is Z_H/Z_(G_j), where G_j is the clause or range flat. In the grouped outer expression every literal product (or range factor) F_j vanishes on its own selected G_j. Consequently

    B = sum_j F_j / Z_(G_j)

is already a sum of exact polynomial quotients. After expanding a clause's three translated root reads into flat terms there can be as many as four denominator factors per expanded summand. Cancellations can be needed within a single clause. The ordered case makes these translates cosets of prefix spaces. It is therefore natural to track the q-adic products with their carries, keeping repeated factors.

Here is a positive calculation for two singleton factors. Write q for an additive, monic subspace polynomial of degree Q≥2, c=q'≠0, p,r for two field constants. Define the polynomials

    L_p(X) = (q(X)+q(p))/(X+p),
    H_p(X) = (q(X)+q(p)+c(X+p))/(X+p)^2.

At a removable point take their polynomial values. H_p is a polynomial because the constant and linear coefficients of q(p+T)+q(p)+cT vanish. Its ordinary degree is Q−2, and L_p has degree Q−1. The actual rectangle of the product has the following exact expression, assuming the parent cutoff admits degree 2Q−2:

    p≠r: [(Y+q(r)) L_p(X) + (Y+q(p)) L_r(X)]/(p+r),
    p=r: (Y+q(p)) H_p(X) + c L_p(X).

Both expressions have X-degree below Q. Substitute Y=q(X). In the distinct case the common numerator after collecting both fractions produces a factor p+r; in the repeated case the two c terms cancel. Uniqueness of the rectangular lift now proves the formulas off the graph as well. The corrected expressions give a tractable carry for these two factors, including two distinct centers in the same q-fiber. The following calculation extends the pair identity to all proper low prefix flats in a common split.

## Two prefix-flat factors ending at the same split

Let U be the common low prefix at this split, q its linearized vanisher, and Q its size. Let W_1 and W_2 be prefix subspaces, ordered so W_1 ⊆ W_2 ⊊ U. The two translated flats are G_j = p_j + W_j, with arbitrary field centers. Put

    T_j(X) = Z_(G_j)(X),         n_j = |W_j|,
    y_j = q(p_j),               C_j(X) = (q(X)+y_j)/T_j(X).

Each C_j is the unnormalized interval ending precisely at U, of ordinary degree Q−n_j. Its factors are the points of (p_j+U) outside G_j. Assume the parent's ordinary cutoff admits degree 2Q−n_1−n_2. A q-adic rectangle below means the unique representative of C_1 C_2 with X-degree below Q that gives the original polynomial under Y=q(X).

Write c=T_2(p_1). There is a monic linearized L such that T_2(X)=L(T_1(X))+c. In fact L is the vanisher of the linear image Z_(W_1)(W_2). Composing with T_1 gives a monic polynomial with precisely the roots p_1+W_2 and the same degree as T_2+c. Thus c is zero exactly when G_1 ⊆ G_2, and it is nonzero exactly when the two flats are disjoint. Nested flats have the same q-fiber. Disjoint flats can occupy either the same q-fiber or different ones.

**Disjoint flats.** Set R=(T_2+c)/T_1 by exact polynomial division, of degree n_2−n_1. Then the rectangle is

    [(Y+y_2) C_1(X) + (Y+y_1) R(X) C_2(X)] / c.

On the graph, collecting the common factor (q+y_1)(q+y_2) leaves
(1/T_1+R/T_2)/c=1/(T_1 T_2). This is a formal rational identity between polynomials after the cancellations. The two X-degrees are at most Q−n_1, since deg(R C_2)=Q−n_1. Uniqueness now establishes the expression on the full rectangle, including its removable points and points off the graph.

**Nested or equal flats.** Set B_0=T_2/T_1. Write q+y_2=L_2(T_2) for the monic linearized vanisher L_2 of Z_(W_2)(U), and set l=L_2'=q'/T_2'. Define

    M_2(X) = [q(X)+y_2+l T_2(X)] / T_2(X)^2.

Subtracting the linear term from L_2 leaves only powers of degree at least two, so M_2 is a polynomial. Its ordinary degree is Q−2n_2 since n_2≤Q/2. The rectangle is

    B_0(X) [(Y+y_2) M_2(X) + l C_2(X)].

Indeed G_1 ⊆ G_2 implies y_1=y_2. On substituting Y=q(X), the bracket equals C_2² and B_0 C_2=C_1. The two X-degrees are Q−n_1−n_2 and Q−n_1. This includes coincident non-singleton flats. Multiplying by the omitted public normalization scalars preserves both formulas.

The two coefficients in Y have explicit expressions at this one split. The result controls pairs whose *upper flag index equals the common split*. An arbitrary product of intermediate polynomials, or its repeated descent, requires additional degree, term-count, alias and resource arguments. No gain for the entire B tree follows from the count of terms at one split.

The finite control checks exact bivariate coefficient tables against Euclidean q-adic division over GF(8) and GF(16). It exhausts the named proper prefix dimensions, all affine flats of those directions and all rectangle points. The archived classification includes strictly nested non-singleton pairs, disjoint non-singleton pairs and coincident non-singleton pairs.

For the next B-tree attempt, test whether a bounded set of pole multiplicities (including the removable derivative values) stays tractable under the q-adic split. A growing number of terms costs degrees or error through the log of its size, and the description must be charged separately. Check physical B-tree addresses at mixed R/C paths before turning a formal expression into a verifier bound.
