# Mathematical inputs and comparison

Checked December 26, 2026 JST. Novelty remains unknown.

## Imported tools

* Andrew V. Sutherland, MIT 18.782, [Lecture 19](https://math.mit.edu/classes/18.782/2023sp/LectureNotes19.pdf),
  Theorems 19.2 and 19.22, and [Lecture 20](https://math.mit.edu/classes/18.782/2023sp/LectureNotes20.pdf),
  Theorem 20.1. Use the smooth projective model of a one-variable
  field over a perfect base with full constants. Pullback multiplies
  divisor degree by the degree of a nonconstant morphism.
  Applied to a function mapping to the projective line, this gives
  its pole degree and equality of zero and pole degrees. The full
  constants condition is checked separately on each cover.
* Sutherland, [Lecture 22](https://math.mit.edu/classes/18.782/2023sp/LectureNotes22.pdf),
  Corollary 22.23, for large-divisor Riemann–Roch, and Theorem
  22.25 for invariance of genus. In [the count](count.md) the
  limit parameter n may depend on the actual genus. The proof
  compares the constant terms of eventual dimension formulas, so
  it requires no prior numerical genus bound.
* Yves Aubry and Marc Perret, [Coverings of singular curves over
  finite fields](https://www.i2m.univ-amu.fr/perso/yves.aubry/ManuscriptaMathematica1995.pdf),
  Manuscripta Mathematica 88 (1995), p. 468, equation (1).
  Use the two-sided Weil estimate on the **smooth** projective
  model over each finite extension. The paper explicitly recalls
  the classical result. Its extension to singular coverings is
  unnecessary. The plane image is never presumed smooth.

The interpolation, degree and support inputs are the linked local
arguments in [orientation.md](orientation.md). The lower bound is
inherited, including the small-support analysis in 061. The main
upper construction does not require the 063 seven-bit flag
classification or a claim that every low-cost error set has a
small linear span.

## Comparison search

Searched combinations of probabilistic degree, finite-field
polynomial approximation, inverse, norm fibers, low-degree
interpolation and low-weight Reed–Muller words. A related
[positive-characteristic proof-complexity paper](https://eccc.weizmann.ac.il/report/2025/079/)
by Behera, Limaye, Ramanathan and Srinivasan, [§2.1](https://eccc.weizmann.ac.il/report/2025/079/download/#page=16),
studies the multilinear inverse of a random linear form on a
Boolean cube. Its exact-degree discussion does not supply this
approximation under a norm-fiber budget. The classical
[Kasami–Tokura weight problem](https://cir.nii.ac.jp/crid/1870302167870395904)
concerns binary codewords. Here the output values affect the
weighted exponent constraint and can be nonbinary. See the
[062 literature review](../062-odd-top/source-audit.md) for the
comparison at the Boolean boundary.

This was a targeted comparison, not a systematic priority search
for all equivalent constructions in coding theory or finite
geometry. Deriving a parametrization locally does not establish
priority. The numerical genus estimate is an application of
standard methods. No novelty claim is made.
