# Imported low-weight results and comparison

## The strict range

The external structure input here is T. Kasami and N. Tokura,
[On the weight structure of Reed-Muller codes](https://doi.org/10.1109/TIT.1970.1054545),
IEEE Transactions on Information Theory 16 (1970), 752–759.
The [bibliographic abstract](https://cir.nii.ac.jp/crid/1870302167870395904)
has unreliable formula typography. For the actual shapes and ranges
I checked C. Carlet, [Identifying codewords in general Reed-Muller codes
and determining their weights](https://www.aimspress.com/aimspress-data/math/2024/5/PDF/math-09-05-518.pdf#page=5),
AIMS Mathematics 9 (2024), §2, printed p. 10613, especially the
paragraph citing [16]. This uses a published restatement of the
classification. No reproof of that classification is claimed.

In binary length 2^n put d=2^(n−r), r≥2. A word of degree ≤r and
weight in [d,2d) has degree r since degree ≤r−1 would require
at least 2d. Up to affine change the possibilities are

* r−2 common coordinate factors times a sum of l disjoint quadratic
  pairs, with 1≤l and 2l≤n−r+2, or
* r−l common factors times the sum of two disjoint products of
  length l, with 3≤l≤min(r,n−r).

The first support is in an (n−r+2)-flat. The second is the symmetric
difference of two (n−r)-flats with intersection dimension n−r−l.
In either case the weight is 2d(1−2^(−l)). Thus below 3d/2 a
nonempty word is a minimum flat. We use these facts on the
[strict flag](strict.md), a cut of the [endpoint](endpoint.md)
and its derivative on the quotient by a line. In the quotient each
single fiber contributes once, so the weight is N−t where t counts
points in double fibers.

[Kasami, Tokura and Azumi (1976)](https://doi.org/10.1016/S0019-9958(76)90355-7)
treat the larger interval below 2.5d. I checked the abstract for
scope only. Our argument at 2d does not depend on extracting cases
from that paper. The aperiodic example in [cuts.py](cuts.py)
is a reason to be careful with **equality**.

## An alternative check on the seven-dimensional step

[Cohen et al., covering radius survey](https://sites.bu.edu/mark/files/2018/02/78-covering-radius.pdf#page=6),
p. 333, immediately before Proposition 6, record the value 56 for
the covering radius of RM(1,7), attributed to Mykkeltveit. This
gives a separate short check on [seven.md](seven.md). At weights
58 and 59, if each half has ≥26 points then the signed truth
table of the indicator has Walsh coefficients bounded in magnitude
by 14. Indeed the constant coefficient is 128−2w and the others
are −2 times the nontrivial sums there. The distance to every affine
word would be at least (128−14)/2=57, impossible. The direct
quadratic-sign derivation avoids needing this imported radius.

## Novelty limits

The comparison covered low-weight binary Reed–Muller shapes,
the equality range and the small covering radius. The support
question here also ties two field-valued words by multiplication
by the argument and imposes a non-affine-invariant exponent cap.
This limited check does not establish priority for the gap, the
restricted eight-space exclusion or the joint classification.
All remain **novelty-unknown**. Earlier imports retain the scope
of [062](../062-odd-top/parity.md) and [064](../064-erasure-curve/source-audit.md).
