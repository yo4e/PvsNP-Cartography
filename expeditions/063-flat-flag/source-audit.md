# Sources and scope of the comparison

Consulted December 25, 2026 JST. The search covered low-weight
Reed–Muller words, the weight twice minimum for third-order codes,
affine types, and degree and support of finite-field polynomials
under norm restrictions. Priority remains unknown.

* Claude Carlet, [Boolean Functions for Cryptography and Coding Theory](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf),
  §2.2, printed pp. 59, 63, indicator interpolation and Proposition 6.
  For a function on the binary field of size 2^n with values in that
  field, its canonical univariate exponents determine its binary
  degree by maximum bit weight. This is the standard degree identity
  used with the norm lift in [058](../058-weighted-norm/spectrum.md).
  The weighted decrement comes from subtracting one in the exponent.
* T. Kasami and N. Tokura, [On the weight structure of Reed-Muller
  codes](https://doi.org/10.1109/TIT.1970.1054545), 1970.
  We used the explicit restatement in C. Carlet,
  [Identifying codewords in general Reed-Muller codes and determining
  their weights](https://www.aimspress.com/aimspress-data/math/2024/5/PDF/math-09-05-518.pdf),
  AIMS Mathematics 9 (2024), p. 10613, §2. This was checked as a
  statement, without rechecking the original proof. For binary
  RM(r,n), r≥2, from the minimum up to but excluding twice the minimum,
  the forms are r−2 common factors times a sum of disjoint quadratic
  pairs, or r−l common factors times a sum of two disjoint l-products,
  3≤l≤min(r,n−r). We use r=3,n=7 and the strict cutoff 32 only
  for the auxiliary flag classification. No affine normalization
  is applied to the weighted spectral cap.
* T. Kasami, N. Tokura and S. Azumi, [On the weight enumeration of
  weights less than 2.5d of Reed–Muller codes](https://www.sciencedirect.com/science/article/pii/S0019995876903557),
  Information and Control 30 (1976), 380–395. The abstract and
  introduction explicitly put the twice-minimum case within a known
  affine classification program. We do not assert priority for the
  32-point affine type. [The marked-quadric argument](flag32.md)
  derives the needed case and adds the restricted-rank and plane
  checks directly. We did not import a table of representatives.

The norm averaging, degree floor and Boolean comparison are repository
dependencies [058](../058-weighted-norm/spectrum.md),
[061](../061-half-support/spectrum.md) and [062](../062-odd-top/parity.md).
For odd b in the new families, the separation from Boolean seeds relies
on 062. The paired upper bound itself can be checked without the
classification papers, rank restrictions or the Boolean converse.
The targeted comparison did not establish priority for the block
construction, the transport argument or the particular support tests.
