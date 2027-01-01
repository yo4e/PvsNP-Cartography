# Sources and scope of reuse

## Binary low-weight classification

Kasami and Tokura, [On the Weight Structure of Reed-Muller Codes](https://doi.org/10.1109/TIT.1970.1054545).
I used the precise restatement in Gopalan, Klivans and Zuckerman,
[Theorem 9, section 4.3](https://www.cs.utexas.edu/~klivans/rm.pdf#page=6),
checked again for this session. No assertion of a fresh reading of
the whole original paper.

For nonzero binary polynomials of degree ≤u on n variables at
relative weight strictly below 2^(1−u), the two shapes after
invertible affine change are an XOR of two disjoint t-fold products
behind u−t common factors (3≤t≤u, t+u≤n), or a sum of t disjoint
pair products behind u−2 factors (2≤2t≤n−u+2). Each has relative
weight 2^(1−u)(1−2^(−t)). At t=1 in the second family one gets a
single flat. The inputs here are u=3,4 for the smaller restrictions
and u=5 for [the twelve-space](twelve.md). The
[terminal-coordinate test](terminal.md) only uses u=3. No use at
twice minimum and no affine invariance assumed for the field
argument in the two degree tests.

## Comparisons after the restriction argument

* Carlet, Feukoua and Sălăgean, [The stability of the algebraic
  degree of Boolean functions when restricted to affine spaces](https://arxiv.org/pdf/2409.20211),
  Theorem 10 in v1, relates the space of degree-dropping normals
  of a homogeneous binary function to the kernel of multiplication
  in the graded algebra. [Descent](descent.md) derives the scalar
  criterion directly and uses a union bound on the 31 combinations.
  The single-form step is known territory.
* Heijnen and Pellikaan, [Generalized Hamming weights of q-ary
  Reed-Muller codes](https://ruudp.win.tue.nl/paper/29.pdf),
  introduction. The complement of common zeros is the support of
  the coordinate subcode. The extra restriction on Y³F and the
  presence or absence of empty flats are essential additional data
  here. I did not infer our required prices from a generalized
  weight table.
* Rains, [Shadow bounds for self-dual codes](https://authors.library.caltech.edu/records/9p8ta-f5859)
  (1998), abstract and publication record, DOI 10.1109/18.651000.
  The published distance bound already rules out binary self-dual
  codes of distance six at lengths 18 and 20. The signed counts in
  [short-support.md](short-support.md) reconstruct the needed two
  cases directly. No reliance on an uninspected classification file.

## Dependencies inside the notebook

[058](../058-weighted-norm/spectrum.md) supplies averaging and
the exact spectrum, [066](../066-maximal-flats/conclusion.md) the
parameter comparison and upper bound. The [transfer audit](transfer.md)
lists the uses of 067–069. The s=2 argument for all a≥4 needs
[069's quartic rank bound](../069-ten-space/extension.md), including
its separate exceptional field size at b=15. The follow-on for
a≥8 and even s≥4 uses [the terminal argument](terminal.md) and
the [four-row test](frontier.md) for rank, avoiding that particular
input. Internal arguments elsewhere in the chain remain assumptions
for review. This is a targeted comparison, not a priority search.
**Novelty unknown.**
