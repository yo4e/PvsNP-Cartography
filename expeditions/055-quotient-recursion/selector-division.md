# Eliminating the selected-flat division on the derivative chain

**Scope.** This is an exact identity for the canonical all-ones anchor
on the aligned 052 source. It supplies an independent route from
the true BV numerator to the raw B polynomial, using each signed clause
and the translated range test. The identities hold as formal polynomials
before any recursive evaluation. Their resource bounds concern this
reduction to products. Mixed-path evaluation of a product still requires
the carry construction.

## Dividing a translated root at a clause fiber

Let G=beta+W_m be a clause's selected alpha flat, q=Z_(W_m),
T=q(X)+q(beta)=Z_G, and c=T'≠0. A translated canonical A is a sum of
m+1 normalized affine-flat indicators. The small support flat of each
translated summand has direction in W_m, and the large support domain
has direction W_(m+b). By the flag factorization in 054, a summand has
the exact form L(X)H(T). L is a normalized low interval ending at m
with ordinary degree below |G|. The ordinary degree of the high
polynomial H is less than 2^b. This follows also by factoring the
large vanisher through q and dividing by its linear factor at the image
of the small flat center. Writing H as a polynomial in T just translates
the argument of its high factor by q(beta).

For each literal value, including its Boolean sign, form

    A(X+shift)+bit = R(X) + T(X) K(X),
    R = bit + sum L(X) H(0),
    K = sum L(X) [H(T)+H(0)]/T.

The last quotient is an ordinary polynomial in T with public
coefficients and degree below 2^b. Thus R is the unique degree-below-|G|
interpolant on the selected fiber, and K needs no reciprocal. In
particular R is Boolean on G. The formula applies off G as well.

For a three-literal clause write F for the product of its literal
values, not the product of their restrictions. In characteristic two,

    F/T = R1 R2 R3 /T
        + sum_(nonempty I subset {1,2,3})
            T^(|I|−1) product_(i in I) K_i product_(i not in I) R_i.

Only the first term requires using the fact that the witness satisfies
this clause. Here is its exact value for every type.

## The three kinds of source clauses and the range term

For every P of degree less than |G| that is Boolean on G, one has

    P²+P = T P'/c.                                               (1)

To see this, P²+P+T P'/c and its formal derivative both vanish on G:
the derivative is identically zero, since T'=c and P''=0. The ordinary
degree is less than 2|G| and the |G| distinct elements are double
roots. This proves (1), also for a constant P. The prime denotes an
ordinary formal derivative over the field.

* **Derivative parity clause.** A failing triple is one of the four
  triples of odd parity. With forbidden bits d_i, its signed factors
  are the read values plus 1+d_i. These three signs sum to zero.
  Since f_i(alpha)+f_i(alpha+e_i)=f_(i−1)(alpha), the restricted
  polynomials satisfy R3=R1+R2 everywhere on G, and identically by
  their ordinary degree. The identity and (1) give

      R1 R2 R3 /T = R2 (R1²+R1)/T + R1 (R2²+R2)/T
                  = (R1 R2)'/c.

  The identity uses the required signs. A changed forbidden parity
  can make the product genuinely nondivisible.
* **Unit.** In the padded unit for f_0=1, all three restricted literal
  values are identically zero. The residual term is zero.
* **Padding.** A tautology has complementary factors R,R+1 on G,
  so its restricted triple divided by T is R' R3/c. In the actual
  padding of 052 the read is from the constant f_0 row, and this
  derivative vanishes.
* **Range.** Here the selected flat is zeta+H0 with vanisher T_range.
  The read A_z=A(X+zeta) already has degree below |H0| and is Boolean
  on that flat. Its entire contribution to B is A_z'/T_range' by
  (1). No clause fibers or field points are discarded.

The outer numerator is the sum of (Z_H/T_j) F_j. The B polynomial
obtained by adding the above complete contributions is exactly Q_A/Z_H.
In particular its ordinary degree is that of the original quotient.

## Size and a simple case in the recursion

Each K_i has at most m+1 terms. Products involving the three K or R
factors expand into polynomially many products of at most three low
flag blocks, times a polynomial in T of ordinary degree O(2^b).
The factors T^(|I|−1) do not change this estimate. A signed R is a
sum of low blocks and a public constant. Differentiating such a block
removes a single linearized factor from its 054 product expansion
and multiplies by that factor's constant derivative. The remaining
two intervals have disjoint index ranges. Consequently each derivative
is a sum of O(k) such pairs. A product R2 R1' may overlap across
the two original literal factors. This reduction neither factorizes
overlapping products under a rectangle nor assumes that recursive
extension is multiplicative.

In particular the honest **range contribution** is already a sum of
O((m+1)k) terms, each consisting of disjoint intervals of one original
block and a scalar. At any split, their low pieces occupy disjoint bit
positions, so the ordinary X-degree is a sum of distinct powers smaller
than the split cutoff. Their exact bivariate lift is the product of the
low pieces in X and the high pieces in Y. This repeats on every path as
in 054. There are at most two active intervals per original derivative
term. Thus its entire recursive raw contribution, on the canonical
physical rows, admits the same O(log k sqrt(k s)+s log k) degree bound
as in 054 with polynomially many summands and a polynomial multiple of
2^(-s) pointwise symbol error. This statement is specific to the range
contribution. Physical B rows use the sum of all contributions.

## Finite controls

The [checker](check_selector.py) uses the exact signed 052 clause
generator with the aligned direction permutation and independently
forms the canonical A, all literal translations, every selector, and the
outer numerator over GF(256). It compares formal coefficients against
ordinary Euclidean division on each selected flat and against the
pooled quotient, for m=1,2,3. It checks the translated range, padded
unit, all odd parity types and all padding. Removing a nonzero residual
correction or changing a forbidden parity distinguishes genuinely
incorrect formulas. Some ordinary degrees exceed the finite field size;
the tests compare formal polynomials without reducing X^256 to X.
These fixtures omit the 050 rate and soundness slack and do not claim a
numerical soundness test. [Finite results](selector-results.json)

Mathematical dependencies are the [052 chain](../052-noncanonical-repair/constructive.md),
the [054 exact flag split](../054-raw-lift/aligned-tree.md) and the public
outer numerator in [BV14, Section 5, equations (4)–(5)](https://eccc.weizmann.ac.il/report/2014/017/download/).
The selector reduction and its recursive consequence above are written
internal deductions, with novelty unknown.
