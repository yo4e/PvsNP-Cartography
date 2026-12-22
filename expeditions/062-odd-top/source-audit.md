# Known inputs and counting the optimal Boolean words

Internal source and scope audit. Results specific to the weighted
approximation problem retain **novelty-unknown** status. The alternating
forms themselves and the following rank distribution are established
mathematics. The existence construction and the parity obstruction
can be read without the rank enumeration.

## Strictly below twice minimum

T. Kasami and N. Tokura, [On the weight structure of Reed-Muller
codes](https://doi.org/10.1109/TIT.1970.1054545), IEEE Transactions on
Information Theory 16 (1970), 752–759. The classification used here
was checked through Claude Carlet, [Boolean Functions for Cryptography
and Coding Theory](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf),
§4.1.5, printed p.180, and the summary on p.205. We rely on the
monograph's explicit statement. We have not checked the original proof.

For binary RM(d,b), d≥2, the nonzero words of weight below 2^(b−d+1)
in that statement have one of two forms after invertible affine change.
One uses d−2 common factors times a quadratic. The other adds two
products of d independent affine coordinates with some common factors.
With d=s+1 this is exactly what [parity.md](parity.md) needs.
The statement does not include weight M=2^(b−s).
The [vanisher argument](power-sums.md) removes that endpoint first.
We use the resulting geometry in the original coordinates. An arbitrary
binary affine change can destroy the cost condition.

## Counting by a known alternating family

Kai-Uwe Schmidt, [Symmetric bilinear forms over finite fields of even
characteristic](https://math.uni-paderborn.de/fileadmin-eim/mathematik/AG-Diskrete_Mathematik/Publications-schmidt/bilinear.pdf),
author manuscript revised May 15, 2010,
[journal DOI](https://doi.org/10.1016/j.jcta.2010.05.006). We checked
the Gaussian parameter on p.4, Theorem 9 on p.8, the
parameter range and Eq. (27) on p.12, Theorem 12 on p.13, and
Theorem 14 with Eq. (29) on p.14. The parameter names below are
translated to avoid clashes with the norm-cover problem.

For odd s≥3 put r=a+1, b=2r+s−1 and n=b/2. There is a bijection
between the Boolean improving residuals and the **rank b−2r** members
of the following alternating family over E=GF(2^b):

    (x,y) ↦ Σ_{i=1}^r Tr(c_i (x^(2^i) y + x y^(2^i))),   c_i ∈ E.

Indeed the trace pairing writes this as Tr(x D(y)) for precisely
the paired maps of [scalar.md](scalar.md). Their indices are distinct
and strictly inside the range of length b. The nonzero map with
kernel dimension 2r must have c_r≠0 by the linearized root bound.
Every such map gives a word by the telescoping construction. In the
reverse direction [parity.md](parity.md) constructs the map from the
word. There is no multiplicity in this correspondence. The support
spans the entire kernel, since containment in a space of dimension
at most m would violate the [058 flat bound](../058-weighted-norm/spectrum.md).
This determines the monic vanisher and the interpolant W uniquely.
Equation (1) there recovers D, including its scalar. We count distinct
seed tables, without quotienting by permutations or counting flags.

Schmidt uses field size 2, dimension b and parameter t=r here. The
range t≤(b−1)/2 holds. The displayed set is the alternating subset
in (29), with 2^(br) forms by distinctness of the paired coefficients
and trace duality. It contains zero and is an r-design by Theorem 14.
Theorem 12, or the same elementary bound on the kernel, gives no
positive ranks below b−2r. Thus Theorem 9 applies with t=r<n.
At i=r the rank sum in Theorem 9 has one term. Its parameter Q is 2^(b−1),
so the rank count, and therefore the number of Boolean gains, is

    [n choose r]_4 (2^(br) / 2^((b−1)r) − 1)
      = (2^r−1) ∏_{j=0}^{r−1} (4^(n−j)−1)/(4^(r−j)−1).

For a=2,s=3 the result is 595. At s=1 the outside indices coincide
and Theorem 9 in this substitution does not apply. No enumeration
claim here includes that endpoint.

## What was compared

The comparison covered low-weight Reed–Muller words, the finite-field
power-sum and constant-derivative viewpoint, and trace families of
alternating forms. Earlier [work on Vandermonde sets](https://www.sciencedirect.com/science/article/pii/S1071579708000282)
also studies vanishing low moments. Here their relation to P′/P is
derived directly. No classification of Vandermonde sets is imported.
The rank count does not establish the pin-sensitive moment exclusion,
the exact lift cost, or the dictionary between the forms and the
residuals. We make no priority claim for those deductions. This was
a targeted search, not an exhaustive literature review.
