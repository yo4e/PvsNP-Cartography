# Scaling the finite improvement with only a few cosets

**Proposal.** Extend the two-coset construction of 056 by allowing
arbitrary wrong field values on polynomially many multiplicative
cosets, hoping for O(sqrt(k)) degree with nonzero-input error
2^(−sqrt(k)). The finite gain over erasure-only corrections made
this a plausible route.

**Failure point.** Charge the complete allowed union of cosets, not
just a sparse subset inside it. A degree-D zero flag, averaged over
the subgroup, has odd support on the quotient. Any r translated
supports have a common point whenever rD<k. Counting those points
forces t>2^(s(r−1)) at cover density at most 2^(−s), for r≥2.
Polynomially many cosets at s=floor(sqrt(k)) therefore force
D≥ceil(k/2) eventually. Arbitrary wrong inverse symbols do not
remove the flag constraint; an inverse alone pays a one-degree
conversion. [Complete proof](../expeditions/057-coset-obstruction/obstruction.md)

**Two tempting shortcuts also fail.** Small actual support cannot
replace small full-cover density before subgroup averaging: a GF(64)
degree-one flag with 31 nonzero support points averages to the
constant flag with 63. Repeated norm lifts of a fixed seed cannot
progressively improve its spectrum: norm transitivity identifies
them with a single lift. The origin convention must also be retained
when reducing exponents.

**Salvage.** Finite weighted corrections do improve actual counts,
including 75 rather than the global erasure minimum 85 in GF(256)
at degree four. Exponentially many cosets can have a polynomial-size
description: the norm pullback of a subspace supplies a joint
O(k^(3/4))-degree family at square-root precision. The obstruction
does not rule out such unions or unrestricted approximate inverses.
The next question concerns weighted corrections on succinct large
unions, with both outputs and their degree costs enforced.
[Exact frontier](../expeditions/057-coset-obstruction/finite.md) ·
[Norm family](../expeditions/057-coset-obstruction/construction.md)
