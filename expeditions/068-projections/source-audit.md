# Sources and dependency check, 2026-12-30

**External input used in the argument.** T. Kasami and N. Tokura,
[On the Weight Structure of Reed-Muller Codes](https://doi.org/10.1109/TIT.1970.1054545)
(1970). I used the explicit restatement in Gopalan, Klivans and
Zuckerman, [Theorem 9, p. 6 of this PDF](https://www.cs.utexas.edu/~klivans/rm.pdf#page=6).
The [bibliographic abstract](https://cir.nii.ac.jp/crid/1870302167870395904)
loses a symbol in the displayed formula. The PDF spells out the
sum and the disjoint index sets. I did not reprove the classification.

For a nonzero order-r binary word on n bits the threshold used here
is strictly below 2^(n−r+1) in absolute weight. The two shapes are a
quadratic with disjoint pairs behind r−2 affine factors, or a sum of
two disjoint t-fold products behind r−t factors, t≥3. All are up to
invertible affine transformation. In [projection.md](projection.md)
the uses are (n,r)=(11,4),(10,4). In [quartic.md](quartic.md) the
application is to nonzero cubic tops at (11,3), so the second type
has t=3. The [remaining-case calculation](frontier.md) uses (10,3).
The theorem is applied only to scalar binary functions. No affine
invariance of the weighted exponent constraint is inferred.

**Comparison only.** Searches covered low-weight Reed–Muller
classification, the spectrum near twice the minimum, and Moore
exponent sets. [Asymptotics of Moore exponent sets](https://arxiv.org/abs/1907.11100)
studies nonsingularity across all independent column choices.
Its large-extension statement with q>5 does not settle the present
q=2, n=11 joint incidence calculation.
[Weight spectra for two families](https://arxiv.org/abs/2301.13497)
concern different parameter families. The argument at 260 and 264
uses support containment and the two-degree conditions on the vector
word. No assertion about those weights being absent from the entire
binary code is needed.

**Internal inputs.** [067](../067-two-factors/conclusion.md)
supplies the minimum-span reduction, the degree conventions, the
quadratic estimate on five bits, slice contractions and the no-short-line
lemma on seven bits. [066](../066-maximal-flats/conclusion.md)
supplies the degree comparison used for exact order and the upper
control. These inherited arguments have not been recertified here.
Targeted searches establish no priority. Status remains novelty-unknown.
