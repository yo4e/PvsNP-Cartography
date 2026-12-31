# Source and dependency audit — 069

## Strict spectrum input

T. Kasami and N. Tokura, [On the Weight Structure of Reed-Muller
Codes](https://doi.org/10.1109/TIT.1970.1054545) (1970).
I rechecked the explicit restatement in Gopalan, Klivans and
Zuckerman, [Theorem 9 on PDF page 6](https://www.cs.utexas.edu/~klivans/rm.pdf#page=6).
I use that restatement, without claiming a fresh proof or examination
of the entire original article.

At order three and absolute weight strictly below 2^(n−2), its
two forms for nonzero words are a quadratic sum of r disjoint
pair products behind one indicator (2r≤n−1), or the XOR of two
disjoint triple products. The former includes a single flat when
r=1. For n=9,10 this gives exactly the rows of [cuts.md](cuts.md).
For n≥13 the [follow-on](extension.md) uses only the induced leading
forms of cubic differences. The scalar word can be put in affine
coordinates to locate flats. Neither the field coordinate Y in
T(d) nor the weighted univariate degree cap is assumed invariant
under general affine changes.

## Comparison and inherited work

A targeted comparison included the [Heijnen–Pellikaan paper on
generalized Hamming weights](https://ruudp.win.tue.nl/paper/29.pdf),
especially the formulation in terms of common zeros. Support of
the span of the scalar coordinate words is exactly the support
of F. Here we need more than a minimum over subcodes of given
dimension. We require the simultaneous degree bound on Y³F,
the absence of an empty five-flat and a pinned norm reduction.
The comparison does not establish novelty.

The quadratic weight formula is derived by completing pairs in
[cuts.md](cuts.md). Character identities follow by summing over
all binary linear forms. [067](../067-two-factors/slices.md)
is used for the two-degree slice estimates, including cases of
the short restriction. [068](../068-projections/six.md) supplies
the unconditional six-flat floor. The two-rank contradiction for
full span and the output dimension constraint are separate inputs
from [068](../068-projections/conclusion.md). Their other dependencies
include 066 and earlier work. The current calculations rerun several
controls but do not certify these informal deductions. Status
remains novelty-unknown.
