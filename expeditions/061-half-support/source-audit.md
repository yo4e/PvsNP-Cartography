# Source audit: support at twice minimum weight

This audit concerns binary Reed–Muller subcodes and the precise source
ingredients used in [twice-minimum.md](twice-minimum.md),
[geometry.md](geometry.md), and [spectrum.md](spectrum.md). It is a
same-model internal literature and scope check with shared prior context,
not external mathematical review. The affine subcode classification and
the weighted conclusions retain **novelty-unknown** status.

Write RM(d,b) for binary Boolean functions of degree at most d, and
M = 2^(b−d) for its minimum nonzero weight. A subcode's support is the
union of its words' supports. Ordinary second weight and second
generalized Hamming weight are different notions.

## 1. A primary source for the weight gap

E. R. Berlekamp and N. J. A. Sloane, **Restrictions on Weight Distribution
of Reed-Muller Codes**, *Information and Control* 14 (1969), 442–456.
[Author-hosted scan](https://neilsloane.com/doc/Me2.pdf);
[publisher record](https://www.sciencedirect.com/science/article/pii/S0019995869901508);
[DOI](https://doi.org/10.1016/S0019-9958(69)90150-8).

The theorem on printed p.443 restricts weights in the interval
M ≤ w < 2M to the form 2M−2^i. The page image was checked because the
searchable OCR renders the strict upper endpoint inconsistently. The
paper's initial punctured-code definition uses 1 ≤ d ≤ b−2; the small
endpoint cases should be handled directly, rather than silently read
into that definition.

**Consequence used here.** If M < w < 2M, then 2^i < M, hence
2^i ≤ M/2. Therefore w ≥ 3M/2. The needed statement is the exclusion
of the open interval (M,3M/2), not an assertion that 3M/2 always occurs.

For completeness, attainment follows by directly evaluating

    x1 ... x_(d−2) (x_(d−1) x_d + x_(d+1) x_(d+2))

when 2 ≤ d ≤ b−2. This gives weight 3M/2. At d=b−1, the code is the
even-weight code, with M=2 and next weight 4. At d=b, M=1 and next
weight 2. The proof in twice-minimum.md covers these endpoints without
requiring an equality claim from the source.

## 2. Minimum flats, quadratics and field representations

Claude Carlet, **Boolean Functions for Cryptography and Coding Theory**,
[author monograph](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf).
The following exact locations were reopened; page numbers are printed
numbers, one above the PDF's zero-based page index.

| Location | Applicable statement |
|---|---|
| Theorems 7–8, pp.176–177 | Minimum weight is 2^(b−d); its words are indicators of codimension-d affine flats. |
| Section 4.1.5, p.180 | Restates Kasami–Tokura's affine classification below twice minimum: a flat factor times a quadratic, or a sum of two flat indicators. |
| Proposition 55, p.194 | A quadratic with polar rank 2t has weight 2^(b−1), or 2^(b−1) ± 2^(b−t−1). |
| Proposition 6, p.63 | For Boolean or GF(2^b)-valued functions on GF(2^b), canonical algebraic degree is the largest active exponent's binary weight. |
| pp.60 and 71 | Trace pairing is nondegenerate; binary linear forms have unique trace labels. |
| p.60, before (2.14) | Boolean canonical coefficients obey Frobenius closure along doubled exponents modulo 2^b−1. |
| p.247, first paragraph | The quadratic norm-trace function Tr_(GF(2^h)/2)(c Y^(2^h+1)), c nonzero, is a known bent family. |

The original Kasami–Tokura paper is **On the Weight Structure of
Reed-Muller Codes**, *IEEE Transactions on Information Theory* 16(6)
(1970), 752–759,
[DOI](https://doi.org/10.1109/TIT.1970.1054545).
Its full IEEE text was blocked during this audit. Its normal forms were
checked through the author monograph above; this is not a claim to have
read the original proof. The earlier Berlekamp–Sloane scan supplies the
weight-gap statement directly.

For the larger output field F used in spectrum.md, the degree statement
extends componentwise: expand each coefficient in an E-basis of F.
An exponent is active exactly when some E-coordinate coefficient is
nonzero, and vectorial Boolean degree is the maximum coordinate degree.
This explains the extension rather than broadening the printed theorem's
stated domain and codomain.

## 3. The linear star/top classification is established geometry

Sudhir R. Ghorpade, Arunkumar R. Patil and Harish K. Pillai,
**Decomposable Subspaces, Linear Sections of Grassmann Varieties, and
Higher Weights of Grassmann Codes**, *Finite Fields and Their
Applications* 15(1) (2009), 54–68.
[Author preprint](https://www.math.iitb.ac.in/~srg/preprints/DecomposableSubspaces.pdf);
[arXiv:0710.5161](https://arxiv.org/abs/0710.5161);
[DOI](https://doi.org/10.1016/j.ffa.2008.08.001).

Section 2 works over an arbitrary field, so includes characteristic two.
Lemma 3, preprint p.4, says that the sum of two independent decomposable
d-vectors is decomposable exactly when their normal d-spaces intersect
in dimension d−1. Theorem 6, p.5, with the definitions on p.4, classifies
subspaces whose every nonzero vector is decomposable. They either have
a common (d−1)-fold exterior factor, or lie in the dth exterior power
of a (d+1)-space. For d=2 the latter has dimension at most three.

This identifies the classical linear-geometric ingredient. It does not
assert the affine Reed–Muller subcode classification in this expedition.
In particular, common linear normals do not determine their affine
constants. The proof here retains that additional step explicitly.

## 4. Generalized weights give a numerical check, not this classification

Petra Heijnen and Ruud Pellikaan, **Generalized Hamming Weights of q-ary
Reed-Muller Codes**, *IEEE Transactions on Information Theory* 44(1)
(1998), 181–196.
[Author version](https://ruudp.win.tue.nl/paper/29.pdf);
[DOI](https://doi.org/10.1109/18.651015).

Their definition on preprint p.2 minimizes union support over
r-dimensional subcodes. Theorem 5.10, p.22, gives the hierarchy.
For binary codes, list increasingly the integers j
with 0 ≤ j < 2^b and binary weight at least b−d. The rth generalized
weight is one plus the rth listed integer. The paper credits Wei for
the binary predecessor. This theorem supplies minima and extremizers,
not a classification of all subcodes under a support threshold.

For example, its first generalized weights for RM(2,5) are
8,12,14,15,16,20. Thus support at most 16 allows dimension at most five;
it does not by itself force a common hyperplane for dimensions four
or five. More generally, when 1 ≤ d ≤ b−1, counting listed integers
below 2M gives the independent consistency check

    dim C ≤ b−d+2    if |supp C| ≤ 2M.

At d=b the support bound gives dimension at most two. These are direct
substitutions, not additional statements attributed to the source.

## 5. Equidistant codes and the elementary excess count

Arrigo Bonisoli, **Every Equidistant Linear Code Is a Sequence of Dual
Hamming Codes**, *Ars Combinatoria* 18 (1984), 181–186.
[Author's institutional record](https://iris.unimore.it/handle/11380/448444).
The record's abstract describes the replicated-simplex classification
under coordinate permutations. No full paper was available there.
This is a relevant historical lead, not an imported proof of affine
equivalence of Boolean input coordinates.

The counting identity actually needed here has a direct proof. In an
r-dimensional binary code, evaluation at each support coordinate is
a nonzero linear functional, so exactly 2^(r−1) words are one there.
Consequently

    Σ_(f≠0) wt(f) = 2^(r−1) |supp C|.

With |supp C| ≤ 2M, subtracting (2^r−1)M leaves excess at most M.
The weight gap then permits at most two nonminimum words. This identity
and its immediate consequence are elementary counting; no novelty claim
is attached to them.

## 6. What the internal derivations add, and what was checked

The source facts above concern individual codewords, linear exterior
geometry, or minimum support sizes. The expedition's argument combines
them with explicit control of the affine offsets and of exceptional
words. The resulting affine subcode descriptions should not be labeled
as a theorem quoted from Heijnen–Pellikaan, Kasami–Tokura or the
Grassmann-code paper.

The independent read of twice-minimum.md checked the following points:

* The induction proving the gap handles a zero slice, two equal slices,
  and a nonzero difference with its reduced degree. Minimum-flat
  rigidity is used only at equality.
* In the cross case, a chosen pair has exceptional sum. Each outside
  coset supplies another exception; distinct cosets give distinct words.
  This forces dimension three.
* The star case explicitly aligns affine constants. Two different
  common-normal fibers already exhaust the support budget and allow
  only two minimum indicators, contradicting generation.
* The top case descends to at most four vertices. The descended words
  have even weight, so dimension is at most three. A plane yields the
  common-flat case; four affinely independent vertices yield the
  triangle case.

The separate quadratic proof in geometry.md was also read. Its four
normal forms, stated ranges, support spans, and polar-rank distinctions
agree with the general classification. One wording defect was found and
corrected by its author: balance requires a nonzero **linear** restriction
on the radical, not merely a nonzero affine restriction.

For spectrum.md, the field calculation is separate from affine
classification. An arbitrary affine change of input need not preserve
the weighted cost. The text correctly re-expresses the resulting forms
as traces on the original field before applying consecutive Moore rows.
In the cross case, the last four-coordinate alternating form has
determinant α²β², and its restriction to a three-dimensional subspace
cannot vanish identically. This checks the decisive step without
assuming a special field-compatible input change.

The audit also checked the rank-two argument when the exposing
functional does not fix one, the cyclic carry argument for top-degree
coefficients, the all-ones exponent endpoint, and the distinction
between inverse-only and joint-flag degrees. The pinned residual and a
success ensure equality of the binary output spans used in the text.

The even-dimensional scalar control is the known norm-trace family
already identified in [060's audit](../060-spectral-support/source-audit.md).
Its particular support count and weighted cost are derived in the
repository. For odd b=2h+1, the displayed power-permutation argument
directly proves the claimed balance of Tr(Y^(2^h+1)); no new Boolean
function construction is asserted. These controls substantiate the
restricted optimum and the boundary example, without supplying any
further verifier or circuit consequence.

No remaining concrete defect was found in the three prose proofs during
this bounded read. This check did not rerun finite tests, formalize the
arguments, or establish historical originality.

## 7. Search boundary

Targeted searches covered the original low-weight papers, generalized
Reed–Muller weights, decomposable exterior subspaces, equidistant linear
codes, and queries for affine classifications of subcodes with small
union support. The exact affine rank-three exceptions and the full
twice-minimum subcode theorem were not identified in the retrieved
primary texts. That result of this bounded search is **not** evidence
that the statements are new. Papers about deleting generator monomials,
maximizing a subcode's minimum distance, or arbitrary coordinate
equivalence do not automatically settle the present affine-input
classification.
